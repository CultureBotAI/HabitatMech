# Dissolved carbon and aluminium after percolation through Amazonian Bh horizon material

- Review: 20261217T175216Z-alto-rio-negro-forest-bh-horizon-carbon-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:50:40.773375Z
- Finished UTC: 2026-12-17T17:52:16.836207Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Dissolved organic carbon concentrations decreased and dissolved aluminium concentrations increased in water passed through columns containing two Amazonian Bh materials. Including an underlying kaolinitic layer further lowered effluent carbon.

## Scope And Provenance

Two Bh materials from Amazonian podzol profiles near São Gabriel da Cachoeira and the chemistry of water passed through them.

Selection: Both sandy Bh materials were collected in the Amazonian podzol area characterized in the cited field survey.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f441a29e8e90e8c41cdf1222adc8739d87fbadb1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8f75400740 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml | generated | tropical forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |

## Scientific And Domain Assessments

### Dissolved carbon and aluminium in effluents from Bh columns

evidence: supported. Targets: habitatmech:GOLD.8f75400740.

Merdy et al. collected two sandy Bh materials from Amazonian podzol profiles near São Gabriel da Cachoeira. The materials contained 4.5% and 1.7% soil organic carbon. Lucas et al. report campinarana forest on hydromorphic podzols in this sampling area. All six packed columns received water from a perched water table in the eluvial horizon. Two columns combined quartz sand with either Bh1 or Bh2. The Bh material came from soil profiles. Commercial quartz represented the eluvial layer. With 31.4 mg/L dissolved organic carbon in the input, composite effluent contained 17.1 mg/L for quartz plus Bh1 and 11.5 mg/L for quartz plus Bh2. Dissolved aluminium rose from 22 µg/L in the input to 658 µg/L after quartz plus Bh1 and 490 µg/L after quartz plus Bh2. When kaolinitic material was included beneath Bh1, composite effluents contained 8.4 and 3.9 mg/L dissolved organic carbon in two separately packed columns. The corresponding column with Bh2 yielded 3.9 mg/L.

## Findings

### F1: Amazonian Bh material changed the carbon and aluminium concentrations of percolating water

minor / open / confirmed; issue key: alto-rio-negro-forest-bh-horizon-carbon-retention.

Merdy et al. collected two sandy Bh materials from Amazonian podzol profiles near São Gabriel da Cachoeira. The materials contained 4.5% and 1.7% soil organic carbon. Lucas et al. report campinarana forest on hydromorphic podzols in this sampling area. All six packed columns received water from a perched water table in the eluvial horizon. Two columns combined quartz sand with either Bh1 or Bh2. The Bh material came from soil profiles. Commercial quartz represented the eluvial layer. With 31.4 mg/L dissolved organic carbon in the input, composite effluent contained 17.1 mg/L for quartz plus Bh1 and 11.5 mg/L for quartz plus Bh2. Dissolved aluminium rose from 22 µg/L in the input to 658 µg/L after quartz plus Bh1 and 490 µg/L after quartz plus Bh2. When kaolinitic material was included beneath Bh1, composite effluents contained 8.4 and 3.9 mg/L dissolved organic carbon in two separately packed columns. The corresponding column with Bh2 yielded 3.9 mg/L.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Amazonian Bh column observations and retain the three published studies on this record.

- Identify which packed layers were sampled in the forest and which used commercial material.
- Match each composite effluent to its packing, input and analytical units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml; Native identity and source attestation | supports | Both sandy Bh materials were collected in the Amazonian podzol area characterized in the cited field survey. |
| E2 | https://doi.org/10.5194/soil-7-585-2021; Materials and methods and Table 2, origin and organic carbon of Bh materials | supports | Merdy et al. collected two sandy Bh materials from Amazonian podzol profiles near São Gabriel da Cachoeira. The materials contained 4.5% and 1.7% soil organic carbon. Lucas et al. report campinarana forest on hydromorphic podzols in this sampling area. |
| E3 | https://doi.org/10.5194/bg-9-3705-2012; Section 2.1, vegetation on hydromorphic podzols | supports | The field area has campinarana forest on the hydromorphic podzols. |
| E4 | https://doi.org/10.5194/soil-7-585-2021; Materials and methods and Fig. 2, configurations and source water | supports | All six packed columns received water from a perched water table in the eluvial horizon. Two columns combined quartz sand with either Bh1 or Bh2. The Bh material came from soil profiles. Commercial quartz represented the eluvial layer. |
| E5 | https://doi.org/10.5194/soil-7-585-2021; Table 3, composite effluents, dissolved carbon and aluminium | supports | With 31.4 mg/L dissolved organic carbon in the input, composite effluent contained 17.1 mg/L for quartz plus Bh1 and 11.5 mg/L for quartz plus Bh2. Dissolved aluminium rose from 22 µg/L in the input to 658 µg/L after quartz plus Bh1 and 490 µg/L after quartz plus Bh2. When kaolinitic material was included beneath Bh1, composite effluents contained 8.4 and 3.9 mg/L dissolved organic carbon in two separately packed columns. The corresponding column with Bh2 yielded 3.9 mg/L. |

