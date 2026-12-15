# Surface sediment bulk density and moisture after thin-layer placement at Avalon

- Review: 20261215T133008Z-avalon-salt-marsh-sediment-physical-properties
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:29:04.295770Z
- Finished UTC: 2026-12-15T13:30:08.845843Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface sediment at the two vegetated placement sites had higher dry bulk density and lower gravimetric moisture than at the untreated site more than six years after restoration.

## Scope And Provenance

Direct physical properties of Avalon salt-marsh surface sediment in August 2023.

Selection: A graphless sediment owner with an independent field comparison after dredged-sediment placement.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.96f7d4c555 | data/habitats/aquatic/salt_marsh_sediment.yaml | generated | Salt marsh sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing record | passed | True | habitatmech:GOLD.96f7d4c555 | Closed-schema validation passed. |
| Existing record strict validation | passed | True | habitatmech:GOLD.96f7d4c555 | Strict validation passed. |
| Proposed graph | passed | True | habitatmech:GOLD.96f7d4c555 | The native graph validator accepted the candidate. |
| Native full-corpus projection and target validation | passed | True | habitatmech:GOLD.96f7d4c555 | One of 3,218 concepts changed. Prior target fields were retained and the proposed record passed strict validation. |

## Scientific And Domain Assessments

### Surface sediment of a vegetated coastal salt marsh

identity: supported. Targets: habitatmech:GOLD.96f7d4c555.

The authors sampled the surface marsh sediment after placement. The study is a separate site-specific example for this habitat.

### Bulk density and gravimetric moisture

evidence: supported. Targets: habitatmech:GOLD.96f7d4c555.

Both outcomes are direct physical measurements on the station composites. They compare the treatment and reference sites at the same sampling date.

### Field study boundary

graph: concern. Targets: habitatmech:GOLD.96f7d4c555.

Placement was an actual restoration intervention. Its nonrandomized sites, particularly the single untreated site, limit causal inference from this cross-sectional comparison.

## Findings

### F1: Avalon field measurements provide a scoped comparison for this graphless sediment material

minor / open / confirmed; issue key: salt-marsh-sediment-avalon-placement-physical-properties.

The August 2023 data compare physical properties of vegetated surface sediment at two placement sites and one untreated site in the same marsh.

## Recommended Actions And Acceptance Checks

### A1

Add the measured bulk density and gravimetric moisture comparisons at Avalon.

- Compare the two physical rows with the original Table 1 and retain the nested field design.
- Force the native canary and confirm the original habitat content, mapping and historical events reproduce.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/salt_marsh_sediment.yaml; Complete generated habitat and history | supports | The minted marine intertidal salt-marsh material has sediment as its parent and nine GOLD organism assertions. No graph is present at the reviewed base. |
| E2 | data/raw/gold_ecosystem_paths.tsv; GOLD node 5590, Environmental &gt; Aquatic &gt; Marine &gt; Intertidal zone &gt; Salt marsh sediment | supports | The frozen path identifies sediment within a marine intertidal salt marsh. Its nine counts are organism assertions. |
| E3 | reviews/structured/20261012T115122Z-salt_marsh_sediment-followup/review.yaml; Exact-owner follow-up F1 and F2 | context_only | The placement under sediment resolved the earlier F1. The unexpressed narrow mapping endpoint remains open in F2. |
| E4 | https://doi.org/10.3389/fevo.2025.1605785; Cheng, Berkowitz and White (2025), sections 2.1–2.3, Figure 1 and the Table 1 caption | supports | Two vegetated salt-marsh sites near Avalon, New Jersey received dredged sediment in 2016. One vegetated site had no placement. The August 2023 comparison used three stations per site, with duplicate 0–5 cm cores composited into one characterization sample per station. |
| E5 | https://doi.org/10.3389/fevo.2025.1605785; Section 2.3, section 3.1 and Table 1, printed page 5, bulk density row | supports | Bulk density is dry sample mass per core volume. Means and standard errors were 0.66 ± 0.06 g/cm³ in placement sediment and 0.24 ± 0.02 g/cm³ at the untreated site. The table uses different letters for the two means. |
| E6 | https://doi.org/10.3389/fevo.2025.1605785; Section 2.3, section 3.1 and Table 1, printed page 5, moisture content row | supports | Gravimetric moisture was measured from mass loss on drying. The reported moisture contents were 49.1 ± 3.02 weight percent at the placement sites and 75.8 ± 1.42 weight percent at the untreated site. The table uses different letters for the two means. |

