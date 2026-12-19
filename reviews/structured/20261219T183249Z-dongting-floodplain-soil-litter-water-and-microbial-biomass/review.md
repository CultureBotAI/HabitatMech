# Sedge litter and microbial biomass in Dongting floodplain soil at three water levels

- Review: 20261219T183249Z-dongting-floodplain-soil-litter-water-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T18:31:23.585967Z
- Finished UTC: 2026-12-19T18:32:49.099486Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding sedge litter increased the soil microbial phospholipid fatty acid pool at all three water levels. Fumigation-extraction microbial biomass carbon increased with the water level below the soil surface, showed no significant litter response at the surface, and decreased under standing water.

## Scope And Provenance

Zhu and colleagues collected intact cores from a sedge wetland on the Dongting Lake floodplain in China. They compared the surface microbial community after applying or removing sedge leaf litter at three water levels in experimental ponds.

Selection: Zhu and colleagues collected intact cores from a sedge wetland on the Dongting Lake floodplain in China. They compared the surface microbial community after applying or removing sedge leaf litter at three water levels in experimental ponds.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ce1170d073e168d6355f65eb527a09de7477e26e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | floodplain soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |

## Scientific And Domain Assessments

### How did sedge litter affect the two soil microbial biomass measures at each experimental water level?

evidence: supported. Targets: habitatmech:GOLD.07fe1c5b62.

Each of nine cement ponds held separate core sets for litter addition, litter removal and decomposition. Three ponds shared each water level. After 280 days, 0–5 cm soil from the input and removal sets supplied the two assays. Replication is at the pond level within each water treatment. Adding sedge litter increased the soil microbial phospholipid fatty acid pool at all three water levels. Fumigation-extraction microbial biomass carbon increased with the water level below the soil surface, showed no significant litter response at the surface, and decreased under standing water.

## Findings

### F1: The floodplain soil record lacks the Dongting litter and soil microbial biomass comparison

minor / open / confirmed; issue key: dongting-floodplain-soil-litter-water-and-microbial-biomass.

Zhu and colleagues collected intact cores from a sedge wetland on the Dongting Lake floodplain in China. They compared the surface microbial community after applying or removing sedge leaf litter at three water levels in experimental ponds. Adding sedge litter increased the soil microbial phospholipid fatty acid pool at all three water levels. Fumigation-extraction microbial biomass carbon increased with the water level below the soil surface, showed no significant litter response at the surface, and decreased under standing water.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched soil microbial lipid and biomass carbon responses at all three pond water levels.

- Preserve the five prior studies and their curation events.
- Verify all six litter-input versus removal comparisons, their units, statistical markers and experimental replication.
- Keep the conflicting Fig. 5d net-carbon calculation outside the graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/floodplain.yaml; Definition, GOLD paths and five prior graphs | supports | Zhu and colleagues collected intact cores from a sedge wetland on the Dongting Lake floodplain in China. They compared the surface microbial community after applying or removing sedge leaf litter at three water levels in experimental ponds. |
| E2 | DOI:10.5194/bg-18-1-2021; Introduction, Methods §§2.1–2.4 and Conclusions, donor material and independent ponds | supports | Zhu and colleagues collected intact cores from a sedge wetland on the Dongting Lake floodplain in China. They compared the surface microbial community after applying or removing sedge leaf litter at three water levels in experimental ponds. Each of nine cement ponds held separate core sets for litter addition, litter removal and decomposition. Three ponds shared each water level. After 280 days, 0–5 cm soil from the input and removal sets supplied the two assays. Replication is at the pond level within each water treatment. |
| E3 | DOI:10.5194/bg-2020-266; Submitted manuscript §2.1, site of field soil and litter collection | supports | The Introduction and Conclusions identify the Dongting floodplain. Final §2.1 describes cores 40 cm in diameter by 50 cm long from the wetland; coordinates are explicitly attached to litter. Submitted §2.1 jointly identifies the soil and litter site. Author responses §§2.2 and 2.17 identify one site and intact cores. |
| E4 | DOI:10.6084/m9.figshare.12758387.v1; Sheet1 M and MBC, rows 2–7 in water-level order | supports | Adding sedge litter increased the soil microbial phospholipid fatty acid pool at all three water levels. Fumigation-extraction microbial biomass carbon increased with the water level below the soil surface, showed no significant litter response at the surface, and decreased under standing water. The six rows give treatment means. |
| E5 | DOI:10.5194/bg-18-1-2021; Final Fig. 4e and Fig. 5b, matched contrasts and legends checked independently | supports | Means ± SE (§2.6). Asterisks compare litter counterparts at the same water level. Upper and lower letters respectively compare water levels in the input and removal series. Adding sedge litter increased the soil microbial phospholipid fatty acid pool at all three water levels. Fumigation-extraction microbial biomass carbon increased with the water level below the soil surface, showed no significant litter response at the surface, and decreased under standing water. |
| E6 | reviews/structured/20261218T214739Z-loddon-floodplain-soil-core-inundation-and-trace-metals/review.yaml; Loddon inundation study in the same record | supports | The Loddon study measured dissolved elements. The Dongting cores provide a separate litter intervention and two surface-soil microbial biomass endpoints. |

