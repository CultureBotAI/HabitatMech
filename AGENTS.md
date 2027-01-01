# CLAUDE.md

Operational guidance for Claude Code and other editing agents in this repository.

## Repository purpose

HabitatMech is a LinkML knowledge base of microbial habitats harmonized from
JGI GOLD, BacDive, PREGO and Madin et al. One generated YAML record lives under
`data/habitats/<category>/<slug>.yaml` for each resolved habitat. The committed
inventories in `data/raw/` are the reproducible inputs.

Read these before changing domain behavior:

- [README.md](README.md) — public model and generated current statistics.
- [docs/HARMONIZATION.md](docs/HARMONIZATION.md) — identity, merging and seeding design.
- [docs/CURATION.md](docs/CURATION.md) — decision semantics and habitat rules.
- [docs/RESEARCH.md](docs/RESEARCH.md) — model-assisted definition research.
- [.claude/skills/add-yaml-record/SKILL.md](.claude/skills/add-yaml-record/SKILL.md)
  (and alias [.claude/skills/add-record/SKILL.md](.claude/skills/add-record/SKILL.md))
  — add, un-merge, ground, or author a native HabitatMech definition for a
  microbial habitat record through authoritative curation tables and literature
  evidence.
- [.claude/skills/curate-yaml-record/SKILL.md](.claude/skills/curate-yaml-record/SKILL.md)
  — audit or improve one habitat through authoritative decisions, definitions,
  and source inputs; generated habitat YAML remains read-only.
- [.claude/skills/curate-causal-graphs/SKILL.md](.claude/skills/curate-causal-graphs/SKILL.md)
  — review and curate evidence-backed HabitatMech causal mechanism overlays in
  `curation/causal_graphs/*.yaml`, then regenerate and verify habitat records.
- [.claude/skills/add-uniprot-protein-examples/SKILL.md](.claude/skills/add-uniprot-protein-examples/SKILL.md)
  — audit HabitatMech gene/protein mechanism nodes and add verified protein
  references where the native overlay schema preserves their identity and evidence.
- [.claude/skills/review-yaml-record/SKILL.md](.claude/skills/review-yaml-record/SKILL.md)
  — audit one habitat record without editing it or mutating GitHub.
- [.claude/skills/review-yaml-category/SKILL.md](.claude/skills/review-yaml-category/SKILL.md)
  — audit a coherent habitat category or cohort without editing records,
  including member selection and lump/split boundaries.
- [.claude/skills/review-open-issues/SKILL.md](.claude/skills/review-open-issues/SKILL.md)
  — perform a read-only, evidence-backed sweep of the complete open issue
  queue when backlog triage or prioritization is requested.
- [.claude/skills/audit-schema-gaps/SKILL.md](.claude/skills/audit-schema-gaps/SKILL.md)
  — audit the LinkML schema, YAML corpus, and generators for schema drift or gaps.
- [.claude/skills/fetch-source/SKILL.md](.claude/skills/fetch-source/SKILL.md)
  — add or harden validated upstream bulk release download recipes.
- [.claude/skills/id-label-correspondence/SKILL.md](.claude/skills/id-label-correspondence/SKILL.md)
  — validate ontology ID-to-label correspondence across records and products.
- [.claude/skills/manage-identifiers/SKILL.md](.claude/skills/manage-identifiers/SKILL.md)
  — assign, mint, and audit record identifiers and hygiene checks.
- [.claude/skills/next-tasks/SKILL.md](.claude/skills/next-tasks/SKILL.md)
  — assess and maintain the repository backlog and surface actionable work.
- [.claude/skills/schema-gap-analysis/SKILL.md](.claude/skills/schema-gap-analysis/SKILL.md)
  — analyze structural drift between schema, records, and curation tooling.
- [.claude/skills/stats-report/SKILL.md](.claude/skills/stats-report/SKILL.md)
  — generate reproducible corpus, source, grounding, and data-quality statistics.
- [.claude/skills/habitatmech-evolve-workflow/SKILL.md](.claude/skills/habitatmech-evolve-workflow/SKILL.md)
  — adapt and maintain HabitatMech's recurring goal-cycle workflow profile and
  infrastructure task ledger (`INFRA_TASKS.md`).

Sibling repositories use similar conventions: TraitMech, CultureMech,
MediaIngredientMech and CommunityMech. The upstream pattern is
monarch-initiative/dismech.

## Authoritative commands

```bash
just qc                # offline quality gates, also run by CI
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

`just qc` is authoritative for everything that runs offline: lint, documentation
consistency, tests, curation-history validation, closed-schema validation, corpus
reproduction, generated-site, redirect and term-request checks, then the corpus
report. CI invokes the same runner.

Two required checks run in separate workflows. `label-correspondence` checks
identifiers and labels through OAK. Run `just validate-products` before pushing
a grounding change, or `just report-label-drift` for a report. The targets and
accepted residuals are in `conf/id_label_targets.yaml`. The `vendored-sync`
check compares governed files with the pinned claw revision. Run it locally
with `just check-vendored-sync`.

For an upstream refresh:

```bash
just extract-inventory-dry
just extract-inventory
just seed
just seed-canary ENVO:00001998
just seed-apply --force
just seed-apply --force --prune  # only when stale category files should be removed
```

## Generated-file boundaries

**Never hand-edit a habitat record.** `data/habitats/` is generated from the
committed inventories plus curation decisions. Put source harmonization changes
in the extractor or seeder and curator decisions in `curation/decisions.tsv`.
`just verify-corpus` rejects drift.

**Never write a record except through `write_validated_habitat`.** It performs
closed-schema validation before writing. Every mutation must also append a
`CurationEvent` with
`habitatmech.curate.curation_event.record_curation_event`.

**Re-emitting an unchanged record must be byte-identical.** Preserve the YAML
emission contract enforced by `tests/test_write_validated.py`; do not loosen the
test to accommodate a new serializer shape.

**Edit site templates, not `pages/`.** Change `src/habitatmech/templates/`, run
`just render`, and commit the regenerated pages. `pages/` is published and
checked byte-for-byte.

**Do not edit any claw-governed vendored file here.** The governed files are
every artifact that claw's `src/kg_microbe_governance/vendored_artifacts.json`,
at the commit pinned in `scripts/.vendored_canon_ref`, lists for `habitatmech`.
That set grows as claw governs more files, so it is not copied here; print it,
from anywhere inside the checkout, with:

```bash
ref="$(cat "$(git rev-parse --show-toplevel)/scripts/.vendored_canon_ref")" &&
  gh api "repos/CultureBotAI/culturebotai-claw/contents/src/kg_microbe_governance/vendored_artifacts.json?ref=$ref" \
    -H "Accept: application/vnd.github.raw+json" \
    --jq '.artifacts[] | select(.consumers == "all" or any(.consumers[]?; . == "habitatmech")) | .target'
