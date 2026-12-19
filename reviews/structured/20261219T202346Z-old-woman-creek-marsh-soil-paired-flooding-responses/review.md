# Check paired field-grab responses to flooding in Old Woman Creek transition soil

- Review: 20261219T202346Z-old-woman-creek-marsh-soil-paired-flooding-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:22:19.066371Z
- Finished UTC: 2026-12-19T20:23:46.611366Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The lower day-36 Mouth biomass-C mean under flooding was driven by one large decrease; three of four matched grabs increased. Enzyme potential was higher in all paired grabs through day 21, then in two of four Mouth grabs and four of four Red Trail grabs at day 36.

## Scope And Provenance

Microbial biomass carbon and potential β-glucosidase in A-horizon soil from the two freshwater marsh-transition sites at Old Woman Creek.

Selection: The native habitat is explicitly the wetland–upland boundary of a freshwater marsh. The original studied the forest-retreat and marsh-migration A horizon at two Old Woman Creek sites. The other seven incubation sites were excluded.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a0971c358282cd0c5a79d34673645033f89b8cea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |

## Scientific And Domain Assessments

### Within-grab response directions and site means in the EXCHANGE soil data

evidence: supported. Targets: habitatmech:GOLD.04d1069c2d.

At day 36, flooded aliquots had higher microbial C than their paired controls in three of four Mouth grabs. The remaining grab decreased by 446.7 µg C/g, outweighing increases of 52.5, 41.7 and 140.0 µg C/g. All four Red Trail grabs had higher microbial C under flooding. Separate aliquots of the same source grabs were harvested on successive dates. At days 1, 7, 14 and 21, all four source grabs at each site had higher potential activity under flooding than in their paired controls. At day 36 this held for two of four Mouth grabs and all four Red Trail grabs. Destructive harvests at successive dates used aliquots from these same field grabs.

## Findings

### F1: Treatment means mask opposing changes among matched soil grabs at Mouth

minor / open / confirmed; issue key: old-woman-creek-marsh-soil-paired-flooding-responses.

The two existing notes retain site-level means. The deposit pairs aliquots by field grab, allowing the agreement among grabs to be assessed without additional independence assumptions.

## Recommended Actions And Acceptance Checks

### ACT1

Add matched field-grab directions to the two existing soil microbial-carbon and potential β-glucosidase evidence notes.

- Retain both existing evidence references, endpoints and site means.
- Change only the two evidence-note strings and append a native history event.
- Check the sample-key join for each endpoint, site and date, and verify the direction counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.04d1069c2d; EXCHANGE community graph, existing microbial-carbon and hydrolysis edges | supports | The existing notes provide site means and dispersion at the two sites. |
| E2 | https://doi.org/10.15485/3030219; Sample-identification key, K008 and K011, source field-grab identifiers on five harvest dates | supports | The same field-source grabs recur across the destructive harvests. |
| E3 | https://doi.org/10.15485/3030219; Processed microbial C, paired samples 97–104 and 109–116 at day 36 | supports | At day 36, flooded aliquots had higher microbial C than their paired controls in three of four Mouth grabs. The remaining grab decreased by 446.7 µg C/g, outweighing increases of 52.5, 41.7 and 140.0 µg C/g. All four Red Trail grabs had higher microbial C under flooding. Separate aliquots of the same source grabs were harvested on successive dates. |
| E4 | https://doi.org/10.15485/3030219; Processed hydrolytic enzymes, K008 and K011 across five dates | supports | At days 1, 7, 14 and 21, all four source grabs at each site had higher potential activity under flooding than in their paired controls. At day 36 this held for two of four Mouth grabs and all four Red Trail grabs. Destructive harvests at successive dates used aliquots from these same field grabs. |

## Limits And Additional Notes

- Four original field grabs per site supplied both treatment arms at every harvest. Independent harvest aliquots do not supply additional field replicates.
- Site-specific paired contrasts are descriptive. The standardized enzyme assay measures potential and does not directly quantify hydrolysis in field soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T202346Z-old-woman-creek-marsh-soil-paired-flooding-responses
kind: record
repository: CultureBotAI/HabitatMech
title: Check paired field-grab responses to flooding in Old Woman Creek transition
  soil
started_at: '2026-12-19T20:22:19.066371Z'
finished_at: '2026-12-19T20:23:46.611366Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Recomputed the matched comparisons from three original source
    files and checked the sample identifiers, units and count of rising responses
    against an independent reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The lower day-36 Mouth biomass-C mean under flooding was driven by one large
  decrease; three of four matched grabs increased. Enzyme potential was higher in
  all paired grabs through day 21, then in two of four Mouth grabs and four of four
  Red Trail grabs at day 36.
