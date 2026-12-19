# Plant mixtures and microbial biomass in Queens compost-derived soil

- Review: 20261219T175734Z-queens-constructed-compost-soil-planting-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:54:59.111517Z
- Finished UTC: 2026-12-19T17:57:34.252398Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In constructed soil at the New York Hall of Science, growing the full plant mixture increased estimates of microbial biomass carbon and nitrogen. The same analysis detected no full-mixture effect on respiration measured in collected soil.

## Scope And Provenance

Compost was an original parent material of the constructed soil. The sampled material was the mixed soil in the beds. The evidence is limited to this mixture and field site.

Selection: Compost was an original parent material of the constructed soil. The sampled material was the mixed soil in the beds. The evidence is limited to this mixture and field site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 53cd41ef6740de16165d953d06be2ac5cacce89f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005747 | The native validation passed. |
| overlay | passed | True | ENVO:00005747 | The native validation passed. |
| strict | passed | True | ENVO:00005747 | The native validation passed. |

## Scientific And Domain Assessments

### Field planting treatments and soil microbial biomass and respiration

evidence: supported. Targets: ENVO:00005747.

In constructed soil at the New York Hall of Science, growing the full plant mixture increased estimates of microbial biomass carbon and nitrogen. The same analysis detected no full-mixture effect on respiration measured in collected soil.

## Findings

### F1: The Queens field trial measures microbial biomass in soil constructed from compost

minor / open / confirmed; issue key: queens-constructed-compost-soil-planting-and-microbial-biomass.

In constructed soil at the New York Hall of Science, growing the full plant mixture increased estimates of microbial biomass carbon and nitrogen. The same analysis detected no full-mixture effect on respiration measured in collected soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add measurements of microbial biomass carbon, microbial biomass nitrogen and respiration from the Queens planting trial.

- Compare the parent materials, sampling depth, bed count and visits with Methods.
- Read the three Table 2 treatment terms and time interactions against Figure 4.
- Verify all four earlier compost soil graphs and the PREGO attestation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; Native identity and source attestation | supports | Compost was an original parent material of the constructed soil. The sampled material was the mixed soil in the beds. The evidence is limited to this mixture and field site. |
| E2 | https://doi.org/10.1016/j.geoderma.2025.117422; Methods 2.1, the parent materials and construction of 24 raised beds | supports | The Queens beds contained soil made from two volumes of excavated glacial sediment and one volume of municipal green-waste compost. The researchers used the same soil mixture in all planting treatments. |
| E3 | https://doi.org/10.1016/j.geoderma.2025.117422; Methods 2.1–2.3 and Figure 1, randomized beds, repeated samples and planting regimes | supports | Twenty-four raised beds at one site were randomly assigned to eight planting regimes, with three beds per regime. The full mixture combined sunflowers, edible crops and a cover-crop mixture. Samples from at least five positions in the upper 15 cm of each bed were pooled per visit. Five visits from April 2018 to January 2020 included the common starting soil. |
| E4 | https://doi.org/10.1016/j.geoderma.2025.117422; Methods 2.2, Table 2 MBC row and Figure 4c, biomass carbon estimate | supports | Table 2 reports a positive full-mixture term for estimated microbial biomass carbon (P = 0.020). The interaction with time was nonsignificant (P = 0.243). The estimate uses CO₂ production from fumigated soil with an efficiency factor of 0.41 and no subtraction of the unfumigated control. Figure 4c shows higher full-mixture means than bare-bed means at each post-planting visit. Its P values compare dates within each group. |
| E5 | https://doi.org/10.1016/j.geoderma.2025.117422; Methods 2.2, Table 2 MBN row and Figure 4f, biomass nitrogen estimate | supports | Table 2 reports a positive full-mixture term for estimated microbial biomass nitrogen (P = 0.002) and an interaction with time (P = 0.011). The authors estimated this pool from ammonium and nitrate produced during incubation of fumigated soil without a nitrogen recovery correction. Figure 4f shows the largest separation between the full-mixture and bare-bed means in July 2019. |
| E6 | https://doi.org/10.1016/j.geoderma.2025.117422; Methods 2.2, Table 2 Res row and Figure 4g, unfumigated soil respiration | supports | Table 2 found no significant full-mixture effect on respiration (P = 0.639) or interaction with time (P = 0.674). The researchers measured CO₂ production during incubation of unfumigated field soil. Figure 4g shows that the ranking of the full-mixture and bare-bed means changed between visits. |

## Limits And Additional Notes

- The bed is the independent field unit. Within-bed samples and repeated collections share the same treatment assignment.
- The full-mixture column in Table 2 is the authors’ all-plant treatment term. Figure 4 shows full-mixture and bare-bed means, with time tests within the two groups.
- Biomass quantities are method-dependent estimates, and incubation respiration measures CO₂ production from collected soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T175734Z-queens-constructed-compost-soil-planting-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Plant mixtures and microbial biomass in Queens compost-derived soil
started_at: '2026-12-19T17:54:59.111517Z'
finished_at: '2026-12-19T17:57:34.252398Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published Methods and Table 2, inspected the displays
    in Figure 4, and checked the two sets of comparisons with an independent reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In constructed soil at the New York Hall of Science, growing the full plant
  mixture increased estimates of microbial biomass carbon and nitrogen. The same analysis
  detected no full-mixture effect on respiration measured in collected soil.
source:
  git_revision: 53cd41ef6740de16165d953d06be2ac5cacce89f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: 015df3a02871c14f741ade410e83b74ad5d64ceee69d0ca977f48224bae9a8c9
    role: target
  - path: reviews/structured/20261218T145738Z-ile-de-france-compost-soil-shrinkage-and-pore-water/review.yaml
    sha256: 5263d22fffda1b2064d8b78332eb9a3b573fb042a0475f50ffd1b264752a100a
    role: context
