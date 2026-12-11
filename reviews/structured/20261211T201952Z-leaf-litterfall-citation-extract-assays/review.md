# Leaf litterfall: citation repair and bounded extract activity

- Review: 20261211T201952Z-leaf-litterfall-citation-extract-assays
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:18:31.663851Z
- Finished UTC: 2026-12-11T20:19:52Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-row repair replaces mismatched citation evidence and defines the fallen-leaf material without requiring one location or colonizer assemblage. A new graph records measured hydrolytic activity in extracts of sampled beech leaf litter. Nothing is applied yet.

## Scope And Provenance

Whole target and exact native contexts, active citation identities and abstracts, original fallen-leaf sampling and activity-assay Methods/Results, broader graph provenance and complete private projection.

Selection: One remaining leaf-material owner in the frozen soil-route worklist; finding tracked in issue 2465.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.62854e626f | data/habitats/terrestrial/leaves.yaml | generated | leaf litterfall |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.62854e626f | Observed terminal exit 0; log SHA256 5a1517b1d367421a522ecdd34d827929e5f71c1e71514b67ffda193d153cb065 |
| baseline-strict | passed | True | habitatmech:GOLD.62854e626f | Observed terminal exit 0; log SHA256 6a0177ce49991f8d613d215bce16a14ac7eabf8dcc8c62aa269945aa09dc263c |
| Complete concept/document conservation | passed | True | habitatmech:GOLD.62854e626f | Two exact row replacements and one graph; all 3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.62854e626f | Actual native event/history, forced canary, regeneration and full applied gates remain pending. |

## Scientific And Domain Assessments

### Leaf material and environmental context

identity: supported. Targets: habitatmech:GOLD.62854e626f.

The proposed definition retains fallen senescent leaf material and its existing genus and synonyms. It does not treat river triad context as a material identity or require all samples to lie on soil.

### Operational extract activity

graph: supported. Targets: habitatmech:GOLD.62854e626f.

The graph reports measured activity on laboratory substrates. It does not turn site/season associations or metaproteomic assignments into causal links, and it preserves shared experimental provenance.

### Bibliographic repair and native conservation

provenance: supported. Targets: habitatmech:GOLD.62854e626f.

The revised active notes cite the verified beech-litter source. Existing historical records remain immutable, source units remain separate, and no unrelated concept changes.

## Findings

### F1: Leaf-litterfall definition notes pair unrelated publications

major / open / confirmed; issue key: leaf-litterfall-definition-reference-mismatch.

The PMID and DOI identify different neuron and lake-microbialite studies. The proposed two-row repair uses directly inspected fallen-leaf evidence and removes the unestablished soil-surface and specific-colonizer requirements. The graph is restricted to measured litter-extract activity. The finding remains open until actual application and validation.

## Recommended Actions And Acceptance Checks

### A1

Rebase and apply the two-row repair and overlay, then complete issue 2465 acceptance checks.

