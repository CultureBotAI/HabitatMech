# Distance from the irrigation inlet and seasonal changes in paddy topsoil arsenic near Sreenagar

- Review: 20261218T035353Z-sreenagar-paddy-soil-arsenic-field-cycle
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:52:23.250467Z
- Finished UTC: 2026-12-18T03:53:53.289856Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In Field I, topsoil arsenic was higher near the irrigation inlet than on the far side. At near-inlet points it rose during the irrigated season and fell toward its previous concentration after monsoon flooding.

## Scope And Provenance

The graph concerns total arsenic in solid 0–10 cm paddy soil in Field I over one annual cycle. The full survey range of 11–35 mg/kg dry soil spans multiple topsoil observations. Field G had separate, finer depth profiles, including 149 mg/kg in its uppermost centimetre in May.

Selection: The frozen GOLD leaf identifies contaminated paddy field soil. Its source count is zero. Dittmar et al. independently sampled arsenic-affected paddy soil in Munshiganj, Bangladesh. All three older Chinese soil studies remain separate.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dca9c8c74c2a04dbfd57757410f3ecd1231b435d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8dbd5ff857 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml | generated | contaminated paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |

## Scientific And Domain Assessments

### Observed spatial and seasonal variation in total paddy topsoil arsenic

evidence: supported. Targets: habitatmech:GOLD.8dbd5ff857.

In December 2004 the authors surveyed 12 fields. Within Field I they used a finer grid with extra near-inlet points, then revisited this field after the rice harvest and after the monsoon. Supplementary Figure S5 reports 38 positions in December 2004, 38 in May 2005 and 35 in December 2005. These are spatial samples in one field. In December 2004, two individually labelled 0–10 cm samples near the inlet and at the far end of the transect contained 23.0 and 13.3 mg As/kg dry soil, respectively. The adjacent far corner, off the transect, contained 11.3 mg/kg. These are point measurements in the field map (Dittmar thesis, Chapter 2, Figure 2.3). At the nearest sampled transect position, about 7 m from the inlet, total arsenic was approximately 23 mg/kg dry soil before irrigation (December 2004), 29 mg/kg after harvest (May 2005), and 23–24 mg/kg after the monsoon (December 2005). These values are read from the solid symbols for total arsenic in Dittmar thesis Figure 2.4A. The nearer positions generally had the largest seasonal changes. The three field surveys bracketed one dry-season irrigation and wet-season flooding cycle. One well supplied 18 paddies in this area. Water management, flooding, crop stage and sampling date varied together. There was no assigned irrigation treatment or concurrent unirrigated Field I.

## Findings

### F1: The contaminated paddy soil record lacks field evidence for an arsenic gradient during an irrigation and monsoon cycle

minor / open / confirmed; issue key: sreenagar-paddy-soil-arsenic-field-cycle.

In Field I, topsoil arsenic was higher near the irrigation inlet than on the far side. At near-inlet points it rose during the irrigated season and fell toward its previous concentration after monsoon flooding.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Field I inlet-distance and three-date observations with separate total soil arsenic concentrations.

- Verify map labels, total-arsenic markers, dry-soil units and the three position counts.
- Retain the zero-count GOLD attestation, the three prior graphs and their history.
- Validate the native overlay and exact regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml; source_attestations and 3 prior studies | supports | The frozen GOLD leaf identifies contaminated paddy field soil. Its source count is zero. Dittmar et al. independently sampled arsenic-affected paddy soil in Munshiganj, Bangladesh. All three older Chinese soil studies remain separate. |
| E2 | DOI:10.3929/ethz-a-006114084; Dittmar, Seasonal arsenic cycling in irrigated paddy soils in Bangladesh and arsenic uptake by rice, chapter 2 (published as DOI 10.1021/es0702972), §2.3 and Figs. 2.3, 2.4A, pp. 24, 27–28 | supports | Field I was a 2,778 m² irrigated rice field near Sreenagar. The authors sampled its 0–10 cm topsoil, dried the soil and measured total arsenic by X-ray fluorescence. This soil measurement has units of mg As/kg dry soil. In December 2004, two individually labelled 0–10 cm samples near the inlet and at the far end of the transect contained 23.0 and 13.3 mg As/kg dry soil, respectively. The adjacent far corner, off the transect, contained 11.3 mg/kg. These are point measurements in the field map (Dittmar thesis, Chapter 2, Figure 2.3). At the nearest sampled transect position, about 7 m from the inlet, total arsenic was approximately 23 mg/kg dry soil before irrigation (December 2004), 29 mg/kg after harvest (May 2005), and 23–24 mg/kg after the monsoon (December 2005). These values are read from the solid symbols for total arsenic in Dittmar thesis Figure 2.4A. The nearer positions generally had the largest seasonal changes. |
| E3 | DOI:10.1021/es0702972.s001; Original supplementary information, sections 1.3 and 3.3, Figure S5, pp. S2–S3 and S7–S8. | supports | In December 2004 the authors surveyed 12 fields. Within Field I they used a finer grid with extra near-inlet points, then revisited this field after the rice harvest and after the monsoon. Supplementary Figure S5 reports 38 positions in December 2004, 38 in May 2005 and 35 in December 2005. These are spatial samples in one field. |
| E4 | reviews/structured/20261216T031602Z-xiangtan-paddy-soil-liming/review.yaml; F1, Xiangtan field liming in the Hunan paddy rhizosphere | supports | The frozen GOLD leaf identifies contaminated paddy field soil. Its source count is zero. Dittmar et al. independently sampled arsenic-affected paddy soil in Munshiganj, Bangladesh. All three older Chinese soil studies remain separate. |

