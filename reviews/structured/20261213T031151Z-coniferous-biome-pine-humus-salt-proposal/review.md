# Coniferous forest biome: measured pine-humus responses to a salt comparison

- Review: 20261213T031151Z-coniferous-biome-pine-humus-salt-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T03:08:12.662830Z
- Finished UTC: 2026-12-13T03:11:51.135524Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native coniferous-biome identity, definition, two parents and PREGO metadata reproduce the committed inputs. A five-node proposal places sampled Oe/Oa humus within the studied boreal Scots-pine forest. Relative to potassium-sulfate controls, ammonium-sulfate treatment raises extractable ammonium and lowers potential manganese-peroxidase activity after two days. The complete salt contrast, separate measured endpoints and one-site applicability are preserved. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole coniferous forest biome owner, selected PREGO and ontology inputs, original pine-humus intervention and separate native graph projection.

Selection: A graphless broader biome with an experimentally studied pine-humus example and a verified boreal-biome subclass relation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000196 | data/habitats/terrestrial/coniferous_forest_biome.yaml | generated | coniferous forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000196 | Actual exit 0; log .temp/soil-causal-20261210/coniferous-biome-bodeker-overlay-validation.log SHA256 a22801e25d5c48c2d1def4a4b4d23b67c806f3188fbbf9015402bd2a68d2e6d0. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000196 | Actual exit 0; log .temp/soil-causal-20261210/coniferous-biome-bodeker-current-validation.log SHA256 a49b219fc39d0206bb3cb66741bcc005544b50cf68c4f7e1d13eaf97dfecc542. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000196 | Actual exit 0; log .temp/soil-causal-20261210/coniferous-biome-bodeker-projection-validation.log SHA256 076370147ba96dc8c5c9e5eb84fe2a68a68d94f367ed4a78071989d8e0febe42. |
| Maintained full acceptance | unavailable | True | ENVO:01000196 | The live frozen-base QC excludes this private proposal. Maintained application needs its own reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Coniferous setting and sampled humus compartment

identity: supported. Targets: ENVO:01000196.

The original names a boreal Scots-pine forest near Jadraas. The committed boreal-to-coniferous subclass relation supports the broader regional setting through an ecological and hierarchy inference; the authors do not assign ENVO IDs. The Oe/Oa material is a compartment, not biome identity. No plot-specific canopy density, light exclusion or climax succession is invented.

### Full salt contrast with two measured outcomes

graph: supported. Targets: ENVO:01000196.

Four cited edges connect the biome to the studied humus, humus to the salt comparison, and that comparison to decreased potential peroxidase activity and increased extractable ammonium. Both endpoints are ENVIRONMENTAL_PARAMETER nodes. No causal mediation edge links the measured concentration to the enzyme assay.

### Allocation, chemistry, assay and statistical limits

evidence: concern. Targets: ENVO:01000196.

Plots alternate and are not reported randomized. Sulfate is matched but potassium is replaced by ammonium, so the contrast does not isolate nitrogen. The design has 29 plots per treatment; the pine regression uses 55 samples after missing data. Table 3 tests concentration associations, not a treatment-contrast P value. The potential community assay does not identify a protein or field carbon flux.

### Native definition, hierarchy and association provenance

consistency: supported. Targets: ENVO:01000196.

Preserve the coniferous-biome definition, forest-biome and needleleaf-forest parents, related synonyms and SEEDED status. The attestation has 229 TAXON units; 229 direct assertions is a separate source count. All 25 ranked associations are environmental-sample evidence, with scores 1.73866 to 1.71307 and candidate pool 229. Taxon 186484 remains unlabeled as upstream. No source association becomes a causal actor.

### Scoped mechanism evidence and residual work

completeness: concern. Targets: ENVO:01000196.

One short-term field comparison provides two bounded responses, not comprehensive coniferous mechanisms. External taxonomy and original source-site support remain unaudited. Maintained graph/event/history application, native review persistence, full QC and an applied follow-up remain required.

## Findings

### F1: Supported pine-humus salt responses are absent from the coniferous-biome graph

minor / open / confirmed; issue key: envo-01000196-supported-pine-humus-salt-responses-missing.

