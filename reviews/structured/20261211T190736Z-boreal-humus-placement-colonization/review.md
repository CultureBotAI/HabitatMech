# Boreal humus: experimental placement and fungal recolonization

- Review: 20261211T190736Z-boreal-humus-placement-colonization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T19:06:09.483396Z
- Finished UTC: 2026-12-11T19:07:36Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph captures a field placement effect on fungal recolonization of separated boreal humus. The composite treatment supports a community response; it does not establish competition as the isolated mediator.

## Scope And Provenance

Whole maintained target and exact native rows; original sampling, preparation, placement and community-analysis Methods; selected Results; visually inspected Figure4; complete private candidate and projection.

Selection: One boreal forest humus owner outside frozen30 and future55.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.68f93ab25d | data/habitats/terrestrial/humus__4ab1afcf.yaml | generated | boreal forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.68f93ab25d | Terminal exit0; log SHA256 da2b30e7c89bbc4a95277fc169a5688345cfd7e2e461c516080bf54ebdd4048c |
| baseline-strict | passed | True | habitatmech:GOLD.68f93ab25d | Terminal exit0; log SHA256 b6b246e03f25e97cc608ba7508e1c8d8ee35b5a2a0e0ce4d070ac2f8a7fe37a8 |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.68f93ab25d | Only target graph changes; all 3218 unrelated complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.68f93ab25d | No maintained graph, actual event/history or forced canary yet. |

## Scientific And Domain Assessments

### Separated humus material

identity: supported. Targets: habitatmech:GOLD.68f93ab25d.

Explicit humus sampling supports the material assignment. Drying and sterilization restrict transfer to the prepared-substrate experiment.

### Placement response

graph: supported. Targets: habitatmech:GOLD.68f93ab25d.

The manipulated depth treatment changes relative guild composition. Community membership is measured by amplicons; causal mediation and absolute abundance are not asserted.

### Native-input conservation

provenance: supported. Targets: habitatmech:GOLD.68f93ab25d.

Definition, parent, mapping status, source count and existing history remain unchanged in the projection.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the scoped boreal-humus community graph on the later actual base.

