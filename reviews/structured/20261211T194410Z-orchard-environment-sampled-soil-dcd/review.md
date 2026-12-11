# Orchard environment: bounded sampled-soil DCD experiment

- Review: 20261211T194410Z-orchard-environment-sampled-soil-dcd
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T19:41:08.723343Z
- Finished UTC: 2026-12-11T19:44:10Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph links orchard provenance to the Hangzhou soil incubation already curated for orchard soil. Four measured laboratory responses remain distinct from field effects, enzyme activity and native characteristic taxa.

## Scope And Provenance

Whole maintained orchard record, all exact BacDive/PREGO source rows and native decisions; original source sampling and DNA-SIP Methods and selected Results; previously visually inspected Figures5-6; existing orchard-soil overlay and complete private projection.

Selection: One orchard environment in the frozen source-route inventory, outside frozen30 and future62.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000115 | data/habitats/terrestrial/orchard.yaml | generated | orchard |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000115 | Terminal exit0; log SHA256 71a786b04f5ef2f2578d0075d57d90219cbcedd1e2a5b6d7c67c252cdf5a21d1 |
| baseline-strict | passed | True | ENVO:00000115 | Terminal exit0; log SHA256 45ed4ddf759410ec40437119e823e7ef55578271c6d7d6d40898c6ef1dc6524a |
| Complete concept/document conservation | passed | True | ENVO:00000115 | One-owner graph-only proof passes;3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | ENVO:00000115 | No maintained graph, actual graph event/history or forced canary yet. |

## Scientific And Domain Assessments

### Environment and material boundary

identity: supported. Targets: ENVO:00000115.

The paper explicitly names a tea orchard. The orchard remains the planted source environment; laboratory soil is the treated material. Native orchard-soil and truffle-soil boundaries remain intact.

### Parallel measured responses

graph: supported. Targets: ENVO:00000115.

The selected DCD comparisons support four measured responses. No qPCR-to-catalysis chain, isolated mineralization increase or field nitrogen loss is asserted.

### Shared study and native conservation

provenance: supported. Targets: ENVO:00000115.

The same experiment is disclosed across related habitat attachments. Separate source units and all45 associations are retained; none identifies the active assay organism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded orchard environment graph on the later actual base.

- Preserve native planted-environment identity, parent and distinct source units.
- Keep soil sampling and laboratory scope explicit and disclose shared experimental provenance.
- Preserve all45 characteristic associations without assigning them measured activity.
- Append actual events/history; inspect forced canary and full generated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/orchard.yaml; Whole record and exact BacDive/PREGO, ontology and decision rows | supports | Orchard remains an exactly grounded planted environment. Separate 26 strain and 27 taxon assertions and 45 displayed associations are preserved. |
| E2 | https://doi.org/10.1038/ismej.2011.168; Soil sampling and DNA-SIP Methods; selected Results; Figures5-6 | supports | HZ soil was explicitly sampled from a 50-year-old tea orchard. The DCD experiment supports four parallel laboratory responses: lower nitrate accumulation, higher ammonium accumulation, lower archaeal amoA abundance and reduced heavy-DNA signal. |
| E3 | curation/causal_graphs/orchard_soil.yaml; Existing graph and native environment/material boundary | supports | The existing orchard-soil graph already describes this same experiment. The new orchard graph preserves sample provenance without merging the owners or claiming independent replication. |
| E4 | src/habitatmech/seed.py; Complete one-owner private projection | supports | Only causal_graphs changes; all3218 unrelated complete concepts, all45 target associations and all other target fields are unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual events/history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- Tea orchard follows the primary authors terminology; no fruit-tree-specific mechanism is claimed.
- The treatment is imposed on sampled soil, not on the planted orchard in situ. No yield, field leaching or field emissions are inferred.
- The four responses are parallel treatment effects, not a causal chain from gene abundance through enzyme activity to nitrogen loss.
- The shared Hangzhou experiment also supports orchard-soil, loam and agricultural-loam graphs. Multiple habitat attachments are not independent replication.
- The qPCR and isotope data do not resolve a specific active protein accession. Native taxa are preserved solely as source associations.
- Zhang2012 originals and relevant figures were previously validated and inspected. Existing source catalog entries remain pending publication; no retry or new upload is attempted here.
- Full applied gates remain pending after the baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T194410Z-orchard-environment-sampled-soil-dcd
kind: record
repository: CultureBotAI/HabitatMech
title: 'Orchard environment: bounded sampled-soil DCD experiment'
started_at: '2026-12-11T19:41:08.723343Z'
finished_at: '2026-12-11T19:44:10Z'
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
summary: A private graph links orchard provenance to the Hangzhou soil incubation
  already curated for orchard soil. Four measured laboratory responses remain distinct
  from field effects, enzyme activity and native characteristic taxa.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/causal_graphs/orchard_soil.yaml
    sha256: 10e0bc045325dd7561f721f179ad99fdaed76ab800b7f7b1372667ddec35fbd2
    role: context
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
  - path: data/habitats/terrestrial/orchard.yaml
    sha256: 006593a0439d636a353421b827201907183ce4d53999e362473627283891d5dc
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000115
  path: data/habitats/terrestrial/orchard.yaml
  label: orchard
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
    path: curation/causal_graphs/orchard.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained orchard record, all exact BacDive/PREGO source rows
    and native decisions; original source sampling and DNA-SIP Methods and selected
    Results; previously visually inspected Figures5-6; existing orchard-soil overlay
    and complete private projection.
  selection: One orchard environment in the frozen source-route inventory, outside
    frozen30 and future62.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000115
  exclusions:
  - target: Field DCD effectiveness, crop yield and universal archaeal dominance
    reason: The selected bottle experiment does not establish these claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/orchard.yaml
  locator: Whole record and exact BacDive/PREGO, ontology and decision rows
  summary: Orchard remains an exactly grounded planted environment. Separate 26 strain
    and 27 taxon assertions and 45 displayed associations are preserved.
  accessed_at: '2026-12-11T19:44:10Z'
  support: supports
  snapshot_sha256: 03c13e02214a53e3d632d40a3c0339f70c929a5f4f4adfbea88811cbdcf094d4
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Soil sampling and DNA-SIP Methods; selected Results; Figures5-6
  summary: 'HZ soil was explicitly sampled from a 50-year-old tea orchard. The DCD
    experiment supports four parallel laboratory responses: lower nitrate accumulation,
    higher ammonium accumulation, lower archaeal amoA abundance and reduced heavy-DNA
    signal.'
  accessed_at: '2026-12-11T19:44:10Z'
  support: supports
  snapshot_sha256: 82b8ddede26491e409e68106d2eef4e80ffd80de153d389ae861dbf4debd6fa6
