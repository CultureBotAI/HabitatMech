# Organic-horizon carbon and nitrogen after 20 years of doubled litter inputs at Harvard Forest

- Review: 20261216T135107Z-harvard-organic-horizon-litter
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:49:21.120803Z
- Finished UTC: 2026-12-16T13:51:07.806293Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 20 years of doubled aboveground litter inputs, organic-horizon soil at the Tom Swamp tract had higher organic C and total N concentrations and larger estimated areal inventories than soil in plots receiving ordinary litterfall.

## Scope And Provenance

Field organic horizons sampled in 2010 at Harvard Forest in control and doubled-aboveground-litter plots.

Selection: The native owner ENVO:03600018 denotes the organic soil horizon. Its CLOSE GOLD source mapping, 16 ORGANISM assertions, separate biosample and study semantics, and the resolved generic-horizon parent issue remain independent of this field example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600018 | data/habitats/terrestrial/organic_horizon.yaml | generated | organic horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:03600018 | The native validation passed. |
| overlay | passed | True | ENVO:03600018 | The native validation passed. |
| strict | passed | True | ENVO:03600018 | The native validation passed. |

## Scientific And Domain Assessments

### Field organic-horizon C and N response to doubled aboveground litter

evidence: supported. Targets: ENVO:03600018.

At the Tom Swamp tract of Harvard Forest in Petersham, Massachusetts, three 3 × 3 m plots received ordinary litterfall and three received approximately twice the annual aboveground input by adding litter transferred from nearby exclusion plots. Treatments began in September 1990. In October 2010 the researchers sampled the O horizon at two 20 × 20 cm positions in each plot and removed fine roots by hand. The organic-horizon organic C concentration was 324.6 ± 11.0 g C/kg dry soil in the control plots and 427.3 ± 9.5 g C/kg under doubled litter. Table 2 gives means ± SE and assigns different Tukey groups at α = 0.05. Dried, ground soil was analyzed with an elemental analyzer. Total N in the sampled O horizon was 14.4 ± 0.4 g N/kg dry soil with ordinary litterfall and 17.1 ± 0.4 g N/kg with doubled aboveground litter input (Table 2, means ± SE, different Tukey groups at α = 0.05). The authors also report areal contents of 1,687 ± 237 versus 2,736 ± 608 g C/m² and 75 ± 4 versus 110 ± 9 g N/m² in the O horizon, control versus doubled litter (Table 2, means ± SE, each pair in different Tukey groups at α = 0.05). These are estimated inventories at the 2010 sampling.

## Findings

### F1: The organic horizon has a replicated litter-input field comparison independent of the existing warming study

minor / open / confirmed; issue key: harvard-organic-horizon-litter.

At the Tom Swamp tract of Harvard Forest in Petersham, Massachusetts, three 3 × 3 m plots received ordinary litterfall and three received approximately twice the annual aboveground input by adding litter transferred from nearby exclusion plots. Treatments began in September 1990. In October 2010 the researchers sampled the O horizon at two 20 × 20 cm positions in each plot and removed fine roots by hand. The organic-horizon organic C concentration was 324.6 ± 11.0 g C/kg dry soil in the control plots and 427.3 ± 9.5 g C/kg under doubled litter. Table 2 gives means ± SE and assigns different Tukey groups at α = 0.05. Dried, ground soil was analyzed with an elemental analyzer. Total N in the sampled O horizon was 14.4 ± 0.4 g N/kg dry soil with ordinary litterfall and 17.1 ± 0.4 g N/kg with doubled aboveground litter input (Table 2, means ± SE, different Tukey groups at α = 0.05). The authors also report areal contents of 1,687 ± 237 versus 2,736 ± 608 g C/m² and 75 ± 4 versus 110 ± 9 g N/m² in the O horizon, control versus doubled litter (Table 2, means ± SE, each pair in different Tukey groups at α = 0.05). These are estimated inventories at the 2010 sampling.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Harvard Forest doubled-litter comparison for field organic-horizon C and N concentrations and estimated areal contents.

