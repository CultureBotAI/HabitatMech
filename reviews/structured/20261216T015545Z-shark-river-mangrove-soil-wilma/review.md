# Add measured mangrove soil deposition and elevation after Hurricane Wilma

- Review: 20261216T015545Z-shark-river-mangrove-soil-wilma
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:51:39Z
- Finished UTC: 2026-12-16T01:55:45.505057Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Separate field measurements captured a 37.0 mm deposit and a 42.8 mm rise of the soil surface at the Shark River monitoring site.

## Scope And Provenance

The review considers the two physical measurements from one mangrove forest site across Hurricane Wilma.

Selection: The terrestrial ENVO soil owner and one Shark River mangrove forest field site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000138 | data/habitats/terrestrial/mangrove_biome_soil.yaml | generated | mangrove biome soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current closed schema | passed | True | ENVO:02000138 | The complete existing mangrove soil record passed validation. |
| Strict baseline | passed | True | ENVO:02000138 | The existing graph-bearing record passed strict validation. |
| Native augmented graph | passed | True | ENVO:02000138 | The native loader accepted the field addition alongside the Craig incubation. |
| Strict proposed record | passed | True | ENVO:02000138 | The native projection changed only the selected owner and its augmented record passed strict validation. |

## Scientific And Domain Assessments

### Field material and separate native owners

identity: supported. Targets: ENVO:02000138.

The monitored mangrove peat is soil in the Shark River mangrove forest. The study supplies no new GOLD membership or mapping information.

### Observed surface deposit and elevation

graph: supported. Targets: ENVO:02000138.

Marker plots measured the new surface deposit. A separate instrument measured surface elevation relative to bedrock. The before/after observations characterize a single natural hurricane at the field site.

### Previous measurement and finding scopes

evidence: supported. Targets: ENVO:02000138.

The Craig incubation and its native graph history remain intact. The open F2 mapping finding belongs to the aquatic GOLD sibling.

## Findings

### F1: Add measured mangrove soil deposition and elevation after Hurricane Wilma

minor / open / confirmed; issue key: envo-02000138-shark-river-wilma-soil-elevation.

The review considers the two physical measurements from one mangrove forest site across Hurricane Wilma.

## Recommended Actions And Acceptance Checks

### A1

Append the observed Shark River contrasts to the terrestrial mangrove biome soil graph overlay.

- Check the field units, pre/post dates, three local benchmark groups and difference between the abstract and Table 2 standard errors.
- Verify the pre-existing Craig graph and associated joint review finding, both historical source IDs and the sibling mapping finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mangrove_biome_soil.yaml; Complete ENVO terrestrial record, GOLD attestation and Craig et al. incubation | supports | The record covers soil located in a mangrove biome. Two GOLD IDs share the terrestrial path with 18 ORGANISM assertions. The existing experiment measured nitrogen treatment responses in a homogenized Florida soil incubation. |
| E2 | https://doi.org/10.1672/08-125.1; Whelan et al. 2009, pp. 17–18, Methods and storm-deposition Results | supports | Three groups of benchmarks in one Shark River mangrove forest monitored the peat soil over limestone. The groups were within 18 m of each other. Four marker plots per group measured local deposition. |
| E3 | https://doi.org/10.1672/08-125.1; Storm deposition Results, p. 18, Table 2, p. 20, and abstract, p. 16 | supports | The grey carbonate material deposited above dark peat averaged 37.0 mm at the benchmark groups. The Results and Table 2 give SE 0.5 mm. The abstract gives SE 3.0 mm. The nearer river-bank samples are a different location. |
| E4 | https://doi.org/10.1672/08-125.1; Soil accretion and elevation Results, Figure 2 and Table 2 on pp. 19–20 | supports | The deep rod surface elevation tables recorded a mean rise of 42.8 mm (SE 3.3 mm) between June 13 and November 9, 2005. This is the change in elevation of the soil surface relative to the deep benchmark. |
| E5 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; F38, joint Craig nitrogen graph follow-up | supports | The earlier native follow-up resolved the Craig community-diversity node-type issue for both graph owners. |
| E6 | reviews/structured/20261012T042007Z-mangrove_soil-followup/review.yaml; F1 and F2 on the marine intertidal GOLD owner | supports | The other GOLD owner retains the resolved context-parent issue and open mapping-endpoint issue. Both have a target distinct from the terrestrial ENVO record. |

