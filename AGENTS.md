# CLAUDE.md

Operational guidance for Claude Code and other editing agents in this repository.

## Repository purpose

HabitatMech is a LinkML knowledge base of microbial habitats harmonized from JGI
GOLD, BacDive, PREGO and Madin et al. One generated YAML record lives under
`data/habitats/<category>/<slug>.yaml` for each resolved habitat; the committed
inventories in `data/raw/` are the reproducible inputs. Before changing domain
behavior, read [README.md](README.md) (public model, generated current
statistics), [docs/HARMONIZATION.md](docs/HARMONIZATION.md) (identity, merging and
seeding design), [docs/CURATION.md](docs/CURATION.md) (decision semantics and
habitat rules) and [docs/RESEARCH.md](docs/RESEARCH.md) (model-assisted definition
research).

Project skills live in `.claude/skills/` (`.agents/skills` for Antigravity and Codex):

- [add-yaml-record](.claude/skills/add-yaml-record/SKILL.md) (alias
  [add-record](.claude/skills/add-record/SKILL.md)) — add, un-merge, ground or define a habitat.
- [curate-yaml-record](.claude/skills/curate-yaml-record/SKILL.md) — audit or improve one habitat.
- [curate-causal-graphs](.claude/skills/curate-causal-graphs/SKILL.md) — causal mechanism overlays.
- [add-uniprot-protein-examples](.claude/skills/add-uniprot-protein-examples/SKILL.md) — protein refs.
- [review-yaml-record](.claude/skills/review-yaml-record/SKILL.md) — read-only audit of one record.
- [review-yaml-category](.claude/skills/review-yaml-category/SKILL.md) — read-only category or cohort audit.
- [review-open-issues](.claude/skills/review-open-issues/SKILL.md) — read-only open-issue triage.
- [audit-schema-gaps](.claude/skills/audit-schema-gaps/SKILL.md) — schema and corpus gaps.
- [schema-gap-analysis](.claude/skills/schema-gap-analysis/SKILL.md) — schema/record/tooling drift.
- [fetch-source](.claude/skills/fetch-source/SKILL.md) — upstream bulk download recipes.
- [id-label-correspondence](.claude/skills/id-label-correspondence/SKILL.md) — ID-to-label checks.
- [manage-identifiers](.claude/skills/manage-identifiers/SKILL.md) — record identifiers.
- [next-tasks](.claude/skills/next-tasks/SKILL.md) — maintain the backlog, surface actionable work.
- [stats-report](.claude/skills/stats-report/SKILL.md) — reproducible corpus statistics.
- [habitatmech-evolve-workflow](.claude/skills/habitatmech-evolve-workflow/SKILL.md) — goal-cycle workflow.

## Authoritative commands

```bash
just qc                # every local and CI quality gate
just report            # current corpus, grounding and curation statistics
just test              # unit and corpus-integrity tests
just validate-all      # closed-schema validation of every record
just verify-corpus     # prove data/habitats reproduces from its inputs
just render            # regenerate the committed site under pages/
just docs-stats        # refresh the generated README statistics block
just new-history ...   # scaffold an append-only curation-history record (needs claw)
just validate-history  # validate history/ against the vendored schema
just validate-products # id<->label correspondence against the ontologies (OAK)
just report-label-drift # the same check as a report, without failing
```

`just qc` is authoritative for everything that runs offline; its gates are listed
in `scripts/run_qc.py`, and CI invokes the same runner. Two required checks run
outside it, in their own workflows. Id-label correspondence (ENVO, UBERON,
FOODON, BTO and PO through OAK) is the `label-correspondence` check: run
`just validate-products` before pushing a grounding change.
`conf/id_label_targets.yaml` states what it checks, what it deliberately does
not, and the residuals it accepts. Vendored-file sync is the `vendored-sync`
check, which `just check-vendored-sync` runs locally.

## Generated-file boundaries

**Never hand-edit a habitat record.** `data/habitats/` is generated from the
committed inventories plus curation decisions. Put source harmonization changes
in the extractor or seeder and curator decisions in `curation/decisions.tsv`.
`just verify-corpus` rejects drift.

**Never write a record except through `write_validated_habitat`.** It performs
closed-schema validation before writing. Every mutation must also append a
`CurationEvent` with `habitatmech.curate.curation_event.record_curation_event`.

**Re-emitting an unchanged record must be byte-identical.** Preserve the YAML
emission contract enforced by `tests/test_write_validated.py`; do not loosen the
test to accommodate a new serializer shape.

**Edit site templates, not `pages/`.** Change `src/habitatmech/templates/`, run
`just render`, and commit the regenerated pages. `pages/` is published and
checked byte-for-byte.

**Do not edit any claw-governed vendored file here.** The governed files are
every artifact that claw's `src/kg_microbe_governance/vendored_artifacts.json`,
at the commit pinned in `scripts/.vendored_canon_ref`, lists for `habitatmech`,
among them `docs/record-reviews.md`, `scripts/record_review.py` and
`src/habitatmech/schema/mech_shared.yaml`. Read
[docs/agents/vendored-files.md](docs/agents/vendored-files.md) for the command that
prints the full set, and when `just check-vendored-sync` fails. Fix upstream in
claw, then re-sync and bump the pin.