- Preserve identity, definition, humus genus, exact synonym and source units.
- Retain prepared-material, composite-placement and relative-amplicon scope.
- Append actual graph event/history; inspect forced canary and complete diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save an applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target; exact native rows | supports | The owner denotes boreal humus under ENVO:01000000. Its one GOLD organism assertion, exact synonym, source-label exclusion and item review remain intact. |
| E2 | https://doi.org/10.1111/1365-2435.12677; Methods pp.1969-1970; Results and Figure4 p.1973 | supports | Separated humus was prepared in mesh bags and experimentally placed at different profile depths. The measured fungal guild ratio supports a bounded placement response. |
| E3 | src/habitatmech/seed.py; Complete private concept/document comparison | supports | Only the target graph changes; all 3218 unrelated complete concepts and all target non-graph fields remain identical. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- Eight blocks were established, with four samples lost across the experiment; Figure4 reports n=8. Allocation of those losses is not reconstructed.
- No quantitative ratio, absolute biomass change or unreported pairwise P value is inferred. Moulds and yeasts are excluded from the displayed guild ratio.
- Fungal guild assignments derive from sequence annotation. Depth combines local biota and environmental conditions, so interference competition is not isolated.
- Humus respiration was excluded from further statistical analysis; no decomposition edge is transferred from litter results.
- Supplementary tables were not inspected. Figure4 and relevant original Methods and Results were inspected.
- The licensed Wiley PDF has copyright notices without an identified Creative Commons grant. It remains local; no registration or upload was attempted. The public fulltext download failed; the authorized native Wiley TDM route succeeded.
- The earlier forest-humus gap assessment remains historical. This draft addresses its boreal graph gap prospectively; it does not resolve the tropical gap or confer applied coverage.
- Full applied gates remain pending after the separately documented baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T190736Z-boreal-humus-placement-colonization
kind: record
repository: CultureBotAI/HabitatMech
title: 'Boreal humus: experimental placement and fungal recolonization'
started_at: '2026-12-11T19:06:09.483396Z'
finished_at: '2026-12-11T19:07:36Z'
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
summary: A private graph captures a field placement effect on fungal recolonization
  of separated boreal humus. The composite treatment supports a community response;
  it does not establish competition as the isolated mediator.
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
  - path: data/habitats/terrestrial/humus__4ab1afcf.yaml
    sha256: 00179db495a80d8bc73d649c104e9c89e2a9e7bb785fab19efb922c8682c4327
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
- target_id: habitatmech:GOLD.68f93ab25d
  path: data/habitats/terrestrial/humus__4ab1afcf.yaml
  label: boreal forest humus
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
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained target and exact native rows; original sampling, preparation,
    placement and community-analysis Methods; selected Results; visually inspected
    Figure4; complete private candidate and projection.
  selection: One boreal forest humus owner outside frozen30 and future55.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.68f93ab25d
  exclusions:
  - target: Litter substrates and mixed litter-humus experiments
    reason: The selected response is restricted to separately sampled humus.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target; exact native rows
  summary: The owner denotes boreal humus under ENVO:01000000. Its one GOLD organism
    assertion, exact synonym, source-label exclusion and item review remain intact.
  accessed_at: '2026-12-11T19:07:36Z'
  support: supports
  snapshot_sha256: f48a931eb75c8268b0211ccf94783597d60b39da70dd28bce140507dae8be929
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.12677
  locator: Methods pp.1969-1970; Results and Figure4 p.1973
  summary: Separated humus was prepared in mesh bags and experimentally placed at
    different profile depths. The measured fungal guild ratio supports a bounded placement
    response.
  accessed_at: '2026-12-11T19:07:36Z'
  support: supports
  snapshot_sha256: 1038882319007927145f962d031d3d4b559ada430f4004a49b3467a2b5cf6d6e
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison
  summary: Only the target graph changes; all 3218 unrelated complete concepts and
    all target non-graph fields remain identical.
  accessed_at: '2026-12-11T19:07:36Z'
  support: supports
  snapshot_sha256: efb38d36ec07504d156dc982bb878b9bcf4fde165df6455d530f106e0c648c97
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/boreal-humus-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: Terminal exit0; log SHA256 da2b30e7c89bbc4a95277fc169a5688345cfd7e2e461c516080bf54ebdd4048c
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/humus__4ab1afcf.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: Terminal exit0; log SHA256 b6b246e03f25e97cc608ba7508e1c8d8ee35b5a2a0e0ce4d070ac2f8a7fe37a8
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_humus__4ab1afcf.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: Only target graph changes; all 3218 unrelated complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: No maintained graph, actual event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Separated humus material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  - E2
  summary: Explicit humus sampling supports the material assignment. Drying and sterilization
    restrict transfer to the prepared-substrate experiment.
- assessment_id: A2
  area: graph
  topic: Placement response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E2
  summary: The manipulated depth treatment changes relative guild composition. Community
    membership is measured by amplicons; causal mediation and absolute abundance are
    not asserted.
- assessment_id: A3
  area: provenance
  topic: Native-input conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  - E3
  summary: Definition, parent, mapping status, source count and existing history remain
    unchanged in the projection.
actions:
- action_id: A1
  description: Re-prove and apply the scoped boreal-humus community graph on the later
    actual base.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve identity, definition, humus genus, exact synonym and source units.
  - Retain prepared-material, composite-placement and relative-amplicon scope.
  - Append actual graph event/history; inspect forced canary and complete diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save an applied assessment.
limitations:
- Private preparation only; no maintained application, actual history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- Eight blocks were established, with four samples lost across the experiment; Figure4
  reports n=8. Allocation of those losses is not reconstructed.
- No quantitative ratio, absolute biomass change or unreported pairwise P value is
  inferred. Moulds and yeasts are excluded from the displayed guild ratio.
- Fungal guild assignments derive from sequence annotation. Depth combines local biota
  and environmental conditions, so interference competition is not isolated.
- Humus respiration was excluded from further statistical analysis; no decomposition
  edge is transferred from litter results.
- Supplementary tables were not inspected. Figure4 and relevant original Methods and
  Results were inspected.
- The licensed Wiley PDF has copyright notices without an identified Creative Commons
  grant. It remains local; no registration or upload was attempted. The public fulltext
  download failed; the authorized native Wiley TDM route succeeded.
- The earlier forest-humus gap assessment remains historical. This draft addresses
  its boreal graph gap prospectively; it does not resolve the tropical gap or confer
  applied coverage.
- Full applied gates remain pending after the separately documented baseline TSV repair.
links:
- https://doi.org/10.1111/1365-2435.12677
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T132652Z-forest-humus-evidence-gaps
  relationship: follow_up
```
