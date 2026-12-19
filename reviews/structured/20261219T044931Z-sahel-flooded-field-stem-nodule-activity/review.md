# Nitrogenase activity and resident bacteroids in stem nodules of field-grown Sesbania

- Review: 20261219T044931Z-sahel-flooded-field-stem-nodule-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:48:16.456327Z
- Finished UTC: 2026-12-19T04:49:31.630326Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Seven flowering Sesbania rostrata plants from a flooded field each contributed two nodulated stem segments and a separate root system. The segments produced ethylene from acetylene, and stems from which nodules were removed produced none. Microscopy independently localized bacteroids in stem-nodule cells.

## Scope And Provenance

Field-grown Sesbania stem nodules, independently assayed stem positions, the root-system comparator and nodule removal.

Selection: The committed anatomical organ has two PREGO taxon attestations and two graphs. The earlier whole-plant activity endpoint and nodule oxygen microprofiles leave activity of the stem nodules themselves unresolved.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6d32630129dcb42d4eaea496149896214b631122.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001816 | data/habitats/host_associated/stem_nodule.yaml | generated | stem nodule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0001816 | The native validation passed. |
| overlay | passed | True | BTO:0001816 | The native validation passed. |
| strict | passed | True | BTO:0001816 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogenase activity and resident bacteroids in stem nodules of field-grown Sesbania

evidence: supported. Targets: BTO:0001816.

Dreyfus and Dommergues examined Sesbania rostrata from a flooded field. Figure 1B shows the bacteroid zone inside the stem-nodule cortex. Figure 1C shows membrane-enclosed bacteroids in a host cell. Figure 1D shows bacteria and chloroplasts together in inner-cortex cells near the bacteroid zone. The images locate the symbionts within the organ. The paper gives no quantitative cell density or number of imaged plants. Seven flowering field plants each supplied an upper and lower one-metre stem segment with the nodules attached and a separate root system. Mean ethylene production from acetylene was 377 ± 33 and 170 ± 23 µmol per hour per upper and lower segment, centred 1.5 and 0.5 m above the water. Root systems gave 42 ± 6 µmol per hour, and the combined total was 589 ± 35 per plant. The authors do not define the printed uncertainties or report a paired test. Acetylene reduction measures nitrogenase activity by proxy. Table 1 reports 7.2, 7.8 and 2.4 g fresh nodule mass on the upper segment, lower segment and root system, respectively. Activity normalized to nodule mass in the same order was 53.0 ± 3.5, 22.6 ± 3.0 and 16.8 ± 1.3 µmol ethylene per hour per gram. Table 1 footnote b specifies fresh nodule weight, consistent with the mass column. The Results text calls the basis dry weight. The paper supplies no independently measured nitrogen fixation rate for each gram of tissue. The Table 1 caption reports no ethylene production from stems after nodule removal. The paired upper and lower measurements on stems retaining their nodules provide the active comparison. The original gives no separate replicate count, detection threshold or dispersion for the denodulated stems. The comparison attributes the stem-level activity to the attached nodules in this sample.

## Findings

### F1: Field stem nodules lack an organ-specific measured symbiont activity comparison

minor / open / confirmed; issue key: sahel-flooded-field-stem-nodule-activity.

Seven flowering Sesbania rostrata plants from a flooded field each contributed two nodulated stem segments and a separate root system. The segments produced ethylene from acetylene, and stems from which nodules were removed produced none. Microscopy independently localized bacteroids in stem-nodule cells.

## Recommended Actions And Acceptance Checks

### ACT1

Add organ-specific ethylene production, nodule-removal evidence and microscopy from the field stem nodules.

- Retain paired stem segments from seven field plants, with the root comparator and the separate plant total.
- Record nodule-removal and microscopy observations at their supported level.
- Preserve the table and prose discrepancy over fresh versus dry mass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/stem_nodule.yaml; Exact BTO stem nodule, PREGO membership and two earlier graphs | supports | Previous evidence concerns a whole-plant proxy and a separate local cortex oxygen measurement. |
| E2 | https://doi.org/10.1111/j.1574-6968.1981.tb06262.x; Fig. 1B–D and Results §3.1, printed pp. 314–315 | supports | Dreyfus and Dommergues examined Sesbania rostrata from a flooded field. Figure 1B shows the bacteroid zone inside the stem-nodule cortex. Figure 1C shows membrane-enclosed bacteroids in a host cell. Figure 1D shows bacteria and chloroplasts together in inner-cortex cells near the bacteroid zone. The images locate the symbionts within the organ. The paper gives no quantitative cell density or number of imaged plants. |
| E3 | https://doi.org/10.1111/j.1574-6968.1981.tb06262.x; Table 1 upper/lower stem segments, root and total rows, footnotes a and c; §2.2 | supports | Seven flowering field plants each supplied an upper and lower one-metre stem segment with the nodules attached and a separate root system. Mean ethylene production from acetylene was 377 ± 33 and 170 ± 23 µmol per hour per upper and lower segment, centred 1.5 and 0.5 m above the water. Root systems gave 42 ± 6 µmol per hour, and the combined total was 589 ± 35 per plant. The authors do not define the printed uncertainties or report a paired test. Acetylene reduction measures nitrogenase activity by proxy. |
| E4 | https://doi.org/10.1111/j.1574-6968.1981.tb06262.x; Table 1, nodule fresh mass and specific activity, footnote b; Results §3.2 | supports | Table 1 reports 7.2, 7.8 and 2.4 g fresh nodule mass on the upper segment, lower segment and root system, respectively. Activity normalized to nodule mass in the same order was 53.0 ± 3.5, 22.6 ± 3.0 and 16.8 ± 1.3 µmol ethylene per hour per gram. Table 1 footnote b specifies fresh nodule weight, consistent with the mass column. The Results text calls the basis dry weight. The paper supplies no independently measured nitrogen fixation rate for each gram of tissue. |
| E5 | https://doi.org/10.1111/j.1574-6968.1981.tb06262.x; Table 1 caption, denodulated stem comparison, and upper and lower segment rows | supports | The Table 1 caption reports no ethylene production from stems after nodule removal. The paired upper and lower measurements on stems retaining their nodules provide the active comparison. The original gives no separate replicate count, detection threshold or dispersion for the denodulated stems. The comparison attributes the stem-level activity to the attached nodules in this sample. |