The maintained owner is graphless. A private five-node, four-edge proposal preserves a controlled compound comparison and two separate measured outcomes. This enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped pine-humus graph after preceding curation is accepted and this proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve native identity, definition, parents, synonyms, status, source units and associations; retain the full salt contrast and separate assay endpoints.
- Save a scientifically assessed applied follow-up without claiming universal or comprehensive biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coniferous_forest_biome.yaml; Entire generated record | supports | EXACT/SEEDED coniferous forest biome with an ENVO definition, two parents, related synonyms, 229 TAXON units and 25 ranked environmental-sample associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/coniferous-biome-current-native-context.json; PATHS 795; PREGO habitat 139; taxa 8051-8075; ontology 7679/7701/7755/7934; subclass 5868-5869 and 5961 | supports | All selected native rows reproduce the owner metadata and boreal-to-coniferous subclass relation. NCBITaxon:186484 has an upstream blank label. Exact structured-target scanning of 2606 review files included ignored files and found no prior review of this owner. |
| E3 | https://doi.org/10.1111/nph.12791; Bodeker et al. 2014: field sites/sampling, enzyme and ammonium assays, statistics, Results, original Figure 1 on PDF page 5, selected short-term-treatment discussion | supports | The pine-site experiment alternated 29 plots per salt treatment and sampled after two days. Figure 1 shows higher extractable ammonium and lower potential peroxidase activity under ammonium sulfate than potassium sulfate. The source preserves the full compound substitution. |
| E4 | .temp/soil-causal-20261210/coniferous-biome-bodeker-source-reading.json; Original-file, figure, assay and applicability assessment | supports | Documents the exact field comparison, retained Oe/Oa compartment, alternating allocation, separate potential activity and extract concentration, missing-data and association-statistic limits. The validated local PDF matches its durable publication-pending catalog object. |
| E5 | .temp/soil-causal-20261210/coniferous-biome-bodeker-projection-proof.json; Three focused native checks and all-concept comparison | supports | Only causal_graphs changes for this owner, while 3217 other complete native concepts remain equal. Overlay and strict current/projected validation pass. No maintained event or session history exists for the proposal. |

## Limits And Additional Notes

- Same-agent review of one selected primary experiment; no independent scientific review or exhaustive biome mechanism survey.
- Boreal Scots-pine context and the native subclass relation support a regional ecological inference. The separate subarctic birch site is not a coniferous replicate. The inspected source does not quantify canopy density, light exclusion or climax succession for the sampled patch.
- Original field and assay methods, statistics and selected Results and discussion were read, with Figure 1 visually inspected. Remaining discussion, all phylogenetic figures, supplementary files and raw data were not audited for this proposal.
- Alternating allocation is not randomized. Preserve both salts and matched sulfate with changed cation. Plot counts describe design, not complete measurements for every plot. No exact bar values or unreported treatment-contrast P value are assigned.
- Potential extractable peroxidase activity is not field carbon loss, transcript repression, fungal abundance or an isolated protein function. The ammonium endpoint is a water extract, not in situ pore water. No mediation, long-term carbon storage, nitrogen transfer or mineral-weathering claim is added.
- No full external taxonomy or original source-site audit was performed. NCBITaxon:186484 has a blank upstream label. The needleleaf parent lacks a committed definition. Identity and hierarchy were checked against the committed ontology slice, not a new release.
- The validated 12-page Wiley PDF matches its durable local catalog object. Existing publication remains pending; no acquisition or upload retry was performed.
- Private proposal only. Native review persistence, maintained graph/event/history, regenerated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T031151Z-coniferous-biome-pine-humus-salt-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coniferous forest biome: measured pine-humus responses to a salt comparison'
started_at: '2026-12-13T03:08:12.662830Z'
finished_at: '2026-12-13T03:11:51.135524Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the complete owner, native
    rows and hierarchy, original primary methods and results, visually inspected Figure
    1, complete candidate and native projection. No independent scientific review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/coniferous_forest_biome.yaml
    sha256: e199290be842292166e219e000759886ff3173bb1231476851209ecbf50c35e1
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000196
  path: data/habitats/terrestrial/coniferous_forest_biome.yaml
  label: coniferous forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coniferous_forest_biome.yaml
    role: Proposed native causal overlay
summary: The native coniferous-biome identity, definition, two parents and PREGO metadata
  reproduce the committed inputs. A five-node proposal places sampled Oe/Oa humus
  within the studied boreal Scots-pine forest. Relative to potassium-sulfate controls,
  ammonium-sulfate treatment raises extractable ammonium and lowers potential manganese-peroxidase
  activity after two days. The complete salt contrast, separate measured endpoints
  and one-site applicability are preserved. Maintained application and acceptance
  remain pending.
