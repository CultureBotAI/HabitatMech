# Review the Scheyern oat tracer study in Eutric Cambisol

- Review: 20261217T165128Z-scheyern-cambisol-oat-carbon-tracer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:48:44.723272Z
- Finished UTC: 2026-12-17T16:51:28.477437Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Between tillering and earing, microbial biomass became more enriched in carbon-13 in both compartments of the planted Cambisol. The microbial share of recovered label declined numerically within both compartments over the same interval.

## Scope And Provenance

Assess plant carbon recovery in microbial biomass on the two sides of the root mesh.

Selection: The paper explicitly identifies the field soil as a Eutric Cambisol. The native record has an exact ENVO identity and one PREGO taxon assertion. The experiment measured the carbon isotope signal in total soil microbial biomass.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bbd228d1107c44ff69d63d4f28a6648668dde089.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002235 | data/habitats/terrestrial/cambisol.yaml | generated | cambisol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002235 | The native validation passed. |
| overlay | passed | True | ENVO:00002235 | The native validation passed. |
| strict | passed | True | ENVO:00002235 | The native validation passed. |

## Scientific And Domain Assessments

### Plant carbon in microbial biomass inside and outside the rooting compartment of a Cambisol

evidence: supported. Targets: ENVO:00002235.

Yevdokimov and colleagues collected agricultural Eutric Cambisol at the Scheyern experimental farm, about 40 km northeast of Munich. The soil contained 42% sand, 30% silt and 28% clay. The laboratory used sieved, air-dried and rewetted field soil. Oats grew in pots of Scheyern soil with the rooting compartment enclosed by 16 µm mesh. The investigators exposed the shoots to carbon-13-enriched air beginning on day 8 after emergence. The inside and outside soils came from the same planted pots. Five pots supplied material at each selected harvest, day 34 and day 55. The investigators pooled samples separately by compartment and analyzed each composite five times. Microbial biomass carbon in the root-containing compartment had δ¹³C of −12.8 ± 1.1‰ at tillering (day 34) and +9.6 ± 3.6‰ at earing (day 55), relative to VPDB. Table 1 gives 95% confidence limits for five analyses of the pooled material at each time. Different pots supplied the two harvests. In the soil outside the mesh, microbial biomass δ¹³C was −23.4 ± 0.3‰ at day 34 and −16.2 ± 0.5‰ at day 55 (VPDB, 95% confidence limits). The authors estimated the microbial pool using soil extracts and measured isotope ratios. The outside soil could receive plant-derived carbon across the mesh. Table 3 apportions the label recovered in each soil compartment. Microbial biomass accounted for 27 ± 3% and 22 ± 3% of the recovered rhizosphere label at days 34 and 55. In the outside soil the corresponding values were 24 ± 2% and 19 ± 1% of that compartment’s recovered label. The tabulated intervals are 95% confidence limits on five analyses per composite. Pooling prevents estimation of variation among pots from these intervals. Sampling date changes both tracer exposure duration and plant stage. The study did not separately quantify transport by dissolved carbon, root hairs or fungal hyphae. The unplanted control pots served the separate gas-flux calculation. The shares in Table 3 use the recovered soil-compartment label, whereas Table 2 uses net label assimilated by the plant. Carbon isotope enrichment neither measures gross microbial growth nor assigns incorporation to the taxon in the native record.

## Findings

### F1: Cambisol needs the source-matched Scheyern plant carbon tracer study

minor / open / confirmed; issue key: scheyern-cambisol-oat-carbon-tracer.

Between tillering and earing, microbial biomass became more enriched in carbon-13 in both compartments of the planted Cambisol. The microbial share of recovered label declined numerically within both compartments over the same interval.

## Recommended Actions And Acceptance Checks

### ACT1

Add the greenhouse tracer evidence for microbial biomass in two compartments.

