# Biochar: bacterial composition on recovered particles after soil incubation

- Review: 20261211T205152Z-biochar-recovered-particle-composition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:50:17.396451Z
- Finished UTC: 2026-12-11T20:51:52Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph records two compositional responses on recovered biochar from a controlled pyrolysis-product comparison. It does not equate read fractions with absolute microbial growth or infer a specific pore, carbon or electron-transfer mechanism.

## Scope And Provenance

Whole maintained material record, all exact native input rows, whole prior scientific assessment, original full Methods/Results/Discussion and selected figure panels, complete private projection.

Selection: One remaining soil-amendment material in the frozen soil-route worklist.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:2000007 | data/habitats/engineered/biochar.yaml | generated | biochar |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:2000007 | Observed terminal exit 0; log SHA256 0e60b0f5a82ca47d6299d7a30c45c46f32c2538044f3df079d8d03ba3192d549 |
| baseline-strict | passed | True | ENVO:2000007 | Observed terminal exit 0; log SHA256 449e2df6ab6a01617aea66ca12ad2258ad2f557e6d522e4d1cfecd4cbaa08fd4 |
| Complete concept/document conservation | passed | True | ENVO:2000007 | One graph-only addition; all 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | ENVO:2000007 | No maintained graph, actual event/history, forced canary or applied full gate yet. |

## Scientific And Domain Assessments

### Recovered char versus surrounding soil

identity: supported. Targets: ENVO:2000007.

Retain the biochar material owner and prior production-context exclusion. The measured fraction is recovered char plus remaining adherent soil, not pristine carbon or the bulk soil community.

### Measured compositional responses

graph: supported. Targets: ENVO:2000007.

The 700 C product decreases the Actinobacteria read fraction and increases the Chloroflexi read fraction relative to the 300 C product in the selected Ps soil. Source taxon labels retain their Greengenes13.5 operational meaning.

### Scientific limits and native conservation

provenance: supported. Targets: ENVO:2000007.

Preserve source metadata and SEEDED status. Unequal particle extraction efficiency and multiple changing material properties limit mechanistic interpretation. The experimental source is not assigned to either GOLD study.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded recovered-biochar composition graph on the later actual base.

