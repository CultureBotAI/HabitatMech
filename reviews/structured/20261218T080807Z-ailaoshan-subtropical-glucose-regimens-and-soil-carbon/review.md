# Review the Ailaoshan glucose-incubation carbon balance and terminal soil extracts

- Review: 20261218T080807Z-ailaoshan-subtropical-glucose-regimens-and-soil-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T08:07:18.647805Z
- Finished UTC: 2026-12-18T08:08:07.949596Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 170 days Fig. 1f gives cumulative priming near +5.5, +1.85 and +1.3 mg native C per g initial SOC in the single, monthly and weekly regimens, respectively. The authors subtracted isotope-partitioned glucose-derived respiration and respiration in the water-only control from treatment CO₂. They report greater priming under a single input than under either monthly or weekly additions. The underlying field soil came from one subtropical forest. Figure 1h gives net balances near +8.1, +9.9 and +11.3 mg C per g initial SOC at day 170 after single, monthly and weekly additions. The balance equals added glucose C remaining after respiration minus estimated extra native SOC lost through priming. The Results identify the single addition as significantly lower than either divided regimen. These figures are calculated incubation balances.

## Scope And Provenance

Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only this soil arm supplies the results here. The experiment also included tropical soil from a different forest.

Selection: Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only this soil arm supplies the results here. The experiment also included tropical soil from a different forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 796f2eaf0b2f52a635460d9a88f2ae021387cc35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5276c32abd | data/habitats/terrestrial/subtropical_forest_soil.yaml | generated | subtropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |

## Scientific And Domain Assessments

### Ailaoshan subtropical soil, glucose delivery pattern and carbon-pool denominators

evidence: supported. Targets: habitatmech:GOLD.5276c32abd.

Four laboratory bottles per regimen contained subsamples of prepared soil. The glucose treatments supplied the same total C, equal to 2% of initial soil organic C (SOC), in one addition, six monthly additions or 24 weekly additions. Water-only controls were run in parallel. The 170-day experiment varied the size and timing of inputs together. At 170 days Fig. 1f gives cumulative priming near +5.5, +1.85 and +1.3 mg native C per g initial SOC in the single, monthly and weekly regimens, respectively. The authors subtracted isotope-partitioned glucose-derived respiration and respiration in the water-only control from treatment CO₂. They report greater priming under a single input than under either monthly or weekly additions. The underlying field soil came from one subtropical forest. At day 170, the proportions of added glucose C respired were 32.2% for a single addition, approximately 42% for monthly additions and 37.5% for weekly additions. Fig. 1d and the within-soil Results support monthly &gt; weekly &gt; single (Tukey, P &lt; 0.05). The text prints 41.9% for the subtropical monthly mean and 41.1% in its later comparison across soil types. The calculation uses isotope-estimated glucose-derived CO₂-C divided by cumulative glucose-C supplied. Figure 1h gives net balances near +8.1, +9.9 and +11.3 mg C per g initial SOC at day 170 after single, monthly and weekly additions. The balance equals added glucose C remaining after respiration minus estimated extra native SOC lost through priming. The Results identify the single addition as significantly lower than either divided regimen. These figures are calculated incubation balances. Figure 3a shows dissolved organic C near 1.95, 2.65, 3.1 and 3.0 mg C per g SOC in water-only, single, monthly and weekly treatments, respectively. These are concentrations in the unfumigated soil extracts after 170 days (means ± SE, four bottles per arm). All four subtropical bars carry Tukey letter a, with no detectable difference among these treatments at P &lt; 0.05. Figure 3b shows microbial biomass C near 3.4, 4.4, 4.0 and 3.5 mg C per g SOC in water-only, single, monthly and weekly treatments, respectively, after 170 days (means ± SE, four bottles per arm). Biomass C was estimated from fumigated minus unfumigated extractable C using a 0.45 recovery factor. All four subtropical bars carry Tukey letter a, with no detectable difference among treatments at P &lt; 0.05.

## Findings

### F1: The Ailaoshan priming graph omits the treatment-specific carbon balance and two measured null outcomes

minor / open / confirmed; issue key: ailaoshan-subtropical-glucose-regimens-and-soil-carbon.

