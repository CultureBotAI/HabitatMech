# Seasonal nitrogen tracer recovery in Daring Lake bulk tundra soil under ambient and deepened snow

- Review: 20261219T120429Z-daring-lake-field-snow-and-soil-nitrogen-tracer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T12:02:11.633126Z
- Finished UTC: 2026-12-19T12:04:29.529245Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microbial biomass retained measurable ammonium-derived ¹⁵N across two years. Its concentration changed differently across the three field groups over time. Ambient and fenced low-birch soils shared statistical groups at each common harvest. Dissolved label in both groups fell below 0.01 µg/g dry soil by the June harvest.

## Scope And Provenance

Vankoughnett and Grogan sampled the upper 10 cm around birch plants in low Arctic tundra at Daring Lake, Northwest Territories. They separated the organic and mineral layers and removed living fine roots from bulk soil. Table 1 concerns organic-layer bulk soil.

Selection: The reviewed GOLD 5903 path Environmental &gt; Terrestrial &gt; Soil &gt; Tundra &gt; Bulk soil corresponds to the physically sorted bulk soil in the organic layer. The authors separated this material from fine roots and underlying mineral soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c7f84efa5f518402858b86b05de4b19ae69fcdc8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.660a97fe3c | data/habitats/terrestrial/bulk_soil__9c49c281.yaml | generated | tundra bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal nitrogen tracer recovery in Daring Lake bulk tundra soil under ambient and deepened snow

evidence: supported. Targets: habitatmech:GOLD.660a97fe3c.

Vankoughnett and Grogan sampled the upper 10 cm around birch plants in low Arctic tundra at Daring Lake, Northwest Territories. They separated the organic and mineral layers and removed living fine roots from bulk soil. Table 1 concerns organic-layer bulk soil. Five snow fences and five nearby ambient low-birch plots shared a valley. Five additional plots occupied one naturally tall birch patch. Each plot contained three labeled subplots for destructive harvests. Investigators added 50 mg ammonium tracer ¹⁵N per m² on 22–24 August 2006. Soil harvests were on 28 August 2006, 21–24 June 2007 and 9–23 August 2008. Tracer spacing was the same in both low-birch groups. In harvest order, microbial biomass tracer concentrations in ambient low-birch soil were 2.35±0.62, 0.58±0.18 and 0.24±0.01 µg ¹⁵N per g dry soil. Fenced soil gave 1.15±0.42, 0.76±0.21 and 0.37±0.09. The separate tall-birch group gave 0.75±0.22, 0.14±0.10 and 0.27±0.12. Table 1 reports mean±SE across five plots per group. Microbial ¹⁵N was estimated from paired fumigated and unfumigated extracts. Microbial tracer concentration varied by site and year jointly (F₄,₂₄=3.83, P=0.016). Table 1 assigns shared Tukey–Kramer letters to ambient and fenced soils within every harvest. Both June values carry abc and both final values bcd. Snowfenced soil thawed approximately two weeks later, placing the June samples at different times since thaw. The measurements indicate label remaining at harvest. The mean dissolved total tracer in ambient and fenced low-birch plots started at 0.08±0.02 and 0.05±0.01 µg ¹⁵N per g dry organic soil. Both groups gave &lt;0.01 in June 2007 and August 2008. Table 1 reports a year effect across all three groups (F₂,₂₄=79.07, P&lt;0.0001). Results report no difference among sites. Area-based microbial biomass C had no significant site or year difference in Table 1. Ambient low-birch means at the three harvests were 46.04, 42.00 and 36.95 g C/m². Fenced means were 54.43, 50.51 and 45.36 g C/m². The concurrent field study examined the same plots on 17 dates during thaw.

## Findings

### F1: The existing local field graph reports biomass without tracking labeled nitrogen

minor / open / confirmed; issue key: daring-lake-field-snow-and-soil-nitrogen-tracer.

The field isotope comparison resolves how much labeled nitrogen remained in microbial biomass and solution following ammonium addition to the same plots.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field ¹⁵N concentrations in extracted microbial biomass and soil solution, with the area-based biomass C result.

