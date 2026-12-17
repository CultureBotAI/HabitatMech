# Review the rainfall treatment, fungal community and litterbag endpoint in Cordillera forest soil

- Review: 20261217T111726Z-cordillera-field-measurement-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:14:00.505528Z
- Finished UTC: 2026-12-17T11:17:26.404979Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The shelters imposed a rainfall treatment. The soil fungal assemblage was characterized by rarefied taxon richness, and the fraction of initial litterbag dry mass lost was a physical measurement. The study did not partition this mass change among microbial activity, faunal activity, leaching and fragmentation.

## Scope And Provenance

The three Cordillera measurement-node roles and the directed predicate for the sampled fungal community.

Selection: One placed field graph on GOLD tropical forest topsoil. The two earlier graphs retain their own primary evidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a8eb8160ff70a08882882cf1c732c3ba23b822e5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.afbd4f90f7 | data/habitats/terrestrial/tropical_forest_soil.yaml | generated | tropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |

## Scientific And Domain Assessments

### Experimental manipulation, sampled microbial community and net litter mass loss

graph: concern. Targets: habitatmech:GOLD.afbd4f90f7.

The shelters imposed a rainfall treatment. The soil fungal assemblage was characterized by rarefied taxon richness, and the fraction of initial litterbag dry mass lost was a physical measurement. The study did not partition this mass change among microbial activity, faunal activity, leaching and fragmentation. The earlier four evidence notes retain the field design, site estimates, null comparisons and independent sampling units. The observed fungal response applies to taxon richness during recovery. The study separately estimated hyphal length and found no detectable treatment difference.

## Findings

### F1: Three Cordillera graph nodes assign the treatment and field measurements to unsuitable categories

minor / open / confirmed; issue key: cordillera-field-measurement-types.

The shelters imposed a rainfall treatment. The soil fungal assemblage was characterized by rarefied taxon richness, and the fraction of initial litterbag dry mass lost was a physical measurement. The study did not partition this mass change among microbial activity, faunal activity, leaching and fragmentation.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the rainfall manipulation as an experimental factor, represent the sampled fungal community with its observed richness, and classify the fractional litterbag dry-mass loss as an environmental parameter.

- Read back the three corrected node types and the richness-specific relationship.
- Preserve the two earlier graphs and all four original numerical evidence notes.
- Verify that the projected change affects only tropical forest soil and reproduce the record from the overlay.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum, EXPERIMENTAL_FACTOR, COMMUNITY, ENVIRONMENTAL_PARAMETER and COMMUNITY_PROCESS | supports | These values distinguish a treatment, a microbial assemblage, a physicochemical measurement and a process performed by a community. |
| E2 | https://doi.org/10.1093/femsec/fiag112; Methods, drought experiment and decomposition; Figures 1F and 2A–B and associated Results | supports | The shelters imposed a rainfall treatment. The soil fungal assemblage was characterized by rarefied taxon richness, and the fraction of initial litterbag dry mass lost was a physical measurement. The study did not partition this mass change among microbial activity, faunal activity, leaching and fragmentation. |
| E3 | 20261217T104503Z-cordillera-tropical-forest-soil-drought; Cordillera field review, A1 and F1 | supports | The review records the climatic treatment, the two elevation-specific fungal richness and dry-mass contrasts, and the limits of attribution. |

## Limits And Additional Notes

- Litterbags measure whole-substrate mass balance. The experiment did not identify the contribution of any one organism or degradation pathway.
- Fungal rarefied richness and hyphal length describe different endpoints. The study found no terminal excess of richness over ambient plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111726Z-cordillera-field-measurement-types
kind: record
repository: CultureBotAI/HabitatMech
title: Review the rainfall treatment, fungal community and litterbag endpoint in Cordillera
  forest soil
started_at: '2026-12-17T11:14:00.505528Z'
finished_at: '2026-12-17T11:17:26.404979Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the authors’ field design, Figures 1F and 2A–B and
    the node definitions in the native schema against the placed graph. A second reader
    independently checked sample standardization and the scope of the litterbag measurement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The shelters imposed a rainfall treatment. The soil fungal assemblage was
  characterized by rarefied taxon richness, and the fraction of initial litterbag
  dry mass lost was a physical measurement. The study did not partition this mass
  change among microbial activity, faunal activity, leaching and fragmentation.
