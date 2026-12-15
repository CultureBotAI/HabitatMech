# Aerobic carbon-tracer conversion in Bonneville salt-pan sediment

- Review: 20261215T112150Z-salt-pan-sediment-carbon-tracers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:19:51Z
- Finished UTC: 2026-12-15T11:21:50Z
- Reviewer: Codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

McGonigle et al. found carbon-13 from separately supplied glucose and acetate in headspace carbon dioxide across twelve Bonneville site–layer categories. The sediment record can represent the measured material and endpoint from this existing experiment.

## Scope And Provenance

Sediment-material placement, primary isotope assay and prior scientific findings.

Selection: The graphless minted salt-flat/salt-pan sediment record beneath ENVO:00002007.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1bb701a40c | data/habitats/aquatic/salt_flat_salt_pan_sediment.yaml | generated | Salt flat/Salt pan sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete overlay | passed | True | habitatmech:GOLD.1bb701a40c | The proposed sediment overlay passed native validation. |
| Generated record | passed | True | habitatmech:GOLD.1bb701a40c | The full projected sediment record passed strict validation. |
| Single-owner projection | passed | True | habitatmech:GOLD.1bb701a40c | Among the 3,218 native concepts, only the sediment owner acquired the proposed graph. |

## Scientific And Domain Assessments

### Sampled hypersaline salt-pan sediment

identity: supported. Targets: habitatmech:GOLD.1bb701a40c.

The sampled evaporite layers at the Utah site support placement as a material example. The sole broader parent remains sediment. The GOLD inventory and mapping endpoint are outside the mechanism evidence.

### Field provenance and ex situ tracer measurement

evidence: supported. Targets: habitatmech:GOLD.1bb701a40c.

Field sampling establishes the material example. The distinct glucose and acetate treatments and the headspace measurements are in vitro. Both conversions occurred across the same 12 site–layer categories, whose counts differ among the four sites.

### Experimental and source membership boundaries

scope: supported. Targets: habitatmech:GOLD.1bb701a40c.

The stable isotope labels trace substrate carbon into headspace carbon dioxide. The study gives no killed-sediment comparison, taxonomic assignment or field flux for these rows. Its September 2016 samples have no demonstrated link to the four original GOLD organism assertions.

### Experiment shared with the saline-pan feature

consistency: supported. Targets: habitatmech:GOLD.1bb701a40c.

The proposed graph explicitly identifies the same paper and incubation experiment already represented on the landform. The two records describe different source roles.

## Findings

### F1: A measured sediment tracer result is available for the salt-pan material

minor / open / confirmed; issue key: salt-pan-sediment-mcgonigle2022-aerobic-carbon-tracers.

Sediment from a named hypersaline salt pan supplied the assay material for two documented aerobic substrate conversions. The sediment record can represent these measured endpoints.

## Recommended Actions And Acceptance Checks

### R1

Add the scoped sediment-material graph and regenerate the sediment record.

- Verify all twelve site–layer cells separately in the two aerobic CO2 rows of Table 1.
- Identify the experiment already represented on the landform and retain the distinct sediment identity, four source assertions and open mapping finding.
- Record the actual native event and session history, and verify the complete forced canary against its event-bearing projection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD node 7962, environmental hypersaline salt-flat/salt-pan sediment | supports | The frozen source records a sediment material with four organism assertions. The inventory does not name those organisms. |
| E2 | data/habitats/aquatic/salt_flat_salt_pan_sediment.yaml; Grounding, source attestation, curation history and graph slot | supports | The NARROW, REVIEWED record has the sediment parent ENVO:00002007. Its GOLD attestation preserves the source path, node 7962, count four and unit ORGANISM. It currently has no mechanism graph. |
| E3 | reviews/structured/20261012T115111Z-salt_flat_salt_pan_sediment-followup/review.yaml; F1 and F2, following the October 12 initial review | supports | The current review resolves the incorrect material/feature placement. The narrow-mapping endpoint finding F2 remains open under issue 1398. This paper supplies an independently identified example of the deposited material. |
| E4 | https://doi.org/10.1128/msystems.00846-22; McGonigle et al. (2022), Sampling and DNA extraction, Stable isotope incubation experiments in Materials and Methods, Table 1 column headers | supports | Eight Bonneville Salt Flats sites were sampled in 2016. Four supplied sediment for incubation. The experiment included two layers at site 41, three at site 33, four at site 56 and three at site 12B. Material from the upper 30 cm was made into slurries for the assays. The original article is licensed CC BY 4.0. |
| E5 | https://doi.org/10.1128/msystems.00846-22; Table 1, aerobic glucose-to-CO2 and acetate-to-CO2 rows; Stable isotope incubation experiments in Results and Materials and Methods | supports | After 60 days in light at room temperature, each aerobic substrate had detectable headspace carbon-13 incorporation into CO2 in 12 of 12 site–layer entries. Each selected cell has one presence symbol. The authors explicitly describe a binary assay. |
| E6 | curation/causal_graphs/saline_pan.yaml; Existing Bonneville landform graph under ENVO:00000279 | supports | The landform graph records this same experiment on sediment from the Bonneville Salt Flats. The sediment record describes the incubated material itself. Counting studies requires treating these two records as one experiment. |
| E7 | curation/causal_graphs/salt_flat_salt_pan_sediment.yaml; Reviewed candidate overlay and standalone native projection | supports | The projection adds a five-node graph with separate substrate treatments and separate conversion edges. All 3,217 other native concepts matched their current counterparts. |

