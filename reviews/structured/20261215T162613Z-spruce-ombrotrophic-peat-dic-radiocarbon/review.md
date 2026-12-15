# Radiocarbon of dissolved inorganic carbon in warmed ombrotrophic bog peat

- Review: 20261215T162613Z-spruce-ombrotrophic-peat-dic-radiocarbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T16:22:03.459825Z
- Finished UTC: 2026-12-15T16:26:13.985867Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two heated enclosures at the SPRUCE S1 ombrotrophic bog, radiocarbon in peat porewater DIC became more depleted over time. The authors reported depletion approaching 50‰ relative to the unheated enclosure at 200 cm.

## Scope And Provenance

One field warming study in bog peat and its measured porewater DIC radiocarbon composition.

Selection: The Minnesota field study sampled porewater from piezometers within the peat at a documented ombrotrophic bog. The measured DIC was dissolved in water collected within the peat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdd860b392 | data/habitats/terrestrial/bog_peat_soil.yaml | generated | bog peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.cdd860b392 | The existing bog peat soil record passed strict validation. |
| candidate-schema | passed | True | habitatmech:GOLD.cdd860b392 | The retained Victor Bog graph and proposed SPRUCE graph passed native overlay validation. |
| projected-strict | passed | True | habitatmech:GOLD.cdd860b392 | Native projection changed just the bog peat soil among 3,218 concepts, preserved the original graph bytes and all paths, and passed strict validation. |

## Scientific And Domain Assessments

### Ombrotrophic bog peat porewater

identity: supported. Targets: habitatmech:GOLD.cdd860b392.

The site and sampled peat compartment fit the material owner. The broader peatland ecosystem, its moss surface, and the historical GOLD organisms are distinct.

### Directly determined DIC radiocarbon depletion

evidence: supported. Targets: habitatmech:GOLD.cdd860b392.

The combined field and analytical evidence establishes a warm-enclosure porewater isotope shift; the approximate maximum applies across compared profiles.

### Independent prior Victor Bog surface-peat experiment

evidence: supported. Targets: habitatmech:GOLD.cdd860b392.

Both the accepted graph and the earlier four-owner finding retain their scope. The new graph adds a separate site and endpoint.

## Findings

### F1: The bog peat soil record lacks the independent SPRUCE porewater isotope response

minor / open / confirmed; issue key: bog-peat-soil-spruce-warming-porewater-dic-radiocarbon.

The existing Victor Bog surface-core experiment is well supported. The SPRUCE field enclosure study measured a different physical quantity in porewater 200 cm below the hollow surface.

## Recommended Actions And Acceptance Checks

### A1

Append the measured SPRUCE peat porewater DIC radiocarbon response to the authoritative bog peat soil overlay.

- Check site, depth datum, treatment plots, ambient CO2 subset and up-to-50-per-mil comparison against Methods and Figure 1.
- Preserve existing graph identifiers, original graph bytes, record mapping, assertions and prior events. Verify one forced canary and new history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bog_peat_soil.yaml; Entire bog peat soil record | supports | The curated GOLD material is peat soil in an ombrotrophic bog, with 31 organism assertions. Its initial graph concerns the response of surface material from one Canadian Victor Bog core to laboratory temperature and headspace treatments. |
| E2 | data/raw/gold_ecosystem_paths.tsv; GOLD node 5621, Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Bog | supports | SPRUCE porewater was collected inside the S1 bog peat column. It is an independent study of the peat soil material. |
| E3 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F28, peat-soil-material-experimental-graph-gaps | supports | The earlier four-owner finding was resolved when the Victor Bog surface peat graph was accepted. No part of that graph or finding needs to change. |
| E4 | https://doi.org/10.1029/2021JG006511; Wilson et al. (2021), sections 2.1–2.3, pp. 3–4 | supports | The S1 site is a perched ombrotrophic bog. In the ambient atmospheric CO2 subset, treatment enclosures 8 and 17 had target warming of +6.75 and +9 °C, respectively. Plot 6 was unheated. Piezometers sampled porewater to 200 cm below the hollow surface. The DIC radiocarbon samples were measured by accelerator mass spectrometry. |
| E5 | https://doi.org/10.1029/2021JG006511; Results section 3.1, p. 6 and Figure 1a–b, p. 7 | supports | The porewater DIC in the two warmest treatment plots became more radiocarbon-depleted over time, approaching up to 50‰ depletion relative to the unheated enclosure at 2 m. The pink line and interval summarize plot 6 across dates. The unenclosed T3F reference is separate. |
| E6 | curation/causal_graphs/bog_peat_soil.yaml; Existing graph bog_peat_preston2012_surface_co2_response and its overlay history | supports | The existing surface-core experiment and its recorded history are preserved as original bytes. The new site, depth and isotope endpoint are independent of this experiment. |