- evidence_id: E3
  kind: record_content
  reference: curation/causal_graphs/orchard_soil.yaml
  locator: Existing graph and native environment/material boundary
  summary: The existing orchard-soil graph already describes this same experiment.
    The new orchard graph preserves sample provenance without merging the owners or
    claiming independent replication.
  accessed_at: '2026-12-11T19:44:10Z'
  support: supports
  snapshot_sha256: 10e0bc045325dd7561f721f179ad99fdaed76ab800b7f7b1372667ddec35fbd2
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete one-owner private projection
  summary: Only causal_graphs changes; all3218 unrelated complete concepts, all45
    target associations and all other target fields are unchanged.
  accessed_at: '2026-12-11T19:44:10Z'
  support: supports
  snapshot_sha256: 767ffc8f45f5073986967dda2223b0ce158c11ab642154e4e40fec469572c619
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/orchard-environment-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000115
  summary: Terminal exit0; log SHA256 71a786b04f5ef2f2578d0075d57d90219cbcedd1e2a5b6d7c67c252cdf5a21d1
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/orchard.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000115
  summary: Terminal exit0; log SHA256 45ed4ddf759410ec40437119e823e7ef55578271c6d7d6d40898c6ef1dc6524a
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000115
  summary: One-owner graph-only proof passes;3218 other complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000115
  summary: No maintained graph, actual graph event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Environment and material boundary
  outcome: supported
  target_ids:
  - ENVO:00000115
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The paper explicitly names a tea orchard. The orchard remains the planted
    source environment; laboratory soil is the treated material. Native orchard-soil
    and truffle-soil boundaries remain intact.
- assessment_id: A2
  area: graph
  topic: Parallel measured responses
  outcome: supported
  target_ids:
  - ENVO:00000115
  evidence_ids:
  - E2
  summary: The selected DCD comparisons support four measured responses. No qPCR-to-catalysis
    chain, isolated mineralization increase or field nitrogen loss is asserted.
- assessment_id: A3
  area: provenance
  topic: Shared study and native conservation
  outcome: supported
  target_ids:
  - ENVO:00000115
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The same experiment is disclosed across related habitat attachments. Separate
    source units and all45 associations are retained; none identifies the active assay
    organism.
actions:
- action_id: A1
  description: Re-prove and apply the bounded orchard environment graph on the later
    actual base.
  finding_ids: []
  target_ids:
  - ENVO:00000115
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native planted-environment identity, parent and distinct source units.
  - Keep soil sampling and laboratory scope explicit and disclose shared experimental
    provenance.
  - Preserve all45 characteristic associations without assigning them measured activity.
  - Append actual events/history; inspect forced canary and full generated diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save applied assessment.
limitations:
- Private preparation only; no maintained application, actual events/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- Tea orchard follows the primary authors terminology; no fruit-tree-specific mechanism
  is claimed.
- The treatment is imposed on sampled soil, not on the planted orchard in situ. No
  yield, field leaching or field emissions are inferred.
- The four responses are parallel treatment effects, not a causal chain from gene
  abundance through enzyme activity to nitrogen loss.
- The shared Hangzhou experiment also supports orchard-soil, loam and agricultural-loam
  graphs. Multiple habitat attachments are not independent replication.
- The qPCR and isotope data do not resolve a specific active protein accession. Native
  taxa are preserved solely as source associations.
- Zhang2012 originals and relevant figures were previously validated and inspected.
  Existing source catalog entries remain pending publication; no retry or new upload
  is attempted here.
- Full applied gates remain pending after the baseline TSV repair.
links:
- https://doi.org/10.1038/ismej.2011.168
related_reviews: []
```
