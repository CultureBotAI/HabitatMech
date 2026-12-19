# Review a randomized vegetation manipulation on nonsorted circles in Alaskan tundra soil

- Review: 20261219T004601Z-sagwon-tundra-soil-frost-heave-under-vegetation-treatments
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:44:27.008442Z
- Finished UTC: 2026-12-19T00:46:01.900482Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Moss-covered circles had shallower seasonal thaw and less upward ground displacement than controls. Vegetation removal increased both measures. Sedge-transplant and control plots shared a significance group for both.

## Scope And Provenance

Effects of vegetation removal and transplantation on the thermal state, thaw depth and frost heave of tundra soil at Sagwon Hills, Alaska.

Selection: The authors identify the study site as moist nonacidic Alaskan tundra and describe the manipulated soil plots and circle-level replication.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000180 | data/habitats/terrestrial/tundra_biome.yaml | generated | tundra biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000180 | The native validation passed. |
| overlay | passed | True | ENVO:01000180 | The native validation passed. |
| strict | passed | True | ENVO:01000180 | The native validation passed. |

## Scientific And Domain Assessments

### Active-layer thaw, frost heave and near-surface temperature in experimentally altered tundra

evidence: supported. Targets: ENVO:01000180.

Kade and Walker, Table 1, final experimental year (2004/05). Mean active-layer thaw depth in early September was 82.4 ± 0.5 cm after vegetation removal, 77.0 ± 0.1 cm under sedge transplants, 66.0 ± 0.6 cm under moss and 77.6 ± 0.6 cm in controls (mean ± SE, seven circles per treatment). Tukey groups were a, b, c and b respectively at α = 0.05. The authors measured depth with a probe. The mean moss–control difference from the table is −11.6 cm (−14.9%); the abstract gives a decrease of 10.3 cm and the same percentage. Kade and Walker, Methods and Table 1, final experimental year (2004/05). Frost heave was calculated from the change in ground-surface position relative to the plot marker between summer and mid-April winter readings. Mean heave was 15.9 ± 0.5 cm after vegetation removal, 13.3 ± 0.4 cm under sedge transplants, 6.0 ± 0.4 cm under moss and 12.6 ± 0.6 cm in controls (mean ± SE, seven circles per treatment). The corresponding Tukey groups were a, b, c and b at α = 0.05. The moss treatment reduced mean heave by 6.6 cm relative to controls.

## Findings

### F1: The record omits a field manipulation of vegetation and soil freeze–thaw in tundra.

minor / open / confirmed; issue key: sagwon-tundra-soil-frost-heave-under-vegetation-treatments.

One randomized field trial measured seasonal soil thermal and physical responses to a change in vegetation cover; the prior two graphs address different mechanisms.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Sagwon cover manipulation and measured soil responses to the tundra biome record.

- Preserve the two prior graph studies and the native record identity.
- Bind observed thaw depth, derived heave, and soil temperature to separate endpoints.
- Retain the moss thaw difference discrepancy and unit of replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:01000180; Tundra record and two existing study graphs | supports | The tundra record includes independent permafrost and warming studies. The field trial adds a measured soil freeze–thaw response at Sagwon Hills. |
| E2 | DOI:10.1657/1523-0430(06-029)[KADE]2.0.CO;2; Kade and Walker (2008), printed p. 99, Table 1, final-year environmental measures | supports | Kade and Walker, Table 1, final experimental year (2004/05). Mean active-layer thaw depth in early September was 82.4 ± 0.5 cm after vegetation removal, 77.0 ± 0.1 cm under sedge transplants, 66.0 ± 0.6 cm under moss and 77.6 ± 0.6 cm in controls (mean ± SE, seven circles per treatment). Tukey groups were a, b, c and b respectively at α = 0.05. The authors measured depth with a probe. The mean moss–control difference from the table is −11.6 cm (−14.9%); the abstract gives a decrease of 10.3 cm and the same percentage. Kade and Walker, Methods and Table 1, final experimental year (2004/05). Frost heave was calculated from the change in ground-surface position relative to the plot marker between summer and mid-April winter readings. Mean heave was 15.9 ± 0.5 cm after vegetation removal, 13.3 ± 0.4 cm under sedge transplants, 6.0 ± 0.4 cm under moss and 12.6 ± 0.6 cm in controls (mean ± SE, seven circles per treatment). The corresponding Tukey groups were a, b, c and b at α = 0.05. The moss treatment reduced mean heave by 6.6 cm relative to controls. |
| E3 | DOI:10.1657/1523-0430(06-029)[KADE]2.0.CO;2; Printed pp. 97–100, field allocation, physical measurements, Results and abstract | supports | Kade and Walker, Methods and Figure 3. In July 2002, the authors randomly assigned 28 nonsorted circles in about 400 m² of one moist nonacidic tundra site to four groups of seven. A 0.5 m² plot at the center of each circle received vegetation removal alone, removal followed by sedge transplantation, removal followed by moss transplantation, or remained under its natural vegetation. Soil measurements were repeated on these circles through 2005. The circles provide replication within this site. Kade and Walker, Table 1 and Figure 4. Hourly sensors at 1 cm depth recorded soil temperature from September 2002 through August 2005. In the last experimental year, mean summer temperatures were 8.2 ± 0.3, 7.9 ± 0.1, 3.9 ± 0.3 and 6.7 ± 0.4 °C in removal, sedge, moss and control plots, respectively (SE, seven circles per treatment). Summer Tukey groups were a, ab, c and b at α = 0.05. Mean annual temperatures were −6.5 ± 0.2, −6.2 ± 0.1, −6.7 ± 0.2 and −6.6 ± 0.2 °C in the same order; all shared group a. |

