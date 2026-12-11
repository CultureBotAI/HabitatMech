# Stem nodule: bounded ORS278 mutant responses

- Review: 20261211T195801Z-stem-nodule-puf-mutant-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T19:55:45.724552Z
- Finished UTC: 2026-12-11T19:58:01Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph records three parallel mutant-comparison responses in Aeschynomene sensitiva stem symbiosis. It preserves the anatomical habitat identity and distinguishes whole-plant activity from per-nodule function.

## Scope And Provenance

Whole maintained stem-nodule record, exact PREGO and ontology context, original mutant/plant Methods, Results, Discussion and Table 1; complete private projection.

Selection: One host-anatomy owner in the frozen soil source-route inventory, outside the conservative 30 and other 63 private preparations.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001816 | data/habitats/host_associated/stem_nodule.yaml | generated | stem nodule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | BTO:0001816 | Observed terminal exit 0; log SHA256 bab6af7e850b46c04e54d92ea7e770e8e4c2b29230f08a6c396473db7d46eb54 |
| baseline-strict | passed | True | BTO:0001816 | Observed terminal exit 0; log SHA256 c0eedbde9d15d6fc2973be3611a47265b533ad91fdb701ad08c2d771ae4ebc07 |
| Complete concept/document conservation | passed | True | BTO:0001816 | All 3218 other complete concepts and all non-graph target fields unchanged. |
| Actual application gates | skipped | True | BTO:0001816 | No actual overlay application, native event/history or forced canary yet. |

## Scientific And Domain Assessments

### Anatomy and strain examples

identity: supported. Targets: BTO:0001816.

The habitat is the anatomical stem nodule, not the host or bacterial taxon. Preserve the BTO identity and source-derived related synonyms.

### Parallel measured mutant responses

graph: supported. Targets: BTO:0001816.

The graph reports the manipulated strain contrast and distinct endpoints. It does not assert that nodule number mediates every later effect, that photosynthesis directly powers nitrogenase within a nodule, or that the mutation isolates one protein function.

### Native associations and lifecycle

provenance: supported. Targets: BTO:0001816.

Both PREGO associations retain their original score, rank and pool size. The paper provides independent ORS278 experimental evidence; it does not establish an assay for ORS571. SEEDED remains because no source-concept item decision is introduced by this graph-only preparation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded stem-nodule graph on the actual later base.

