# Measured field pH and dissolved metals along the Orchard Mine limestone drain

- Review: 20261215T174231Z-orchard-acid-mine-drainage-chemistry
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T17:40:15.576666Z
- Finished UTC: 2026-12-15T17:42:31.820863Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On 16 August 1995, Orchard Mine drain 1 received water at pH 3.4 and discharged water at pH 6.8, 24.4 m downstream. Dissolved iron was 1.37 mg/L at the inlet and 0.003 mg/L at the outlet. Dissolved aluminium was 0.83 and 0.03 mg/L at those positions.

## Scope And Provenance

One field profile in an experimental oxic limestone drain at the Orchard Mine, Pennsylvania.

Selection: The acidic inflow directly matches the native definition. The effluent is the water measured after passage through the drain. The paper supplies dated location-specific chemistry for both sampling positions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001997 | data/habitats/aquatic/acid_mine_drainage.yaml | generated | acid mine drainage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:00001997 | The native acid mine drainage record passed closed-schema validation. |
| Proposed overlay | passed | True | ENVO:00001997 | The four-edge field graph passed native validation. |
| Projected record | passed | True | ENVO:00001997 | The projected record passed strict validation. |
| Native projection | passed | True | ENVO:00001997 | Only the acid mine drainage record changed among 3,218 native concepts. All record paths matched. |

## Scientific And Domain Assessments

### Acidic mine discharge as the measured material

identity: supported. Targets: ENVO:00001997.

The authors traced the acidic inlet water to the mine entrance. Their field treatment provides an example of this habitat and its chemistry. The source annotations and associated taxa have their own provenance.

### One dated field profile and three distinct analytical endpoints

graph: supported. Targets: ENVO:00001997.

Meter measurements establish the inlet and outlet pH. Filtered subsamples establish dissolved iron and aluminium concentrations at those positions. The three endpoints share one drain profile.

## Findings

### F1: The acid mine drainage record lacks a directly measured limestone-drain field profile

minor / open / confirmed; issue key: envo-00001997-orchard-mine-limestone-drain-water-chemistry.

The Orchard Mine experiment documents the field pH and dissolved iron and aluminium concentrations of water entering and leaving an oxic limestone drain.

## Recommended Actions And Acceptance Checks

### ACT1

Add the directly measured inlet and outlet chemistry of the 16 August profile in Orchard Mine drain 1.

- Verify the date, 0 m and 24.4 m positions, three endpoint pairs, units and filter cutoff against Methods and Table 2.
- Inspect the forced canary. Verify both parent IDs, all three source-attestation counts and units, aliases, taxa and prior events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/acid_mine_drainage.yaml; Definition, source attestations, hierarchy, aliases and current graph content | supports | ENVO defines this water by its mine-drainage origin and acidic pH. The two GOLD paths report 18 and 16 organism assertions. PREGO separately reports three taxon assertions. The source record has no graph. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00001997 and the native mine-drainage records | supports | The exact native owner names acid mine drainage. Neighboring native records distinguish general mine water, subsurface mine groundwater, and material in contact with mine drainage. |
| E3 | reviews/structured/20261011T215941Z-acid_mine_drainage-followup/review.yaml; Follow-up findings F1 and F2 | supports | The guarded groundwater-context parent exclusion was resolved and the ontology synonym-scope question remains open. Neither issue concerns the field chemistry. |
| E4 | https://doi.org/10.1016/S0883-2927(98)00066-3; Cravotta and Trahan (1999), sections 2.1–2.2, pp. 583–585, Figure 1 | supports | Acidic discharge from the collapsed Orchard Mine entrance in Pennsylvania was routed through three parallel limestone drains. Drain 1 was sampled along its length. The untreated overflow ditch was sampled separately. |
| E5 | https://doi.org/10.1016/S0883-2927(98)00066-3; Table 2, p. 589, 0 and 24.4 m columns for 16 August 1995, pH row and section 2.2 | supports | Field pH was 3.4 at the inlet and 6.8 at the outflow of drain 1. The profile is specific to one date and one drain. |
| E6 | https://doi.org/10.1016/S0883-2927(98)00066-3; Table 2, p. 589, Fe and Al rows, footnote a and section 2.2 | supports | In the same profile, dissolved iron was 1.37 mg/L at the inlet and 0.003 mg/L at the outlet. Dissolved aluminium was 0.83 and 0.03 mg/L, respectively. The study filtered the water at 0.45 µm before analysing these elemental concentrations. |
| E7 | https://doi.org/10.1016/S0883-2927(98)00066-3; Table 2, notes b and c, and section 3.1 | supports | Residence times and saturation indices were computed. Particulate transport was separately observed. A difference in dissolved concentration alone cannot quantify deposited metal or its mineral form. |