## Limits And Additional Notes

- Only one ambient-CO2 enclosure represented each temperature. Multiple dates and depths characterize within-enclosure variation. Sampling at +6.75 °C was not routine until 2018.
- Figure 1 compares dated heated profiles with smoothed 2014–2020 reference profiles. The reported 50‰ is an approximate upper difference at 2 m, not an exact estimate for each heated plot or date.
- The isotope measurement gives neither a peat carbon-loss flux nor the proportion of old peat respired without additional assumptions. Figure 1c–d includes separately measured pre-treatment solid peat. The graph uses porewater DIC only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T162613Z-spruce-ombrotrophic-peat-dic-radiocarbon
kind: record
repository: CultureBotAI/HabitatMech
title: Radiocarbon of dissolved inorganic carbon in warmed ombrotrophic bog peat
started_at: '2026-12-15T16:22:03.459825Z'
finished_at: '2026-12-15T16:26:13.985867Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original 17-page article, compared the two heated profiles
    and fitted controls in Figure 1 against sections 2 and 3, and compared the target
    with the previously accepted Victor Bog experiment. An independent reader checked
    the profiles, treatment identifiers and comparative scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/bog_peat_soil.yaml
    sha256: 10022cc283d3b7e02edc9b510519f2ca4aa424a49ab6b34f283b49d83d659d9e
    role: target
  - path: data/habitats/terrestrial/peatland.yaml
    sha256: cfbd763d2dd378b42789e65d60f73df64b12a6886219a6788329f6b395d6b4b7
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.cdd860b392
  path: data/habitats/terrestrial/bog_peat_soil.yaml
  label: bog peat soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative bog peat soil causal graph overlay
summary: In two heated enclosures at the SPRUCE S1 ombrotrophic bog, radiocarbon in
  peat porewater DIC became more depleted over time. The authors reported depletion
  approaching 50‰ relative to the unheated enclosure at 200 cm.
scope:
  description: One field warming study in bog peat and its measured porewater DIC
    radiocarbon composition.
  selection: The Minnesota field study sampled porewater from piezometers within the
    peat at a documented ombrotrophic bog. The measured DIC was dissolved in water
    collected within the peat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdd860b392
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/bog_peat_soil.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.cdd860b392
  exit_code: 0
  summary: The existing bog peat soil record passed strict validation.
