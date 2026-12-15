# Hydraulic residence and nitrate removal in agricultural drainage woodchip reactors

- Review: 20261215T133812Z-woodchip-reactor-residence-time-and-source-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:31:54.422618Z
- Finished UTC: 2026-12-15T13:38:12.604298Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Longer hydraulic residence increased the nitrate concentration drop yet reduced nitrogen removed per unit of reactor volume per day. Two unrelated citations also occur in the six decision and definition notes for the reactor and related records.

## Scope And Provenance

One pilot-scale woodchip drainage experiment and citation checks for three related records.

Selection: The woodchip reactor and the two additional records with the same pair of erroneous citations.
Coverage: partial; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b076c78736 | data/habitats/engineered/woodchip_bioreactor_wbr.yaml | generated | woodchip denitrifying bioreactor |
| habitatmech:GOLD.9097df4ce9 | data/habitats/engineered/denitrification.yaml | generated | denitrifying bioreactor |
| habitatmech:GOLD.0c54014f15 | data/habitats/engineered/wood_chips.yaml | generated | waste wood chips |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Candidate | passed | True | habitatmech:GOLD.b076c78736 | The proposed graph passed native validation. |
| Strict projection | passed | True | habitatmech:GOLD.b076c78736, habitatmech:GOLD.9097df4ce9, habitatmech:GOLD.0c54014f15 | The projected three records had zero strict errors. |
| Whole corpus | passed | True | habitatmech:GOLD.b076c78736, habitatmech:GOLD.9097df4ce9, habitatmech:GOLD.0c54014f15 | Three of 3,218 concepts changed. The assigned paths, source assertions and unrelated records were preserved. |
| Existing woodchip denitrifying bioreactor | passed | True | habitatmech:GOLD.b076c78736 | The current record passed native validation. |
| Existing denitrifying bioreactor | passed | True | habitatmech:GOLD.9097df4ce9 | The current record passed native validation. |
| Existing waste wood chips | passed | True | habitatmech:GOLD.0c54014f15 | The current record passed native validation. |

## Scientific And Domain Assessments

### Rate units and source agreement

evidence: supported. Targets: habitatmech:GOLD.b076c78736.

The three reactor groups are ordered identically for both sources. The reported concentration means differ in magnitude at 8 and 16 hours, while the rounded mass removal rates agree across all three groups.

### Definition references in three related wood and reactor records

evidence: concern. Targets: habitatmech:GOLD.b076c78736, habitatmech:GOLD.9097df4ce9, habitatmech:GOLD.0c54014f15.

Both cited identifiers resolve to unrelated publications. The frozen source rows support the material and apparatus contexts. Martin and Jang independently describe woodchip bioreactors used to treat agricultural drainage.

## Findings

### F1: Three record definitions cite unrelated studies

major / open / confirmed; issue key: woodchip-denitrifying-bioreactor-definition-citation-mismatch.

The PMID and DOI in six authoritative notes resolve to studies outside the claimed wood and reactor contexts.

### F2: The pilot drainage treatment response is absent

minor / open / confirmed; issue key: woodchip-pilot-agricultural-drainage-flow-and-nitrate-response.

A nine-reactor study and its original data support two contrasting nitrate-removal endpoints.

## Recommended Actions And Acceptance Checks

### ACT1

Correct the six citation notes while retaining the three source identities and existing definitions.

- Check the exact source rows, identifiers and original publications.
- Preserve every unrelated row and field.

### ACT2

Add the pilot-scale nitrate concentration and volumetric mass-balance comparisons.

- Attribute the numerical results to the paper and the deposited workbook separately.
- Force the native canary and check its graph, event and evidence references.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; Three identified curator notes | supports | Both bibliographic identifiers appear in the decision notes for the woodchip reactor, its parent reactor and waste wood chips. |
| E2 | curation/term_requests.tsv; Three corresponding term-request notes | supports | The same pair is cited as support for the three definitions. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/27344551/; PubMed indexed title and DOI | supports | The PMID resolves to a publication on Mendelian inheritance. |
| E4 | https://doi.org/10.1016/j.ecoleng.2016.06.038; Crossref journal and registered title | supports | The DOI resolves to a microalgal wastewater-treatment study. |
| E5 | https://doi.org/10.1016/j.jenvman.2019.01.025; Published study and USDA author technical abstract | supports | Nine pilot-scale woodchip reactors received drainage water at three controlled flows. Longer nominal residence increased the inlet-to-outlet concentration decrease and reduced the rate of nitrogen mass removal per unit reactor volume. |
| E6 | https://doi.org/10.17632/r6twfbydk3.1; Version 1, Summary Data, rows 4 through 6, columns A, G and L | supports | The workbook shows the same directions and reproduces the published mass removal rates to one decimal place. Its two longer-residence concentration differences are 4.53 and 8.07 mg N/L. The paper reports 5.5 and 7.5 mg N/L. |
| E7 | https://doi.org/10.3389/fmicb.2019.00635; Introduction and description of the agricultural drainage reactor | supports | Jang and colleagues describe the woodchip reactor and the function of its packing as a carbon source. |
| E8 | https://www.iastatedigitalpress.com/farmreports/article/id/362/; Iowa State research farm report, Materials and Methods | supports | The research farm team reports three replications for each of the three nominal residence times. |
| E9 | data/raw/gold_ecosystem_paths.tsv; Three frozen GOLD paths | supports | The source places denitrification under bioreactor, woodchip reactor under that category, and wood chips under solid brown waste. Source categories do not establish reactor chemistry for all members. |