targets:
- target_id: ENVO:00005747
  label: compost soil
  path: data/habitats/terrestrial/compost_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
scope:
  description: Compost was an original parent material of the constructed soil. The
    sampled material was the mixed soil in the beds. The evidence is limited to this
    mixture and field site.
  selection: Compost was an original parent material of the constructed soil. The
    sampled material was the mixed soil in the beds. The evidence is limited to this
    mixture and field site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005747
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml
  locator: Native identity and source attestation
  summary: Compost was an original parent material of the constructed soil. The sampled
    material was the mixed soil in the beds. The evidence is limited to this mixture
    and field site.
  snapshot_sha256: 015df3a02871c14f741ade410e83b74ad5d64ceee69d0ca977f48224bae9a8c9
  accessed_at: '2026-12-19T17:57:34.252398Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2025.117422
  locator: Methods 2.1, the parent materials and construction of 24 raised beds
  summary: The Queens beds contained soil made from two volumes of excavated glacial
    sediment and one volume of municipal green-waste compost. The researchers used
    the same soil mixture in all planting treatments.
  snapshot_sha256: fd3c3f3a5ef91cef6e1b7d4476d9cf0d8471c84372a3095c776a682e313200ef
  accessed_at: '2026-12-19T17:57:34.252398Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2025.117422
  locator: Methods 2.1–2.3 and Figure 1, randomized beds, repeated samples and planting
    regimes
  summary: Twenty-four raised beds at one site were randomly assigned to eight planting
    regimes, with three beds per regime. The full mixture combined sunflowers, edible
    crops and a cover-crop mixture. Samples from at least five positions in the upper
    15 cm of each bed were pooled per visit. Five visits from April 2018 to January
    2020 included the common starting soil.
  snapshot_sha256: fd3c3f3a5ef91cef6e1b7d4476d9cf0d8471c84372a3095c776a682e313200ef
  accessed_at: '2026-12-19T17:57:34.252398Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2025.117422
  locator: Methods 2.2, Table 2 MBC row and Figure 4c, biomass carbon estimate
  summary: Table 2 reports a positive full-mixture term for estimated microbial biomass
    carbon (P = 0.020). The interaction with time was nonsignificant (P = 0.243).
    The estimate uses CO₂ production from fumigated soil with an efficiency factor
    of 0.41 and no subtraction of the unfumigated control. Figure 4c shows higher
    full-mixture means than bare-bed means at each post-planting visit. Its P values
    compare dates within each group.
  snapshot_sha256: fd3c3f3a5ef91cef6e1b7d4476d9cf0d8471c84372a3095c776a682e313200ef
  accessed_at: '2026-12-19T17:57:34.252398Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2025.117422
  locator: Methods 2.2, Table 2 MBN row and Figure 4f, biomass nitrogen estimate
  summary: Table 2 reports a positive full-mixture term for estimated microbial biomass
    nitrogen (P = 0.002) and an interaction with time (P = 0.011). The authors estimated
    this pool from ammonium and nitrate produced during incubation of fumigated soil
    without a nitrogen recovery correction. Figure 4f shows the largest separation
    between the full-mixture and bare-bed means in July 2019.
  snapshot_sha256: fd3c3f3a5ef91cef6e1b7d4476d9cf0d8471c84372a3095c776a682e313200ef
  accessed_at: '2026-12-19T17:57:34.252398Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2025.117422
  locator: Methods 2.2, Table 2 Res row and Figure 4g, unfumigated soil respiration
  summary: Table 2 found no significant full-mixture effect on respiration (P = 0.639)
    or interaction with time (P = 0.674). The researchers measured CO₂ production
    during incubation of unfumigated field soil. Figure 4g shows that the ranking
    of the full-mixture and bare-bed means changed between visits.
  snapshot_sha256: fd3c3f3a5ef91cef6e1b7d4476d9cf0d8471c84372a3095c776a682e313200ef
  accessed_at: '2026-12-19T17:57:34.252398Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/compost_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/queens-constructed-compost-soil-planting-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/queens-constructed-compost-soil-planting-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/queens-constructed-compost-soil-planting-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field planting treatments and soil microbial biomass and respiration
  outcome: supported
  summary: In constructed soil at the New York Hall of Science, growing the full plant
    mixture increased estimates of microbial biomass carbon and nitrogen. The same
    analysis detected no full-mixture effect on respiration measured in collected
    soil.
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: queens-constructed-compost-soil-planting-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Queens field trial measures microbial biomass in soil constructed from
    compost
  description: In constructed soil at the New York Hall of Science, growing the full
    plant mixture increased estimates of microbial biomass carbon and nitrogen. The
    same analysis detected no full-mixture effect on respiration measured in collected
    soil.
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
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measurements of microbial biomass carbon, microbial biomass nitrogen
    and respiration from the Queens planting trial.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the parent materials, sampling depth, bed count and visits with Methods.
  - Read the three Table 2 treatment terms and time interactions against Figure 4.
  - Verify all four earlier compost soil graphs and the PREGO attestation.
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
limitations:
- The bed is the independent field unit. Within-bed samples and repeated collections
  share the same treatment assignment.
- The full-mixture column in Table 2 is the authors’ all-plant treatment term. Figure
  4 shows full-mixture and bare-bed means, with time tests within the two groups.
- Biomass quantities are method-dependent estimates, and incubation respiration measures
  CO₂ production from collected soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T145738Z-ile-de-france-compost-soil-shrinkage-and-pore-water
  relationship: The earlier review assessed water and shrinkage in constructed compost
    soils. The Queens trial measures microbial responses to planting.
```