- Preserve fallen-leaf identity, plant-litter parent, exact synonyms, source label exclusion and separate source units.
- Apply exact row replacements without disturbing multiline TSV records or trailing empty fields.
- Keep the operational substrate assays and shared experimental provenance explicit; do not infer a field rate or one protein mechanism.
- Append actual event/history, inspect the forced canary and whole regenerated diff, pass required gates and save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole leaf-litterfall record and exact native inputs | supports | The material is shed leaves with a plant-litter parent. The active notes pair unrelated publication identifiers; the definition requires soil-surface location and a specific colonizer assemblage. Five ORGANISM assertions, 71 BioSamples and a 65-sample/one-study triad are distinct frozen units. The triad has river as local context and plant litter as medium. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/23671190/; Primary PubMed publication identity and abstract | supports | The PMID identifies a neuronal precursor microRNA study, DOI 10.1128/MCB.00338-13. It is not the article identified by the paired ISME DOI. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/23804151/; Primary PubMed publication identity and abstract | supports | DOI 10.1038/ismej.2013.81 identifies a study of Lake Alchichica carbonate microbialites, PMID 23804151. This identity and abstract do not support the maintained leaf-litter definition. |
| E4 | https://doi.org/10.1038/ismej.2012.11; Original Litter sampling, Cellulase and xylanase activity assay Methods and selected Results | supports | The study sampled predominantly last autumn’s beech foliage from the forest L horizon. Filter-sterilized extracts had measured activity on supplied carboxymethyl-cellulose and xylan. The data do not establish field mineralization, one specific enzyme contribution or causal effects of season and nutrients. |
| E5 | src/habitatmech/seed.py; Exact two-row replacement and complete generated projection | supports | Exactly one definition row and one decision row change along with the new graph. All 3218 other complete concepts and unrelated target fields remain unchanged. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2465; Created issue body and OPEN-state readback | supports | Issue 2465 records the citation mismatch and definition support concern with native application acceptance checks. It remains open because this proposal is private and unapplied. |
| E7 | curation/causal_graphs/plant_litter.yaml; Broader plant-litter overlay | supports | The broader owner already records the same beech-litter extract assays. The proposed leaf-specific graph is a separately scoped attachment, not an independent experiment or a reason to merge identities. The broader overlay is unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit. Issue 2465 remains OPEN.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The rejected publications were checked through their primary bibliographic identities and abstracts. Their full articles were not inspected; no exhaustive negative claim about every passage is made.
- The original Schneider XML was reused from the registered local cache and its exact object hash was reverified. No new download or shared-publication claim is made.
- Original selected Methods and Results were read. No numerical effect was extracted from an uninspected figure. The new graph describes operational extract activities, not season or site treatment effects.
- The one-study river triad does not supply an intervention or redefine material identity. Five ORGANISM assertions, 71 BioSamples and 65 triad samples remain different units.
- The same experiment remains in the broader plant-litter graph; it is not independent replication and that overlay is unchanged.
- Exact-owner, PMID and DOI GitHub searches across open and closed issues returned no match before creating issue 2465. Its body and OPEN state were read back.
- The separate metadata contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T201952Z-leaf-litterfall-citation-extract-assays
kind: record
repository: CultureBotAI/HabitatMech
title: 'Leaf litterfall: citation repair and bounded extract activity'
started_at: '2026-12-11T20:18:31.663851Z'
finished_at: '2026-12-11T20:19:52Z'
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
summary: A private two-row repair replaces mismatched citation evidence and defines
  the fallen-leaf material without requiring one location or colonizer assemblage.
  A new graph records measured hydrolytic activity in extracts of sampled beech leaf
  litter. Nothing is applied yet.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/causal_graphs/plant_litter.yaml
    sha256: c12fdc3fd2a83e75ebcae0b0bf1a63a2e2b0a15641a101f328cd57566e99b444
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
  - path: data/habitats/terrestrial/leaves.yaml
    sha256: fbb0369da18d0fd77bd3fa19fb6516e402138ecb1a904bdb9099a7d5811c68e0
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
- target_id: habitatmech:GOLD.62854e626f
  path: data/habitats/terrestrial/leaves.yaml
  label: leaf litterfall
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
    path: curation/causal_graphs/leaves.yaml
    role: Native causal overlay to create
scope:
  description: Whole target and exact native contexts, active citation identities
    and abstracts, original fallen-leaf sampling and activity-assay Methods/Results,
    broader graph provenance and complete private projection.
  selection: One remaining leaf-material owner in the frozen soil-route worklist;
    finding tracked in issue 2465.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.62854e626f
  exclusions:
  - target: Living leaves, all plant litter, field decomposition rates or a fixed
      colonizer assemblage
    reason: The owner is fallen leaf material and the selected experiments use sampled
      beech litter extracts.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole leaf-litterfall record and exact native inputs
  summary: The material is shed leaves with a plant-litter parent. The active notes
    pair unrelated publication identifiers; the definition requires soil-surface location
    and a specific colonizer assemblage. Five ORGANISM assertions, 71 BioSamples and
    a 65-sample/one-study triad are distinct frozen units. The triad has river as
    local context and plant litter as medium.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
  snapshot_sha256: 1ff36197093e7cb0d5216e617608f04ab506ffcb50ac774b7b87e9f8b8fe8394
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/23671190/
  locator: Primary PubMed publication identity and abstract
  summary: The PMID identifies a neuronal precursor microRNA study, DOI 10.1128/MCB.00338-13.
    It is not the article identified by the paired ISME DOI.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/23804151/
  locator: Primary PubMed publication identity and abstract
  summary: DOI 10.1038/ismej.2013.81 identifies a study of Lake Alchichica carbonate
    microbialites, PMID 23804151. This identity and abstract do not support the maintained
    leaf-litter definition.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.11
  locator: Original Litter sampling, Cellulase and xylanase activity assay Methods
    and selected Results
  summary: The study sampled predominantly last autumn’s beech foliage from the forest
    L horizon. Filter-sterilized extracts had measured activity on supplied carboxymethyl-cellulose
    and xylan. The data do not establish field mineralization, one specific enzyme
    contribution or causal effects of season and nutrients.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
  snapshot_sha256: 7e301c79af6b3116dcf8a0e0dd19270880c3961f0834de6b615e5e746a452f17
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Exact two-row replacement and complete generated projection
  summary: Exactly one definition row and one decision row change along with the new
    graph. All 3218 other complete concepts and unrelated target fields remain unchanged.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
  snapshot_sha256: 509cf70b7543ae9a192187c0c6fb1fc7c641f9da8889ac02009dba6eca1f0e93
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2465
  locator: Created issue body and OPEN-state readback
  summary: Issue 2465 records the citation mismatch and definition support concern
    with native application acceptance checks. It remains open because this proposal
    is private and unapplied.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
  snapshot_sha256: 68bdfb60281bd18906651fe1284614575196615ed911e2f4f47bf6497ddc21d7
