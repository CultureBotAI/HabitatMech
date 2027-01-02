"""The site is generated, committed, and served — so it can lie or go stale.

These cover the two failure modes that actually happened: the honesty notice
rendering blank on every record page, and a corpus-wide count in a per-page
footer turning any one-record curation change into a 3,192-file diff.
"""

from __future__ import annotations

import re
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts import render_pages


def test_record_content_canary_persists_category_scope_and_vector(monkeypatch, tmp_path):
    import json

    record = {"identifier": "TEST:1", "label": "Example", "mapping_status": "REVIEWED",
              "grounding_status": "EXACT", "parent_habitats": ["TEST:0"],
              "synonyms": [{"synonym_text": "Alternative"}]}
    related = {"identifier": "TEST:2", "label": "Related example", "mapping_status": "REVIEWED",
               "grounding_status": "EXACT", "xrefs": ["TEST:1"]}
    records = [(render_pages.REPO_ROOT / "example.yaml", record),
               (render_pages.REPO_ROOT / "related.yaml", related)]
    monkeypatch.setattr(render_pages, "load_records", lambda: records)
    out = tmp_path / "site"
    render_pages._build(out, None)
    rows = json.loads((out / "category/other.json").read_bytes())
    assert {r[0]: r[6] for r in rows} == {"Example": "+-+", "Related example": "-+-"}
    for row in rows:
        detail = (out / "habitats" / (row[1] + ".html")).read_text()
        for state, title in zip(row[6], ("Broader habitats", "Related terms", "Also called"), strict=True):
            assert (f"<h2>{title}</h2>" in detail) == (state == "+")
    category = (out / "category/other.html").read_text()
    assert 'data-vector="+-+"' in category and "+Parent −Term +Alias" in category
    assert 'data-vector="-+-"' in category and "−Parent +Term −Alias" in category
    for page in (category, (out / "browse.html").read_text()):
        assert page.count(">Recorded (1)</option>") == 3
        assert page.count(">Not recorded (1)</option>") == 3
    for asset in ("record-facets.css", "record-facets.js"):
        assert (out / asset).read_bytes() == (render_pages.CONTENT_DIR / asset).read_bytes()


def test_site_is_in_step_with_the_corpus():
    """pages/ is committed, so it drifts exactly as records could drift from
    data/raw/. Same gate as verify-corpus, for the site."""
    assert render_pages.main(["--check"]) == 0, "pages/ is stale; run `just render`"


def test_failed_page_generation_preserves_published_map_and_record_routes(tmp_path, monkeypatch):
    pages = tmp_path / "other-volume" / "pages"
    public_alias = tmp_path / "public"
    public_alias.symlink_to(pages, target_is_directory=True)
    monkeypatch.setattr(render_pages, "PAGES_DIR", pages)
    monkeypatch.setattr(render_pages, "REPO_ROOT", tmp_path)
    files = ("text-map-source/points.json", "text-map-source/manifest.json", "text-map/index.json",
             "text-map/viewer.js", "text-map/index.html", "index.html", "habitats/habitat.html", "404.html")
    for name in files:
        path = pages / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("old " + name)
    root_404 = tmp_path / "404.html"
    root_404.write_text("old 404.html")
    orphan = pages / "orphan.html"
    orphan.write_text("stale")

    def changing_bundle(out, _assets):
        for name in files[:4]:
            path = out / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("new " + name)
        return "new map coverage"

    ready = SimpleNamespace(source=tmp_path / "bundle", inputs=tmp_path / "inputs",
                            stage_viewer=changing_bundle)
    monkeypatch.setattr(render_pages, "prepare_text_map", lambda _: nullcontext(ready))
    monkeypatch.setattr(render_pages, "load_records", lambda: [])
    with pytest.raises(SystemExit, match="no records"):
        render_pages.main(["--out", str(public_alias)])
    assert [(pages / name).read_text() for name in files] == ["old " + name for name in files]
    assert orphan.exists() and root_404.read_text() == "old 404.html"

    def successful_render(out, text_map):
        text_map.stage_viewer(out, None)
        for name in files[4:]:
            path = out / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("new " + name)

    monkeypatch.setattr(render_pages, "_build", successful_render)
    lock = pages.parent / ".pages-install.lock"
    lock.mkdir()
    with pytest.raises(RuntimeError, match="another site installation"):
        render_pages.main(["--out", str(public_alias)])
    assert orphan.exists() and root_404.read_text() == "old 404.html"
    lock.rmdir()
    # A failure installing the root 404 occurs after swapping the site directories.
    replace = Path.replace

    def fail_root_copy(path, target):
        if target == root_404:
            assert path.parent.parent == root_404.parent
            raise OSError("unable to install root 404")
        return replace(path, target)

    with monkeypatch.context() as failure:
        failure.setattr(Path, "replace", fail_root_copy)
        with pytest.raises(OSError, match="root 404"):
            render_pages.main(["--out", str(public_alias)])
    assert [(pages / name).read_text() for name in files] == ["old " + name for name in files]
    assert orphan.exists() and root_404.read_text() == "old 404.html"
    assert render_pages.main(["--out", str(public_alias)]) == 0
    assert public_alias.is_symlink() and not orphan.exists()
    assert [(pages / name).read_text() for name in files] == ["new " + name for name in files]
    assert root_404.read_text() == "new 404.html"

    original_rename = Path.rename

    def fail_restore(path, target):
        if path.name.endswith("-previous") and target == pages:
            raise OSError("unable to restore backup")
        return original_rename(path, target)

    with monkeypatch.context() as failure:
        failure.setattr(Path, "replace", fail_root_copy)
        failure.setattr(Path, "rename", fail_restore)
        with pytest.raises(OSError, match="restore backup"):
            render_pages.build(public_alias)
    assert lock.is_dir() and not pages.exists()
    backup, = pages.parent.glob(".pages-render-*-previous")
    assert (backup / "index.html").read_text() == "new index.html"
    with pytest.raises(RuntimeError, match="another site installation"):
        render_pages.build(public_alias)


