# Microbial lipid markers in upper mineral soil two years after the Västmanland wildfire

- Review: 20261217T102457Z-vastmanland-boreal-mineral-soil-fire
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:23:06.968424Z
- Finished UTC: 2026-12-17T10:24:57.412299Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Burned stands had lower concentrations of fungal and bacterial phospholipid fatty acids in the upper 5 cm of mineral soil than nearby unburned stands. The fungal-to-bacterial marker ratio showed no statistically detectable difference. The comparison covers stands sampled after one wildfire.

## Scope And Provenance

Field comparison of the upper mineral horizon in burned and reference boreal pine stands in central Sweden.

Selection: GOLD ecosystem 6025 identifies mineral horizons beneath boreal forest organic layers. The Swedish study collected the upper 5 cm of that underlying material separately at each sampled Scots pine stand. The field samples provide an independent example of this soil class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2b7613953e69dc6fdd87db00a233ef3992cf2a7d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cf61f100c6 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml | generated | boreal forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |

## Scientific And Domain Assessments

### Postfire stand comparison of mineral-soil microbial lipid markers

evidence: supported. Targets: habitatmech:GOLD.cf61f100c6.

In September 2016, two years after the Västmanland wildfire, investigators sampled the upper 5 cm of mineral soil separately from the overlying organic horizon. They collected one mineral-soil composite per stand from available material at 25 grid positions in each of 25 burned and seven nearby unburned stands. Bedrock or boulders prevented recovery of mineral soil at some positions. In the burned and unburned stands, respectively, the mean concentration of the fungal phospholipid fatty acid (PLFA) marker was 22.8 ± 1.8 and 34.3 ± 5.3 nmol per g dry mineral soil (mean ± SE, stand comparison P = 0.023). The authors used this lipid as an indicator of fungal biomass. The mean summed concentration of the bacterial PLFA markers was 74.1 ± 5.4 nmol per g dry mineral soil in burned stands and 102 ± 10 in unburned stands (mean ± SE, P = 0.020). The sum represents the selected bacterial lipids detected in each soil composite. The fungal-to-bacterial PLFA ratio averaged 0.31 ± 0.01 in burned stands and 0.34 ± 0.04 in unburned stands (mean ± SE). The field comparison did not detect a difference in the ratio (P = 0.285).

## Findings

### F1: The mineral-soil overlay lacks the measured microbial-lipid response after a boreal wildfire

minor / open / confirmed; issue key: vastmanland-boreal-mineral-soil-fire.

Burned stands had lower concentrations of fungal and bacterial phospholipid fatty acids in the upper 5 cm of mineral soil than nearby unburned stands. The fungal-to-bacterial marker ratio showed no statistically detectable difference. The comparison covers stands sampled after one wildfire.

## Recommended Actions And Acceptance Checks

### ACT1

Add the mineral-soil fungal and bacterial lipid-marker concentrations and their ratio from the Västmanland burned and unburned stands.

- Verify the three mineral-soil rows, dry-mass units, stand-level SE and independent statistical comparisons.
- Preserve the organic-horizon boundary, the nonrandom fire comparison, the reused original data distinction and the two existing graphs.
- Regenerate native soil and validate the committed evidence and five tracked paths.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml; Native definition, attestation, parents and two prior graphs | supports | GOLD ecosystem 6025 identifies mineral horizons beneath boreal forest organic layers. The Swedish study collected the upper 5 cm of that underlying material separately at each sampled Scots pine stand. The field samples provide an independent example of this soil class. |
| E2 | PMID:37206687; Sections 2.2 and 2.3.2, stand selection and pooling by soil layer; Figure 2 | supports | In September 2016, two years after the Västmanland wildfire, investigators sampled the upper 5 cm of mineral soil separately from the overlying organic horizon. They collected one mineral-soil composite per stand from available material at 25 grid positions in each of 25 burned and seven nearby unburned stands. Bedrock or boulders prevented recovery of mineral soil at some positions. |
| E3 | PMID:37206687; Section 2.4.2 and Table 3, mineral soil, Fungi row | supports | In the burned and unburned stands, respectively, the mean concentration of the fungal phospholipid fatty acid (PLFA) marker was 22.8 ± 1.8 and 34.3 ± 5.3 nmol per g dry mineral soil (mean ± SE, stand comparison P = 0.023). The authors used this lipid as an indicator of fungal biomass. |
| E4 | PMID:37206687; Section 2.4.2 and Table 3, mineral soil, Bacteria row | supports | The mean summed concentration of the bacterial PLFA markers was 74.1 ± 5.4 nmol per g dry mineral soil in burned stands and 102 ± 10 in unburned stands (mean ± SE, P = 0.020). The sum represents the selected bacterial lipids detected in each soil composite. |
| E5 | PMID:37206687; Table 3, mineral soil, Fungal to bacterial ratio row and footnote | supports | The fungal-to-bacterial PLFA ratio averaged 0.31 ± 0.01 in burned stands and 0.34 ± 0.04 in unburned stands (mean ± SE). The field comparison did not detect a difference in the ratio (P = 0.285). |