At 170 days Fig. 1f gives cumulative priming near +5.5, +1.85 and +1.3 mg native C per g initial SOC in the single, monthly and weekly regimens, respectively. The authors subtracted isotope-partitioned glucose-derived respiration and respiration in the water-only control from treatment CO₂. They report greater priming under a single input than under either monthly or weekly additions. The underlying field soil came from one subtropical forest. At day 170, the proportions of added glucose C respired were 32.2% for a single addition, approximately 42% for monthly additions and 37.5% for weekly additions. Fig. 1d and the within-soil Results support monthly &gt; weekly &gt; single (Tukey, P &lt; 0.05). The text prints 41.9% for the subtropical monthly mean and 41.1% in its later comparison across soil types. The calculation uses isotope-estimated glucose-derived CO₂-C divided by cumulative glucose-C supplied. Figure 3a shows dissolved organic C near 1.95, 2.65, 3.1 and 3.0 mg C per g SOC in water-only, single, monthly and weekly treatments, respectively. These are concentrations in the unfumigated soil extracts after 170 days (means ± SE, four bottles per arm). All four subtropical bars carry Tukey letter a, with no detectable difference among these treatments at P &lt; 0.05. Figure 3b shows microbial biomass C near 3.4, 4.4, 4.0 and 3.5 mg C per g SOC in water-only, single, monthly and weekly treatments, respectively, after 170 days (means ± SE, four bottles per arm). Biomass C was estimated from fumigated minus unfumigated extractable C using a 0.45 recovery factor. All four subtropical bars carry Tukey letter a, with no detectable difference among treatments at P &lt; 0.05.

## Recommended Actions And Acceptance Checks

### ACT1

Quantify the original priming comparison and add the three-regimen respiratory fractions, net carbon balance and the two null terminal extract comparisons.

- Preserve both native edge identifiers, their endpoints and the other two graphs.
- Use added glucose-C for the glucose respiration fraction and initial soil organic carbon for cumulative priming and the net balance.
- Verify the terminal dissolved organic and microbial biomass carbon treatment nulls against all four subtropical bars and letters in Figure 3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.5276c32abd; Original subtropical forest soil record and graph | supports | Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only this soil arm supplies the results here. The experiment also included tropical soil from a different forest. |
| E2 | PMID:24293210; Methods, pp. 3–4, and Fig. 1d,f,h on p. 6 with Results and caption on pp. 5–7 | supports | Four laboratory bottles per regimen contained subsamples of prepared soil. The glucose treatments supplied the same total C, equal to 2% of initial soil organic C (SOC), in one addition, six monthly additions or 24 weekly additions. Water-only controls were run in parallel. The 170-day experiment varied the size and timing of inputs together. At 170 days Fig. 1f gives cumulative priming near +5.5, +1.85 and +1.3 mg native C per g initial SOC in the single, monthly and weekly regimens, respectively. The authors subtracted isotope-partitioned glucose-derived respiration and respiration in the water-only control from treatment CO₂. They report greater priming under a single input than under either monthly or weekly additions. The underlying field soil came from one subtropical forest. At day 170, the proportions of added glucose C respired were 32.2% for a single addition, approximately 42% for monthly additions and 37.5% for weekly additions. Fig. 1d and the within-soil Results support monthly &gt; weekly &gt; single (Tukey, P &lt; 0.05). The text prints 41.9% for the subtropical monthly mean and 41.1% in its later comparison across soil types. The calculation uses isotope-estimated glucose-derived CO₂-C divided by cumulative glucose-C supplied. Figure 1h gives net balances near +8.1, +9.9 and +11.3 mg C per g initial SOC at day 170 after single, monthly and weekly additions. The balance equals added glucose C remaining after respiration minus estimated extra native SOC lost through priming. The Results identify the single addition as significantly lower than either divided regimen. These figures are calculated incubation balances. |
| E3 | PMID:24293210; Fig. 3a,b and Results for the shaded subtropical bars, p. 8 | supports | Figure 3a shows dissolved organic C near 1.95, 2.65, 3.1 and 3.0 mg C per g SOC in water-only, single, monthly and weekly treatments, respectively. These are concentrations in the unfumigated soil extracts after 170 days (means ± SE, four bottles per arm). All four subtropical bars carry Tukey letter a, with no detectable difference among these treatments at P &lt; 0.05. Figure 3b shows microbial biomass C near 3.4, 4.4, 4.0 and 3.5 mg C per g SOC in water-only, single, monthly and weekly treatments, respectively, after 170 days (means ± SE, four bottles per arm). Biomass C was estimated from fumigated minus unfumigated extractable C using a 0.45 recovery factor. All four subtropical bars carry Tukey letter a, with no detectable difference among treatments at P &lt; 0.05. |
| E4 | reviews/structured/20261217T111541Z-ailao-soil-carbon-and-water-measurement-types/review.yaml; Prior native soil measurement review | supports | Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only this soil arm supplies the results here. The experiment also included tropical soil from a different forest. |

