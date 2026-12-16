# Wetland–upland transition soil chemistry under controlled flood sequences

- Review: 20261216T170310Z-serc-ecotone-soil-salt-floods
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:01:52.791568Z
- Finished UTC: 2026-12-16T17:03:10.494880Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the Maryland forest–marsh transition, soil cores from both horizons had more exchangeable sodium after alternating brackish and freshwater floods than after freshwater alone. The larger measured contrast occurred in the A horizon.

## Scope And Provenance

Recovered A and Btg soil cores from the toe-slope forest–marsh transition in Maryland, compared by laboratory flood-water regime.

Selection: The native soil occurs at the hydrological transition between wetland and upland. The frozen GOLD inventory has two hierarchy nodes at this exact path and zero direct organism or biosample units. Rod et al. explicitly collected soil in the transition between tidal marsh and upland coastal forest at the Smithsonian Global Change Research Wetland in Maryland in May 2023.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 48e5b4ae0925ec5ef5eda344676ab36730c5a47e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7465227149 | data/habitats/terrestrial/wetland_upland_transition.yaml | generated | wetland-upland transition soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7465227149 | The native validation passed. |

## Scientific And Domain Assessments

### Exchangeable sodium percentage following six floods in the two soil horizons

evidence: supported. Targets: habitatmech:GOLD.7465227149.

At the forest–tidal marsh transition, the authors collected 5-cm-tall intact cores separately from the A horizon at 3–8 cm and Btg horizon at 15–25 cm. In the laboratory, they compared six freshwater floods with six alternating floods, three using Rhode River estuarine water at 6.4‰ salinity and three using freshwater. Each flooding and intervening drainage phase lasted 24 h. After six floods, exchangeable sodium accounted for 15.44% of cation exchange capacity in the A-horizon core that received alternating brackish and fresh water, compared with 1.37% in the freshwater-only core. The selected material was the middle 2–3 cm section of each recovered core. The authors measured exchangeable sodium by extraction after the final water-retention assay. After six floods, exchangeable sodium accounted for 1.33% of cation exchange capacity in the Btg-horizon core that received alternating brackish and fresh water, compared with 0.97% in the freshwater-only core. Each value is a terminal measurement from the middle 2–3 cm section of a separate core.

## Findings

### F1: Flooding-regime effects on exchangeable sodium in intact transition-soil cores are unrepresented

minor / open / confirmed; issue key: serc-ecotone-soil-salt-floods.

The existing nutrient tracer and seasonal field graphs do not address the experimentally applied flood chemistry or the measured exchangeable sodium in these two soil horizons.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Maryland transition-soil core comparison of exchangeable sodium after six freshwater or alternating brackish and freshwater floods.

- Preserve both existing graphs, raw source identity and the prior history and findings.
- Match each soil horizon and the six-flood endpoint to the exact author data rows.
- Keep the measured sodium percentage and single-core replication distinct from derived soil properties and field transport.
- Confirm the new graph by single-owner projection, native regeneration and strict evidence validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_upland_transition.yaml; Native wetland–upland transition soil definition and two existing graphs. | supports | The native soil occurs at the hydrological transition between wetland and upland. The frozen GOLD inventory has two hierarchy nodes at this exact path and zero direct organism or biosample units. Rod et al. explicitly collected soil in the transition between tidal marsh and upland coastal forest at the Smithsonian Global Change Research Wetland in Maryland in May 2023. |
| E2 | reviews/structured/20261216T132011Z-seasonal-wetland-upland-transition-soil/review.yaml; Previously accepted field observations in Massachusetts and native source boundary. | supports | This experiment adds a controlled soil chemistry comparison alongside the Goodwin Islands nitrate tracer assay and Massachusetts wetland-edge field observations. The separately curated TEMPEST field inundation used different observations. The historical citation finding is resolved; the Goodwin and Massachusetts review findings retain their native status. |
| E3 | https://doi.org/10.1002/vzj2.70073; Sections 2.1–2.3, 3.3, Figures 1 and 4. | supports | At the forest–tidal marsh transition, the authors collected 5-cm-tall intact cores separately from the A horizon at 3–8 cm and Btg horizon at 15–25 cm. In the laboratory, they compared six freshwater floods with six alternating floods, three using Rhode River estuarine water at 6.4‰ salinity and three using freshwater. Each flooding and intervening drainage phase lasted 24 h. All six-flood cores were finally saturated with deionized water for the retention measurement and dried by evaporation before sectioning. The endpoint is exchangeable Na as a percentage of cation exchange capacity. Water salinity, colloid migration, in situ salt flux and field oxygen response are separate quantities. |
| E4 | https://doi.org/10.15485/2998886; Author archive, surface_chemistry.csv and sample_key.csv, FWA3, RRA3, FWB3 and RRB3. | supports | After six floods, exchangeable sodium accounted for 15.44% of cation exchange capacity in the A-horizon core that received alternating brackish and fresh water, compared with 1.37% in the freshwater-only core. The selected material was the middle 2–3 cm section of each recovered core. The authors measured exchangeable sodium by extraction after the final water-retention assay. After six floods, exchangeable sodium accounted for 1.33% of cation exchange capacity in the Btg-horizon core that received alternating brackish and fresh water, compared with 0.97% in the freshwater-only core. Each value is a terminal measurement from the middle 2–3 cm section of a separate core. |