## Limits And Additional Notes

- One flooded field supplied seven paired plants. The field is unnamed and its location cannot be inferred from the authors’ Dakar affiliation. Upper and lower stems differ in vertical position and potentially age.
- Table 1 normalizes specific activity to fresh nodule mass, while the Results describe dry mass. Ethylene arising from acetylene reduction is a proxy for nitrogenase activity.
- The number of denodulated control samples, detection limit, uncertainty convention and test of the upper/lower means are unreported. The greenhouse inoculation and whole-plant growth trials are separate from these field samples.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T044931Z-sahel-flooded-field-stem-nodule-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogenase activity and resident bacteroids in stem nodules of field-grown
  Sesbania
started_at: '2026-12-19T04:48:16.456327Z'
finished_at: '2026-12-19T04:49:31.630326Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original numerical table,
    printed footnotes, specimen count, anatomical panels and uncertainty conventions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Seven flowering Sesbania rostrata plants from a flooded field each contributed
  two nodulated stem segments and a separate root system. The segments produced ethylene
  from acetylene, and stems from which nodules were removed produced none. Microscopy
  independently localized bacteroids in stem-nodule cells.
source:
  git_revision: 6d32630129dcb42d4eaea496149896214b631122
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/stem_nodule.yaml
    sha256: aa5532fe8dbed39effcdcb2675d0cc5cb45899a285f960bceb15e15fee2c82bc
    role: target
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261217T082824Z-sesbania-stem-nodule-irradiance/review.yaml
    sha256: 391c13c1ed2cbb2da235280eab205de0c12d6585bff15f22724fa01d911e725e
    role: context
targets:
- target_id: BTO:0001816
  label: stem nodule
  path: data/habitats/host_associated/stem_nodule.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Authoritative study graph
