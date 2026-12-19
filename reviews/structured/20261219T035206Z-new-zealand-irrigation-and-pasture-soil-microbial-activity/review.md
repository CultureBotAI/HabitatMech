# Microbial biomass and activity in paired irrigated and unirrigated pastures in New Zealand

- Review: 20261219T035206Z-new-zealand-irrigation-and-pasture-soil-microbial-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:51:11.672529Z
- Finished UTC: 2026-12-19T03:52:06.484945Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Irrigated pasture soils had a lower fungal-to-bacterial lipid-marker ratio and higher substrate-induced respiration and aerobic nitrogen mineralization. Total microbial lipid biomass and basal respiration showed no significant paired differences.

## Scope And Provenance

Surface soils from 28 New Zealand pasture sites, with one irrigated and one unirrigated sampling area per site.

Selection: The PREGO pasture record identifies the grazed land-use setting. Lambie and colleagues sampled soils directly within intensively grazed pastures on the North and South islands. Their 28 pairs are independent of the two native taxon assertions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 264a3a12bb9ef4958eebe915087deb7af56e3178.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000266 | data/habitats/terrestrial/pasture.yaml | generated | pasture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000266 | The native validation passed. |
| overlay | passed | True | ENVO:00000266 | The native validation passed. |
| strict | passed | True | ENVO:00000266 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial biomass and activity in paired irrigated and unirrigated pastures in New Zealand

evidence: supported. Targets: ENVO:00000266.

Lambie and colleagues compared 0–10 cm soils from nearby irrigated and unirrigated areas at 28 intensively grazed sites. Fourteen sites were on each island. The paired areas were within 100 m on the same soil and landform, usually within the same farm. The mean within-site difference in total microbial phospholipid biomass was nonsignificant, although the irrigated group had the higher overall median. The fungal-to-bacterial lipid-marker ratio was lower in irrigated soil in the paired analysis (P &lt; 0.001). Absolute fungal biomass showed no significant difference. The study detected no significant paired difference in basal soil respiration. Overall medians were similar. Substrate-induced respiration was significantly higher in soils from irrigated areas. Figure 7b and the Results give different significance thresholds, so this edge records the supported direction. Aerobically mineralisable nitrogen was higher in soils from irrigated pastures (paired difference P &lt; 0.001). The assay measures mineralization potential in collected soil.

## Findings

### F1: The pasture record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: new-zealand-irrigation-and-pasture-soil-microbial-activity.

Lambie and colleagues compared 0–10 cm soils from nearby irrigated and unirrigated areas at 28 intensively grazed sites. Fourteen sites were on each island. The paired areas were within 100 m on the same soil and landform, usually within the same farm. The mean within-site difference in total microbial phospholipid biomass was nonsignificant, although the irrigated group had the higher overall median. The fungal-to-bacterial lipid-marker ratio was lower in irrigated soil in the paired analysis (P &lt; 0.001). Absolute fungal biomass showed no significant difference. The study detected no significant paired difference in basal soil respiration. Overall medians were similar. Substrate-induced respiration was significantly higher in soils from irrigated areas. Figure 7b and the Results give different significance thresholds, so this edge records the supported direction. Aerobically mineralisable nitrogen was higher in soils from irrigated pastures (paired difference P &lt; 0.001). The assay measures mineralization potential in collected soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Lambie et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pasture.yaml; Native identity and source attestation | supports | The PREGO pasture record identifies the grazed land-use setting. Lambie and colleagues sampled soils directly within intensively grazed pastures on the North and South islands. Their 28 pairs are independent of the two native taxon assertions. |
| E2 | https://doi.org/10.1071/SR21149; Experimental method, pp. 337–338, Table 1. | supports | Lambie and colleagues compared 0–10 cm soils from nearby irrigated and unirrigated areas at 28 intensively grazed sites. Fourteen sites were on each island. The paired areas were within 100 m on the same soil and landform, usually within the same farm. |
| E3 | https://doi.org/10.1071/SR21149; Microbial community structure, p. 341, Fig. 4e. | supports | The mean within-site difference in total microbial phospholipid biomass was nonsignificant, although the irrigated group had the higher overall median. |
| E4 | https://doi.org/10.1071/SR21149; Microbial community structure, pp. 341–342, Fig. 4f. | supports | The fungal-to-bacterial lipid-marker ratio was lower in irrigated soil in the paired analysis (P &lt; 0.001). Absolute fungal biomass showed no significant difference. |
| E5 | https://doi.org/10.1071/SR21149; Microbial activity, p. 344, Fig. 7a. | supports | The study detected no significant paired difference in basal soil respiration. Overall medians were similar. |
| E6 | https://doi.org/10.1071/SR21149; Microbial activity, pp. 344–345, Fig. 7b. | supports | Substrate-induced respiration was significantly higher in soils from irrigated areas. Figure 7b and the Results give different significance thresholds, so this edge records the supported direction. |
| E7 | https://doi.org/10.1071/SR21149; Microbial activity, pp. 344–345, Fig. 7c. | supports | Aerobically mineralisable nitrogen was higher in soils from irrigated pastures (paired difference P &lt; 0.001). The assay measures mineralization potential in collected soil. |