## Limits And Additional Notes

- The authors’ 22-core design allocated one core per horizon, flooding regime and destructive sampling endpoint (1, 2, 4 or 6 floods), plus three unflooded cores per horizon. The four selected endpoint values have no within-arm replicate or reported pairwise test. The independent soil properties and different sampled horizons preclude attributing the between-horizon contrast to depth alone.
- All six-flood cores were finally saturated with deionized water for the retention measurement and dried by evaporation before sectioning. The endpoint is exchangeable Na as a percentage of cation exchange capacity. Water salinity, colloid migration, in situ salt flux and field oxygen response are separate quantities.
- This experiment adds a controlled soil chemistry comparison alongside the Goodwin Islands nitrate tracer assay and Massachusetts wetland-edge field observations. The separately curated TEMPEST field inundation used different observations. The historical citation finding is resolved; the Goodwin and Massachusetts review findings retain their native status.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T170310Z-serc-ecotone-soil-salt-floods
kind: record
repository: CultureBotAI/HabitatMech
title: Wetland–upland transition soil chemistry under controlled flood sequences
started_at: '2026-12-16T17:01:52.791568Z'
finished_at: '2026-12-16T17:03:10.494880Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the published paper and original investigator manuscript,
    then matched the core identifiers in the source data against the sample key and
    checked the units and allocation independently. A second reader checked the original
    Figure 4 and destructive sampling design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the Maryland forest–marsh transition, soil cores from both horizons had
  more exchangeable sodium after alternating brackish and freshwater floods than after
  freshwater alone. The larger measured contrast occurred in the A horizon.
source:
  git_revision: 48e5b4ae0925ec5ef5eda344676ab36730c5a47e
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 1fa1d62f8bb3d142bf401accd01b16bc7091b84b03017dd42966455eae046bbd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261210T215406Z-wetland-transition-soil-applied-tracers-and-citations/review.yaml
    sha256: 38ac5d4ee6cad3cd17673c0c84f8a83a319aadd9d816411d9b9912c5b01e1f8b
    role: context
  - path: reviews/structured/20261215T121841Z-wilson-transition-soil-assay-design/review.yaml
    sha256: 2fe1db490cf4c2fddfd1e92222bf0c9bf31b5112155b1c495c4af637a47813d6
    role: context
  - path: reviews/structured/20261216T132011Z-seasonal-wetland-upland-transition-soil/review.yaml
    sha256: 8a574cbcd5498b098966dd95e7d10b77e5d73509a8af8af412fc1fcf68627ae4
    role: context
targets:
- target_id: habitatmech:GOLD.7465227149
  label: wetland-upland transition soil
  path: data/habitats/terrestrial/wetland_upland_transition.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
