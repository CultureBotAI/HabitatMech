# Sand: bounded bacterial-inoculation contact-angle response

- Review: 20261211T231856Z-sand-material-inoculation-contact-angle
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T23:11:00Z
- Finished UTC: 2026-12-11T23:18:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The existing three-source sand identity and source handling are supported. A private graph represents an increased measured water contact angle after UD1022 treatment of quartz sand. The proposal preserves every non-graph target field and remains unapplied.

## Scope And Provenance

Whole maintained target and private projection, three source-concept decisions, source occurrence rows, canonical identity/parent rows and selected original-paper Methods, Results and Figure 4b.

Selection: One remaining graphless material owner on the frozen soil-source routes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b72eb9bb96f015426d9653a915ed411143dc3621.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000017 | data/habitats/terrestrial/sand.yaml | generated | sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Candidate closed-schema validation | passed | True | ENVO:01000017 | Actual tool session 46531 exited 0 with No issues found; exact candidate hash verified. |
| Maintained record strict validation | passed | True | ENVO:01000017 | Actual terminal exit 0; combined log SHA256 d1666aa29d1cdd91bc41422ad69bb22d7f2667988f63eea9b4cbe0bf08e65569 |
| Private projection strict validation | passed | True | ENVO:01000017 | Actual terminal exit 0; combined log SHA256 d1666aa29d1cdd91bc41422ad69bb22d7f2667988f63eea9b4cbe0bf08e65569 |
| Complete private concept conservation | passed | True | ENVO:01000017 | Only the target graph changes; 3217 unrelated complete concepts unchanged. |
| Applied repository gates | skipped | True | ENVO:01000017 | The proposal remains private. The running full QC concerns the previous committed batch and cannot certify this graph. |

## Scientific And Domain Assessments

### Material identity and three-source observations

identity: supported. Targets: ENVO:01000017.

Retain ENVO sand, its particulate-material parent and the existing exclusion of contextual GOLD soil. BacDive Sandy remains a close mapping and related synonym. PREGO and BacDive taxa remain ranked source occurrences rather than experimentally demonstrated mechanisms.

### Inoculation-to-contact-angle treatment response

graph: supported. Targets: ENVO:01000017.

Three nodes and two cited edges record the sand model and increased contact angle under the tested UD1022 treatment. Original methods and Figure 4b support this bounded response; no gene, exudate or protein is asserted as its isolated cause.

### Input conservation and application boundary

provenance: supported. Targets: ENVO:01000017.

Closed-schema, strict and whole-corpus private checks pass. No actual graph event, maintained change or application gate is represented as complete.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed overlay after joint integration proof.

- Preserve the material identity, all three source attestations, all ranked taxa and unrelated concepts.
- Append actual curation/history events, inspect the generated canary and complete the applicable causal, strict, evidence, reproduction, ontology and full QC checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sand.yaml; Whole maintained record and exact source rows captured by sand-material-exact-identity-rows.json and sand-material-source-observation-rows.json | supports | The material identity, canonical ENVO parent and close BacDive mapping are retained. Counts of 607 strains, 299 organisms and 31 taxa retain their distinct units. Later 91 BioSamples and beach-sand triad summaries do not replace those observations or redefine the generic material. |
| E2 | https://doi.org/10.1002/vzj2.20274; Original Methods 2.1 and 2.2.2, pages 2–3; Results 3.3, pages 4–5; Figure 4b, page 6 visually inspected | supports | In washed, sterilized quartz sand, UD1022 inoculation increases water contact angle on air-dried particles relative to the no-bacteria control. The reported means are 66.1 and 30.8 degrees, each with SD 2.7 degrees and six replicates. The total treatment response does not establish a particular molecular mediator. |
| E3 | src/habitatmech/seed.py; Private whole-corpus native projection; complete target projection read | supports | Only the target causal_graphs field changes. All 3217 unrelated complete concepts remain unchanged; the three source attestations, 49 ranked occurrence entries, identity and history are preserved. |
| E4 | scripts/record_review.py; Native inspection before assessment; 20 exact committed target/context inputs | supports | Target and maintained input bytes are captured at b72eb9bb96f015426d9653a915ed411143dc3621. Original source, source assessment and candidate/projection hashes are preserved privately. |

## Limits And Additional Notes

