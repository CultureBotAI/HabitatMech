# Tropical humus: metagenomic protein and bounded chitinase assay

- Review: 20261211T191647Z-tropical-humus-recombinant-chitin-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T19:15:03.277990Z
- Finished UTC: 2026-12-11T19:16:47Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph connects a tropical-humus metagenomic sequence to qualitative enhancement of chitinase product release by recombinant GL0247266. It preserves the distinction between sequence provenance, a laboratory assay and unmeasured ecological activity.

## Scope And Provenance

Whole target and exact native context; original sampling and metagenomic provenance; expression, purification and activity Methods and selected Results; Figures6-7; exact TableS1 row and supplemental ArticleS3; complete private graph and projection.

Selection: One tropical forest humus owner outside frozen30 and future56.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2eda4df10 | data/habitats/terrestrial/humus__06910d6f.yaml | generated | tropical forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.e2eda4df10 | Terminal exit0; log SHA256 e991a53ad3a1a247f54bb6c4b6ec8838af9e0d9c8ab1ab9aca12c850228d49a2 |
| baseline-strict | passed | True | habitatmech:GOLD.e2eda4df10 | Terminal exit0; log SHA256 959978225eeb435cadeae8b3617eac31e99f44a8b15980da65123c9706a413f4 |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.e2eda4df10 | Only target graph changes; all3218 unrelated complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.e2eda4df10 | No maintained graph, actual event/history or forced canary yet. |

## Scientific And Domain Assessments

### Humus sequence provenance

identity: supported. Targets: habitatmech:GOLD.e2eda4df10.

Original sampling and the later study link the recombinant sequence to pooled Cuc Phuong humus. This does not identify a single field organism.

### Biochemical comparison

graph: supported. Targets: habitatmech:GOLD.e2eda4df10.

A qualitative chromatogram comparison supports enhanced product release under the reported assay conditions. No in situ activity, cellulose activity, absolute rate or ecological mediator is asserted.

### Construct identity and native conservation

provenance: supported. Targets: habitatmech:GOLD.e2eda4df10.

The selected paper-local ORF and mature N-terminus are verified. The entire non-graph record and all other concepts remain unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the scoped tropical-humus recombinant-protein graph on the later actual base.

