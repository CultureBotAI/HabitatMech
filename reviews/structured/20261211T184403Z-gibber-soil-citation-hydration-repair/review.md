# Gibber plain soil: citation repair and controlled hydrogen response

- Review: 20261211T184403Z-gibber-soil-citation-hydration-repair
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T18:42:12.027688Z
- Finished UTC: 2026-12-11T18:44:03Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-row repair replaces incorrect definition citations and retains a minimal gibber-plain soil definition. A controlled hydration experiment supports increased laboratory hydrogen consumption in the sampled Australian gibber-covered surface soil. The maintained citation finding remains open until application.

## Scope And Provenance

Whole maintained target and exact native contexts; incorrect citation identities and abstracts; replacement original Methods and selected Results; visually inspected Figure 3; complete private input rows, graph and generated projection.

Selection: One gibber-plain desert soil owner outside the frozen 30 and graph-only union 52.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1ae8ae7f23 | data/habitats/terrestrial/gibber_plain.yaml | generated | gibber plain desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.1ae8ae7f23 | Terminal exit 0; log SHA256 fd0e9811261e4e11783c9ff950e595534183d5c6de3c21191d22cd8b36dd0d00 |
| baseline-strict | passed | True | habitatmech:GOLD.1ae8ae7f23 | Terminal exit 0; log SHA256 bcf06e12cb602c84d6bbbd776123074dec7e0ae143b75f7f5f32d585402992f2 |
| Complete private two-row and graph proof | passed | True | habitatmech:GOLD.1ae8ae7f23 | Two authoritative row replacements and one scoped graph; all 3218 unrelated complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.1ae8ae7f23 | No maintained application, actual graph event/history or forced canary yet. |

## Scientific And Domain Assessments

### Gibber-plain soil definition and citation repair

identity: concern. Targets: habitatmech:GOLD.1ae8ae7f23.

The source-defined soil identity is retained. The private definition removes unsupported lithological and microbial requirements, using GOLD for the setting and directly inspected experimental soil as biological context. Current maintained citations still require correction.

### Hydration and community hydrogen consumption

graph: supported. Targets: habitatmech:GOLD.1ae8ae7f23.

The watered-versus-dry comparison and gas-depletion assays support the direction of the response. Heat-killed controls support a biological contribution without assigning a particular hydrogenase or taxon. All microcosms derive from one composite field material.

### Bounded changes and conservation

provenance: supported. Targets: habitatmech:GOLD.1ae8ae7f23.

The projected change touches exactly two authoritative rows and one graph. All other logical table rows and unrelated complete concepts remain unchanged. Actual append-only history and graph events remain pending.

## Findings

### F1: Gibber-soil definition notes pair unrelated publications

major / open / confirmed; issue key: gibber-soil-definition-reference-mismatch.

The stored PMID identifies organic chemistry and the stored DOI identifies Antarctic permafrost. The private repair replaces both citation-note rows and removes unsupported stone-composition and required-microbial-inhabitant clauses while retaining the source-defined soil setting. It is not applied yet.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the two-row citation/definition repair and scoped gibber-soil graph.

- Retain the minted soil owner, exact GOLD path, soil parent, synonym exclusion and separate source units.
- Replace both citation-note rows and use the minimal supported setting-based definition.
- Append actual decision/definition and graph history; inspect a forced canary and complete generated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save an applied assessment.
- Keep issue 2464 open for commercial compost unless its separate citation and identity obligations are also satisfied.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; Whole maintained target and exact native source rows | supports | The GOLD path denotes gibber-plain desert soil under soil. The zero organism tally is distinct from ten BioSamples; Gs0161515 also contains a broader desert path. The maintained definition notes use a mismatched citation pair. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26785172/; Primary bibliographic identity and abstract | supports | The stored PMID is a Diels-Alder chemistry paper, DOI 10.1021/acs.jpca.5b11493. The stored DOI 10.1038/ismej.2015.239 instead resolves to Antarctic permafrost, PMID 27323892. |
| E3 | https://doi.org/10.1128/mSystems.01131-20; Original Methods, page 13 | supports | Arid Australian surface soil with gibber rocks was pooled from nine subsamples, sieved, placed in replicated microcosms and subjected to a defined water-addition schedule versus dry controls. |
| E4 | https://doi.org/10.1128/mSystems.01131-20; Original Results pages 8-9, rendered Figure 3 and gas-chromatography Methods page 15 | supports | Wet T2/T3 soil aliquots consumed hydrogen much faster than the dry controls. The plot distinguishes fitted rate constants and includes heat-killed controls without detectable uptake. Absolute unit inconsistencies in the prose are excluded from the graph. |
| E5 | src/habitatmech/seed.py; Complete private concept/document comparison and two-row table projection | supports | Only the target definition, its decision/definition provenance and graph change. All 3218 unrelated complete concepts, target identity, parent, source counts and reviewed-source count are preserved. |