## Limits And Additional Notes

- Three benchmark groups within one forest site quantify local spatial variation. The sampling interval brackets a natural event, with no independent unexposed control forest.
- Marker accretion and bedrock-referenced surface elevation are different measurements. The abstract and Table 2 report different SEs for accretion.
- The instruments that could have tested a hydrological explanation were damaged in the storm. The measured elevation difference does not establish pore-water forcing or a specific subsurface mechanism.
- The aquatic GOLD sibling’s mapping-endpoint finding remains open. The terrestrial ENVO target has a CLOSE item decision and has 18 frozen GOLD ORGANISM assertions. No accession is linked to Shark River.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T015545Z-shark-river-mangrove-soil-wilma
kind: record
repository: CultureBotAI/HabitatMech
title: Add measured mangrove soil deposition and elevation after Hurricane Wilma
started_at: '2026-12-16T01:51:39Z'
finished_at: '2026-12-16T01:55:45.505057Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mangrove_biome_soil.yaml
    sha256: aaf4659f576f595c6cfff83dabe3f74903ec55338a201897e5e1dbbb5e6d0dd3
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/mangrove_biome_soil.yaml
    sha256: e5536be8b013880e764579bbd8fd9bde7b3572742ecf7995f86ca4a5f67eaa4a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T035128Z-mangrove_soil/review.yaml
    sha256: 8e9520d37bfa91611d13f5f69037e35800eaad38178d317777f5626cd70be0b5
    role: context
  - path: reviews/structured/20261012T042007Z-mangrove_soil-followup/review.yaml
    sha256: 096df076abf20a8650a0968efd787b99a84e95b24bae8d36818f8580a6a04988
    role: context
  - path: reviews/structured/20261210T182714Z-mangrove-soil-nitrogen-causal-audit/review.yaml
    sha256: 56bdb6d7f79ed5d4e63fd86696d7e79e74d883221348782ae68cf315d8548b13
    role: context
  - path: reviews/structured/20261210T183356Z-mangrove-soil-applied-nitrogen-graphs/review.yaml
    sha256: 9397cdfbb17e7149480d1511958390f5ca5427f31d79273d9d1b967163d7f4e3
    role: context
  - path: reviews/structured/20261211T124006Z-mangrove-diversity-graph-rebased/review.yaml
    sha256: 9b2e759fdd20dbf86d512d058bee4bfcb69607b7cd827b75002511b6d84bb9ed
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: ENVO:02000138
  path: data/habitats/terrestrial/mangrove_biome_soil.yaml
  kind: generated
  label: mangrove biome soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Terrestrial mangrove soil graph overlay
scope:
  description: The review considers the two physical measurements from one mangrove
    forest site across Hurricane Wilma.
  selection: The terrestrial ENVO soil owner and one Shark River mangrove forest field
    site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:02000138
summary: Separate field measurements captured a 37.0 mm deposit and a 42.8 mm rise
  of the soil surface at the Shark River monitoring site.
checks:
- check_id: C1
  name: Current closed schema
  command: just validate data/habitats/terrestrial/mangrove_biome_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The complete existing mangrove soil record passed validation.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/mangrove_biome_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The existing graph-bearing record passed strict validation.
- check_id: C3
  name: Native augmented graph
  command: just validate-causal .temp/shark-river-wilma-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native loader accepted the field addition alongside the Craig incubation.
