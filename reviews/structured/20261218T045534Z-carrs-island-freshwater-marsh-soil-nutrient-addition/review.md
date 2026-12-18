# Nitrogen and phosphorus additions alter carbon and phosphorus in Carr’s Island freshwater marsh soil

- Review: 20261218T045534Z-carrs-island-freshwater-marsh-soil-nutrient-addition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:52:23.719311Z
- Finished UTC: 2026-12-18T04:55:34.139575Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nitrogen alone lowered soil carbon concentration, while phosphorus alone increased bicarbonate-extractable phosphate. Combined additions increased total soil P and estimated microbial biomass C relative to unamended plots. P alone had no detectable effect on microbial biomass C.

## Scope And Provenance

Carr’s Island on the Altamaha River in Georgia supports a tidal freshwater marsh. The authors describe Swamp-series Typic Fluvaquents and average salinity below 0.5, occasionally reaching 2 practical salinity units. They collected the upper 20 cm of marsh soil in cores.

Selection: The native freshwater wetland soil has one GOLD organism assertion. Carr’s Island is an independent controlled example of that soil material. The three historical studies concern Ohio vernal-pool microcosms, Everglades slough soil and Dutch drawdown history. SALTEx on Champney Island was a separate salinity study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 43509acc951cc61e7e9afdda1e47aaee8e7c8b9a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fc35741739 | data/habitats/aquatic/soil__b5a2e0b1.yaml | generated | freshwater wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |

## Scientific And Domain Assessments

### Randomized single and combined nutrient additions with directly assayed marsh soil

evidence: supported. Targets: habitatmech:GOLD.fc35741739.

In 2004 the investigators established 16 plots of 4 m² in four blocks arranged by distance from Hammersmith Creek. Within each block they randomly assigned one plot to each of four arms: unamended control, nitrogen alone, phosphorus alone, or both. The treatments continued through 2014 at one marsh. Two randomly positioned, depth-integrated 0–20 cm cores per plot were subsamples. The authors averaged duplicate measurements within a plot and averaged the repeated years before the block analysis when the year and treatment-by-year effects were undetected. Values are treatment means ± SE. The published multiple-range groups compare arms at α = 0.05. Figure 3a and the Results give 15.5 ± 1.5% C in control soil (a), 13.4 ± 2.2% with P alone (ab), 12.9 ± 1.4% with N alone (b) and 15.4 ± 1.8% with both (a). Only N alone separated from control. These concentrations were measured on dried, ground soil by combustion. Table 4 gives bicarbonate-extractable phosphate-P per gram of dry soil: control 1.4 ± 0.2 (b), P alone 4.9 ± 1.3 (a), N alone 2.2 ± 0.3 (b) and both 5.6 ± 0.7 (a) µg/g. The separately measured porewater had its own volume denominator. The table caption labels the pooled years 2013 and 2014; the soil-core Methods date the paired core collections to 2012 and 2013. Table 3 pooled 2012 and 2013. Biomass C estimated by fumigation–extraction was 1207 ± 88 (b), 1681 ± 118 (ab), 1145 ± 33 (b) and 2353 ± 1243 (a) µg C/g dry soil in control, P-only, N-only and combined plots, respectively. The combined mean was 1.95 times the control mean. The large combined-treatment SE is printed in the original table. The Results give total soil P of 1.5 ± 0.3 mg P/g dry soil with both nutrients and 1.2 ± 0.2 with P alone. Figure 3c places control near 0.8 and N alone near 0.9 mg/g. Its groups were b, ab, b and a in control, P-only, N-only and combined plots. The unit mg/g agrees between the axis and Results; the caption prints µg/g.

## Findings

### F1: The current soil studies lack a controlled field comparison of single and combined nutrient additions with microbial biomass carbon and soil carbon and phosphorus measurements

minor / open / confirmed; issue key: carrs-island-freshwater-marsh-soil-nutrient-addition.

Nitrogen alone lowered soil carbon concentration, while phosphorus alone increased bicarbonate-extractable phosphate. Combined additions increased total soil P and estimated microbial biomass C relative to unamended plots. P alone had no detectable effect on microbial biomass C.

## Recommended Actions And Acceptance Checks

### ACT1

Append the assigned nutrient-enrichment contrasts and their depth-integrated soil endpoints.

