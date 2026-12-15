# Field collection and culture evidence in three cryoconite graph placements

- Review: 20261215T105501Z-cryoconite-study-designs
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:52:00Z
- Finished UTC: 2026-12-15T10:55:01Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four source-type fields need correction across three records. The authors tested mineral addition in cyanobacterial cultures and independently documented where they collected the source material.

## Scope And Provenance

Study types attached to the Wejnerowski et al. granulation experiment and its field provenance.

Selection: All three maintained habitat overlays citing DOI 10.1111/jpy.13372 at the inspected revision. The overlay search included hidden and ignored files.
Coverage: partial; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000038 | data/habitats/terrestrial/cryoconite_deposit.yaml | generated | cryoconite deposit |
| habitatmech:GOLD.2e404ba6a0 | data/habitats/terrestrial/cryoconite.yaml | generated | glacier cryoconite environment |
| ENVO:00000133 | data/habitats/terrestrial/glacier.yaml | generated | glacier |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Compare maintained graphs with generated records | passed | True | ENVO:03000038, habitatmech:GOLD.2e404ba6a0, ENVO:00000133 | Compared the complete parsed graph lists for all three targets. Each generated graph equals its maintained overlay. |

## Scientific And Domain Assessments

### Study design by claim

evidence: concern. Targets: ENVO:03000038, habitatmech:GOLD.2e404ba6a0, ENVO:00000133.

Classify the shared treatment response as an in vitro experiment and the glacier component observation as field sampling.

### Experiment independence and source provenance

scope: supported. Targets: ENVO:03000038, habitatmech:GOLD.2e404ba6a0, ENVO:00000133.

The derivation edges combine field collection with laboratory isolation and experimental setup. Their conditional notes preserve this mixed provenance. One experimental dataset supplies three habitat placements.

## Findings

### F1: Three representations of one culture experiment use inconsistent study types

minor / open / confirmed; issue key: wejnerowski-cryoconite-mineral-response-culture-design.

The mineral-response edge has OTHER on both cryoconite records and LABORATORY on the glacier record. The experiment was conducted in culture wells, which meets the more specific local IN_VITRO definition. Two evidence notes still identify OTHER as the laboratory classification.

### F2: The glacier component edge omits the field sampling design

minor / open / confirmed; issue key: wejnerowski-glacier-cryoconite-field-provenance-design.

The glacier-to-cryoconite edge cites the collection of material from glacier surfaces. Its OTHER entry obscures a documented FIELD_STUDY observation.

## Recommended Actions And Acceptance Checks

### R1

Use IN_VITRO on each culture response and remove the obsolete classification sentence from both cryoconite notes. Use FIELD_STUDY on the glacier sampling edge.

- Keep all stable graph, node and edge identifiers and the paired water comparator.
- Verify the matched projections for all three owners and confirm the independent experiment count remains one.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1111/jpy.13372; Accepted manuscript, strain isolation and sampling, lines 134–151, and Figure 1 | supports | The authors collected cryoconite on glacier surfaces and brought it to the laboratory. The collection sites establish the glacier-to-deposit link. |
| E2 | DOI:10.1111/jpy.13372; Accepted manuscript, experimental design, statistical analysis, substrate results, and Figure 3 | supports | The authors compared cultures supplied with mineral material with water-only cultures in wells. They scored granules and mats separately and modeled the probability of granule formation. All three graph placements derive their response from these same cultures. |
| E3 | docs/EVIDENCE_ASSESSMENT.md; Study and data-source values | supports | The local vocabulary distinguishes sampling in a natural system from an experiment conducted in culture. Its definition of IN_VITRO explicitly includes cultures. |
| E4 | curation/causal_graphs/cryoconite_deposit.yaml; Evidence items for Wejnerowski et al. (2023) | supports | The maintained graph for cryoconite deposit and the generated record carry identical edges. The source-type fields on the treatment response describe one shared experiment. |
| E5 | curation/causal_graphs/cryoconite.yaml; Evidence items for Wejnerowski et al. (2023) | supports | The maintained graph for glacier cryoconite environment and the generated record carry identical edges. The source-type fields on the treatment response describe one shared experiment. |
| E6 | curation/causal_graphs/glacier.yaml; Evidence items for Wejnerowski et al. (2023) | supports | The maintained graph for glacier and the generated record carry identical edges. The source-type fields on the treatment response describe one shared experiment. |

