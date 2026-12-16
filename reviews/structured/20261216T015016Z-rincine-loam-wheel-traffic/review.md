# Field compaction of Rincine forest loam after wheel traffic

- Review: 20261216T015016Z-rincine-loam-wheel-traffic
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:47:50.237431Z
- Finished UTC: 2026-12-16T01:50:16.012225Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

An unloaded wheeled tractor made five round trips on moist mineral loam at Rincine, central Italy. Soil cores from the tracks had greater mean dry bulk density and lower calculated porosity than the nearby undisturbed moist reference.

## Scope And Provenance

An independent physical comparison in a mixed conifer stand with measured loam texture. Only the moist wheeled treatment and moist control are proposed.

Selection: The authors identify the soil as USDA loam and report its mineral particle-size distribution. This supports an example for the native texture class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002258 | data/habitats/terrestrial/loam.yaml | generated | loam |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record | passed | True | ENVO:00002258 | The maintained loam record passed native validation. |
| Proposed overlay | passed | True | ENVO:00002258 | The overlay retained the accepted incubation and added three field-supported edges. |
| Projected record | passed | True | ENVO:00002258 | The projected record passed strict validation with zero findings. |
| Native projection | passed | True | ENVO:00002258 | One of 3,218 records changed in the proposed full-corpus projection. All paths were stable. The existing graph and history remained intact. |

## Scientific And Domain Assessments

### Field measurement of loam texture

identity: supported. Targets: ENVO:00002258.

Five hydrometer samples from the upper 30 cm placed the mineral soil in the USDA loam class. The graph does not assign the site to a specific archived GOLD or PREGO observation.

### Paired field conditions and two related measurements

evidence: supported. Targets: ENVO:00002258.

The study measured shallow-core dry bulk density and calculated total porosity from it and particle density. The values are mean ± SD for one site. Both rows have different statistical letters between moist treatments.

### Independent field experiment

completeness: supported. Targets: ENVO:00002258.

The field intervention complements the earlier Hangzhou incubation and preserves its interpretation and native event history.

## Findings

### F1: Loam lacks field measurements of soil compaction

minor / open / confirmed; issue key: envo-00002258-rincine-field-compaction.

Cambi and colleagues measured the physical response of an independently identified loam to wheel traffic in Rincine forest. The current loam graph covers a laboratory incubation.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Rincine wheel-traffic graph to the loam overlay.

- Check the site texture, WM/CM table rows, units, calculated porosity and control positioning.
- Check actual forced canary, strict validation, history and byte preservation of the earlier graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/loam.yaml; ENVO definition, source attestations and existing graph | supports | ENVO defines loam by the relative shares of sand, silt and clay. GOLD reports 14 organism assertions and PREGO reports 1,204 taxa. The existing graph concerns an acidic Hangzhou soil incubation. |
| E2 | reviews/structured/20261212T085915Z-loam-dcd-applied-assessment/review.yaml; Applied Hangzhou DCD evidence assessment | supports | The applied assessment accepted the Hangzhou laboratory graph with stated limitations and recorded no open findings. |
| E3 | https://doi.org/10.3832/ifor1382-008; Study area, particle-size analysis and Results | supports | The Rincine study reports USDA loam in the mineral surface soil. Five samples from the upper 30 cm gave mean particle fractions of 50.9% sand, 38.9% silt and 10.2% clay. |
| E4 | https://doi.org/10.3832/ifor1382-008; Experimental design and measurements, Equation 1, Table 1 WM and CM | supports | After five unloaded wheeled tractor round trips, mean bulk density in moist wheel tracks was 1.02 ± 0.17 g/cm³. Nearby undisturbed moist soil sampled before traffic had 0.77 ± 0.11 g/cm³. Calculated porosity was 62 ± 7% and 71 ± 4%, respectively. Table 1 reports standard deviations. |
| E5 | https://doi.org/10.3832/ifor1382-008; Methods, plot allocation and core sampling | supports | Each of three study areas contained four plots. Each plot had a wheeled and tracked trail, and half the plots were trafficked under moist conditions. The authors took five shallow volume cores per trail after litter removal. The 30 off-track controls were sampled 2 m from the tracks before traffic. |

## Limits And Additional Notes

- Five cores from a trail are subsamples. The described assignment implies six moist wheeled trails. A separate Methods statement gives an incompatible trail count, and the authors do not give the number of moist controls separately.
- The original Methods cite Kruskal–Wallis for bulk density while the table caption describes Tukey groups. The graph gives the means and dispersion without attributing an exact pairwise p-value.
- The field comparison concerns one forest site under moist conditions. Texture and moisture were not independently manipulated in this contrast.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T015016Z-rincine-loam-wheel-traffic
kind: record
repository: CultureBotAI/HabitatMech
title: Field compaction of Rincine forest loam after wheel traffic
started_at: '2026-12-16T01:47:50.237431Z'
finished_at: '2026-12-16T01:50:16.012225Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original paper and checked the native target
    and curation inputs. A second curator independently checked the field design,
    particle fractions, Table 1 means and porosity derivation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: An unloaded wheeled tractor made five round trips on moist mineral loam at
  Rincine, central Italy. Soil cores from the tracks had greater mean dry bulk density
  and lower calculated porosity than the nearby undisturbed moist reference.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/loam.yaml
    sha256: 3693d6a16369a3eaced761668a250bcca362cdc5834b26670c9191e5c984c348
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/loam.yaml
    sha256: 995eb1e4a3bc069f4f42970ef6c11aa309e8fa721e14e59685b2e72eb1008f5d
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261212T085915Z-loam-dcd-applied-assessment/review.yaml
    sha256: abe18ab934178b362a4be0341433e7869f44147b446b401fced0eb5e098fdce0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002258
  label: loam
  path: data/habitats/terrestrial/loam.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam.yaml
    role: Loam causal graph overlay