- Preserve four earlier graphs and their original evidence.
- Check three harvests, five plots per group, dry organic soil and censored dissolved values.
- Verify the same-date Tukey groups and the two-week offset in thaw.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__9c49c281.yaml; GOLD 5903 and definition | supports | The reviewed GOLD 5903 path Environmental &gt; Terrestrial &gt; Soil &gt; Tundra &gt; Bulk soil corresponds to the physically sorted bulk soil in the organic layer. The authors separated this material from fine roots and underlying mineral soil. |
| E2 | doi:10.1007/s10533-013-9930-5; Methods pp. 293–297; Table 1 p. 298; Discussion p. 302 | supports | Vankoughnett and Grogan sampled the upper 10 cm around birch plants in low Arctic tundra at Daring Lake, Northwest Territories. They separated the organic and mineral layers and removed living fine roots from bulk soil. Table 1 concerns organic-layer bulk soil. Five snow fences and five nearby ambient low-birch plots shared a valley. Five additional plots occupied one naturally tall birch patch. Each plot contained three labeled subplots for destructive harvests. Investigators added 50 mg ammonium tracer ¹⁵N per m² on 22–24 August 2006. Soil harvests were on 28 August 2006, 21–24 June 2007 and 9–23 August 2008. Tracer spacing was the same in both low-birch groups. |
| E3 | doi:10.1007/s10533-013-9930-5; Table 1 rows MB¹⁵N, DT¹⁵N and MBC; source p. 298 | supports | In harvest order, microbial biomass tracer concentrations in ambient low-birch soil were 2.35±0.62, 0.58±0.18 and 0.24±0.01 µg ¹⁵N per g dry soil. Fenced soil gave 1.15±0.42, 0.76±0.21 and 0.37±0.09. The separate tall-birch group gave 0.75±0.22, 0.14±0.10 and 0.27±0.12. Table 1 reports mean±SE across five plots per group. Microbial ¹⁵N was estimated from paired fumigated and unfumigated extracts. Microbial tracer concentration varied by site and year jointly (F₄,₂₄=3.83, P=0.016). Table 1 assigns shared Tukey–Kramer letters to ambient and fenced soils within every harvest. Both June values carry abc and both final values bcd. Snowfenced soil thawed approximately two weeks later, placing the June samples at different times since thaw. The measurements indicate label remaining at harvest. The mean dissolved total tracer in ambient and fenced low-birch plots started at 0.08±0.02 and 0.05±0.01 µg ¹⁵N per g dry organic soil. Both groups gave &lt;0.01 in June 2007 and August 2008. Table 1 reports a year effect across all three groups (F₂,₂₄=79.07, P&lt;0.0001). Results report no difference among sites. Area-based microbial biomass C had no significant site or year difference in Table 1. Ambient low-birch means at the three harvests were 46.04, 42.00 and 36.95 g C/m². Fenced means were 54.43, 50.51 and 45.36 g C/m². The concurrent field study examined the same plots on 17 dates during thaw. |
| E4 | reviews/structured/20261219T113336Z-daring-lake-bulk-tundra-soil-and-experimental-snow/review.yaml; Buckeridge and Grogan, same site and field plots, different biomass measurements | supports | The concurrent biomass study measured unlabeled C, N and P in the same low-birch plots. |

## Limits And Additional Notes

- The five plots in each group are from one low Arctic valley. Tall birch was a natural field comparator and used a different tracer spacing. The two low-birch groups are the allocated snow comparison.
- Different corners of the same subplots supplied the first two harvests. Each calendar visit represents a different time since thaw behind the fences and in ambient plots in June.
- Three harvests cannot resolve transfer rates, the destination of tracer lost from the microbial pool or the partitioning of isotope between visits. The reported low dissolved values remain censored.
- The new isotope measurements and the earlier Buckeridge and Grogan biomass time series share plots and a spring season. Figure 2 combines organic and upper mineral soil at the final harvest, with a different area denominator.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T120429Z-daring-lake-field-snow-and-soil-nitrogen-tracer
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal nitrogen tracer recovery in Daring Lake bulk tundra soil under ambient
  and deepened snow
started_at: '2026-12-19T12:02:11.633126Z'
finished_at: '2026-12-19T12:04:29.529245Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original Table 1 and matched its tests, units and contributing
    plots to the Methods and Discussion and an independent reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microbial biomass retained measurable ammonium-derived ¹⁵N across two years.
  Its concentration changed differently across the three field groups over time. Ambient
  and fenced low-birch soils shared statistical groups at each common harvest. Dissolved
  label in both groups fell below 0.01 µg/g dry soil by the June harvest.
