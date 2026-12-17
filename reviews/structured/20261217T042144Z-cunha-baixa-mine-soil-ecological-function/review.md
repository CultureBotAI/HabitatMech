# Mixed-metal contamination and soil enzyme activity in the Cunha Baixa field survey

- Review: 20261217T042144Z-cunha-baixa-mine-soil-ecological-function
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T04:20:07.829479Z
- Finished UTC: 2026-12-17T04:21:44.377930Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil D had elevated uranium and was among the Cunha Baixa sites with low microbial activity. Across the survey, lower soil enzyme activities were associated with several metals. The study did not distinguish the effects of individual metals.

## Scope And Provenance

Soil at site D and the regional enzyme-activity comparison in the Cunha Baixa environmental studies. The measured sites had several co-occurring metal contaminants.

Selection: The earlier field characterization explicitly identified elevated uranium in soil D. D is among the seven named sites investigated in the subsequent assessment of microbial activity.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 78d064dc236b3e23cecfee259d83f9028129c6c7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d722422e31 | data/habitats/terrestrial/uranium_contaminated.yaml | generated | uranium-contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d722422e31 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d722422e31 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d722422e31 | The native validation passed. |

## Scientific And Domain Assessments

### Soil microbial activity across the Cunha Baixa mining district

evidence: supported. Targets: habitatmech:GOLD.d722422e31.

At Cunha Baixa in Portugal the field soil designated D contained elevated uranium. Antunes and colleagues reported approximately pH 8 for the B and D soils and documented substantial variation in other soil properties across the study area. In a subsequent comparison of seven Cunha Baixa sampling sites, the investigators identified D, F and G as sites with comparatively low microbial activity. Site A also showed impaired soil enzyme activity. These results concern a mixture of contaminants. Across the seven-site comparison, several soil enzyme activities were inversely associated with metal concentrations, including uranium, aluminium, beryllium and copper. The comparison cannot isolate the contribution of uranium from the other metals.

## Findings

### F1: Low activity of soil microbes coincided with mixed-metal contamination in the field assessment

minor / open / confirmed; issue key: cunha-baixa-mine-soil-ecological-function.

At Cunha Baixa in Portugal the field soil designated D contained elevated uranium. Antunes and colleagues reported approximately pH 8 for the B and D soils and documented substantial variation in other soil properties across the study area. In a subsequent comparison of seven Cunha Baixa sampling sites, the investigators identified D, F and G as sites with comparatively low microbial activity. Site A also showed impaired soil enzyme activity. These results concern a mixture of contaminants. Across the seven-site comparison, several soil enzyme activities were inversely associated with metal concentrations, including uranium, aluminium, beryllium and copper. The comparison cannot isolate the contribution of uranium from the other metals.

## Recommended Actions And Acceptance Checks

### ACT1

Record the verified D soil and distinguish its reported microbial activity from the associations across the seven sites.

- Use primary soil characterization to establish elevated uranium in the named soil.
- Keep the multi-site association separate from a causal effect of any one metal.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/uranium_contaminated.yaml; Native identity and source attestation | supports | The earlier field characterization explicitly identified elevated uranium in soil D. D is among the seven named sites investigated in the subsequent assessment of microbial activity. |
| E2 | https://doi.org/10.1016/j.scitotenv.2007.07.053; Results, comparison of soils B and D and text accompanying Figure 3. | supports | At Cunha Baixa in Portugal the field soil designated D contained elevated uranium. Antunes and colleagues reported approximately pH 8 for the B and D soils and documented substantial variation in other soil properties across the study area. |
| E3 | https://doi.org/10.1016/j.scitotenv.2011.09.003; Author abstract, seven-site design and reported site groups. | supports | In a subsequent comparison of seven Cunha Baixa sampling sites, the investigators identified D, F and G as sites with comparatively low microbial activity. Site A also showed impaired soil enzyme activity. These results concern a mixture of contaminants. |
| E4 | https://doi.org/10.1016/j.scitotenv.2011.09.003; Author abstract, relationships among enzyme activities and metal measurements. | supports | Across the seven-site comparison, several soil enzyme activities were inversely associated with metal concentrations, including uranium, aluminium, beryllium and copper. The comparison cannot isolate the contribution of uranium from the other metals. |

## Limits And Additional Notes

- The survey compared samples from different field settings and seasons. Soil enzyme assays were made on collected soil.
- No site-specific magnitude for enzyme inhibition at D is asserted. The separate fauna feeding assay is outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T042144Z-cunha-baixa-mine-soil-ecological-function
kind: record
repository: CultureBotAI/HabitatMech
title: Mixed-metal contamination and soil enzyme activity in the Cunha Baixa field
  survey
started_at: '2026-12-17T04:20:07.829479Z'
finished_at: '2026-12-17T04:21:44.377930Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the earlier soil characterization in the publisher Results
    and the later seven-site design and conclusions in the authors’ PubMed abstract
    and article preview. A separate ten-site feeding study could not assign its low-activity
    contrast to a named soil from the accessible evidence.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil D had elevated uranium and was among the Cunha Baixa sites with low
  microbial activity. Across the survey, lower soil enzyme activities were associated
  with several metals. The study did not distinguish the effects of individual metals.