scope:
  description: An independent physical comparison in a mixed conifer stand with measured
    loam texture. Only the moist wheeled treatment and moist control are proposed.
  selection: The authors identify the soil as USDA loam and report its mineral particle-size
    distribution. This supports an example for the native texture class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002258
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/loam.yaml
  locator: ENVO definition, source attestations and existing graph
  accessed_at: '2026-12-16T01:50:16.012225Z'
  support: supports
  summary: ENVO defines loam by the relative shares of sand, silt and clay. GOLD reports
    14 organism assertions and PREGO reports 1,204 taxa. The existing graph concerns
    an acidic Hangzhou soil incubation.
  snapshot_sha256: 995eb1e4a3bc069f4f42970ef6c11aa309e8fa721e14e59685b2e72eb1008f5d
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T085915Z-loam-dcd-applied-assessment/review.yaml
  locator: Applied Hangzhou DCD evidence assessment
  accessed_at: '2026-12-16T01:50:16.012225Z'
  support: supports
  summary: The applied assessment accepted the Hangzhou laboratory graph with stated
    limitations and recorded no open findings.
  snapshot_sha256: abe18ab934178b362a4be0341433e7869f44147b446b401fced0eb5e098fdce0
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3832/ifor1382-008
  locator: Study area, particle-size analysis and Results
  accessed_at: '2026-12-16T01:50:16.012225Z'
  support: supports
  summary: The Rincine study reports USDA loam in the mineral surface soil. Five samples
    from the upper 30 cm gave mean particle fractions of 50.9% sand, 38.9% silt and
    10.2% clay.
  snapshot_sha256: d7c5831e47807bb667e8c30b56fcd23e56b72956a0b668e6a8d703aa55d0de0a
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3832/ifor1382-008
  locator: Experimental design and measurements, Equation 1, Table 1 WM and CM
  accessed_at: '2026-12-16T01:50:16.012225Z'
  support: supports
  summary: After five unloaded wheeled tractor round trips, mean bulk density in moist
    wheel tracks was 1.02 ± 0.17 g/cm³. Nearby undisturbed moist soil sampled before
    traffic had 0.77 ± 0.11 g/cm³. Calculated porosity was 62 ± 7% and 71 ± 4%, respectively.
    Table 1 reports standard deviations.
  snapshot_sha256: d7c5831e47807bb667e8c30b56fcd23e56b72956a0b668e6a8d703aa55d0de0a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3832/ifor1382-008
  locator: Methods, plot allocation and core sampling
  accessed_at: '2026-12-16T01:50:16.012225Z'
  support: supports
  summary: Each of three study areas contained four plots. Each plot had a wheeled
    and tracked trail, and half the plots were trafficked under moist conditions.
    The authors took five shallow volume cores per trail after litter removal. The
    30 off-track controls were sampled 2 m from the tracks before traffic.
  snapshot_sha256: d7c5831e47807bb667e8c30b56fcd23e56b72956a0b668e6a8d703aa55d0de0a
checks:
- check_id: C1
  name: Original record
  command: just validate data/habitats/terrestrial/loam.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: The maintained loam record passed native validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/rincine/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: The overlay retained the accepted incubation and added three field-supported
    edges.
- check_id: C3
  name: Projected record
  command: just validate-strict .temp/rincine/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: The projected record passed strict validation with zero findings.
- check_id: C4
  name: Native projection
  command: python .temp/rincine/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: One of 3,218 records changed in the proposed full-corpus projection. All
    paths were stable. The existing graph and history remained intact.
assessments:
- assessment_id: A1
  area: identity
  topic: Field measurement of loam texture
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E1
  - E3
  summary: Five hydrometer samples from the upper 30 cm placed the mineral soil in
    the USDA loam class. The graph does not assign the site to a specific archived
    GOLD or PREGO observation.
- assessment_id: A2
  area: evidence
  topic: Paired field conditions and two related measurements
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The study measured shallow-core dry bulk density and calculated total porosity
    from it and particle density. The values are mean ± SD for one site. Both rows
    have different statistical letters between moist treatments.
- assessment_id: A3
  area: completeness
  topic: Independent field experiment
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The field intervention complements the earlier Hangzhou incubation and
    preserves its interpretation and native event history.
findings:
- finding_id: F1
  issue_key: envo-00002258-rincine-field-compaction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Loam lacks field measurements of soil compaction
  description: Cambi and colleagues measured the physical response of an independently
    identified loam to wheel traffic in Rincine forest. The current loam graph covers
    a laboratory incubation.
  target_ids:
  - ENVO:00002258
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam.yaml
    role: Loam causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the Rincine wheel-traffic graph to the loam overlay.
  target_ids:
  - ENVO:00002258
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam.yaml
    role: Loam causal graph overlay
  acceptance_checks:
  - Check the site texture, WM/CM table rows, units, calculated porosity and control
    positioning.
  - Check actual forced canary, strict validation, history and byte preservation of
    the earlier graph.
limitations:
- Five cores from a trail are subsamples. The described assignment implies six moist
  wheeled trails. A separate Methods statement gives an incompatible trail count,
  and the authors do not give the number of moist controls separately.
- The original Methods cite Kruskal–Wallis for bulk density while the table caption
  describes Tukey groups. The graph gives the means and dispersion without attributing
  an exact pairwise p-value.
- The field comparison concerns one forest site under moist conditions. Texture and
  moisture were not independently manipulated in this contrast.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T085915Z-loam-dcd-applied-assessment
  relationship: Prior applied review of the independent Hangzhou incubation on this
    same loam record.
```
