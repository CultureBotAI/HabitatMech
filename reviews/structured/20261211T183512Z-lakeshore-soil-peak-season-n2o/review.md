# Lakeshore soil: a bounded peak-season nitrogen-addition response

- Review: 20261211T183512Z-lakeshore-soil-peak-season-n2o
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T18:32:23.511691Z
- Finished UTC: 2026-12-11T18:35:12Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The private graph represents a reported increase in July-August 2021 net N2O flux after ammonium-nitrate addition in Daihai lakeshore grassland. It retains the matched water control, four field plots per arm and the limitations of the reported seasonal statistics.

## Scope And Provenance

Whole maintained target and exact native contexts; original study identity, Methods and selected Results; visually inspected Figure 1; complete private graph and generated projection.

Selection: One lakeshore-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64aa5bc441 | data/habitats/terrestrial/lakeshore_soil.yaml | generated | lakeshore soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.64aa5bc441 | Terminal exit 0; log SHA256 dba38fdf832911d0975b7987b60aa0dcf1c7f9a0151895cd12e9afc8415a4602 |
| baseline-strict | passed | True | habitatmech:GOLD.64aa5bc441 | Terminal exit 0; log SHA256 8549889e0cef5e2c518e9e843b37677878e383ea7f0e317839742b49983fa7da |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.64aa5bc441 | Only target graph changes; all 3218 unrelated complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.64aa5bc441 | No maintained graph, actual event/history or forced canary yet; applied gates remain pending. |

## Scientific And Domain Assessments

### Native lakeshore soil

identity: supported. Targets: habitatmech:GOLD.64aa5bc441.

The study explicitly places the experimental soil along Daihai Lake. The restored grassland setting is one example within the broad soil-material owner, without changing its definition or broadening it to lake sediment.

### Stage-specific nitrogen-treatment response

graph: supported. Targets: habitatmech:GOLD.64aa5bc441.

The graph follows the reported peak-season treatment contrast. No statistically demonstrated difference between seasonal treatment effects is claimed, because the overall interaction test is nonsignificant. Chamber N2O flux does not establish a nitrification or denitrification rate, microbial producer, gene, protein or annual emission total.

### Input and source-unit conservation

provenance: supported. Targets: habitatmech:GOLD.64aa5bc441.

The private generated document preserves every target non-graph field and all unrelated complete concepts, including the distinction between zero organism tally and twelve BioSamples.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the scoped lakeshore-soil graph on the later actual base.

- Preserve the soil identity, source counts, existing definition, parent and item-level decision.
- Append an actual graph event and append-only session history, then inspect a forced canary.
- Retain annual dosage, 2019 start, 2021 seasonal endpoint and the nonsignificant overall tests.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save an applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; Whole target and exact source-concept/native rows | supports | The owner denotes lakeshore soil under ENVO:00001998, not the lake-shore landform. Its GOLD path has a zero organism tally, with a separate twelve-BioSample snapshot and two study rows. These are not summed. |
| E2 | https://doi.org/10.3390/su17135987; Original Methods 2.1-2.3, pages 3-4 | supports | Four plots per treatment in a randomized field experiment received ammonium nitrate or matched water. Treatment began in 2019; 2021 measurements include the July-August peak growing season. |
| E3 | https://doi.org/10.3390/su17135987; Original Results 3.1, Table 1 and Figure 1, page 6; publisher figure inspected visually | supports | The reported peak-season N1P0 versus N0P0 comparison has different LSD significance letters. Early and late comparisons are not significant. The overall treatment and interaction tests in Table 1 are also nonsignificant. |
| E4 | src/habitatmech/seed.py; Complete private concept and document comparison | supports | Only the target graph changes. All 3218 unrelated complete concepts and all target non-graph fields remain identical. |

## Limits And Additional Notes