- Check site and September 1990 treatment establishment, three plots per treatment, and October 2010 sampling of the O horizon.
- Verify C and N concentrations and estimated inventories against Table 2 including their units, plot-level standard errors and Tukey groups.
- Preserve the existing Pold graph, native GOLD contribution, and resolved generic-horizon parent finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/organic_horizon.yaml; Native identity and source attestation | supports | The native owner ENVO:03600018 denotes the organic soil horizon. Its CLOSE GOLD source mapping, 16 ORGANISM assertions, separate biosample and study semantics, and the resolved generic-horizon parent issue remain independent of this field example. |
| E2 | https://doi.org/10.2136/sssaj2013.08.0370nafsc; Lajtha et al. (2014), site description, Table 1, collection and analyses, and Primary Table 2, journal-layout PDF page 4. | supports | At the Tom Swamp tract of Harvard Forest in Petersham, Massachusetts, three 3 × 3 m plots received ordinary litterfall and three received approximately twice the annual aboveground input by adding litter transferred from nearby exclusion plots. Treatments began in September 1990. In October 2010 the researchers sampled the O horizon at two 20 × 20 cm positions in each plot and removed fine roots by hand. |
| E3 | https://doi.org/10.2136/sssaj2013.08.0370nafsc; Primary Table 2, journal-layout PDF page 4, organic C and total N concentration rows; two sampled treatments. | supports | The organic-horizon organic C concentration was 324.6 ± 11.0 g C/kg dry soil in the control plots and 427.3 ± 9.5 g C/kg under doubled litter. Table 2 gives means ± SE and assigns different Tukey groups at α = 0.05. Dried, ground soil was analyzed with an elemental analyzer. Total N in the sampled O horizon was 14.4 ± 0.4 g N/kg dry soil with ordinary litterfall and 17.1 ± 0.4 g N/kg with doubled aboveground litter input (Table 2, means ± SE, different Tukey groups at α = 0.05). |
| E4 | https://doi.org/10.2136/sssaj2013.08.0370nafsc; Primary Table 2, journal-layout PDF page 4, C and N contents (area basis); Statistical Analyses, Methods. | supports | The authors also report areal contents of 1,687 ± 237 versus 2,736 ± 608 g C/m² and 75 ± 4 versus 110 ± 9 g N/m² in the O horizon, control versus doubled litter (Table 2, means ± SE, each pair in different Tukey groups at α = 0.05). These are estimated inventories at the 2010 sampling. |

## Limits And Additional Notes

- Three independent treatment plots per arm at one study area, two O-horizon field subsamples per plot. The 2014 Methods describe the setup and replication without specifying randomized assignment.
- The field trial sampled the organic horizon as a whole. Subhorizon-specific responses, annual storage rates and the eventual fate of the added litter were not measured by this comparison.
- The separately reported mineral-soil concentrations and laboratory incubations are outside this organic-horizon graph. Contents in g/m² are estimated quantities distinct from elemental concentrations in g/kg.
- The comparison is between treatments at the October 2010 sampling. It is not a repeated measure of pretreatment O-horizon stocks in each plot.
- The native owner ENVO:03600018 denotes the organic soil horizon. Its CLOSE GOLD source mapping, 16 ORGANISM assertions, separate biosample and study semantics, and the resolved generic-horizon parent issue remain independent of this field example.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T135107Z-harvard-organic-horizon-litter
kind: record
repository: CultureBotAI/HabitatMech
title: Organic-horizon carbon and nitrogen after 20 years of doubled litter inputs
  at Harvard Forest
started_at: '2026-12-16T13:49:21.120803Z'
finished_at: '2026-12-16T13:51:07.806293Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the original Harvard Forest journal PDF, verified
    the experimental unit, actual organic-horizon rows, units, standard errors and
    Tukey notation, and compared an independent source reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 20 years of doubled aboveground litter inputs, organic-horizon soil
  at the Tom Swamp tract had higher organic C and total N concentrations and larger
  estimated areal inventories than soil in plots receiving ordinary litterfall.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/organic_horizon.yaml
    sha256: 0a31e3a465932f36d1330aa7ece35e3c205ab5cd461fa4a1142d13d6735797a1
    role: target
  - path: reviews/structured/20261211T045839Z-generic-horizons-applied-experiments/review.yaml
    sha256: 7647e02763d451a7dbe778caf8997fe3f04d6df6d896ee5c1bebaffcb3234060
    role: context
