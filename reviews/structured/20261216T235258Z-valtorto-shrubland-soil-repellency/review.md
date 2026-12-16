# Water repellency in shrubland topsoil after experimental fire and vegetation clipping at Valtorto

- Review: 20261216T235258Z-valtorto-shrubland-soil-repellency
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:51:26.555475Z
- Finished UTC: 2026-12-16T23:52:58.476284Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After the February 2009 experimental fire at Valtorto, water drops persisted on a higher proportion of field-moist topsoil samples. In June, three matched sets of field plots showed different treatment contrasts at the mineral surface and at 2 cm on the dates reported.

## Scope And Provenance

Measured soil water repellency in the gravelly loamy sand under dense heath and shrubs at Valtorto. This field example independently matches the native shrubland soil definition. The source rows are kept at their recorded GOLD scope.

Selection: Measured soil water repellency in the gravelly loamy sand under dense heath and shrubs at Valtorto. This field example independently matches the native shrubland soil definition. The source rows are kept at their recorded GOLD scope.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 186acddae6becf9a12be5301d67ff2a96f4318d1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d4baa2c1f1 | data/habitats/terrestrial/shrubland_soil.yaml | generated | shrubland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |

## Scientific And Domain Assessments

### Measured water repellency before and after fire and in matched burned, clipped and undisturbed shrubland soil

evidence: supported. Targets: habitatmech:GOLD.d4baa2c1f1.

A prescribed fire on 20 February 2009 affected 9 ha in the Valtorto shrubland in north-central Portugal. Ten transects provided field-moist samples from 0–2.5 cm before and after fire. Three sites along the burn boundary later provided adjacent burned, undisturbed unburned and clipped unburned plots matched for terrain and pre-fire vegetation. In ten transects with ten 0–2.5 cm samples each on both dates, the proportion classified as water repellent by the water-drop penetration test rose from 55% on 18 February to 98% about three hours after the fire on 20 February 2009 (Ch. 6, Fig. 6.3). These samples were tested at field moisture the following day. The authors report P = 0.02 for the paired change in the ordinal persistence class. On 11 June 2009 the mean proportion of repellent field readings at the mineral soil surface was approximately 100% in burned plots and 80% in clipped unburned plots (both group a), compared with about 7% in undisturbed unburned plots (group b). Read from Fig. 6.5; three plots per condition and five within-plot readings per date. Different letters indicate P &lt; 0.05 for that date and depth. On 17 June 2009 the mean proportion of repellent field readings at 2 cm was approximately 67% in burned plots (group a), 27% in undisturbed unburned plots and 20% in clipped unburned plots (both group b). Read from Fig. 6.5; three plots per condition with five within-plot readings. A reading was positive when a water drop had still to infiltrate within five seconds.

## Findings

### F1: The shrubland soil owner lacks a separately measured fire and vegetation-removal response

minor / open / confirmed; issue key: valtorto-shrubland-soil-repellency.

A prescribed fire on 20 February 2009 affected 9 ha in the Valtorto shrubland in north-central Portugal. Ten transects provided field-moist samples from 0–2.5 cm before and after fire. Three sites along the burn boundary later provided adjacent burned, undisturbed unburned and clipped unburned plots matched for terrain and pre-fire vegetation. In ten transects with ten 0–2.5 cm samples each on both dates, the proportion classified as water repellent by the water-drop penetration test rose from 55% on 18 February to 98% about three hours after the fire on 20 February 2009 (Ch. 6, Fig. 6.3). These samples were tested at field moisture the following day. The authors report P = 0.02 for the paired change in the ordinal persistence class. On 11 June 2009 the mean proportion of repellent field readings at the mineral soil surface was approximately 100% in burned plots and 80% in clipped unburned plots (both group a), compared with about 7% in undisturbed unburned plots (group b). Read from Fig. 6.5; three plots per condition and five within-plot readings per date. Different letters indicate P &lt; 0.05 for that date and depth. On 17 June 2009 the mean proportion of repellent field readings at 2 cm was approximately 67% in burned plots (group a), 27% in undisturbed unburned plots and 20% in clipped unburned plots (both group b). Read from Fig. 6.5; three plots per condition with five within-plot readings. A reading was positive when a water drop had still to infiltrate within five seconds.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Valtorto before–after and three-treatment contrasts with their field and analytical sampling units and dates.