- Check the four randomized blocks, soil depth and subsampling.
- Verify Figures 3a and 3c and Tables 3 and 4 with attention to printed units and shared significance letters.
- Keep the previous three graphs and their evidence, history and source counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/soil__b5a2e0b1.yaml; Native material, frozen occurrence and earlier soil graphs. | supports | The native freshwater wetland soil has one GOLD organism assertion. Carr’s Island is an independent controlled example of that soil material. The three historical studies concern Ohio vernal-pool microcosms, Everglades slough soil and Dutch drawdown history. SALTEx on Champney Island was a separate salinity study. |
| E2 | DOI:10.1002/lno.11411; Herbert et al. pp. 1671–1675, Tables 3–4 (p. 1676), and Fig. 3 (p. 1679). | supports | In 2004 the investigators established 16 plots of 4 m² in four blocks arranged by distance from Hammersmith Creek. Within each block they randomly assigned one plot to each of four arms: unamended control, nitrogen alone, phosphorus alone, or both. The treatments continued through 2014 at one marsh. Two randomly positioned, depth-integrated 0–20 cm cores per plot were subsamples. The authors averaged duplicate measurements within a plot and averaged the repeated years before the block analysis when the year and treatment-by-year effects were undetected. Values are treatment means ± SE. The published multiple-range groups compare arms at α = 0.05. Figure 3a and the Results give 15.5 ± 1.5% C in control soil (a), 13.4 ± 2.2% with P alone (ab), 12.9 ± 1.4% with N alone (b) and 15.4 ± 1.8% with both (a). Only N alone separated from control. These concentrations were measured on dried, ground soil by combustion. The Results give total soil P of 1.5 ± 0.3 mg P/g dry soil with both nutrients and 1.2 ± 0.2 with P alone. Figure 3c places control near 0.8 and N alone near 0.9 mg/g. Its groups were b, ab, b and a in control, P-only, N-only and combined plots. The unit mg/g agrees between the axis and Results; the caption prints µg/g. Table 3 pooled 2012 and 2013. Biomass C estimated by fumigation–extraction was 1207 ± 88 (b), 1681 ± 118 (ab), 1145 ± 33 (b) and 2353 ± 1243 (a) µg C/g dry soil in control, P-only, N-only and combined plots, respectively. The combined mean was 1.95 times the control mean. The large combined-treatment SE is printed in the original table. Table 4 gives bicarbonate-extractable phosphate-P per gram of dry soil: control 1.4 ± 0.2 (b), P alone 4.9 ± 1.3 (a), N alone 2.2 ± 0.3 (b) and both 5.6 ± 0.7 (a) µg/g. The separately measured porewater had its own volume denominator. The table caption labels the pooled years 2013 and 2014; the soil-core Methods date the paired core collections to 2012 and 2013. |
| E3 | reviews/structured/20261217T021410Z-oostvaardersplassen-wetland-soil-drawdown/review.yaml; Oostvaardersplassen F1 and preceding studies. | supports | The native freshwater wetland soil has one GOLD organism assertion. Carr’s Island is an independent controlled example of that soil material. The three historical studies concern Ohio vernal-pool microcosms, Everglades slough soil and Dutch drawdown history. SALTEx on Champney Island was a separate salinity study. |

## Limits And Additional Notes

- Soil concentrations, extractable fractions and estimated microbial biomass pools have different meanings. No rate of carbon burial was measured by these assays. The abstract’s description of microbial biomass under P alone is broader than the Table 3 microbial C comparison. Baseline soil concentrations for an individual plot and independent marsh replicates were not reported here.
- Table 4 gives bicarbonate-extractable phosphate-P per gram of dry soil: control 1.4 ± 0.2 (b), P alone 4.9 ± 1.3 (a), N alone 2.2 ± 0.3 (b) and both 5.6 ± 0.7 (a) µg/g. The separately measured porewater had its own volume denominator. The table caption labels the pooled years 2013 and 2014; the soil-core Methods date the paired core collections to 2012 and 2013.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T045534Z-carrs-island-freshwater-marsh-soil-nutrient-addition
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen and phosphorus additions alter carbon and phosphorus in Carr’s Island
  freshwater marsh soil
started_at: '2026-12-18T04:52:23.719311Z'
finished_at: '2026-12-18T04:55:34.139575Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original Tables 3–4, Figure
    3, multiple-range groups, denominators and plot randomization.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nitrogen alone lowered soil carbon concentration, while phosphorus alone
  increased bicarbonate-extractable phosphate. Combined additions increased total
  soil P and estimated microbial biomass C relative to unamended plots. P alone had
  no detectable effect on microbial biomass C.