source:
  git_revision: 78d064dc236b3e23cecfee259d83f9028129c6c7
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/uranium_contaminated.yaml
    sha256: ce153a3f06d2ad135b211f59c691b272d1017efd125f67cd11b9359d21b68aec
    role: target
  - path: reviews/structured/20261215T212847Z-ili-uranium-agricultural-soil/review.yaml
    sha256: f999e75b5cff35c50fdfcee5903f70fcbd670ea8db27d43452fa2e72536f368f
    role: context
targets:
- target_id: habitatmech:GOLD.d722422e31
  label: uranium-contaminated soil
  path: data/habitats/terrestrial/uranium_contaminated.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Authoritative study graph
scope:
  description: Soil at site D and the regional enzyme-activity comparison in the Cunha
    Baixa environmental studies. The measured sites had several co-occurring metal
    contaminants.
  selection: The earlier field characterization explicitly identified elevated uranium
    in soil D. D is among the seven named sites investigated in the subsequent assessment
    of microbial activity.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d722422e31
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/uranium_contaminated.yaml
  locator: Native identity and source attestation
  summary: The earlier field characterization explicitly identified elevated uranium
    in soil D. D is among the seven named sites investigated in the subsequent assessment
    of microbial activity.
  snapshot_sha256: ce153a3f06d2ad135b211f59c691b272d1017efd125f67cd11b9359d21b68aec
  accessed_at: '2026-12-17T04:21:44.377930Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2007.07.053
  locator: Results, comparison of soils B and D and text accompanying Figure 3.
  summary: At Cunha Baixa in Portugal the field soil designated D contained elevated
    uranium. Antunes and colleagues reported approximately pH 8 for the B and D soils
    and documented substantial variation in other soil properties across the study
    area.
  snapshot_sha256: 9a21f3e5515c272c261390dca22c4cfbfe089983a4926fddb8eb834fa14e8262
  accessed_at: '2026-12-17T04:21:44.377930Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2011.09.003
  locator: Author abstract, seven-site design and reported site groups.
  summary: In a subsequent comparison of seven Cunha Baixa sampling sites, the investigators
    identified D, F and G as sites with comparatively low microbial activity. Site
    A also showed impaired soil enzyme activity. These results concern a mixture of
    contaminants.
  snapshot_sha256: 4532086c77581eb6312ddb73ab27854dd2ae8b5d69223b468e52ad43467b35f1
  accessed_at: '2026-12-17T04:21:44.377930Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2011.09.003
  locator: Author abstract, relationships among enzyme activities and metal measurements.
  summary: Across the seven-site comparison, several soil enzyme activities were inversely
    associated with metal concentrations, including uranium, aluminium, beryllium
    and copper. The comparison cannot isolate the contribution of uranium from the
    other metals.
  snapshot_sha256: 4532086c77581eb6312ddb73ab27854dd2ae8b5d69223b468e52ad43467b35f1
  accessed_at: '2026-12-17T04:21:44.377930Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/uranium_contaminated.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d722422e31
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/cunha-baixa-mine-soil-ecological-function/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d722422e31
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/cunha-baixa-mine-soil-ecological-function/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/cunha-baixa-mine-soil-ecological-function/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d722422e31
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil microbial activity across the Cunha Baixa mining district
  outcome: supported
  summary: At Cunha Baixa in Portugal the field soil designated D contained elevated
    uranium. Antunes and colleagues reported approximately pH 8 for the B and D soils
    and documented substantial variation in other soil properties across the study
    area. In a subsequent comparison of seven Cunha Baixa sampling sites, the investigators
    identified D, F and G as sites with comparatively low microbial activity. Site
    A also showed impaired soil enzyme activity. These results concern a mixture of
    contaminants. Across the seven-site comparison, several soil enzyme activities
    were inversely associated with metal concentrations, including uranium, aluminium,
    beryllium and copper. The comparison cannot isolate the contribution of uranium
    from the other metals.
  target_ids:
  - habitatmech:GOLD.d722422e31
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: cunha-baixa-mine-soil-ecological-function
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Low activity of soil microbes coincided with mixed-metal contamination in
    the field assessment
  description: At Cunha Baixa in Portugal the field soil designated D contained elevated
    uranium. Antunes and colleagues reported approximately pH 8 for the B and D soils
    and documented substantial variation in other soil properties across the study
    area. In a subsequent comparison of seven Cunha Baixa sampling sites, the investigators
    identified D, F and G as sites with comparatively low microbial activity. Site
    A also showed impaired soil enzyme activity. These results concern a mixture of
    contaminants. Across the seven-site comparison, several soil enzyme activities
    were inversely associated with metal concentrations, including uranium, aluminium,
    beryllium and copper. The comparison cannot isolate the contribution of uranium
    from the other metals.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.d722422e31
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the verified D soil and distinguish its reported microbial activity
    from the associations across the seven sites.
  finding_ids:
  - F1
  acceptance_checks:
  - Use primary soil characterization to establish elevated uranium in the named soil.
  - Keep the multi-site association separate from a causal effect of any one metal.
  target_ids:
  - habitatmech:GOLD.d722422e31
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Authoritative study graph
limitations:
- The survey compared samples from different field settings and seasons. Soil enzyme
  assays were made on collected soil.
- No site-specific magnitude for enzyme inhibition at D is asserted. The separate
  fauna feeding assay is outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T212847Z-ili-uranium-agricultural-soil
  relationship: The predecessor described a phosphate amendment in a laboratory test.
    The present study reports observed biological activity across a contaminated field
    setting and treats mixed-metal exposure as a limitation.
```