scope:
  description: Field-grown Sesbania stem nodules, independently assayed stem positions,
    the root-system comparator and nodule removal.
  selection: The committed anatomical organ has two PREGO taxon attestations and two
    graphs. The earlier whole-plant activity endpoint and nodule oxygen microprofiles
    leave activity of the stem nodules themselves unresolved.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0001816
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/stem_nodule.yaml
  locator: Exact BTO stem nodule, PREGO membership and two earlier graphs
  summary: Previous evidence concerns a whole-plant proxy and a separate local cortex
    oxygen measurement.
  snapshot_sha256: aa5532fe8dbed39effcdcb2675d0cc5cb45899a285f960bceb15e15fee2c82bc
  accessed_at: '2026-12-19T04:49:31.630326Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6968.1981.tb06262.x
  locator: Fig. 1B–D and Results §3.1, printed pp. 314–315
  summary: Dreyfus and Dommergues examined Sesbania rostrata from a flooded field.
    Figure 1B shows the bacteroid zone inside the stem-nodule cortex. Figure 1C shows
    membrane-enclosed bacteroids in a host cell. Figure 1D shows bacteria and chloroplasts
    together in inner-cortex cells near the bacteroid zone. The images locate the
    symbionts within the organ. The paper gives no quantitative cell density or number
    of imaged plants.
  snapshot_sha256: 493af01f1858e18162e07308627ab2662dab06a30a180841a0aeb4eab865dded
  accessed_at: '2026-12-19T04:49:31.630326Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6968.1981.tb06262.x
  locator: Table 1 upper/lower stem segments, root and total rows, footnotes a and
    c; §2.2
  summary: Seven flowering field plants each supplied an upper and lower one-metre
    stem segment with the nodules attached and a separate root system. Mean ethylene
    production from acetylene was 377 ± 33 and 170 ± 23 µmol per hour per upper and
    lower segment, centred 1.5 and 0.5 m above the water. Root systems gave 42 ± 6
    µmol per hour, and the combined total was 589 ± 35 per plant. The authors do not
    define the printed uncertainties or report a paired test. Acetylene reduction
    measures nitrogenase activity by proxy.
  snapshot_sha256: 493af01f1858e18162e07308627ab2662dab06a30a180841a0aeb4eab865dded
  accessed_at: '2026-12-19T04:49:31.630326Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6968.1981.tb06262.x
  locator: Table 1, nodule fresh mass and specific activity, footnote b; Results §3.2
  summary: Table 1 reports 7.2, 7.8 and 2.4 g fresh nodule mass on the upper segment,
    lower segment and root system, respectively. Activity normalized to nodule mass
    in the same order was 53.0 ± 3.5, 22.6 ± 3.0 and 16.8 ± 1.3 µmol ethylene per
    hour per gram. Table 1 footnote b specifies fresh nodule weight, consistent with
    the mass column. The Results text calls the basis dry weight. The paper supplies
    no independently measured nitrogen fixation rate for each gram of tissue.
  snapshot_sha256: 493af01f1858e18162e07308627ab2662dab06a30a180841a0aeb4eab865dded
  accessed_at: '2026-12-19T04:49:31.630326Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6968.1981.tb06262.x
  locator: Table 1 caption, denodulated stem comparison, and upper and lower segment
    rows
  summary: The Table 1 caption reports no ethylene production from stems after nodule
    removal. The paired upper and lower measurements on stems retaining their nodules
    provide the active comparison. The original gives no separate replicate count,
    detection threshold or dispersion for the denodulated stems. The comparison attributes
    the stem-level activity to the attached nodules in this sample.
  snapshot_sha256: 493af01f1858e18162e07308627ab2662dab06a30a180841a0aeb4eab865dded
  accessed_at: '2026-12-19T04:49:31.630326Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/stem_nodule.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/sahel-flooded-field-stem-nodule-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/sahel-flooded-field-stem-nodule-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/sahel-flooded-field-stem-nodule-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogenase activity and resident bacteroids in stem nodules of field-grown
    Sesbania
  outcome: supported
  summary: Dreyfus and Dommergues examined Sesbania rostrata from a flooded field.
    Figure 1B shows the bacteroid zone inside the stem-nodule cortex. Figure 1C shows
    membrane-enclosed bacteroids in a host cell. Figure 1D shows bacteria and chloroplasts
    together in inner-cortex cells near the bacteroid zone. The images locate the
    symbionts within the organ. The paper gives no quantitative cell density or number
    of imaged plants. Seven flowering field plants each supplied an upper and lower
    one-metre stem segment with the nodules attached and a separate root system. Mean
    ethylene production from acetylene was 377 ± 33 and 170 ± 23 µmol per hour per
    upper and lower segment, centred 1.5 and 0.5 m above the water. Root systems gave
    42 ± 6 µmol per hour, and the combined total was 589 ± 35 per plant. The authors
    do not define the printed uncertainties or report a paired test. Acetylene reduction
    measures nitrogenase activity by proxy. Table 1 reports 7.2, 7.8 and 2.4 g fresh
    nodule mass on the upper segment, lower segment and root system, respectively.
    Activity normalized to nodule mass in the same order was 53.0 ± 3.5, 22.6 ± 3.0
    and 16.8 ± 1.3 µmol ethylene per hour per gram. Table 1 footnote b specifies fresh
    nodule weight, consistent with the mass column. The Results text calls the basis
    dry weight. The paper supplies no independently measured nitrogen fixation rate
    for each gram of tissue. The Table 1 caption reports no ethylene production from
    stems after nodule removal. The paired upper and lower measurements on stems retaining
    their nodules provide the active comparison. The original gives no separate replicate
    count, detection threshold or dispersion for the denodulated stems. The comparison
    attributes the stem-level activity to the attached nodules in this sample.
  target_ids:
  - BTO:0001816
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: sahel-flooded-field-stem-nodule-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field stem nodules lack an organ-specific measured symbiont activity comparison
  description: Seven flowering Sesbania rostrata plants from a flooded field each
    contributed two nodulated stem segments and a separate root system. The segments
    produced ethylene from acetylene, and stems from which nodules were removed produced
    none. Microscopy independently localized bacteroids in stem-nodule cells.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - BTO:0001816
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add organ-specific ethylene production, nodule-removal evidence and
    microscopy from the field stem nodules.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain paired stem segments from seven field plants, with the root comparator
    and the separate plant total.
  - Record nodule-removal and microscopy observations at their supported level.
  - Preserve the table and prose discrepancy over fresh versus dry mass.
  target_ids:
  - BTO:0001816
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Authoritative study graph
limitations:
- One flooded field supplied seven paired plants. The field is unnamed and its location
  cannot be inferred from the authors’ Dakar affiliation. Upper and lower stems differ
  in vertical position and potentially age.
- Table 1 normalizes specific activity to fresh nodule mass, while the Results describe
  dry mass. Ethylene arising from acetylene reduction is a proxy for nitrogenase activity.
- The number of denodulated control samples, detection limit, uncertainty convention
  and test of the upper/lower means are unreported. The greenhouse inoculation and
  whole-plant growth trials are separate from these field samples.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T082824Z-sesbania-stem-nodule-irradiance
  relationship: follows_up
```