## Limits And Additional Notes

- One site supplied all 28 circles. The original abstract and Table 1 differ on the absolute moss effect on thaw depth. Ice-lens growth and subsurface lateral flow are interpretations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T004601Z-sagwon-tundra-soil-frost-heave-under-vegetation-treatments
kind: record
repository: CultureBotAI/HabitatMech
title: Review a randomized vegetation manipulation on nonsorted circles in Alaskan
  tundra soil
started_at: '2026-12-19T00:44:27.008442Z'
finished_at: '2026-12-19T00:46:01.900482Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original Methods, last-year numerical means, SEs
    and Tukey letters against the abstract, and independently compared the soil measurements
    with a second reading of the same original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Moss-covered circles had shallower seasonal thaw and less upward ground displacement
  than controls. Vegetation removal increased both measures. Sedge-transplant and
  control plots shared a significance group for both.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tundra_biome.yaml
    sha256: 6d7dee2d9b2856fe8e77dfc5b5043a19d104edf3c821ecd8de3ef5cc06727e3a
    role: target
  - path: reviews/structured/20261212T121624Z-tundra-pair-current-applied-followup/review.yaml
    sha256: eef4977a10af8b4d709dd12c1cc60d41a2fde86ee9b0ce654ae7c3f9fe9044e0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01000180
  label: tundra biome
  path: data/habitats/terrestrial/tundra_biome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: Authoritative study graph
