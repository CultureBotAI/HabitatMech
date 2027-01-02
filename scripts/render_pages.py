#!/usr/bin/env python3
"""Render the browsable site under pages/ from data/habitats/.

A corpus of 3,000+ YAML files is not readable by anyone who is not already
running the tooling, which makes the curation backlog invisible to exactly the
people best placed to help with it — ontology curators. The site exists mainly
to publish two things: the records themselves, and the ENVO term-request list.

Generated, committed, and served from `main` at the repo root, matching the
sibling Mech repos. Regenerate with `just render`; CI checks the output is in
step with the corpus, the same way `verify-corpus` does for the records.

Usage:
    python3 scripts/render_pages.py
    python3 scripts/render_pages.py --out /tmp/site --check
"""

from __future__ import annotations

import argparse
import csv
import filecmp
import json
import re
import shutil
import sys
import tempfile
from bisect import bisect_left
from collections import Counter, defaultdict
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

if __package__:
    from .build_term_requests import excluded as excluded_term_requests
    from .mechanism_graph import graph_svg
else:
    from build_term_requests import excluded as excluded_term_requests
    from mechanism_graph import graph_svg

from habitatmech.assertion_counts import GROUP_PRECEDENCE, assertion_totals, coverage_text, sort_worklist
from habitatmech.record_content.facets import Facets
from habitatmech.record_content.facets import verify as verify_record_content
from habitatmech.text_map_site import PreparedTextMap, prepare_text_map

REPO_ROOT = Path(__file__).resolve().parent.parent
HABITATS_DIR = REPO_ROOT / "data" / "habitats"
TEMPLATES_DIR = REPO_ROOT / "src" / "habitatmech" / "templates"
PAGES_DIR = REPO_ROOT / "pages"
DECISIONS_PATH = REPO_ROOT / "curation" / "decisions.tsv"
MANIFEST_PATH = REPO_ROOT / "data" / "raw" / "MANIFEST.yaml"
CONTENT_DIR = TEMPLATES_DIR.parent / "record_content"
CONTENT_PROFILE = {"version": 1, "features": [
    {"key": "broader", "short": "Parent", "label": "Broader habitats"},
    {"key": "related", "short": "Term", "label": "Related terms"},
    {"key": "aliases", "short": "Alias", "label": "Alternative names"},
]}
CONTENT = Facets(CONTENT_PROFILE)

# Per-record taxon lists are capped in the extractor at 25; showing all of them
# on the page is fine, but the cap is worth naming where a reader sees it.
TAXA_SHOWN = 25

# Where the site is served from; the sitemap needs absolute URLs.
SITE_BASE = "https://culturebotai.github.io/HabitatMech/pages/"

# Rows per category page. 300 keeps the biggest category near 90 KB instead of
# 461 KB; the filter still searches the whole category via the JSON index.
CATEGORY_PAGE_SIZE = 300

CATEGORY_BLURB = {
    "TERRESTRIAL": "Soils, sediments, subsurface, rock and other land environments.",
    "AQUATIC": "Marine, freshwater and other water-column or aquatic-sediment environments.",
    "AIR": "Atmospheric and aerosol environments.",
    "HOST_ASSOCIATED": "Habitats defined by a living host, including anatomical sites.",
    "ENGINEERED": "Built or managed environments: bioreactors, wastewater, industry.",
    "FOOD": "Food and beverage matrices, including fermented products.",
    "CLINICAL": "Clinical and diagnostic sample contexts.",
    "OTHER": "Records the category heuristic could not place.",
}

GROUNDING_MEANING = {
    "EXACT": "The identifier is an exact match for the source concept.",
    "CLOSE": "Close, but not exact and not cleanly broader or narrower.",
    "NARROW": "The identifier is narrower than the source concept.",
    "BROAD": "The identifier is broader — the best available term, losing specificity.",
    "UNGROUNDED": "No defensible ontology term; a minted identifier and a term-request candidate.",
    "NOT_APPLICABLE": "Not a habitat at all — a disease, quality, process or procedure.",
}