scope:
  description: Recovered A and Btg soil cores from the toe-slope forest–marsh transition
    in Maryland, compared by laboratory flood-water regime.
  selection: The native soil occurs at the hydrological transition between wetland
    and upland. The frozen GOLD inventory has two hierarchy nodes at this exact path
    and zero direct organism or biosample units. Rod et al. explicitly collected soil
    in the transition between tidal marsh and upland coastal forest at the Smithsonian
    Global Change Research Wetland in Maryland in May 2023.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7465227149
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_upland_transition.yaml
  locator: Native wetland–upland transition soil definition and two existing graphs.
  summary: The native soil occurs at the hydrological transition between wetland and
    upland. The frozen GOLD inventory has two hierarchy nodes at this exact path and
    zero direct organism or biosample units. Rod et al. explicitly collected soil
    in the transition between tidal marsh and upland coastal forest at the Smithsonian
    Global Change Research Wetland in Maryland in May 2023.
  snapshot_sha256: 1fa1d62f8bb3d142bf401accd01b16bc7091b84b03017dd42966455eae046bbd
  accessed_at: '2026-12-16T17:03:10.494880Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261216T132011Z-seasonal-wetland-upland-transition-soil/review.yaml
  locator: Previously accepted field observations in Massachusetts and native source
    boundary.
  summary: This experiment adds a controlled soil chemistry comparison alongside the
    Goodwin Islands nitrate tracer assay and Massachusetts wetland-edge field observations.
    The separately curated TEMPEST field inundation used different observations. The
    historical citation finding is resolved; the Goodwin and Massachusetts review
    findings retain their native status.
  snapshot_sha256: 8a574cbcd5498b098966dd95e7d10b77e5d73509a8af8af412fc1fcf68627ae4
  accessed_at: '2026-12-16T17:03:10.494880Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/vzj2.70073
  locator: Sections 2.1–2.3, 3.3, Figures 1 and 4.
  summary: At the forest–tidal marsh transition, the authors collected 5-cm-tall intact
    cores separately from the A horizon at 3–8 cm and Btg horizon at 15–25 cm. In
    the laboratory, they compared six freshwater floods with six alternating floods,
    three using Rhode River estuarine water at 6.4‰ salinity and three using freshwater.
    Each flooding and intervening drainage phase lasted 24 h. All six-flood cores
    were finally saturated with deionized water for the retention measurement and
    dried by evaporation before sectioning. The endpoint is exchangeable Na as a percentage
    of cation exchange capacity. Water salinity, colloid migration, in situ salt flux
    and field oxygen response are separate quantities.
  snapshot_sha256: 32be83cb9a0095346802420c9329268c61063a0ffc29025aee7c77e683bc4c44
  accessed_at: '2026-12-16T17:03:10.494880Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15485/2998886
  locator: Author archive, surface_chemistry.csv and sample_key.csv, FWA3, RRA3, FWB3
    and RRB3.
  summary: After six floods, exchangeable sodium accounted for 15.44% of cation exchange
    capacity in the A-horizon core that received alternating brackish and fresh water,
    compared with 1.37% in the freshwater-only core. The selected material was the
    middle 2–3 cm section of each recovered core. The authors measured exchangeable
    sodium by extraction after the final water-retention assay. After six floods,
    exchangeable sodium accounted for 1.33% of cation exchange capacity in the Btg-horizon
    core that received alternating brackish and fresh water, compared with 0.97% in
    the freshwater-only core. Each value is a terminal measurement from the middle
    2–3 cm section of a separate core.
  snapshot_sha256: 1a41254053438eab6b107ff76b0dab051f9ec7e4ccc64180236d7c43f6f7fd5a
  accessed_at: '2026-12-16T17:03:10.494880Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/serc-ecotone-soil-salt-floods/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/serc-ecotone-soil-salt-floods/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/serc-ecotone-soil-salt-floods/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7465227149
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Exchangeable sodium percentage following six floods in the two soil horizons
  outcome: supported
  summary: At the forest–tidal marsh transition, the authors collected 5-cm-tall intact
    cores separately from the A horizon at 3–8 cm and Btg horizon at 15–25 cm. In
    the laboratory, they compared six freshwater floods with six alternating floods,
    three using Rhode River estuarine water at 6.4‰ salinity and three using freshwater.
    Each flooding and intervening drainage phase lasted 24 h. After six floods, exchangeable
    sodium accounted for 15.44% of cation exchange capacity in the A-horizon core
    that received alternating brackish and fresh water, compared with 1.37% in the
    freshwater-only core. The selected material was the middle 2–3 cm section of each
    recovered core. The authors measured exchangeable sodium by extraction after the
    final water-retention assay. After six floods, exchangeable sodium accounted for
    1.33% of cation exchange capacity in the Btg-horizon core that received alternating
    brackish and fresh water, compared with 0.97% in the freshwater-only core. Each
    value is a terminal measurement from the middle 2–3 cm section of a separate core.
  target_ids:
  - habitatmech:GOLD.7465227149
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: serc-ecotone-soil-salt-floods
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Flooding-regime effects on exchangeable sodium in intact transition-soil
    cores are unrepresented
  description: The existing nutrient tracer and seasonal field graphs do not address
    the experimentally applied flood chemistry or the measured exchangeable sodium
    in these two soil horizons.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.7465227149
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Maryland transition-soil core comparison of exchangeable sodium
    after six freshwater or alternating brackish and freshwater floods.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both existing graphs, raw source identity and the prior history and findings.
  - Match each soil horizon and the six-flood endpoint to the exact author data rows.
  - Keep the measured sodium percentage and single-core replication distinct from
    derived soil properties and field transport.
  - Confirm the new graph by single-owner projection, native regeneration and strict
    evidence validation.
  target_ids:
  - habitatmech:GOLD.7465227149
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition.yaml
    role: Authoritative study graph
limitations:
- The authors’ 22-core design allocated one core per horizon, flooding regime and
  destructive sampling endpoint (1, 2, 4 or 6 floods), plus three unflooded cores
  per horizon. The four selected endpoint values have no within-arm replicate or reported
  pairwise test. The independent soil properties and different sampled horizons preclude
  attributing the between-horizon contrast to depth alone.
- All six-flood cores were finally saturated with deionized water for the retention
  measurement and dried by evaporation before sectioning. The endpoint is exchangeable
  Na as a percentage of cation exchange capacity. Water salinity, colloid migration,
  in situ salt flux and field oxygen response are separate quantities.
- This experiment adds a controlled soil chemistry comparison alongside the Goodwin
  Islands nitrate tracer assay and Massachusetts wetland-edge field observations.
  The separately curated TEMPEST field inundation used different observations. The
  historical citation finding is resolved; the Goodwin and Massachusetts review findings
  retain their native status.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T132011Z-seasonal-wetland-upland-transition-soil
  relationship: This controlled, horizon-resolved chemistry comparison follows the
    distinct Massachusetts seasonal field study.
```
