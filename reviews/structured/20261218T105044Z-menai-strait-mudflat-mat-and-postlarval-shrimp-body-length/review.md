# Whole-body length of postlarval tiger shrimp given Menai Strait intertidal mat

- Review: 20261218T105044Z-menai-strait-mudflat-mat-and-postlarval-shrimp-body-length
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T10:46:20.490918Z
- Finished UTC: 2026-12-18T10:50:44.282065Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Whole-body lengths of postlarval tiger shrimp varied with the food provided in laboratory tanks. Shrimp given intact intertidal mat were longer than those given the 38–125 µm fraction. In separate trials with mussel as the comparison, the reported length difference depended on postlarval age at the start of the experiment.

## Scope And Provenance

Whole animal length after metamorphosis of tiger shrimp in sediment-mat comparisons.

Selection: The GOLD source explicitly names the whole body of a postlarval crustacean. Two source nodes share this path with zero organism, study and biosample counts. The measurements concern the entire length of tiger shrimp after metamorphosis. These are independent specimens. The October F1 on the separate developmental-stage parent remains open.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64bcf9329a | data/habitats/host_associated/whole_body__b5d26065.yaml | generated | Whole body |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.64bcf9329a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.64bcf9329a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.64bcf9329a | The native validation passed. |

## Scientific And Domain Assessments

### Whole postlarval length on intertidal feeding substrates

evidence: supported. Targets: habitatmech:GOLD.64bcf9329a.

Al-Maslamani and colleagues measured total body length in laboratory-reared Penaeus semisulcatus after metamorphosis. Experiments 2, 3 and 4 began with shrimp three, seven and six days after metamorphosis, respectively. The stock parents came from Qatar. The study reports these measurements for whole postlarvae. Intact intertidal mat was collected on the sheltered high shore of the Menai Strait, North Wales. The investigators compared it with mussel tissue in two separate feeding experiments. Each diet was assigned to three aquaria per experiment. Repeated total-length measurements sampled individuals within the aquaria. In Experiment 2, which started three days after metamorphosis, final total length was 23.7 ± 5.3 mm with the intact mat and 19.8 ± 3.2 mm with mussel (mean ± SD; t = 3.91, P &lt; 0.001). The Results describe 20 days and Figure 3 plots its final values near day 21. Its caption reports 30 shrimp per point, ten from each of three tanks, while the Methods describe five sampled per tank. In Experiment 3, which began seven days after metamorphosis, the published Results report no significant difference in final body length. The Results list 24.3 ± 3.07 and 22.9 ± 3.56 mm. Their sentence and Figure 4 differ on the treatment order. Figure 4 places the mussel group near 24 mm and the mat group near 22–23 mm. The plotted endpoint is day 30 although the Methods describe 21 days. The caption gives 15 shrimp per point from three tanks. The earlier thesis describes a significant difference for this trial. Experiment 4 compared intact mat with separated size fractions as food for shrimp starting six days after metamorphosis. Each treatment had three tanks. Figure 5 plots the mean total lengths of surviving shrimp through day 20. Its caption reports 15 observations per point, five per tank. At day 20, surviving shrimp fed intact mat or the greater-than-500-µm fraction measured 20.46 ± 3.61 and 20.67 ± 2.43 mm, respectively. Those fed the 38–125 µm fraction measured 10.67 ± 1.29 mm (means ± SD). The intact and coarse groups share group a in Figure 5 and the 38–125 µm group is c. The printed omnibus test among arms with surviving shrimp was F = 49.28, P &lt; 0.001. There was no final length estimate for the smallest fraction.

## Findings

### F1: Whole postlarval crustacean body lacks measured length observations under a sediment-mat comparison

minor / open / confirmed; issue key: menai-strait-mudflat-mat-and-postlarval-shrimp-body-length.

Whole-body lengths of postlarval tiger shrimp varied with the food provided in laboratory tanks. Shrimp given intact intertidal mat were longer than those given the 38–125 µm fraction. In separate trials with mussel as the comparison, the reported length difference depended on postlarval age at the start of the experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured length comparisons with their stage, sampling denominator and measured substrate.

