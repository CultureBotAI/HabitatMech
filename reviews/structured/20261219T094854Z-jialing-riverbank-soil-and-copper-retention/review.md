# Pomace amendment and copper transport in Jialing basin riverbank soils

- Review: 20261219T094854Z-jialing-riverbank-soil-and-copper-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T09:47:23.176717Z
- Finished UTC: 2026-12-19T09:48:54.184308Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Columns containing lemon pomace took longer than unamended soil to reach the reported outlet copper endpoint at all eight sites. Columns containing modified pomace took longest and had the lowest volumetric flow rates. Depth-resolved copper extractions also varied with amendment.

## Scope And Provenance

Riverbank surface soil from the Jialing basin and repacked portions of the same field material.

Selection: The native source identifies riverside soil. Eight independently named bank-soil composites from the Jialing, Fu and Qu rivers match that physical setting. The experiments used repacked portions of those soils. The study does not identify any of its samples as a frozen GOLD specimen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 09162d23c3b2af863a76d789530e8e4966dab239.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |

## Scientific And Domain Assessments

### Pomace amendment and copper transport in Jialing basin riverbank soils

evidence: supported. Targets: habitatmech:GOLD.c520027f8e.

Columns containing lemon pomace took longer than unamended soil to reach the reported outlet copper endpoint at all eight sites. Columns containing modified pomace took longest and had the lowest volumetric flow rates. Depth-resolved copper extractions also varied with amendment. The extraction units and two supplementary accumulation series disagree.

## Findings

### F1: A controlled soil amendment changed the time to the column outlet copper endpoint

minor / open / confirmed; issue key: jialing-riverbank-soil-and-copper-retention.

Columns containing lemon pomace took longer than unamended soil to reach the reported outlet copper endpoint at all eight sites. Columns containing modified pomace took longest and had the lowest volumetric flow rates. Depth-resolved copper extractions also varied with amendment. The extraction units and two supplementary accumulation series disagree.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled copper-transport comparison, retaining field chemistry and the conflicting units and aggregation in the supplements.

- Check each field source and the three independently repeated column conditions.
- Bind the endpoint and volumetric rates to all eight Table 2 soil contrasts.
- Recompute the Hechuan depth fractions and both aggregation results against the deposited files.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riverside.yaml; Native identity and source attestation | supports | The native source identifies riverside soil. Eight independently named bank-soil composites from the Jialing, Fu and Qu rivers match that physical setting. The experiments used repacked portions of those soils. The study does not identify any of its samples as a frozen GOLD specimen. |
| E2 | https://doi.org/10.7717/peerj.11844; Fig. 1, Materials, and Table 1. | supports | The authors combined surface soil from multiple points at each of eight sites within 50 m of riverbanks, sampled at 0–20 cm. Four sites were on the Jialing River, two on the Fu and two on the Qu. At Jialing and Hechuan, respectively, field composites contained 16.32 and 24.74 mg Cu/kg. Their pH values were 7.70 and 6.56 and cation exchange capacities were 204.08 and 100.69 mmol/kg. The site contrasts are observational. |
| E3 | https://doi.org/10.7717/peerj.11844; Experimental design and Table 2 treatment key. | supports | Portions of each field composite supplied three column conditions: original soil, soil with 1% lemon pomace by mass and soil with 1% EDTA-modified pomace by mass. The authors report three column repeats for each of the 24 site-by-treatment combinations. All arms received the copper input. The field soils were mixed and repacked for the comparison. |
| E4 | https://doi.org/10.7717/peerj.11844; Table 2 and Experimental design, outlet copper endpoint. | supports | Time to the reported outlet copper endpoint increased in all eight soils, in the order unamended, pomace and modified pomace. For Jialing the times were 164, 184 and 208 hours. For Hechuan the corresponding times were 68, 96 and 122 hours. The Methods define the endpoint by a specified outlet concentration. The table gives one value for each treatment without dispersion. |
| E5 | https://doi.org/10.7717/peerj.11844; Table 2, column average velocity reported in mL/h. | supports | Average volumetric flow in Jialing soil columns was 12.2, 11.4 and 9.7 mL/h for original soil, pomace and modified pomace, respectively. In Hechuan soil, the rates were 18.9, 16.3 and 14.3 mL/h. All eight soils had this treatment ordering. These rates measure liquid volume per unit time. Copper flux would additionally require concentration. |
| E6 | https://doi.org/10.7717/peerj.11844; Fig. 4D–F and Supplement 4, morphologies sheet, Hechuan rows 17–20, 57–60 and 97–100. | supports | In the Hechuan soil, values for the operational carbonate-associated copper fraction at 0–5 and 15–20 cm were approximately 3.53 and 2.15 in the control, 3.85 and 2.20 with pomace, and 4.42 and 3.27 with modified pomace. Figure 4 labels these values g/kg and Supplement 4 labels them mg/kg. In the control the iron–manganese oxide fraction was 0.90 at the top and 0.91 at the bottom, with lower intervening values. The depth pattern depended on the fraction. |
| E7 | https://doi.org/10.7717/peerj.11844; Fig. 5, Copper accumulation characteristics, Supplements 1 and 4. | supports | For Hechuan, summing the four fractions across four equal-depth sections in Supplement 4 gives 21.70, 26.51 and 33.57 for original soil, pomace and modified pomace. Summing the four entries in Supplement 1 gives 21.70, 33.90 and 62.22 in the same order. Both series place modified pomace highest for this soil. The absolute units conflict between the paper and spreadsheets, and the depth sums do not give a retained mass per column. |
| E8 | https://doi.org/10.7717/peerj.11844/supp-1; Author data, accumulation characteristics, rows 9, 19 and 29. | supports | The four operational extraction columns give a set of treatment sums differing from depth-wise reconstruction. |
| E9 | https://doi.org/10.7717/peerj.11844/supp-4; Author data, vertical distribution, Hechuan rows 17–20, 57–60, 97–100. | supports | The same named site and top and bottom layers can be compared across each soil amendment using the published depth-specific values. |