## Limits And Additional Notes

- The replicated units were incubation bottles. The study did not report replicated subtropical forests. Carbon balances apply to the 170-day observation. Pulse size varied with timing, and the different denominators for glucose respiration and soil-carbon pools constrain comparison.
- The investigator-deposited original and local figure images remain in the private case materials. The original catalog receipt is preserved; no original was re-uploaded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T080807Z-ailaoshan-subtropical-glucose-regimens-and-soil-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Ailaoshan glucose-incubation carbon balance and terminal soil extracts
started_at: '2026-12-18T08:07:18.647805Z'
finished_at: '2026-12-18T08:08:07.949596Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers inspected the original subtropical panels and their
    captions independently, then checked the source of the soil, Results and Methods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 170 days Fig. 1f gives cumulative priming near +5.5, +1.85 and +1.3 mg
  native C per g initial SOC in the single, monthly and weekly regimens, respectively.
  The authors subtracted isotope-partitioned glucose-derived respiration and respiration
  in the water-only control from treatment CO₂. They report greater priming under
  a single input than under either monthly or weekly additions. The underlying field
  soil came from one subtropical forest. Figure 1h gives net balances near +8.1, +9.9
  and +11.3 mg C per g initial SOC at day 170 after single, monthly and weekly additions.
  The balance equals added glucose C remaining after respiration minus estimated extra
  native SOC lost through priming. The Results identify the single addition as significantly
  lower than either divided regimen. These figures are calculated incubation balances.
source:
  git_revision: 796f2eaf0b2f52a635460d9a88f2ae021387cc35
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/subtropical_forest_soil.yaml
    sha256: a2f3ce4994b3224a908c2c2953eb273da21965510622abfa1db73dd90459f6d1
    role: target
  - path: reviews/structured/20261217T111541Z-ailao-soil-carbon-and-water-measurement-types/review.yaml
    sha256: 22e1541faf5ad2a44c35185673bed02b700b321c8708f13d5dc1a57166ce74be
    role: context