- Private preparation only; no maintained graph application, actual history or completion credit.
- Same-agent assessment, not independent peer review or a reanalysis of raw field measurements.
- Only one lake-shore restoration setting and the selected July-August 2021 endpoint are represented. The paper reports no significant nitrogen-only effect in early or late season.
- Table 1 gives overall treatment p=0.336 and treatment-by-stage p=0.343. The graph records the reported within-stage LSD comparison, not an independently verified robust overall effect or significant seasonal interaction.
- The annual nitrogen rate is 100 kg per hectare, with monthly April-July application starting in 2019. It is not a monthly 100-kg dose or an experiment beginning only in 2021.
- No process-specific assay isolates microbial nitrification, denitrification or N2O reduction. Carbon-stock benefits and proposed pathway interpretations are outside this graph.
- The native PMID34525740/DOI10.1016/j.scitotenv.2021.150093 pair and primary abstract were verified through Europe PMC. The contextual source concerns lake-shore soil profiles; its unread full Methods do not support the new edges.
- The original PDF explicitly states CC BY 4.0. Publisher HTML dc.rights says 3.0 while the article footer says 4.0; original PDF licence is retained. Publication status is recorded separately and is not inferred from a registration attempt.
- An initial private schema check rejected FIELD; the unsaved candidate was corrected to the native FIELD_STUDY enum and revalidated. The failed log is retained.
- Full applied quality gates remain pending after the separately documented baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T183512Z-lakeshore-soil-peak-season-n2o
kind: record
repository: CultureBotAI/HabitatMech
title: 'Lakeshore soil: a bounded peak-season nitrogen-addition response'
started_at: '2026-12-11T18:32:23.511691Z'
finished_at: '2026-12-11T18:35:12Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The private graph represents a reported increase in July-August 2021 net
  N2O flux after ammonium-nitrate addition in Daihai lakeshore grassland. It retains
  the matched water control, four field plots per arm and the limitations of the reported
  seasonal statistics.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 874b9e5a42f6760873d80d63306096e9930f10e79d5be3b4b0bba6ed2a7c80c8
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/lakeshore_soil.yaml
    sha256: ee0c2dce8ac39ef07229007859e99c5cca10eef073f8d8d0583aa7b2b15c8b66
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.64aa5bc441
  path: data/habitats/terrestrial/lakeshore_soil.yaml
  label: lakeshore soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained target and exact native contexts; original study identity,
    Methods and selected Results; visually inspected Figure 1; complete private graph
    and generated projection.
  selection: One lakeshore-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64aa5bc441
  exclusions:
  - target: Lake-shore landform, lakeshore upland soil and lake sediment owners
    reason: These are separate maintained identities; a lakeshore field-soil example
      does not establish their equivalence.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: Whole target and exact source-concept/native rows
  summary: The owner denotes lakeshore soil under ENVO:00001998, not the lake-shore
    landform. Its GOLD path has a zero organism tally, with a separate twelve-BioSample
    snapshot and two study rows. These are not summed.
  accessed_at: '2026-12-11T18:35:12Z'
  support: supports
  snapshot_sha256: b171978a368681805c41b30b9a21d96348ee50bc1ade9b6087b5f15c181c4c4b
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/su17135987
  locator: Original Methods 2.1-2.3, pages 3-4
  summary: Four plots per treatment in a randomized field experiment received ammonium
    nitrate or matched water. Treatment began in 2019; 2021 measurements include the
    July-August peak growing season.
  accessed_at: '2026-12-11T18:35:12Z'
  support: supports
  snapshot_sha256: b92e1726048812350cb4ff54690bd6c1e7ea0fd699de9fbc4cc60121813ee979
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/su17135987
  locator: Original Results 3.1, Table 1 and Figure 1, page 6; publisher figure inspected
    visually
  summary: The reported peak-season N1P0 versus N0P0 comparison has different LSD
    significance letters. Early and late comparisons are not significant. The overall
    treatment and interaction tests in Table 1 are also nonsignificant.
  accessed_at: '2026-12-11T18:35:12Z'
  support: supports
  snapshot_sha256: b92e1726048812350cb4ff54690bd6c1e7ea0fd699de9fbc4cc60121813ee979
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept and document comparison
  summary: Only the target graph changes. All 3218 unrelated complete concepts and
    all target non-graph fields remain identical.
  accessed_at: '2026-12-11T18:35:12Z'
  support: supports
  snapshot_sha256: 185406991766c81e7e9ca3b3c2524762991b2159e7f6c7d2dea1a240cbe98487
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/lakeshore-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: Terminal exit 0; log SHA256 dba38fdf832911d0975b7987b60aa0dcf1c7f9a0151895cd12e9afc8415a4602
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/lakeshore_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: Terminal exit 0; log SHA256 8549889e0cef5e2c518e9e843b37677878e383ea7f0e317839742b49983fa7da
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_lakeshore_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: Only target graph changes; all 3218 unrelated complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: No maintained graph, actual event/history or forced canary yet; applied
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Native lakeshore soil
  outcome: supported
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E2
  summary: The study explicitly places the experimental soil along Daihai Lake. The
    restored grassland setting is one example within the broad soil-material owner,
    without changing its definition or broadening it to lake sediment.