## Limits And Additional Notes

- The final Methods identify cores from the Dongting Lake wetland and give coordinates for the litter. The authors’ submitted Methods explicitly locate both in one sedge community, and their response identifies undisturbed cores. These sources support floodplain soil. They do not locate the cores at a mapped shoreline.
- The three core sets within each pond had different purposes. The 15 litter bags per input or decomposition set, three analytical portions of the final surface sample and three initial soil samples do not increase the number of independent ponds or donor sites.
- The archive contains six treatment summaries. Statistical markers and between-water group letters come from the published figures. The deposited total microbial lipid value does not equal the arithmetic sum of the three separately tabulated lipid groups. This graph uses the reported total. The first sentence of Results §3.3 misreferences Fig. 4f. The total is shown in Fig. 4e.
- Fig. 5d gives an indirect estimate of litter contribution to soil carbon. Its final values at −25, 0 and +25 cm are 2.51%, 9.44% and 16.93%, compared with 2.51%, 4.72725% and 13.67% in the archived LC column. The six microbial contrasts require neither this estimate nor an assumption about the carbon source.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T183249Z-dongting-floodplain-soil-litter-water-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Sedge litter and microbial biomass in Dongting floodplain soil at three water
  levels
started_at: '2026-12-19T18:31:23.585967Z'
finished_at: '2026-12-19T18:32:49.099486Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read final Figures 4e and 5b, their methods and field identity,
    reconciled the published contrasts with the six-row archive, and compared an independent
    second reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding sedge litter increased the soil microbial phospholipid fatty acid
  pool at all three water levels. Fumigation-extraction microbial biomass carbon increased
  with the water level below the soil surface, showed no significant litter response
  at the surface, and decreased under standing water.
source:
  git_revision: ce1170d073e168d6355f65eb527a09de7477e26e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: 63cde2f06c4216ceff8219af559aad2fccc0000b40f8c479ec5842c254feb621
    role: target
  - path: reviews/structured/20261218T214739Z-loddon-floodplain-soil-core-inundation-and-trace-metals/review.yaml
    sha256: ee0ef28426a85ffcd416c8a9a5096159abb9e084518c0a6c739c145a59840b20
    role: context
targets:
- target_id: habitatmech:GOLD.07fe1c5b62
  label: floodplain soil
  path: data/habitats/terrestrial/floodplain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