## Limits And Additional Notes

- These spatial and seasonal associations do not quantify arsenic loading, export, a chemical reduction rate, or a multi-year accumulation trend. The groundwater concentration of 397 ± 7 µg As/L belongs to a separate material. Each soil point is a location in one field. Oxalate-extractable and total arsenic are separate analytical endpoints.
- The three field surveys bracketed one dry-season irrigation and wet-season flooding cycle. One well supplied 18 paddies in this area. Water management, flooding, crop stage and sampling date varied together. There was no assigned irrigation treatment or concurrent unirrigated Field I.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T035353Z-sreenagar-paddy-soil-arsenic-field-cycle
kind: record
repository: CultureBotAI/HabitatMech
title: Distance from the irrigation inlet and seasonal changes in paddy topsoil arsenic
  near Sreenagar
started_at: '2026-12-18T03:52:23.250467Z'
finished_at: '2026-12-18T03:53:53.289856Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the author’s reproduced article and publisher-deposited
    supporting information. An independent reader checked sampling and study boundaries.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In Field I, topsoil arsenic was higher near the irrigation inlet than on
  the far side. At near-inlet points it rose during the irrigated season and fell
  toward its previous concentration after monsoon flooding.
source:
  git_revision: dca9c8c74c2a04dbfd57757410f3ecd1231b435d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
    sha256: 9f9809c0f56f3d48b3df8ed174b3b01647bc6861b0db89f6feb8eec0ed13c8bd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T031602Z-xiangtan-paddy-soil-liming/review.yaml
    sha256: bd83dd39a099035d57c759e330826b44901da8736479f292b63d158894dbb6ac
    role: context