scope:
  description: Effects of vegetation removal and transplantation on the thermal state,
    thaw depth and frost heave of tundra soil at Sagwon Hills, Alaska.
  selection: The authors identify the study site as moist nonacidic Alaskan tundra
    and describe the manipulated soil plots and circle-level replication.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000180
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:01000180
  locator: Tundra record and two existing study graphs
  summary: The tundra record includes independent permafrost and warming studies.
    The field trial adds a measured soil freeze–thaw response at Sagwon Hills.
  snapshot_sha256: 6d7dee2d9b2856fe8e77dfc5b5043a19d104edf3c821ecd8de3ef5cc06727e3a
  accessed_at: '2026-12-19T00:46:01.900482Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1657/1523-0430(06-029)[KADE]2.0.CO;2
  locator: Kade and Walker (2008), printed p. 99, Table 1, final-year environmental
    measures
  summary: Kade and Walker, Table 1, final experimental year (2004/05). Mean active-layer
    thaw depth in early September was 82.4 ± 0.5 cm after vegetation removal, 77.0
    ± 0.1 cm under sedge transplants, 66.0 ± 0.6 cm under moss and 77.6 ± 0.6 cm in
    controls (mean ± SE, seven circles per treatment). Tukey groups were a, b, c and
    b respectively at α = 0.05. The authors measured depth with a probe. The mean
    moss–control difference from the table is −11.6 cm (−14.9%); the abstract gives
    a decrease of 10.3 cm and the same percentage. Kade and Walker, Methods and Table
    1, final experimental year (2004/05). Frost heave was calculated from the change
    in ground-surface position relative to the plot marker between summer and mid-April
    winter readings. Mean heave was 15.9 ± 0.5 cm after vegetation removal, 13.3 ±
    0.4 cm under sedge transplants, 6.0 ± 0.4 cm under moss and 12.6 ± 0.6 cm in controls
    (mean ± SE, seven circles per treatment). The corresponding Tukey groups were
    a, b, c and b at α = 0.05. The moss treatment reduced mean heave by 6.6 cm relative
    to controls.
  snapshot_sha256: 722b653aedd15589be1ef87a1b7a3b845d72cbb847fa330e33a7c27d109c25aa
  accessed_at: '2026-12-19T00:46:01.900482Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1657/1523-0430(06-029)[KADE]2.0.CO;2
  locator: Printed pp. 97–100, field allocation, physical measurements, Results and
    abstract
  summary: Kade and Walker, Methods and Figure 3. In July 2002, the authors randomly
    assigned 28 nonsorted circles in about 400 m² of one moist nonacidic tundra site
    to four groups of seven. A 0.5 m² plot at the center of each circle received vegetation
    removal alone, removal followed by sedge transplantation, removal followed by
    moss transplantation, or remained under its natural vegetation. Soil measurements
    were repeated on these circles through 2005. The circles provide replication within
    this site. Kade and Walker, Table 1 and Figure 4. Hourly sensors at 1 cm depth
    recorded soil temperature from September 2002 through August 2005. In the last
    experimental year, mean summer temperatures were 8.2 ± 0.3, 7.9 ± 0.1, 3.9 ± 0.3
    and 6.7 ± 0.4 °C in removal, sedge, moss and control plots, respectively (SE,
    seven circles per treatment). Summer Tukey groups were a, ab, c and b at α = 0.05.
    Mean annual temperatures were −6.5 ± 0.2, −6.2 ± 0.1, −6.7 ± 0.2 and −6.6 ± 0.2
    °C in the same order; all shared group a.
  snapshot_sha256: 9e91ead5a40ec2ba9d4561151258f147c29f541ab569812c0d6ee2609e66892f
  accessed_at: '2026-12-19T00:46:01.900482Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tundra_biome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000180
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/sagwon-tundra-soil-frost-heave-under-vegetation-treatments/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000180
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/sagwon-tundra-soil-frost-heave-under-vegetation-treatments/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/sagwon-tundra-soil-frost-heave-under-vegetation-treatments/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000180
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Active-layer thaw, frost heave and near-surface temperature in experimentally
    altered tundra
  outcome: supported
  summary: Kade and Walker, Table 1, final experimental year (2004/05). Mean active-layer
    thaw depth in early September was 82.4 ± 0.5 cm after vegetation removal, 77.0
    ± 0.1 cm under sedge transplants, 66.0 ± 0.6 cm under moss and 77.6 ± 0.6 cm in
    controls (mean ± SE, seven circles per treatment). Tukey groups were a, b, c and
    b respectively at α = 0.05. The authors measured depth with a probe. The mean
    moss–control difference from the table is −11.6 cm (−14.9%); the abstract gives
    a decrease of 10.3 cm and the same percentage. Kade and Walker, Methods and Table
    1, final experimental year (2004/05). Frost heave was calculated from the change
    in ground-surface position relative to the plot marker between summer and mid-April
    winter readings. Mean heave was 15.9 ± 0.5 cm after vegetation removal, 13.3 ±
    0.4 cm under sedge transplants, 6.0 ± 0.4 cm under moss and 12.6 ± 0.6 cm in controls
    (mean ± SE, seven circles per treatment). The corresponding Tukey groups were
    a, b, c and b at α = 0.05. The moss treatment reduced mean heave by 6.6 cm relative
    to controls.
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: sagwon-tundra-soil-frost-heave-under-vegetation-treatments
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record omits a field manipulation of vegetation and soil freeze–thaw
    in tundra.
  description: One randomized field trial measured seasonal soil thermal and physical
    responses to a change in vegetation cover; the prior two graphs address different
    mechanisms.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:01000180
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Sagwon cover manipulation and measured soil responses to
    the tundra biome record.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two prior graph studies and the native record identity.
  - Bind observed thaw depth, derived heave, and soil temperature to separate endpoints.
  - Retain the moss thaw difference discrepancy and unit of replication.
  target_ids:
  - ENVO:01000180
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: Authoritative study graph
limitations:
- One site supplied all 28 circles. The original abstract and Table 1 differ on the
  absolute moss effect on thaw depth. Ice-lens growth and subsurface lateral flow
  are interpretations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T121624Z-tundra-pair-current-applied-followup
  relationship: The earlier review addresses distinct tundra studies on this record.
```