## Limits And Additional Notes

- The six columns had different configurations. Each quartz–Bh configuration had one composite effluent.
- The laboratory concentrations do not establish groundwater flux or the contributions of sorption and microbial activity.
- The field survey identifies the regional vegetation. The column study does not attribute either Bh material to a named pit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T175216Z-alto-rio-negro-forest-bh-horizon-carbon-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Dissolved carbon and aluminium after percolation through Amazonian Bh horizon
  material
started_at: '2026-12-17T17:50:40.773375Z'
finished_at: '2026-12-17T17:52:16.836207Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the sampling description, six column configurations,
    units and order in Table 3, and the published field-site description.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Dissolved organic carbon concentrations decreased and dissolved aluminium
  concentrations increased in water passed through columns containing two Amazonian
  Bh materials. Including an underlying kaolinitic layer further lowered effluent
  carbon.
source:
  git_revision: f441a29e8e90e8c41cdf1222adc8739d87fbadb1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
    sha256: 8b8e251c81e00aa9d193fa4e43201aa03a03688de2be6d5867b04764bd7ca111
    role: target
  - path: reviews/structured/20261216T021713Z-hawaiian-tropical-b-horizon-carbon/review.yaml
    sha256: 3d33e29fc38a75507c53c827ebbc43b1785ce35346ad90e5538121841110cdb6
    role: context
targets:
- target_id: habitatmech:GOLD.8f75400740
  label: tropical forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