## Limits And Additional Notes

- One unplanned wildfire affected the burned stands. Reference stands were selected within 500 m of the fire perimeter with similar soil parent material, prefire stand age, management history and elevation. Burn history was not randomly assigned and the authors had no paired prefire microbial measurement for these stands.
- Each stand supplied a separate bulk mineral-soil composite at one postfire visit. Grid cores are within-stand subsamples. The organic horizon was separated during collection and its much larger concentration contrasts are outside the graph.
- The lipid concentrations are biomass proxies. They do not independently measure microbial cell number, community-wide respiration, recovery rate or a specific pathway. The fungal-to-bacterial result describes the statistical comparison, without an equivalence test.
- The ergosterol measurements in Table 3 were credited by footnote to Pérez-Izquierdo et al. (2021), and sequencing in the organic horizon also came from earlier work. Both are excluded from the new measurements. The mineral-soil PLFA contrasts come from the 2023 field study.
- The E-horizon nutrient and respiration experiment and the Karkkila BC-horizon field chemistry retain their own material and sampling conditions. The previously resolved parent and citation findings retain their native status.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T102457Z-vastmanland-boreal-mineral-soil-fire
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial lipid markers in upper mineral soil two years after the Västmanland
  wildfire
started_at: '2026-12-17T10:23:06.968424Z'
finished_at: '2026-12-17T10:24:57.412299Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The publisher-designated field article, its Table 3 and a second
    reader were checked. The mineral-soil values were reproduced directly from the
    primary XML.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Burned stands had lower concentrations of fungal and bacterial phospholipid
  fatty acids in the upper 5 cm of mineral soil than nearby unburned stands. The fungal-to-bacterial
  marker ratio showed no statistically detectable difference. The comparison covers
  stands sampled after one wildfire.
source:
  git_revision: 2b7613953e69dc6fdd87db00a233ef3992cf2a7d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
    sha256: 87c8149bbeba9efaaaf648228b7acec185c24a4aa0f2e15d352383d53db3a3c4
    role: target
  - path: reviews/structured/20261212T124146Z-forest-subsoils-current-applied-followup/review.yaml
    sha256: 411e4bf96d4bd6b8255e5ec139be47cef8f45acd4272d184aac46e763a410368
    role: context
  - path: reviews/structured/20261215T215305Z-karkkila-boreal-mineral-soil/review.yaml
    sha256: 6df00921b7dbd21234e834c27484becfccc75d5f1eef2de281e72ecb4f7e3d92
    role: context
targets:
- target_id: habitatmech:GOLD.cf61f100c6
  label: boreal forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