- Test the 55% and 98% values and sampled interval against the original transect figure and text.
- Inspect the plotted June field means, letters, depth labels, dates and nesting.
- Preserve both prior graphs, source membership and historical findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/shrubland_soil.yaml; Native identity and source attestation | supports | Measured soil water repellency in the gravelly loamy sand under dense heath and shrubs at Valtorto. This field example independently matches the native shrubland soil definition. The source rows are kept at their recorded GOLD scope. |
| E2 | https://doi.org/10.18174/169616; Stoof 2011, Ch. 6, §§6.2.1–6.2.4, pp. 85–88; 9-ha burn, transects and matched shrubland plots. | supports | A prescribed fire on 20 February 2009 affected 9 ha in the Valtorto shrubland in north-central Portugal. Ten transects provided field-moist samples from 0–2.5 cm before and after fire. Three sites along the burn boundary later provided adjacent burned, undisturbed unburned and clipped unburned plots matched for terrain and pre-fire vegetation. |
| E3 | https://doi.org/10.18174/169616; Fig. 6.3 and §§6.2.3, 6.2.5 and 6.3.3, pp. 87–88, 92–93; 0–2.5 cm field-moist samples before and after the experimental fire. | supports | In ten transects with ten 0–2.5 cm samples each on both dates, the proportion classified as water repellent by the water-drop penetration test rose from 55% on 18 February to 98% about three hours after the fire on 20 February 2009 (Ch. 6, Fig. 6.3). These samples were tested at field moisture the following day. The authors report P = 0.02 for the paired change in the ordinal persistence class. |
| E4 | https://doi.org/10.18174/169616; Fig. 6.5, p. 95, Soil surface panel, 11 June 2009. Site and within-plot measurements in §§6.2.4–6.2.5. | supports | On 11 June 2009 the mean proportion of repellent field readings at the mineral soil surface was approximately 100% in burned plots and 80% in clipped unburned plots (both group a), compared with about 7% in undisturbed unburned plots (group b). Read from Fig. 6.5; three plots per condition and five within-plot readings per date. Different letters indicate P &lt; 0.05 for that date and depth. |
| E5 | https://doi.org/10.18174/169616; Fig. 6.5, p. 95, 2 cm panel, 17 June 2009. Depth and date-specific treatment groups; §6.3.4. | supports | On 17 June 2009 the mean proportion of repellent field readings at 2 cm was approximately 67% in burned plots (group a), 27% in undisturbed unburned plots and 20% in clipped unburned plots (both group b). Read from Fig. 6.5; three plots per condition with five within-plot readings. A reading was positive when a water drop had still to infiltrate within five seconds. |

## Limits And Additional Notes

- One catchment was burned. Its ten transects were sampled destructively a few centimetres upslope of previous points. The 100 samples per date were subsamples of one fire. Pre-existing repellency and weather can affect a before-and-after comparison.
- For the post-fire plot study, each of three sites had one plot per condition. Plots were chosen at the boundary of the February fire and matched for terrain, soil depth and pre-fire vegetation. All vegetation and most litter were removed from the clipped plots on 3 June. The authors did not specify randomized fire or clipping allocation.
- Measurements on 11 and 17 June concern different dates and depths. The graph reports figure estimates for those individual days. Each sample position, depth and repeated visit belongs to its plot. Reported P = 0.02 concerns ordinal persistence across the fire, while letters in Fig. 6.5 compare the three plot conditions within one date and depth.
- The binary field threshold was five seconds. Table 6.2 prints overlapping bounds for ordinal classes 2 and 3; the graph uses only the binary result for its percentages. Soil moisture did not differ detectably in the immediate transect comparison (P = 0.93).
- The drop tests determine the occurrence and persistence of water repellency. They do not measure infiltration capacity, soil carbon flux, or sediment export. The university thesis identifies Chapter 6 as the accepted journal study. Both publication identifiers describe the same field observations.
- The earlier Salazar laboratory wetting study measured carbon dioxide efflux and the Garraf field study measured soil moisture and protease under rain exclusion. The Valtorto work measured drop penetration after field fire and clipping; historical findings for the other studies retain their recorded status.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T235258Z-valtorto-shrubland-soil-repellency
kind: record
repository: CultureBotAI/HabitatMech
title: Water repellency in shrubland topsoil after experimental fire and vegetation
  clipping at Valtorto
started_at: '2026-12-16T23:51:26.555475Z'
finished_at: '2026-12-16T23:52:58.476284Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the author’s original thesis Chapter 6 and independently
    checked the plotted date- and depth-specific contrasts with another curator. Verified
    both previous owner overlays and historical source rows.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After the February 2009 experimental fire at Valtorto, water drops persisted
  on a higher proportion of field-moist topsoil samples. In June, three matched sets
  of field plots showed different treatment contrasts at the mineral surface and at
  2 cm on the dates reported.
source:
  git_revision: 186acddae6becf9a12be5301d67ff2a96f4318d1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/shrubland_soil.yaml
    sha256: 4bb903a10faf65c922d9ddcd7e9e9cde81a62e38eaff7cc0e99e181b65deab58
    role: target
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261215T234935Z-garraf-shrubland-soil-enzymes/review.yaml
    sha256: f04b23dc728932f14e5799add153db31a887dfff8ab2e1ed06b3dd6a60bb96f6
    role: context
