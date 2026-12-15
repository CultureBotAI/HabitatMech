# Field context and material provenance for Guabá Ridge saprolite

- Review: 20261215T110906Z-vadose-saprolite-evidence-scope
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:06:05.462500Z
- Finished UTC: 2026-12-15T11:09:06.291446Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Hall et al. identify the sampled depth and saprolite. White et al. measured unsaturated upper regolith at the same ridge years earlier. Each paper supplies part of the habitat assignment. Hall et al. directly report using the intermediate-depth material in the laboratory comparison.

## Scope And Provenance

Explicit evidence typing and support for three items in the existing owner-specific graph.

Selection: One reviewed habitat at the tagged scientific source revision.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.29bc65288a | data/habitats/terrestrial/saprolite__5f9fb5e6.yaml | generated | vadose zone saprolite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| schema | passed | True | habitatmech:GOLD.29bc65288a | Both complete baseline records pass strict validation. |
| baseline | passed | True | habitatmech:GOLD.29bc65288a | The maintained overlay validates at the reviewed commit. |
| proposal | passed | True | habitatmech:GOLD.29bc65288a | The candidate overlay passes native validation; comparison permits only the three specified evidence assessments and source typing where absent. |

## Scientific And Domain Assessments

### Habitat example at the reported site

evidence: supported. Targets: habitatmech:GOLD.29bc65288a.

Hall identifies the Guabá Ridge depth interval of 1.5–1.8 m and the transition to saprolite near 1 m. The field collection establishes the material and setting. Hydrological status of the exact 2010 aliquots is inferred from separate site evidence.

### Material or isolate provenance

evidence: supported. Targets: habitatmech:GOLD.29bc65288a.

Hall et al. identify the sampled depth and saprolite. White et al. measured unsaturated upper regolith at the same ridge years earlier. Each paper supplies part of the habitat assignment. Hall et al. directly report using the intermediate-depth material in the laboratory comparison.

### Experimental endpoint

evidence: supported. Targets: habitatmech:GOLD.29bc65288a.

The existing LABORATORY/SUPPORT evidence for extractable Fe(II) formation already matches the bounded experiment.

## Findings

### F1: Distinguish inferred habitat context from direct assay evidence

minor / open / confirmed; issue key: vadose-saprolite-context-and-assay-evidence-annotations.

Hall et al. identify the sampled depth and saprolite. White et al. measured unsaturated upper regolith at the same ridge years earlier. Each paper supplies part of the habitat assignment. Hall et al. directly report using the intermediate-depth material in the laboratory comparison.

## Recommended Actions And Acceptance Checks

### A1

Add the reviewed evidence-source classifications and support values to the three entries.

- Preserve edge identities, predicates, endpoint descriptions and original citations.
- Verify that the forced native canary differs only in the assessed cells and its genuine revision event, and validate its history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saprolite__5f9fb5e6.yaml; Complete record and the sole maintained causal graph at 0b9c7e79e06f | supports | The record is vadose zone saprolite. Three edge-evidence entries omit an explicit support assessment. Other evidence, grounding, identity and source attestations are outside the proposed changes. |
| E2 | https://doi.org/10.1007/s10533-016-0251-3; Site description and Soil sampling, manuscript lines 160–187 | partial | Hall identifies the Guabá Ridge depth interval of 1.5–1.8 m and the transition to saprolite near 1 m. The field collection establishes the material and setting. Hydrological status of the exact 2010 aliquots is inferred from separate site evidence. |
| E3 | https://doi.org/10.1016/S0016-7037(97)00335-9; Study area and Hydrology, pp. 210–211, and Figure 4, p. 214 | partial | Field moisture saturation and negative pressure heads document unsaturated upper saprolite at Guabá Ridge. The profile approaches saturation near bedrock. These observations predate the Hall collection and lack a direct link to its aliquots. |
| E4 | https://doi.org/10.1007/s10533-016-0251-3; Chemical analyses and laboratory experiments, manuscript lines 234–243, Results lines 293–308 and publisher Figure 5a | supports | The methods explicitly identify intermediate-depth material among the samples used in the slurry experiment, and the results distinguish this depth. This directly supports the material-provenance edge. |
| E5 | reviews/structured/20261215T102505Z-saprolite--5f9fb5e6-source-review/review.yaml; Prior graph proposal and its stated limits | context_only | The earlier review assessed the addition of the graph. The graph is present at this revision. Its original application finding has a separate scope and disposition. |
| E6 | https://doi.org/10.1016/S0016-7037(97)00335-9; Figure 4B–C | partial | The earlier ridge profile shows incomplete saturation and negative pressure heads near the depth later selected by Hall. |
| E7 | https://doi.org/10.1007/s10533-016-0251-3; Publisher Figure 5a | supports | The intermediate-depth acetate and control bars are in distinct significance groups. |