- Preserve the three previous Cambisol graphs and their history.
- Retain the field soil identity, pooled greenhouse design and analytical replication.
- Use the Table 1 isotope scale, the Table 3 compartment-specific denominators and the transport limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00002235; Exact native Cambisol identity and PREGO attestation. | supports | The paper explicitly identifies the field soil as a Eutric Cambisol. The native record has an exact ENVO identity and one PREGO taxon assertion. The experiment measured the carbon isotope signal in total soil microbial biomass. |
| E2 | https://doi.org/10.1016/j.soilbio.2005.10.004; Sections 2.1, 2.2 and 2.7; Figure 1. | supports | Yevdokimov and colleagues collected agricultural Eutric Cambisol at the Scheyern experimental farm, about 40 km northeast of Munich. The soil contained 42% sand, 30% silt and 28% clay. The laboratory used sieved, air-dried and rewetted field soil. Oats grew in pots of Scheyern soil with the rooting compartment enclosed by 16 µm mesh. The investigators exposed the shoots to carbon-13-enriched air beginning on day 8 after emergence. The inside and outside soils came from the same planted pots. Five pots supplied material at each selected harvest, day 34 and day 55. The investigators pooled samples separately by compartment and analyzed each composite five times. |
| E3 | https://doi.org/10.1016/j.soilbio.2005.10.004; Table 1 microbial biomass carbon isotope values and Table 3 microbial shares of recovered carbon-13, days 34 and 55. | supports | Microbial biomass carbon in the root-containing compartment had δ¹³C of −12.8 ± 1.1‰ at tillering (day 34) and +9.6 ± 3.6‰ at earing (day 55), relative to VPDB. Table 1 gives 95% confidence limits for five analyses of the pooled material at each time. Different pots supplied the two harvests. In the soil outside the mesh, microbial biomass δ¹³C was −23.4 ± 0.3‰ at day 34 and −16.2 ± 0.5‰ at day 55 (VPDB, 95% confidence limits). The authors estimated the microbial pool using soil extracts and measured isotope ratios. The outside soil could receive plant-derived carbon across the mesh. Table 3 apportions the label recovered in each soil compartment. Microbial biomass accounted for 27 ± 3% and 22 ± 3% of the recovered rhizosphere label at days 34 and 55. In the outside soil the corresponding values were 24 ± 2% and 19 ± 1% of that compartment’s recovered label. The tabulated intervals are 95% confidence limits on five analyses per composite. Pooling prevents estimation of variation among pots from these intervals. Sampling date changes both tracer exposure duration and plant stage. The study did not separately quantify transport by dissolved carbon, root hairs or fungal hyphae. The unplanted control pots served the separate gas-flux calculation. The shares in Table 3 use the recovered soil-compartment label, whereas Table 2 uses net label assimilated by the plant. Carbon isotope enrichment neither measures gross microbial growth nor assigns incorporation to the taxon in the native record. |
| E4 | 20261216T101719Z-davos-cambisol-snow-ammonification; Davos snow study and earlier Cambisol sources. | supports | Earlier observations cover lead availability under combined amendments, soil carbon in the Czech fertilization trial and ammonification under natural snow at Davos. The Scheyern pot study adds compartment-specific tracing of plant carbon into microbial biomass. |

## Limits And Additional Notes

- Pooling prevents estimation of variation among pots from these intervals. Sampling date changes both tracer exposure duration and plant stage. The study did not separately quantify transport by dissolved carbon, root hairs or fungal hyphae. The unplanted control pots served the separate gas-flux calculation. The shares in Table 3 use the recovered soil-compartment label, whereas Table 2 uses net label assimilated by the plant. Carbon isotope enrichment neither measures gross microbial growth nor assigns incorporation to the taxon in the native record.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T165128Z-scheyern-cambisol-oat-carbon-tracer
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Scheyern oat tracer study in Eutric Cambisol
started_at: '2026-12-17T16:48:44.723272Z'
finished_at: '2026-12-17T16:51:28.477437Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original Methods, Figure 1 and Tables 1–3 in two
    author-hosted renderings. I verified the soil identity, the sampling design, the
    distinct isotope and recovery denominators, and the reported confidence limits.
    An independent reader checked both selected dates in Tables 1 and 3 and the pooling
    statement in section 2.7.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Between tillering and earing, microbial biomass became more enriched in carbon-13
  in both compartments of the planted Cambisol. The microbial share of recovered label
  declined numerically within both compartments over the same interval.