- Preserve native EXACT/SEEDED identity, source count omissions, guarded parent exclusion and separate waste-qualified owner.
- Retain the Ps-soil-specific, recovered-particle and relative-abundance scope.
- Do not add unmeasured absolute growth, aromatic-carbon consumption, pore selection or electron-shuttle causality.
- Append actual events/history, inspect a forced canary and complete diff, pass required gates and save the applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/biochar.yaml; Whole record and exact native source rows | supports | The material is charcoal used as a soil amendment. Preserve the guarded production-context exclusion, charcoal parent, zero-count omission and SEEDED status. Separate five-BioSample and two-study rows are not organism counts. |
| E2 | https://doi.org/10.1128/mSphere.00085-17; Original full Methods, Results, Discussion and Tables1-2 | supports | Swine-manure char prepared at two temperatures was incubated in soil. Water-rinsed recovered particles, including adherent soil, were sequenced after 240 days. Three independent incubations per treatment, with pooled triplicate PCR. Material properties change together; no individual property is isolated. |
| E3 | https://doi.org/10.1128/mSphere.00085-17; Original Figure2a and 2c, visually inspected | supports | PyPs700 has lower Actinobacteria and higher Chloroflexi read fractions than PyPs300, with distinct significance letters. The Argiustoll Chloroflexi contrast shares a letter and is excluded. Neither endpoint estimates absolute abundance. |
| E4 | src/habitatmech/seed.py; Complete generated projection | supports | Only causal_graphs changes; all 3218 other complete concepts and every nongraph target field remain unchanged. |
| E5 | reviews/structured/20261011T032621Z-biochar/review.yaml; Whole prior scientific review and its earlier report | supports | The older review preserves material identity and distinguishes the separately minted waste-qualified Biochar. This addition preserves those boundaries and does not claim original-source membership recovery. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or raw-read reanalysis.
- The original study reports three incubation replicates per treatment; PCR triplicates were pooled and are not independent biological replication.
- Recovered particles retained soil that could not be washed off. Extraction efficiencies differed: 44% for PyOM700 and 31% for PyOM300 in Ps soil. The sequenced fraction may not represent all particles uniformly.
- Relative 16S read fractions do not distinguish absolute growth, death, immigration or differential DNA recovery. They do not establish metabolic activity or taxon-specific degradation.
- Pyrolysis alters pH, surface area, chemistry and other properties together. The proposed mechanisms in the source Discussion were not independently manipulated and are not graph edges.
- Source-defined phylum names use Greengenes13.5. They are assay labels, not newly verified present-day taxon identifiers.
- The graph selects Psammaquent-soil recovery; Argiustoll Chloroflexi bars share a significance letter and are not assigned an effect.
- The whole prior scientific review and earlier report were read; historical source-member recovery limitations remain. No fresh original GOLD study membership was recovered.
- Hill2019 was screened as an alternative. Its catalog list was empty, get failed generically and EuropePMC XML returned HTTP500; no validated source was promoted or used for this graph.
- The selected original Dai2017 XML and Figure2 explicitly carry the article CC BY4 license. Literature registration status is recorded in separate receipts; this assessment does not claim successful sharing.
- Native review-bundle contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T205152Z-biochar-recovered-particle-composition
kind: record
repository: CultureBotAI/HabitatMech
title: 'Biochar: bacterial composition on recovered particles after soil incubation'
started_at: '2026-12-11T20:50:17.396451Z'
finished_at: '2026-12-11T20:51:52Z'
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
summary: A private graph records two compositional responses on recovered biochar
  from a controlled pyrolysis-product comparison. It does not equate read fractions
  with absolute microbial growth or infer a specific pore, carbon or electron-transfer
  mechanism.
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
  - path: data/habitats/engineered/biochar.yaml
    sha256: bd88b3f0f37a33b921d070b0644123ae0506b5c5866a8848d6eb3708438ccf4b
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
- target_id: ENVO:2000007
  path: data/habitats/engineered/biochar.yaml
  label: biochar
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
    path: curation/causal_graphs/biochar.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained material record, all exact native input rows, whole
    prior scientific assessment, original full Methods/Results/Discussion and selected
    figure panels, complete private projection.
  selection: One remaining soil-amendment material in the frozen soil-route worklist.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:2000007
  exclusions:
  - target: Separately minted waste-qualified Biochar, all biochar products and universal
      soil responses
    reason: The selected experiment is one swine-manure char comparison in Psammaquent
      soil; original GOLD membership and broad material effects are not established.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/biochar.yaml
  locator: Whole record and exact native source rows
  summary: The material is charcoal used as a soil amendment. Preserve the guarded
    production-context exclusion, charcoal parent, zero-count omission and SEEDED
    status. Separate five-BioSample and two-study rows are not organism counts.
  accessed_at: '2026-12-11T20:51:52Z'
  support: supports
  snapshot_sha256: 5f3b33695c2b59c970e077b8361e1292ee1490cd789a4e0e0c829c2b0a065a4d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00085-17
  locator: Original full Methods, Results, Discussion and Tables1-2
  summary: Swine-manure char prepared at two temperatures was incubated in soil. Water-rinsed
    recovered particles, including adherent soil, were sequenced after 240 days. Three
    independent incubations per treatment, with pooled triplicate PCR. Material properties
    change together; no individual property is isolated.
  accessed_at: '2026-12-11T20:51:52Z'
  support: supports
  snapshot_sha256: 66c2eb37c05812560ad8ed19f436c33a09a906e6a0c067e1ae6232db83d48c76
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/mSphere.00085-17
  locator: Original Figure2a and 2c, visually inspected
  summary: PyPs700 has lower Actinobacteria and higher Chloroflexi read fractions
    than PyPs300, with distinct significance letters. The Argiustoll Chloroflexi contrast
    shares a letter and is excluded. Neither endpoint estimates absolute abundance.
  accessed_at: '2026-12-11T20:51:52Z'
  support: supports
  snapshot_sha256: 73af9b6df32e543445696e64ba881bbc57c05ed6e6448f07f82d5534b78d4f34
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete generated projection
  summary: Only causal_graphs changes; all 3218 other complete concepts and every
    nongraph target field remain unchanged.
  accessed_at: '2026-12-11T20:51:52Z'
  support: supports
  snapshot_sha256: 8ec350ccffafdae38e6084a83b23cf3a1b63e48dc6d446b323d39b0896697c24
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261011T032621Z-biochar/review.yaml
  locator: Whole prior scientific review and its earlier report
  summary: The older review preserves material identity and distinguishes the separately
    minted waste-qualified Biochar. This addition preserves those boundaries and does
    not claim original-source membership recovery.
  accessed_at: '2026-12-11T20:51:52Z'
  support: supports
  snapshot_sha256: 386e51bfa171709d538a43161f7390c57604b505f7dcbf8a12cc9239f707e4ad
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/biochar-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:2000007
  summary: Observed terminal exit 0; log SHA256 0e60b0f5a82ca47d6299d7a30c45c46f32c2538044f3df079d8d03ba3192d549
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/engineered/biochar.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:2000007
  summary: Observed terminal exit 0; log SHA256 449e2df6ab6a01617aea66ca12ad2258ad2f557e6d522e4d1cfecd4cbaa08fd4
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:2000007
  summary: One graph-only addition; all 3218 other complete concepts and all other
    target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:2000007
  summary: No maintained graph, actual event/history, forced canary or applied full
    gate yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Recovered char versus surrounding soil
  outcome: supported
  target_ids:
  - ENVO:2000007
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the biochar material owner and prior production-context exclusion.
    The measured fraction is recovered char plus remaining adherent soil, not pristine
    carbon or the bulk soil community.