OBO_PREFIXES = {
    "BTO",
    "CEPH",
    "CHEBI",
    "ENVO",
    "FOODON",
    "GO",
    "HAO",
    "NCBITaxon",
    "NCIT",
    "PATO",
    "PO",
    "UBERON",
}


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-") or "unnamed"


def _trim_category_prefix(path: str, category: str) -> str:
    """Drop the leading path segment only when it restates the category.

    Trimming unconditionally looked like a free saving and was not: GOLD's top
    level (Environmental / Host-associated / Engineered) is a different axis
    from habitat_category, so 707 rows lost a branch the reader needs — on a
    page that says the path is shown precisely because the label is only its
    last step (#66).
    """
    head, sep, tail = path.partition(" > ")
    if not sep or not tail:
        return path
    return tail if head.upper().replace("-", "_").replace(" ", "_") == category else path


def _slice_labels() -> list[dict]:
    """Labels for the vendored ontology slice. Empty when it is absent, so the
    site still renders from a corpus alone."""
    path = REPO_ROOT / "data" / "raw" / "ontology_terms.tsv"
    if not path.exists():
        return []
    import csv as _csv
    with path.open(newline="", encoding="utf-8") as fh:
        return list(_csv.DictReader(fh, delimiter="\t"))


def term_iri(curie: str) -> str | None:
    prefix, _, local = curie.partition(":")
    if prefix.lower() == "mesh" and re.fullmatch(r"[DC]\d+", local):
        return f"https://id.nlm.nih.gov/mesh/{local}.html"
    if prefix == "UniProtKB" and local:
        return f"https://www.uniprot.org/uniprotkb/{local}/entry"
    if prefix in OBO_PREFIXES:
        return f"http://purl.obolibrary.org/obo/{prefix}_{local}"
    return None


def load_records() -> list[tuple[Path, dict]]:
    out = []
    for path in sorted(HABITATS_DIR.rglob("*.yaml")):
        with path.open(encoding="utf-8") as fh:
            doc = yaml.safe_load(fh)
        if isinstance(doc, dict):
            out.append((path, doc))
    return out


def load_decisions() -> dict[str, dict[str, str]]:
    if not DECISIONS_PATH.exists():
        return {}
    with DECISIONS_PATH.open(newline="", encoding="utf-8") as fh:
        return {r["identifier"]: r for r in csv.DictReader(fh, delimiter="\t")}


def render_graphs(graphs: list[dict]) -> list[dict]:
    out = []
    for graph in graphs:
        labels = {node["node_id"]: node["label"] for node in graph.get("nodes") or []}
        protein_examples = []
        for node in graph.get("nodes") or []:
            for ex in node.get("protein_examples") or []:
                accession = ex.get("accession", "")
                protein_examples.append(
                    {
                        "node_id": node.get("node_id", ""),
                        "node_label": node.get("label", ""),
                        "accession": accession,
                        "uniprot_url": term_iri(accession) or "",
                        "entry_name": ex.get("entry_name", ""),
                        "recommended_name": ex.get("recommended_name", ""),
                        "gene_symbol": ex.get("gene_symbol", ""),
                        "locus_tag": ex.get("locus_tag", ""),
                        "taxon_id": ex.get("taxon_id", ""),
                        "taxon_name": ex.get("taxon_name", ""),
                        "role_in_node": ex.get("role_in_node", ""),
                        "sequence_length": ex.get("sequence_length", ""),
                        "crc64": ex.get("crc64", ""),
                        "evidence": ex.get("evidence") or [],
                    }
                )
        out.append(
            {
                "source_graph": graph,
                "graph_id": graph.get("graph_id", ""),
                "title": graph.get("title") or graph.get("graph_id", ""),
                "description": graph.get("description", ""),
                "edges": [
                    {
                        "edge_id": edge.get("edge_id", ""),
                        "subject": labels.get(edge.get("subject"), edge.get("subject", "")),
                        "predicate": edge.get("predicate", ""),
                        "object": labels.get(edge.get("object"), edge.get("object", "")),
                        "description": edge.get("description", ""),
                        "evidence": edge.get("evidence") or [],
                    }
                    for edge in graph.get("edges") or []
                ],
                "protein_examples": protein_examples,
            }
        )
    return out


