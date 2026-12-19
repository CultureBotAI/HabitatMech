# Methane turnover potential and microbial counts in boreal forest C horizons

- Review: 20261219T042610Z-kenttarova-boreal-c-horizon-methane-oxidation-potential
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:24:28.913120Z
- Finished UTC: 2026-12-19T04:26:10.102214Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Methane oxidation potential was lower in the irrigated than the control C horizon in 2018 at Kenttärova, with no detected difference the following year. Potential methane production remained negligible. An independent Yakut birch-forest profile had lower recoverable fungal and bacterial counts in the C horizon than in the upper mineral A horizon.

## Scope And Provenance

Korkiakoski et al. sampled the bottom mineral C horizon of a spruce-dominated forest on glacial till at Kenttärova in Finnish Lapland. Kuzmina et al. separately sampled the C horizon of a permafrost birch-forest profile in central Yakutia. Both are independent field examples of the boreal forest C horizon in GOLD 6024. Incubated soil methane potential has a dry-soil mass denominator. Forest-floor chamber exchange integrates the entire profile. The Yakut community comparison measures culturable fractions under naturally covarying horizon conditions. None of the studies assigns the measured methane turnover to any of the four counted Yakut groups.

Selection: Korkiakoski et al. sampled the bottom mineral C horizon of a spruce-dominated forest on glacial till at Kenttärova in Finnish Lapland. Kuzmina et al. separately sampled the C horizon of a permafrost birch-forest profile in central Yakutia. Both are independent field examples of the boreal forest C horizon in GOLD 6024.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bd042db9ca1a807abfd5ec4e9ee33bae6be8b5e7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3bbb8de388 | data/habitats/terrestrial/c_horizon_substratum.yaml | generated | boreal forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3bbb8de388 | The native validation passed. |

## Scientific And Domain Assessments

### Methane turnover potential and microbial counts in boreal forest C horizons

evidence: supported. Targets: habitatmech:GOLD.3bbb8de388.

Korkiakoski et al. §§2.1 and 2.4, Fig. 7. The mineral C layer at Kenttärova had mean sampling depth 32.3 cm and mean thickness 13.4 cm based on six profile positions. In August 2018 and August 2019, position-specific composites supplied the potential assays. The two plots represented one Finnish spruce-dominated forest. Korkiakoski et al. Fig. 7a and §3.3, with the 2018_CH4_ox worksheet in DOI 10.5281/zenodo.5153347. Medians calculated from the published C-horizon data were 4.23048 for the control plot and 0.00005774 for the irrigated plot, in nmol CH₄ per gram of dry soil per day. The authors report P = 0.01 for the between-plot contrast. Five control and six irrigated numerical results represent within-plot composites. There was one plot per irrigation condition. Korkiakoski et al. §3.3 and Fig. 7b. The 2019_CH4_ox worksheet in DOI 10.5281/zenodo.5153347 gives C-horizon medians of 2.16900 for control and 0.00017091 for irrigated soil, nmol CH₄ per gram dry soil per day. The paper found a between-plot oxidation difference only in the illuvial layer in 2019. The C-horizon ranges were 0.0000851–6.00602 and 0.0001231–3.72086 in the control and irrigated samples. Korkiakoski et al. Fig. 7c–d and §3.3. The two production worksheets in DOI 10.5281/zenodo.5153347 give 2018 control and irrigated C-horizon medians of 2.87 and 2.45 × 10⁻⁶ nmol CH₄ per gram dry soil per day, respectively. The 2019 medians were 3.76 and 3.81 × 10⁻⁶ in the same units. The authors report P &lt; 0.01 between plots in 2018 and P &lt; 0.02 between years for the control C horizon, and describe its production as negligible. This assay is separate from forest-floor gas exchange. Kuzmina et al. (2022), Tables 1–3. One July 2019 birch-forest profile 8БС-18 supplied soil from the C horizon at 100–110 cm and the A horizon at 10–20 cm. Recoverable fungi averaged 4.6 ± 3.1 × 10⁴ versus 8.7 ± 0.3 × 10⁵ colony-forming units per gram dry soil, respectively. The authors used five parallel plates per determination. The table gives no horizon-pair test or explicit uncertainty convention. Kuzmina et al. (2022), Tables 1 and 3, profile 8БС-18. In the C horizon, recoverable ammonifiers, oligonitrophiles and actinomycetes averaged 4.6, 2.9 and 2.3 × 10⁴ colony-forming units per gram dry soil. Corresponding A-horizon means were 4.5, 4.0 and 4.9 × 10⁵. These are group-specific colony counts from the same profile. Nitrogen transformations and total in situ cell numbers were unmeasured.