scope:
  description: Whole coniferous forest biome owner, selected PREGO and ontology inputs,
    original pine-humus intervention and separate native graph projection.
  selection: A graphless broader biome with an experimentally studied pine-humus example
    and a verified boreal-biome subclass relation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000196
  exclusions:
  - target: Other forest records, exhaustive taxonomy and protein-specific pathways
    reason: The source supports a local compound comparison. Separate birch-site,
      transcript and taxon-association results do not justify a coniferous replicate
      or a protein mediator here.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/coniferous-biome-bodeker-candidate/coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000196
  summary: Actual exit 0; log .temp/soil-causal-20261210/coniferous-biome-bodeker-overlay-validation.log
    SHA256 a22801e25d5c48c2d1def4a4b4d23b67c806f3188fbbf9015402bd2a68d2e6d0.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000196
  summary: Actual exit 0; log .temp/soil-causal-20261210/coniferous-biome-bodeker-current-validation.log
    SHA256 a49b219fc39d0206bb3cb66741bcc005544b50cf68c4f7e1d13eaf97dfecc542.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/coniferous-biome-bodeker-projection/coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000196
  summary: Actual exit 0; log .temp/soil-causal-20261210/coniferous-biome-bodeker-projection-validation.log
    SHA256 076370147ba96dc8c5c9e5eb84fe2a68a68d94f367ed4a78071989d8e0febe42.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000196
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    needs its own reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coniferous_forest_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED coniferous forest biome with an ENVO definition, two parents,
    related synonyms, 229 TAXON units and 25 ranked environmental-sample associations;
    no causal graph.
  accessed_at: '2026-12-13T03:11:51.135524Z'
  support: supports
  snapshot_sha256: e199290be842292166e219e000759886ff3173bb1231476851209ecbf50c35e1
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/coniferous-biome-current-native-context.json
  locator: PATHS 795; PREGO habitat 139; taxa 8051-8075; ontology 7679/7701/7755/7934;
    subclass 5868-5869 and 5961
  summary: All selected native rows reproduce the owner metadata and boreal-to-coniferous
    subclass relation. NCBITaxon:186484 has an upstream blank label. Exact structured-target
    scanning of 2606 review files included ignored files and found no prior review
    of this owner.
  accessed_at: '2026-12-13T03:11:51.135524Z'
  support: supports
  snapshot_sha256: 8afc3e0a5b3ad6ba2361b537b553703d73e7b9b287f167999d127a566c7eb13c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12791
  locator: 'Bodeker et al. 2014: field sites/sampling, enzyme and ammonium assays,
    statistics, Results, original Figure 1 on PDF page 5, selected short-term-treatment
    discussion'
  summary: The pine-site experiment alternated 29 plots per salt treatment and sampled
    after two days. Figure 1 shows higher extractable ammonium and lower potential
    peroxidase activity under ammonium sulfate than potassium sulfate. The source
    preserves the full compound substitution.
  accessed_at: '2026-12-13T03:11:51.135524Z'
  support: supports
  snapshot_sha256: 5f78f047c811441fe9363e5a193f0ee30f34db878a185318c571db0af4db6002
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/coniferous-biome-bodeker-source-reading.json
  locator: Original-file, figure, assay and applicability assessment
  summary: Documents the exact field comparison, retained Oe/Oa compartment, alternating
    allocation, separate potential activity and extract concentration, missing-data
    and association-statistic limits. The validated local PDF matches its durable
    publication-pending catalog object.
  accessed_at: '2026-12-13T03:11:51.135524Z'
  support: supports
  snapshot_sha256: cebcf7566bf396c50f48348f2cf76a01712e5e5145e4c47ffde7296bb9e45817
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/coniferous-biome-bodeker-projection-proof.json
  locator: Three focused native checks and all-concept comparison
  summary: Only causal_graphs changes for this owner, while 3217 other complete native
    concepts remain equal. Overlay and strict current/projected validation pass. No
    maintained event or session history exists for the proposal.
  accessed_at: '2026-12-13T03:11:51.135524Z'
  support: supports
  snapshot_sha256: ddfd8a1f23f355b619a96d209f883242df2c60701ffa6743d1e42970bd3253ea
assessments:
- assessment_id: A1
  area: identity
  topic: Coniferous setting and sampled humus compartment
  outcome: supported
  target_ids:
  - ENVO:01000196
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The original names a boreal Scots-pine forest near Jadraas. The committed
    boreal-to-coniferous subclass relation supports the broader regional setting through
    an ecological and hierarchy inference; the authors do not assign ENVO IDs. The
    Oe/Oa material is a compartment, not biome identity. No plot-specific canopy density,
    light exclusion or climax succession is invented.