def test_build_refuses_symlink_alias_of_repository_root(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    root.mkdir()
    alias = tmp_path / "alias"
    alias.symlink_to(root, target_is_directory=True)
    monkeypatch.setattr(render_pages, "REPO_ROOT", alias)
    for target in (root, alias, root.parent):
        with pytest.raises(ValueError, match="unsafe site build destination"):
            render_pages.build(target)


def test_render_refuses_destination_containing_a_checkout(tmp_path):
    nested = tmp_path / "some-pull-request"
    nested.mkdir()
    gitfile = nested / ".git"
    gitfile.write_text("gitdir: /fixture")
    with pytest.raises(ValueError, match="contains a Git checkout"):
        render_pages.main(["--out", str(tmp_path)])
    assert gitfile.read_text() == "gitdir: /fixture"


def test_term_request_site_honors_shared_exclusions(monkeypatch, tmp_path):
    from scripts import build_term_requests

    records = []
    decisions = {}
    for key, status, depth in (
        ("excluded", "REVIEWED", "ITEM"),
        ("eligible", "REVIEWED", "ITEM"),
        ("swept", "REVIEWED", "CLASS"),
        ("seeded", "SEEDED", "ITEM"),
    ):
        identifier = f"habitatmech:TEST.{key}"
        records.append((render_pages.REPO_ROOT / f"data/habitats/{key}.yaml", {
            "identifier": identifier, "label": key,
            "grounding_status": "UNGROUNDED", "mapping_status": status,
        }))
        decisions[identifier] = {"review_depth": depth}
    exclusions = tmp_path / "excluded.tsv"
    exclusions.write_text(
        "identifier\tlabel\twhy_not_a_term_request\n"
        "habitatmech:TEST.excluded\texcluded\tExisting ontology candidate.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(build_term_requests, "EXCLUDED_TSV", exclusions)
    monkeypatch.setattr(render_pages, "load_records", lambda: records)
    monkeypatch.setattr(render_pages, "load_decisions", lambda: decisions)
    out = tmp_path / "site"
    render_pages._build(out, None)
    page = (out / "term-requests.html").read_text(encoding="utf-8")
    links = re.findall(r'href="habitats/([^"]+)"', page)
    assert links == ["eligible-habitatmech-test-eligible.html"]
    assert "2 further ungrounded records" in page
    assert (out / "habitats/excluded-habitatmech-test-excluded.html").is_file()
    assert [row[2] for row in build_term_requests.unrequested(
        {doc["identifier"]: doc for _, doc in records}, set(), decisions
    )] == ["habitatmech:TEST.eligible"]


def test_pastry_pending_candidates_are_not_a_new_term_request(repo_root):
    from scripts import build_term_requests

    identifier = "habitatmech:GOLD.d6e78c89e8"
    reason = build_term_requests.excluded()[identifier]
    assert "FOODON:00005804" in reason
    assert "#1694" in reason
    page = (repo_root / "pages/term-requests.html").read_text(encoding="utf-8")
    assert "pastry-habitatmech-gold-d6e78c89e8.html" not in page


def test_every_landing_stat_is_a_link_to_a_matching_view(repo_root):
    landing = (repo_root / "src/habitatmech/templates/index.html").read_text(
        encoding="utf-8"
    )

    # `.stat` since the landing top adopted the hero shape the other Mechs use;
    # the property is unchanged -- a stat that is not a link is a number the
    # reader cannot act on.
    assert '<div class="stat"><b>' not in landing
    assert landing.count('<a class="stat" href=') == 6
    for target in (
        "browse.html",
        "index.html#grounding-status",
        "index.html#source-corroboration",
        "index.html#review-status",
        "index.html#novelty",
    ):
        assert f'href="{target}"' in landing
    assert landing.count('href="index.html#novelty"') == 2
    assert (
        '<a class="stat" href="term-requests.html"><b>{{ stats.novel }}'
        not in landing
    )


def _footer(path) -> str:
    match = re.search(r"<footer.*?</footer>", path.read_text(encoding="utf-8"), re.S)
    assert match, f"no footer in {path}"
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>", "", match.group(0)))


def test_record_pages_carry_the_unreviewed_warning(repo_root):
    """The notice exists because a clean layout makes machine-generated data look
    authoritative. It was rendering as " of 3192 records are machine-generated"
    on all 3,192 record pages, because stats were computed after they were
    written (#31) — blank in precisely the place it is most needed."""
    pages = sorted((repo_root / "pages" / "habitats").glob("*.html"))
    assert pages, "no record pages rendered"
    for path in pages[:50]:
        text = _footer(path)
        assert "Workflow status does not establish human review" in text
        assert "SEEDED as a starting point, not a citable claim" in text
        assert not re.search(r"(?<![\d]) of \d+ records", text), (
            f"{path.name}: footer has an unfilled count — stats were read before "
            "they were computed"
        )


def test_record_pages_carry_no_corpus_wide_counts(repo_root):
    """A mutable corpus-wide number in a per-page footer means every curation
    change rewrites all 3,192 pages, and pages/ is committed. Keep the counts on
    the overview, where one page changes instead."""
    total = len(list((repo_root / "data" / "habitats").rglob("*.yaml")))
    for path in sorted((repo_root / "pages" / "habitats").glob("*.html"))[:50]:
        assert str(total) not in _footer(path), (
            f"{path.name}: footer embeds a corpus-wide count, which churns the "
            "whole site on any corpus change"
        )


def test_xrefs_without_resolvable_iris_render_as_plain_text(repo_root):
    """Unknown xref CURIE prefixes have no external IRI, so they must not become
    invalid ``href="None"`` links on generated record pages (#246)."""
    pages = sorted((repo_root / "pages" / "habitats").glob("*.html"))
    assert pages, "no record pages rendered"
    offenders = [
        str(path.relative_to(repo_root))
        for path in pages
        if 'href="None"' in path.read_text(encoding="utf-8")
    ]
    assert not offenders


def test_ceph_xrefs_render_to_obo_purls():
    assert render_pages.term_iri("CEPH:0000001") == "http://purl.obolibrary.org/obo/CEPH_0000001"
    assert render_pages.term_iri("HAO:0000369") == "http://purl.obolibrary.org/obo/HAO_0000369"


def test_solid_animal_waste_evidence_link_has_exact_query(repo_root):
    page = repo_root / "pages/habitats/solid-animal-waste-habitatmech-bacdive-a862e7c17e.html"
    hrefs = re.findall(r'href="([^"]+)"', page.read_text(encoding="utf-8"))
    source = "https://www.ars.usda.gov/research/publications/publication/?seqNo115=163878"
    assert [href for href in hrefs if "ars.usda.gov" in href] == [source]


def test_record_pages_render_curated_causal_graphs(repo_root):
    expected = {
        "hypersaline-water-envo-00002012.html": (
            "Hypersaline osmoadaptation",
            "salinity_reduces_water_activity",
            "PMID:29529204",
        ),
        "compost-envo-00002170.html": (
            "Aerobic thermophilic decomposition",
            "oxygen_enables_solid_state_biodegradation",
            "PMID:16454493",
        ),
        "waste-water-envo-00002001.html": (
            "Wastewater organic-nitrogen biotreatment",
            "denitrifiers_perform_denitrification",
            "PMID:18811652",
        ),
        "building-envo-00000073.html": (
            "Study-scoped microbial dispersal and surface succession in buildings",
            "ventilation_introduces_outdoor_air",
            "PMID:23621155",
        ),
        "bioreactor-envo-00002123.html": (
            "Bioreactor feed dilution biomass selection",
            "methanogenic_archaea_produce_methane",
            "PMID:24246480",
        ),
        "biofilm-envo-00002034.html": (
            "Biofilm EPS gradient structuring",
            "gradients_drive_heterogeneity",
            "PMID:35149841",
        ),
        "fresh-water-envo-00002011.html": (
            "Freshwater hypoosmotic response",
            "freshwater_has_low_osmotic_pressure",
            "DOI:10.1085/jgp.201411296",
        ),
        "brackish-water-envo-00002019.html": (
            "Brackish water salinity-transition osmoregulation",
            "transport_enables_compatible_solutes",
            "PMID:21663439",
        ),
        "aquatic-biome-envo-00002030.html": (
            "Aquatic biome light-redox carbon cycling",
            "redox_gradients_select_anaerobic_metabolism",
            "PMID:18497287",
        ),
        "liquid-water-envo-00002006.html": (
            "Liquid water planktonic solute foraging",
            "gradients_select_chemotactic_motility",
            "PMID:23204367",
        ),
        "intestine-environment-envo-2100002.html": (
            "Intestinal anaerobic glycan fermentation",
            "beta_oxidation_limits_luminal_oxygen",
            "PMID:29902436",
        ),
        "root-nodule-envo-01000164.html": (
            "Root nodule symbiotic nitrogen fixation",
            "low_oxygen_enables_nitrogenase",
            "PMID:31655741",
        ),
        "sludge-envo-00002044.html": (
            "Sludge floc oxygen partitioning",
            "floc_matrix_generates_oxygen_gradients",
            "PMID:12827702",
        ),
        "plant-associated-environment-envo-01001001.html": (
            "Plant root exudate microbiome assembly",
            "plant_roots_release_exudates",
            "PMID:32788714",
        ),
        "fungi-associated-environment-envo-01001041.html": (
            "Fungi-associated hyphae mycosphere dispersal",
            "flagellar_motility_drives_dispersal",
            "PMID:16047804",
        ),
        "leaf-po-0025034.html": (
            "Leaf phyllosphere water-nutrient stress",
            "surface_water_controls_sugar_flux",
            "PMID:14665692",
        ),
        "milk-uberon-0001913.html": (
            "Milk carbohydrate lactic-acid assembly",
            "oligosaccharide_catabolism_releases_organic_acids",
            "PMID:19033196",
        ),
        "soil-envo-00001998.html": (
            "Soil pore organic-matter microhabitats",
            "soil_contains_pore_network",
            "PMID:23055998",
        ),
        "forest-soil-envo-00002261.html": (
            "Forest soil root-litter fungal cycling",
            "saprotrophs_contribute_to_guild_competition",
            "PMID:29880913",
        ),
        "forested-area-envo-00000111.html": (
            "Forested area tree litter deadwood mosaic",
            "forest_bacteria_contribute_to_decomposition",
            "PMID:33436515",
        ),
        "plant-litter-envo-01000628.html": (
            "Plant litter lignocellulose decomposition",
            "decomposing_litter_selects_cellulolytic_bacteria",
            "PMID:27543318",
        ),
        "terrestrial-biome-envo-00000446.html": (
            "Terrestrial biome root-litter soil pulses",
            "soil_pores_structure_water_films",
            "DOI:10.1146/annurev-ecolsys-110617-062614",
        ),
        "peat-soil-envo-00005774.html": (
            "Peat soil acidic methane cycling",
            "methane_oxidation_feeds_sphagnum_photosynthesis",
            "PMID:16121180",
        ),
        "agricultural-soil-envo-00002259.html": (
            "Agricultural nitrogen nitrification loss",
            "agriculture_controls_fertilizer_inputs",
            "PMID:31543867",
        ),
        "sea-water-envo-00002149.html": (
            "Seawater DOM oligotrophic uptake",
            "seawater_contains_dom",
            "PMID:34010286",
        ),
        "marine-water-body-envo-00001999.html": (
            "Marine water body biological carbon pump",
            "dark_ocean_hosts_remineralization",
            "DOI:10.1038/ngeo1921",
        ),
        "hydrothermal-vent-envo-00000215.html": (
            "Hydrothermal vent redox chemolithoautotrophy",
            "hydrogen_oxidation_fuels_carbon_fixation",
            "PMID:29891698",
        ),
        "hot-spring-envo-00000051.html": (
            "Hot spring thermophile chemolithoautotrophy",
            "hydrogen_fuels_hot_spring_primary_production",
            "PMID:15671178",
        ),
        "deep-marine-sediment-envo-00002113.html": (
            "Deep marine sediment sulfate-methane transition",
            "aom_consumes_methane",
            "PMID:11034209",
        ),
        "marine-sediment-envo-03000033.html": (
            "Marine sediment sulfate sulfur cycling",
            "sulfide_selects_sulfur_oxidizers",
            "PMID:31105660",
        ),
        "sediment-envo-00002007.html": (
            "Sediment porewater redox ladder",
            "redox_zonation_orders_electron_acceptors",
            "PMID:31388058",
        ),
        "grassland-soil-envo-00005750.html": (
            "Grassland soil root drought carbon pulses",
            "drought_followed_by_rewetting",
            "PMID:35762785",
        ),
        "groundwater-envo-01001004.html": (
            "Groundwater subsurface fermentation and redox handoffs",
            "subsurface_aquifer_hosts_ultra_small_candidate_phyla",
            "PMID:26121419",
        ),
    }

    for filename, needles in expected.items():
        html = (repo_root / "pages" / "habitats" / filename).read_text(
            encoding="utf-8"
        )
        for needle in needles:
            assert needle in html


def test_nojekyll_is_present(repo_root):
    """Without it, Pages runs Jekyll and silently drops paths beginning with an
    underscore — a 404 rather than an error anyone sees (#32)."""
    assert (repo_root / "pages" / ".nojekyll").exists()


def test_every_retired_url_resolves_to_a_live_record(repo_root):
    """A record page is named after its label and identifier, so improving
    either moves the URL — which is most of what curation does. RETIRED.tsv is
    what keeps the old address resolving; a row pointing at a record that no
    longer exists is a 404 with extra steps (#54)."""
    import csv

    import yaml

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    if not retired.exists():
        return
    live = set()
    for path in (repo_root / "data" / "habitats").rglob("*.yaml"):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(doc, dict) and "identifier" in doc:
            live.add(doc["identifier"])
    with retired.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    assert rows, "no retired URLs recorded"
    dangling = [
        (r["retired_slug"], t)
        for r in rows
        for t in r["current_identifiers"].split("|")
        if t not in live
    ]
    assert not dangling, f"retired URLs pointing at records that do not exist: {dangling[:5]}"


def test_every_retired_slug_has_one_unambiguous_row(repo_root):
    """Duplicate map rows can disagree about the destination or page title."""
    import csv

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    with retired.open(newline="", encoding="utf-8") as fh:
        slugs = [row["retired_slug"] for row in csv.DictReader(fh, delimiter="\t")]
    assert len(slugs) == len(set(slugs)), "RETIRED.tsv contains duplicate slugs"


def test_a_retired_slug_never_shadows_a_live_record(repo_root):
    """Writing a stub at a filename a live record uses would replace a real
    habitat with a redirect away from itself."""
    import csv

    import yaml

    from scripts.render_pages import slugify

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    if not retired.exists():
        return
    live_slugs = set()
    for path in (repo_root / "data" / "habitats").rglob("*.yaml"):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(doc, dict) and "identifier" in doc:
            live_slugs.add(slugify(f"{doc['label']}-{doc['identifier']}"))
    with retired.open(newline="", encoding="utf-8") as fh:
        collisions = [
            r["retired_slug"] for r in csv.DictReader(fh, delimiter="\t")
            if r["retired_slug"] in live_slugs
        ]
    assert not collisions, f"retired slugs shadowing live records: {collisions[:5]}"


def test_dead_page_identifier_survives_a_label_with_parentheses(repo_root):
    """A dead page's identifier is recovered from its meta description, which
    reads "{label} ({identifier}): ...". 37 records have a label containing its
    own parentheses — `Mixotrophic (MNF)`, `Rock-dwelling (endoliths)` — and a
    non-greedy leading match captures those instead. That would silently drop
    the redirect, which is the 404 this exists to prevent (#60)."""

    from scripts.build_redirects import _CURIE, _DESC_ID, _META_DESC

    def parse(desc: str) -> str:
        html = f'<meta name="description" content="{desc}">'
        match = _META_DESC.search(html)
        for m in reversed(list(_DESC_ID.finditer(match.group(1)))):
            if _CURIE.match(m.group(1).strip()):
                return m.group(1).strip()
        return ""

    assert parse("soil (ENVO:00001998): a microbial habitat.") == "ENVO:00001998"
    assert parse(
        "Rock-dwelling (endoliths) (habitatmech:GOLD.abc1234567): a habitat."
    ) == "habitatmech:GOLD.abc1234567"
    assert parse("Mixotrophic (MNF) (habitatmech:GOLD.0123456789): x.") == \
        "habitatmech:GOLD.0123456789"
    # A description with no identifier must yield nothing rather than guessing.
    assert parse("just some (prose) here.") == ""


def test_split_stubs_assert_no_canonical(repo_root):
    """A split stub deliberately declines to pick a target; asserting a
    canonical would tell search engines the opposite (#61)."""
    import csv

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    pages = repo_root / "pages" / "habitats"
    if not retired.exists() or not pages.exists():
        return
    with retired.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            stub = pages / f"{row['retired_slug']}.html"
            if not stub.exists():
                continue
            html = stub.read_text(encoding="utf-8")
            if len(row["current_identifiers"].split("|")) > 1:
                assert "canonical" not in html, f"{stub.name} claims a canonical for a split"
                assert "http-equiv" not in html, f"{stub.name} auto-redirects a split"


def test_single_target_stubs_have_live_canonical_urls(repo_root):
    """A site base already ending in ``/pages/`` must not have ``pages/``
    appended again. The timed redirect can still work while the canonical URL
    sent to search engines points at a 404, so check both independently."""
    import csv

    import yaml

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    pages = repo_root / "pages" / "habitats"
    if not retired.exists() or not pages.exists():
        return
    live_slugs = {}
    for path in (repo_root / "data" / "habitats").rglob("*.yaml"):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(doc, dict) and "identifier" in doc:
            live_slugs[doc["identifier"]] = render_pages.slugify(
                f"{doc['label']}-{doc['identifier']}"
            )
    checked = 0
    with retired.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if len(row["current_identifiers"].split("|")) != 1:
                continue
            stub = pages / f"{row['retired_slug']}.html"
            if not stub.exists():
                continue
            html = stub.read_text(encoding="utf-8")
            match = re.search(r'<link rel="canonical" href="([^"]+)">', html)
            assert match, f"{stub.name} has no canonical URL"
            canonical = match.group(1)
            identifier = row["current_identifiers"]
            expected = f"{render_pages.SITE_BASE}habitats/{live_slugs[identifier]}.html"
            assert canonical == expected, (
                f"{stub.name} canonical does not match {identifier}: "
                f"expected {expected}, got {canonical}"
            )
            assert "/pages/pages/" not in canonical, (
                f"{stub.name} duplicates the site path in its canonical URL: {canonical}"
            )
            target = canonical.removeprefix(render_pages.SITE_BASE)
            assert (repo_root / "pages" / target).exists(), (
                f"{stub.name} canonical points at a missing generated page: {canonical}"
            )
            checked += 1
    assert checked, "no single-target redirect stubs were checked"


def test_label_change_stubs_do_not_claim_the_record_was_retired(repo_root):
    """A label move keeps the identifier live, so its redirect must not use
    the merge/reground copy that says the record no longer exists."""
    import csv

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    pages = repo_root / "pages" / "habitats"
    checked = 0
    with retired.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["resolved_by"] != "label_changed":
                continue
            stub = pages / f"{row['retired_slug']}.html"
            html = stub.read_text(encoding="utf-8")
            assert "is no longer a record of its own" not in html
            assert "is still a live record" in html
            assert row["retired_identifier"] in html
            checked += 1
    assert checked, "no label-change redirect stubs were checked"


def test_merged_single_target_stubs_still_explain_identity_retirement(repo_root):
    """Reason-aware label copy must not soften redirects for records whose
    source concepts really were merged into a different identity."""
    import csv

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    pages = repo_root / "pages" / "habitats"
    with retired.open(newline="", encoding="utf-8") as fh:
        rows = [
            row for row in csv.DictReader(fh, delimiter="\t")
            if row["resolved_by"] != "label_changed"
            and len(row["current_identifiers"].split("|")) == 1
        ]
    assert rows, "no merged single-target redirect stubs were checked"
    for row in rows:
        html = (pages / f"{row['retired_slug']}.html").read_text(encoding="utf-8")
        assert "is no longer a record of its own" in html


def test_not_applicable_guidance_does_not_reject_hosts(repo_root):
    guidance = render_pages.GROUNDING_MEANING["NOT_APPLICABLE"]
    assert "host taxon" not in guidance.lower()
    assert "disease" in guidance.lower() and "quality" in guidance.lower()
    homepage = (repo_root / "pages" / "index.html").read_text(encoding="utf-8")
    assert "Not a habitat at all — a host taxon" not in homepage


def test_every_stub_on_disk_has_a_row_in_the_map(repo_root):
    """A stub with no row is one the next render will prune, turning a working
    redirect back into a 404. That is how the map decayed: it was rebuilt from
    page deletions, and writing a stub replaces the page rather than deleting
    it, so the evidence disappeared one commit later (#64)."""
    import csv
    import re

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    pages = repo_root / "pages" / "habitats"
    if not retired.exists() or not pages.exists():
        return
    with retired.open(newline="", encoding="utf-8") as fh:
        mapped = {r["retired_slug"] for r in csv.DictReader(fh, delimiter="\t")}
    stubs = {
        p.stem for p in pages.glob("*.html")
        if re.search(r"has moved — HabitatMech", p.read_text(encoding="utf-8"))
    }
    assert stubs, "no redirect stubs rendered"
    orphaned = sorted(stubs - mapped)
    assert not orphaned, f"stubs with no row in RETIRED.tsv: {orphaned[:5]}"


def test_consecutive_label_change_and_merge_preserve_both_urls(repo_root):
    """A label-change redirect remains public after its target is merged.

    The sponge concept exercised this exact two-release chain during #158:
    first its authored label moved the page, then duplicate-concept curation
    retired the identifier. Dropping the first stub would turn a URL published
    on main back into a 404.
    """
    import csv

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    with retired.open(newline="", encoding="utf-8") as fh:
        rows = {
            row["retired_slug"]: row
            for row in csv.DictReader(fh, delimiter="\t")
        }
    expected_target = "habitatmech:GOLD.64acf9132c"
    for slug in (
        "sponge-habitatmech-gold-affd2445ea",
        "sponge-associated-environment-habitatmech-gold-affd2445ea",
    ):
        assert rows[slug]["current_identifiers"] == expected_target
        assert (repo_root / "pages" / "habitats" / f"{slug}.html").exists()


def test_carry_forward_does_not_read_the_rendered_stubs(repo_root, monkeypatch):
    """Which redirects are live is read from the map, never from page wording.

    It was read from page wording once: a `git grep` for the literal
    "has moved — HabitatMech", which duplicates `redirect.html`'s title block.
    Rewording that title made the grep match nothing, and the carry-forward then
    dropped a published URL *silently* — 138 rows to 137, losing exactly the one
    #159 exists to save, with `just redirects` writing the smaller file without
    complaint (#162).

    The sponge test above catches that, but only as a KeyError on two hardcoded
    slugs. This pins the mechanism instead: no page content may reach the
    decision, so no amount of template editing can shrink the map.
    """
    import csv
    import sys

    sys.path.insert(0, str(repo_root / "scripts"))
    import build_redirects

    real_git = build_redirects.git

    def no_page_reads(*args: str, **kwargs) -> str:
        assert "grep" not in args, (
            "committed_redirect_slugs is reading rendered pages again; a "
            "template reword would silently drop published redirects (#162)"
        )
        return real_git(*args, **kwargs)

    monkeypatch.setattr(build_redirects, "git", no_page_reads)
    live = build_redirects.committed_redirect_slugs()

    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    with retired.open(newline="", encoding="utf-8") as fh:
        mapped = {r["retired_slug"] for r in csv.DictReader(fh, delimiter="\t")}
    assert live, "no committed redirects found — the carry-forward is inert"
    # Append-only, not equality. The working map GAINS a row every time a
    # curator retires a URL, and asserting equality failed on that ordinary loop
    # while printing `live - mapped` — an empty set — as the explanation (#177).
    lost = sorted(live - mapped)
    assert not lost, f"published redirects dropped by a rebuild: {lost[:5]}"


LIVE_ID = "habitatmech:GOLD.aaaaaaaaaa"
LIVE_SLUG = "live-habitat-habitatmech-gold-aaaaaaaaaa"
RELABELLED_SLUG = "old-label-habitatmech-gold-aaaaaaaaaa"
ORPHAN_SLUG = "gone-habitat-habitatmech-gold-bbbbbbbbbb"


def _miniature_world(monkeypatch, tmp_path, retractions: str = ""):
    """Stand `build()` up on a two-URL corpus instead of the real one.

    A full build walks 3300 records and the whole page history and takes ~45
    seconds, which is too slow to run once per retraction case — and the cases
    are about control flow, not about the corpus. Every collaborator is
    replaced; `load_retractions`, `slug_for` and `build` itself are the real
    ones, which is the point.

    The world holds exactly two dead URLs, one per code path that has to honour
    a retraction: `RELABELLED_SLUG`, which the derivation loop regenerates from
    the live record on every run, and `ORPHAN_SLUG`, a carried-forward row whose
    target no longer exists anywhere — the case that makes `build` raise.
    """
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    import build_redirects

    live = {
        "identifier": LIVE_ID,
        "label": "Live habitat",
        "source_attestations": [{"source_id": "gold.ecosystem:1"}],
    }
    monkeypatch.setattr(
        build_redirects, "load_corpus",
        lambda: ({LIVE_ID: live}, {"gold.ecosystem:1": LIVE_ID}))
    monkeypatch.setattr(build_redirects, "retired_record_details", lambda: ({}, {}))
    monkeypatch.setattr(
        build_redirects, "ever_published_slugs",
        lambda: {LIVE_SLUG, RELABELLED_SLUG, ORPHAN_SLUG})
    monkeypatch.setattr(build_redirects, "retired_map_history", lambda: {
        ORPHAN_SLUG: {
            "retired_slug": ORPHAN_SLUG,
            "retired_identifier": "habitatmech:GOLD.bbbbbbbbbb",
            "retired_label": "Gone habitat",
            "current_identifiers": "habitatmech:GOLD.cccccccccc",
            "resolved_by": "source_concepts_merged",
        },
    })
    monkeypatch.setattr(
        build_redirects, "committed_redirect_slugs", lambda: {ORPHAN_SLUG})

    path = tmp_path / "redirects_retracted.tsv"
    path.write_text(
        "retired_slug\tcurator\tdate\twhy_retracted\n" + retractions,
        encoding="utf-8")
    monkeypatch.setattr(build_redirects, "RETRACTED_PATH", path)
    return build_redirects


def test_a_retraction_withdraws_a_redirect_the_rebuild_would_regenerate(
        monkeypatch, tmp_path):
    """The escape hatch #178 said did not exist.

    Deleting a row from RETIRED.tsv never retracted anything: the builder reads
    the COMMITTED map, so the row came back on the next `just redirects` and
    `--check` called the edited file stale in between. Both halves are asserted
    here from one world — the redirect is regenerated without a retraction row
    and gone with one.
    """
    # The orphan is retracted in BOTH builds; it is the other test's subject and
    # would otherwise raise here before the row under test is reached.
    baseline = f"{ORPHAN_SLUG}\tcurator\t2026-08-25\tNot this test's subject.\n"

    build_redirects = _miniature_world(monkeypatch, tmp_path, baseline)
    before = {row["retired_slug"] for row in build_redirects.build()}
    assert RELABELLED_SLUG in before, (
        "fixture is inert: the derivation loop is not producing the row a "
        "retraction is supposed to remove")

    build_redirects = _miniature_world(
        monkeypatch, tmp_path, baseline
        + f"{RELABELLED_SLUG}\tcurator\t2026-08-25\tPointed at the wrong habitat.\n")
    after = {row["retired_slug"] for row in build_redirects.build()}
    assert RELABELLED_SLUG not in after
    assert before - after == {RELABELLED_SLUG}, (
        "a retraction removed more than the row it names")


def test_a_retraction_can_withdraw_a_carried_forward_redirect_with_no_live_target(
        monkeypatch, tmp_path):
    """The carry-forward is checked BEFORE the target is resolved, deliberately.

    A redirect whose targets have all died is exactly the one a curator needs to
    withdraw, and that path raises rather than returning a row — so a retraction
    applied afterwards would never be reached.
    """
    import pytest

    build_redirects = _miniature_world(monkeypatch, tmp_path)
    with pytest.raises(SystemExit, match="cannot carry forward"):
        build_redirects.build()

    build_redirects = _miniature_world(
        monkeypatch, tmp_path,
        f"{ORPHAN_SLUG}\tcurator\t2026-08-25\tThe concept was never absorbed.\n")
    assert ORPHAN_SLUG not in {r["retired_slug"] for r in build_redirects.build()}


def test_retracting_a_slug_that_was_never_published_is_an_error(monkeypatch, tmp_path):
    """A tombstone is a claim that a URL exists; a typo silently retracts nothing.

    Checked against every page the branch has ever held rather than against this
    run's rows, because a retraction stops the slug being generated — a check
    against the current rows would start failing the moment it took effect.
    """
    import pytest

    build_redirects = _miniature_world(
        monkeypatch, tmp_path,
        "live-habitat-habitatmech-gold-typo\tcurator\t2026-08-25\tOops.\n")
    with pytest.raises(SystemExit, match="never contained"):
        build_redirects.build()


def test_a_retraction_must_say_who_and_why(monkeypatch, tmp_path):
    """Unpublishing a citable URL returns it to a 404. That needs an author and a
    reason on the record, like every other decision in curation/."""
    import pytest

    for row in (f"{RELABELLED_SLUG}\t\t2026-08-25\tNo curator.\n",
                f"{RELABELLED_SLUG}\tcurator\t2026-08-25\t\n"):
        build_redirects = _miniature_world(monkeypatch, tmp_path, row)
        with pytest.raises(SystemExit, match="needs a"):
            build_redirects.load_retractions()

    build_redirects = _miniature_world(
        monkeypatch, tmp_path,
        f"{RELABELLED_SLUG}\tcurator\t2026-08-25\tOnce.\n"
        f"{RELABELLED_SLUG}\tcurator\t2026-08-25\tTwice.\n")
    with pytest.raises(SystemExit, match="retracted twice"):
        build_redirects.load_retractions()

    build_redirects = _miniature_world(
        monkeypatch, tmp_path, "\tcurator\t2026-08-25\tSlug left blank.\n")
    with pytest.raises(SystemExit, match="names no URL"):
        build_redirects.load_retractions()


def test_a_tab_in_the_reason_fails_instead_of_truncating_it(monkeypatch, tmp_path):
    """The file exists so an unpublished URL has a stated justification. A tab
    anywhere in why_retracted sent the tail of the reason to DictReader's
    unnamed overflow key and the retraction proceeded on a fragment — the three
    required-column checks all pass, because what survives is non-empty (#195).

    A tab in prose is what a spreadsheet paste produces, so this is a curator
    typo, not an exotic input.
    """
    import pytest

    build_redirects = _miniature_world(
        monkeypatch, tmp_path,
        f"{RELABELLED_SLUG}\tcurator\t2026-08-25\tReason with a\tstray tab.\n")
    with pytest.raises(SystemExit, match="contains a tab"):
        build_redirects.load_retractions()

    # The overflow key holds a LIST, so it is rejected before anything iterates
    # row.values() — otherwise the blank-line guard raises AttributeError on it.
    build_redirects = _miniature_world(
        monkeypatch, tmp_path, "\t\t\t\tstray tab on an otherwise blank row\n")
    with pytest.raises(SystemExit, match="contains a tab"):
        build_redirects.load_retractions()


def test_retracting_a_live_records_own_url_is_an_error(monkeypatch, tmp_path):
    """`published` includes pages that still exist, so the never-published guard
    lets this through — but `build` only ever emits slugs that are NOT live, so
    no row can match one. A curator naming the new URL instead of the old one
    would otherwise get a clean run and no retraction (#188)."""
    import pytest

    build_redirects = _miniature_world(
        monkeypatch, tmp_path,
        f"{LIVE_SLUG}\tcurator\t2026-08-25\tNamed the wrong end of the move.\n")
    with pytest.raises(SystemExit, match="live record's own page"):
        build_redirects.build()


def test_a_retraction_row_is_permanent_for_a_regenerated_redirect(
        monkeypatch, tmp_path):
    """Retraction is NOT equally permanent for the two kinds of row, and this
    pins the half that is not.

    A carried-forward row stays withdrawn once committed: HEAD's map no longer
    offers it. A derived row does not — it is rebuilt every run from the live
    corpus and from every page the branch has ever held, so the tombstone is the
    only thing suppressing it. Deleting a row that looks spent republishes a
    redirect a curator withdrew because it was wrong (#189).
    """
    baseline = f"{ORPHAN_SLUG}\tcurator\t2026-08-25\tNot this test's subject.\n"
    withdrawn = (baseline
                 + f"{RELABELLED_SLUG}\tcurator\t2026-08-25\tWrong habitat.\n")

    build_redirects = _miniature_world(monkeypatch, tmp_path, withdrawn)
    assert RELABELLED_SLUG not in {r["retired_slug"] for r in build_redirects.build()}

    build_redirects = _miniature_world(monkeypatch, tmp_path, baseline)
    assert RELABELLED_SLUG in {r["retired_slug"] for r in build_redirects.build()}, (
        "dropping the tombstone no longer republishes a derived redirect; if "
        "that is now deliberate, docs/CURATION.md says otherwise (#189)")


def test_the_committed_retraction_file_parses_and_nothing_it_names_is_published(
        repo_root):
    """The real curation/redirects_retracted.tsv, without the 45-second build.

    Catches a malformed or half-applied tombstone: a row whose slug is still in
    the published map means the retraction was written but never rebuilt.
    """
    import csv
    import sys

    sys.path.insert(0, str(repo_root / "scripts"))
    import build_redirects

    retracted = build_redirects.load_retractions()
    retired = repo_root / "data" / "habitats" / "RETIRED.tsv"
    with retired.open(newline="", encoding="utf-8") as fh:
        mapped = {r["retired_slug"] for r in csv.DictReader(fh, delimiter="\t")}
    still_live = sorted(set(retracted) & mapped)
    assert not still_live, (
        f"retracted but still published: {still_live}; run `just redirects` "
        "and `just render`")


def test_category_pages_are_paginated_and_the_index_covers_the_whole_category(repo_root):
    """99% of a category page was its table body, and the biggest was 1641 rows
    in 461 KB — the likeliest first click from Browse. Paginating cuts that, but
    only helps if the filter still searches the WHOLE category: filtering the
    300 rows in front of you and calling it the answer for 1641 would be worse
    than the weight (#34)."""
    import json
    import re

    pages = repo_root / "pages" / "category"
    if not pages.exists():
        return
    biggest = max(pages.glob("*.html"), key=lambda p: p.stat().st_size)
    assert biggest.stat().st_size < 200_000, (
        f"{biggest.name} is {biggest.stat().st_size // 1024} KB; pagination has stopped working"
    )
    for index in pages.glob("*.json"):
        html = (pages / f"{index.stem}.html").read_text(encoding="utf-8")
        total = int(re.search(r'data-total="(\d+)"', html).group(1))
        entries = json.loads(index.read_text(encoding="utf-8"))
        assert len(entries) == total, (
            f"{index.name} holds {len(entries)} records but the page claims {total}; "
            "the filter would silently search a subset"
        )
        for _label, slug, *_ in entries[:50]:
            assert (repo_root / "pages" / "habitats" / f"{slug}.html").exists(), (
                f"{index.name} points at a record page that does not exist: {slug}"
            )


def test_protein_examples_render_on_causal_graph_pages(repo_root):
    """Typed ProteinExample rows on GENE_OR_PROTEIN nodes must render with
    resolvable UniProtKB links on the generated habitat pages (#2250)."""
    assert render_pages.term_iri("UniProtKB:P0C0S1") == "https://www.uniprot.org/uniprotkb/P0C0S1/entry"
    fresh_water_page = (repo_root / "pages/habitats/fresh-water-envo-00002011.html").read_text(
        encoding="utf-8"
    )
    assert "verified UniProtKB protein examples" in fresh_water_page
    assert 'href="https://www.uniprot.org/uniprotkb/P0C0S1/entry"' in fresh_water_page
    assert "MSCL_ECOLI" in fresh_water_page
    assert "136 aa" in fresh_water_page

    root_nodule_page = (repo_root / "pages/habitats/root-nodule-envo-01000164.html").read_text(
        encoding="utf-8"
    )
    assert "verified UniProtKB protein examples" in root_nodule_page
    assert 'href="https://www.uniprot.org/uniprotkb/P02233/entry"' in root_nodule_page
    assert 'href="https://www.uniprot.org/uniprotkb/Q1M7Z2/entry"' in root_nodule_page
    assert 'href="https://www.uniprot.org/uniprotkb/Q0RAV4/entry"' in root_nodule_page

    sea_water_page = (repo_root / "pages/habitats/sea-water-envo-00002149.html").read_text(
        encoding="utf-8"
    )
    assert "verified UniProtKB protein examples" in sea_water_page
    assert 'href="https://www.uniprot.org/uniprotkb/Q4FMH4/entry"' in sea_water_page
    assert 'href="https://www.uniprot.org/uniprotkb/Q4FMK2/entry"' in sea_water_page



def test_taxonmech_handoff_uses_record_ids_and_searches_by_habitat_label(monkeypatch, tmp_path):
    from scripts import render_pages

    doc = {"identifier": "ENVO:1", "label": "Soil & sand", "characteristic_taxa": [
        {"taxon_id": "NCBITaxon:562", "taxon_label": "Escherichia coli"},
        {"taxon_id": "NCBITaxon:1423"},
    ]}
    monkeypatch.setattr(render_pages, "load_records", lambda: [(render_pages.REPO_ROOT / "soil.yaml", doc)])
    render_pages._build(tmp_path, None)
    page = (tmp_path / "habitats/soil-sand-envo-1.html").read_text()
    base = "https://culturebotai.github.io/TaxonMech/pages"
    assert f'href="{base}/taxon.html?id=NCBITaxon:562"' in page
    assert f'href="{base}/taxon.html?id=NCBITaxon:1423"' in page
    assert f'href="{base}/browse.html?q=Soil%20%26%20sand">Search TaxonMech' in page


@pytest.mark.parametrize("taxon_id,label", [("NCBITaxon:2", "Bacteria"), ("NCBITaxon:36987", None)])
def test_unpublished_taxon_keeps_text_without_a_record_link(monkeypatch, tmp_path, taxon_id, label):
    taxon = {"taxon_id": taxon_id}
    if label:
        taxon["taxon_label"] = label
    doc = {"identifier": "ENVO:1", "label": "Soil", "characteristic_taxa": [taxon]}
    monkeypatch.setattr(render_pages, "load_records", lambda: [(render_pages.REPO_ROOT / "soil.yaml", doc)])
    render_pages._build(tmp_path, None)
    page = (tmp_path / "habitats/soil-envo-1.html").read_text()
    assert f'<code class="curie">{taxon_id}</code>' in page
    if label:
        assert f"<em>{label}</em>" in page
    assert "TaxonMech/pages/taxon.html" not in page