- Private proposal only; no maintained application, actual curation events or whole-goal completion is claimed.
- Same-agent assessment of selected primary-source sections and figure; no independent peer review or raw-data statistical reanalysis.
- The washed quartz-sand preparation represents a narrow material example, not a field response for all sand habitats.
- Contact angles are below 90 degrees. No universal hydrophobic state, cumulative water-loss reduction or plant-growth benefit is inferred.
- The source reports time-dependent evaporation responses; Figure 7 was not visually inspected and is not used as graph evidence.
- No randomized allocation, blinded measurement or statistical significance test is established by the inspected Methods. The response is reported as measured means and SD.
- No exact gene, protein or iModulon mechanism is introduced. Mutant comparisons and exudate mediation are outside this graph.
- Original full organism or strain memberships were not reconstructed; current frozen inventories and every generated occurrence row were checked.
- The selected original was imported durably by the literature CLI with exit 2; Drive publication remains pending and is not claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T231856Z-sand-material-inoculation-contact-angle
kind: record
repository: CultureBotAI/HabitatMech
title: 'Sand: bounded bacterial-inoculation contact-angle response'
started_at: '2026-12-11T23:11:00Z'
finished_at: '2026-12-11T23:18:56Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-record, original-source and complete private-projection
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The existing three-source sand identity and source handling are supported.
  A private graph represents an increased measured water contact angle after UD1022
  treatment of quartz sand. The proposal preserves every non-graph target field and
  remains unapplied.
source:
  git_revision: b72eb9bb96f015426d9653a915ed411143dc3621
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 27ceb623659c465cf5d03d2340d91ef04ce212bde559e8d885716fec652fa93b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: fa95313c8cfb01f7d6e8f527b16105585723ee261820d0a956024633472df8b4
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 97ad861617bf3f1f0da3caf08b5ac0229990535c8119f08adf90eda23123b87d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/sand.yaml
    sha256: a050d8356ea28febd29a2f0da694460c044845c12b6e8758b2cb669029a66710
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
- target_id: ENVO:01000017
  path: data/habitats/terrestrial/sand.yaml
  label: sand
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_isolation_sources.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_source_taxa.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native material identity, source observations or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Native experimental graph overlay to create
scope:
  description: Whole maintained target and private projection, three source-concept
    decisions, source occurrence rows, canonical identity/parent rows and selected
    original-paper Methods, Results and Figure 4b.
  selection: One remaining graphless material owner on the frozen soil-source routes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000017
  exclusions:
  - target: Universal field responses, sandy deserts, exact molecular mediators and
      protein exemplars
    reason: The selected comparison establishes a laboratory treatment response in
      quartz sand; these broader claims require separate evidence.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sand.yaml
  locator: Whole maintained record and exact source rows captured by sand-material-exact-identity-rows.json
    and sand-material-source-observation-rows.json
  summary: The material identity, canonical ENVO parent and close BacDive mapping
    are retained. Counts of 607 strains, 299 organisms and 31 taxa retain their distinct
    units. Later 91 BioSamples and beach-sand triad summaries do not replace those
    observations or redefine the generic material.
  accessed_at: '2026-12-11T23:18:56Z'
  support: supports
  snapshot_sha256: e77063cc3ff2ae41e2ef19d3d872ce1d4788fae6831fb8fbf565d61bd3fa088b
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/vzj2.20274
  locator: Original Methods 2.1 and 2.2.2, pages 2–3; Results 3.3, pages 4–5; Figure
    4b, page 6 visually inspected
  summary: In washed, sterilized quartz sand, UD1022 inoculation increases water contact
    angle on air-dried particles relative to the no-bacteria control. The reported
    means are 66.1 and 30.8 degrees, each with SD 2.7 degrees and six replicates.
    The total treatment response does not establish a particular molecular mediator.
  accessed_at: '2026-12-11T23:18:56Z'
  support: supports
  snapshot_sha256: 3613f7761c719e7db9f574cdfd8e2e2021400e06e5bce7051a321b920dfe79c5
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private whole-corpus native projection; complete target projection read
  summary: Only the target causal_graphs field changes. All 3217 unrelated complete
    concepts remain unchanged; the three source attestations, 49 ranked occurrence
    entries, identity and history are preserved.
  accessed_at: '2026-12-11T23:18:56Z'
  support: supports
  snapshot_sha256: 80f6d1965359fdbf6015f03b0b72f58508d0bf4438774796c9a59a0b62ded0bb