targets:
- target_id: ENVO:03600018
  label: organic horizon
  path: data/habitats/terrestrial/organic_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_horizon.yaml
    role: Authoritative study graph
scope:
  description: Field organic horizons sampled in 2010 at Harvard Forest in control
    and doubled-aboveground-litter plots.
  selection: The native owner ENVO:03600018 denotes the organic soil horizon. Its
    CLOSE GOLD source mapping, 16 ORGANISM assertions, separate biosample and study
    semantics, and the resolved generic-horizon parent issue remain independent of
    this field example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03600018
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/organic_horizon.yaml
  locator: Native identity and source attestation
  summary: The native owner ENVO:03600018 denotes the organic soil horizon. Its CLOSE
    GOLD source mapping, 16 ORGANISM assertions, separate biosample and study semantics,
    and the resolved generic-horizon parent issue remain independent of this field
    example.
  snapshot_sha256: 0a31e3a465932f36d1330aa7ece35e3c205ab5cd461fa4a1142d13d6735797a1
  accessed_at: '2026-12-16T13:51:07.806293Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2013.08.0370nafsc
  locator: Lajtha et al. (2014), site description, Table 1, collection and analyses,
    and Primary Table 2, journal-layout PDF page 4.
  summary: At the Tom Swamp tract of Harvard Forest in Petersham, Massachusetts, three
    3 × 3 m plots received ordinary litterfall and three received approximately twice
    the annual aboveground input by adding litter transferred from nearby exclusion
    plots. Treatments began in September 1990. In October 2010 the researchers sampled
    the O horizon at two 20 × 20 cm positions in each plot and removed fine roots
    by hand.
  snapshot_sha256: ab7b22473aa9c108ed5665b3425b4be36d9a7b4d83b55e6103a71fe2c27f5bd3
  accessed_at: '2026-12-16T13:51:07.806293Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2013.08.0370nafsc
  locator: Primary Table 2, journal-layout PDF page 4, organic C and total N concentration
    rows; two sampled treatments.
  summary: The organic-horizon organic C concentration was 324.6 ± 11.0 g C/kg dry
    soil in the control plots and 427.3 ± 9.5 g C/kg under doubled litter. Table 2
    gives means ± SE and assigns different Tukey groups at α = 0.05. Dried, ground
    soil was analyzed with an elemental analyzer. Total N in the sampled O horizon
    was 14.4 ± 0.4 g N/kg dry soil with ordinary litterfall and 17.1 ± 0.4 g N/kg
    with doubled aboveground litter input (Table 2, means ± SE, different Tukey groups
    at α = 0.05).
  snapshot_sha256: cae910cf408dd223876610c807aa5bb6df0e02f350ec68a9cda1311180e96136
  accessed_at: '2026-12-16T13:51:07.806293Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2013.08.0370nafsc
  locator: Primary Table 2, journal-layout PDF page 4, C and N contents (area basis);
    Statistical Analyses, Methods.
  summary: The authors also report areal contents of 1,687 ± 237 versus 2,736 ± 608
    g C/m² and 75 ± 4 versus 110 ± 9 g N/m² in the O horizon, control versus doubled
    litter (Table 2, means ± SE, each pair in different Tukey groups at α = 0.05).
    These are estimated inventories at the 2010 sampling.
  snapshot_sha256: ab7b22473aa9c108ed5665b3425b4be36d9a7b4d83b55e6103a71fe2c27f5bd3
  accessed_at: '2026-12-16T13:51:07.806293Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/organic_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600018
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/harvard-organic-horizon-litter/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600018
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/harvard-organic-horizon-litter/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/harvard-organic-horizon-litter/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600018
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field organic-horizon C and N response to doubled aboveground litter
  outcome: supported
  summary: At the Tom Swamp tract of Harvard Forest in Petersham, Massachusetts, three
    3 × 3 m plots received ordinary litterfall and three received approximately twice
    the annual aboveground input by adding litter transferred from nearby exclusion
    plots. Treatments began in September 1990. In October 2010 the researchers sampled
    the O horizon at two 20 × 20 cm positions in each plot and removed fine roots
    by hand. The organic-horizon organic C concentration was 324.6 ± 11.0 g C/kg dry
    soil in the control plots and 427.3 ± 9.5 g C/kg under doubled litter. Table 2
    gives means ± SE and assigns different Tukey groups at α = 0.05. Dried, ground
    soil was analyzed with an elemental analyzer. Total N in the sampled O horizon
    was 14.4 ± 0.4 g N/kg dry soil with ordinary litterfall and 17.1 ± 0.4 g N/kg
    with doubled aboveground litter input (Table 2, means ± SE, different Tukey groups
    at α = 0.05). The authors also report areal contents of 1,687 ± 237 versus 2,736
    ± 608 g C/m² and 75 ± 4 versus 110 ± 9 g N/m² in the O horizon, control versus
    doubled litter (Table 2, means ± SE, each pair in different Tukey groups at α
    = 0.05). These are estimated inventories at the 2010 sampling.
  target_ids:
  - ENVO:03600018
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: harvard-organic-horizon-litter
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The organic horizon has a replicated litter-input field comparison independent
    of the existing warming study
  description: At the Tom Swamp tract of Harvard Forest in Petersham, Massachusetts,
    three 3 × 3 m plots received ordinary litterfall and three received approximately
    twice the annual aboveground input by adding litter transferred from nearby exclusion
    plots. Treatments began in September 1990. In October 2010 the researchers sampled
    the O horizon at two 20 × 20 cm positions in each plot and removed fine roots
    by hand. The organic-horizon organic C concentration was 324.6 ± 11.0 g C/kg dry
    soil in the control plots and 427.3 ± 9.5 g C/kg under doubled litter. Table 2
    gives means ± SE and assigns different Tukey groups at α = 0.05. Dried, ground
    soil was analyzed with an elemental analyzer. Total N in the sampled O horizon
    was 14.4 ± 0.4 g N/kg dry soil with ordinary litterfall and 17.1 ± 0.4 g N/kg
    with doubled aboveground litter input (Table 2, means ± SE, different Tukey groups
    at α = 0.05). The authors also report areal contents of 1,687 ± 237 versus 2,736
    ± 608 g C/m² and 75 ± 4 versus 110 ± 9 g N/m² in the O horizon, control versus
    doubled litter (Table 2, means ± SE, each pair in different Tukey groups at α
    = 0.05). These are estimated inventories at the 2010 sampling.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:03600018
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Harvard Forest doubled-litter comparison for field organic-horizon
    C and N concentrations and estimated areal contents.
  finding_ids:
  - F1
  acceptance_checks:
  - Check site and September 1990 treatment establishment, three plots per treatment,
    and October 2010 sampling of the O horizon.
  - Verify C and N concentrations and estimated inventories against Table 2 including
    their units, plot-level standard errors and Tukey groups.
  - Preserve the existing Pold graph, native GOLD contribution, and resolved generic-horizon
    parent finding.
  target_ids:
  - ENVO:03600018
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_horizon.yaml
    role: Authoritative study graph
limitations:
- Three independent treatment plots per arm at one study area, two O-horizon field
  subsamples per plot. The 2014 Methods describe the setup and replication without
  specifying randomized assignment.
- The field trial sampled the organic horizon as a whole. Subhorizon-specific responses,
  annual storage rates and the eventual fate of the added litter were not measured
  by this comparison.
- The separately reported mineral-soil concentrations and laboratory incubations are
  outside this organic-horizon graph. Contents in g/m² are estimated quantities distinct
  from elemental concentrations in g/kg.
- The comparison is between treatments at the October 2010 sampling. It is not a repeated
  measure of pretreatment O-horizon stocks in each plot.
- The native owner ENVO:03600018 denotes the organic soil horizon. Its CLOSE GOLD
  source mapping, 16 ORGANISM assertions, separate biosample and study semantics,
  and the resolved generic-horizon parent issue remain independent of this field example.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T045839Z-generic-horizons-applied-experiments
  relationship: The prior assessment documents the Pold warming study and the resolved
    generic-horizon soil-material parent correction. This addition concerns separate
    litter-input plots and field organic-horizon C and N.
```