source:
  git_revision: 43509acc951cc61e7e9afdda1e47aaee8e7c8b9a
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/soil__b5a2e0b1.yaml
    sha256: f4701a455b36aafc5a9962f49f82e162d98b2b289deefb981adea8a2cc32656e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T021410Z-oostvaardersplassen-wetland-soil-drawdown/review.yaml
    sha256: 8a3fc8fbaa12628ed2c1ea90b251cc2001027570efbebce53ba2ff0a06b14e1d
    role: context
targets:
- target_id: habitatmech:GOLD.fc35741739
  label: freshwater wetland soil
  path: data/habitats/aquatic/soil__b5a2e0b1.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
scope:
  description: Carr’s Island on the Altamaha River in Georgia supports a tidal freshwater
    marsh. The authors describe Swamp-series Typic Fluvaquents and average salinity
    below 0.5, occasionally reaching 2 practical salinity units. They collected the
    upper 20 cm of marsh soil in cores.
  selection: The native freshwater wetland soil has one GOLD organism assertion. Carr’s
    Island is an independent controlled example of that soil material. The three historical
    studies concern Ohio vernal-pool microcosms, Everglades slough soil and Dutch
    drawdown history. SALTEx on Champney Island was a separate salinity study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fc35741739
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/soil__b5a2e0b1.yaml
  locator: Native material, frozen occurrence and earlier soil graphs.
  summary: The native freshwater wetland soil has one GOLD organism assertion. Carr’s
    Island is an independent controlled example of that soil material. The three historical
    studies concern Ohio vernal-pool microcosms, Everglades slough soil and Dutch
    drawdown history. SALTEx on Champney Island was a separate salinity study.
  snapshot_sha256: f4701a455b36aafc5a9962f49f82e162d98b2b289deefb981adea8a2cc32656e
  accessed_at: '2026-12-18T04:55:34.139575Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1002/lno.11411
  locator: Herbert et al. pp. 1671–1675, Tables 3–4 (p. 1676), and Fig. 3 (p. 1679).
  summary: 'In 2004 the investigators established 16 plots of 4 m² in four blocks
    arranged by distance from Hammersmith Creek. Within each block they randomly assigned
    one plot to each of four arms: unamended control, nitrogen alone, phosphorus alone,
    or both. The treatments continued through 2014 at one marsh. Two randomly positioned,
    depth-integrated 0–20 cm cores per plot were subsamples. The authors averaged
    duplicate measurements within a plot and averaged the repeated years before the
    block analysis when the year and treatment-by-year effects were undetected. Values
    are treatment means ± SE. The published multiple-range groups compare arms at
    α = 0.05. Figure 3a and the Results give 15.5 ± 1.5% C in control soil (a), 13.4
    ± 2.2% with P alone (ab), 12.9 ± 1.4% with N alone (b) and 15.4 ± 1.8% with both
    (a). Only N alone separated from control. These concentrations were measured on
    dried, ground soil by combustion. The Results give total soil P of 1.5 ± 0.3 mg
    P/g dry soil with both nutrients and 1.2 ± 0.2 with P alone. Figure 3c places
    control near 0.8 and N alone near 0.9 mg/g. Its groups were b, ab, b and a in
    control, P-only, N-only and combined plots. The unit mg/g agrees between the axis
    and Results; the caption prints µg/g. Table 3 pooled 2012 and 2013. Biomass C
    estimated by fumigation–extraction was 1207 ± 88 (b), 1681 ± 118 (ab), 1145 ±
    33 (b) and 2353 ± 1243 (a) µg C/g dry soil in control, P-only, N-only and combined
    plots, respectively. The combined mean was 1.95 times the control mean. The large
    combined-treatment SE is printed in the original table. Table 4 gives bicarbonate-extractable
    phosphate-P per gram of dry soil: control 1.4 ± 0.2 (b), P alone 4.9 ± 1.3 (a),
    N alone 2.2 ± 0.3 (b) and both 5.6 ± 0.7 (a) µg/g. The separately measured porewater
    had its own volume denominator. The table caption labels the pooled years 2013
    and 2014; the soil-core Methods date the paired core collections to 2012 and 2013.'
  snapshot_sha256: 389b1a09344a4cb91cbf696a39e62bcf4020238f98ea6236b980e3b717762626
  accessed_at: '2026-12-18T04:55:34.139575Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T021410Z-oostvaardersplassen-wetland-soil-drawdown/review.yaml
  locator: Oostvaardersplassen F1 and preceding studies.
  summary: The native freshwater wetland soil has one GOLD organism assertion. Carr’s
    Island is an independent controlled example of that soil material. The three historical
    studies concern Ohio vernal-pool microcosms, Everglades slough soil and Dutch
    drawdown history. SALTEx on Champney Island was a separate salinity study.
  snapshot_sha256: 8a3fc8fbaa12628ed2c1ea90b251cc2001027570efbebce53ba2ff0a06b14e1d
  accessed_at: '2026-12-18T04:55:34.139575Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/soil__b5a2e0b1.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/carrs-island-freshwater-marsh-soil-nutrient-addition/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/carrs-island-freshwater-marsh-soil-nutrient-addition/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/carrs-island-freshwater-marsh-soil-nutrient-addition/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Randomized single and combined nutrient additions with directly assayed marsh
    soil
  outcome: supported
  summary: 'In 2004 the investigators established 16 plots of 4 m² in four blocks
    arranged by distance from Hammersmith Creek. Within each block they randomly assigned
    one plot to each of four arms: unamended control, nitrogen alone, phosphorus alone,
    or both. The treatments continued through 2014 at one marsh. Two randomly positioned,
    depth-integrated 0–20 cm cores per plot were subsamples. The authors averaged
    duplicate measurements within a plot and averaged the repeated years before the
    block analysis when the year and treatment-by-year effects were undetected. Values
    are treatment means ± SE. The published multiple-range groups compare arms at
    α = 0.05. Figure 3a and the Results give 15.5 ± 1.5% C in control soil (a), 13.4
    ± 2.2% with P alone (ab), 12.9 ± 1.4% with N alone (b) and 15.4 ± 1.8% with both
    (a). Only N alone separated from control. These concentrations were measured on
    dried, ground soil by combustion. Table 4 gives bicarbonate-extractable phosphate-P
    per gram of dry soil: control 1.4 ± 0.2 (b), P alone 4.9 ± 1.3 (a), N alone 2.2
    ± 0.3 (b) and both 5.6 ± 0.7 (a) µg/g. The separately measured porewater had its
    own volume denominator. The table caption labels the pooled years 2013 and 2014;
    the soil-core Methods date the paired core collections to 2012 and 2013. Table
    3 pooled 2012 and 2013. Biomass C estimated by fumigation–extraction was 1207
    ± 88 (b), 1681 ± 118 (ab), 1145 ± 33 (b) and 2353 ± 1243 (a) µg C/g dry soil in
    control, P-only, N-only and combined plots, respectively. The combined mean was
    1.95 times the control mean. The large combined-treatment SE is printed in the
    original table. The Results give total soil P of 1.5 ± 0.3 mg P/g dry soil with
    both nutrients and 1.2 ± 0.2 with P alone. Figure 3c places control near 0.8 and
    N alone near 0.9 mg/g. Its groups were b, ab, b and a in control, P-only, N-only
    and combined plots. The unit mg/g agrees between the axis and Results; the caption
    prints µg/g.'
  target_ids:
  - habitatmech:GOLD.fc35741739
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: carrs-island-freshwater-marsh-soil-nutrient-addition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The current soil studies lack a controlled field comparison of single and
    combined nutrient additions with microbial biomass carbon and soil carbon and
    phosphorus measurements
  description: Nitrogen alone lowered soil carbon concentration, while phosphorus
    alone increased bicarbonate-extractable phosphate. Combined additions increased
    total soil P and estimated microbial biomass C relative to unamended plots. P
    alone had no detectable effect on microbial biomass C.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the assigned nutrient-enrichment contrasts and their depth-integrated
    soil endpoints.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the four randomized blocks, soil depth and subsampling.
  - Verify Figures 3a and 3c and Tables 3 and 4 with attention to printed units and
    shared significance letters.
  - Keep the previous three graphs and their evidence, history and source counts.
  target_ids:
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
limitations:
- Soil concentrations, extractable fractions and estimated microbial biomass pools
  have different meanings. No rate of carbon burial was measured by these assays.
  The abstract’s description of microbial biomass under P alone is broader than the
  Table 3 microbial C comparison. Baseline soil concentrations for an individual plot
  and independent marsh replicates were not reported here.
- 'Table 4 gives bicarbonate-extractable phosphate-P per gram of dry soil: control
  1.4 ± 0.2 (b), P alone 4.9 ± 1.3 (a), N alone 2.2 ± 0.3 (b) and both 5.6 ± 0.7 (a)
  µg/g. The separately measured porewater had its own volume denominator. The table
  caption labels the pooled years 2013 and 2014; the soil-core Methods date the paired
  core collections to 2012 and 2013.'
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T021410Z-oostvaardersplassen-wetland-soil-drawdown
  relationship: Preserves the Dutch drawdown findings and both preceding freshwater-wetland
    soil studies.
```