```

The `&&` matters: without it an unreadable pin file leaves `ref` empty and
GitHub answers from claw's default branch instead of the pinned commit.

`{package_path}` in a target is `src/habitatmech`. The files are vendored
byte-identically, and `just check-vendored-sync` (and CI) fails on any local
edit and names the file. Fix upstream in claw, then re-sync and bump the pin.
`mech_shared.yaml` is additionally sha-pinned by `tests/test_schema.py`.

## Safe corpus workflow

**Canary before a bulk write.** Run `just seed`, then `just seed-canary
<IDENTIFIER>`. Inspect the written file, not only the exit code, before a full
`seed-apply`.

**Never rename a record file directly.** Change the identifier-to-slug entry in
`data/habitats/PATHS.tsv` and re-seed. Slugs are corpus-wide and the integrity
tests reject duplicates and path disagreement.

**Treat extractor drift as evidence to inspect.** Re-extraction compares
upstream bytes with `data/raw/MANIFEST.yaml`. Investigate a mismatch before using
`--allow-drift`; a different upstream checkout can reproduce a consistently
wrong corpus just as faithfully as a correct one.

`data/raw/GOLD_MANIFEST.yaml` separately covers inventories derived from the
GOLD bulk export and API. Run `just provenance-check` after changing any raw
inventory; large sources and credentials remain uncommitted.

**Resolve a merge by class, never in bulk.** A merge into a curation branch
conflicts in two kinds of file at once, and they take opposite treatments.
Regenerate outputs after resolving their inputs. Outputs include `README.md`,
`pages/`, `data/habitats/<category>/*.yaml`, `data/habitats/RETIRED.tsv`,
and `curation/term_requests/`. Curation inputs include every table in `INPUTS` in
`scripts/check_curation_floor.py`, such as `curation/decisions.tsv` and
`curation/gold_parent_exclusions.tsv`, as well as hand-written overlays in
`curation/causal_graphs/`. Resolve conflicting input rows by hand and stage
them immediately. A blanket `git checkout --ours/--theirs` can drop input rows
while leaving the generated corpus and site consistent with the damaged inputs.

Resolve `data/habitats/PATHS.tsv` by identifier. Compare each side with the
merge base and keep independent slug assignments and deliberate renames from
both sides. If both sides renamed the same identifier differently, settle
which slug to keep before reseeding. Check that each slug occurs only once.
The seeder preserves existing assignments, so taking one side wholesale can
silently undo a rename. Reseed with the resolved lockfile and run
`just verify-corpus`.

Run `just curation-floor` before committing the merge. This gate also runs in
`just qc`. It requires the working tree to contain every protected identifier
present at `origin/main`, `HEAD` or `MERGE_HEAD`. After the commit, `HEAD`
points to the merge and `MERGE_HEAD` is gone. A lost branch-only identifier can
then escape detection (#219). An identifier still on `origin/main` remains
protected. A reverted edit that keeps its identifier passes the floor (#221).

**Record the session in `history/`.** Every curation session that changes a
decision row, a term request, a causal-graph curation or the schema gets an
append-only record under `history/<kind>/<slug>/`, scaffolded with
`just new-history` (see [history/README.md](history/README.md)) and validated
with `just validate-history`. Say which model and tool did the work, what
evidence it used and how it was checked; a record scaffolded without
`--details` fails validation until the placeholder is replaced. Never edit a
committed history record; write a new one that references it. Presence is
advisory, validity is blocking in `just qc`.

**Retired URLs require a post-commit pass.** A deleted working-tree page is not
visible to the history-based redirect builder until committed. The sequence is:

1. seed and commit the corpus change;
2. run `just redirects` and `just render`;
3. commit the redirect and site updates.

Do not prune on partial `--only` or `--limit` runs.

**Retracting a published redirect needs a decision row, not a deletion.** The
builder reads the committed map, so a row deleted from the working tree comes
straight back. Record it in `curation/redirects_retracted.tsv` with a curator
and a reason, then rebuild. See [docs/CURATION.md](docs/CURATION.md).

## Semantic invariants

Read the module docstring in `src/habitatmech/seed.py` before changing a
grounding route.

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
concept feeding it has an item-level decision. See
[docs/CURATION.md](docs/CURATION.md) for the decision table and examples.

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
- Project skills live in `.claude/skills/` and are exposed at `.agents/skills/`
  so both Claude Code and `.agents/skills`-aware agents (Antigravity, Codex)
  discover the same canonical skill definitions (including
  `review-open-issues`).

- Before running record or category reviews, read
  [docs/record-reviews.md](docs/record-reviews.md).