## Limits And Additional Notes

- The experiment measures granule formation in derived cultures. Extrapolation to glacier-scale or in situ rates would require additional evidence.
- The open rock-glacier synonym finding concerns habitat identity and remains outside this assessment. The previous endpoint, placement and source decisions retain their existing dispositions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T105501Z-cryoconite-study-designs
kind: batch
repository: CultureBotAI/HabitatMech
title: Field collection and culture evidence in three cryoconite graph placements
started_at: '2026-12-15T10:52:00Z'
finished_at: '2026-12-15T10:55:01Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same curation session reassessed study design at each edge
    against the primary study and the current native vocabulary.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: Four source-type fields need correction across three records. The authors
  tested mineral addition in cyanobacterial cultures and independently documented
  where they collected the source material.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/cryoconite.yaml
    sha256: adea0833fa824569e71c36ef1eacc881cf2bef042d0a49a35ffadf3a790a225d
    role: context
  - path: curation/causal_graphs/cryoconite_deposit.yaml
    sha256: 9d8aa2dc2be5acc3451de98b499fbc4003c570d68c4f263095d9b6fdd5da5878
    role: context
  - path: curation/causal_graphs/glacier.yaml
    sha256: c70f273c319d74ce6c9a92f3bc4c98a4a4c6dc2c08db314343ce9b85fcaf0836
    role: context
  - path: data/habitats/terrestrial/cryoconite.yaml
    sha256: d906bf824c6d61e90ddaa23aea25dd38a26cd51c3c3c7b6652acfce554cd6b40
    role: target
  - path: data/habitats/terrestrial/cryoconite_deposit.yaml
    sha256: 584dac4419d5c67df5b023071b2ea06bba6d8fac215afe8a3888ce2263298621
    role: target
  - path: data/habitats/terrestrial/glacier.yaml
    sha256: 6c59c36a31c6e2f1d41238ef1067b19e5994e9918236dc081fc11b426e2fe884
    role: target
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
  - path: reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
    sha256: 0fe2762db44b2455d69ec7bd158b46b8b86b7e3889c39fe4692d36da3fd6d2c2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:03000038
  label: cryoconite deposit
  kind: generated
  record_class: HabitatRecord
  path: data/habitats/terrestrial/cryoconite_deposit.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained causal graph
- target_id: habitatmech:GOLD.2e404ba6a0
  label: glacier cryoconite environment
  kind: generated
  record_class: HabitatRecord
  path: data/habitats/terrestrial/cryoconite.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite.yaml
    role: Maintained causal graph
- target_id: ENVO:00000133
  label: glacier
  kind: generated
  record_class: HabitatRecord
  path: data/habitats/terrestrial/glacier.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Maintained causal graph
scope:
  description: Study types attached to the Wejnerowski et al. granulation experiment
    and its field provenance.
  selection: All three maintained habitat overlays citing DOI 10.1111/jpy.13372 at
    the inspected revision. The overlay search included hidden and ignored files.
  coverage: partial
  population_size: 3
  reviewed_target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000133
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1111/jpy.13372
  locator: Accepted manuscript, strain isolation and sampling, lines 134–151, and
    Figure 1
  summary: The authors collected cryoconite on glacier surfaces and brought it to
    the laboratory. The collection sites establish the glacier-to-deposit link.
  accessed_at: '2026-12-15T10:55:01Z'
  support: supports
  snapshot_sha256: 4359b28612f61da292e02943fe3424943805fbe6884a0a85b47c42aea53851aa
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/jpy.13372
  locator: Accepted manuscript, experimental design, statistical analysis, substrate
    results, and Figure 3
  summary: The authors compared cultures supplied with mineral material with water-only
    cultures in wells. They scored granules and mats separately and modeled the probability
    of granule formation. All three graph placements derive their response from these
    same cultures.
  accessed_at: '2026-12-15T10:55:01Z'
  support: supports
  snapshot_sha256: 4359b28612f61da292e02943fe3424943805fbe6884a0a85b47c42aea53851aa
- evidence_id: E3
  kind: authority
  reference: docs/EVIDENCE_ASSESSMENT.md
  locator: Study and data-source values
  summary: The local vocabulary distinguishes sampling in a natural system from an
    experiment conducted in culture. Its definition of IN_VITRO explicitly includes
    cultures.
  accessed_at: '2026-12-15T10:55:01Z'
  support: supports
  snapshot_sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