scope:
  description: Field comparison of the upper mineral horizon in burned and reference
    boreal pine stands in central Sweden.
  selection: GOLD ecosystem 6025 identifies mineral horizons beneath boreal forest
    organic layers. The Swedish study collected the upper 5 cm of that underlying
    material separately at each sampled Scots pine stand. The field samples provide
    an independent example of this soil class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cf61f100c6
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  locator: Native definition, attestation, parents and two prior graphs
  summary: GOLD ecosystem 6025 identifies mineral horizons beneath boreal forest organic
    layers. The Swedish study collected the upper 5 cm of that underlying material
    separately at each sampled Scots pine stand. The field samples provide an independent
    example of this soil class.
  snapshot_sha256: 87c8149bbeba9efaaaf648228b7acec185c24a4aa0f2e15d352383d53db3a3c4
  accessed_at: '2026-12-17T10:24:57.412299Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:37206687
  locator: Sections 2.2 and 2.3.2, stand selection and pooling by soil layer; Figure
    2
  summary: In September 2016, two years after the Västmanland wildfire, investigators
    sampled the upper 5 cm of mineral soil separately from the overlying organic horizon.
    They collected one mineral-soil composite per stand from available material at
    25 grid positions in each of 25 burned and seven nearby unburned stands. Bedrock
    or boulders prevented recovery of mineral soil at some positions.
  snapshot_sha256: bc383b79294714d01baf3f592c338f76d79aff6ee525c21ce4fc91a12d509385
  accessed_at: '2026-12-17T10:24:57.412299Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:37206687
  locator: Section 2.4.2 and Table 3, mineral soil, Fungi row
  summary: In the burned and unburned stands, respectively, the mean concentration
    of the fungal phospholipid fatty acid (PLFA) marker was 22.8 ± 1.8 and 34.3 ±
    5.3 nmol per g dry mineral soil (mean ± SE, stand comparison P = 0.023). The authors
    used this lipid as an indicator of fungal biomass.
  snapshot_sha256: bc383b79294714d01baf3f592c338f76d79aff6ee525c21ce4fc91a12d509385
  accessed_at: '2026-12-17T10:24:57.412299Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:37206687
  locator: Section 2.4.2 and Table 3, mineral soil, Bacteria row
  summary: The mean summed concentration of the bacterial PLFA markers was 74.1 ±
    5.4 nmol per g dry mineral soil in burned stands and 102 ± 10 in unburned stands
    (mean ± SE, P = 0.020). The sum represents the selected bacterial lipids detected
    in each soil composite.
  snapshot_sha256: bc383b79294714d01baf3f592c338f76d79aff6ee525c21ce4fc91a12d509385
  accessed_at: '2026-12-17T10:24:57.412299Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:37206687
  locator: Table 3, mineral soil, Fungal to bacterial ratio row and footnote
  summary: The fungal-to-bacterial PLFA ratio averaged 0.31 ± 0.01 in burned stands
    and 0.34 ± 0.04 in unburned stands (mean ± SE). The field comparison did not detect
    a difference in the ratio (P = 0.285).
  snapshot_sha256: bc383b79294714d01baf3f592c338f76d79aff6ee525c21ce4fc91a12d509385
  accessed_at: '2026-12-17T10:24:57.412299Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/vastmanland-boreal-mineral-soil-fire/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/vastmanland-boreal-mineral-soil-fire/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/vastmanland-boreal-mineral-soil-fire/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Postfire stand comparison of mineral-soil microbial lipid markers
  outcome: supported
  summary: In September 2016, two years after the Västmanland wildfire, investigators
    sampled the upper 5 cm of mineral soil separately from the overlying organic horizon.
    They collected one mineral-soil composite per stand from available material at
    25 grid positions in each of 25 burned and seven nearby unburned stands. Bedrock
    or boulders prevented recovery of mineral soil at some positions. In the burned
    and unburned stands, respectively, the mean concentration of the fungal phospholipid
    fatty acid (PLFA) marker was 22.8 ± 1.8 and 34.3 ± 5.3 nmol per g dry mineral
    soil (mean ± SE, stand comparison P = 0.023). The authors used this lipid as an
    indicator of fungal biomass. The mean summed concentration of the bacterial PLFA
    markers was 74.1 ± 5.4 nmol per g dry mineral soil in burned stands and 102 ±
    10 in unburned stands (mean ± SE, P = 0.020). The sum represents the selected
    bacterial lipids detected in each soil composite. The fungal-to-bacterial PLFA
    ratio averaged 0.31 ± 0.01 in burned stands and 0.34 ± 0.04 in unburned stands
    (mean ± SE). The field comparison did not detect a difference in the ratio (P
    = 0.285).
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: vastmanland-boreal-mineral-soil-fire
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mineral-soil overlay lacks the measured microbial-lipid response after
    a boreal wildfire
  description: Burned stands had lower concentrations of fungal and bacterial phospholipid
    fatty acids in the upper 5 cm of mineral soil than nearby unburned stands. The
    fungal-to-bacterial marker ratio showed no statistically detectable difference.
    The comparison covers stands sampled after one wildfire.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the mineral-soil fungal and bacterial lipid-marker concentrations
    and their ratio from the Västmanland burned and unburned stands.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three mineral-soil rows, dry-mass units, stand-level SE and independent
    statistical comparisons.
  - Preserve the organic-horizon boundary, the nonrandom fire comparison, the reused
    original data distinction and the two existing graphs.
  - Regenerate native soil and validate the committed evidence and five tracked paths.
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
limitations:
- One unplanned wildfire affected the burned stands. Reference stands were selected
  within 500 m of the fire perimeter with similar soil parent material, prefire stand
  age, management history and elevation. Burn history was not randomly assigned and
  the authors had no paired prefire microbial measurement for these stands.
- Each stand supplied a separate bulk mineral-soil composite at one postfire visit.
  Grid cores are within-stand subsamples. The organic horizon was separated during
  collection and its much larger concentration contrasts are outside the graph.
- The lipid concentrations are biomass proxies. They do not independently measure
  microbial cell number, community-wide respiration, recovery rate or a specific pathway.
  The fungal-to-bacterial result describes the statistical comparison, without an
  equivalence test.
- The ergosterol measurements in Table 3 were credited by footnote to Pérez-Izquierdo
  et al. (2021), and sequencing in the organic horizon also came from earlier work.
  Both are excluded from the new measurements. The mineral-soil PLFA contrasts come
  from the 2023 field study.
- The E-horizon nutrient and respiration experiment and the Karkkila BC-horizon field
  chemistry retain their own material and sampling conditions. The previously resolved
  parent and citation findings retain their native status.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T215305Z-karkkila-boreal-mineral-soil
  relationship: The Karkkila review added BC-horizon field chemistry. The earlier
    E-horizon experiment tested nutrient history and laboratory respiration. Both
    graphs and the resolved source findings are retained.
```
