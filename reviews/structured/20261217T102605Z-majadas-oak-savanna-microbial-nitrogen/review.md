# Recovery of added nitrogen in microbial biomass in Spanish oak savanna soil

- Review: 20261217T102605Z-majadas-oak-savanna-microbial-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:23:42.912104Z
- Finished UTC: 2026-12-17T10:26:05.748875Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across a year, the estimated microbial fraction retained a declining share of the tracer recovered in oak savanna soil. Fertilizer areas differed in open pasture. No difference was detected under the oak canopies.

## Scope And Provenance

Surface soil in one grazed holm oak savanna in Spain.

Selection: Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak canopies within a grazed savanna near Majadas de Tiétar, Spain.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c6098a27c408d2b3a22269c2f302519e6c7afb94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.65d0d2b2f2 | data/habitats/terrestrial/oak_savanna.yaml | generated | oak savanna soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.65d0d2b2f2 | The native validation passed. |

## Scientific And Domain Assessments

### Recovery of tracer nitrogen in microbial biomass

evidence: supported. Targets: habitatmech:GOLD.65d0d2b2f2.

Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak canopies within a grazed savanna near Majadas de Tiétar, Spain. Researchers added nitrogen-15 tracer to the field plots and measured recovery in chloroform-labile microbial nitrogen relative to the excess tracer recovered in bulk soil from the same plot. Across habitats and fertilizer regimes, the microbial fraction contained 24 ± 9% of the soil tracer after one day and 10.8 ± 2% after one year (mean ± SE). In open pasture, the microbial share of soil tracer was greater in the nitrogen-only area than in the nitrogen-plus-phosphorus area across sampling campaigns. Each regime occupied one field half. Under the oak canopy, the corresponding fertilizer contrast showed no detectable difference in microbial tracer recovery. The habitat-by-treatment interaction had P &lt; 0.05.

## Findings

### F1: The Majadas study distinguishes microbial tracer recovery in pasture soil and soil under oaks

minor / open / confirmed; issue key: majadas-oak-savanna-microbial-nitrogen.

Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak canopies within a grazed savanna near Majadas de Tiétar, Spain. Researchers added nitrogen-15 tracer to the field plots and measured recovery in chloroform-labile microbial nitrogen relative to the excess tracer recovered in bulk soil from the same plot. Across habitats and fertilizer regimes, the microbial fraction contained 24 ± 9% of the soil tracer after one day and 10.8 ± 2% after one year (mean ± SE). In open pasture, the microbial share of soil tracer was greater in the nitrogen-only area than in the nitrogen-plus-phosphorus area across sampling campaigns. Each regime occupied one field half. Under the oak canopy, the corresponding fertilizer contrast showed no detectable difference in microbial tracer recovery. The habitat-by-treatment interaction had P &lt; 0.05.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field tracer results with separate canopy and open-pasture comparisons.

- Verify site and soil depth.
- Check the isotope denominator, plot layout and sampling dates.
- Regenerate and compare all previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oak_savanna.yaml; Native identity and source attestation | supports | Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak canopies within a grazed savanna near Majadas de Tiétar, Spain. |
| E2 | https://doi.org/10.1002/ecs2.2921; Site, Figure 1 and soil sampling, pp. 3–5 | supports | Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak canopies within a grazed savanna near Majadas de Tiétar, Spain. |
| E3 | https://doi.org/10.1002/ecs2.2921; Tracer experiment and label recovery calculations, pp. 3–6 | supports | Researchers added nitrogen-15 tracer to the field plots and measured recovery in chloroform-labile microbial nitrogen relative to the excess tracer recovered in bulk soil from the same plot. |
| E4 | https://doi.org/10.1002/ecs2.2921; Microbial tracer recovery, p. 9 | supports | Across habitats and fertilizer regimes, the microbial fraction contained 24 ± 9% of the soil tracer after one day and 10.8 ± 2% after one year (mean ± SE). |
| E5 | https://doi.org/10.1002/ecs2.2921; Figure 4 and results, pp. 9–10 | supports | In open pasture, the microbial share of soil tracer was greater in the nitrogen-only area than in the nitrogen-plus-phosphorus area across sampling campaigns. Each regime occupied one field half. |
| E6 | https://doi.org/10.1002/ecs2.2921; Figure 4 and results, pp. 9–10 | supports | Under the oak canopy, the corresponding fertilizer contrast showed no detectable difference in microbial tracer recovery. The habitat-by-treatment interaction had P &lt; 0.05. |