scope:
  description: Two Bh materials from Amazonian podzol profiles near São Gabriel da
    Cachoeira and the chemistry of water passed through them.
  selection: Both sandy Bh materials were collected in the Amazonian podzol area characterized
    in the cited field survey.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8f75400740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  locator: Native identity and source attestation
  summary: Both sandy Bh materials were collected in the Amazonian podzol area characterized
    in the cited field survey.
  snapshot_sha256: 8b8e251c81e00aa9d193fa4e43201aa03a03688de2be6d5867b04764bd7ca111
  accessed_at: '2026-12-17T17:52:16.836207Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/soil-7-585-2021
  locator: Materials and methods and Table 2, origin and organic carbon of Bh materials
  summary: Merdy et al. collected two sandy Bh materials from Amazonian podzol profiles
    near São Gabriel da Cachoeira. The materials contained 4.5% and 1.7% soil organic
    carbon. Lucas et al. report campinarana forest on hydromorphic podzols in this
    sampling area.
  snapshot_sha256: 996375a7fcafce2c2858ea7253c997b5f91af2e8135294a228699a58f9662fd7
  accessed_at: '2026-12-17T17:52:16.836207Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-9-3705-2012
  locator: Section 2.1, vegetation on hydromorphic podzols
  summary: The field area has campinarana forest on the hydromorphic podzols.
  snapshot_sha256: 1540680bd2e128c70cb6a9b4c4afe5516fd1576bd575cfc263fda982473bc9d0
  accessed_at: '2026-12-17T17:52:16.836207Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/soil-7-585-2021
  locator: Materials and methods and Fig. 2, configurations and source water
  summary: All six packed columns received water from a perched water table in the
    eluvial horizon. Two columns combined quartz sand with either Bh1 or Bh2. The
    Bh material came from soil profiles. Commercial quartz represented the eluvial
    layer.
  snapshot_sha256: 996375a7fcafce2c2858ea7253c997b5f91af2e8135294a228699a58f9662fd7
  accessed_at: '2026-12-17T17:52:16.836207Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/soil-7-585-2021
  locator: Table 3, composite effluents, dissolved carbon and aluminium
  summary: With 31.4 mg/L dissolved organic carbon in the input, composite effluent
    contained 17.1 mg/L for quartz plus Bh1 and 11.5 mg/L for quartz plus Bh2. Dissolved
    aluminium rose from 22 µg/L in the input to 658 µg/L after quartz plus Bh1 and
    490 µg/L after quartz plus Bh2. When kaolinitic material was included beneath
    Bh1, composite effluents contained 8.4 and 3.9 mg/L dissolved organic carbon in
    two separately packed columns. The corresponding column with Bh2 yielded 3.9 mg/L.
  snapshot_sha256: 996375a7fcafce2c2858ea7253c997b5f91af2e8135294a228699a58f9662fd7
  accessed_at: '2026-12-17T17:52:16.836207Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/alto-rio-negro-forest-bh-horizon-carbon-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/alto-rio-negro-forest-bh-horizon-carbon-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/alto-rio-negro-forest-bh-horizon-carbon-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Dissolved carbon and aluminium in effluents from Bh columns
  outcome: supported
  summary: Merdy et al. collected two sandy Bh materials from Amazonian podzol profiles
    near São Gabriel da Cachoeira. The materials contained 4.5% and 1.7% soil organic
    carbon. Lucas et al. report campinarana forest on hydromorphic podzols in this
    sampling area. All six packed columns received water from a perched water table
    in the eluvial horizon. Two columns combined quartz sand with either Bh1 or Bh2.
    The Bh material came from soil profiles. Commercial quartz represented the eluvial
    layer. With 31.4 mg/L dissolved organic carbon in the input, composite effluent
    contained 17.1 mg/L for quartz plus Bh1 and 11.5 mg/L for quartz plus Bh2. Dissolved
    aluminium rose from 22 µg/L in the input to 658 µg/L after quartz plus Bh1 and
    490 µg/L after quartz plus Bh2. When kaolinitic material was included beneath
    Bh1, composite effluents contained 8.4 and 3.9 mg/L dissolved organic carbon in
    two separately packed columns. The corresponding column with Bh2 yielded 3.9 mg/L.
  target_ids:
  - habitatmech:GOLD.8f75400740
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: alto-rio-negro-forest-bh-horizon-carbon-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Amazonian Bh material changed the carbon and aluminium concentrations of
    percolating water
  description: Merdy et al. collected two sandy Bh materials from Amazonian podzol
    profiles near São Gabriel da Cachoeira. The materials contained 4.5% and 1.7%
    soil organic carbon. Lucas et al. report campinarana forest on hydromorphic podzols
    in this sampling area. All six packed columns received water from a perched water
    table in the eluvial horizon. Two columns combined quartz sand with either Bh1
    or Bh2. The Bh material came from soil profiles. Commercial quartz represented
    the eluvial layer. With 31.4 mg/L dissolved organic carbon in the input, composite
    effluent contained 17.1 mg/L for quartz plus Bh1 and 11.5 mg/L for quartz plus
    Bh2. Dissolved aluminium rose from 22 µg/L in the input to 658 µg/L after quartz
    plus Bh1 and 490 µg/L after quartz plus Bh2. When kaolinitic material was included
    beneath Bh1, composite effluents contained 8.4 and 3.9 mg/L dissolved organic
    carbon in two separately packed columns. The corresponding column with Bh2 yielded
    3.9 mg/L.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Amazonian Bh column observations and retain the three published
    studies on this record.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify which packed layers were sampled in the forest and which used commercial
    material.
  - Match each composite effluent to its packing, input and analytical units.
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
limitations:
- The six columns had different configurations. Each quartz–Bh configuration had one
  composite effluent.
- The laboratory concentrations do not establish groundwater flux or the contributions
  of sorption and microbial activity.
- The field survey identifies the regional vegetation. The column study does not attribute
  either Bh material to a named pit.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T021713Z-hawaiian-tropical-b-horizon-carbon
  relationship: The previous study compares Hawaiian radiocarbon pools. These experiments
    examine dissolved carbon and aluminium in separate Bh materials.
```