- evidence_id: E4
  kind: validation
  reference: scripts/record_review.py
  locator: Native inspection before assessment; 20 exact committed target/context
    inputs
  summary: Target and maintained input bytes are captured at b72eb9bb96f015426d9653a915ed411143dc3621.
    Original source, source assessment and candidate/projection hashes are preserved
    privately.
  accessed_at: '2026-12-11T23:18:56Z'
  support: supports
  snapshot_sha256: 0322866580f174f35a05ce05e4c85793f1b6a01ff8f7cb36eb9bdb0b6bfb0261
checks:
- check_id: C1
  name: Candidate closed-schema validation
  command: just validate-causal .temp/soil-causal-20261210/sand-material-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: Actual tool session 46531 exited 0 with No issues found; exact candidate
    hash verified.
- check_id: C2
  name: Maintained record strict validation
  command: just validate-strict data/habitats/terrestrial/sand.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: Actual terminal exit 0; combined log SHA256 d1666aa29d1cdd91bc41422ad69bb22d7f2667988f63eea9b4cbe0bf08e65569
- check_id: C3
  name: Private projection strict validation
  command: just validate-strict .temp/soil-causal-20261210/sand-material-proof/sand.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: Actual terminal exit 0; combined log SHA256 d1666aa29d1cdd91bc41422ad69bb22d7f2667988f63eea9b4cbe0bf08e65569
- check_id: C4
  name: Complete private concept conservation
  command: uv run python .temp/soil-causal-20261210/prepare_and_prove_sand_material.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: Only the target graph changes; 3217 unrelated complete concepts unchanged.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:01000017
  summary: The proposal remains private. The running full QC concerns the previous
    committed batch and cannot certify this graph.
findings: []
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and three-source observations
  outcome: supported
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E1
  summary: Retain ENVO sand, its particulate-material parent and the existing exclusion
    of contextual GOLD soil. BacDive Sandy remains a close mapping and related synonym.
    PREGO and BacDive taxa remain ranked source occurrences rather than experimentally
    demonstrated mechanisms.
- assessment_id: A2
  area: graph
  topic: Inoculation-to-contact-angle treatment response
  outcome: supported
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E2
  summary: Three nodes and two cited edges record the sand model and increased contact
    angle under the tested UD1022 treatment. Original methods and Figure 4b support
    this bounded response; no gene, exudate or protein is asserted as its isolated
    cause.
- assessment_id: A3
  area: provenance
  topic: Input conservation and application boundary
  outcome: supported
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E3
  - E4
  summary: Closed-schema, strict and whole-corpus private checks pass. No actual graph
    event, maintained change or application gate is represented as complete.
actions:
- action_id: A1
  description: Apply the reviewed overlay after joint integration proof.
  finding_ids: []
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Native experimental graph overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve the material identity, all three source attestations, all ranked taxa
    and unrelated concepts.
  - Append actual curation/history events, inspect the generated canary and complete
    the applicable causal, strict, evidence, reproduction, ontology and full QC checks.
limitations:
- Private proposal only; no maintained application, actual curation events or whole-goal
  completion is claimed.
- Same-agent assessment of selected primary-source sections and figure; no independent
  peer review or raw-data statistical reanalysis.
- The washed quartz-sand preparation represents a narrow material example, not a field
  response for all sand habitats.
- Contact angles are below 90 degrees. No universal hydrophobic state, cumulative
  water-loss reduction or plant-growth benefit is inferred.
- The source reports time-dependent evaporation responses; Figure 7 was not visually
  inspected and is not used as graph evidence.
- No randomized allocation, blinded measurement or statistical significance test is
  established by the inspected Methods. The response is reported as measured means
  and SD.
- No exact gene, protein or iModulon mechanism is introduced. Mutant comparisons and
  exudate mediation are outside this graph.
- Original full organism or strain memberships were not reconstructed; current frozen
  inventories and every generated occurrence row were checked.
- The selected original was imported durably by the literature CLI with exit 2; Drive
  publication remains pending and is not claimed.
links:
- https://doi.org/10.1002/vzj2.20274
related_reviews: []
```