## Limits And Additional Notes

- One field half received each fertilizer regime. Plots within a half do not replicate the assignment of fertilizer to areas.
- Twelve of 96 microbial tracer samples were unavailable for the final analysis. The habitat-by-time-by-treatment interaction had P = 0.048, and the authors emphasized lower-order contrasts.
- Chloroform-labile nitrogen is an operational biomass estimate. Tracer recovery measures a pool fraction at sampling and gives no nitrogen turnover rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T102605Z-majadas-oak-savanna-microbial-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Recovery of added nitrogen in microbial biomass in Spanish oak savanna soil
started_at: '2026-12-17T10:23:42.912104Z'
finished_at: '2026-12-17T10:26:05.748875Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the plot layout, tracer denominators, sample losses
    and Figure 4 contrasts in the original paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across a year, the estimated microbial fraction retained a declining share
  of the tracer recovered in oak savanna soil. Fertilizer areas differed in open pasture.
  No difference was detected under the oak canopies.
source:
  git_revision: c6098a27c408d2b3a22269c2f302519e6c7afb94
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oak_savanna.yaml
    sha256: 2c2c80690f29b37196d2410295d471bd9d47a8cf96dcd1f3798d44abc4c8e280
    role: target
  - path: reviews/structured/20261216T031147Z-cedar-creek-oak-savanna-fire/review.yaml
    sha256: c44fb981885672d5d210d4c53f3e6fc17e2cd95ee5bdd62e24428ab7c167cb82
    role: context
targets:
- target_id: habitatmech:GOLD.65d0d2b2f2
  label: oak savanna soil
  path: data/habitats/terrestrial/oak_savanna.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