## Limits And Additional Notes

- Only one August profile in one drain supplies these values. The other parallel drains, the separate untreated bypass, and the yearlong pooled results have different sampling scopes.
- The dissolved concentrations cannot quantify net metal deposition, discharge loads, or the identity of a precipitate. The sampling positions do not establish the fate of a single tracked parcel.
- The study separately calculated residence time and mineral saturation. No broader treatment efficiency or mechanistic allocation is proposed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T174231Z-orchard-acid-mine-drainage-chemistry
kind: record
repository: CultureBotAI/HabitatMech
title: Measured field pH and dissolved metals along the Orchard Mine limestone drain
started_at: '2026-12-15T17:40:15.576666Z'
finished_at: '2026-12-15T17:42:31.820863Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original peer-reviewed article, including
    Table 2 and the sampling methods. An independent second reader confirmed the date,
    water sampling positions, units, sample fraction and six endpoint values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On 16 August 1995, Orchard Mine drain 1 received water at pH 3.4 and discharged
  water at pH 6.8, 24.4 m downstream. Dissolved iron was 1.37 mg/L at the inlet and
  0.003 mg/L at the outlet. Dissolved aluminium was 0.83 and 0.03 mg/L at those positions.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/acid_mine_drainage.yaml
    sha256: aa49391c9e18ea4147f5053d89d5ee5cc3b200fa9c74a8398d2f087a08145acb
    role: target
  - path: data/habitats/aquatic/mine_drainage.yaml
    sha256: e823f6b3886057260d53e2236852b5872ef27e6ec4068dd0eb08d9507901a42a
    role: context
  - path: data/habitats/aquatic/mine_water__20810f85.yaml
    sha256: ce68c44f85dbf55c25836a78de951d50ede9901bce95ee95914a6c81cf2cfb56
    role: context
  - path: data/habitats/engineered/mine_water.yaml
    sha256: f70117d4bfd21abeb7a21a372f7df3fa6e16c13601c53439a193fa757b6dce65
    role: context
  - path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
    sha256: 357ebec47f6fd56e12995e70ca8cf787d5fddeaf642dd03ff191a6f2d711f33d
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: reviews/structured/20261011T212749Z-acid_mine_drainage/review.yaml
    sha256: a85a059a6c837238977fd958df9012af0134c9f365d33638e2cdd032710e6b82
    role: context
  - path: reviews/structured/20261011T215941Z-acid_mine_drainage-followup/review.yaml
    sha256: 3d0894f324fcfa9d76c7fe955a5ca83f82887fd7cc6573aa4e7d0f090ee09553
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00001997
  label: acid mine drainage
  path: data/habitats/aquatic/acid_mine_drainage.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_mine_drainage.yaml
    role: Authoritative causal graph overlay
scope:
  description: One field profile in an experimental oxic limestone drain at the Orchard
    Mine, Pennsylvania.
  selection: The acidic inflow directly matches the native definition. The effluent
    is the water measured after passage through the drain. The paper supplies dated
    location-specific chemistry for both sampling positions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001997
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/acid_mine_drainage.yaml
  locator: Definition, source attestations, hierarchy, aliases and current graph content
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: ENVO defines this water by its mine-drainage origin and acidic pH. The
    two GOLD paths report 18 and 16 organism assertions. PREGO separately reports
    three taxon assertions. The source record has no graph.
  snapshot_sha256: aa49391c9e18ea4147f5053d89d5ee5cc3b200fa9c74a8398d2f087a08145acb