def extracted_at() -> str:
    if MANIFEST_PATH.exists():
        for line in MANIFEST_PATH.read_text(encoding="utf-8").splitlines():
            if line.startswith("extracted_at:"):
                return line.split(":", 1)[1].strip().strip("'\"")[:10]
    return "an unrecorded date"


def build(out_dir: Path) -> None:
    # Resolve --out so a symlink to the Pages directory keeps its public name.
    out_dir = out_dir.resolve()
    repo_root = REPO_ROOT.resolve()
    if out_dir == repo_root or out_dir in repo_root.parents or (out_dir.exists() and not out_dir.is_dir()):
        raise ValueError(f"unsafe site build destination: {out_dir}")
    if next(out_dir.rglob(".git"), None) is not None:
        raise ValueError(f"site destination contains a Git checkout: {out_dir}")
    with prepare_text_map(REPO_ROOT) as text_map:
        if text_map is not None:
            for name in ("text-map", "text-map-source"):
                directory = out_dir / name
                if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
                    raise ValueError(f"unsafe map staging destination: {directory}")
            source = text_map.source.resolve()
            if (source.is_relative_to(out_dir) or out_dir.is_relative_to(source)
                    or text_map.inputs.resolve().is_relative_to(out_dir)):
                raise ValueError("site destination overlaps its map source")
        out_dir.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=f".{out_dir.name}-render-", dir=out_dir.parent) as tmp:
            staging = Path(tmp)
            candidate = staging / "site"
            _build(candidate, text_map)
            # Stage even the root copy of the 404 page before switching generations.
            root_404 = (repo_root / "404.html").resolve()
            if out_dir == PAGES_DIR.resolve() and root_404 != out_dir / "404.html":
                # pages/ can point to a different volume. Each rename stays on its own volume.
                with tempfile.TemporaryDirectory(prefix=".habitat-404-", dir=root_404.parent) as tmp_404:
                    staged_404 = Path(tmp_404) / "404.html"
                    shutil.copyfile(candidate / "404.html", staged_404)
                    _install_site(candidate, out_dir, (staged_404, root_404))
            else:
                _install_site(candidate, out_dir, None)


def _install_site(candidate: Path, out_dir: Path, root_404: tuple[Path, Path] | None) -> None:
    # The sibling backup survives even if a second disk error interrupts rollback.
    staging = candidate.parent
    backup = staging.with_name(staging.name + "-previous")
    lock = out_dir.with_name(f".{out_dir.name}-install.lock")
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise RuntimeError(f"another site installation holds {lock}; retry after it finishes") from error
    recovery_needed = False
    try:
        if out_dir.exists():
            out_dir.rename(backup)
        try:
            candidate.rename(out_dir)
            if root_404 is not None:
                root_404[0].replace(root_404[1])
        except BaseException:
            # If recovery is itself interrupted, the next writer must leave the backup alone.
            recovery_needed = True
            if out_dir.exists():
                out_dir.rename(candidate)
            if backup.exists():
                backup.rename(out_dir)
            recovery_needed = False
            raise
    finally:
        if not recovery_needed:
            lock.rmdir()
    if backup.exists():
        shutil.rmtree(backup)
    print(f"installed site at {out_dir}")


def _category_ranks(by_category):
    """Rank within each category and give cross-category search a stable sort order."""
    precedence = {group: i for i, group in enumerate(GROUP_PRECEDENCE)}
    keys = {}
    for rows in by_category.values():
        counts = defaultdict(list)
        for row in rows:
            for source, unit, count in row["assertions"].counts:
                if count > 0:
                    counts[source, unit].append(-count)
        for values in counts.values():
            values.sort()

        for row in rows:
            # bisect_left counts strictly larger values, so tied counts share a rank.
            best = min((
                (bisect_left(counts[source, unit], -count),
                 precedence.get((source, unit), len(precedence)), source, unit)
                for source, unit, count in row["assertions"].counts if count > 0
            ), default=(float("inf"),))
            keys[row["identifier"]] = (best, row["label"], row["identifier"])
    return {identifier: rank for rank, identifier in enumerate(sorted(keys, key=keys.__getitem__))}