- Preserve native identity, humus genus, source path and source units.
- Retain paper-local protein identity, recombinant construct and qualitative assay scope.
- Do not infer a field pathway, cultured source strain or global protein accession.
- Append actual graph event/history; inspect forced canary and complete generated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save an applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact native rows | supports | The owner denotes tropical humus under ENVO:01000000. Its zero vocabulary count is omitted; exact source path, item review and label exclusion remain intact. |
| E2 | https://doi.org/10.3390/d14030220; Sampling and extraction Methods pp.2-3; Figure1 | supports | Pooled humus from deadwood-adjacent locations in Cuc Phuong supplies the metagenomic material. |
| E3 | https://doi.org/10.7717/peerj.17553; Metagenomic-data, expression, purification and activity Methods; selected Results; Figures6-7 | supports | The selected GL0247266 recombinant protein has a comparative beta-chitin assay. The graph is limited to qualitative product release with chitinase. |
| E4 | https://doi.org/10.7717/peerj.17553/supp-2; TableS1 exact GL0247266 row | supports | The paper-local ORF and full-length sequence are explicitly recorded. No global database accession or cultured source organism is inferred. |
| E5 | https://doi.org/10.7717/peerj.17553/supp-7; Supplemental ArticleS3 panelA | supports | The selected mature N-terminus is HGAME, consistent with the intended protein construct. |
| E6 | src/habitatmech/seed.py; Complete private concept/document comparison | supports | Only the target graph changes; all3218 unrelated complete concepts and all target non-graph fields remain unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The sampled humus was pooled from deadwood-adjacent microsites. No universal tropical-humus community or field process is inferred.
- Only recombinant GL0247266 is selected. GL0183513 was accompanied by an additional protein band and is outside this graph.
- The ORF identifier is publication-local. No exact active UniProt accession has been verified, so no accession or protein_examples entry is invented. The Enterobacter annotation is not an isolated strain.
- Figure7 is qualitative and lacks a reported replicate distribution or quantitative effect estimate for the selected contrast. Chromatographic offsets must not be interpreted as concentrations.
- Synergy Methods state four hours, whereas the Figure7 caption states overnight. The graph preserves this discrepancy and does not specify an exact duration.
- The assay uses added copper and ascorbate. Neither oxidative product identity nor a general catalytic mechanism is inferred solely from the displayed non-oxidized standards.
- The paper reports no cellulose activity for the selected construct; predicted substrate specificity does not override that experimental result.
- Native expression, fungal adhesion, antagonism, decomposition flux and community-level prevalence remain unmeasured for this graph.
- Original CC BY4.0 XML and sampling PDF were imported with verified object/catalog hashes; Drive publication is pending. The asset package is undergoing registration.
- Earlier forest-humus gap assessments remain historical; this draft does not confer applied coverage.
- Full applied gates remain pending after the documented baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T191647Z-tropical-humus-recombinant-chitin-assay
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tropical humus: metagenomic protein and bounded chitinase assay'
started_at: '2026-12-11T19:15:03.277990Z'
finished_at: '2026-12-11T19:16:47Z'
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
summary: A private graph connects a tropical-humus metagenomic sequence to qualitative
  enhancement of chitinase product release by recombinant GL0247266. It preserves
  the distinction between sequence provenance, a laboratory assay and unmeasured ecological
  activity.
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
  - path: data/habitats/terrestrial/humus__06910d6f.yaml
    sha256: 3a7a86db110ee07ab6f527e06720c8e046b0d00f10e21a1c40e1fd286bc69107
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
- target_id: habitatmech:GOLD.e2eda4df10
  path: data/habitats/terrestrial/humus__06910d6f.yaml
  label: tropical forest humus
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
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Native causal overlay to create
scope:
  description: Whole target and exact native context; original sampling and metagenomic
    provenance; expression, purification and activity Methods and selected Results;
    Figures6-7; exact TableS1 row and supplemental ArticleS3; complete private graph
    and projection.
  selection: One tropical forest humus owner outside frozen30 and future56.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2eda4df10
  exclusions:
  - target: Other predicted proteins, ecological antagonism and field decomposition
    reason: Those claims are not established by the selected assay.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact native rows
  summary: The owner denotes tropical humus under ENVO:01000000. Its zero vocabulary
    count is omitted; exact source path, item review and label exclusion remain intact.
  accessed_at: '2026-12-11T19:16:47Z'
  support: supports
  snapshot_sha256: 78b8fe0313354673fa7405580dda6bc914e696e22b484aba6725e03b0aa423d9
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/d14030220
  locator: Sampling and extraction Methods pp.2-3; Figure1
  summary: Pooled humus from deadwood-adjacent locations in Cuc Phuong supplies the
    metagenomic material.
  accessed_at: '2026-12-11T19:16:47Z'
  support: supports
  snapshot_sha256: 31b67bfc9483f9f4bde8f216d2c3aefb8ead7accba189e6bcf9eece329d4161a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.17553
  locator: Metagenomic-data, expression, purification and activity Methods; selected
    Results; Figures6-7
  summary: The selected GL0247266 recombinant protein has a comparative beta-chitin
    assay. The graph is limited to qualitative product release with chitinase.
  accessed_at: '2026-12-11T19:16:47Z'
  support: supports
  snapshot_sha256: 1148aecee95db661744162746e48881f7a715d11c2de08cda3b789fb464bf8f1
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.17553/supp-2
  locator: TableS1 exact GL0247266 row
  summary: The paper-local ORF and full-length sequence are explicitly recorded. No
    global database accession or cultured source organism is inferred.
  accessed_at: '2026-12-11T19:16:47Z'
  support: supports
  snapshot_sha256: 10580ef2a8cff35ab740d8bfac75aed4ee381807999f6521ba7e03c664256f1c
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.17553/supp-7
  locator: Supplemental ArticleS3 panelA
  summary: The selected mature N-terminus is HGAME, consistent with the intended protein
    construct.
  accessed_at: '2026-12-11T19:16:47Z'
  support: supports
  snapshot_sha256: 09afd5ea259a86bd12b416c8f294283a39e93d7abc59685d36721673eae56113
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison
  summary: Only the target graph changes; all3218 unrelated complete concepts and
    all target non-graph fields remain unchanged.
  accessed_at: '2026-12-11T19:16:47Z'
  support: supports
  snapshot_sha256: 04d8e4ac473fa8bdb65746a7a3b24f537fbe7bface0c9a763e87aac2aa64260c
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/tropical-humus-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: Terminal exit0; log SHA256 e991a53ad3a1a247f54bb6c4b6ec8838af9e0d9c8ab1ab9aca12c850228d49a2
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/humus__06910d6f.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: Terminal exit0; log SHA256 959978225eeb435cadeae8b3617eac31e99f44a8b15980da65123c9706a413f4
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_humus__06910d6f.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: Only target graph changes; all3218 unrelated complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: No maintained graph, actual event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Humus sequence provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Original sampling and the later study link the recombinant sequence to
    pooled Cuc Phuong humus. This does not identify a single field organism.