- evidence_id: E7
  kind: record_content
  reference: curation/causal_graphs/plant_litter.yaml
  locator: Broader plant-litter overlay
  summary: The broader owner already records the same beech-litter extract assays.
    The proposed leaf-specific graph is a separately scoped attachment, not an independent
    experiment or a reason to merge identities. The broader overlay is unchanged.
  accessed_at: '2026-12-11T20:19:52Z'
  support: supports
  snapshot_sha256: c12fdc3fd2a83e75ebcae0b0bf1a63a2e2b0a15641a101f328cd57566e99b444
findings:
- finding_id: F1
  issue_key: leaf-litterfall-definition-reference-mismatch
  category: provenance
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Leaf-litterfall definition notes pair unrelated publications
  description: The PMID and DOI identify different neuron and lake-microbialite studies.
    The proposed two-row repair uses directly inspected fallen-leaf evidence and removes
    the unestablished soil-surface and specific-colonizer requirements. The graph
    is restricted to measured litter-extract activity. The finding remains open until
    actual application and validation.
  target_ids:
  - habitatmech:GOLD.62854e626f
  field_paths:
  - definition
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed citation mismatch; the narrowed ecological requirements
    are removed from the proposed material definition without asserting that such
    colonization cannot occur.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2465
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/leaf-litterfall-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: Observed terminal exit 0; log SHA256 5a1517b1d367421a522ecdd34d827929e5f71c1e71514b67ffda193d153cb065
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/leaves.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: Observed terminal exit 0; log SHA256 6a0177ce49991f8d613d215bce16a14ac7eabf8dcc8c62aa269945aa09dc263c
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: Two exact row replacements and one graph; all 3218 other complete concepts
    unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: Actual native event/history, forced canary, regeneration and full applied
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Leaf material and environmental context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.62854e626f
  evidence_ids:
  - E1
  - E4
  summary: The proposed definition retains fallen senescent leaf material and its
    existing genus and synonyms. It does not treat river triad context as a material
    identity or require all samples to lie on soil.
- assessment_id: A2
  area: graph
  topic: Operational extract activity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.62854e626f
  evidence_ids:
  - E4
  - E7
  summary: The graph reports measured activity on laboratory substrates. It does not
    turn site/season associations or metaproteomic assignments into causal links,
    and it preserves shared experimental provenance.
- assessment_id: A3
  area: provenance
  topic: Bibliographic repair and native conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.62854e626f
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E6
  summary: The revised active notes cite the verified beech-litter source. Existing
    historical records remain immutable, source units remain separate, and no unrelated
    concept changes.
actions:
- action_id: A1
  description: Rebase and apply the two-row repair and overlay, then complete issue
    2465 acceptance checks.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.62854e626f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve fallen-leaf identity, plant-litter parent, exact synonyms, source label
    exclusion and separate source units.
  - Apply exact row replacements without disturbing multiline TSV records or trailing
    empty fields.
  - Keep the operational substrate assays and shared experimental provenance explicit;
    do not infer a field rate or one protein mechanism.
  - Append actual event/history, inspect the forced canary and whole regenerated diff,
    pass required gates and save a linked applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit. Issue 2465 remains OPEN.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The rejected publications were checked through their primary bibliographic identities
  and abstracts. Their full articles were not inspected; no exhaustive negative claim
  about every passage is made.
- The original Schneider XML was reused from the registered local cache and its exact
  object hash was reverified. No new download or shared-publication claim is made.
- Original selected Methods and Results were read. No numerical effect was extracted
  from an uninspected figure. The new graph describes operational extract activities,
  not season or site treatment effects.
- The one-study river triad does not supply an intervention or redefine material identity.
  Five ORGANISM assertions, 71 BioSamples and 65 triad samples remain different units.
- The same experiment remains in the broader plant-litter graph; it is not independent
  replication and that overlay is unchanged.
- Exact-owner, PMID and DOI GitHub searches across open and closed issues returned
  no match before creating issue 2465. Its body and OPEN state were read back.
- The separate metadata contract tests and all actual application gates remain pending.
links:
- https://doi.org/10.1038/ismej.2012.11
- https://github.com/CultureBotAI/HabitatMech/issues/2465
related_reviews: []
```