def _build(out_dir: Path, text_map: PreparedTextMap | None) -> None:
    verify_record_content(CONTENT_DIR)
    text_map_summary = None
    if text_map is not None:
        text_map_summary = text_map.stage_viewer(out_dir, REPO_ROOT / "scripts" / "map_viewer")
    records = load_records()
    if not records:
        raise SystemExit(f"no records under {HABITATS_DIR}; run `just seed-apply` first")
    decisions = load_decisions()
    excluded_requests = excluded_term_requests()
    # Renew separately with scripts.refresh_taxonmech_ids. Rendering is offline.
    pin = REPO_ROOT / "conf" / "taxonmech_ids.txt"
    taxonmech_ids = {f"NCBITaxon:{n}" for n in pin.read_text(encoding="ascii").splitlines() if n.isdecimal()}

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["graph_svg"] = graph_svg

    env.globals["text_map_enabled"] = text_map is not None
    env.globals.update(content_profile=CONTENT_PROFILE, content=CONTENT)
    env.globals["text_map_summary"] = text_map_summary

    slug_of = {doc["identifier"]: slugify(f"{doc['label']}-{doc['identifier']}") for _, doc in records}
    label_of = {doc["identifier"]: doc["label"] for _, doc in records}
    # Name external parent terms from the vendored ontology label table.
    for _row in _slice_labels():
        label_of.setdefault(_row["term_id"], _row["label"])
    tree_rows = [
        {"id": doc["identifier"], "label": doc["label"], "group": "Habitats",
         "categories": [doc.get("habitat_category") or "Unassigned category"],
         "url": f"habitats/{slug_of[doc['identifier']]}.html",
         "relations": [
             {"predicate": "parent_habitats", "target": parent, "label": label_of.get(parent, parent),
              "url": None if parent in slug_of else term_iri(parent)}
             for parent in doc.get("parent_habitats") or []
         ]}
        for _, doc in records
    ]
    by_category: dict[str, list[dict]] = defaultdict(list)
    grounding_counts: Counter = Counter()
    status_counts: Counter = Counter()
    multi_source = 0
    term_requests: list[dict] = []
    swept = 0

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "habitats").mkdir(exist_ok=True)
    (out_dir / "category").mkdir(exist_ok=True)

    # First pass: corpus-wide counts. Record pages are rendered in the second
    # pass and previously read `stats` before it was filled, so their footer
    # printed " of 3192 records are machine-generated" with the count missing —
    # on exactly the pages where a reader is looking at one such record (#31).
    stats = {
        "total": len(records),
        "extracted_at": extracted_at(),
        "reviewed": sum(1 for _, d in records if d.get("mapping_status") == "REVIEWED"),
        "seeded": sum(1 for _, d in records if d.get("mapping_status") == "SEEDED"),
    }

    for path, doc in records:
        identifier = doc["identifier"]
        attestations = doc.get("source_attestations") or []
        sources = sorted({a["source"] for a in attestations})
        assertions = assertion_totals(attestations)
        grounding_counts[doc.get("grounding_status", "?")] += 1
        status_counts[doc.get("mapping_status", "?")] += 1
        if len(sources) > 1:
            multi_source += 1

        taxa = doc.get("characteristic_taxa") or []
        record = {
            "identifier": identifier,
            "label": doc["label"],
            "iri": term_iri(identifier),
            "definition": doc.get("definition"),
            "definition_source": doc.get("definition_source"),
            "category": doc.get("habitat_category", "OTHER"),
            "category_slug": slugify(doc.get("habitat_category", "OTHER")),
            "grounding": doc.get("grounding_status", "?"),
            "status": doc.get("mapping_status", "?"),
            "sources": sources,
            "attestations": attestations,
            "parameters": doc.get("environmental_parameters") or [],
            "causal_graphs": render_graphs(doc.get("causal_graphs") or []),
            "synonyms": [
                {"text": s["synonym_text"], "source": s.get("source", "")}
                for s in (doc.get("synonyms") or [])
            ],
            "parents": [
                {
                    "id": p,
                    "label": label_of.get(p, p),
                    "href": f"../habitats/{slug_of[p]}.html" if p in slug_of else term_iri(p),
                }
                for p in (doc.get("parent_habitats") or [])
            ],
            # Terms upstream linked to this concept without this repo asserting
            # they are the same thing or that one is broader (#99). 48 records
            # carry one and none of them reached the page before.
            "xrefs": [
                {
                    "id": x,
                    "label": label_of.get(x, ""),
                    "href": f"../habitats/{slug_of[x]}.html" if x in slug_of else term_iri(x),
                }
                for x in (doc.get("xrefs") or [])
            ],
            "taxa": [
                {
                    "id": t["taxon_id"],
                    "in_taxonmech": t["taxon_id"] in taxonmech_ids,
                    "label": t.get("taxon_label"),
                    "source": t.get("source", ""),
                    "rank": t.get("rank"),
                    "pool": t.get("candidate_pool"),
                    "corroborated": t.get("corroborated_by") or [],
                }
                for t in taxa[:TAXA_SHOWN]
            ],
            "taxa_total": len(taxa),
            "taxa_truncated": len(taxa) > TAXA_SHOWN,
            # Everything except the seed event: a curator's decisions, which
            # are the part of the history a reader cannot get anywhere else.
            # decisions.tsv is a seeder input, not something the site serves,
            # so before #94 a curated grounding was indistinguishable from a
            # machine-generated one on the page.
            "decisions": [
                {
                    "action": e.get("action", ""),
                    "curator": e.get("curator", ""),
                    "date": (e.get("timestamp") or "")[:10],
                    "changes": e.get("changes", "").replace("[CLASS-level] ", ""),
                    "class_level": "[CLASS-level]" in (e.get("changes") or ""),
                }
                for e in (doc.get("curation_history") or [])
                if e.get("action") != "SEEDED_FROM_SOURCES"
            ],
            "repo_path": str(path.relative_to(REPO_ROOT)),
        }

        (out_dir / "habitats" / f"{slug_of[identifier]}.html").write_text(
            env.get_template("habitat.html").render(r=record, root="../", stats=stats),
            encoding="utf-8",
        )

        by_category[record["category"]].append(
            {
                "vector": "".join("+" if record[key] else "-" for key in ("parents", "xrefs", "synonyms")),
                "label": doc["label"],
                "identifier": identifier,
                "slug": slug_of[identifier],
                "grounding": record["grounding"],
                "path": (
                    attestations[0].get("source_path")
                    or attestations[0].get("source_label", "")
                    if attestations else ""
                ),
                # Same path with the category prefix trimmed. Every row on a
                # category page repeats it — "Host-associated > " 1643 times —
                # and the page it is on already says which category this is
                # (#34). The untrimmed `path` still feeds the search key.
                "short_path": _trim_category_prefix(
                    (
                        attestations[0].get("source_path")
                        or attestations[0].get("source_label", "")
                        if attestations else ""
                    ),
                    record["category"],
                ),
                "assertions": assertions,
                "sources": sources,
            }
        )

        # The term-request list is the individually-examined ungrounded records
        # only. The bulk-swept ones are candidates for it, not members, and
        # conflating them would send curators a list mostly nobody has read.
        if doc.get("grounding_status") == "UNGROUNDED":
            decision = decisions.get(identifier, {})
            depth = (decision.get("review_depth") or "ITEM").upper()
            if doc.get("mapping_status") == "REVIEWED" and depth == "ITEM":
                # Deliberately excluded item reviews are neither requests nor sweeps.
                if identifier in excluded_requests:
                    continue
                # Use the same source-qualified counts as the category pages.
                # this is `build_term_requests.unrequested()`'s population
                # before authored requests are removed, so it is shown and
                # ordered the same way. `counts` is the display string, so the
                # template stays a plain projection like every other field.
                totals = assertions
                term_requests.append(
                    {
                        "label": doc["label"],
                        "identifier": identifier,
                        "slug": slug_of[identifier],
                        "totals": totals,
                        "counts": totals.text(),
                        "sources": sources,
                        "note": decision.get("notes", ""),
                    }
                )
            else:
                swept += 1

    stats.update(
        {
            "grounded": sum(
                v for k, v in grounding_counts.items()
                if k in ("EXACT", "CLOSE", "NARROW", "BROAD")
            ),
            "multi_source": multi_source,
            "term_requests": len(term_requests),
        }
    )
    # What HabitatMech contributes over the ontologies it grounds to. Computed
    # by the report so the site and `just report` cannot disagree about the
    # project's headline claim.
    coverage_rows = []
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from habitatmech.report import COVERAGE_KINDS, _coverage_over_ontologies

        kinds, kind_assertions = _coverage_over_ontologies(records)
        coverage_rows = [
            {"count": kinds[key], "assertions": coverage_text(kind_assertions[key]), "why": why}
            for key, why in COVERAGE_KINDS
        ]
        stats["new_over_envo"] = sum(kinds.values()) - kinds["named_by_envo"]
        stats["novel"] = kinds["unnamed"] + kinds["refines_envo"] + kinds["refines_other"]
    except ImportError:
        stats["new_over_envo"] = 0
        stats["novel"] = 0
    assert stats["seeded"] == status_counts.get("SEEDED", 0)

    groundings = [
        {"name": name, "count": count, "meaning": GROUNDING_MEANING.get(name, "")}
        for name, count in grounding_counts.most_common()
    ]

    categories = [
        {
            "label": name,
            "slug": slugify(name),
            "count": len(items),
            "pct": round(100 * len(items) / len(records)),
            "grounded": sum(1 for i in items if i["grounding"] not in ("UNGROUNDED", "NOT_APPLICABLE")),
            "description": CATEGORY_BLURB.get(name, ""),
        }
        for name, items in sorted(by_category.items(), key=lambda kv: -len(kv[1]))
    ]
    ranks = _category_ranks(by_category)
    category_pages: list[str] = []
    for name, items in sorted(by_category.items(), key=lambda kv: -len(kv[1])):
        for row in items:
            row["rank"] = ranks[row["identifier"]]
        ordered = sorted(items, key=lambda r: r["rank"])
        slug = slugify(name)
        # Paginated because 99% of a category page is its table body, and the
        # biggest was 1641 rows in 461 KB — the likeliest first click from
        # Browse, and by far the heaviest page on the site (#34).
        chunks = [ordered[i:i + CATEGORY_PAGE_SIZE]
                  for i in range(0, len(ordered), CATEGORY_PAGE_SIZE)] or [[]]
        pager = [
            {"n": n, "href": f"{slug}.html" if n == 1 else f"{slug}-{n}.html"}
            for n in range(1, len(chunks) + 1)
        ]
        content_counts = CONTENT.counts(row["vector"] for row in ordered)
        for n, chunk in enumerate(chunks, start=1):
            target = out_dir / "category" / (f"{slug}.html" if n == 1 else f"{slug}-{n}.html")
            target.write_text(
                env.get_template("category.html").render(
                    category=name,
                    description=CATEGORY_BLURB.get(name, ""),
                    records=chunk,
                    total=len(ordered),
                    page=n,
                    pager=pager if len(pager) > 1 else [],
                    index_url=f"{slug}.json",
                    root="../",
                    stats=stats,
                    categories=categories,
                    groundings=groundings,
                    content_counts=content_counts,
                ),
                encoding="utf-8",
            )
            category_pages.append(f"category/{target.name}")
        # A compact index so the filter can still search the WHOLE category
        # rather than only the page in front of you. Fetched on the first
        # keystroke, not on load, so it costs nothing to a reader who browses.
        (out_dir / "category" / f"{slug}.json").write_text(
            json.dumps(
                [[r["label"], r["slug"], r["short_path"], r["grounding"],
                  r["assertions"].text(), ", ".join(r["sources"]), r["vector"], r["rank"]] for r in ordered],
                separators=(",", ":"), ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    (out_dir / "index.html").write_text(
        env.get_template("index.html").render(
            stats=stats, categories=categories, groundings=groundings,
            coverage=coverage_rows, root=""
        ),
        encoding="utf-8",
    )
    (out_dir / "browse.html").write_text(
        env.get_template("browse.html").render(
            stats=stats, categories=categories, groundings=groundings, root="",
            content_counts=CONTENT.counts(row["vector"] for group in by_category.values() for row in group),
        ),
        encoding="utf-8",
    )
    by_identifier = {r["identifier"]: r for r in term_requests}
    (out_dir / "tree.html").write_text(
        env.get_template("tree.html").render(tree_rows=tree_rows), encoding="utf-8")
    (out_dir / "term-requests.html").write_text(
        env.get_template("term_requests.html").render(
            # The shared unit-aware worklist order, so this page and
            # `unrequested()` list the same records in the same order.
            requests=[
                by_identifier[identifier]
                for _totals, _label, identifier in sort_worklist(
                    (r["totals"], r["label"], r["identifier"]) for r in term_requests
                )
            ],
            swept=swept,
            stats=stats,
            root="",
        ),
        encoding="utf-8",
    )
    shutil.copyfile(TEMPLATES_DIR / "style.css", out_dir / "style.css")
    shutil.copyfile(TEMPLATES_DIR / "theme-toggle.js", out_dir / "theme-toggle.js")
    for asset in ("record-facets.css", "record-facets.js"):
        shutil.copyfile(CONTENT_DIR / asset, out_dir / asset)
    # Without this, Pages runs Jekyll over the site and silently drops any path
    # beginning with an underscore — a 404 rather than a visible error. Slugs
    # come from habitat labels, so that is not guaranteed to stay impossible
    # (#32). Written by the renderer so it is reproducible like everything else.
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    # A sitemap matters more here than for a typical project site: the point of
    # publishing is that ontology curators find the term requests and the record
    # pages, and every record page is otherwise reachable only by following a
    # category link — three clicks from the root, with no machine-readable index
    # of the deepest and most numerous content (#36).
    listed = ["index.html", "browse.html", "tree.html", "term-requests.html"]
    listed += category_pages
    listed += [f"habitats/{slug}.html" for slug in sorted(slug_of.values())]
    urls = "\n".join(f"  <url><loc>{SITE_BASE}{page}</loc></url>" for page in listed)
    (out_dir / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    (out_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_BASE}sitemap.xml\n", encoding="utf-8"
    )

    # Redirect stubs for records curation retired. A record page is named
    # slugify(label + identifier), so improving either moves the URL — which is
    # most of what curation does. Without these, every improvement 404s a
    # published address and a content-hashed identifier stops being citable
    # (#54). data/habitats/RETIRED.tsv is rebuilt by `just redirects`.
    retired_written: set[Path] = set()
    retired_path = REPO_ROOT / "data" / "habitats" / "RETIRED.tsv"
    if retired_path.exists():
        with retired_path.open(newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                targets = [
                    {"identifier": t, "label": label_of.get(t, t), "slug": slug_of[t]}
                    for t in row["current_identifiers"].split("|")
                    if t in slug_of
                ]
                if not targets:
                    continue
                if row["retired_slug"] in slug_of.values():
                    # A retired slug that a live record now uses. Overwriting it
                    # would replace a real habitat with a redirect away from
                    # itself; the live record wins and the stub is dropped.
                    continue
                stub = out_dir / "habitats" / f"{row['retired_slug']}.html"
                stub.write_text(
                    env.get_template("redirect.html").render(
                        r={
                            "retired_identifier": row["retired_identifier"],
                            "retired_label": row.get("retired_label") or row["retired_identifier"],
                            "resolved_by": row["resolved_by"],
                            "targets": targets,
                        },
                        root="../", site_base=SITE_BASE, stats=stats,
                    ),
                    encoding="utf-8",
                )
                retired_written.add(stub)

    (out_dir / "404.html").write_text(
        env.get_template("not_found.html").render(root=SITE_BASE, stats=stats),
        encoding="utf-8",
    )

    if text_map is not None:
        (out_dir / "text-map" / "index.html").write_text(
            env.get_template("text_map.html").render(
                root="../", stats=stats, categories=categories, groundings=groundings
            ),
            encoding="utf-8")

    # Remove pages for records that no longer exist. Curation splits records as
    # well as merging them, so the set shrinks too; without this the site keeps
    # serving a page for a habitat the corpus has dropped, and --check reports it
    # as orphaned forever. Same reason the seeder has --prune.
    written = {
        out_dir / "index.html", out_dir / "browse.html", out_dir / "tree.html",
        out_dir / "term-requests.html",
        out_dir / "style.css", out_dir / "theme-toggle.js", out_dir / ".nojekyll",
        out_dir / "sitemap.xml", out_dir / "robots.txt", out_dir / "404.html",
    }
    written |= retired_written
    written |= {out_dir / name for name in ("record-facets.css", "record-facets.js")}
    if text_map is not None:
        written |= {out_dir / "text-map-source" / name
                    for name in ("index.html", "points.json", "manifest.json")}
        written |= {out_dir / "text-map" / name
                    for name in ("index.html", "index.json", "viewer.js", "viewer.css")}
    written |= {out_dir / "habitats" / f"{slug}.html" for slug in slug_of.values()}
    written |= {out_dir / name for name in category_pages}
    written |= {out_dir / "category" / f"{c['slug']}.json" for c in categories}
    pruned = 0
    for existing in sorted(out_dir.rglob("*")):
        if existing.is_file() and existing not in written:
            existing.unlink()
            pruned += 1

    print(f"rendered {len(records)} habitat pages, {len(retired_written)} redirect stubs, "
          f"{len(categories)} categories, {len(term_requests)} term requests"
          + (f", pruned {pruned} stale" if pruned else "")
          + f" -> {out_dir}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=PAGES_DIR)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Render to a temp dir and fail if pages/ differs — the site is "
        "committed, so it can go stale against the corpus exactly as records "
        "could go stale against data/raw/.",
    )
    args = parser.parse_args(argv)

    if not args.check:
        build(args.out)
        return 0

    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "site"
        # This target is private to the check; it has no previous publication to replace.
        with prepare_text_map(REPO_ROOT) as text_map:
            _build(target, text_map)
        stale = []
        for rendered in sorted(target.rglob("*")):
            if rendered.is_dir():
                continue
            committed = PAGES_DIR / rendered.relative_to(target)
            if not committed.exists() or not filecmp.cmp(rendered, committed, shallow=False):
                stale.append(str(rendered.relative_to(target)))
        root_404 = REPO_ROOT / "404.html"
        if not root_404.exists() or root_404.read_bytes() != (target / "404.html").read_bytes():
            stale.append("../404.html")
        extra = [
            str(p.relative_to(PAGES_DIR))
            for p in sorted(PAGES_DIR.rglob("*"))
            if p.is_file() and not (target / p.relative_to(PAGES_DIR)).exists()
        ]
        if stale or extra:
            print(f"pages/ is stale: {len(stale)} differing, {len(extra)} orphaned", file=sys.stderr)
            for name in (stale + extra)[:10]:
                print(f"  {name}", file=sys.stderr)
            print("\nRegenerate with `just render`.", file=sys.stderr)
            return 1
        print("pages/ is in step with the corpus")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
