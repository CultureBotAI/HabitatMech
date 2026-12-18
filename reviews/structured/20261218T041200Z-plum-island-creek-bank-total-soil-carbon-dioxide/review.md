# Total surface carbon dioxide flux in the Plum Island creek bank experiment

- Review: 20261218T041200Z-plum-island-creek-bank-total-soil-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:10:04.772132Z
- Finished UTC: 2026-12-18T04:12:00.410722Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The dome records total gas exchange at the soil surface. The published measurements do not partition root and microbial contributions. Figure 3 reports mean fluxes of 4.02 ± 1.05 and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference creeks, respectively. The error bars are standard errors.

## Scope And Provenance

At Plum Island Sound, Massachusetts, two first-order tidal creeks received growing-season nutrient additions beginning in 2004 and were paired with two long-term reference creeks. Nitrate was added to incoming tides; phosphate additions ended after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide efflux near low tide between tall cordgrass stems on the creek banks.

Selection: The native habitat is soil on a creek bank. The field experiment reports the low-marsh creek bank separately from the adjacent interface and the high marsh.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8d9040088e1d19aca89d0c2da64e47dbefc1321b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.59cb2c0cce | data/habitats/terrestrial/creek.yaml | generated | creek bank soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |

## Scientific And Domain Assessments

### Total surface carbon dioxide flux in the Plum Island creek bank experiment

evidence: supported. Targets: habitatmech:GOLD.59cb2c0cce.

The infrared instrument measured carbon dioxide concentration change inside a dome over bare areas between tall cordgrass stems near low tide during July–August. Five observations per long-term bank location were averaged. The experiment compared two long-term enriched creeks with two reference creeks in 2011. The dome records total gas exchange at the soil surface. The published measurements do not partition root and microbial contributions. Figure 3 reports mean fluxes of 4.02 ± 1.05 and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference creeks, respectively. The error bars are standard errors. The four-group test includes separate 2012 short-term sites. Its P value does not identify the magnitude of the long-term pairwise contrast. The shear measurements are separate.

## Findings

### F1: The graph assigns a whole-soil surface flux to a microbial community process

minor / open / confirmed; issue key: plum-island-creek-bank-total-soil-carbon-dioxide.

The dome records total gas exchange at the soil surface. The published measurements do not partition root and microbial contributions. Figure 3 reports mean fluxes of 4.02 ± 1.05 and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference creeks, respectively. The error bars are standard errors.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the measured carbon dioxide efflux from the creek bank as an environmental parameter.

- Verify the midsummer field means and units in the paper and the existing evidence notes.
- Check the corrected node type against the soil-surface flux measured with the infrared dome.
- Preserve the creek bank shear measurements, the other three graphs and the history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creek.yaml; Native identity and source attestation | supports | The native habitat is soil on a creek bank. The field experiment reports the low-marsh creek bank separately from the adjacent interface and the high marsh. |
| E2 | https://doi.org/10.1002/ecs2.2329; Soil respiration Methods, Results and Figure 3 | supports | The infrared instrument measured carbon dioxide concentration change inside a dome over bare areas between tall cordgrass stems near low tide during July–August. Five observations per long-term bank location were averaged. The experiment compared two long-term enriched creeks with two reference creeks in 2011. The dome records total gas exchange at the soil surface. The published measurements do not partition root and microbial contributions. Figure 3 reports mean fluxes of 4.02 ± 1.05 and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference creeks, respectively. The error bars are standard errors. |

## Limits And Additional Notes

- The four-group test includes separate 2012 short-term sites. Its P value does not identify the magnitude of the long-term pairwise contrast. The shear measurements are separate.
- The chamber measurements did not partition biological sources of carbon dioxide.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T041200Z-plum-island-creek-bank-total-soil-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Total surface carbon dioxide flux in the Plum Island creek bank experiment
started_at: '2026-12-18T04:10:04.772132Z'
finished_at: '2026-12-18T04:12:00.410722Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the original instrument and collar positions, sampling
    years, reported means and Figure 3 error bars against the existing graph and the
    schema.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The dome records total gas exchange at the soil surface. The published measurements
  do not partition root and microbial contributions. Figure 3 reports mean fluxes
  of 4.02 ± 1.05 and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference
  creeks, respectively. The error bars are standard errors.