## Limits And Additional Notes

- The hydrological measurements precede the sampling of the laboratory material. Sample-specific contemporaneous saturation, microbial mediation and field weathering rates remain outside the source evidence.
- Application acceptance and whole-repository checks are reserved for integration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T110906Z-vadose-saprolite-evidence-scope
kind: record
repository: CultureBotAI/HabitatMech
title: Field context and material provenance for Guabá Ridge saprolite
started_at: '2026-12-15T11:06:05.462500Z'
finished_at: '2026-12-15T11:09:06.291446Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the selected original publications and figures
    and prepares the corresponding change.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 0b9c7e79e06f6997d006dec3b5c685498a89300d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    sha256: 69cb975a2583c0a39c31d45458b8c6c48b370b71940b06e2b694155a29a85448
    role: context
  - path: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
    sha256: fbf30ee86ee96f295a68166fae868862ee2ea959cb040f536376ce03b398e7dc
    role: target
  - path: reviews/structured/20261215T102505Z-saprolite--5f9fb5e6-source-review/review.yaml
    sha256: fd7b446fbf59f7334cf7205cb313bde1b3374d5d05fe686882fb460ce431f094
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
targets:
- target_id: habitatmech:GOLD.29bc65288a
  label: vadose zone saprolite
  kind: generated
  path: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Authoritative mechanism overlay
summary: Hall et al. identify the sampled depth and saprolite. White et al. measured
  unsaturated upper regolith at the same ridge years earlier. Each paper supplies
  part of the habitat assignment. Hall et al. directly report using the intermediate-depth
  material in the laboratory comparison.
scope:
  description: Explicit evidence typing and support for three items in the existing
    owner-specific graph.
  selection: One reviewed habitat at the tagged scientific source revision.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.29bc65288a
checks:
- check_id: C1
  name: schema
  command: just validate-strict data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
    data/habitats/terrestrial/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.29bc65288a
  summary: Both complete baseline records pass strict validation.
- check_id: C2
  name: baseline
  command: just validate-causal curation/causal_graphs/saprolite__5f9fb5e6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.29bc65288a
  summary: The maintained overlay validates at the reviewed commit.