## Findings

### F1: Boreal C-horizon studies omit measured methane turnover and in-soil microbial community counts

minor / open / confirmed; issue key: kenttarova-boreal-c-horizon-methane-oxidation-potential.

The prior graphs include isolate results and mineral chemistry. The new studies expose a plot contrast and its second-year null in methane oxidation potential, and independently quantify recoverable fungal and bacterial groups in identified C-horizon soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add horizon-resolved methane assay responses from Kenttärova and independent Yakut whole-soil group counts.

- Preserve the four earlier graphs and the count omission on the GOLD path.
- Distinguish within-plot samples and Figure 7 caption from actual archived numeric rows.
- Match Yakut measurements to the birch profile and its dry-soil mass units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.3bbb8de388; One GOLD environmental path and four earlier graphs. | supports | Korkiakoski et al. sampled the bottom mineral C horizon of a spruce-dominated forest on glacial till at Kenttärova in Finnish Lapland. Kuzmina et al. separately sampled the C horizon of a permafrost birch-forest profile in central Yakutia. Both are independent field examples of the boreal forest C horizon in GOLD 6024. |
| E2 | DOI:10.5194/bg-19-2025-2022; §§2.1, 2.4–2.5, 3.3 and Figure 7. | supports | Korkiakoski et al. §§2.1 and 2.4, Fig. 7. The mineral C layer at Kenttärova had mean sampling depth 32.3 cm and mean thickness 13.4 cm based on six profile positions. In August 2018 and August 2019, position-specific composites supplied the potential assays. The two plots represented one Finnish spruce-dominated forest. Korkiakoski et al. Fig. 7a and §3.3, with the 2018_CH4_ox worksheet in DOI 10.5281/zenodo.5153347. Medians calculated from the published C-horizon data were 4.23048 for the control plot and 0.00005774 for the irrigated plot, in nmol CH₄ per gram of dry soil per day. The authors report P = 0.01 for the between-plot contrast. Five control and six irrigated numerical results represent within-plot composites. There was one plot per irrigation condition. |
| E3 | DOI:10.5281/zenodo.5153347; Four oxidation/production worksheets, C-layer rows, five control and six irrigated values each. | supports | Korkiakoski et al. §3.3 and Fig. 7b. The 2019_CH4_ox worksheet in DOI 10.5281/zenodo.5153347 gives C-horizon medians of 2.16900 for control and 0.00017091 for irrigated soil, nmol CH₄ per gram dry soil per day. The paper found a between-plot oxidation difference only in the illuvial layer in 2019. The C-horizon ranges were 0.0000851–6.00602 and 0.0001231–3.72086 in the control and irrigated samples. Korkiakoski et al. Fig. 7c–d and §3.3. The two production worksheets in DOI 10.5281/zenodo.5153347 give 2018 control and irrigated C-horizon medians of 2.87 and 2.45 × 10⁻⁶ nmol CH₄ per gram dry soil per day, respectively. The 2019 medians were 3.76 and 3.81 × 10⁻⁶ in the same units. The authors report P &lt; 0.01 between plots in 2018 and P &lt; 0.02 between years for the control C horizon, and describe its production as negligible. This assay is separate from forest-floor gas exchange. |
| E4 | DOI:10.15372/SJFS20220603; Tables 1–3, site 8БС-18, and field sampling and count methods. | supports | Kuzmina et al. (2022), Tables 1–3. One July 2019 birch-forest profile 8БС-18 supplied soil from the C horizon at 100–110 cm and the A horizon at 10–20 cm. Recoverable fungi averaged 4.6 ± 3.1 × 10⁴ versus 8.7 ± 0.3 × 10⁵ colony-forming units per gram dry soil, respectively. The authors used five parallel plates per determination. The table gives no horizon-pair test or explicit uncertainty convention. Kuzmina et al. (2022), Tables 1 and 3, profile 8БС-18. In the C horizon, recoverable ammonifiers, oligonitrophiles and actinomycetes averaged 4.6, 2.9 and 2.3 × 10⁴ colony-forming units per gram dry soil. Corresponding A-horizon means were 4.5, 4.0 and 4.9 × 10⁵. These are group-specific colony counts from the same profile. Nitrogen transformations and total in situ cell numbers were unmeasured. |
| E5 | reviews/structured/20261218T115756Z-ruovesi-boreal-c-horizon-phosphate-loading/review.yaml; Previous Ruovesi study. | supports | The previous graph quantifies phosphorus loading in C-horizon material. |