- Preserve anatomy, all native associations and derived lifecycle.
- Retain strain-construct scope, endpoint timing, assay proxy and uncertainty; do not infer an active protein accession.
- Append actual event/history, inspect the forced canary and full diff.
- Pass native causal, strict, evidence, history, reproduction, rendering and full quality gates; save the applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/stem_nodule.yaml; Whole record and exact native PREGO, ontology and ownership rows | supports | The anatomical stem-nodule owner is EXACT and SEEDED. Its PREGO source contributes two TAXON assertions and two ranked strain associations. No item decision, definition override, parent or causal overlay exists in the inspected native inputs. |
| E2 | https://doi.org/10.1073/pnas.250484097; Original Plant Tests and mutant-construction Methods; Symbiotic Phenotypes Results; complete Table 1 and footnotes | supports | Compared with wild-type ORS278, stem inoculation with 278ΔpufLM produced fewer stem nodules at 15 days and lower whole-plant acetylene reduction and dry mass at five weeks. Table 1 reports ten plants per group as mean plus/minus standard error; three independent experiments are described. No contrast-specific P value or complementation rescue is reported. |
| E3 | https://doi.org/10.1073/pnas.250484097; Table 1 per-nodule footnote and Results interpretation | supports | The per-nodule value divides five-week whole-plant activity by the earlier 15-day nodule count. It is similar between mutant and wild type. The experiment does not establish a direct impairment of nitrogenase in each nodule or isolate the biochemical contribution of either Puf subunit. |
| E4 | src/habitatmech/seed.py; Complete graph-only counterfactual and generated projection | supports | Only causal_graphs changes in one native concept. All 3218 other concepts and every non-graph target field, including SEEDED status, are unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The measured acetylene-reduction endpoint is a whole-plant nitrogenase proxy; it is not a direct nitrogen-incorporation measurement or a rate assigned to each nodule.
- The per-nodule calculation combines different sampling times. Its similarity does not establish statistical equivalence.
- The original report does not provide mutant complementation. The graph retains the cassette-disrupted strain comparison without asserting isolated PufL/PufM specificity or excluding polar effects.
- Table 1 and all footnotes were read from the validated original PMC HTML. Figure images were not independently inspected or used to quantify the selected outcomes.
- Delmotte2014, DOI 10.3390/ijms15033660, was screened in full selected Results/Methods: its fixA mutant phenotype is shown for root systems, so it is not transferred into this stem-nodule graph.
- The Giraud original carries National Academy of Sciences copyright without an established redistribution license. It is kept local; no upload or deferred publication was attempted. The native ladder identified EuropePMC but fetching returned 403; the normal public PMC page was subsequently acquired and validated.
- Hidden/ignored-inclusive exact identifier, label and slug searches found no maintained target overlay or structured review in the inspected surfaces.
- Full applied gates and frozen-batch metadata contract tests remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T195801Z-stem-nodule-puf-mutant-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Stem nodule: bounded ORS278 mutant responses'
started_at: '2026-12-11T19:55:45.724552Z'
finished_at: '2026-12-11T19:58:01Z'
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
summary: One private graph records three parallel mutant-comparison responses in Aeschynomene
  sensitiva stem symbiosis. It preserves the anatomical habitat identity and distinguishes
  whole-plant activity from per-nodule function.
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
  - path: data/habitats/host_associated/stem_nodule.yaml
    sha256: 30c45b35635302a022d0713856400ded0d6ee5c075fb354a2c062af28ab546e1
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
- target_id: BTO:0001816
  path: data/habitats/host_associated/stem_nodule.yaml
  label: stem nodule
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
    path: curation/causal_graphs/stem_nodule.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained stem-nodule record, exact PREGO and ontology context,
    original mutant/plant Methods, Results, Discussion and Table 1; complete private
    projection.
  selection: One host-anatomy owner in the frozen soil source-route inventory, outside
    the conservative 30 and other 63 private preparations.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - BTO:0001816
  exclusions:
  - target: Root-nodule effects, individual protein mechanism and all stem-nodulating
      taxa
    reason: The graph is restricted to the tested stem-inoculation strain contrast.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/stem_nodule.yaml
  locator: Whole record and exact native PREGO, ontology and ownership rows
  summary: The anatomical stem-nodule owner is EXACT and SEEDED. Its PREGO source
    contributes two TAXON assertions and two ranked strain associations. No item decision,
    definition override, parent or causal overlay exists in the inspected native inputs.
  accessed_at: '2026-12-11T19:58:01Z'
  support: supports
  snapshot_sha256: d8da30c5079d6508f5b6a601da4bdbaae72d75be2fa4ff00579cc72602287a90
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.250484097
  locator: Original Plant Tests and mutant-construction Methods; Symbiotic Phenotypes
    Results; complete Table 1 and footnotes
  summary: Compared with wild-type ORS278, stem inoculation with 278ΔpufLM produced
    fewer stem nodules at 15 days and lower whole-plant acetylene reduction and dry
    mass at five weeks. Table 1 reports ten plants per group as mean plus/minus standard
    error; three independent experiments are described. No contrast-specific P value
    or complementation rescue is reported.
  accessed_at: '2026-12-11T19:58:01Z'
  support: supports
  snapshot_sha256: 7814af5a7050cb2d7a9469123efee1e4c2600fde866b5392bdb9071926a36955
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.250484097
  locator: Table 1 per-nodule footnote and Results interpretation
  summary: The per-nodule value divides five-week whole-plant activity by the earlier
    15-day nodule count. It is similar between mutant and wild type. The experiment
    does not establish a direct impairment of nitrogenase in each nodule or isolate
    the biochemical contribution of either Puf subunit.
  accessed_at: '2026-12-11T19:58:01Z'
  support: supports
  snapshot_sha256: 7814af5a7050cb2d7a9469123efee1e4c2600fde866b5392bdb9071926a36955
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete graph-only counterfactual and generated projection
  summary: Only causal_graphs changes in one native concept. All 3218 other concepts
    and every non-graph target field, including SEEDED status, are unchanged.
  accessed_at: '2026-12-11T19:58:01Z'
  support: supports
  snapshot_sha256: 44e3be167829ad3684e7a66eec26a09c24dc28f1cc0e1bce3b12230c74008936
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/stem-nodule-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: Observed terminal exit 0; log SHA256 bab6af7e850b46c04e54d92ea7e770e8e4c2b29230f08a6c396473db7d46eb54
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/host_associated/stem_nodule.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: Observed terminal exit 0; log SHA256 c0eedbde9d15d6fc2973be3611a47265b533ad91fdb701ad08c2d771ae4ebc07
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001816
  summary: All 3218 other complete concepts and all non-graph target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - BTO:0001816
  summary: No actual overlay application, native event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Anatomy and strain examples
  outcome: supported
  target_ids:
  - BTO:0001816
  evidence_ids:
  - E1
  - E2
  summary: The habitat is the anatomical stem nodule, not the host or bacterial taxon.
    Preserve the BTO identity and source-derived related synonyms.