- evidence_id: E2
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00001997 and the native mine-drainage records
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: The exact native owner names acid mine drainage. Neighboring native records
    distinguish general mine water, subsurface mine groundwater, and material in contact
    with mine drainage.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261011T215941Z-acid_mine_drainage-followup/review.yaml
  locator: Follow-up findings F1 and F2
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: The guarded groundwater-context parent exclusion was resolved and the ontology
    synonym-scope question remains open. Neither issue concerns the field chemistry.
  snapshot_sha256: 3d0894f324fcfa9d76c7fe955a5ca83f82887fd7cc6573aa4e7d0f090ee09553
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0883-2927(98)00066-3
  locator: Cravotta and Trahan (1999), sections 2.1–2.2, pp. 583–585, Figure 1
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: Acidic discharge from the collapsed Orchard Mine entrance in Pennsylvania
    was routed through three parallel limestone drains. Drain 1 was sampled along
    its length. The untreated overflow ditch was sampled separately.
  snapshot_sha256: 613e08b02314f070159debbdfd92502a783f5d92dca7a3b07fd9c9f7f659838b
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/S0883-2927(98)00066-3
  locator: Table 2, p. 589, 0 and 24.4 m columns for 16 August 1995, pH row and section
    2.2
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: Field pH was 3.4 at the inlet and 6.8 at the outflow of drain 1. The profile
    is specific to one date and one drain.
  snapshot_sha256: 613e08b02314f070159debbdfd92502a783f5d92dca7a3b07fd9c9f7f659838b
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/S0883-2927(98)00066-3
  locator: Table 2, p. 589, Fe and Al rows, footnote a and section 2.2
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: In the same profile, dissolved iron was 1.37 mg/L at the inlet and 0.003
    mg/L at the outlet. Dissolved aluminium was 0.83 and 0.03 mg/L, respectively.
    The study filtered the water at 0.45 µm before analysing these elemental concentrations.
  snapshot_sha256: 613e08b02314f070159debbdfd92502a783f5d92dca7a3b07fd9c9f7f659838b
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/S0883-2927(98)00066-3
  locator: Table 2, notes b and c, and section 3.1
  accessed_at: '2026-12-15T17:42:31.820863Z'
  support: supports
  summary: Residence times and saturation indices were computed. Particulate transport
    was separately observed. A difference in dissolved concentration alone cannot
    quantify deposited metal or its mineral form.
  snapshot_sha256: 613e08b02314f070159debbdfd92502a783f5d92dca7a3b07fd9c9f7f659838b
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/aquatic/acid_mine_drainage.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001997
  summary: The native acid mine drainage record passed closed-schema validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/orchard/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001997
  summary: The four-edge field graph passed native validation.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/orchard/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001997
  summary: The projected record passed strict validation.
- check_id: C4
  name: Native projection
  command: python .temp/orchard/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001997
  summary: Only the acid mine drainage record changed among 3,218 native concepts.
    All record paths matched.
assessments:
- assessment_id: A1
  area: identity
  topic: Acidic mine discharge as the measured material
  outcome: supported
  target_ids:
  - ENVO:00001997
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The authors traced the acidic inlet water to the mine entrance. Their field
    treatment provides an example of this habitat and its chemistry. The source annotations
    and associated taxa have their own provenance.
- assessment_id: A2
  area: graph
  topic: One dated field profile and three distinct analytical endpoints
  outcome: supported
  target_ids:
  - ENVO:00001997
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: Meter measurements establish the inlet and outlet pH. Filtered subsamples
    establish dissolved iron and aluminium concentrations at those positions. The
    three endpoints share one drain profile.
findings:
- finding_id: F1
  issue_key: envo-00001997-orchard-mine-limestone-drain-water-chemistry
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The acid mine drainage record lacks a directly measured limestone-drain field
    profile
  description: The Orchard Mine experiment documents the field pH and dissolved iron
    and aluminium concentrations of water entering and leaving an oxic limestone drain.
  target_ids:
  - ENVO:00001997
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_mine_drainage.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
actions:
- action_id: ACT1
  description: Add the directly measured inlet and outlet chemistry of the 16 August
    profile in Orchard Mine drain 1.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00001997
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_mine_drainage.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Verify the date, 0 m and 24.4 m positions, three endpoint pairs, units and filter
    cutoff against Methods and Table 2.
  - Inspect the forced canary. Verify both parent IDs, all three source-attestation
    counts and units, aliases, taxa and prior events.
limitations:
- Only one August profile in one drain supplies these values. The other parallel drains,
  the separate untreated bypass, and the yearlong pooled results have different sampling
  scopes.
- The dissolved concentrations cannot quantify net metal deposition, discharge loads,
  or the identity of a precipitate. The sampling positions do not establish the fate
  of a single tracked parcel.
- The study separately calculated residence time and mineral saturation. No broader
  treatment efficiency or mechanistic allocation is proposed.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T215941Z-acid_mine_drainage-followup
  relationship: Preserves resolved F1 on the context parent and open F2 on ontology
    synonym scope.
```