## Limits And Additional Notes

- Kenttärova had one irrigated and one control plot. In each of two August visits, three to five cores were combined per position and horizon. The Methods report six composite samples per plot. Figure 7 prints n = 9. All four deposited worksheets contain five numerical C-horizon control observations and six irrigated observations. The Yakut birch stand contributed one profile with five parallel counting plates per determination.
- Incubated soil methane potential has a dry-soil mass denominator. Forest-floor chamber exchange integrates the entire profile. The Yakut community comparison measures culturable fractions under naturally covarying horizon conditions. None of the studies assigns the measured methane turnover to any of the four counted Yakut groups.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T042610Z-kenttarova-boreal-c-horizon-methane-oxidation-potential
kind: record
repository: CultureBotAI/HabitatMech
title: Methane turnover potential and microbial counts in boreal forest C horizons
started_at: '2026-12-19T04:24:28.913120Z'
finished_at: '2026-12-19T04:26:10.102214Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Comparison of the original Finnish results with the published
    C-horizon spreadsheet and the field profiles and community counts in the original
    Yakut tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Methane oxidation potential was lower in the irrigated than the control C
  horizon in 2018 at Kenttärova, with no detected difference the following year. Potential
  methane production remained negligible. An independent Yakut birch-forest profile
  had lower recoverable fungal and bacterial counts in the C horizon than in the upper
  mineral A horizon.
source:
  git_revision: bd042db9ca1a807abfd5ec4e9ee33bae6be8b5e7
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum.yaml
    sha256: b168ddd9fcbbf46ba60930b594acd92a6d61d212cb7e0d78d90823cd03004612
    role: target
  - path: reviews/structured/20261218T115756Z-ruovesi-boreal-c-horizon-phosphate-loading/review.yaml
    sha256: 1d685feeaa855b4c665de693625213f126f4d213a2e2607d825ca5a93bc7be3a
    role: context
targets:
- target_id: habitatmech:GOLD.3bbb8de388
  label: boreal forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