- assessment_id: A2
  area: graph
  topic: Parallel measured mutant responses
  outcome: supported
  target_ids:
  - BTO:0001816
  evidence_ids:
  - E2
  - E3
  summary: The graph reports the manipulated strain contrast and distinct endpoints.
    It does not assert that nodule number mediates every later effect, that photosynthesis
    directly powers nitrogenase within a nodule, or that the mutation isolates one
    protein function.
- assessment_id: A3
  area: provenance
  topic: Native associations and lifecycle
  outcome: supported
  target_ids:
  - BTO:0001816
  evidence_ids:
  - E1
  - E4
  summary: Both PREGO associations retain their original score, rank and pool size.
    The paper provides independent ORS278 experimental evidence; it does not establish
    an assay for ORS571. SEEDED remains because no source-concept item decision is
    introduced by this graph-only preparation.
actions:
- action_id: A1
  description: Re-prove and apply the bounded stem-nodule graph on the actual later
    base.
  finding_ids: []
  target_ids:
  - BTO:0001816
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stem_nodule.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve anatomy, all native associations and derived lifecycle.
  - Retain strain-construct scope, endpoint timing, assay proxy and uncertainty; do
    not infer an active protein accession.
  - Append actual event/history, inspect the forced canary and full diff.
  - Pass native causal, strict, evidence, history, reproduction, rendering and full
    quality gates; save the applied assessment.
limitations:
- Private preparation only; no maintained application, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The measured acetylene-reduction endpoint is a whole-plant nitrogenase proxy; it
  is not a direct nitrogen-incorporation measurement or a rate assigned to each nodule.
- The per-nodule calculation combines different sampling times. Its similarity does
  not establish statistical equivalence.
- The original report does not provide mutant complementation. The graph retains the
  cassette-disrupted strain comparison without asserting isolated PufL/PufM specificity
  or excluding polar effects.
- Table 1 and all footnotes were read from the validated original PMC HTML. Figure
  images were not independently inspected or used to quantify the selected outcomes.
- 'Delmotte2014, DOI 10.3390/ijms15033660, was screened in full selected Results/Methods:
  its fixA mutant phenotype is shown for root systems, so it is not transferred into
  this stem-nodule graph.'
- The Giraud original carries National Academy of Sciences copyright without an established
  redistribution license. It is kept local; no upload or deferred publication was
  attempted. The native ladder identified EuropePMC but fetching returned 403; the
  normal public PMC page was subsequently acquired and validated.
- Hidden/ignored-inclusive exact identifier, label and slug searches found no maintained
  target overlay or structured review in the inspected surfaces.
- Full applied gates and frozen-batch metadata contract tests remain pending.
links:
- https://doi.org/10.1073/pnas.250484097
related_reviews: []
```