targets:
- target_id: habitatmech:GOLD.5276c32abd
  label: subtropical forest soil
  path: data/habitats/terrestrial/subtropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Qiao et al. collected the upper 10 cm of mineral soil in July 2009
    beneath the Ailaoshan subtropical forest in Yunnan after removing surface litter.
    Only this soil arm supplies the results here. The experiment also included tropical
    soil from a different forest.
  selection: Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath
    the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only
    this soil arm supplies the results here. The experiment also included tropical
    soil from a different forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5276c32abd
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.5276c32abd
  locator: Original subtropical forest soil record and graph
  summary: Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath
    the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only
    this soil arm supplies the results here. The experiment also included tropical
    soil from a different forest.
  snapshot_sha256: a2f3ce4994b3224a908c2c2953eb273da21965510622abfa1db73dd90459f6d1
  accessed_at: '2026-12-18T08:08:07.949596Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:24293210
  locator: Methods, pp. 3–4, and Fig. 1d,f,h on p. 6 with Results and caption on pp.
    5–7
  summary: Four laboratory bottles per regimen contained subsamples of prepared soil.
    The glucose treatments supplied the same total C, equal to 2% of initial soil
    organic C (SOC), in one addition, six monthly additions or 24 weekly additions.
    Water-only controls were run in parallel. The 170-day experiment varied the size
    and timing of inputs together. At 170 days Fig. 1f gives cumulative priming near
    +5.5, +1.85 and +1.3 mg native C per g initial SOC in the single, monthly and
    weekly regimens, respectively. The authors subtracted isotope-partitioned glucose-derived
    respiration and respiration in the water-only control from treatment CO₂. They
    report greater priming under a single input than under either monthly or weekly
    additions. The underlying field soil came from one subtropical forest. At day
    170, the proportions of added glucose C respired were 32.2% for a single addition,
    approximately 42% for monthly additions and 37.5% for weekly additions. Fig. 1d
    and the within-soil Results support monthly > weekly > single (Tukey, P < 0.05).
    The text prints 41.9% for the subtropical monthly mean and 41.1% in its later
    comparison across soil types. The calculation uses isotope-estimated glucose-derived
    CO₂-C divided by cumulative glucose-C supplied. Figure 1h gives net balances near
    +8.1, +9.9 and +11.3 mg C per g initial SOC at day 170 after single, monthly and
    weekly additions. The balance equals added glucose C remaining after respiration
    minus estimated extra native SOC lost through priming. The Results identify the
    single addition as significantly lower than either divided regimen. These figures
    are calculated incubation balances.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-18T08:08:07.949596Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:24293210
  locator: Fig. 3a,b and Results for the shaded subtropical bars, p. 8
  summary: Figure 3a shows dissolved organic C near 1.95, 2.65, 3.1 and 3.0 mg C per
    g SOC in water-only, single, monthly and weekly treatments, respectively. These
    are concentrations in the unfumigated soil extracts after 170 days (means ± SE,
    four bottles per arm). All four subtropical bars carry Tukey letter a, with no
    detectable difference among these treatments at P < 0.05. Figure 3b shows microbial
    biomass C near 3.4, 4.4, 4.0 and 3.5 mg C per g SOC in water-only, single, monthly
    and weekly treatments, respectively, after 170 days (means ± SE, four bottles
    per arm). Biomass C was estimated from fumigated minus unfumigated extractable
    C using a 0.45 recovery factor. All four subtropical bars carry Tukey letter a,
    with no detectable difference among treatments at P < 0.05.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-18T08:08:07.949596Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261217T111541Z-ailao-soil-carbon-and-water-measurement-types/review.yaml
  locator: Prior native soil measurement review
  summary: Qiao et al. collected the upper 10 cm of mineral soil in July 2009 beneath
    the Ailaoshan subtropical forest in Yunnan after removing surface litter. Only
    this soil arm supplies the results here. The experiment also included tropical
    soil from a different forest.
  snapshot_sha256: 22e1541faf5ad2a44c35185673bed02b700b321c8708f13d5dc1a57166ce74be
  accessed_at: '2026-12-18T08:08:07.949596Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/subtropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ailaoshan-subtropical-glucose-regimens-and-soil-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ailaoshan-subtropical-glucose-regimens-and-soil-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ailaoshan-subtropical-glucose-regimens-and-soil-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Ailaoshan subtropical soil, glucose delivery pattern and carbon-pool denominators
  outcome: supported
  summary: Four laboratory bottles per regimen contained subsamples of prepared soil.
    The glucose treatments supplied the same total C, equal to 2% of initial soil
    organic C (SOC), in one addition, six monthly additions or 24 weekly additions.
    Water-only controls were run in parallel. The 170-day experiment varied the size
    and timing of inputs together. At 170 days Fig. 1f gives cumulative priming near
    +5.5, +1.85 and +1.3 mg native C per g initial SOC in the single, monthly and
    weekly regimens, respectively. The authors subtracted isotope-partitioned glucose-derived
    respiration and respiration in the water-only control from treatment CO₂. They
    report greater priming under a single input than under either monthly or weekly
    additions. The underlying field soil came from one subtropical forest. At day
    170, the proportions of added glucose C respired were 32.2% for a single addition,
    approximately 42% for monthly additions and 37.5% for weekly additions. Fig. 1d
    and the within-soil Results support monthly > weekly > single (Tukey, P < 0.05).
    The text prints 41.9% for the subtropical monthly mean and 41.1% in its later
    comparison across soil types. The calculation uses isotope-estimated glucose-derived
    CO₂-C divided by cumulative glucose-C supplied. Figure 1h gives net balances near
    +8.1, +9.9 and +11.3 mg C per g initial SOC at day 170 after single, monthly and
    weekly additions. The balance equals added glucose C remaining after respiration
    minus estimated extra native SOC lost through priming. The Results identify the
    single addition as significantly lower than either divided regimen. These figures
    are calculated incubation balances. Figure 3a shows dissolved organic C near 1.95,
    2.65, 3.1 and 3.0 mg C per g SOC in water-only, single, monthly and weekly treatments,
    respectively. These are concentrations in the unfumigated soil extracts after
    170 days (means ± SE, four bottles per arm). All four subtropical bars carry Tukey
    letter a, with no detectable difference among these treatments at P < 0.05. Figure
    3b shows microbial biomass C near 3.4, 4.4, 4.0 and 3.5 mg C per g SOC in water-only,
    single, monthly and weekly treatments, respectively, after 170 days (means ± SE,
    four bottles per arm). Biomass C was estimated from fumigated minus unfumigated
    extractable C using a 0.45 recovery factor. All four subtropical bars carry Tukey
    letter a, with no detectable difference among treatments at P < 0.05.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: ailaoshan-subtropical-glucose-regimens-and-soil-carbon
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The Ailaoshan priming graph omits the treatment-specific carbon balance and
    two measured null outcomes
  description: At 170 days Fig. 1f gives cumulative priming near +5.5, +1.85 and +1.3
    mg native C per g initial SOC in the single, monthly and weekly regimens, respectively.
    The authors subtracted isotope-partitioned glucose-derived respiration and respiration
    in the water-only control from treatment CO₂. They report greater priming under
    a single input than under either monthly or weekly additions. The underlying field
    soil came from one subtropical forest. At day 170, the proportions of added glucose
    C respired were 32.2% for a single addition, approximately 42% for monthly additions
    and 37.5% for weekly additions. Fig. 1d and the within-soil Results support monthly
    > weekly > single (Tukey, P < 0.05). The text prints 41.9% for the subtropical
    monthly mean and 41.1% in its later comparison across soil types. The calculation
    uses isotope-estimated glucose-derived CO₂-C divided by cumulative glucose-C supplied.
    Figure 3a shows dissolved organic C near 1.95, 2.65, 3.1 and 3.0 mg C per g SOC
    in water-only, single, monthly and weekly treatments, respectively. These are
    concentrations in the unfumigated soil extracts after 170 days (means ± SE, four
    bottles per arm). All four subtropical bars carry Tukey letter a, with no detectable
    difference among these treatments at P < 0.05. Figure 3b shows microbial biomass
    C near 3.4, 4.4, 4.0 and 3.5 mg C per g SOC in water-only, single, monthly and
    weekly treatments, respectively, after 170 days (means ± SE, four bottles per
    arm). Biomass C was estimated from fumigated minus unfumigated extractable C using
    a 0.45 recovery factor. All four subtropical bars carry Tukey letter a, with no
    detectable difference among treatments at P < 0.05.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Quantify the original priming comparison and add the three-regimen
    respiratory fractions, net carbon balance and the two null terminal extract comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both native edge identifiers, their endpoints and the other two graphs.
  - Use added glucose-C for the glucose respiration fraction and initial soil organic
    carbon for cumulative priming and the net balance.
  - Verify the terminal dissolved organic and microbial biomass carbon treatment nulls
    against all four subtropical bars and letters in Figure 3.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The replicated units were incubation bottles. The study did not report replicated
  subtropical forests. Carbon balances apply to the 170-day observation. Pulse size
  varied with timing, and the different denominators for glucose respiration and soil-carbon
  pools constrain comparison.
- The investigator-deposited original and local figure images remain in the private
  case materials. The original catalog receipt is preserved; no original was re-uploaded.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T111541Z-ailao-soil-carbon-and-water-measurement-types
  relationship: Revises the older Qiao graph on the same owner. The separate floor-removal
    graph and Dinghushan study are preserved.
```