targets:
- target_id: habitatmech:GOLD.d4baa2c1f1
  label: shrubland soil
  path: data/habitats/terrestrial/shrubland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
scope:
  description: Measured soil water repellency in the gravelly loamy sand under dense
    heath and shrubs at Valtorto. This field example independently matches the native
    shrubland soil definition. The source rows are kept at their recorded GOLD scope.
  selection: Measured soil water repellency in the gravelly loamy sand under dense
    heath and shrubs at Valtorto. This field example independently matches the native
    shrubland soil definition. The source rows are kept at their recorded GOLD scope.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d4baa2c1f1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/shrubland_soil.yaml
  locator: Native identity and source attestation
  summary: Measured soil water repellency in the gravelly loamy sand under dense heath
    and shrubs at Valtorto. This field example independently matches the native shrubland
    soil definition. The source rows are kept at their recorded GOLD scope.
  snapshot_sha256: 4bb903a10faf65c922d9ddcd7e9e9cde81a62e38eaff7cc0e99e181b65deab58
  accessed_at: '2026-12-16T23:52:58.476284Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.18174/169616
  locator: Stoof 2011, Ch. 6, §§6.2.1–6.2.4, pp. 85–88; 9-ha burn, transects and matched
    shrubland plots.
  summary: A prescribed fire on 20 February 2009 affected 9 ha in the Valtorto shrubland
    in north-central Portugal. Ten transects provided field-moist samples from 0–2.5
    cm before and after fire. Three sites along the burn boundary later provided adjacent
    burned, undisturbed unburned and clipped unburned plots matched for terrain and
    pre-fire vegetation.
  snapshot_sha256: 4fa64c5386b5a5951b2093e93ee988dd8b87cb0f328392f21af081a3b75a4f63
  accessed_at: '2026-12-16T23:52:58.476284Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.18174/169616
  locator: Fig. 6.3 and §§6.2.3, 6.2.5 and 6.3.3, pp. 87–88, 92–93; 0–2.5 cm field-moist
    samples before and after the experimental fire.
  summary: In ten transects with ten 0–2.5 cm samples each on both dates, the proportion
    classified as water repellent by the water-drop penetration test rose from 55%
    on 18 February to 98% about three hours after the fire on 20 February 2009 (Ch.
    6, Fig. 6.3). These samples were tested at field moisture the following day. The
    authors report P = 0.02 for the paired change in the ordinal persistence class.
  snapshot_sha256: 4fa64c5386b5a5951b2093e93ee988dd8b87cb0f328392f21af081a3b75a4f63
  accessed_at: '2026-12-16T23:52:58.476284Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.18174/169616
  locator: Fig. 6.5, p. 95, Soil surface panel, 11 June 2009. Site and within-plot
    measurements in §§6.2.4–6.2.5.
  summary: On 11 June 2009 the mean proportion of repellent field readings at the
    mineral soil surface was approximately 100% in burned plots and 80% in clipped
    unburned plots (both group a), compared with about 7% in undisturbed unburned
    plots (group b). Read from Fig. 6.5; three plots per condition and five within-plot
    readings per date. Different letters indicate P < 0.05 for that date and depth.
  snapshot_sha256: 4fa64c5386b5a5951b2093e93ee988dd8b87cb0f328392f21af081a3b75a4f63
  accessed_at: '2026-12-16T23:52:58.476284Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.18174/169616
  locator: Fig. 6.5, p. 95, 2 cm panel, 17 June 2009. Depth and date-specific treatment
    groups; §6.3.4.
  summary: On 17 June 2009 the mean proportion of repellent field readings at 2 cm
    was approximately 67% in burned plots (group a), 27% in undisturbed unburned plots
    and 20% in clipped unburned plots (both group b). Read from Fig. 6.5; three plots
    per condition with five within-plot readings. A reading was positive when a water
    drop had still to infiltrate within five seconds.
  snapshot_sha256: 4fa64c5386b5a5951b2093e93ee988dd8b87cb0f328392f21af081a3b75a4f63
  accessed_at: '2026-12-16T23:52:58.476284Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/shrubland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/valtorto-shrubland-soil-repellency/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/valtorto-shrubland-soil-repellency/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/valtorto-shrubland-soil-repellency/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured water repellency before and after fire and in matched burned, clipped
    and undisturbed shrubland soil
  outcome: supported
  summary: A prescribed fire on 20 February 2009 affected 9 ha in the Valtorto shrubland
    in north-central Portugal. Ten transects provided field-moist samples from 0–2.5
    cm before and after fire. Three sites along the burn boundary later provided adjacent
    burned, undisturbed unburned and clipped unburned plots matched for terrain and
    pre-fire vegetation. In ten transects with ten 0–2.5 cm samples each on both dates,
    the proportion classified as water repellent by the water-drop penetration test
    rose from 55% on 18 February to 98% about three hours after the fire on 20 February
    2009 (Ch. 6, Fig. 6.3). These samples were tested at field moisture the following
    day. The authors report P = 0.02 for the paired change in the ordinal persistence
    class. On 11 June 2009 the mean proportion of repellent field readings at the
    mineral soil surface was approximately 100% in burned plots and 80% in clipped
    unburned plots (both group a), compared with about 7% in undisturbed unburned
    plots (group b). Read from Fig. 6.5; three plots per condition and five within-plot
    readings per date. Different letters indicate P < 0.05 for that date and depth.
    On 17 June 2009 the mean proportion of repellent field readings at 2 cm was approximately
    67% in burned plots (group a), 27% in undisturbed unburned plots and 20% in clipped
    unburned plots (both group b). Read from Fig. 6.5; three plots per condition with
    five within-plot readings. A reading was positive when a water drop had still
    to infiltrate within five seconds.
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: valtorto-shrubland-soil-repellency
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The shrubland soil owner lacks a separately measured fire and vegetation-removal
    response
  description: A prescribed fire on 20 February 2009 affected 9 ha in the Valtorto
    shrubland in north-central Portugal. Ten transects provided field-moist samples
    from 0–2.5 cm before and after fire. Three sites along the burn boundary later
    provided adjacent burned, undisturbed unburned and clipped unburned plots matched
    for terrain and pre-fire vegetation. In ten transects with ten 0–2.5 cm samples
    each on both dates, the proportion classified as water repellent by the water-drop
    penetration test rose from 55% on 18 February to 98% about three hours after the
    fire on 20 February 2009 (Ch. 6, Fig. 6.3). These samples were tested at field
    moisture the following day. The authors report P = 0.02 for the paired change
    in the ordinal persistence class. On 11 June 2009 the mean proportion of repellent
    field readings at the mineral soil surface was approximately 100% in burned plots
    and 80% in clipped unburned plots (both group a), compared with about 7% in undisturbed
    unburned plots (group b). Read from Fig. 6.5; three plots per condition and five
    within-plot readings per date. Different letters indicate P < 0.05 for that date
    and depth. On 17 June 2009 the mean proportion of repellent field readings at
    2 cm was approximately 67% in burned plots (group a), 27% in undisturbed unburned
    plots and 20% in clipped unburned plots (both group b). Read from Fig. 6.5; three
    plots per condition with five within-plot readings. A reading was positive when
    a water drop had still to infiltrate within five seconds.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Valtorto before–after and three-treatment contrasts with
    their field and analytical sampling units and dates.
  finding_ids:
  - F1
  acceptance_checks:
  - Test the 55% and 98% values and sampled interval against the original transect
    figure and text.
  - Inspect the plotted June field means, letters, depth labels, dates and nesting.
  - Preserve both prior graphs, source membership and historical findings.
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
limitations:
- One catchment was burned. Its ten transects were sampled destructively a few centimetres
  upslope of previous points. The 100 samples per date were subsamples of one fire.
  Pre-existing repellency and weather can affect a before-and-after comparison.