- assessment_id: A2
  area: graph
  topic: Stage-specific nitrogen-treatment response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E2
  - E3
  summary: The graph follows the reported peak-season treatment contrast. No statistically
    demonstrated difference between seasonal treatment effects is claimed, because
    the overall interaction test is nonsignificant. Chamber N2O flux does not establish
    a nitrification or denitrification rate, microbial producer, gene, protein or
    annual emission total.
- assessment_id: A3
  area: provenance
  topic: Input and source-unit conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E4
  summary: The private generated document preserves every target non-graph field and
    all unrelated complete concepts, including the distinction between zero organism
    tally and twelve BioSamples.
actions:
- action_id: A1
  description: Re-prove and apply the scoped lakeshore-soil graph on the later actual
    base.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve the soil identity, source counts, existing definition, parent and item-level
    decision.
  - Append an actual graph event and append-only session history, then inspect a forced
    canary.
  - Retain annual dosage, 2019 start, 2021 seasonal endpoint and the nonsignificant
    overall tests.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save an applied assessment.
limitations:
- Private preparation only; no maintained graph application, actual history or completion
  credit.
- Same-agent assessment, not independent peer review or a reanalysis of raw field
  measurements.
- Only one lake-shore restoration setting and the selected July-August 2021 endpoint
  are represented. The paper reports no significant nitrogen-only effect in early
  or late season.
- Table 1 gives overall treatment p=0.336 and treatment-by-stage p=0.343. The graph
  records the reported within-stage LSD comparison, not an independently verified
  robust overall effect or significant seasonal interaction.
- The annual nitrogen rate is 100 kg per hectare, with monthly April-July application
  starting in 2019. It is not a monthly 100-kg dose or an experiment beginning only
  in 2021.
- No process-specific assay isolates microbial nitrification, denitrification or N2O
  reduction. Carbon-stock benefits and proposed pathway interpretations are outside
  this graph.
- The native PMID34525740/DOI10.1016/j.scitotenv.2021.150093 pair and primary abstract
  were verified through Europe PMC. The contextual source concerns lake-shore soil
  profiles; its unread full Methods do not support the new edges.
- The original PDF explicitly states CC BY 4.0. Publisher HTML dc.rights says 3.0
  while the article footer says 4.0; original PDF licence is retained. Publication
  status is recorded separately and is not inferred from a registration attempt.
- An initial private schema check rejected FIELD; the unsaved candidate was corrected
  to the native FIELD_STUDY enum and revalidated. The failed log is retained.
- Full applied quality gates remain pending after the separately documented baseline
  TSV repair.
links:
- https://doi.org/10.3390/su17135987
- https://pubmed.ncbi.nlm.nih.gov/34525740/
related_reviews: []
```