## Limits And Additional Notes

- Private preparation only; F1 remains open and no actual curation/history event or completion is claimed.
- Same-agent review, not independent peer review or a raw-data statistical reanalysis.
- The field collection pooled nine subsamples. Five microcosms per arm and time point are laboratory replicates of one source material, not five independently sampled gibber plains.
- Only Australian microcosms and the defined hydration contrast are selected. Other deserts used different wetting procedures.
- Gas assays began at approximately 10 ppmv hydrogen; measured subatmospheric depletion is not an in situ flux. The Results text gives a wet-rate unit in seconds while Figure 3 uses inverse hours; absolute constants and fold changes are excluded.
- Pooled gene/transcript observations do not establish gene necessity or identify the enzyme mediating the response. The separate tracer experiment did not show significant hydrogen-stimulated carbon fixation, so that mechanism is not asserted.
- Incorrect-reference metadata and abstracts were inspected; their full Methods were not. The repair does not claim exhaustive absence of every potentially relevant sentence.
- The openly licensed original PDF has a durable verified local import; Drive publication is pending.
- Commercial-compost citation and parent-scope issues remain separate; this single-target graph does not repair them.
- Full applied gates remain pending after the separately documented baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T184403Z-gibber-soil-citation-hydration-repair
kind: record
repository: CultureBotAI/HabitatMech
title: 'Gibber plain soil: citation repair and controlled hydrogen response'
started_at: '2026-12-11T18:42:12.027688Z'
finished_at: '2026-12-11T18:44:03Z'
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
summary: A private two-row repair replaces incorrect definition citations and retains
  a minimal gibber-plain soil definition. A controlled hydration experiment supports
  increased laboratory hydrogen consumption in the sampled Australian gibber-covered
  surface soil. The maintained citation finding remains open until application.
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
  - path: data/habitats/terrestrial/gibber_plain.yaml
    sha256: 5d54c4a8ef98d5483159a612013360a786397ad87f3f2190aa662e8c768b7918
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
- target_id: habitatmech:GOLD.1ae8ae7f23
  path: data/habitats/terrestrial/gibber_plain.yaml
  label: gibber plain desert soil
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
    path: curation/causal_graphs/gibber_plain.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained target and exact native contexts; incorrect citation
    identities and abstracts; replacement original Methods and selected Results; visually
    inspected Figure 3; complete private input rows, graph and generated projection.
  selection: One gibber-plain desert soil owner outside the frozen 30 and graph-only
    union 52.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  exclusions:
  - target: Commercial compost, permafrost, other deserts and gibber landforms
    reason: Issue 2464 has a separate commercial-compost target; this one-owner repair
      does not resolve it or transfer the experiment to other materials.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: Whole maintained target and exact native source rows
  summary: The GOLD path denotes gibber-plain desert soil under soil. The zero organism
    tally is distinct from ten BioSamples; Gs0161515 also contains a broader desert
    path. The maintained definition notes use a mismatched citation pair.
  accessed_at: '2026-12-11T18:44:03Z'
  support: supports
  snapshot_sha256: 955fc3bbe1da61670287024ce083285da452480349191e85b349ddcc35e77dc0
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/26785172/
  locator: Primary bibliographic identity and abstract
  summary: The stored PMID is a Diels-Alder chemistry paper, DOI 10.1021/acs.jpca.5b11493.
    The stored DOI 10.1038/ismej.2015.239 instead resolves to Antarctic permafrost,
    PMID 27323892.
  accessed_at: '2026-12-11T18:44:03Z'
  support: supports
  snapshot_sha256: f712feb422f6e58d1fc6fea28ae42c62edba4b598fedf60932904d65d4cef074
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/mSystems.01131-20
  locator: Original Methods, page 13
  summary: Arid Australian surface soil with gibber rocks was pooled from nine subsamples,
    sieved, placed in replicated microcosms and subjected to a defined water-addition
    schedule versus dry controls.
  accessed_at: '2026-12-11T18:44:03Z'
  support: supports
  snapshot_sha256: 7e57617109d09928e150cd6bd260e09ffc12728fa09cc4ef978e6058a648e9ca
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/mSystems.01131-20
  locator: Original Results pages 8-9, rendered Figure 3 and gas-chromatography Methods
    page 15
  summary: Wet T2/T3 soil aliquots consumed hydrogen much faster than the dry controls.
    The plot distinguishes fitted rate constants and includes heat-killed controls
    without detectable uptake. Absolute unit inconsistencies in the prose are excluded
    from the graph.
  accessed_at: '2026-12-11T18:44:03Z'
  support: supports
  snapshot_sha256: 7e57617109d09928e150cd6bd260e09ffc12728fa09cc4ef978e6058a648e9ca
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison and two-row table projection
  summary: Only the target definition, its decision/definition provenance and graph
    change. All 3218 unrelated complete concepts, target identity, parent, source
    counts and reviewed-source count are preserved.
  accessed_at: '2026-12-11T18:44:03Z'
  support: supports
  snapshot_sha256: ae23f23f1bf91cd73712efdcf67520b56bf58ba78b0f35b5433f18a039e0d8c7