## Limits And Additional Notes

- Table 1 supplies binary conversion for the selected rows. It does not establish a rate, relative stimulation, biological fraction or responsible organism.
- The anaerobic table repeats a glucose-to-CO2 label and the incubation conditions differ in lighting. The proposal uses only the two explicitly labeled aerobic rows.
- The experiment is shared with the saline-pan feature graph. Original GOLD member identities and the open F2 mapping endpoint remain unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T112150Z-salt-pan-sediment-carbon-tracers
kind: record
repository: CultureBotAI/HabitatMech
title: Aerobic carbon-tracer conversion in Bonneville salt-pan sediment
started_at: '2026-12-15T11:19:51Z'
finished_at: '2026-12-15T11:21:50Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: self_review
  independence_basis: The curator inspected the original JATS table, methods, results
    and both native source reviews. A second agent independently verified the two
    aerobic rows, site-layer counts and reported controls against the same original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: McGonigle et al. found carbon-13 from separately supplied glucose and acetate
  in headspace carbon dioxide across twelve Bonneville site–layer categories. The
  sediment record can represent the measured material and endpoint from this existing
  experiment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/saline_pan.yaml
    sha256: 7daa94a33c4488f1cd3258c19d4e31472a2ea8e69985f216ce1bef00861ddc22
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/salt_flat_salt_pan_sediment.yaml
    sha256: 303823088827554f07dd1e7d7bdb0641c7017457dde41d2bab8c57f2d04feb2e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261012T111109Z-salt_flat_salt_pan_sediment/review.yaml
    sha256: 0f9770d1029727850989febebd504e6a7546b4701f4c8267eb973ce28567f793
    role: context
  - path: reviews/structured/20261012T115111Z-salt_flat_salt_pan_sediment-followup/review.yaml
    sha256: 96394bdc9c92937098817c437ecd07b382ba21d509ae3145d9d7609561e145c5
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.1bb701a40c
  path: data/habitats/aquatic/salt_flat_salt_pan_sediment.yaml
  label: Salt flat/Salt pan sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_flat_salt_pan_sediment.yaml
    role: Maintained mechanism overlay for the salt-pan sediment material
scope:
  description: Sediment-material placement, primary isotope assay and prior scientific
    findings.
  selection: The graphless minted salt-flat/salt-pan sediment record beneath ENVO:00002007.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1bb701a40c
checks:
- check_id: C1
  name: Complete overlay
  command: just validate-causal .temp/material/proposal/causal_graphs/salt_flat_salt_pan_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  summary: The proposed sediment overlay passed native validation.
- check_id: C2
  name: Generated record
  command: just validate-strict .temp/material/proposal/salt_flat_salt_pan_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  summary: The full projected sediment record passed strict validation.
- check_id: C3
  name: Single-owner projection
  command: seed.build_corpus and write_validated_habitat
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  summary: Among the 3,218 native concepts, only the sediment owner acquired the proposed
    graph.