- evidence_id: E4
  kind: record_content
  reference: curation/causal_graphs/cryoconite_deposit.yaml
  locator: Evidence items for Wejnerowski et al. (2023)
  summary: The maintained graph for cryoconite deposit and the generated record carry
    identical edges. The source-type fields on the treatment response describe one
    shared experiment.
  accessed_at: '2026-12-15T10:55:01Z'
  support: supports
  snapshot_sha256: 9d8aa2dc2be5acc3451de98b499fbc4003c570d68c4f263095d9b6fdd5da5878
- evidence_id: E5
  kind: record_content
  reference: curation/causal_graphs/cryoconite.yaml
  locator: Evidence items for Wejnerowski et al. (2023)
  summary: The maintained graph for glacier cryoconite environment and the generated
    record carry identical edges. The source-type fields on the treatment response
    describe one shared experiment.
  accessed_at: '2026-12-15T10:55:01Z'
  support: supports
  snapshot_sha256: adea0833fa824569e71c36ef1eacc881cf2bef042d0a49a35ffadf3a790a225d
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/glacier.yaml
  locator: Evidence items for Wejnerowski et al. (2023)
  summary: The maintained graph for glacier and the generated record carry identical
    edges. The source-type fields on the treatment response describe one shared experiment.
  accessed_at: '2026-12-15T10:55:01Z'
  support: supports
  snapshot_sha256: c70f273c319d74ce6c9a92f3bc4c98a4a4c6dc2c08db314343ce9b85fcaf0836
checks:
- check_id: C1
  name: Compare maintained graphs with generated records
  required: true
  status: passed
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000133
  summary: Compared the complete parsed graph lists for all three targets. Each generated
    graph equals its maintained overlay.
  evidence_ids:
  - E4
  - E5
  - E6
assessments:
- assessment_id: A1
  area: evidence
  topic: Study design by claim
  outcome: concern
  summary: Classify the shared treatment response as an in vitro experiment and the
    glacier component observation as field sampling.
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000133
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A2
  area: scope
  topic: Experiment independence and source provenance
  outcome: supported
  summary: The derivation edges combine field collection with laboratory isolation
    and experimental setup. Their conditional notes preserve this mixed provenance.
    One experimental dataset supplies three habitat placements.
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000133
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: wejnerowski-cryoconite-mineral-response-culture-design
  title: Three representations of one culture experiment use inconsistent study types
  description: The mineral-response edge has OTHER on both cryoconite records and
    LABORATORY on the glacier record. The experiment was conducted in culture wells,
    which meets the more specific local IN_VITRO definition. Two evidence notes still
    identify OTHER as the laboratory classification.
  category: evidence
  severity: minor
  certainty: confirmed
  status: open
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000133
  field_paths:
  - causal_graphs.edges.evidence.evidence_source
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite.yaml
    role: Maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Maintained causal graph
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E6
- finding_id: F2
  issue_key: wejnerowski-glacier-cryoconite-field-provenance-design
  title: The glacier component edge omits the field sampling design
  description: The glacier-to-cryoconite edge cites the collection of material from
    glacier surfaces. Its OTHER entry obscures a documented FIELD_STUDY observation.
  category: evidence
  severity: minor
  certainty: confirmed
  status: open
  target_ids:
  - ENVO:00000133
  field_paths:
  - causal_graphs.edges.evidence.evidence_source
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Maintained causal graph
  evidence_ids:
  - E1
  - E3
  - E6
actions:
- action_id: R1
  description: Use IN_VITRO on each culture response and remove the obsolete classification
    sentence from both cryoconite notes. Use FIELD_STUDY on the glacier sampling edge.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite.yaml
    role: Maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier.yaml
    role: Maintained causal graph
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep all stable graph, node and edge identifiers and the paired water comparator.
  - Verify the matched projections for all three owners and confirm the independent
    experiment count remains one.
limitations:
- The experiment measures granule formation in derived cultures. Extrapolation to
  glacier-scale or in situ rates would require additional evidence.
- The open rock-glacier synonym finding concerns habitat identity and remains outside
  this assessment. The previous endpoint, placement and source decisions retain their
  existing dispositions.
links:
- https://doi.org/10.1111/jpy.13372
```