scope:
  description: Zhu and colleagues collected intact cores from a sedge wetland on the
    Dongting Lake floodplain in China. They compared the surface microbial community
    after applying or removing sedge leaf litter at three water levels in experimental
    ponds.
  selection: Zhu and colleagues collected intact cores from a sedge wetland on the
    Dongting Lake floodplain in China. They compared the surface microbial community
    after applying or removing sedge leaf litter at three water levels in experimental
    ponds.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.07fe1c5b62
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/floodplain.yaml
  locator: Definition, GOLD paths and five prior graphs
  summary: Zhu and colleagues collected intact cores from a sedge wetland on the Dongting
    Lake floodplain in China. They compared the surface microbial community after
    applying or removing sedge leaf litter at three water levels in experimental ponds.
  snapshot_sha256: 63cde2f06c4216ceff8219af559aad2fccc0000b40f8c479ec5842c254feb621
  accessed_at: '2026-12-19T18:32:49.099486Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/bg-18-1-2021
  locator: Introduction, Methods §§2.1–2.4 and Conclusions, donor material and independent
    ponds
  summary: Zhu and colleagues collected intact cores from a sedge wetland on the Dongting
    Lake floodplain in China. They compared the surface microbial community after
    applying or removing sedge leaf litter at three water levels in experimental ponds.
    Each of nine cement ponds held separate core sets for litter addition, litter
    removal and decomposition. Three ponds shared each water level. After 280 days,
    0–5 cm soil from the input and removal sets supplied the two assays. Replication
    is at the pond level within each water treatment.
  snapshot_sha256: 0344a9b9eb01a600a4eb6adf1f78924ea69e5909609fc38cab97493ea5efb9d4
  accessed_at: '2026-12-19T18:32:49.099486Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5194/bg-2020-266
  locator: Submitted manuscript §2.1, site of field soil and litter collection
  summary: The Introduction and Conclusions identify the Dongting floodplain. Final
    §2.1 describes cores 40 cm in diameter by 50 cm long from the wetland; coordinates
    are explicitly attached to litter. Submitted §2.1 jointly identifies the soil
    and litter site. Author responses §§2.2 and 2.17 identify one site and intact
    cores.
  snapshot_sha256: 958d107fbf5f1f4d80f09f5017dcbc3823c42ca61bbd0efbbd8ac5291ac63912
  accessed_at: '2026-12-19T18:32:49.099486Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.6084/m9.figshare.12758387.v1
  locator: Sheet1 M and MBC, rows 2–7 in water-level order
  summary: Adding sedge litter increased the soil microbial phospholipid fatty acid
    pool at all three water levels. Fumigation-extraction microbial biomass carbon
    increased with the water level below the soil surface, showed no significant litter
    response at the surface, and decreased under standing water. The six rows give
    treatment means.
  snapshot_sha256: c104b0f125bb92172cc1817d3493861832f470e7d4f80818adbbc9be46da7a4a
  accessed_at: '2026-12-19T18:32:49.099486Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.5194/bg-18-1-2021
  locator: Final Fig. 4e and Fig. 5b, matched contrasts and legends checked independently
  summary: Means ± SE (§2.6). Asterisks compare litter counterparts at the same water
    level. Upper and lower letters respectively compare water levels in the input
    and removal series. Adding sedge litter increased the soil microbial phospholipid
    fatty acid pool at all three water levels. Fumigation-extraction microbial biomass
    carbon increased with the water level below the soil surface, showed no significant
    litter response at the surface, and decreased under standing water.
  snapshot_sha256: 0344a9b9eb01a600a4eb6adf1f78924ea69e5909609fc38cab97493ea5efb9d4
  accessed_at: '2026-12-19T18:32:49.099486Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261218T214739Z-loddon-floodplain-soil-core-inundation-and-trace-metals/review.yaml
  locator: Loddon inundation study in the same record
  summary: The Loddon study measured dissolved elements. The Dongting cores provide
    a separate litter intervention and two surface-soil microbial biomass endpoints.
  snapshot_sha256: ee0ef28426a85ffcd416c8a9a5096159abb9e084518c0a6c739c145a59840b20
  accessed_at: '2026-12-19T18:32:49.099486Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/floodplain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/dongting-floodplain-soil-litter-water-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/dongting-floodplain-soil-litter-water-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/dongting-floodplain-soil-litter-water-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did sedge litter affect the two soil microbial biomass measures at each
    experimental water level?
  outcome: supported
  summary: Each of nine cement ponds held separate core sets for litter addition,
    litter removal and decomposition. Three ponds shared each water level. After 280
    days, 0–5 cm soil from the input and removal sets supplied the two assays. Replication
    is at the pond level within each water treatment. Adding sedge litter increased
    the soil microbial phospholipid fatty acid pool at all three water levels. Fumigation-extraction
    microbial biomass carbon increased with the water level below the soil surface,
    showed no significant litter response at the surface, and decreased under standing
    water.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: dongting-floodplain-soil-litter-water-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The floodplain soil record lacks the Dongting litter and soil microbial biomass
    comparison
  description: Zhu and colleagues collected intact cores from a sedge wetland on the
    Dongting Lake floodplain in China. They compared the surface microbial community
    after applying or removing sedge leaf litter at three water levels in experimental
    ponds. Adding sedge litter increased the soil microbial phospholipid fatty acid
    pool at all three water levels. Fumigation-extraction microbial biomass carbon
    increased with the water level below the soil surface, showed no significant litter
    response at the surface, and decreased under standing water.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched soil microbial lipid and biomass carbon responses at
    all three pond water levels.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the five prior studies and their curation events.
  - Verify all six litter-input versus removal comparisons, their units, statistical
    markers and experimental replication.
  - Keep the conflicting Fig. 5d net-carbon calculation outside the graph.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
limitations:
- The final Methods identify cores from the Dongting Lake wetland and give coordinates
  for the litter. The authors’ submitted Methods explicitly locate both in one sedge
  community, and their response identifies undisturbed cores. These sources support
  floodplain soil. They do not locate the cores at a mapped shoreline.
- The three core sets within each pond had different purposes. The 15 litter bags
  per input or decomposition set, three analytical portions of the final surface sample
  and three initial soil samples do not increase the number of independent ponds or
  donor sites.
- The archive contains six treatment summaries. Statistical markers and between-water
  group letters come from the published figures. The deposited total microbial lipid
  value does not equal the arithmetic sum of the three separately tabulated lipid
  groups. This graph uses the reported total. The first sentence of Results §3.3 misreferences
  Fig. 4f. The total is shown in Fig. 4e.
- Fig. 5d gives an indirect estimate of litter contribution to soil carbon. Its final
  values at −25, 0 and +25 cm are 2.51%, 9.44% and 16.93%, compared with 2.51%, 4.72725%
  and 13.67% in the archived LC column. The six microbial contrasts require neither
  this estimate nor an assumption about the carbon source.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T214739Z-loddon-floodplain-soil-core-inundation-and-trace-metals
  relationship: follows_up
```