## Limits And Additional Notes

- The two placement sites and single control site were not randomly assigned. Sampling stations were nested within sites and duplicate surface cores were composited. The August 2023 comparison cannot by itself attribute site differences solely to placement or quantify change from baseline.
- The physical measurements are distinct from the separate nitrogen cycling incubation. The report does not identify the Avalon samples with GOLD organism occurrences.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T133008Z-avalon-salt-marsh-sediment-physical-properties
kind: record
repository: CultureBotAI/HabitatMech
title: Surface sediment bulk density and moisture after thin-layer placement at Avalon
started_at: '2026-12-15T13:29:04.295770Z'
finished_at: '2026-12-15T13:30:08.845843Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original site and sampling design, physical
    measurement definitions, results and the two rows in the publisher’s Table 1.
    The original source record and both earlier reviews were checked.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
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
  - path: data/habitats/aquatic/salt_marsh_sediment.yaml
    sha256: 1aca40b74106dcc0f81f196598916683a1dec485894a3c7c501aea4a4f2f7e5f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T111110Z-salt_marsh_sediment/review.yaml
    sha256: 4b289c0215ee3489a3d27fc8d0834ff8a960cd898ddea17e68b8263b35935007
    role: context
  - path: reviews/structured/20261012T115122Z-salt_marsh_sediment-followup/review.yaml
    sha256: 496a4a8e9739fdd649e164a25c9de467829fba7086553dbafaa992c6b763d36c
    role: context
targets:
- target_id: habitatmech:GOLD.96f7d4c555
  path: data/habitats/aquatic/salt_marsh_sediment.yaml
  kind: generated
  label: Salt marsh sediment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh_sediment.yaml
    role: Native graph overlay for the salt-marsh sediment material
scope:
  description: Direct physical properties of Avalon salt-marsh surface sediment in
    August 2023.
  selection: A graphless sediment owner with an independent field comparison after
    dredged-sediment placement.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.96f7d4c555
summary: Surface sediment at the two vegetated placement sites had higher dry bulk
  density and lower gravimetric moisture than at the untreated site more than six
  years after restoration.
checks:
- check_id: C1
  name: Existing record
  command: just validate data/habitats/aquatic/salt_marsh_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  summary: Closed-schema validation passed.
- check_id: C2
  name: Existing record strict validation
  command: just validate-strict data/habitats/aquatic/salt_marsh_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  summary: Strict validation passed.
- check_id: C3
  name: Proposed graph
  command: just validate-causal .temp/avalon-physical/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  summary: The native graph validator accepted the candidate.