- Keep the separate stage-owner F1 open.
- Verify PL3 and PL7 as different trials and the animals sampled within each tank.
- Verify the physical grain-size fractions and the surviving-shrimp length denominator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.64bcf9329a; Native whole-body postlarval crustacean source | supports | The GOLD source explicitly names the whole body of a postlarval crustacean. Two source nodes share this path with zero organism, study and biosample counts. The measurements concern the entire length of tiger shrimp after metamorphosis. These are independent specimens. The October F1 on the separate developmental-stage parent remains open. |
| E2 | gold.ecosystem:7359; Frozen source path and separate parent assessment | supports | The GOLD source explicitly names the whole body of a postlarval crustacean. Two source nodes share this path with zero organism, study and biosample counts. The measurements concern the entire length of tiger shrimp after metamorphosis. These are independent specimens. The October F1 on the separate developmental-stage parent remains open. |
| E3 | DOI:10.1007/s00227-009-1231-0; Al-Maslamani et al. 2009. Methods and Results, Experiments 2–4, Figures 3–5. | supports | Al-Maslamani and colleagues measured total body length in laboratory-reared Penaeus semisulcatus after metamorphosis. Experiments 2, 3 and 4 began with shrimp three, seven and six days after metamorphosis, respectively. The stock parents came from Qatar. The study reports these measurements for whole postlarvae. Intact intertidal mat was collected on the sheltered high shore of the Menai Strait, North Wales. The investigators compared it with mussel tissue in two separate feeding experiments. Each diet was assigned to three aquaria per experiment. Repeated total-length measurements sampled individuals within the aquaria. In Experiment 2, which started three days after metamorphosis, final total length was 23.7 ± 5.3 mm with the intact mat and 19.8 ± 3.2 mm with mussel (mean ± SD; t = 3.91, P &lt; 0.001). The Results describe 20 days and Figure 3 plots its final values near day 21. Its caption reports 30 shrimp per point, ten from each of three tanks, while the Methods describe five sampled per tank. In Experiment 3, which began seven days after metamorphosis, the published Results report no significant difference in final body length. The Results list 24.3 ± 3.07 and 22.9 ± 3.56 mm. Their sentence and Figure 4 differ on the treatment order. Figure 4 places the mussel group near 24 mm and the mat group near 22–23 mm. The plotted endpoint is day 30 although the Methods describe 21 days. The caption gives 15 shrimp per point from three tanks. The earlier thesis describes a significant difference for this trial. Experiment 4 compared intact mat with separated size fractions as food for shrimp starting six days after metamorphosis. Each treatment had three tanks. Figure 5 plots the mean total lengths of surviving shrimp through day 20. Its caption reports 15 observations per point, five per tank. At day 20, surviving shrimp fed intact mat or the greater-than-500-µm fraction measured 20.46 ± 3.61 and 20.67 ± 2.43 mm, respectively. Those fed the 38–125 µm fraction measured 10.67 ± 1.29 mm (means ± SD). The intact and coarse groups share group a in Figure 5 and the 38–125 µm group is c. The printed omnibus test among arms with surviving shrimp was F = 49.28, P &lt; 0.001. There was no final length estimate for the smallest fraction. |

## Limits And Additional Notes

- The sampled shrimp shared treatment aquaria. Individual lengths are subsamples within tanks. The journal’s total-length comparisons and its separate tail-muscle isotope assays use different material. The broodstock originated in Qatar; the mat used in the laboratory came from the high intertidal shore of the Menai Strait in North Wales.
- The GOLD source explicitly names the whole body of a postlarval crustacean. Two source nodes share this path with zero organism, study and biosample counts. The measurements concern the entire length of tiger shrimp after metamorphosis. These are independent specimens. The October F1 on the separate developmental-stage parent remains open.
- The Springer journal PDF, original published figures and Bangor thesis remain local. Only the curator-written factual extract is eligible for library registration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T105044Z-menai-strait-mudflat-mat-and-postlarval-shrimp-body-length
kind: record
repository: CultureBotAI/HabitatMech
title: Whole-body length of postlarval tiger shrimp given Menai Strait intertidal
  mat
started_at: '2026-12-18T10:46:20.490918Z'
finished_at: '2026-12-18T10:50:44.282065Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Direct reading of the original paper, figures and thesis distinguished
    natural Welsh mat, broodstock provenance, and age at experiment entry.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Whole-body lengths of postlarval tiger shrimp varied with the food provided
  in laboratory tanks. Shrimp given intact intertidal mat were longer than those given
  the 38–125 µm fraction. In separate trials with mussel as the comparison, the reported
  length difference depended on postlarval age at the start of the experiment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/whole_body__b5d26065.yaml
    sha256: 207a2c31f05ddbbae01eed500a5b2b064d11940d980037b4041339c4eca770ef
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261016T073702Z-crustacean_post_larval_stage-record/review.yaml
    sha256: 56d6e27ae5ec6dbad3210b5d8e5e6cc002107f89194dea31e3bd873e4f29ea31
    role: context