source:
  git_revision: c7f84efa5f518402858b86b05de4b19ae69fcdc8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
    sha256: e27335aaae754a7173364f58b00301876ccfb878e10486fcfabee311b4fda004
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T113336Z-daring-lake-bulk-tundra-soil-and-experimental-snow/review.yaml
    sha256: 4fdaa372fef34dba12d0863a45041e95e04665568a5e7ef3a3bf6c63dd32d785
    role: context
targets:
- target_id: habitatmech:GOLD.660a97fe3c
  label: tundra bulk soil
  path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
scope:
  description: Vankoughnett and Grogan sampled the upper 10 cm around birch plants
    in low Arctic tundra at Daring Lake, Northwest Territories. They separated the
    organic and mineral layers and removed living fine roots from bulk soil. Table
    1 concerns organic-layer bulk soil.
  selection: The reviewed GOLD 5903 path Environmental > Terrestrial > Soil > Tundra
    > Bulk soil corresponds to the physically sorted bulk soil in the organic layer.
    The authors separated this material from fine roots and underlying mineral soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.660a97fe3c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  locator: GOLD 5903 and definition
  summary: The reviewed GOLD 5903 path Environmental > Terrestrial > Soil > Tundra
    > Bulk soil corresponds to the physically sorted bulk soil in the organic layer.
    The authors separated this material from fine roots and underlying mineral soil.
  snapshot_sha256: e27335aaae754a7173364f58b00301876ccfb878e10486fcfabee311b4fda004
  accessed_at: '2026-12-19T12:04:29.529245Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1007/s10533-013-9930-5
  locator: Methods pp. 293–297; Table 1 p. 298; Discussion p. 302
  summary: Vankoughnett and Grogan sampled the upper 10 cm around birch plants in
    low Arctic tundra at Daring Lake, Northwest Territories. They separated the organic
    and mineral layers and removed living fine roots from bulk soil. Table 1 concerns
    organic-layer bulk soil. Five snow fences and five nearby ambient low-birch plots
    shared a valley. Five additional plots occupied one naturally tall birch patch.
    Each plot contained three labeled subplots for destructive harvests. Investigators
    added 50 mg ammonium tracer ¹⁵N per m² on 22–24 August 2006. Soil harvests were
    on 28 August 2006, 21–24 June 2007 and 9–23 August 2008. Tracer spacing was the
    same in both low-birch groups.
  snapshot_sha256: 749a1b684aa40ffc770f1286670824927e8199f41ff586d2b97ddd6e50805b8b
  accessed_at: '2026-12-19T12:04:29.529245Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1007/s10533-013-9930-5
  locator: Table 1 rows MB¹⁵N, DT¹⁵N and MBC; source p. 298
  summary: In harvest order, microbial biomass tracer concentrations in ambient low-birch
    soil were 2.35±0.62, 0.58±0.18 and 0.24±0.01 µg ¹⁵N per g dry soil. Fenced soil
    gave 1.15±0.42, 0.76±0.21 and 0.37±0.09. The separate tall-birch group gave 0.75±0.22,
    0.14±0.10 and 0.27±0.12. Table 1 reports mean±SE across five plots per group.
    Microbial ¹⁵N was estimated from paired fumigated and unfumigated extracts. Microbial
    tracer concentration varied by site and year jointly (F₄,₂₄=3.83, P=0.016). Table
    1 assigns shared Tukey–Kramer letters to ambient and fenced soils within every
    harvest. Both June values carry abc and both final values bcd. Snowfenced soil
    thawed approximately two weeks later, placing the June samples at different times
    since thaw. The measurements indicate label remaining at harvest. The mean dissolved
    total tracer in ambient and fenced low-birch plots started at 0.08±0.02 and 0.05±0.01
    µg ¹⁵N per g dry organic soil. Both groups gave <0.01 in June 2007 and August
    2008. Table 1 reports a year effect across all three groups (F₂,₂₄=79.07, P<0.0001).
    Results report no difference among sites. Area-based microbial biomass C had no
    significant site or year difference in Table 1. Ambient low-birch means at the
    three harvests were 46.04, 42.00 and 36.95 g C/m². Fenced means were 54.43, 50.51
    and 45.36 g C/m². The concurrent field study examined the same plots on 17 dates
    during thaw.
  snapshot_sha256: b4fcf19b874e2375848a2b449ba996c4ba32813d136581bbbb5280765bf109de
  accessed_at: '2026-12-19T12:04:29.529245Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261219T113336Z-daring-lake-bulk-tundra-soil-and-experimental-snow/review.yaml
  locator: Buckeridge and Grogan, same site and field plots, different biomass measurements
  summary: The concurrent biomass study measured unlabeled C, N and P in the same
    low-birch plots.
  snapshot_sha256: 4fdaa372fef34dba12d0863a45041e95e04665568a5e7ef3a3bf6c63dd32d785
  accessed_at: '2026-12-19T12:04:29.529245Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/daring-lake-field-snow-and-soil-nitrogen-tracer/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/daring-lake-field-snow-and-soil-nitrogen-tracer/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/daring-lake-field-snow-and-soil-nitrogen-tracer/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal nitrogen tracer recovery in Daring Lake bulk tundra soil under ambient
    and deepened snow
  outcome: supported
  summary: Vankoughnett and Grogan sampled the upper 10 cm around birch plants in
    low Arctic tundra at Daring Lake, Northwest Territories. They separated the organic
    and mineral layers and removed living fine roots from bulk soil. Table 1 concerns
    organic-layer bulk soil. Five snow fences and five nearby ambient low-birch plots
    shared a valley. Five additional plots occupied one naturally tall birch patch.
    Each plot contained three labeled subplots for destructive harvests. Investigators
    added 50 mg ammonium tracer ¹⁵N per m² on 22–24 August 2006. Soil harvests were
    on 28 August 2006, 21–24 June 2007 and 9–23 August 2008. Tracer spacing was the
    same in both low-birch groups. In harvest order, microbial biomass tracer concentrations
    in ambient low-birch soil were 2.35±0.62, 0.58±0.18 and 0.24±0.01 µg ¹⁵N per g
    dry soil. Fenced soil gave 1.15±0.42, 0.76±0.21 and 0.37±0.09. The separate tall-birch
    group gave 0.75±0.22, 0.14±0.10 and 0.27±0.12. Table 1 reports mean±SE across
    five plots per group. Microbial ¹⁵N was estimated from paired fumigated and unfumigated
    extracts. Microbial tracer concentration varied by site and year jointly (F₄,₂₄=3.83,
    P=0.016). Table 1 assigns shared Tukey–Kramer letters to ambient and fenced soils
    within every harvest. Both June values carry abc and both final values bcd. Snowfenced
    soil thawed approximately two weeks later, placing the June samples at different
    times since thaw. The measurements indicate label remaining at harvest. The mean
    dissolved total tracer in ambient and fenced low-birch plots started at 0.08±0.02
    and 0.05±0.01 µg ¹⁵N per g dry organic soil. Both groups gave <0.01 in June 2007
    and August 2008. Table 1 reports a year effect across all three groups (F₂,₂₄=79.07,
    P<0.0001). Results report no difference among sites. Area-based microbial biomass
    C had no significant site or year difference in Table 1. Ambient low-birch means
    at the three harvests were 46.04, 42.00 and 36.95 g C/m². Fenced means were 54.43,
    50.51 and 45.36 g C/m². The concurrent field study examined the same plots on
    17 dates during thaw.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: daring-lake-field-snow-and-soil-nitrogen-tracer
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing local field graph reports biomass without tracking labeled nitrogen
  description: The field isotope comparison resolves how much labeled nitrogen remained
    in microbial biomass and solution following ammonium addition to the same plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field ¹⁵N concentrations in extracted microbial biomass
    and soil solution, with the area-based biomass C result.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve four earlier graphs and their original evidence.
  - Check three harvests, five plots per group, dry organic soil and censored dissolved
    values.
  - Verify the same-date Tukey groups and the two-week offset in thaw.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
limitations:
- The five plots in each group are from one low Arctic valley. Tall birch was a natural
  field comparator and used a different tracer spacing. The two low-birch groups are
  the allocated snow comparison.
- Different corners of the same subplots supplied the first two harvests. Each calendar
  visit represents a different time since thaw behind the fences and in ambient plots
  in June.
- Three harvests cannot resolve transfer rates, the destination of tracer lost from
  the microbial pool or the partitioning of isotope between visits. The reported low
  dissolved values remain censored.
- The new isotope measurements and the earlier Buckeridge and Grogan biomass time
  series share plots and a spring season. Figure 2 combines organic and upper mineral
  soil at the final harvest, with a different area denominator.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T113336Z-daring-lake-bulk-tundra-soil-and-experimental-snow
  relationship: The concurrent biomass study measured unlabeled C, N and P in the
    same low-birch plots.
```