## Limits And Additional Notes

- Each of the eight field samples combined several points within 50 m of the bank. Three laboratory repeats per treatment measure column variation within a source. No independent replication of each source area or treatment of whole riverbanks was reported.
- Table 2 provides one time and one volumetric rate per site and treatment without variation or a pairwise test. The endpoint was the stated outlet concentration. It is distinct from first detection. Feed and outlet are both described as 500 mg/L, respectively on copper sulfate pentahydrate and copper-ion mass bases. The source does not resolve those bases.
- Figure 4 and the Results use g/kg, while Supplements 1 and 4 label the numerically comparable concentrations mg/kg. The four measured fractions are operational extraction groups. Mineral identity, molecular binding and field transport were not measured.
- The published accumulation range 21.70–45.88 is reproduced by adding unweighted Supplement 4 values for four depths and four fractions. Supplement 1 gives 21.70–101.31 when its four columns are added. Two Supplement 4 site labels, CX and GP, differ from the published list. The numerical depth contrast below uses an unambiguous site. No exact retained mass per column or absolute concentration conversion can be assigned.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T094854Z-jialing-riverbank-soil-and-copper-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Pomace amendment and copper transport in Jialing basin riverbank soils
started_at: '2026-12-19T09:47:23.176717Z'
finished_at: '2026-12-19T09:48:54.184308Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared all 24 treatment values in Table 2, the field rows
    in Table 1, the original Fig. 4 and both deposited spreadsheets with the source
    membership and four earlier graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Columns containing lemon pomace took longer than unamended soil to reach
  the reported outlet copper endpoint at all eight sites. Columns containing modified
  pomace took longest and had the lowest volumetric flow rates. Depth-resolved copper
  extractions also varied with amendment.
source:
  git_revision: 09162d23c3b2af863a76d789530e8e4966dab239
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: 64d38aea726b83c2dd7d541068c7fa3640d3a6badc13d3ffe9630669b97d26ce
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T222931Z-yangtze-riverside-soil-and-channel-sediment-lipids/review.yaml
    sha256: c0336742bd6c2a5255276aad84c85a07ff25809ef008c2e058b4a298aef78b7c
    role: context