scope:
  description: Surface soil in one grazed holm oak savanna in Spain.
  selection: Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak
    canopies within a grazed savanna near Majadas de Tiétar, Spain.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.65d0d2b2f2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oak_savanna.yaml
  locator: Native identity and source attestation
  summary: Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak
    canopies within a grazed savanna near Majadas de Tiétar, Spain.
  snapshot_sha256: 2c2c80690f29b37196d2410295d471bd9d47a8cf96dcd1f3798d44abc4c8e280
  accessed_at: '2026-12-17T10:26:05.748875Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2921
  locator: Site, Figure 1 and soil sampling, pp. 3–5
  summary: Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak
    canopies within a grazed savanna near Majadas de Tiétar, Spain.
  snapshot_sha256: 6fa9aaf55274532f870117a193e909b9026601a5e907d3cfb3a580af506089c6
  accessed_at: '2026-12-17T10:26:05.748875Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2921
  locator: Tracer experiment and label recovery calculations, pp. 3–6
  summary: Researchers added nitrogen-15 tracer to the field plots and measured recovery
    in chloroform-labile microbial nitrogen relative to the excess tracer recovered
    in bulk soil from the same plot.
  snapshot_sha256: 6fa9aaf55274532f870117a193e909b9026601a5e907d3cfb3a580af506089c6
  accessed_at: '2026-12-17T10:26:05.748875Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2921
  locator: Microbial tracer recovery, p. 9
  summary: Across habitats and fertilizer regimes, the microbial fraction contained
    24 ± 9% of the soil tracer after one day and 10.8 ± 2% after one year (mean ±
    SE).
  snapshot_sha256: 6fa9aaf55274532f870117a193e909b9026601a5e907d3cfb3a580af506089c6
  accessed_at: '2026-12-17T10:26:05.748875Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2921
  locator: Figure 4 and results, pp. 9–10
  summary: In open pasture, the microbial share of soil tracer was greater in the
    nitrogen-only area than in the nitrogen-plus-phosphorus area across sampling campaigns.
    Each regime occupied one field half.
  snapshot_sha256: 6fa9aaf55274532f870117a193e909b9026601a5e907d3cfb3a580af506089c6
  accessed_at: '2026-12-17T10:26:05.748875Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2921
  locator: Figure 4 and results, pp. 9–10
  summary: Under the oak canopy, the corresponding fertilizer contrast showed no detectable
    difference in microbial tracer recovery. The habitat-by-treatment interaction
    had P < 0.05.
  snapshot_sha256: 6fa9aaf55274532f870117a193e909b9026601a5e907d3cfb3a580af506089c6
  accessed_at: '2026-12-17T10:26:05.748875Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oak_savanna.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/majadas-oak-savanna-microbial-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/majadas-oak-savanna-microbial-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/majadas-oak-savanna-microbial-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Recovery of tracer nitrogen in microbial biomass
  outcome: supported
  summary: Researchers sampled soil at 0–5 cm in open pasture and beneath holm oak
    canopies within a grazed savanna near Majadas de Tiétar, Spain. Researchers added
    nitrogen-15 tracer to the field plots and measured recovery in chloroform-labile
    microbial nitrogen relative to the excess tracer recovered in bulk soil from the
    same plot. Across habitats and fertilizer regimes, the microbial fraction contained
    24 ± 9% of the soil tracer after one day and 10.8 ± 2% after one year (mean ±
    SE). In open pasture, the microbial share of soil tracer was greater in the nitrogen-only
    area than in the nitrogen-plus-phosphorus area across sampling campaigns. Each
    regime occupied one field half. Under the oak canopy, the corresponding fertilizer
    contrast showed no detectable difference in microbial tracer recovery. The habitat-by-treatment
    interaction had P < 0.05.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: majadas-oak-savanna-microbial-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Majadas study distinguishes microbial tracer recovery in pasture soil
    and soil under oaks
  description: Researchers sampled soil at 0–5 cm in open pasture and beneath holm
    oak canopies within a grazed savanna near Majadas de Tiétar, Spain. Researchers
    added nitrogen-15 tracer to the field plots and measured recovery in chloroform-labile
    microbial nitrogen relative to the excess tracer recovered in bulk soil from the
    same plot. Across habitats and fertilizer regimes, the microbial fraction contained
    24 ± 9% of the soil tracer after one day and 10.8 ± 2% after one year (mean ±
    SE). In open pasture, the microbial share of soil tracer was greater in the nitrogen-only
    area than in the nitrogen-plus-phosphorus area across sampling campaigns. Each
    regime occupied one field half. Under the oak canopy, the corresponding fertilizer
    contrast showed no detectable difference in microbial tracer recovery. The habitat-by-treatment
    interaction had P < 0.05.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field tracer results with separate canopy and open-pasture
    comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify site and soil depth.
  - Check the isotope denominator, plot layout and sampling dates.
  - Regenerate and compare all previous graphs.
  target_ids:
  - habitatmech:GOLD.65d0d2b2f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oak_savanna.yaml
    role: Authoritative study graph
limitations:
- One field half received each fertilizer regime. Plots within a half do not replicate
  the assignment of fertilizer to areas.
- Twelve of 96 microbial tracer samples were unavailable for the final analysis. The
  habitat-by-time-by-treatment interaction had P = 0.048, and the authors emphasized
  lower-order contrasts.
- Chloroform-labile nitrogen is an operational biomass estimate. Tracer recovery measures
  a pool fraction at sampling and gives no nitrogen turnover rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T031147Z-cedar-creek-oak-savanna-fire
  relationship: The Cedar Creek study measured carbon stocks after fire. The Spanish
    field experiment traced added nitrogen into microbial biomass.
```