evidence:
- evidence_id: E1
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD node 7962, environmental hypersaline salt-flat/salt-pan sediment
  summary: The frozen source records a sediment material with four organism assertions.
    The inventory does not name those organisms.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E2
  kind: record_content
  reference: data/habitats/aquatic/salt_flat_salt_pan_sediment.yaml
  locator: Grounding, source attestation, curation history and graph slot
  summary: The NARROW, REVIEWED record has the sediment parent ENVO:00002007. Its
    GOLD attestation preserves the source path, node 7962, count four and unit ORGANISM.
    It currently has no mechanism graph.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 303823088827554f07dd1e7d7bdb0641c7017457dde41d2bab8c57f2d04feb2e
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261012T115111Z-salt_flat_salt_pan_sediment-followup/review.yaml
  locator: F1 and F2, following the October 12 initial review
  summary: The current review resolves the incorrect material/feature placement. The
    narrow-mapping endpoint finding F2 remains open under issue 1398. This paper supplies
    an independently identified example of the deposited material.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 96394bdc9c92937098817c437ecd07b382ba21d509ae3145d9d7609561e145c5
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/msystems.00846-22
  locator: McGonigle et al. (2022), Sampling and DNA extraction, Stable isotope incubation
    experiments in Materials and Methods, Table 1 column headers
  summary: Eight Bonneville Salt Flats sites were sampled in 2016. Four supplied sediment
    for incubation. The experiment included two layers at site 41, three at site 33,
    four at site 56 and three at site 12B. Material from the upper 30 cm was made
    into slurries for the assays. The original article is licensed CC BY 4.0.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 87d1e096403fdeeaeddd2f2a920d23b7a5c89e7aac43af3f53cbaa1ff399180c
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/msystems.00846-22
  locator: Table 1, aerobic glucose-to-CO2 and acetate-to-CO2 rows; Stable isotope
    incubation experiments in Results and Materials and Methods
  summary: After 60 days in light at room temperature, each aerobic substrate had
    detectable headspace carbon-13 incorporation into CO2 in 12 of 12 site–layer entries.
    Each selected cell has one presence symbol. The authors explicitly describe a
    binary assay.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 87d1e096403fdeeaeddd2f2a920d23b7a5c89e7aac43af3f53cbaa1ff399180c
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/saline_pan.yaml
  locator: Existing Bonneville landform graph under ENVO:00000279
  summary: The landform graph records this same experiment on sediment from the Bonneville
    Salt Flats. The sediment record describes the incubated material itself. Counting
    studies requires treating these two records as one experiment.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 7daa94a33c4488f1cd3258c19d4e31472a2ea8e69985f216ce1bef00861ddc22
- evidence_id: E7
  kind: validation
  reference: curation/causal_graphs/salt_flat_salt_pan_sediment.yaml
  locator: Reviewed candidate overlay and standalone native projection
  summary: The projection adds a five-node graph with separate substrate treatments
    and separate conversion edges. All 3,217 other native concepts matched their current
    counterparts.
  accessed_at: '2026-12-15T11:21:50Z'
  support: supports
  snapshot_sha256: 3f6de08bc23af731b9c087d605dbd7d7f77955c01807b69c382ad7c81fb9fc4e
assessments:
- assessment_id: A1
  area: identity
  topic: Sampled hypersaline salt-pan sediment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The sampled evaporite layers at the Utah site support placement as a material
    example. The sole broader parent remains sediment. The GOLD inventory and mapping
    endpoint are outside the mechanism evidence.
- assessment_id: A2
  area: evidence
  topic: Field provenance and ex situ tracer measurement
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  evidence_ids:
  - E4
  - E5
  summary: Field sampling establishes the material example. The distinct glucose and
    acetate treatments and the headspace measurements are in vitro. Both conversions
    occurred across the same 12 site–layer categories, whose counts differ among the
    four sites.
- assessment_id: A3
  area: scope
  topic: Experimental and source membership boundaries
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The stable isotope labels trace substrate carbon into headspace carbon
    dioxide. The study gives no killed-sediment comparison, taxonomic assignment or
    field flux for these rows. Its September 2016 samples have no demonstrated link
    to the four original GOLD organism assertions.
- assessment_id: A4
  area: consistency
  topic: Experiment shared with the saline-pan feature
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  evidence_ids:
  - E2
  - E6
  - E7
  summary: The proposed graph explicitly identifies the same paper and incubation
    experiment already represented on the landform. The two records describe different
    source roles.
findings:
- finding_id: F1
  issue_key: salt-pan-sediment-mcgonigle2022-aerobic-carbon-tracers
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A measured sediment tracer result is available for the salt-pan material
  description: Sediment from a named hypersaline salt pan supplied the assay material
    for two documented aerobic substrate conversions. The sediment record can represent
    these measured endpoints.
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_flat_salt_pan_sediment.yaml
    role: Maintained mechanism overlay for the salt-pan sediment material
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  - E7
actions:
- action_id: R1
  description: Add the scoped sediment-material graph and regenerate the sediment
    record.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.1bb701a40c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_flat_salt_pan_sediment.yaml
    role: Maintained mechanism overlay for the salt-pan sediment material
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify all twelve site–layer cells separately in the two aerobic CO2 rows of Table
    1.
  - Identify the experiment already represented on the landform and retain the distinct
    sediment identity, four source assertions and open mapping finding.
  - Record the actual native event and session history, and verify the complete forced
    canary against its event-bearing projection.
limitations:
- Table 1 supplies binary conversion for the selected rows. It does not establish
  a rate, relative stimulation, biological fraction or responsible organism.
- The anaerobic table repeats a glucose-to-CO2 label and the incubation conditions
  differ in lighting. The proposal uses only the two explicitly labeled aerobic rows.
- The experiment is shared with the saline-pan feature graph. Original GOLD member
  identities and the open F2 mapping endpoint remain unresolved.
links:
- https://doi.org/10.1128/msystems.00846-22
- https://github.com/CultureBotAI/HabitatMech/issues/1398
```