## Limits And Additional Notes

- The controlled flows also changed incoming water and nitrate loads. The endpoint is net removal from the water.
- The exact intent of all GOLD denitrification-path members and the particle-size distribution of the waste wood record remain separate source-scope questions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
kind: batch
review_id: 20261215T133812Z-woodchip-reactor-residence-time-and-source-citations
repository: CultureBotAI/HabitatMech
title: Hydraulic residence and nitrate removal in agricultural drainage woodchip reactors
started_at: '2026-12-15T13:31:54.422618Z'
finished_at: '2026-12-15T13:38:12.604298Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original article, author report, versioned
    workbook and bibliographic records.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Longer hydraulic residence increased the nitrate concentration drop yet reduced
  nitrogen removed per unit of reactor volume per day. Two unrelated citations also
  occur in the six decision and definition notes for the reactor and related records.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/denitrification.yaml
    sha256: 85375959477925ff87ea02ce44887a1675e1857cef1d5cf74b501453d1cbae06
    role: target
  - path: data/habitats/engineered/wood_chips.yaml
    sha256: ef8e50bb933c55949fe6e5ae9f3695894107506b213553db1f8ed83f5c7685ef
    role: target
  - path: data/habitats/engineered/woodchip_bioreactor_wbr.yaml
    sha256: aef29b55757ebfb604265c66b81052bfe180c231dc64566429cce52dc59783fb
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261011T092157Z-denitrification/review.yaml
    sha256: 0db36904a6bd1be3129233602107296e2f273ad3b4aef49f049c87a19d0533b1
    role: context
  - path: reviews/structured/20261011T200033Z-wood_chips/review.yaml
    sha256: 5ba41003b485132c359841f5a0fa01bca5cf6dd68ab63e2d909d693310fe9c99
    role: context
  - path: reviews/structured/20261011T200039Z-woodchip_bioreactor_wbr/review.yaml
    sha256: 6a4a2d91b49b36b3f198233a641b72019c15113dfe35e89d5f20a535fad8469c
    role: context
targets:
- target_id: habitatmech:GOLD.b076c78736
  kind: generated
  label: woodchip denitrifying bioreactor
  path: data/habitats/engineered/woodchip_bioreactor_wbr.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation table, exact identifier row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation table, exact identifier row
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/woodchip_bioreactor_wbr.yaml
    role: Authoritative reactor mechanism overlay
- target_id: habitatmech:GOLD.9097df4ce9
  kind: generated
  label: denitrifying bioreactor
  path: data/habitats/engineered/denitrification.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation table, exact identifier row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation table, exact identifier row
- target_id: habitatmech:GOLD.0c54014f15
  kind: generated
  label: waste wood chips
  path: data/habitats/engineered/wood_chips.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation table, exact identifier row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation table, exact identifier row
scope:
  description: One pilot-scale woodchip drainage experiment and citation checks for
    three related records.
  selection: The woodchip reactor and the two additional records with the same pair
    of erroneous citations.
  coverage: partial
  population_size: 3
  reviewed_target_ids:
  - habitatmech:GOLD.b076c78736
  - habitatmech:GOLD.9097df4ce9
  - habitatmech:GOLD.0c54014f15
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: Three identified curator notes
  summary: Both bibliographic identifiers appear in the decision notes for the woodchip
    reactor, its parent reactor and waste wood chips.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Three corresponding term-request notes
  summary: The same pair is cited as support for the three definitions.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
- evidence_id: E3
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/27344551/
  locator: PubMed indexed title and DOI
  summary: The PMID resolves to a publication on Mendelian inheritance.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: a858bfc0d0277a990acf5e32a270dfb1a1ee0bc8af6b8ff29d1d1c45c0543943
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2016.06.038
  locator: Crossref journal and registered title
  summary: The DOI resolves to a microalgal wastewater-treatment study.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: d2a79da4e5c78bc4d68651c56df689b7194fbc7e86c5b13f047a9cd8228a5a3b
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2019.01.025
  locator: Published study and USDA author technical abstract
  summary: Nine pilot-scale woodchip reactors received drainage water at three controlled
    flows. Longer nominal residence increased the inlet-to-outlet concentration decrease
    and reduced the rate of nitrogen mass removal per unit reactor volume.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.17632/r6twfbydk3.1
  locator: Version 1, Summary Data, rows 4 through 6, columns A, G and L
  summary: The workbook shows the same directions and reproduces the published mass
    removal rates to one decimal place. Its two longer-residence concentration differences
    are 4.53 and 8.07 mg N/L. The paper reports 5.5 and 7.5 mg N/L.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: 89aead069b7a9d6cd7fa28ef84c53223d978601255e0735070835f04dd9b0628
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.00635
  locator: Introduction and description of the agricultural drainage reactor
  summary: Jang and colleagues describe the woodchip reactor and the function of its
    packing as a carbon source.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: 31da0c7dd1733c30196cd101a5832231abaea5e131a627dc2010723d3e62d53f