## Limits And Additional Notes

- The irrigated and unirrigated areas were paired by site. The observational comparison does not isolate irrigation from other farm or site differences.
- Lipid markers estimate community biomass. The basal and substrate-induced respiration tests measured responses of collected soil rather than whole-field CO₂ emissions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T035206Z-new-zealand-irrigation-and-pasture-soil-microbial-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial biomass and activity in paired irrigated and unirrigated pastures
  in New Zealand
started_at: '2026-12-19T03:51:11.672529Z'
finished_at: '2026-12-19T03:52:06.484945Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. The archived source
    object contains selected publisher PDF text lines. The full PDF was viewed through
    the web index and no complete PDF was retrieved locally.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Irrigated pasture soils had a lower fungal-to-bacterial lipid-marker ratio
  and higher substrate-induced respiration and aerobic nitrogen mineralization. Total
  microbial lipid biomass and basal respiration showed no significant paired differences.
source:
  git_revision: 264a3a12bb9ef4958eebe915087deb7af56e3178
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pasture.yaml
    sha256: 97f67fa176d9d04b3cf2055f98a57bdaa7c5d9b51ea477d265d3380e680c2482
    role: target
  - path: reviews/structured/20261216T210454Z-te-kowhai-pasture-cattle-treading/review.yaml
    sha256: 1803f0d70da40432e3b8c0cf5df84d5b5506aecd85324d70c551ec1c827c5565
    role: context
targets:
- target_id: ENVO:00000266
  label: pasture
  path: data/habitats/terrestrial/pasture.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Authoritative study graph