- check_id: C4
  name: Strict proposed record
  command: just validate-strict .temp/shark-river-wilma-soil/mangrove_biome_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native projection changed only the selected owner and its augmented
    record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mangrove_biome_soil.yaml
  locator: Complete ENVO terrestrial record, GOLD attestation and Craig et al. incubation
  summary: The record covers soil located in a mangrove biome. Two GOLD IDs share
    the terrestrial path with 18 ORGANISM assertions. The existing experiment measured
    nitrogen treatment responses in a homogenized Florida soil incubation.
  support: supports
  accessed_at: '2026-12-16T01:55:45.500419Z'
  snapshot_sha256: e5536be8b013880e764579bbd8fd9bde7b3572742ecf7995f86ca4a5f67eaa4a
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1672/08-125.1
  locator: Whelan et al. 2009, pp. 17–18, Methods and storm-deposition Results
  summary: Three groups of benchmarks in one Shark River mangrove forest monitored
    the peat soil over limestone. The groups were within 18 m of each other. Four
    marker plots per group measured local deposition.
  support: supports
  accessed_at: '2026-12-16T01:55:45.500419Z'
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1672/08-125.1
  locator: Storm deposition Results, p. 18, Table 2, p. 20, and abstract, p. 16
  summary: The grey carbonate material deposited above dark peat averaged 37.0 mm
    at the benchmark groups. The Results and Table 2 give SE 0.5 mm. The abstract
    gives SE 3.0 mm. The nearer river-bank samples are a different location.
  support: supports
  accessed_at: '2026-12-16T01:55:45.500419Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1672/08-125.1
  locator: Soil accretion and elevation Results, Figure 2 and Table 2 on pp. 19–20
  summary: The deep rod surface elevation tables recorded a mean rise of 42.8 mm (SE
    3.3 mm) between June 13 and November 9, 2005. This is the change in elevation
    of the soil surface relative to the deep benchmark.
  support: supports
  accessed_at: '2026-12-16T01:55:45.500419Z'
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: F38, joint Craig nitrogen graph follow-up
  summary: The earlier native follow-up resolved the Craig community-diversity node-type
    issue for both graph owners.
  support: supports
  accessed_at: '2026-12-16T01:55:45.500419Z'
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261012T042007Z-mangrove_soil-followup/review.yaml
  locator: F1 and F2 on the marine intertidal GOLD owner
  summary: The other GOLD owner retains the resolved context-parent issue and open
    mapping-endpoint issue. Both have a target distinct from the terrestrial ENVO
    record.
  support: supports
  accessed_at: '2026-12-16T01:55:45.500419Z'
  snapshot_sha256: 096df076abf20a8650a0968efd787b99a84e95b24bae8d36818f8580a6a04988
assessments:
- assessment_id: A1
  area: identity
  topic: Field material and separate native owners
  outcome: supported
  target_ids:
  - ENVO:02000138
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The monitored mangrove peat is soil in the Shark River mangrove forest.
    The study supplies no new GOLD membership or mapping information.
- assessment_id: A2
  area: graph
  topic: Observed surface deposit and elevation
  outcome: supported
  target_ids:
  - ENVO:02000138
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Marker plots measured the new surface deposit. A separate instrument measured
    surface elevation relative to bedrock. The before/after observations characterize
    a single natural hurricane at the field site.
- assessment_id: A3
  area: evidence
  topic: Previous measurement and finding scopes
  outcome: supported
  target_ids:
  - ENVO:02000138
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The Craig incubation and its native graph history remain intact. The open
    F2 mapping finding belongs to the aquatic GOLD sibling.
findings:
- finding_id: F1
  issue_key: envo-02000138-shark-river-wilma-soil-elevation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Add measured mangrove soil deposition and elevation after Hurricane Wilma
  description: The review considers the two physical measurements from one mangrove
    forest site across Hurricane Wilma.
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
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Terrestrial mangrove soil graph overlay
actions:
- action_id: A1
  description: Append the observed Shark River contrasts to the terrestrial mangrove
    biome soil graph overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Terrestrial mangrove soil graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the field units, pre/post dates, three local benchmark groups and difference
    between the abstract and Table 2 standard errors.
  - Verify the pre-existing Craig graph and associated joint review finding, both
    historical source IDs and the sibling mapping finding.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The scientific follow-up resolved the earlier joint Craig node-type
    finding. The applied incubation remains intact.
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T042007Z-mangrove_soil-followup
  relationship: The marine intertidal GOLD sibling retains its separate open mapping-endpoint
    finding.
limitations:
- Three benchmark groups within one forest site quantify local spatial variation.
  The sampling interval brackets a natural event, with no independent unexposed control
  forest.
- Marker accretion and bedrock-referenced surface elevation are different measurements.
  The abstract and Table 2 report different SEs for accretion.
- The instruments that could have tested a hydrological explanation were damaged in
  the storm. The measured elevation difference does not establish pore-water forcing
  or a specific subsurface mechanism.
- The aquatic GOLD sibling’s mapping-endpoint finding remains open. The terrestrial
  ENVO target has a CLOSE item decision and has 18 frozen GOLD ORGANISM assertions.
  No accession is linked to Shark River.
```