source:
  git_revision: 8d9040088e1d19aca89d0c2da64e47dbefc1321b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creek.yaml
    sha256: 71993579caa4fab1d87d0b2ff0a4b45ecf06947150ea9e808fc3aabb07d5feeb
    role: target
  - path: reviews/structured/20261216T102027Z-plum-island-creek-bank-soil-strength/review.yaml
    sha256: 09c9ce1cf595116df863011402107877bd66e633aee23f3b7b298ffa59cb9f6c
    role: context
  - path: reviews/structured/20261218T001645Z-goodwin-creek-bank-soil-pore-pressure-and-failure/review.yaml
    sha256: f3d0be66fddbfa528e61c76e345811a6f8b355516a551fefa11b16503422fcdf
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.59cb2c0cce
  label: creek bank soil
  path: data/habitats/terrestrial/creek.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
scope:
  description: At Plum Island Sound, Massachusetts, two first-order tidal creeks received
    growing-season nutrient additions beginning in 2004 and were paired with two long-term
    reference creeks. Nitrate was added to incoming tides; phosphate additions ended
    after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide
    efflux near low tide between tall cordgrass stems on the creek banks.
  selection: The native habitat is soil on a creek bank. The field experiment reports
    the low-marsh creek bank separately from the adjacent interface and the high marsh.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.59cb2c0cce
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creek.yaml
  locator: Native identity and source attestation
  summary: The native habitat is soil on a creek bank. The field experiment reports
    the low-marsh creek bank separately from the adjacent interface and the high marsh.
  snapshot_sha256: 71993579caa4fab1d87d0b2ff0a4b45ecf06947150ea9e808fc3aabb07d5feeb
  accessed_at: '2026-12-18T04:12:00.410722Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2329
  locator: Soil respiration Methods, Results and Figure 3
  summary: The infrared instrument measured carbon dioxide concentration change inside
    a dome over bare areas between tall cordgrass stems near low tide during July–August.
    Five observations per long-term bank location were averaged. The experiment compared
    two long-term enriched creeks with two reference creeks in 2011. The dome records
    total gas exchange at the soil surface. The published measurements do not partition
    root and microbial contributions. Figure 3 reports mean fluxes of 4.02 ± 1.05
    and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference creeks,
    respectively. The error bars are standard errors.
  snapshot_sha256: a63fd42f213b6f6bb004b83b108f3ce55a95a8b7c9bb8dbe1cf6a63b5a083084
  accessed_at: '2026-12-18T04:12:00.410722Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creek.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/plum-island-creek-bank-total-soil-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/plum-island-creek-bank-total-soil-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/plum-island-creek-bank-total-soil-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Total surface carbon dioxide flux in the Plum Island creek bank experiment
  outcome: supported
  summary: The infrared instrument measured carbon dioxide concentration change inside
    a dome over bare areas between tall cordgrass stems near low tide during July–August.
    Five observations per long-term bank location were averaged. The experiment compared
    two long-term enriched creeks with two reference creeks in 2011. The dome records
    total gas exchange at the soil surface. The published measurements do not partition
    root and microbial contributions. Figure 3 reports mean fluxes of 4.02 ± 1.05
    and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched and reference creeks,
    respectively. The error bars are standard errors. The four-group test includes
    separate 2012 short-term sites. Its P value does not identify the magnitude of
    the long-term pairwise contrast. The shear measurements are separate.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: plum-island-creek-bank-total-soil-carbon-dioxide
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The graph assigns a whole-soil surface flux to a microbial community process
  description: The dome records total gas exchange at the soil surface. The published
    measurements do not partition root and microbial contributions. Figure 3 reports
    mean fluxes of 4.02 ± 1.05 and 1.77 ± 0.30 µmol CO₂ m⁻² s⁻¹ at the long-term enriched
    and reference creeks, respectively. The error bars are standard errors.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify the measured carbon dioxide efflux from the creek bank as
    an environmental parameter.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the midsummer field means and units in the paper and the existing evidence
    notes.
  - Check the corrected node type against the soil-surface flux measured with the
    infrared dome.
  - Preserve the creek bank shear measurements, the other three graphs and the history.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
limitations:
- The four-group test includes separate 2012 short-term sites. Its P value does not
  identify the magnitude of the long-term pairwise contrast. The shear measurements
  are separate.
- The chamber measurements did not partition biological sources of carbon dioxide.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T102027Z-plum-island-creek-bank-soil-strength
  relationship: Reassesses the type of the carbon dioxide endpoint in this field experiment.
```