source:
  git_revision: a8eb8160ff70a08882882cf1c732c3ba23b822e5
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tropical_forest_soil.yaml
    sha256: 123ca953cd19d7bdfddde6c8ddfcd273501bb12289ffa7f9503a549e28ee9163
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/tropical_forest_soil.yaml
    sha256: 5109018d298d758063ed8e23119c7667d0fb0eddf0e5d7c1c7d5e22af3a434c1
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261217T104503Z-cordillera-tropical-forest-soil-drought/review.yaml
    sha256: b078588225b1fc18c207949942bab149a430ee7909d827a4ab25d53b970d2658
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.afbd4f90f7
  label: tropical forest soil
  path: data/habitats/terrestrial/tropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: The three Cordillera measurement-node roles and the directed predicate
    for the sampled fungal community.
  selection: One placed field graph on GOLD tropical forest topsoil. The two earlier
    graphs retain their own primary evidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.afbd4f90f7
evidence:
- evidence_id: E1
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum, EXPERIMENTAL_FACTOR, COMMUNITY, ENVIRONMENTAL_PARAMETER
    and COMMUNITY_PROCESS
  summary: These values distinguish a treatment, a microbial assemblage, a physicochemical
    measurement and a process performed by a community.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-17T11:17:26.404979Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiag112
  locator: Methods, drought experiment and decomposition; Figures 1F and 2A–B and
    associated Results
  summary: The shelters imposed a rainfall treatment. The soil fungal assemblage was
    characterized by rarefied taxon richness, and the fraction of initial litterbag
    dry mass lost was a physical measurement. The study did not partition this mass
    change among microbial activity, faunal activity, leaching and fragmentation.
  snapshot_sha256: a5c8efd87e3dd56a38bb2615aa8f7f154167adcfab8a0f4e8091285fdbc63aac
  accessed_at: '2026-12-17T11:17:26.404979Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: 20261217T104503Z-cordillera-tropical-forest-soil-drought
  locator: Cordillera field review, A1 and F1
  summary: The review records the climatic treatment, the two elevation-specific fungal
    richness and dry-mass contrasts, and the limits of attribution.
  snapshot_sha256: b078588225b1fc18c207949942bab149a430ee7909d827a4ab25d53b970d2658
  accessed_at: '2026-12-17T11:17:26.404979Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cordillera-field-measurement-types/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cordillera-field-measurement-types/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cordillera-field-measurement-types/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Experimental manipulation, sampled microbial community and net litter mass
    loss
  outcome: concern
  summary: The shelters imposed a rainfall treatment. The soil fungal assemblage was
    characterized by rarefied taxon richness, and the fraction of initial litterbag
    dry mass lost was a physical measurement. The study did not partition this mass
    change among microbial activity, faunal activity, leaching and fragmentation.
    The earlier four evidence notes retain the field design, site estimates, null
    comparisons and independent sampling units. The observed fungal response applies
    to taxon richness during recovery. The study separately estimated hyphal length
    and found no detectable treatment difference.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: cordillera-field-measurement-types
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Three Cordillera graph nodes assign the treatment and field measurements
    to unsuitable categories
  description: The shelters imposed a rainfall treatment. The soil fungal assemblage
    was characterized by rarefied taxon richness, and the fraction of initial litterbag
    dry mass lost was a physical measurement. The study did not partition this mass
    change among microbial activity, faunal activity, leaching and fragmentation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify the rainfall manipulation as an experimental factor, represent
    the sampled fungal community with its observed richness, and classify the fractional
    litterbag dry-mass loss as an environmental parameter.
  finding_ids:
  - F1
  acceptance_checks:
  - Read back the three corrected node types and the richness-specific relationship.
  - Preserve the two earlier graphs and all four original numerical evidence notes.
  - Verify that the projected change affects only tropical forest soil and reproduce
    the record from the overlay.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Litterbags measure whole-substrate mass balance. The experiment did not identify
  the contribution of any one organism or degradation pathway.
- Fungal rarefied richness and hyphal length describe different endpoints. The study
  found no terminal excess of richness over ambient plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T104503Z-cordillera-tropical-forest-soil-drought
  relationship: Follows up the saved Dominican forest soil field review by correcting
    the semantic categories used for the treatment and two observations.
```