source:
  git_revision: bbd228d1107c44ff69d63d4f28a6648668dde089
  state: git_commit
  inputs:
  - path: curation/causal_graphs/cambisol.yaml
    sha256: c1dd9be2ec19d743afb7e4223b21b43c860f32eb2d1a6b07c4f9209065ddfa59
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: f55ab07ae4e53da292d349a1586f66f16b104740dc972d930d4357812d662be6
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261216T101719Z-davos-cambisol-snow-ammonification/review.yaml
    sha256: 2e7b9d989b010f1ce49a4b8c01e25eb652f127a7bbd1a58c0d2c84138c319612
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002235
  label: cambisol
  path: data/habitats/terrestrial/cambisol.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
scope:
  description: Assess plant carbon recovery in microbial biomass on the two sides
    of the root mesh.
  selection: The paper explicitly identifies the field soil as a Eutric Cambisol.
    The native record has an exact ENVO identity and one PREGO taxon assertion. The
    experiment measured the carbon isotope signal in total soil microbial biomass.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002235
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00002235
  locator: Exact native Cambisol identity and PREGO attestation.
  summary: The paper explicitly identifies the field soil as a Eutric Cambisol. The
    native record has an exact ENVO identity and one PREGO taxon assertion. The experiment
    measured the carbon isotope signal in total soil microbial biomass.
  snapshot_sha256: f55ab07ae4e53da292d349a1586f66f16b104740dc972d930d4357812d662be6
  accessed_at: '2026-12-17T16:51:28.477437Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2005.10.004
  locator: Sections 2.1, 2.2 and 2.7; Figure 1.
  summary: Yevdokimov and colleagues collected agricultural Eutric Cambisol at the
    Scheyern experimental farm, about 40 km northeast of Munich. The soil contained
    42% sand, 30% silt and 28% clay. The laboratory used sieved, air-dried and rewetted
    field soil. Oats grew in pots of Scheyern soil with the rooting compartment enclosed
    by 16 µm mesh. The investigators exposed the shoots to carbon-13-enriched air
    beginning on day 8 after emergence. The inside and outside soils came from the
    same planted pots. Five pots supplied material at each selected harvest, day 34
    and day 55. The investigators pooled samples separately by compartment and analyzed
    each composite five times.
  snapshot_sha256: 9ce07f9025cba647f1983344c8e0011575ebd3c8370939c048d0e850740144b8
  accessed_at: '2026-12-17T16:51:28.477437Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2005.10.004
  locator: Table 1 microbial biomass carbon isotope values and Table 3 microbial shares
    of recovered carbon-13, days 34 and 55.
  summary: Microbial biomass carbon in the root-containing compartment had δ¹³C of
    −12.8 ± 1.1‰ at tillering (day 34) and +9.6 ± 3.6‰ at earing (day 55), relative
    to VPDB. Table 1 gives 95% confidence limits for five analyses of the pooled material
    at each time. Different pots supplied the two harvests. In the soil outside the
    mesh, microbial biomass δ¹³C was −23.4 ± 0.3‰ at day 34 and −16.2 ± 0.5‰ at day
    55 (VPDB, 95% confidence limits). The authors estimated the microbial pool using
    soil extracts and measured isotope ratios. The outside soil could receive plant-derived
    carbon across the mesh. Table 3 apportions the label recovered in each soil compartment.
    Microbial biomass accounted for 27 ± 3% and 22 ± 3% of the recovered rhizosphere
    label at days 34 and 55. In the outside soil the corresponding values were 24
    ± 2% and 19 ± 1% of that compartment’s recovered label. The tabulated intervals
    are 95% confidence limits on five analyses per composite. Pooling prevents estimation
    of variation among pots from these intervals. Sampling date changes both tracer
    exposure duration and plant stage. The study did not separately quantify transport
    by dissolved carbon, root hairs or fungal hyphae. The unplanted control pots served
    the separate gas-flux calculation. The shares in Table 3 use the recovered soil-compartment
    label, whereas Table 2 uses net label assimilated by the plant. Carbon isotope
    enrichment neither measures gross microbial growth nor assigns incorporation to
    the taxon in the native record.
  snapshot_sha256: e19041d12a6e5c4e9a30dc4b72472534941f63f4e63be240df415b1010e9d70f
  accessed_at: '2026-12-17T16:51:28.477437Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T101719Z-davos-cambisol-snow-ammonification
  locator: Davos snow study and earlier Cambisol sources.
  summary: Earlier observations cover lead availability under combined amendments,
    soil carbon in the Czech fertilization trial and ammonification under natural
    snow at Davos. The Scheyern pot study adds compartment-specific tracing of plant
    carbon into microbial biomass.
  snapshot_sha256: 2e7b9d989b010f1ce49a4b8c01e25eb652f127a7bbd1a58c0d2c84138c319612
  accessed_at: '2026-12-17T16:51:28.477437Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/cambisol.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/scheyern-cambisol-oat-carbon-tracer/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/scheyern-cambisol-oat-carbon-tracer/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/scheyern-cambisol-oat-carbon-tracer/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Plant carbon in microbial biomass inside and outside the rooting compartment
    of a Cambisol
  outcome: supported
  summary: Yevdokimov and colleagues collected agricultural Eutric Cambisol at the
    Scheyern experimental farm, about 40 km northeast of Munich. The soil contained
    42% sand, 30% silt and 28% clay. The laboratory used sieved, air-dried and rewetted
    field soil. Oats grew in pots of Scheyern soil with the rooting compartment enclosed
    by 16 µm mesh. The investigators exposed the shoots to carbon-13-enriched air
    beginning on day 8 after emergence. The inside and outside soils came from the
    same planted pots. Five pots supplied material at each selected harvest, day 34
    and day 55. The investigators pooled samples separately by compartment and analyzed
    each composite five times. Microbial biomass carbon in the root-containing compartment
    had δ¹³C of −12.8 ± 1.1‰ at tillering (day 34) and +9.6 ± 3.6‰ at earing (day
    55), relative to VPDB. Table 1 gives 95% confidence limits for five analyses of
    the pooled material at each time. Different pots supplied the two harvests. In
    the soil outside the mesh, microbial biomass δ¹³C was −23.4 ± 0.3‰ at day 34 and
    −16.2 ± 0.5‰ at day 55 (VPDB, 95% confidence limits). The authors estimated the
    microbial pool using soil extracts and measured isotope ratios. The outside soil
    could receive plant-derived carbon across the mesh. Table 3 apportions the label
    recovered in each soil compartment. Microbial biomass accounted for 27 ± 3% and
    22 ± 3% of the recovered rhizosphere label at days 34 and 55. In the outside soil
    the corresponding values were 24 ± 2% and 19 ± 1% of that compartment’s recovered
    label. The tabulated intervals are 95% confidence limits on five analyses per
    composite. Pooling prevents estimation of variation among pots from these intervals.
    Sampling date changes both tracer exposure duration and plant stage. The study
    did not separately quantify transport by dissolved carbon, root hairs or fungal
    hyphae. The unplanted control pots served the separate gas-flux calculation. The
    shares in Table 3 use the recovered soil-compartment label, whereas Table 2 uses
    net label assimilated by the plant. Carbon isotope enrichment neither measures
    gross microbial growth nor assigns incorporation to the taxon in the native record.
  target_ids:
  - ENVO:00002235
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: scheyern-cambisol-oat-carbon-tracer
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Cambisol needs the source-matched Scheyern plant carbon tracer study
  description: Between tillering and earing, microbial biomass became more enriched
    in carbon-13 in both compartments of the planted Cambisol. The microbial share
    of recovered label declined numerically within both compartments over the same
    interval.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002235
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the greenhouse tracer evidence for microbial biomass in two compartments.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three previous Cambisol graphs and their history.
  - Retain the field soil identity, pooled greenhouse design and analytical replication.
  - Use the Table 1 isotope scale, the Table 3 compartment-specific denominators and
    the transport limitations.
  target_ids:
  - ENVO:00002235
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
limitations:
- Pooling prevents estimation of variation among pots from these intervals. Sampling
  date changes both tracer exposure duration and plant stage. The study did not separately
  quantify transport by dissolved carbon, root hairs or fungal hyphae. The unplanted
  control pots served the separate gas-flux calculation. The shares in Table 3 use
  the recovered soil-compartment label, whereas Table 2 uses net label assimilated
  by the plant. Carbon isotope enrichment neither measures gross microbial growth
  nor assigns incorporation to the taxon in the native record.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T101719Z-davos-cambisol-snow-ammonification
  relationship: Earlier observations cover lead availability under combined amendments,
    soil carbon in the Czech fertilization trial and ammonification under natural
    snow at Davos. The Scheyern pot study adds compartment-specific tracing of plant
    carbon into microbial biomass.
```