- assessment_id: A2
  area: graph
  topic: Full salt contrast with two measured outcomes
  outcome: supported
  target_ids:
  - ENVO:01000196
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Four cited edges connect the biome to the studied humus, humus to the salt
    comparison, and that comparison to decreased potential peroxidase activity and
    increased extractable ammonium. Both endpoints are ENVIRONMENTAL_PARAMETER nodes.
    No causal mediation edge links the measured concentration to the enzyme assay.
- assessment_id: A3
  area: evidence
  topic: Allocation, chemistry, assay and statistical limits
  outcome: concern
  target_ids:
  - ENVO:01000196
  evidence_ids:
  - E3
  - E4
  summary: Plots alternate and are not reported randomized. Sulfate is matched but
    potassium is replaced by ammonium, so the contrast does not isolate nitrogen.
    The design has 29 plots per treatment; the pine regression uses 55 samples after
    missing data. Table 3 tests concentration associations, not a treatment-contrast
    P value. The potential community assay does not identify a protein or field carbon
    flux.
- assessment_id: A4
  area: consistency
  topic: Native definition, hierarchy and association provenance
  outcome: supported
  target_ids:
  - ENVO:01000196
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve the coniferous-biome definition, forest-biome and needleleaf-forest
    parents, related synonyms and SEEDED status. The attestation has 229 TAXON units;
    229 direct assertions is a separate source count. All 25 ranked associations are
    environmental-sample evidence, with scores 1.73866 to 1.71307 and candidate pool
    229. Taxon 186484 remains unlabeled as upstream. No source association becomes
    a causal actor.
- assessment_id: A5
  area: completeness
  topic: Scoped mechanism evidence and residual work
  outcome: concern
  target_ids:
  - ENVO:01000196
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: One short-term field comparison provides two bounded responses, not comprehensive
    coniferous mechanisms. External taxonomy and original source-site support remain
    unaudited. Maintained graph/event/history application, native review persistence,
    full QC and an applied follow-up remain required.
findings:
- finding_id: F1
  issue_key: envo-01000196-supported-pine-humus-salt-responses-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported pine-humus salt responses are absent from the coniferous-biome
    graph
  description: The maintained owner is graphless. A private five-node, four-edge proposal
    preserves a controlled compound comparison and two separate measured outcomes.
    This enrichment remains open until maintained application and acceptance.
  target_ids:
  - ENVO:01000196
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coniferous_forest_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. The existing source associations
    and blank label do not justify invented taxonomic repairs or protein-specific
    pathways.
actions:
- action_id: R1
  description: Apply the scoped pine-humus graph after preceding curation is accepted
    and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000196
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coniferous_forest_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve native identity, definition, parents, synonyms, status, source units
    and associations; retain the full salt contrast and separate assay endpoints.
  - Save a scientifically assessed applied follow-up without claiming universal or
    comprehensive biome coverage.
limitations:
- Same-agent review of one selected primary experiment; no independent scientific
  review or exhaustive biome mechanism survey.
- Boreal Scots-pine context and the native subclass relation support a regional ecological
  inference. The separate subarctic birch site is not a coniferous replicate. The
  inspected source does not quantify canopy density, light exclusion or climax succession
  for the sampled patch.
- Original field and assay methods, statistics and selected Results and discussion
  were read, with Figure 1 visually inspected. Remaining discussion, all phylogenetic
  figures, supplementary files and raw data were not audited for this proposal.
- Alternating allocation is not randomized. Preserve both salts and matched sulfate
  with changed cation. Plot counts describe design, not complete measurements for
  every plot. No exact bar values or unreported treatment-contrast P value are assigned.
- Potential extractable peroxidase activity is not field carbon loss, transcript repression,
  fungal abundance or an isolated protein function. The ammonium endpoint is a water
  extract, not in situ pore water. No mediation, long-term carbon storage, nitrogen
  transfer or mineral-weathering claim is added.
- No full external taxonomy or original source-site audit was performed. NCBITaxon:186484
  has a blank upstream label. The needleleaf parent lacks a committed definition.
  Identity and hierarchy were checked against the committed ontology slice, not a
  new release.
- The validated 12-page Wiley PDF matches its durable local catalog object. Existing
  publication remains pending; no acquisition or upload retry was performed.
- Private proposal only. Native review persistence, maintained graph/event/history,
  regenerated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.1111/nph.12791
```
