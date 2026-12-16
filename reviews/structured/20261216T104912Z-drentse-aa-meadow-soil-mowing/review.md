# Machine-managed reserve meadow soils had less pore air after 38 years of annual hay cutting

- Review: 20261216T104912Z-drentse-aa-meadow-soil-mowing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:47:21.310178Z
- Finished UTC: 2026-12-16T10:49:12.435189Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two reserve meadows, soil under machine cutting and hay removal had a smaller estimated air-filled pore fraction than soil managed by hand. Redox potential was also lower in the organic field at both 5 and 10 cm depth.

## Scope And Provenance

At Loefvledder in the Drentsche Aa nature reserve in the Netherlands, Schrama and colleagues compared annual July mowing and hay removal by machine with cutting by hand using a petrol scythe and raking by hand. The treatments started in 1972 in two wet meadow fields, one with an organic topsoil and one with sandy soil.

Selection: The habitat represents meadow soil within a designated reserve. The paper documents the protected status of both hay fields and identifies the physical sampling compartments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c2022a596f | data/habitats/terrestrial/meadow__e0d5e5ec.yaml | generated | nature reserve meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |

## Scientific And Domain Assessments

### Soil pore air and redox potential under long-term hay management in two nature reserve meadows

evidence: supported. Targets: habitatmech:GOLD.c2022a596f.

At Loefvledder in the Drentsche Aa nature reserve in the Netherlands, Schrama and colleagues compared annual July mowing and hay removal by machine with cutting by hand using a petrol scythe and raking by hand. The treatments started in 1972 in two wet meadow fields, one with an organic topsoil and one with sandy soil. After 38 years, the air-filled pore fraction estimated from the change in core volume under standardized compression averaged 11.0% in the machine-managed and 21.3% in the hand-managed organic soil. In the sandy field the corresponding means were 17.7% and 23.2%. Both within-field comparisons had P below 0.001 (Table 1). At 5 cm below the surface of the organic field the machine-managed and hand-managed plots had mean redox potentials of 322.5 and 431.2 mV. At 10 cm the means were 271.4 and 416.1 mV. The contrasts at both depths were significant in the organic field. The sandy field showed no significant redox contrast at either depth (Table 1). Only one field of each soil type was studied. Differences between the fields also include their agricultural histories. Redox readings describe the sampling occasion. The authors used a core-compression proxy for air-filled porosity and found no significant bulk-density difference between mowing regimes in either field.

## Findings

### F1: Long-term hay management in reserve meadows was compared using soil cores and in situ redox measurements

minor / open / confirmed; issue key: drentse-aa-meadow-soil-mowing.

At Loefvledder in the Drentsche Aa nature reserve in the Netherlands, Schrama and colleagues compared annual July mowing and hay removal by machine with cutting by hand using a petrol scythe and raking by hand. The treatments started in 1972 in two wet meadow fields, one with an organic topsoil and one with sandy soil. After 38 years, the air-filled pore fraction estimated from the change in core volume under standardized compression averaged 11.0% in the machine-managed and 21.3% in the hand-managed organic soil. In the sandy field the corresponding means were 17.7% and 23.2%. Both within-field comparisons had P below 0.001 (Table 1). At 5 cm below the surface of the organic field the machine-managed and hand-managed plots had mean redox potentials of 322.5 and 431.2 mV. At 10 cm the means were 271.4 and 416.1 mV. The contrasts at both depths were significant in the organic field. The sandy field showed no significant redox contrast at either depth (Table 1). Only one field of each soil type was studied. Differences between the fields also include their agricultural histories. Redox readings describe the sampling occasion. The authors used a core-compression proxy for air-filled porosity and found no significant bulk-density difference between mowing regimes in either field.

## Recommended Actions And Acceptance Checks

### ACT1

Add the comparison of annual mowing and hay removal with separate soil pore-air and field redox observations.

- Verify that both meadows were in the reserve and check the full mowing and hay removal regimes.
- Compare the field-specific pore fractions and depth-specific redox values in Table 1 with the methods and results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/meadow__e0d5e5ec.yaml; Native identity and source attestation | supports | The habitat represents meadow soil within a designated reserve. The paper documents the protected status of both hay fields and identifies the physical sampling compartments. |
| E2 | https://doi.org/10.1007/s11104-012-1435-9; Study site and treatments, methods on soil physical properties and redox, Table 1 on page 407, and Results on soil properties. | supports | The study sampled two reserve fields after 38 years of contrasting hay management and reports porosity, bulk density and redox separately by field and treatment. |

## Limits And Additional Notes

- Only one field of each soil type was studied. Differences between the fields also include their agricultural histories. Redox readings describe the sampling occasion. The authors used a core-compression proxy for air-filled porosity and found no significant bulk-density difference between mowing regimes in either field.
- Cutting and removing the hay were managed together. The measurements do not identify the independent contribution of the mower, hay removal, vegetation shifts or wheel passes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T104912Z-drentse-aa-meadow-soil-mowing
kind: record
repository: CultureBotAI/HabitatMech
title: Machine-managed reserve meadow soils had less pore air after 38 years of annual
  hay cutting