- assessment_id: A2
  area: graph
  topic: Biochemical comparison
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  evidence_ids:
  - E3
  summary: A qualitative chromatogram comparison supports enhanced product release
    under the reported assay conditions. No in situ activity, cellulose activity,
    absolute rate or ecological mediator is asserted.
- assessment_id: A3
  area: provenance
  topic: Construct identity and native conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  evidence_ids:
  - E4
  - E5
  - E6
  summary: The selected paper-local ORF and mature N-terminus are verified. The entire
    non-graph record and all other concepts remain unchanged.
actions:
- action_id: A1
  description: Re-prove and apply the scoped tropical-humus recombinant-protein graph
    on the later actual base.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native identity, humus genus, source path and source units.
  - Retain paper-local protein identity, recombinant construct and qualitative assay
    scope.
  - Do not infer a field pathway, cultured source strain or global protein accession.
  - Append actual graph event/history; inspect forced canary and complete generated
    diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save an applied assessment.
limitations:
- Private preparation only; no maintained application, actual history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The sampled humus was pooled from deadwood-adjacent microsites. No universal tropical-humus
  community or field process is inferred.
- Only recombinant GL0247266 is selected. GL0183513 was accompanied by an additional
  protein band and is outside this graph.
- The ORF identifier is publication-local. No exact active UniProt accession has been
  verified, so no accession or protein_examples entry is invented. The Enterobacter
  annotation is not an isolated strain.
- Figure7 is qualitative and lacks a reported replicate distribution or quantitative
  effect estimate for the selected contrast. Chromatographic offsets must not be interpreted
  as concentrations.
- Synergy Methods state four hours, whereas the Figure7 caption states overnight.
  The graph preserves this discrepancy and does not specify an exact duration.
- The assay uses added copper and ascorbate. Neither oxidative product identity nor
  a general catalytic mechanism is inferred solely from the displayed non-oxidized
  standards.
- The paper reports no cellulose activity for the selected construct; predicted substrate
  specificity does not override that experimental result.
- Native expression, fungal adhesion, antagonism, decomposition flux and community-level
  prevalence remain unmeasured for this graph.
- Original CC BY4.0 XML and sampling PDF were imported with verified object/catalog
  hashes; Drive publication is pending. The asset package is undergoing registration.
- Earlier forest-humus gap assessments remain historical; this draft does not confer
  applied coverage.
- Full applied gates remain pending after the documented baseline TSV repair.
links:
- https://doi.org/10.7717/peerj.17553
- https://doi.org/10.3390/d14030220
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T132652Z-forest-humus-evidence-gaps
  relationship: follow_up
```