targets:
- target_id: habitatmech:GOLD.8dbd5ff857
  label: contaminated paddy field soil
  path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: The graph concerns total arsenic in solid 0–10 cm paddy soil in Field
    I over one annual cycle. The full survey range of 11–35 mg/kg dry soil spans multiple
    topsoil observations. Field G had separate, finer depth profiles, including 149
    mg/kg in its uppermost centimetre in May.
  selection: The frozen GOLD leaf identifies contaminated paddy field soil. Its source
    count is zero. Dittmar et al. independently sampled arsenic-affected paddy soil
    in Munshiganj, Bangladesh. All three older Chinese soil studies remain separate.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8dbd5ff857
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  locator: source_attestations and 3 prior studies
  summary: The frozen GOLD leaf identifies contaminated paddy field soil. Its source
    count is zero. Dittmar et al. independently sampled arsenic-affected paddy soil
    in Munshiganj, Bangladesh. All three older Chinese soil studies remain separate.
  snapshot_sha256: 9f9809c0f56f3d48b3df8ed174b3b01647bc6861b0db89f6feb8eec0ed13c8bd
  accessed_at: '2026-12-18T03:53:53.289856Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3929/ethz-a-006114084
  locator: Dittmar, Seasonal arsenic cycling in irrigated paddy soils in Bangladesh
    and arsenic uptake by rice, chapter 2 (published as DOI 10.1021/es0702972), §2.3
    and Figs. 2.3, 2.4A, pp. 24, 27–28
  summary: Field I was a 2,778 m² irrigated rice field near Sreenagar. The authors
    sampled its 0–10 cm topsoil, dried the soil and measured total arsenic by X-ray
    fluorescence. This soil measurement has units of mg As/kg dry soil. In December
    2004, two individually labelled 0–10 cm samples near the inlet and at the far
    end of the transect contained 23.0 and 13.3 mg As/kg dry soil, respectively. The
    adjacent far corner, off the transect, contained 11.3 mg/kg. These are point measurements
    in the field map (Dittmar thesis, Chapter 2, Figure 2.3). At the nearest sampled
    transect position, about 7 m from the inlet, total arsenic was approximately 23
    mg/kg dry soil before irrigation (December 2004), 29 mg/kg after harvest (May
    2005), and 23–24 mg/kg after the monsoon (December 2005). These values are read
    from the solid symbols for total arsenic in Dittmar thesis Figure 2.4A. The nearer
    positions generally had the largest seasonal changes.
  snapshot_sha256: f496c1ad6fb8455b03ac9592b9914fe539563ca26bfa63737591fde2bdee1560
  accessed_at: '2026-12-18T03:53:53.289856Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1021/es0702972.s001
  locator: Original supplementary information, sections 1.3 and 3.3, Figure S5, pp.
    S2–S3 and S7–S8.
  summary: In December 2004 the authors surveyed 12 fields. Within Field I they used
    a finer grid with extra near-inlet points, then revisited this field after the
    rice harvest and after the monsoon. Supplementary Figure S5 reports 38 positions
    in December 2004, 38 in May 2005 and 35 in December 2005. These are spatial samples
    in one field.
  snapshot_sha256: 84560963c5b2e397c66e071ec1200ed47de02ebaac0883db7332f4137bf0e665
  accessed_at: '2026-12-18T03:53:53.289856Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261216T031602Z-xiangtan-paddy-soil-liming/review.yaml
  locator: F1, Xiangtan field liming in the Hunan paddy rhizosphere
  summary: The frozen GOLD leaf identifies contaminated paddy field soil. Its source
    count is zero. Dittmar et al. independently sampled arsenic-affected paddy soil
    in Munshiganj, Bangladesh. All three older Chinese soil studies remain separate.
  snapshot_sha256: bd83dd39a099035d57c759e330826b44901da8736479f292b63d158894dbb6ac
  accessed_at: '2026-12-18T03:53:53.289856Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sreenagar-paddy-soil-arsenic-field-cycle/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sreenagar-paddy-soil-arsenic-field-cycle/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sreenagar-paddy-soil-arsenic-field-cycle/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Observed spatial and seasonal variation in total paddy topsoil arsenic
  outcome: supported
  summary: In December 2004 the authors surveyed 12 fields. Within Field I they used
    a finer grid with extra near-inlet points, then revisited this field after the
    rice harvest and after the monsoon. Supplementary Figure S5 reports 38 positions
    in December 2004, 38 in May 2005 and 35 in December 2005. These are spatial samples
    in one field. In December 2004, two individually labelled 0–10 cm samples near
    the inlet and at the far end of the transect contained 23.0 and 13.3 mg As/kg
    dry soil, respectively. The adjacent far corner, off the transect, contained 11.3
    mg/kg. These are point measurements in the field map (Dittmar thesis, Chapter
    2, Figure 2.3). At the nearest sampled transect position, about 7 m from the inlet,
    total arsenic was approximately 23 mg/kg dry soil before irrigation (December
    2004), 29 mg/kg after harvest (May 2005), and 23–24 mg/kg after the monsoon (December
    2005). These values are read from the solid symbols for total arsenic in Dittmar
    thesis Figure 2.4A. The nearer positions generally had the largest seasonal changes.
    The three field surveys bracketed one dry-season irrigation and wet-season flooding
    cycle. One well supplied 18 paddies in this area. Water management, flooding,
    crop stage and sampling date varied together. There was no assigned irrigation
    treatment or concurrent unirrigated Field I.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: sreenagar-paddy-soil-arsenic-field-cycle
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The contaminated paddy soil record lacks field evidence for an arsenic gradient
    during an irrigation and monsoon cycle
  description: In Field I, topsoil arsenic was higher near the irrigation inlet than
    on the far side. At near-inlet points it rose during the irrigated season and
    fell toward its previous concentration after monsoon flooding.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Field I inlet-distance and three-date observations with
    separate total soil arsenic concentrations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify map labels, total-arsenic markers, dry-soil units and the three position
    counts.
  - Retain the zero-count GOLD attestation, the three prior graphs and their history.
  - Validate the native overlay and exact regenerated record.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- These spatial and seasonal associations do not quantify arsenic loading, export,
  a chemical reduction rate, or a multi-year accumulation trend. The groundwater concentration
  of 397 ± 7 µg As/L belongs to a separate material. Each soil point is a location
  in one field. Oxalate-extractable and total arsenic are separate analytical endpoints.
- The three field surveys bracketed one dry-season irrigation and wet-season flooding
  cycle. One well supplied 18 paddies in this area. Water management, flooding, crop
  stage and sampling date varied together. There was no assigned irrigation treatment
  or concurrent unirrigated Field I.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T031602Z-xiangtan-paddy-soil-liming
  relationship: Preserves the independent Xiangtan plot experiment that tested lime
    and rhizosphere cadmium.
```