- assessment_id: A2
  area: graph
  topic: Measured compositional responses
  outcome: supported
  target_ids:
  - ENVO:2000007
  evidence_ids:
  - E2
  - E3
  summary: The 700 C product decreases the Actinobacteria read fraction and increases
    the Chloroflexi read fraction relative to the 300 C product in the selected Ps
    soil. Source taxon labels retain their Greengenes13.5 operational meaning.
- assessment_id: A3
  area: provenance
  topic: Scientific limits and native conservation
  outcome: supported
  target_ids:
  - ENVO:2000007
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: Preserve source metadata and SEEDED status. Unequal particle extraction
    efficiency and multiple changing material properties limit mechanistic interpretation.
    The experimental source is not assigned to either GOLD study.
actions:
- action_id: A1
  description: Re-prove and apply the bounded recovered-biochar composition graph
    on the later actual base.
  finding_ids: []
  target_ids:
  - ENVO:2000007
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biochar.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native EXACT/SEEDED identity, source count omissions, guarded parent
    exclusion and separate waste-qualified owner.
  - Retain the Ps-soil-specific, recovered-particle and relative-abundance scope.
  - Do not add unmeasured absolute growth, aromatic-carbon consumption, pore selection
    or electron-shuttle causality.
  - Append actual events/history, inspect a forced canary and complete diff, pass
    required gates and save the applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-read reanalysis.
- The original study reports three incubation replicates per treatment; PCR triplicates
  were pooled and are not independent biological replication.
- 'Recovered particles retained soil that could not be washed off. Extraction efficiencies
  differed: 44% for PyOM700 and 31% for PyOM300 in Ps soil. The sequenced fraction
  may not represent all particles uniformly.'
- Relative 16S read fractions do not distinguish absolute growth, death, immigration
  or differential DNA recovery. They do not establish metabolic activity or taxon-specific
  degradation.
- Pyrolysis alters pH, surface area, chemistry and other properties together. The
  proposed mechanisms in the source Discussion were not independently manipulated
  and are not graph edges.
- Source-defined phylum names use Greengenes13.5. They are assay labels, not newly
  verified present-day taxon identifiers.
- The graph selects Psammaquent-soil recovery; Argiustoll Chloroflexi bars share a
  significance letter and are not assigned an effect.
- The whole prior scientific review and earlier report were read; historical source-member
  recovery limitations remain. No fresh original GOLD study membership was recovered.
- Hill2019 was screened as an alternative. Its catalog list was empty, get failed
  generically and EuropePMC XML returned HTTP500; no validated source was promoted
  or used for this graph.
- The selected original Dai2017 XML and Figure2 explicitly carry the article CC BY4
  license. Literature registration status is recorded in separate receipts; this assessment
  does not claim successful sharing.
- Native review-bundle contract tests and all actual application gates remain pending.
links:
- https://doi.org/10.1128/mSphere.00085-17
related_reviews: []
```