- evidence_id: E8
  kind: primary_source
  reference: https://www.iastatedigitalpress.com/farmreports/article/id/362/
  locator: Iowa State research farm report, Materials and Methods
  summary: The research farm team reports three replications for each of the three
    nominal residence times.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Three frozen GOLD paths
  summary: The source places denitrification under bioreactor, woodchip reactor under
    that category, and wood chips under solid brown waste. Source categories do not
    establish reactor chemistry for all members.
  accessed_at: '2026-12-15T13:38:12.604298Z'
  support: supports
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
checks:
- check_id: C1
  name: Candidate
  command: just validate-causal .temp/woodchip-water/candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b076c78736
  summary: The proposed graph passed native validation.
- check_id: C2
  name: Strict projection
  command: just validate-strict .temp/woodchip-water/woodchip_bioreactor_wbr.yaml
    .temp/woodchip-water/denitrification.yaml .temp/woodchip-water/wood_chips.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b076c78736
  - habitatmech:GOLD.9097df4ce9
  - habitatmech:GOLD.0c54014f15
  summary: The projected three records had zero strict errors.
- check_id: C3
  name: Whole corpus
  command: python .temp/woodchip-water/project.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b076c78736
  - habitatmech:GOLD.9097df4ce9
  - habitatmech:GOLD.0c54014f15
  summary: Three of 3,218 concepts changed. The assigned paths, source assertions
    and unrelated records were preserved.
- check_id: C4
  name: Existing woodchip denitrifying bioreactor
  command: just validate data/habitats/engineered/woodchip_bioreactor_wbr.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b076c78736
  summary: The current record passed native validation.
- check_id: C5
  name: Existing denitrifying bioreactor
  command: just validate data/habitats/engineered/denitrification.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9097df4ce9
  summary: The current record passed native validation.
- check_id: C6
  name: Existing waste wood chips
  command: just validate data/habitats/engineered/wood_chips.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0c54014f15
  summary: The current record passed native validation.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rate units and source agreement
  outcome: supported
  summary: The three reactor groups are ordered identically for both sources. The
    reported concentration means differ in magnitude at 8 and 16 hours, while the
    rounded mass removal rates agree across all three groups.
  target_ids:
  - habitatmech:GOLD.b076c78736
  evidence_ids:
  - E5
  - E6
  - E8
- assessment_id: A2
  area: evidence
  topic: Definition references in three related wood and reactor records
  outcome: concern
  summary: Both cited identifiers resolve to unrelated publications. The frozen source
    rows support the material and apparatus contexts. Martin and Jang independently
    describe woodchip bioreactors used to treat agricultural drainage.
  target_ids:
  - habitatmech:GOLD.b076c78736
  - habitatmech:GOLD.9097df4ce9
  - habitatmech:GOLD.0c54014f15
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E9
findings:
- finding_id: F1
  issue_key: woodchip-denitrifying-bioreactor-definition-citation-mismatch
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Three record definitions cite unrelated studies
  description: The PMID and DOI in six authoritative notes resolve to studies outside
    the claimed wood and reactor contexts.
  target_ids:
  - habitatmech:GOLD.b076c78736
  - habitatmech:GOLD.9097df4ce9
  - habitatmech:GOLD.0c54014f15
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation table, exact identifier row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation table, exact identifier row
- finding_id: F2
  issue_key: woodchip-pilot-agricultural-drainage-flow-and-nitrate-response
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The pilot drainage treatment response is absent
  description: A nine-reactor study and its original data support two contrasting
    nitrate-removal endpoints.
  target_ids:
  - habitatmech:GOLD.b076c78736
  field_paths:
  - causal_graphs
  evidence_ids:
  - E5
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/woodchip_bioreactor_wbr.yaml
    role: Authoritative reactor mechanism overlay
actions:
- action_id: ACT1
  description: Correct the six citation notes while retaining the three source identities
    and existing definitions.
  target_ids:
  - habitatmech:GOLD.b076c78736
  - habitatmech:GOLD.9097df4ce9
  - habitatmech:GOLD.0c54014f15
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation table, exact identifier row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation table, exact identifier row
  acceptance_checks:
  - Check the exact source rows, identifiers and original publications.
  - Preserve every unrelated row and field.
- action_id: ACT2
  description: Add the pilot-scale nitrate concentration and volumetric mass-balance
    comparisons.
  target_ids:
  - habitatmech:GOLD.b076c78736
  finding_ids:
  - F2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/woodchip_bioreactor_wbr.yaml
    role: Authoritative reactor mechanism overlay
  acceptance_checks:
  - Attribute the numerical results to the paper and the deposited workbook separately.
  - Force the native canary and check its graph, event and evidence references.
limitations:
- The controlled flows also changed incoming water and nitrate loads. The endpoint
  is net removal from the water.
- The exact intent of all GOLD denitrification-path members and the particle-size
  distribution of the waste wood record remain separate source-scope questions.
```