started_at: '2026-12-16T10:47:21.310178Z'
finished_at: '2026-12-16T10:49:12.435189Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the machine and hand operations together, read field-specific
    comparisons from Table 1, and verified the physical meaning of the porosity proxy
    and the redox depths.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In two reserve meadows, soil under machine cutting and hay removal had a
  smaller estimated air-filled pore fraction than soil managed by hand. Redox potential
  was also lower in the organic field at both 5 and 10 cm depth.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: 7d2143c0be75cd6c214c429a6c81a7c0f1d9318991cbb1a335d634c8cd8d0534
    role: target
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.c2022a596f
  label: nature reserve meadow soil
  path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
scope:
  description: At Loefvledder in the Drentsche Aa nature reserve in the Netherlands,
    Schrama and colleagues compared annual July mowing and hay removal by machine
    with cutting by hand using a petrol scythe and raking by hand. The treatments
    started in 1972 in two wet meadow fields, one with an organic topsoil and one
    with sandy soil.
  selection: The habitat represents meadow soil within a designated reserve. The paper
    documents the protected status of both hay fields and identifies the physical
    sampling compartments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c2022a596f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  locator: Native identity and source attestation
  summary: The habitat represents meadow soil within a designated reserve. The paper
    documents the protected status of both hay fields and identifies the physical
    sampling compartments.
  snapshot_sha256: 7d2143c0be75cd6c214c429a6c81a7c0f1d9318991cbb1a335d634c8cd8d0534
  accessed_at: '2026-12-16T10:49:12.435189Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-012-1435-9
  locator: Study site and treatments, methods on soil physical properties and redox,
    Table 1 on page 407, and Results on soil properties.
  summary: The study sampled two reserve fields after 38 years of contrasting hay
    management and reports porosity, bulk density and redox separately by field and
    treatment.
  snapshot_sha256: 21897f597fc56ca79dd4dffe6299815a6f69ecdd04a04deb616784ce50d2b2ab
  accessed_at: '2026-12-16T10:49:12.435189Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/drentse-aa-meadow-soil-mowing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/drentse-aa-meadow-soil-mowing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/drentse-aa-meadow-soil-mowing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil pore air and redox potential under long-term hay management in two nature
    reserve meadows
  outcome: supported
  summary: At Loefvledder in the Drentsche Aa nature reserve in the Netherlands, Schrama
    and colleagues compared annual July mowing and hay removal by machine with cutting
    by hand using a petrol scythe and raking by hand. The treatments started in 1972
    in two wet meadow fields, one with an organic topsoil and one with sandy soil.
    After 38 years, the air-filled pore fraction estimated from the change in core
    volume under standardized compression averaged 11.0% in the machine-managed and
    21.3% in the hand-managed organic soil. In the sandy field the corresponding means
    were 17.7% and 23.2%. Both within-field comparisons had P below 0.001 (Table 1).
    At 5 cm below the surface of the organic field the machine-managed and hand-managed
    plots had mean redox potentials of 322.5 and 431.2 mV. At 10 cm the means were
    271.4 and 416.1 mV. The contrasts at both depths were significant in the organic
    field. The sandy field showed no significant redox contrast at either depth (Table
    1). Only one field of each soil type was studied. Differences between the fields
    also include their agricultural histories. Redox readings describe the sampling
    occasion. The authors used a core-compression proxy for air-filled porosity and
    found no significant bulk-density difference between mowing regimes in either
    field.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: drentse-aa-meadow-soil-mowing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Long-term hay management in reserve meadows was compared using soil cores
    and in situ redox measurements
  description: At Loefvledder in the Drentsche Aa nature reserve in the Netherlands,
    Schrama and colleagues compared annual July mowing and hay removal by machine
    with cutting by hand using a petrol scythe and raking by hand. The treatments
    started in 1972 in two wet meadow fields, one with an organic topsoil and one
    with sandy soil. After 38 years, the air-filled pore fraction estimated from the
    change in core volume under standardized compression averaged 11.0% in the machine-managed
    and 21.3% in the hand-managed organic soil. In the sandy field the corresponding
    means were 17.7% and 23.2%. Both within-field comparisons had P below 0.001 (Table
    1). At 5 cm below the surface of the organic field the machine-managed and hand-managed
    plots had mean redox potentials of 322.5 and 431.2 mV. At 10 cm the means were
    271.4 and 416.1 mV. The contrasts at both depths were significant in the organic
    field. The sandy field showed no significant redox contrast at either depth (Table
    1). Only one field of each soil type was studied. Differences between the fields
    also include their agricultural histories. Redox readings describe the sampling
    occasion. The authors used a core-compression proxy for air-filled porosity and
    found no significant bulk-density difference between mowing regimes in either
    field.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the comparison of annual mowing and hay removal with separate soil
    pore-air and field redox observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that both meadows were in the reserve and check the full mowing and hay
    removal regimes.
  - Compare the field-specific pore fractions and depth-specific redox values in Table
    1 with the methods and results.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
limitations:
- Only one field of each soil type was studied. Differences between the fields also
  include their agricultural histories. Redox readings describe the sampling occasion.
  The authors used a core-compression proxy for air-filled porosity and found no significant
  bulk-density difference between mowing regimes in either field.
- Cutting and removing the hay were managed together. The measurements do not identify
  the independent contribution of the mower, hay removal, vegetation shifts or wheel
  passes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The earlier assessment covers a protected meadow nitrogen-addition
    study. The Dutch management comparison measures soil physical properties and electrode
    potentials.
```