## Safe corpus workflow

Read [docs/agents/corpus-workflow.md](docs/agents/corpus-workflow.md) before an
upstream refresh or re-extraction, any change under `data/raw/`, resolving a merge
conflict, a corpus change that retires a record URL (a deleted page, or a changed
label or identifier), or retracting a published redirect.

**Canary before a bulk write.** Run `just seed`, then `just seed-canary <IDENTIFIER>`.
Inspect the written file, not only the exit code, before a full `seed-apply`. Add
`--prune` to `seed-apply` only when stale category files should be removed, and
never on partial `--only` or `--limit` runs.

**Never rename a record file directly.** Change the identifier-to-slug entry in
`data/habitats/PATHS.tsv` and re-seed. Slugs are corpus-wide and the integrity
tests reject duplicates and path disagreement.

**Treat extractor drift as evidence to inspect.** Investigate a mismatch with
`data/raw/MANIFEST.yaml` before using `--allow-drift`. Run `just provenance-check`
after changing any raw inventory; large sources and credentials remain uncommitted.

**Resolve a merge by class, never in bulk.** Generated artifacts are regenerated;
curation inputs are resolved by hand, then staged immediately. Never run a blanket
`git checkout --ours/--theirs` across a mixed conflict set. Run
`just curation-floor` before committing the merge: it catches an input that lost
rows, and after the commit it misses rows that were never on `main`.

**Record the session in `history/`.** Every curation session that changes a
decision row, a term request, a causal-graph curation or the schema gets an
append-only record under `history/<kind>/<slug>/`, scaffolded with `just new-history`
(see [history/README.md](history/README.md)) and validated with `just validate-history`.
Say which model and tool did the work, what evidence it used and how it was checked.
Never edit a committed history record; write a new one that references it.
Presence is advisory, validity is blocking in `just qc`.

**Retired URLs require a post-commit pass**, and retracting a published redirect
needs a decision row in `curation/redirects_retracted.tsv`, not a deletion.

## Semantic invariants

Read the module docstring in `src/habitatmech/seed.py` before changing a grounding route.

- Ambiguous GOLD leaves do not all claim the same ontology identity. Only the
  defensible claimant grounds directly; narrower paths keep minted identities
  and the ontology term as a broader parent.
- An empty BacDive upstream mapping is a curator decision and remains
  `UNGROUNDED`; do not replace it with a weaker lexical guess.
- A mapping to a quality, chemical, disease, process or procedure is not a
  habitat identity. Preserve relevant links as xrefs and use
  `NOT_APPLICABLE` only when the source concept itself is not a habitat.
- `parent_habitats` means strictly broader. A related term that is not broader
  belongs in an xref relation. Four things contribute a parent — ontology
  subclass parents, the GOLD parent-path link, the ambiguous-leaf rule, and the
  genus of a curated definition in `curation/term_requests.tsv` — so
  `decisions.tsv` is not the whole audit trail for a parent claim. The
  strictly-broader rule binds all four.
- Exclude reviewed GOLD context-only parent contributions in
  `curation/gold_parent_exclusions.tsv`. The exact source path and expected
  resolved parent are checked during seeding; independent ontology and curator
  parents remain intact. Do not invent a definition just to suppress an edge.
- A host organism is a microbial habitat, but its taxon or whole-organism term
  is not the habitat identity. Keep the source concept minted, use the organism
  term as an xref, and request an associated-environment term where appropriate.
  Anatomical host parts such as gut, skin and blood ground normally.
- MIxS environmental-triad slots have different roles: broad scale is an
  ecosystem, local scale may be an anatomical site, and medium is the sampled
  material. Do not adopt a triad term as identity merely because it is present.
- `assertion_count` is interpretable only with `assertion_unit`; counts from
  different sources use different units and must not be summed.
- Multi-term environmental-parameter rows are not attached to a record for only
  one component.
- Every causal-graph edge needs real cited evidence.

## Curation and research

Curation decisions are keyed by the minted identifier of one source concept.
Every grounding target and claimed label is checked against the vendored
ontology slice. A multi-source record becomes `REVIEWED` only when every source
concept feeding it has an item-level decision. See [docs/CURATION.md](docs/CURATION.md).

Deep-research reports under `research/habitats/` are evidence for a curator,
never automatic record input. Canary a paid run and read the report before any
batch. See [docs/RESEARCH.md](docs/RESEARCH.md).

## Git workflow

Branch before the first edit. Open a PR for every change, including docs-only
changes. Review the diff as a separate adversarial pass and file findings as
issues. Do not merge without explicit approval. Delete branches after merge.

## Agent entry points

- This file is read by Codex and Antigravity directly and by Claude Code through
  the `CLAUDE.md` symlink; keep it the only instruction file.
- Before running record or category reviews, read [docs/record-reviews.md](docs/record-reviews.md).