- check_id: C4
  name: Native full-corpus projection and target validation
  command: just validate-strict .temp/avalon-physical/salt_marsh_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  summary: One of 3,218 concepts changed. Prior target fields were retained and the
    proposed record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/salt_marsh_sediment.yaml
  locator: Complete generated habitat and history
  summary: The minted marine intertidal salt-marsh material has sediment as its parent
    and nine GOLD organism assertions. No graph is present at the reviewed base.
  support: supports
  accessed_at: '2026-12-15T13:30:08.813350Z'
  snapshot_sha256: 1aca40b74106dcc0f81f196598916683a1dec485894a3c7c501aea4a4f2f7e5f
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD node 5590, Environmental > Aquatic > Marine > Intertidal zone > Salt
    marsh sediment
  summary: The frozen path identifies sediment within a marine intertidal salt marsh.
    Its nine counts are organism assertions.
  support: supports
  accessed_at: '2026-12-15T13:30:08.813350Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261012T115122Z-salt_marsh_sediment-followup/review.yaml
  locator: Exact-owner follow-up F1 and F2
  summary: The placement under sediment resolved the earlier F1. The unexpressed narrow
    mapping endpoint remains open in F2.
  support: context_only
  accessed_at: '2026-12-15T13:30:08.813350Z'
  snapshot_sha256: 496a4a8e9739fdd649e164a25c9de467829fba7086553dbafaa992c6b763d36c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fevo.2025.1605785
  locator: Cheng, Berkowitz and White (2025), sections 2.1–2.3, Figure 1 and the Table
    1 caption
  summary: Two vegetated salt-marsh sites near Avalon, New Jersey received dredged
    sediment in 2016. One vegetated site had no placement. The August 2023 comparison
    used three stations per site, with duplicate 0–5 cm cores composited into one
    characterization sample per station.
  support: supports
  accessed_at: '2026-12-15T13:30:08.813350Z'
  snapshot_sha256: c81491031ce17b3d23e682281b90c3478cb1f359096f15b79c56918a9398308a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fevo.2025.1605785
  locator: Section 2.3, section 3.1 and Table 1, printed page 5, bulk density row
  summary: Bulk density is dry sample mass per core volume. Means and standard errors
    were 0.66 ± 0.06 g/cm³ in placement sediment and 0.24 ± 0.02 g/cm³ at the untreated
    site. The table uses different letters for the two means.
  support: supports
  accessed_at: '2026-12-15T13:30:08.813350Z'
  snapshot_sha256: c81491031ce17b3d23e682281b90c3478cb1f359096f15b79c56918a9398308a
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fevo.2025.1605785
  locator: Section 2.3, section 3.1 and Table 1, printed page 5, moisture content
    row
  summary: Gravimetric moisture was measured from mass loss on drying. The reported
    moisture contents were 49.1 ± 3.02 weight percent at the placement sites and 75.8
    ± 1.42 weight percent at the untreated site. The table uses different letters
    for the two means.
  support: supports
  accessed_at: '2026-12-15T13:30:08.813350Z'
  snapshot_sha256: c81491031ce17b3d23e682281b90c3478cb1f359096f15b79c56918a9398308a
assessments:
- assessment_id: A1
  area: identity
  topic: Surface sediment of a vegetated coastal salt marsh
  outcome: supported
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The authors sampled the surface marsh sediment after placement. The study
    is a separate site-specific example for this habitat.
- assessment_id: A2
  area: evidence
  topic: Bulk density and gravimetric moisture
  outcome: supported
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Both outcomes are direct physical measurements on the station composites.
    They compare the treatment and reference sites at the same sampling date.
- assessment_id: A3
  area: graph
  topic: Field study boundary
  outcome: concern
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Placement was an actual restoration intervention. Its nonrandomized sites,
    particularly the single untreated site, limit causal inference from this cross-sectional
    comparison.
findings:
- finding_id: F1
  issue_key: salt-marsh-sediment-avalon-placement-physical-properties
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Avalon field measurements provide a scoped comparison for this graphless
    sediment material
  description: The August 2023 data compare physical properties of vegetated surface
    sediment at two placement sites and one untreated site in the same marsh.
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh_sediment.yaml
    role: Native graph overlay for the salt-marsh sediment material
actions:
- action_id: A1
  description: Add the measured bulk density and gravimetric moisture comparisons
    at Avalon.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.96f7d4c555
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh_sediment.yaml
    role: Native graph overlay for the salt-marsh sediment material
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Compare the two physical rows with the original Table 1 and retain the nested
    field design.
  - Force the native canary and confirm the original habitat content, mapping and
    historical events reproduce.
limitations:
- The two placement sites and single control site were not randomly assigned. Sampling
  stations were nested within sites and duplicate surface cores were composited. The
  August 2023 comparison cannot by itself attribute site differences solely to placement
  or quantify change from baseline.
- The physical measurements are distinct from the separate nitrogen cycling incubation.
  The report does not identify the Avalon samples with GOLD organism occurrences.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T115122Z-salt_marsh_sediment-followup
  relationship: Exact-owner follow-up. Material placement F1 remains resolved and
    mapping-endpoint F2 remains open.
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T111110Z-salt_marsh_sediment
  relationship: Original material-placement F1 was resolved in the October follow-up.
```