- For the post-fire plot study, each of three sites had one plot per condition. Plots
  were chosen at the boundary of the February fire and matched for terrain, soil depth
  and pre-fire vegetation. All vegetation and most litter were removed from the clipped
  plots on 3 June. The authors did not specify randomized fire or clipping allocation.
- Measurements on 11 and 17 June concern different dates and depths. The graph reports
  figure estimates for those individual days. Each sample position, depth and repeated
  visit belongs to its plot. Reported P = 0.02 concerns ordinal persistence across
  the fire, while letters in Fig. 6.5 compare the three plot conditions within one
  date and depth.
- The binary field threshold was five seconds. Table 6.2 prints overlapping bounds
  for ordinal classes 2 and 3; the graph uses only the binary result for its percentages.
  Soil moisture did not differ detectably in the immediate transect comparison (P
  = 0.93).
- The drop tests determine the occurrence and persistence of water repellency. They
  do not measure infiltration capacity, soil carbon flux, or sediment export. The
  university thesis identifies Chapter 6 as the accepted journal study. Both publication
  identifiers describe the same field observations.
- The earlier Salazar laboratory wetting study measured carbon dioxide efflux and
  the Garraf field study measured soil moisture and protease under rain exclusion.
  The Valtorto work measured drop penetration after field fire and clipping; historical
  findings for the other studies retain their recorded status.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T234935Z-garraf-shrubland-soil-enzymes
  relationship: The earlier Salazar laboratory wetting study measured carbon dioxide
    efflux and the Garraf field study measured soil moisture and protease under rain
    exclusion. The Valtorto work measured drop penetration after field fire and clipping;
    historical findings for the other studies retain their recorded status.
```