scope:
  description: Korkiakoski et al. sampled the bottom mineral C horizon of a spruce-dominated
    forest on glacial till at Kenttärova in Finnish Lapland. Kuzmina et al. separately
    sampled the C horizon of a permafrost birch-forest profile in central Yakutia.
    Both are independent field examples of the boreal forest C horizon in GOLD 6024.
    Incubated soil methane potential has a dry-soil mass denominator. Forest-floor
    chamber exchange integrates the entire profile. The Yakut community comparison
    measures culturable fractions under naturally covarying horizon conditions. None
    of the studies assigns the measured methane turnover to any of the four counted
    Yakut groups.
  selection: Korkiakoski et al. sampled the bottom mineral C horizon of a spruce-dominated
    forest on glacial till at Kenttärova in Finnish Lapland. Kuzmina et al. separately
    sampled the C horizon of a permafrost birch-forest profile in central Yakutia.
    Both are independent field examples of the boreal forest C horizon in GOLD 6024.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3bbb8de388
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.3bbb8de388
  locator: One GOLD environmental path and four earlier graphs.
  summary: Korkiakoski et al. sampled the bottom mineral C horizon of a spruce-dominated
    forest on glacial till at Kenttärova in Finnish Lapland. Kuzmina et al. separately
    sampled the C horizon of a permafrost birch-forest profile in central Yakutia.
    Both are independent field examples of the boreal forest C horizon in GOLD 6024.
  snapshot_sha256: b168ddd9fcbbf46ba60930b594acd92a6d61d212cb7e0d78d90823cd03004612
  accessed_at: '2026-12-19T04:26:10.102214Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5194/bg-19-2025-2022
  locator: §§2.1, 2.4–2.5, 3.3 and Figure 7.
  summary: Korkiakoski et al. §§2.1 and 2.4, Fig. 7. The mineral C layer at Kenttärova
    had mean sampling depth 32.3 cm and mean thickness 13.4 cm based on six profile
    positions. In August 2018 and August 2019, position-specific composites supplied
    the potential assays. The two plots represented one Finnish spruce-dominated forest.
    Korkiakoski et al. Fig. 7a and §3.3, with the 2018_CH4_ox worksheet in DOI 10.5281/zenodo.5153347.
    Medians calculated from the published C-horizon data were 4.23048 for the control
    plot and 0.00005774 for the irrigated plot, in nmol CH₄ per gram of dry soil per
    day. The authors report P = 0.01 for the between-plot contrast. Five control and
    six irrigated numerical results represent within-plot composites. There was one
    plot per irrigation condition.
  snapshot_sha256: f456b3fb93103443ea71bd506aa1b4262a1c59bbbfe3fe7e6c8478a1f19b51cc
  accessed_at: '2026-12-19T04:26:10.102214Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5281/zenodo.5153347
  locator: Four oxidation/production worksheets, C-layer rows, five control and six
    irrigated values each.
  summary: Korkiakoski et al. §3.3 and Fig. 7b. The 2019_CH4_ox worksheet in DOI 10.5281/zenodo.5153347
    gives C-horizon medians of 2.16900 for control and 0.00017091 for irrigated soil,
    nmol CH₄ per gram dry soil per day. The paper found a between-plot oxidation difference
    only in the illuvial layer in 2019. The C-horizon ranges were 0.0000851–6.00602
    and 0.0001231–3.72086 in the control and irrigated samples. Korkiakoski et al.
    Fig. 7c–d and §3.3. The two production worksheets in DOI 10.5281/zenodo.5153347
    give 2018 control and irrigated C-horizon medians of 2.87 and 2.45 × 10⁻⁶ nmol
    CH₄ per gram dry soil per day, respectively. The 2019 medians were 3.76 and 3.81
    × 10⁻⁶ in the same units. The authors report P < 0.01 between plots in 2018 and
    P < 0.02 between years for the control C horizon, and describe its production
    as negligible. This assay is separate from forest-floor gas exchange.
  snapshot_sha256: 5a7a607ad3fc29b3fe35305ebb33b4efe620bd4f343f41e80a85087b87b9e510
  accessed_at: '2026-12-19T04:26:10.102214Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.15372/SJFS20220603
  locator: Tables 1–3, site 8БС-18, and field sampling and count methods.
  summary: Kuzmina et al. (2022), Tables 1–3. One July 2019 birch-forest profile 8БС-18
    supplied soil from the C horizon at 100–110 cm and the A horizon at 10–20 cm.
    Recoverable fungi averaged 4.6 ± 3.1 × 10⁴ versus 8.7 ± 0.3 × 10⁵ colony-forming
    units per gram dry soil, respectively. The authors used five parallel plates per
    determination. The table gives no horizon-pair test or explicit uncertainty convention.
    Kuzmina et al. (2022), Tables 1 and 3, profile 8БС-18. In the C horizon, recoverable
    ammonifiers, oligonitrophiles and actinomycetes averaged 4.6, 2.9 and 2.3 × 10⁴
    colony-forming units per gram dry soil. Corresponding A-horizon means were 4.5,
    4.0 and 4.9 × 10⁵. These are group-specific colony counts from the same profile.
    Nitrogen transformations and total in situ cell numbers were unmeasured.
  snapshot_sha256: 65399a0a976de39203180d1f24bac55db4158f369cd23a8b517689900981cdb0
  accessed_at: '2026-12-19T04:26:10.102214Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T115756Z-ruovesi-boreal-c-horizon-phosphate-loading/review.yaml
  locator: Previous Ruovesi study.
  summary: The previous graph quantifies phosphorus loading in C-horizon material.
  snapshot_sha256: 1d685feeaa855b4c665de693625213f126f4d213a2e2607d825ca5a93bc7be3a
  accessed_at: '2026-12-19T04:26:10.102214Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/kenttarova-boreal-c-horizon-methane-oxidation-potential/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/kenttarova-boreal-c-horizon-methane-oxidation-potential/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/kenttarova-boreal-c-horizon-methane-oxidation-potential/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane turnover potential and microbial counts in boreal forest C horizons
  outcome: supported
  summary: Korkiakoski et al. §§2.1 and 2.4, Fig. 7. The mineral C layer at Kenttärova
    had mean sampling depth 32.3 cm and mean thickness 13.4 cm based on six profile
    positions. In August 2018 and August 2019, position-specific composites supplied
    the potential assays. The two plots represented one Finnish spruce-dominated forest.
    Korkiakoski et al. Fig. 7a and §3.3, with the 2018_CH4_ox worksheet in DOI 10.5281/zenodo.5153347.
    Medians calculated from the published C-horizon data were 4.23048 for the control
    plot and 0.00005774 for the irrigated plot, in nmol CH₄ per gram of dry soil per
    day. The authors report P = 0.01 for the between-plot contrast. Five control and
    six irrigated numerical results represent within-plot composites. There was one
    plot per irrigation condition. Korkiakoski et al. §3.3 and Fig. 7b. The 2019_CH4_ox
    worksheet in DOI 10.5281/zenodo.5153347 gives C-horizon medians of 2.16900 for
    control and 0.00017091 for irrigated soil, nmol CH₄ per gram dry soil per day.
    The paper found a between-plot oxidation difference only in the illuvial layer
    in 2019. The C-horizon ranges were 0.0000851–6.00602 and 0.0001231–3.72086 in
    the control and irrigated samples. Korkiakoski et al. Fig. 7c–d and §3.3. The
    two production worksheets in DOI 10.5281/zenodo.5153347 give 2018 control and
    irrigated C-horizon medians of 2.87 and 2.45 × 10⁻⁶ nmol CH₄ per gram dry soil
    per day, respectively. The 2019 medians were 3.76 and 3.81 × 10⁻⁶ in the same
    units. The authors report P < 0.01 between plots in 2018 and P < 0.02 between
    years for the control C horizon, and describe its production as negligible. This
    assay is separate from forest-floor gas exchange. Kuzmina et al. (2022), Tables
    1–3. One July 2019 birch-forest profile 8БС-18 supplied soil from the C horizon
    at 100–110 cm and the A horizon at 10–20 cm. Recoverable fungi averaged 4.6 ±
    3.1 × 10⁴ versus 8.7 ± 0.3 × 10⁵ colony-forming units per gram dry soil, respectively.
    The authors used five parallel plates per determination. The table gives no horizon-pair
    test or explicit uncertainty convention. Kuzmina et al. (2022), Tables 1 and 3,
    profile 8БС-18. In the C horizon, recoverable ammonifiers, oligonitrophiles and
    actinomycetes averaged 4.6, 2.9 and 2.3 × 10⁴ colony-forming units per gram dry
    soil. Corresponding A-horizon means were 4.5, 4.0 and 4.9 × 10⁵. These are group-specific
    colony counts from the same profile. Nitrogen transformations and total in situ
    cell numbers were unmeasured.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kenttarova-boreal-c-horizon-methane-oxidation-potential
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Boreal C-horizon studies omit measured methane turnover and in-soil microbial
    community counts
  description: The prior graphs include isolate results and mineral chemistry. The
    new studies expose a plot contrast and its second-year null in methane oxidation
    potential, and independently quantify recoverable fungal and bacterial groups
    in identified C-horizon soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add horizon-resolved methane assay responses from Kenttärova and independent
    Yakut whole-soil group counts.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four earlier graphs and the count omission on the GOLD path.
  - Distinguish within-plot samples and Figure 7 caption from actual archived numeric
    rows.
  - Match Yakut measurements to the birch profile and its dry-soil mass units.
  target_ids:
  - habitatmech:GOLD.3bbb8de388
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum.yaml
    role: Authoritative study graph
limitations:
- Kenttärova had one irrigated and one control plot. In each of two August visits,
  three to five cores were combined per position and horizon. The Methods report six
  composite samples per plot. Figure 7 prints n = 9. All four deposited worksheets
  contain five numerical C-horizon control observations and six irrigated observations.
  The Yakut birch stand contributed one profile with five parallel counting plates
  per determination.
- Incubated soil methane potential has a dry-soil mass denominator. Forest-floor chamber
  exchange integrates the entire profile. The Yakut community comparison measures
  culturable fractions under naturally covarying horizon conditions. None of the studies
  assigns the measured methane turnover to any of the four counted Yakut groups.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T115756Z-ruovesi-boreal-c-horizon-phosphate-loading
  relationship: The Ruovesi soil comparison measured mineral phosphate retention.
    The two new originals measure methane-turnover potential and recoverable community
    counts.
```