scope:
  description: Surface soils from 28 New Zealand pasture sites, with one irrigated
    and one unirrigated sampling area per site.
  selection: The PREGO pasture record identifies the grazed land-use setting. Lambie
    and colleagues sampled soils directly within intensively grazed pastures on the
    North and South islands. Their 28 pairs are independent of the two native taxon
    assertions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000266
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pasture.yaml
  locator: Native identity and source attestation
  summary: The PREGO pasture record identifies the grazed land-use setting. Lambie
    and colleagues sampled soils directly within intensively grazed pastures on the
    North and South islands. Their 28 pairs are independent of the two native taxon
    assertions.
  snapshot_sha256: 97f67fa176d9d04b3cf2055f98a57bdaa7c5d9b51ea477d265d3380e680c2482
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1071/SR21149
  locator: Experimental method, pp. 337–338, Table 1.
  summary: Lambie and colleagues compared 0–10 cm soils from nearby irrigated and
    unirrigated areas at 28 intensively grazed sites. Fourteen sites were on each
    island. The paired areas were within 100 m on the same soil and landform, usually
    within the same farm.
  snapshot_sha256: c04986b6e4bfde2fc29501110f37281dcd801cd8112f6d346928cb74fb4675c2
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1071/SR21149
  locator: Microbial community structure, p. 341, Fig. 4e.
  summary: The mean within-site difference in total microbial phospholipid biomass
    was nonsignificant, although the irrigated group had the higher overall median.
  snapshot_sha256: c04986b6e4bfde2fc29501110f37281dcd801cd8112f6d346928cb74fb4675c2
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1071/SR21149
  locator: Microbial community structure, pp. 341–342, Fig. 4f.
  summary: The fungal-to-bacterial lipid-marker ratio was lower in irrigated soil
    in the paired analysis (P < 0.001). Absolute fungal biomass showed no significant
    difference.
  snapshot_sha256: c04986b6e4bfde2fc29501110f37281dcd801cd8112f6d346928cb74fb4675c2
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1071/SR21149
  locator: Microbial activity, p. 344, Fig. 7a.
  summary: The study detected no significant paired difference in basal soil respiration.
    Overall medians were similar.
  snapshot_sha256: c04986b6e4bfde2fc29501110f37281dcd801cd8112f6d346928cb74fb4675c2
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1071/SR21149
  locator: Microbial activity, pp. 344–345, Fig. 7b.
  summary: Substrate-induced respiration was significantly higher in soils from irrigated
    areas. Figure 7b and the Results give different significance thresholds, so this
    edge records the supported direction.
  snapshot_sha256: c04986b6e4bfde2fc29501110f37281dcd801cd8112f6d346928cb74fb4675c2
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1071/SR21149
  locator: Microbial activity, pp. 344–345, Fig. 7c.
  summary: Aerobically mineralisable nitrogen was higher in soils from irrigated pastures
    (paired difference P < 0.001). The assay measures mineralization potential in
    collected soil.
  snapshot_sha256: c04986b6e4bfde2fc29501110f37281dcd801cd8112f6d346928cb74fb4675c2
  accessed_at: '2026-12-19T03:52:06.484945Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/new-zealand-irrigation-and-pasture-soil-microbial-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/new-zealand-irrigation-and-pasture-soil-microbial-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/new-zealand-irrigation-and-pasture-soil-microbial-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial biomass and activity in paired irrigated and unirrigated pastures
    in New Zealand
  outcome: supported
  summary: Lambie and colleagues compared 0–10 cm soils from nearby irrigated and
    unirrigated areas at 28 intensively grazed sites. Fourteen sites were on each
    island. The paired areas were within 100 m on the same soil and landform, usually
    within the same farm. The mean within-site difference in total microbial phospholipid
    biomass was nonsignificant, although the irrigated group had the higher overall
    median. The fungal-to-bacterial lipid-marker ratio was lower in irrigated soil
    in the paired analysis (P < 0.001). Absolute fungal biomass showed no significant
    difference. The study detected no significant paired difference in basal soil
    respiration. Overall medians were similar. Substrate-induced respiration was significantly
    higher in soils from irrigated areas. Figure 7b and the Results give different
    significance thresholds, so this edge records the supported direction. Aerobically
    mineralisable nitrogen was higher in soils from irrigated pastures (paired difference
    P < 0.001). The assay measures mineralization potential in collected soil.
  target_ids:
  - ENVO:00000266
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: new-zealand-irrigation-and-pasture-soil-microbial-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The pasture record lacks a microbial measurement from this field comparison
  description: Lambie and colleagues compared 0–10 cm soils from nearby irrigated
    and unirrigated areas at 28 intensively grazed sites. Fourteen sites were on each
    island. The paired areas were within 100 m on the same soil and landform, usually
    within the same farm. The mean within-site difference in total microbial phospholipid
    biomass was nonsignificant, although the irrigated group had the higher overall
    median. The fungal-to-bacterial lipid-marker ratio was lower in irrigated soil
    in the paired analysis (P < 0.001). Absolute fungal biomass showed no significant
    difference. The study detected no significant paired difference in basal soil
    respiration. Overall medians were similar. Substrate-induced respiration was significantly
    higher in soils from irrigated areas. Figure 7b and the Results give different
    significance thresholds, so this edge records the supported direction. Aerobically
    mineralisable nitrogen was higher in soils from irrigated pastures (paired difference
    P < 0.001). The assay measures mineralization potential in collected soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00000266
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Lambie et al. and preserve its
    sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - ENVO:00000266
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Authoritative study graph
limitations:
- The irrigated and unirrigated areas were paired by site. The observational comparison
  does not isolate irrigation from other farm or site differences.
- Lipid markers estimate community biomass. The basal and substrate-induced respiration
  tests measured responses of collected soil rather than whole-field CO₂ emissions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T210454Z-te-kowhai-pasture-cattle-treading
  relationship: The previous study measures cattle treading and soil structure. These
    paired sites add lipid indicators and laboratory activity measurements.
```