- check_id: C3
  name: proposal
  command: just validate-causal .temp/paired/saprolite__5f9fb5e6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.29bc65288a
  summary: The candidate overlay passes native validation; comparison permits only
    the three specified evidence assessments and source typing where absent.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
  locator: Complete record and the sole maintained causal graph at 0b9c7e79e06f
  accessed_at: '2026-12-15T11:08:59.836387Z'
  support: supports
  snapshot_sha256: fbf30ee86ee96f295a68166fae868862ee2ea959cb040f536376ce03b398e7dc
  summary: The record is vadose zone saprolite. Three edge-evidence entries omit an
    explicit support assessment. Other evidence, grounding, identity and source attestations
    are outside the proposed changes.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0251-3
  locator: Site description and Soil sampling, manuscript lines 160–187
  summary: Hall identifies the Guabá Ridge depth interval of 1.5–1.8 m and the transition
    to saprolite near 1 m. The field collection establishes the material and setting.
    Hydrological status of the exact 2010 aliquots is inferred from separate site
    evidence.
  support: partial
  accessed_at: '2026-12-15T11:08:59.836387Z'
  snapshot_sha256: 4ab0ce515db9f9036493112b1e8bc7f0e7999a434a33ac53cf5307a0c82bd11a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0016-7037(97)00335-9
  locator: Study area and Hydrology, pp. 210–211, and Figure 4, p. 214
  summary: Field moisture saturation and negative pressure heads document unsaturated
    upper saprolite at Guabá Ridge. The profile approaches saturation near bedrock.
    These observations predate the Hall collection and lack a direct link to its aliquots.
  support: partial
  accessed_at: '2026-12-15T11:08:59.836387Z'
  snapshot_sha256: 59049bcd0f2999eee9e453c8c0ca60eeabf0a0271828b420fe6c98c1c7ab6ea8
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0251-3
  locator: Chemical analyses and laboratory experiments, manuscript lines 234–243,
    Results lines 293–308 and publisher Figure 5a
  summary: The methods explicitly identify intermediate-depth material among the samples
    used in the slurry experiment, and the results distinguish this depth. This directly
    supports the material-provenance edge.
  support: supports
  accessed_at: '2026-12-15T11:08:59.836387Z'
  snapshot_sha256: 4ab0ce515db9f9036493112b1e8bc7f0e7999a434a33ac53cf5307a0c82bd11a
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261215T102505Z-saprolite--5f9fb5e6-source-review/review.yaml
  locator: Prior graph proposal and its stated limits
  summary: The earlier review assessed the addition of the graph. The graph is present
    at this revision. Its original application finding has a separate scope and disposition.
  accessed_at: '2026-12-15T11:08:59.836387Z'
  support: context_only
  snapshot_sha256: fd7b446fbf59f7334cf7205cb313bde1b3374d5d05fe686882fb460ce431f094
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/S0016-7037(97)00335-9
  locator: Figure 4B–C
  summary: The earlier ridge profile shows incomplete saturation and negative pressure
    heads near the depth later selected by Hall.
  accessed_at: '2026-12-15T11:08:59.836387Z'
  support: partial
  snapshot_sha256: 2921c290e597aab58b3033d80d3beba33dbd275c42f2c5a690d63063d2663539
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0251-3
  locator: Publisher Figure 5a
  summary: The intermediate-depth acetate and control bars are in distinct significance
    groups.
  accessed_at: '2026-12-15T11:08:59.836387Z'
  support: supports
  snapshot_sha256: cfd51dd8b18f16d729d2c2aed3c631858ec36905099214c4cf9f72e8acd4aaac
assessments:
- assessment_id: S1
  area: evidence
  topic: Habitat example at the reported site
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Hall identifies the Guabá Ridge depth interval of 1.5–1.8 m and the transition
    to saprolite near 1 m. The field collection establishes the material and setting.
    Hydrological status of the exact 2010 aliquots is inferred from separate site
    evidence.
- assessment_id: S2
  area: evidence
  topic: Material or isolate provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E2
  - E3
  - E4
  - E6
  - E7
  summary: Hall et al. identify the sampled depth and saprolite. White et al. measured
    unsaturated upper regolith at the same ridge years earlier. Each paper supplies
    part of the habitat assignment. Hall et al. directly report using the intermediate-depth
    material in the laboratory comparison.
- assessment_id: S3
  area: evidence
  topic: Experimental endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E4
  - E7
  summary: The existing LABORATORY/SUPPORT evidence for extractable Fe(II) formation
    already matches the bounded experiment.
findings:
- finding_id: F1
  issue_key: vadose-saprolite-context-and-assay-evidence-annotations
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Distinguish inferred habitat context from direct assay evidence
  description: Hall et al. identify the sampled depth and saprolite. White et al.
    measured unsaturated upper regolith at the same ridge years earlier. Each paper
    supplies part of the habitat assignment. Hall et al. directly report using the
    intermediate-depth material in the laboratory comparison.
  target_ids:
  - habitatmech:GOLD.29bc65288a
  field_paths:
  - causal_graphs[0].edges[0].evidence[0]
  - causal_graphs[0].edges[0].evidence[1]
  - causal_graphs[0].edges[1].evidence[0]
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Authoritative mechanism overlay
  normalization_reason: The scoped edge wording already distinguishes the observations
    and inference. The missing metadata leaves their different relations to the claims
    unassessed.
actions:
- action_id: A1
  description: Add the reviewed evidence-source classifications and support values
    to the three entries.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.29bc65288a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve edge identities, predicates, endpoint descriptions and original citations.
  - Verify that the forced native canary differs only in the assessed cells and its
    genuine revision event, and validate its history.
limitations:
- The hydrological measurements precede the sampling of the laboratory material. Sample-specific
  contemporaneous saturation, microbial mediation and field weathering rates remain
  outside the source evidence.
- Application acceptance and whole-repository checks are reserved for integration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T102505Z-saprolite--5f9fb5e6-source-review
  relationship: Prior scope and interpretation of the graph; independent finding family.
```