targets:
- target_id: habitatmech:GOLD.c520027f8e
  label: riverside soil
  path: data/habitats/terrestrial/riverside.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
scope:
  description: Riverbank surface soil from the Jialing basin and repacked portions
    of the same field material.
  selection: The native source identifies riverside soil. Eight independently named
    bank-soil composites from the Jialing, Fu and Qu rivers match that physical setting.
    The experiments used repacked portions of those soils. The study does not identify
    any of its samples as a frozen GOLD specimen.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c520027f8e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riverside.yaml
  locator: Native identity and source attestation
  summary: The native source identifies riverside soil. Eight independently named
    bank-soil composites from the Jialing, Fu and Qu rivers match that physical setting.
    The experiments used repacked portions of those soils. The study does not identify
    any of its samples as a frozen GOLD specimen.
  snapshot_sha256: 64d38aea726b83c2dd7d541068c7fa3640d3a6badc13d3ffe9630669b97d26ce
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844
  locator: Fig. 1, Materials, and Table 1.
  summary: The authors combined surface soil from multiple points at each of eight
    sites within 50 m of riverbanks, sampled at 0–20 cm. Four sites were on the Jialing
    River, two on the Fu and two on the Qu. At Jialing and Hechuan, respectively,
    field composites contained 16.32 and 24.74 mg Cu/kg. Their pH values were 7.70
    and 6.56 and cation exchange capacities were 204.08 and 100.69 mmol/kg. The site
    contrasts are observational.
  snapshot_sha256: e952a06018bab425937c2843716792f4d53b21ee8e65589e519b93c19aa7e31d
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844
  locator: Experimental design and Table 2 treatment key.
  summary: 'Portions of each field composite supplied three column conditions: original
    soil, soil with 1% lemon pomace by mass and soil with 1% EDTA-modified pomace
    by mass. The authors report three column repeats for each of the 24 site-by-treatment
    combinations. All arms received the copper input. The field soils were mixed and
    repacked for the comparison.'
  snapshot_sha256: e952a06018bab425937c2843716792f4d53b21ee8e65589e519b93c19aa7e31d
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844
  locator: Table 2 and Experimental design, outlet copper endpoint.
  summary: Time to the reported outlet copper endpoint increased in all eight soils,
    in the order unamended, pomace and modified pomace. For Jialing the times were
    164, 184 and 208 hours. For Hechuan the corresponding times were 68, 96 and 122
    hours. The Methods define the endpoint by a specified outlet concentration. The
    table gives one value for each treatment without dispersion.
  snapshot_sha256: e952a06018bab425937c2843716792f4d53b21ee8e65589e519b93c19aa7e31d
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844
  locator: Table 2, column average velocity reported in mL/h.
  summary: Average volumetric flow in Jialing soil columns was 12.2, 11.4 and 9.7
    mL/h for original soil, pomace and modified pomace, respectively. In Hechuan soil,
    the rates were 18.9, 16.3 and 14.3 mL/h. All eight soils had this treatment ordering.
    These rates measure liquid volume per unit time. Copper flux would additionally
    require concentration.
  snapshot_sha256: e952a06018bab425937c2843716792f4d53b21ee8e65589e519b93c19aa7e31d
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844
  locator: Fig. 4D–F and Supplement 4, morphologies sheet, Hechuan rows 17–20, 57–60
    and 97–100.
  summary: In the Hechuan soil, values for the operational carbonate-associated copper
    fraction at 0–5 and 15–20 cm were approximately 3.53 and 2.15 in the control,
    3.85 and 2.20 with pomace, and 4.42 and 3.27 with modified pomace. Figure 4 labels
    these values g/kg and Supplement 4 labels them mg/kg. In the control the iron–manganese
    oxide fraction was 0.90 at the top and 0.91 at the bottom, with lower intervening
    values. The depth pattern depended on the fraction.
  snapshot_sha256: e952a06018bab425937c2843716792f4d53b21ee8e65589e519b93c19aa7e31d
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844
  locator: Fig. 5, Copper accumulation characteristics, Supplements 1 and 4.
  summary: For Hechuan, summing the four fractions across four equal-depth sections
    in Supplement 4 gives 21.70, 26.51 and 33.57 for original soil, pomace and modified
    pomace. Summing the four entries in Supplement 1 gives 21.70, 33.90 and 62.22
    in the same order. Both series place modified pomace highest for this soil. The
    absolute units conflict between the paper and spreadsheets, and the depth sums
    do not give a retained mass per column.
  snapshot_sha256: e952a06018bab425937c2843716792f4d53b21ee8e65589e519b93c19aa7e31d
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844/supp-1
  locator: Author data, accumulation characteristics, rows 9, 19 and 29.
  summary: The four operational extraction columns give a set of treatment sums differing
    from depth-wise reconstruction.
  snapshot_sha256: 87727c58a05d7617dc46c3f04f4c0c3c5aa7a8ab4224218920b8111d4f378ad6
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.11844/supp-4
  locator: Author data, vertical distribution, Hechuan rows 17–20, 57–60, 97–100.
  summary: The same named site and top and bottom layers can be compared across each
    soil amendment using the published depth-specific values.
  snapshot_sha256: 20890890e39648a40cfc417b10dc318c93e30236178c73d7e7d3d348a8f928a5
  accessed_at: '2026-12-19T09:48:54.184308Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riverside.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/jialing-riverbank-soil-and-copper-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/jialing-riverbank-soil-and-copper-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/jialing-riverbank-soil-and-copper-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Pomace amendment and copper transport in Jialing basin riverbank soils
  outcome: supported
  summary: Columns containing lemon pomace took longer than unamended soil to reach
    the reported outlet copper endpoint at all eight sites. Columns containing modified
    pomace took longest and had the lowest volumetric flow rates. Depth-resolved copper
    extractions also varied with amendment. The extraction units and two supplementary
    accumulation series disagree.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
