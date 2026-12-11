# HabitatMech infrastructure tasks

This versioned ledger collects repository requirements and upgrades discovered
during every goal. The workflow profile and its parent govern intake, stage 6
implementation, closure and cycle restart.

## Intake protocol

- Give each actionable task a stable ID such as `habitatmech-infra-0001` and retain it
  across cycles. Record the originating run, cycle and goal, observation,
  desired outcome, evidence paths, priority, dependencies and status.
- Link each task to an actual issue in https://github.com/CultureBotAI/HabitatMech/issues.
  Search existing open and closed issues before creating one. If access fails,
  retain an explicit pending-link blocker; never invent an issue number or URL.
- Preserve resolved and deferred entries with their issue, implementation PR,
  validation and disposition. Do not overwrite previous cycle evidence.
- At stage 6, freeze a bounded snapshot, write a dependency-aware plan and
  acceptance criteria, implement selected work, validate, and complete the
  commit sequence, write the closure receipt and stop; only the supervisor
  dispatches another goal. New arrivals after the cutoff enter the next cycle;
  never expand the frozen task-ID scope. A new blocking prerequisite requires
  an explicit deferred disposition for the selected task. Carry unfinished work
  forward explicitly.

## Machine-readable task inventory

This fenced mapping is the inventory stage 6 freezes and reconciles. Each task
uses `task_id`, `summary`, `status` (`note`, `open`, `deferred`, or `resolved`),
optional `issue_url`, and optional `disposition`. Status `note` may have a
pending issue link; all other statuses require a real issue URL. Keep richer
notes below keyed by the same stable task ID.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
- task_id: habitatmech-infra-0001
  summary: Add typed protein_examples slot on CausalNode and UniProtKB validator/renderer support so organism- and role-scoped UniProtKB exemplars can be attached without conflating subunit/ortholog exemplars with node equivalence.
  status: resolved
  issue_url: https://github.com/CultureBotAI/HabitatMech/issues/2250
  disposition: Implemented ProteinExample and ProteinExampleRoleEnum in src/habitatmech/schema/habitatmech.yaml, added GENE_OR_PROTEIN and uniqueness/evidence validation in src/habitatmech/curate/causal_graphs.py, added HTML rendering in scripts/render_pages.py and src/habitatmech/templates/habitat.html, and populated all 15 verified UniProtKB protein exemplars across curation/causal_graphs/fresh_water.yaml, curation/causal_graphs/root_nodule.yaml, and curation/causal_graphs/sea_water.yaml (#2250).
- task_id: habitatmech-infra-0002
  summary: Continue legal full-text acquisition after an early candidate fails during download or payload validation.
  status: open
  issue_url: https://github.com/CultureBotAI/HabitatMech/issues/2382
  disposition: Confirmed during soil causal-graph curation; existing authorized Wiley TDM functions retrieved both selected papers. The CLI control-flow repair remains pending.
- task_id: habitatmech-infra-0003
  summary: Reconcile the identifier-management skill's repository-specific examples with the native content-derived identifier contract.
  status: open
  issue_url: https://github.com/CultureBotAI/HabitatMech/issues/2389
  disposition: Native source-derived identifiers remain authoritative. Determine the skill section's governance owner before repairing its obsolete sequential-allocation instructions.
- task_id: habitatmech-infra-0004
  summary: Retain superseded curation input rows as hash-verified inactive provenance while validating their current replacement or restored parent contribution.
  status: open
  issue_url: https://github.com/CultureBotAI/HabitatMech/issues/2460
  disposition: Implemented and locally applied twenty reviewed retirements in ec297e7f807713e672e2390c2e968330d4659740, with graph continuity, source conservation and redirects checked. Full QC at 92e797e11ffd4aac725da40c64c41eaaa2f72c43 failed one TSV representation regression; 89e2cbdf4 restores the two empty cells with complete corpus equivalence and three passing regression tests. Fresh full applied QC and the linked integration assessment remain pending.
```
<!-- mech-infra-tasks:end -->

## Tasks

### `habitatmech-infra-0004` — Audited retirement of superseded input rows

- **Origin:** Active soil causal-graph goal in `cx-20261210-causal`, 2026-12-11. No new workflow cycle or stage is inferred.
- **Issue:** https://github.com/CultureBotAI/HabitatMech/issues/2460
- **Priority:** high; prerequisite for a scientifically correct integration of PR #2421.
- **Observed evidence:** The full quality check at `d14b0d2af73c50e6e360023132c4942c75685bda` passed 1,283 tests with 27 skips, then failed the curation-floor check after `origin/main` advanced to `b90814a97`. A private row union stopped on a stale parent guard for `habitatmech:GOLD.452b64e218`; a read-only GOLD-route diagnostic identified 24 changed guard targets. This does not establish that every guard should retire.
- **Concrete cases:** The forest-bulk-soil exclusion for `habitatmech:GOLD.bcf29a5536` previously rejected a forested-area context; the new parent resolves to forest soil and needs a fresh strictly-broader assessment. The desert source `habitatmech:GOLD.5470920883` has an exact desert-sand grounding on this branch but a native definition and label exclusion upstream; retaining the exact grounding requires explicit retirement of those conflicting authored rows.
- **Initial limitation:** Active stale guards and inactive-owner definitions correctly failed native validation. Deleting the original rows also failed the curation floor. No inactive-row representation was found in an ignored- and hidden-file-inclusive search of the maintained loaders, scripts, tests, curation inputs and documentation before this implementation.
- **Bounded outcome:** Preserve the original authoritative row and verify its hash, curator, date, evidence, reason, and current replacement/resolution through an explicit retirement input. Reject stale, duplicate, unmatched or unrelated retirements. Keep active validation strict and record the actual operation in append-only history. Private projection must receive explicit inputs rather than hidden global state.
- **Acceptance:** Accidental row loss still fails; original row or replacement changes invalidate the retirement; definitions and associated label exclusions retire consistently; restoring a reviewed GOLD parent preserves independent parents; scientific resolutions, graph IDs and evidence survive reconciliation; corpus, site and full quality gates pass afterward.
- **Implementation:** The loader preserves native structural validation and checks row hashes, exact reviewed canonical successors, paired label exclusions and restored parents after cycle removal. `build_corpus` accepts an explicit retirement path; native events, term export, research worklists and the curation floor support the operation. Initial empty-registry tests reproduced all 3,209 then-current records. Local merge `ec297e7f807713e672e2390c2e968330d4659740` applies twenty reviewed retirements and three graph migrations with 46 append-only session histories. All 3,219 resulting records match the reviewed projection; 197 affected source observations are conserved apart from reviewed mapping predicates, and 3,066 unrelated records remain byte-identical. Commit `92e797e11ffd4aac725da40c64c41eaaa2f72c43` adds the post-commit redirects and generated site. These applied results do not substitute for the final full gate.
- **Status:** Open. Applied strict, causal, evidence, history, ontology-label and reproduction checks passed. Full QC at `92e797e11ffd4aac725da40c64c41eaaa2f72c43` passed 1,297 tests, skipped 27 and failed the existing empty-field assertion for an unrelated subglacial-lake decision row. Commit `89e2cbdf4ad1789abda021829c3783c9aa8c7b18` restores the exact upstream quoted empty cells; all 3,219 complete concepts and generated documents remain identical, and all three existing spring/lake regression tests pass. The failed receipt is retained. Fresh full applied QC and a linked integration disposition remain pending; the external issue is not closed.

### `habitatmech-infra-0001` — Typed `protein_examples` representation on `CausalNode`

- **Originating run / cycle / stage:** `mech-goal-sequence-20261019`, cycle `1`, stage `3` (`protein_examples`)
- **Resolved in run / cycle / stage:** `mech-goal-sequence-20261019`, cycle `1`, stage `6` (`infrastructure`)
- **Status:** `resolved`
- **Issue URL:** https://github.com/CultureBotAI/HabitatMech/issues/2250
- **Priority:** `high`
- **Dependencies:** `none`
- **Disposition:** Resolved in Stage 6 (#2250) by adding `ProteinExample`, `ProteinExampleRoleEnum`, and `CausalNode.protein_examples` to `src/habitatmech/schema/habitatmech.yaml`, enforcing `GENE_OR_PROTEIN` node-type and accession uniqueness in `src/habitatmech/curate/causal_graphs.py`, rendering a dedicated Protein examples table in `scripts/render_pages.py` and `src/habitatmech/templates/habitat.html`, and backfilling all 15 verified UniProtKB exemplars into `fresh_water.yaml`, `root_nodule.yaml`, and `sea_water.yaml`.
- **Observation:** `CausalNode` in `src/habitatmech/schema/habitatmech.yaml` currently only provides `node_id`, `label`, `node_type`, `grounding` (single CURIE), `xrefs` (untyped flat string list), and `description`. In HabitatMech's 33 causal-graph overlays, `GENE_OR_PROTEIN` nodes represent multisubunit protein complexes (`nitrogenase` in `root_nodule.yaml`), multi-family channel classes (`mechanosensitive_channels` in `fresh_water.yaml`), host-plant hemoprotein isoprotein families (`leghemoglobin` in `root_nodule.yaml`), multi-transporter functional classes (`nutrient_transport_systems` in `sea_water.yaml`), or community-level secreted enzyme pools (`extracellular_enzymes` in `biofilm.yaml`, `grassland_soil.yaml`, and `marine_water_body.yaml`). Placing a single subunit or organism ortholog CURIE in `grounding` or untyped `xrefs` would violate `.claude/skills/add-uniprot-protein-examples/SKILL.md` ("Never insert a sibling's unsupported fields or represent a family/complex by one member... Do not use an untyped xref to smuggle in a related ortholog as equivalence") and break `conf/id_label_targets.yaml` (`grounded_causal_nodes` enforces exact `grounding` -> `label` correspondence and has no `UniProtKB:` OAK adapter).
- **Desired outcome:**
  1. Add a structured `ProteinExample` class and multivalued `protein_examples` slot on `CausalNode` in `src/habitatmech/schema/habitatmech.yaml` capturing `accession` (`UniProtKB:...`), `entry_name`, `recommended_name`, `gene_symbol`, `locus_tag`, `taxon_id` (`NCBITaxon:...`), `taxon_name`, `role_in_node` (`subunit`, `family_member`, `strain_exemplar`, `isoprotein`), `sequence_length`, `crc64`, and `evidence` (`EvidenceItem` list).
  2. Update `scripts/validate_causal_graph_curations.py`, `scripts/seed_from_sources.py`, and `scripts/render_pages.py` to validate, propagate, and render `protein_examples` on `CausalNode`.
  3. Backfill the 15 verified active UniProtKB protein exemplars audited during Stage 3 (`UniProtKB:P0C0S1`, `UniProtKB:P0A742`, `UniProtKB:Q1M7Z2`, `UniProtKB:Q1M7Z3`, `UniProtKB:Q1M7Z4`, `UniProtKB:Q0RAV4`, `UniProtKB:Q0RAV5`, `UniProtKB:Q0RAV6`, `UniProtKB:P02233`, `UniProtKB:O48668`, `UniProtKB:O80405`, `UniProtKB:Q4FMH4`, `UniProtKB:Q4FKZ8`, `UniProtKB:Q4FM26`, `UniProtKB:Q4FMK2`) into structured `protein_examples` entries on `fresh_water.yaml`, `root_nodule.yaml`, and `sea_water.yaml`.
- **Evidence paths:**
  - `src/habitatmech/schema/habitatmech.yaml`
  - `conf/id_label_targets.yaml`
  - `curation/causal_graphs/fresh_water.yaml`
  - `curation/causal_graphs/root_nodule.yaml`
  - `curation/causal_graphs/sea_water.yaml`
  - `curation/causal_graphs/biofilm.yaml`
  - `curation/causal_graphs/grassland_soil.yaml`
  - `curation/causal_graphs/marine_water_body.yaml`

### `habitatmech-infra-0002` — Continue after failed full-text acquisition

- **Origin:** User-directed soil causal-graph goal, 2026-12-10; no supervisor cycle or stage is inferred.
- **Status:** `open`; [issue #2382](https://github.com/CultureBotAI/HabitatMech/issues/2382).
- **Priority:** Medium. Evidence acquisition can proceed through existing authorized functions, but the CLI can report failure before trying a working route.
- **Observation:** At `880494e7f5d035c1821efb0245330c9d82afee09`, `scripts/fulltext_access.py --fetch-to` selected an OpenAlex-linked Wiley candidate, then exited on HTTP 403. Existing `try_wiley_tdm` and `fetch_to_staging` functions retrieved valid, identity-checked PDFs for DOI `10.1111/j.1462-2920.2009.01891.x` and DOI `10.1111/j.1574-6941.2009.00725.x` using the configured institutional route. The issue retains the reproduction and inspected byte/page counts; licensed originals and acquisition logs remain private.
- **Desired outcome:** Validate each downloaded candidate and continue through the legal access ladder after acquisition failure. Preserve route diagnostics, distinguish access failure from absence of a legal source, and keep credentials out of logs.
- **Acceptance:** A deterministic test covers an early download failure followed by successful authorized TDM acquisition; invalid or incomplete payloads are never promoted. Existing access-policy and provenance checks remain intact.
- **Dependencies and disposition:** No schema change is needed. Implementation is deferred while domain curation continues; this intake entry does not claim a code fix or successful CLI regression test.

### `habitatmech-infra-0003` — Correct identifier skill examples

- **Origin:** User-directed soil causal-graph goal, 2026-12-10; found while preparing the GOLD tundra-soil unmerge.
- **Status:** `open`; [issue #2389](https://github.com/CultureBotAI/HabitatMech/issues/2389).
- **Priority:** High for agents following the skill. Its repository-specific section describes sequential `HabitatMech:NNNNNN` allocation and obsolete grounding values, while the current seeder, schema and records use source-derived identities such as `habitatmech:GOLD.d808a23d62`.
- **Evidence:** `.claude/skills/manage-identifiers/SKILL.md`, `src/habitatmech/seed.py::mint`, and `src/habitatmech/schema/habitatmech.yaml`. Native `mint('GOLD', 'Environmental > Terrestrial > Soil > Tundra')` reproduced the existing source identifier. The all-state issue search also found #1398; that concerns mapping-predicate endpoints and does not duplicate this skill-prose defect.
- **Acceptance:** Resolve the governance owner, correct that source and re-adopt if required, then verify examples against current native identifier/status behavior and applicable synchronization checks. Preserve generic identifier invariants and existing source identities.
- **Disposition:** Documentation correction pending; no second allocator or scientific-identifier migration is proposed.