source:
  git_revision: a0971c358282cd0c5a79d34673645033f89b8cea
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 149ea7f65a48a8a741802906a8bdc3e4a68079d2ef5b333180cf407ba9e51087
    role: target
  - path: reviews/structured/20261219T175156Z-old-woman-creek-exchange-marsh-transition-soil-microbial-carbon/review.yaml
    sha256: 1796706f326ca99bfd46458067f958d1431b88dcb28be6c7c0f06d7583c77240
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  label: wetland-upland transition freshwater marsh soil
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
scope:
  description: Microbial biomass carbon and potential β-glucosidase in A-horizon soil
    from the two freshwater marsh-transition sites at Old Woman Creek.
  selection: The native habitat is explicitly the wetland–upland boundary of a freshwater
    marsh. The original studied the forest-retreat and marsh-migration A horizon at
    two Old Woman Creek sites. The other seven incubation sites were excluded.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.04d1069c2d
  locator: EXCHANGE community graph, existing microbial-carbon and hydrolysis edges
  summary: The existing notes provide site means and dispersion at the two sites.
  snapshot_sha256: 149ea7f65a48a8a741802906a8bdc3e4a68079d2ef5b333180cf407ba9e51087
  accessed_at: '2026-12-19T20:23:46.611366Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.15485/3030219
  locator: Sample-identification key, K008 and K011, source field-grab identifiers
    on five harvest dates
  summary: The same field-source grabs recur across the destructive harvests.
  snapshot_sha256: 261eb310f44723b24af9abcc5cf9f29c4668fa740c0076182c644c37d68b1795
  accessed_at: '2026-12-19T20:23:46.611366Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.15485/3030219
  locator: Processed microbial C, paired samples 97–104 and 109–116 at day 36
  summary: At day 36, flooded aliquots had higher microbial C than their paired controls
    in three of four Mouth grabs. The remaining grab decreased by 446.7 µg C/g, outweighing
    increases of 52.5, 41.7 and 140.0 µg C/g. All four Red Trail grabs had higher
    microbial C under flooding. Separate aliquots of the same source grabs were harvested
    on successive dates.
  snapshot_sha256: 157bc3dfcd01d5e9b876b5deefef3101dc543f602bd59b4c47def3dd0c94f351
  accessed_at: '2026-12-19T20:23:46.611366Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15485/3030219
  locator: Processed hydrolytic enzymes, K008 and K011 across five dates
  summary: At days 1, 7, 14 and 21, all four source grabs at each site had higher
    potential activity under flooding than in their paired controls. At day 36 this
    held for two of four Mouth grabs and all four Red Trail grabs. Destructive harvests
    at successive dates used aliquots from these same field grabs.
  snapshot_sha256: e5629df4dcc7c97069ad14597ab645c5270d9f0fb2f8d97be2a8076be1105536
  accessed_at: '2026-12-19T20:23:46.611366Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/old-woman-creek-marsh-soil-paired-flooding-responses/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/old-woman-creek-marsh-soil-paired-flooding-responses/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/old-woman-creek-marsh-soil-paired-flooding-responses/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Within-grab response directions and site means in the EXCHANGE soil data
  outcome: supported
  summary: At day 36, flooded aliquots had higher microbial C than their paired controls
    in three of four Mouth grabs. The remaining grab decreased by 446.7 µg C/g, outweighing
    increases of 52.5, 41.7 and 140.0 µg C/g. All four Red Trail grabs had higher
    microbial C under flooding. Separate aliquots of the same source grabs were harvested
    on successive dates. At days 1, 7, 14 and 21, all four source grabs at each site
    had higher potential activity under flooding than in their paired controls. At
    day 36 this held for two of four Mouth grabs and all four Red Trail grabs. Destructive
    harvests at successive dates used aliquots from these same field grabs.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: old-woman-creek-marsh-soil-paired-flooding-responses
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Treatment means mask opposing changes among matched soil grabs at Mouth
  description: The two existing notes retain site-level means. The deposit pairs aliquots
    by field grab, allowing the agreement among grabs to be assessed without additional
    independence assumptions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add matched field-grab directions to the two existing soil microbial-carbon
    and potential β-glucosidase evidence notes.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both existing evidence references, endpoints and site means.
  - Change only the two evidence-note strings and append a native history event.
  - Check the sample-key join for each endpoint, site and date, and verify the direction
    counts.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- Four original field grabs per site supplied both treatment arms at every harvest.
  Independent harvest aliquots do not supply additional field replicates.
- Site-specific paired contrasts are descriptive. The standardized enzyme assay measures
  potential and does not directly quantify hydrolysis in field soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T175156Z-old-woman-creek-exchange-marsh-transition-soil-microbial-carbon
  relationship: Refines the paired source-grab interpretation of the two measured
    soil endpoint contrasts in the previous EXCHANGE review.
```