findings:
- finding_id: F1
  issue_key: gibber-soil-definition-reference-mismatch
  category: provenance
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Gibber-soil definition notes pair unrelated publications
  description: The stored PMID identifies organic chemistry and the stored DOI identifies
    Antarctic permafrost. The private repair replaces both citation-note rows and
    removes unsupported stone-composition and required-microbial-inhabitant clauses
    while retaining the source-defined soil setting. It is not applied yet.
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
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
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed bibliographic provenance defect; insufficient inspected
    support for the specific definition is kept separate from a claim that the habitat
    cannot exist.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2464
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/gibber-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: Terminal exit 0; log SHA256 fd0e9811261e4e11783c9ff950e595534183d5c6de3c21191d22cd8b36dd0d00
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/gibber_plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: Terminal exit 0; log SHA256 bcf06e12cb602c84d6bbbd776123074dec7e0ae143b75f7f5f32d585402992f2
- check_id: C3
  name: Complete private two-row and graph proof
  command: uv run python .temp/soil-causal-20261210/prepare_and_prove_gibber_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: Two authoritative row replacements and one scoped graph; all 3218 unrelated
    complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  summary: No maintained application, actual graph event/history or forced canary
    yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Gibber-plain soil definition and citation repair
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The source-defined soil identity is retained. The private definition removes
    unsupported lithological and microbial requirements, using GOLD for the setting
    and directly inspected experimental soil as biological context. Current maintained
    citations still require correction.
- assessment_id: A2
  area: graph
  topic: Hydration and community hydrogen consumption
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E3
  - E4
  summary: The watered-versus-dry comparison and gas-depletion assays support the
    direction of the response. Heat-killed controls support a biological contribution
    without assigning a particular hydrogenase or taxon. All microcosms derive from
    one composite field material.
- assessment_id: A3
  area: provenance
  topic: Bounded changes and conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  evidence_ids:
  - E1
  - E5
  summary: The projected change touches exactly two authoritative rows and one graph.
    All other logical table rows and unrelated complete concepts remain unchanged.
    Actual append-only history and graph events remain pending.
actions:
- action_id: A1
  description: Re-prove and apply the two-row citation/definition repair and scoped
    gibber-soil graph.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.1ae8ae7f23
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gibber_plain.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Retain the minted soil owner, exact GOLD path, soil parent, synonym exclusion
    and separate source units.
  - Replace both citation-note rows and use the minimal supported setting-based definition.
  - Append actual decision/definition and graph history; inspect a forced canary and
    complete generated diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save an applied assessment.
  - Keep issue 2464 open for commercial compost unless its separate citation and identity
    obligations are also satisfied.
limitations:
- Private preparation only; F1 remains open and no actual curation/history event or
  completion is claimed.
- Same-agent review, not independent peer review or a raw-data statistical reanalysis.
- The field collection pooled nine subsamples. Five microcosms per arm and time point
  are laboratory replicates of one source material, not five independently sampled
  gibber plains.
- Only Australian microcosms and the defined hydration contrast are selected. Other
  deserts used different wetting procedures.
- Gas assays began at approximately 10 ppmv hydrogen; measured subatmospheric depletion
  is not an in situ flux. The Results text gives a wet-rate unit in seconds while
  Figure 3 uses inverse hours; absolute constants and fold changes are excluded.
- Pooled gene/transcript observations do not establish gene necessity or identify
  the enzyme mediating the response. The separate tracer experiment did not show significant
  hydrogen-stimulated carbon fixation, so that mechanism is not asserted.
- Incorrect-reference metadata and abstracts were inspected; their full Methods were
  not. The repair does not claim exhaustive absence of every potentially relevant
  sentence.
- The openly licensed original PDF has a durable verified local import; Drive publication
  is pending.
- Commercial-compost citation and parent-scope issues remain separate; this single-target
  graph does not repair them.
- Full applied gates remain pending after the separately documented baseline TSV repair.
links:
- https://doi.org/10.1128/mSystems.01131-20
- https://pubmed.ncbi.nlm.nih.gov/26785172/
- https://pubmed.ncbi.nlm.nih.gov/27323892/
- https://github.com/CultureBotAI/HabitatMech/issues/2464
related_reviews: []
```