targets:
- target_id: habitatmech:GOLD.64bcf9329a
  label: Whole body
  path: data/habitats/host_associated/whole_body__b5d26065.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/whole_body__b5d26065.yaml
    role: Authoritative study graph
scope:
  description: Whole animal length after metamorphosis of tiger shrimp in sediment-mat
    comparisons.
  selection: The GOLD source explicitly names the whole body of a postlarval crustacean.
    Two source nodes share this path with zero organism, study and biosample counts.
    The measurements concern the entire length of tiger shrimp after metamorphosis.
    These are independent specimens. The October F1 on the separate developmental-stage
    parent remains open.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64bcf9329a
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.64bcf9329a
  locator: Native whole-body postlarval crustacean source
  summary: The GOLD source explicitly names the whole body of a postlarval crustacean.
    Two source nodes share this path with zero organism, study and biosample counts.
    The measurements concern the entire length of tiger shrimp after metamorphosis.
    These are independent specimens. The October F1 on the separate developmental-stage
    parent remains open.
  snapshot_sha256: 207a2c31f05ddbbae01eed500a5b2b064d11940d980037b4041339c4eca770ef
  accessed_at: '2026-12-18T10:50:44.282065Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: gold.ecosystem:7359
  locator: Frozen source path and separate parent assessment
  summary: The GOLD source explicitly names the whole body of a postlarval crustacean.
    Two source nodes share this path with zero organism, study and biosample counts.
    The measurements concern the entire length of tiger shrimp after metamorphosis.
    These are independent specimens. The October F1 on the separate developmental-stage
    parent remains open.
  snapshot_sha256: ac4a4fc11f19f70c0702b613003dc16c77fc9c0f9828c010fd56f9d3d6d7bad2
  accessed_at: '2026-12-18T10:50:44.282065Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s00227-009-1231-0
  locator: Al-Maslamani et al. 2009. Methods and Results, Experiments 2–4, Figures
    3–5.
  summary: Al-Maslamani and colleagues measured total body length in laboratory-reared
    Penaeus semisulcatus after metamorphosis. Experiments 2, 3 and 4 began with shrimp
    three, seven and six days after metamorphosis, respectively. The stock parents
    came from Qatar. The study reports these measurements for whole postlarvae. Intact
    intertidal mat was collected on the sheltered high shore of the Menai Strait,
    North Wales. The investigators compared it with mussel tissue in two separate
    feeding experiments. Each diet was assigned to three aquaria per experiment. Repeated
    total-length measurements sampled individuals within the aquaria. In Experiment
    2, which started three days after metamorphosis, final total length was 23.7 ±
    5.3 mm with the intact mat and 19.8 ± 3.2 mm with mussel (mean ± SD; t = 3.91,
    P < 0.001). The Results describe 20 days and Figure 3 plots its final values near
    day 21. Its caption reports 30 shrimp per point, ten from each of three tanks,
    while the Methods describe five sampled per tank. In Experiment 3, which began
    seven days after metamorphosis, the published Results report no significant difference
    in final body length. The Results list 24.3 ± 3.07 and 22.9 ± 3.56 mm. Their sentence
    and Figure 4 differ on the treatment order. Figure 4 places the mussel group near
    24 mm and the mat group near 22–23 mm. The plotted endpoint is day 30 although
    the Methods describe 21 days. The caption gives 15 shrimp per point from three
    tanks. The earlier thesis describes a significant difference for this trial. Experiment
    4 compared intact mat with separated size fractions as food for shrimp starting
    six days after metamorphosis. Each treatment had three tanks. Figure 5 plots the
    mean total lengths of surviving shrimp through day 20. Its caption reports 15
    observations per point, five per tank. At day 20, surviving shrimp fed intact
    mat or the greater-than-500-µm fraction measured 20.46 ± 3.61 and 20.67 ± 2.43
    mm, respectively. Those fed the 38–125 µm fraction measured 10.67 ± 1.29 mm (means
    ± SD). The intact and coarse groups share group a in Figure 5 and the 38–125 µm
    group is c. The printed omnibus test among arms with surviving shrimp was F =
    49.28, P < 0.001. There was no final length estimate for the smallest fraction.
  snapshot_sha256: 3768b53c892b871e228087eba189b16435ff2dbccf1f305d97649d43d8557ff7
  accessed_at: '2026-12-18T10:50:44.282065Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/whole_body__b5d26065.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64bcf9329a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/menai-strait-mudflat-mat-and-postlarval-shrimp-body-length/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64bcf9329a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/menai-strait-mudflat-mat-and-postlarval-shrimp-body-length/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/menai-strait-mudflat-mat-and-postlarval-shrimp-body-length/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64bcf9329a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Whole postlarval length on intertidal feeding substrates
  outcome: supported
  summary: Al-Maslamani and colleagues measured total body length in laboratory-reared
    Penaeus semisulcatus after metamorphosis. Experiments 2, 3 and 4 began with shrimp
    three, seven and six days after metamorphosis, respectively. The stock parents
    came from Qatar. The study reports these measurements for whole postlarvae. Intact
    intertidal mat was collected on the sheltered high shore of the Menai Strait,
    North Wales. The investigators compared it with mussel tissue in two separate
    feeding experiments. Each diet was assigned to three aquaria per experiment. Repeated
    total-length measurements sampled individuals within the aquaria. In Experiment
    2, which started three days after metamorphosis, final total length was 23.7 ±
    5.3 mm with the intact mat and 19.8 ± 3.2 mm with mussel (mean ± SD; t = 3.91,
    P < 0.001). The Results describe 20 days and Figure 3 plots its final values near
    day 21. Its caption reports 30 shrimp per point, ten from each of three tanks,
    while the Methods describe five sampled per tank. In Experiment 3, which began
    seven days after metamorphosis, the published Results report no significant difference
    in final body length. The Results list 24.3 ± 3.07 and 22.9 ± 3.56 mm. Their sentence
    and Figure 4 differ on the treatment order. Figure 4 places the mussel group near
    24 mm and the mat group near 22–23 mm. The plotted endpoint is day 30 although
    the Methods describe 21 days. The caption gives 15 shrimp per point from three
    tanks. The earlier thesis describes a significant difference for this trial. Experiment
    4 compared intact mat with separated size fractions as food for shrimp starting
    six days after metamorphosis. Each treatment had three tanks. Figure 5 plots the
    mean total lengths of surviving shrimp through day 20. Its caption reports 15
    observations per point, five per tank. At day 20, surviving shrimp fed intact
    mat or the greater-than-500-µm fraction measured 20.46 ± 3.61 and 20.67 ± 2.43
    mm, respectively. Those fed the 38–125 µm fraction measured 10.67 ± 1.29 mm (means
    ± SD). The intact and coarse groups share group a in Figure 5 and the 38–125 µm
    group is c. The printed omnibus test among arms with surviving shrimp was F =
    49.28, P < 0.001. There was no final length estimate for the smallest fraction.
  target_ids:
  - habitatmech:GOLD.64bcf9329a
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: menai-strait-mudflat-mat-and-postlarval-shrimp-body-length
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Whole postlarval crustacean body lacks measured length observations under
    a sediment-mat comparison
  description: Whole-body lengths of postlarval tiger shrimp varied with the food
    provided in laboratory tanks. Shrimp given intact intertidal mat were longer than
    those given the 38–125 µm fraction. In separate trials with mussel as the comparison,
    the reported length difference depended on postlarval age at the start of the
    experiment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.64bcf9329a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/whole_body__b5d26065.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured length comparisons with their stage, sampling denominator
    and measured substrate.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the separate stage-owner F1 open.
  - Verify PL3 and PL7 as different trials and the animals sampled within each tank.
  - Verify the physical grain-size fractions and the surviving-shrimp length denominator.
  target_ids:
  - habitatmech:GOLD.64bcf9329a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/whole_body__b5d26065.yaml
    role: Authoritative study graph
limitations:
- The sampled shrimp shared treatment aquaria. Individual lengths are subsamples within
  tanks. The journal’s total-length comparisons and its separate tail-muscle isotope
  assays use different material. The broodstock originated in Qatar; the mat used
  in the laboratory came from the high intertidal shore of the Menai Strait in North
  Wales.
- The GOLD source explicitly names the whole body of a postlarval crustacean. Two
  source nodes share this path with zero organism, study and biosample counts. The
  measurements concern the entire length of tiger shrimp after metamorphosis. These
  are independent specimens. The October F1 on the separate developmental-stage parent
  remains open.
- The Springer journal PDF, original published figures and Bangor thesis remain local.
  Only the curator-written factual extract is eligible for library registration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261016T073702Z-crustacean_post_larval_stage-record
  relationship: The separate parent’s F1 concerns a stage as an ontological identity.
    Here the leaf and measurements describe the physical body of a postlarval animal.
```
