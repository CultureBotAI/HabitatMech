# Phosphorus speciation after wood ash application to a boreal forest O horizon

- Review: 20261215T213644Z-rodalund-boreal-organic-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:35:33.266603Z
- Finished UTC: 2026-12-15T21:36:44.934126Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Organic horizons sampled thirteen years after wood ash application in a Scots pine stand had higher estimated calcium-bound and aluminum-adsorbed phosphorus concentrations.

## Scope And Provenance

The Rödålund site, its organic horizon and the ash effect in the split-plot trial with nitrogen as the other experimental factor.

Selection: The GOLD source identifies the organic horizon of boreal forest soil. The existing native graph documents culture assays using isolates from a horizon of this type.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d33a253af | data/habitats/terrestrial/o_horizon_organic.yaml | generated | boreal forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |

## Scientific And Domain Assessments

### Bulk-soil phosphorus speciation after a single ash application

evidence: supported. Targets: habitatmech:GOLD.3d33a253af.

The replicated ash comparison increased the estimated abundance of two phosphorus pools. The paper reports the ash and nitrogen factors separately and distinguishes bulk spectra from single-replicate microprobe images.

## Findings

### F1: The boreal O horizon lacks a treatment graph based on measurements of the sampled soil

minor / open / confirmed; issue key: rodalund-boreal-organic-horizon.

The isolate graph concerns culture products. The Rödålund experiment provides field evidence that ash changed the chemical state of phosphorus in the organic horizon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two estimated phosphorus responses to wood ash in the sampled boreal organic horizon.

- Identify the organic layer and the year of treatment and sampling.
- Distinguish the ash main effect from the four individual treatment means.
- Identify the measured material and describe phosphorus speciation as an estimate from bulk spectra.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizon_organic.yaml; GOLD source path, definition and existing causal graph | supports | The record represents an organic horizon in boreal forest soil and already includes an isolate assay. |
| E2 | https://doi.org/10.1016/j.foreco.2022.120432; Marius Tuyishime et al. (2022), experimental design in section 2 and Rödålund bulk XANES results in Figure 3A–B and its results text. The snapshot is a curator transcription. | supports | Organic-horizon cores were collected from ash and no-ash subplots. Bulk phosphorus spectroscopy provided estimates of the calcium-bound and aluminum-adsorbed pools. |
| E3 | https://doi.org/10.1016/j.foreco.2022.120432; Publisher-deposited article metadata, title, authors and DOI | supports | The publisher identifies the two Swedish field experiments and the examination of phosphorus in organic horizons. |

## Limits And Additional Notes

- Both responses are from one site and one sampling year.
- The bulk spectral fits estimate classes of phosphorus species. They do not uniquely identify a particular calcium phosphate mineral.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T213644Z-rodalund-boreal-organic-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphorus speciation after wood ash application to a boreal forest O horizon
started_at: '2026-12-15T21:35:33.266603Z'
finished_at: '2026-12-15T21:36:44.934126Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the site, soil profile, treatment assignment and composite
    sampling against the published methods. Matched each pool to its panel, units,
    treatment means and the ash main-effect test.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Organic horizons sampled thirteen years after wood ash application in a Scots
  pine stand had higher estimated calcium-bound and aluminum-adsorbed phosphorus concentrations.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/o_horizon_organic.yaml
    sha256: dcfa13d43a84c417a3402c3c3245f00c0ddbe199fa36ff7d4f8cc05f6db7ea8f
    role: target
  - path: reviews/structured/20261211T030530Z-boreal-eo-horizons-applied-isolates/review.yaml
    sha256: a34a22fb99094242326d2fe23aa4c94ccc25e6869ac7976323407d642a6d0e59
    role: context
targets:
- target_id: habitatmech:GOLD.3d33a253af
  label: boreal forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
scope:
  description: The Rödålund site, its organic horizon and the ash effect in the split-plot
    trial with nitrogen as the other experimental factor.
  selection: The GOLD source identifies the organic horizon of boreal forest soil.
    The existing native graph documents culture assays using isolates from a horizon
    of this type.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d33a253af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizon_organic.yaml
  locator: GOLD source path, definition and existing causal graph
  summary: The record represents an organic horizon in boreal forest soil and already
    includes an isolate assay.
  snapshot_sha256: dcfa13d43a84c417a3402c3c3245f00c0ddbe199fa36ff7d4f8cc05f6db7ea8f
  accessed_at: '2026-12-15T21:36:44.934126Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2022.120432
  locator: Marius Tuyishime et al. (2022), experimental design in section 2 and Rödålund
    bulk XANES results in Figure 3A–B and its results text. The snapshot is a curator
    transcription.
  summary: Organic-horizon cores were collected from ash and no-ash subplots. Bulk
    phosphorus spectroscopy provided estimates of the calcium-bound and aluminum-adsorbed
    pools.
  snapshot_sha256: 832ddd7bce8004e05885bebe20be47919c0878c42b1c2f6fc11fbf68664cd736
  accessed_at: '2026-12-15T21:36:44.934126Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2022.120432
  locator: Publisher-deposited article metadata, title, authors and DOI
  summary: The publisher identifies the two Swedish field experiments and the examination
    of phosphorus in organic horizons.
  snapshot_sha256: c144da19684ad8893384d93ec277ee63040a6e721802cc29659cf0904c3603e1
  accessed_at: '2026-12-15T21:36:44.934126Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/rodalund-boreal-organic-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/rodalund-boreal-organic-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/rodalund-boreal-organic-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bulk-soil phosphorus speciation after a single ash application
  outcome: supported
  summary: The replicated ash comparison increased the estimated abundance of two
    phosphorus pools. The paper reports the ash and nitrogen factors separately and
    distinguishes bulk spectra from single-replicate microprobe images.
  target_ids:
  - habitatmech:GOLD.3d33a253af
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: rodalund-boreal-organic-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal O horizon lacks a treatment graph based on measurements of the
    sampled soil
  description: The isolate graph concerns culture products. The Rödålund experiment
    provides field evidence that ash changed the chemical state of phosphorus in the
    organic horizon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.3d33a253af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two estimated phosphorus responses to wood ash in the sampled
    boreal organic horizon.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the organic layer and the year of treatment and sampling.
  - Distinguish the ash main effect from the four individual treatment means.
  - Identify the measured material and describe phosphorus speciation as an estimate
    from bulk spectra.
  target_ids:
  - habitatmech:GOLD.3d33a253af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
limitations:
- Both responses are from one site and one sampling year.
- The bulk spectral fits estimate classes of phosphorus species. They do not uniquely
  identify a particular calcium phosphate mineral.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T030530Z-boreal-eo-horizons-applied-isolates
  relationship: The earlier review documents the Swedish podzol isolate assays. The
    Rödålund comparison adds measurements from the organic soil itself.
```