findings:
- finding_id: F1
  issue_key: jialing-riverbank-soil-and-copper-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled soil amendment changed the time to the column outlet copper
    endpoint
  description: Columns containing lemon pomace took longer than unamended soil to
    reach the reported outlet copper endpoint at all eight sites. Columns containing
    modified pomace took longest and had the lowest volumetric flow rates. Depth-resolved
    copper extractions also varied with amendment. The extraction units and two supplementary
    accumulation series disagree.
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
  - E8
  - E9
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled copper-transport comparison, retaining field chemistry
    and the conflicting units and aggregation in the supplements.
  finding_ids:
  - F1
  acceptance_checks:
  - Check each field source and the three independently repeated column conditions.
  - Bind the endpoint and volumetric rates to all eight Table 2 soil contrasts.
  - Recompute the Hechuan depth fractions and both aggregation results against the
    deposited files.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
limitations:
- Each of the eight field samples combined several points within 50 m of the bank.
  Three laboratory repeats per treatment measure column variation within a source.
  No independent replication of each source area or treatment of whole riverbanks
  was reported.
- Table 2 provides one time and one volumetric rate per site and treatment without
  variation or a pairwise test. The endpoint was the stated outlet concentration.
  It is distinct from first detection. Feed and outlet are both described as 500 mg/L,
  respectively on copper sulfate pentahydrate and copper-ion mass bases. The source
  does not resolve those bases.
- Figure 4 and the Results use g/kg, while Supplements 1 and 4 label the numerically
  comparable concentrations mg/kg. The four measured fractions are operational extraction
  groups. Mineral identity, molecular binding and field transport were not measured.
- The published accumulation range 21.70–45.88 is reproduced by adding unweighted
  Supplement 4 values for four depths and four fractions. Supplement 1 gives 21.70–101.31
  when its four columns are added. Two Supplement 4 site labels, CX and GP, differ
  from the published list. The numerical depth contrast below uses an unambiguous
  site. No exact retained mass per column or absolute concentration conversion can
  be assigned.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T222931Z-yangtze-riverside-soil-and-channel-sediment-lipids
  relationship: follows_up
```