- check_id: C2
  name: candidate-schema
  command: just validate-causal .temp/spruce-bog-peat/candidate.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.cdd860b392
  exit_code: 0
  summary: The retained Victor Bog graph and proposed SPRUCE graph passed native overlay
    validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/spruce-bog-peat/candidate-record.yaml
  status: passed
  required: true
  target_ids:
  - habitatmech:GOLD.cdd860b392
  exit_code: 0
  summary: Native projection changed just the bog peat soil among 3,218 concepts,
    preserved the original graph bytes and all paths, and passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bog_peat_soil.yaml
  locator: Entire bog peat soil record
  summary: The curated GOLD material is peat soil in an ombrotrophic bog, with 31
    organism assertions. Its initial graph concerns the response of surface material
    from one Canadian Victor Bog core to laboratory temperature and headspace treatments.
  support: supports
  accessed_at: '2026-12-15T16:26:13.957682Z'
  snapshot_sha256: 10022cc283d3b7e02edc9b510519f2ca4aa424a49ab6b34f283b49d83d659d9e
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD node 5621, Environmental > Terrestrial > Soil > Peat > Bog
  summary: SPRUCE porewater was collected inside the S1 bog peat column. It is an
    independent study of the peat soil material.
  support: supports
  accessed_at: '2026-12-15T16:26:13.958067Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F28, peat-soil-material-experimental-graph-gaps
  summary: The earlier four-owner finding was resolved when the Victor Bog surface
    peat graph was accepted. No part of that graph or finding needs to change.
  support: supports
  accessed_at: '2026-12-15T16:26:13.960696Z'
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2021JG006511
  locator: Wilson et al. (2021), sections 2.1–2.3, pp. 3–4
  summary: The S1 site is a perched ombrotrophic bog. In the ambient atmospheric CO2
    subset, treatment enclosures 8 and 17 had target warming of +6.75 and +9 °C, respectively.
    Plot 6 was unheated. Piezometers sampled porewater to 200 cm below the hollow
    surface. The DIC radiocarbon samples were measured by accelerator mass spectrometry.
  support: supports
  accessed_at: '2026-12-15T16:26:13.962859Z'
  snapshot_sha256: dce09e5e430c7e46249bcfe4576f4e7f493d0acbb7d5746e273a328536b4ab9a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2021JG006511
  locator: Results section 3.1, p. 6 and Figure 1a–b, p. 7
  summary: The porewater DIC in the two warmest treatment plots became more radiocarbon-depleted
    over time, approaching up to 50‰ depletion relative to the unheated enclosure
    at 2 m. The pink line and interval summarize plot 6 across dates. The unenclosed
    T3F reference is separate.
  support: supports
  accessed_at: '2026-12-15T16:26:13.972885Z'
  snapshot_sha256: dce09e5e430c7e46249bcfe4576f4e7f493d0acbb7d5746e273a328536b4ab9a
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/bog_peat_soil.yaml
  locator: Existing graph bog_peat_preston2012_surface_co2_response and its overlay
    history
  summary: The existing surface-core experiment and its recorded history are preserved
    as original bytes. The new site, depth and isotope endpoint are independent of
    this experiment.
  support: supports
  accessed_at: '2026-12-15T16:26:13.982907Z'
  snapshot_sha256: a23c45fc0adcd9f702da6ef11906667b78bc9ce03782702f7d93815c0a3e60ec
assessments:
- assessment_id: A1
  area: identity
  topic: Ombrotrophic bog peat porewater
  outcome: supported
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The site and sampled peat compartment fit the material owner. The broader
    peatland ecosystem, its moss surface, and the historical GOLD organisms are distinct.
- assessment_id: A2
  area: evidence
  topic: Directly determined DIC radiocarbon depletion
  outcome: supported
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E4
  - E5
  summary: The combined field and analytical evidence establishes a warm-enclosure
    porewater isotope shift; the approximate maximum applies across compared profiles.
- assessment_id: A3
  area: evidence
  topic: Independent prior Victor Bog surface-peat experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E1
  - E3
  - E6
  summary: Both the accepted graph and the earlier four-owner finding retain their
    scope. The new graph adds a separate site and endpoint.
findings:
- finding_id: F1
  issue_key: bog-peat-soil-spruce-warming-porewater-dic-radiocarbon
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: The bog peat soil record lacks the independent SPRUCE porewater isotope response
  description: The existing Victor Bog surface-core experiment is well supported.
    The SPRUCE field enclosure study measured a different physical quantity in porewater
    200 cm below the hollow surface.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative bog peat soil causal graph overlay
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
actions:
- action_id: A1
  description: Append the measured SPRUCE peat porewater DIC radiocarbon response
    to the authoritative bog peat soil overlay.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative bog peat soil causal graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check site, depth datum, treatment plots, ambient CO2 subset and up-to-50-per-mil
    comparison against Methods and Figure 1.
  - Preserve existing graph identifiers, original graph bytes, record mapping, assertions
    and prior events. Verify one forced canary and new history.
limitations:
- Only one ambient-CO2 enclosure represented each temperature. Multiple dates and
  depths characterize within-enclosure variation. Sampling at +6.75 °C was not routine
  until 2018.
- Figure 1 compares dated heated profiles with smoothed 2014–2020 reference profiles.
  The reported 50‰ is an approximate upper difference at 2 m, not an exact estimate
  for each heated plot or date.
- The isotope measurement gives neither a peat carbon-loss flux nor the proportion
  of old peat respired without additional assumptions. Figure 1c–d includes separately
  measured pre-treatment solid peat. The graph uses porewater DIC only.
```
