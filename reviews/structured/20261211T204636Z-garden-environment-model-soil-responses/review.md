# Garden environment: soil responses in an explicit horticultural model

- Review: 20261211T204636Z-garden-environment-model-soil-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:41:12.551964Z
- Finished UTC: 2026-12-11T20:46:36Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph links the garden environment to the authors’ deliberately planted horticultural model and its measured soil-property responses. Garden enclosure and soil material remain distinct; the same experiment in the garden-soil graph is disclosed.

## Scope And Provenance

Whole maintained garden and garden-soil records, exact garden PREGO/native inputs, original selected Methods/Results and Figure 2, relevant prior boundary assessments, complete private projection.

Selection: One remaining garden environment in the frozen soil-route worklist.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000011 | data/habitats/terrestrial/garden.yaml | generated | garden |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000011 | Observed terminal exit 0; log SHA256 9bfe2105a80bd87a6bdd3ff7cc0d88ca543692b5c2634d082c2acef79f5a99ab |
| baseline-strict | passed | True | ENVO:00000011 | Observed terminal exit 0; log SHA256 e0c245f28cf71e67c960fd9b7e6d80634b5943bcebf71cabcead1e329754c7b3 |
| Complete concept/document conservation | passed | True | ENVO:00000011 | One graph-only addition; all 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | ENVO:00000011 | No maintained graph, actual event/history, forced canary or applied full gate yet. |

## Scientific And Domain Assessments

### Garden and its experimental model

identity: supported. Targets: ENVO:00000011.

Use an explicit has_horticultural_plot_model context relation. Preserve the garden enclosure identity and all soil-material boundaries without claiming that source locations or PREGO samples are the modeled trial.

### Parallel soil-property responses

graph: supported. Targets: ENVO:00000011.

Controlled amendment treatment means support higher extractable phosphorus and lower bulk density. They do not establish microbial mineralization, improved aeration or a phosphorus-to-plant-yield causal chain.

### Shared experiment and conserved source associations

provenance: supported. Targets: ENVO:00000011.

The garden and garden-soil attachments share the same experiment. Two source taxon associations are retained without assigning either a measured experimental role.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded garden-model graph on the later actual base.

- Preserve native EXACT/REVIEWED garden identity, parent, synonyms and two source taxon associations.
- Keep the explicit horticultural-model relation and shared experimental provenance.
- Restrict edges to measured treatment-mean directions without assigning unsupported significance or microbial mediation.
- Append actual events/history, inspect a forced canary and complete diff, pass required gates and save the applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/garden.yaml; Whole record and exact PREGO/native rows | supports | Garden remains the exactly grounded enclosure/environment, distinct from garden soil. Two TAXON assertions and two displayed source associations are preserved. |
| E2 | https://doi.org/10.3390/horticulturae7100371; Original Methods 2.1-2.2 and 2.5; Results 3.2 | supports | The authors describe annually planted horticultural plots deliberately representing a garden scenario. Eight randomized blocks compare repeated full-rate compost incorporation with planted unamended plots. This directly supports a model-context relation without requiring the site itself to be classified as a garden. |
| E3 | https://doi.org/10.3390/horticulturae7100371; Original Figure 2, PDF page 8, visually re-inspected | supports | Full-rate garden compost has higher extractable phosphorus and lower dry bulk density than unamended control in the plotted treatment means. Eight replicate means and standard errors are shown. No contrast-specific individual-endpoint P value is assigned. |
| E4 | src/habitatmech/seed.py; Complete generated projection | supports | Only causal_graphs changes; all 3218 other complete concepts and every nongraph target field remain unchanged. |
| E5 | curation/causal_graphs/garden_soil.yaml; Complete existing soil-material overlay and record | supports | The same experiment is already attached to garden soil. The new environment attachment is explicitly a horticultural model and is not independent replication. The existing overlay and material record are unchanged. |
| E6 | reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml; Relevant garden enclosure/material assessment E5 and associated findings | supports | The prior green-roof review treats garden as an enclosure and removes its inappropriate use as a soil-material superclass. The current graph preserves that boundary and does not alter any parent. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The experiment deliberately represents a garden scenario; the graph does not assert that Deers Farm itself has the garden ontology identity.
- The source establishes a controlled amendment response in planted soil plots. No universal effect across gardens, animal-display enclosures or compost products is inferred.
- The individual extractable-P and bulk-density contrasts have no explicit contrast-specific P value in the inspected figure. Multivariate ANOSIM significance is not reassigned to these individual endpoints.
- PREGO taxon associations remain source metadata. Pair-level original source texts were not recovered or used to assign the trial response to those organisms.
- The same field experiment already supports garden soil; multiple habitat attachments do not add independent replication.
- The registered original PDF retains a historical .xml filename. Its PDF identity, local object and canonical catalog hashes were reverified; no new download or publication was attempted.
- Ignored-inclusive prior-reference searches found green-roof boundary assessments and older bulk-soil and zoological-garden context reviews. Their garden/environment versus soil/material distinctions were inspected and preserved.
- The original Figure 2 on page 8 was visually re-inspected. Other endpoint figures and plant-yield claims are outside this graph.
- Native review-bundle contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T204636Z-garden-environment-model-soil-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Garden environment: soil responses in an explicit horticultural model'
started_at: '2026-12-11T20:41:12.551964Z'
finished_at: '2026-12-11T20:46:36Z'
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
summary: A private graph links the garden environment to the authors’ deliberately
  planted horticultural model and its measured soil-property responses. Garden enclosure
  and soil material remain distinct; the same experiment in the garden-soil graph
  is disclosed.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/causal_graphs/garden_soil.yaml
    sha256: 32cdcdeaba33224882c28199973ab52bdf2f6b3ea33781b99156b502c165e07a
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
  - path: data/habitats/terrestrial/garden.yaml
    sha256: af09d876ab047fe0545be2b9c98229a6baf16a87e9d93c692382c29becceae0f
    role: target
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: e9ab12c5c6a7011e79b7777edc5bddbd616bc492419f0e2f8fb21dd571685c2e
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
- target_id: ENVO:00000011
  path: data/habitats/terrestrial/garden.yaml
  label: garden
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
    path: curation/causal_graphs/garden.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained garden and garden-soil records, exact garden PREGO/native
    inputs, original selected Methods/Results and Figure 2, relevant prior boundary
    assessments, complete private projection.
  selection: One remaining garden environment in the frozen soil-route worklist.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000011
  exclusions:
  - target: Every garden, the formal site identity of Deers Farm and native PREGO
      strain mechanisms
    reason: The source explicitly models a horticultural garden scenario; its soil-property
      response does not establish those broader claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/garden.yaml
  locator: Whole record and exact PREGO/native rows
  summary: Garden remains the exactly grounded enclosure/environment, distinct from
    garden soil. Two TAXON assertions and two displayed source associations are preserved.
  accessed_at: '2026-12-11T20:46:36Z'
  support: supports
  snapshot_sha256: 4c6e09731d9e2421adf4e697b814e3b18e0ec137b2b4e39b1832f16318035a69
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae7100371
  locator: Original Methods 2.1-2.2 and 2.5; Results 3.2
  summary: The authors describe annually planted horticultural plots deliberately
    representing a garden scenario. Eight randomized blocks compare repeated full-rate
    compost incorporation with planted unamended plots. This directly supports a model-context
    relation without requiring the site itself to be classified as a garden.
  accessed_at: '2026-12-11T20:46:36Z'
  support: supports
  snapshot_sha256: 0e1589053431b2f14c6448f8cf68c935b0ac8a4923972da0d86936e6e92e5315
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae7100371
  locator: Original Figure 2, PDF page 8, visually re-inspected
  summary: Full-rate garden compost has higher extractable phosphorus and lower dry
    bulk density than unamended control in the plotted treatment means. Eight replicate
    means and standard errors are shown. No contrast-specific individual-endpoint
    P value is assigned.
  accessed_at: '2026-12-11T20:46:36Z'
  support: supports
  snapshot_sha256: 37aa151269ea1b38b9d738504ba489ae442058e0e58dbae4d430aeb23d4ebd06
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete generated projection
  summary: Only causal_graphs changes; all 3218 other complete concepts and every
    nongraph target field remain unchanged.
  accessed_at: '2026-12-11T20:46:36Z'
  support: supports
  snapshot_sha256: 731a4dc25561e416f3ef88021046a70c941c4f60c14ae3d34df319aabc8187a7
- evidence_id: E5
  kind: record_content
  reference: curation/causal_graphs/garden_soil.yaml
  locator: Complete existing soil-material overlay and record
  summary: The same experiment is already attached to garden soil. The new environment
    attachment is explicitly a horticultural model and is not independent replication.
    The existing overlay and material record are unchanged.
  accessed_at: '2026-12-11T20:46:36Z'
  support: supports
  snapshot_sha256: 32cdcdeaba33224882c28199973ab52bdf2f6b3ea33781b99156b502c165e07a
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml
  locator: Relevant garden enclosure/material assessment E5 and associated findings
  summary: The prior green-roof review treats garden as an enclosure and removes its
    inappropriate use as a soil-material superclass. The current graph preserves that
    boundary and does not alter any parent.
  accessed_at: '2026-12-11T20:46:36Z'
  support: supports
  snapshot_sha256: 15e7ea78e6e45f3f461bfa57deceba1bff8795aedfe0e9c37221789ef149eacd
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/garden-environment-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: Observed terminal exit 0; log SHA256 9bfe2105a80bd87a6bdd3ff7cc0d88ca543692b5c2634d082c2acef79f5a99ab
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/garden.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: Observed terminal exit 0; log SHA256 e0c245f28cf71e67c960fd9b7e6d80634b5943bcebf71cabcead1e329754c7b3
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: One graph-only addition; all 3218 other complete concepts and all other
    target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000011
  summary: No maintained graph, actual event/history, forced canary or applied full
    gate yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Garden and its experimental model
  outcome: supported
  target_ids:
  - ENVO:00000011
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: Use an explicit has_horticultural_plot_model context relation. Preserve
    the garden enclosure identity and all soil-material boundaries without claiming
    that source locations or PREGO samples are the modeled trial.
- assessment_id: A2
  area: graph
  topic: Parallel soil-property responses
  outcome: supported
  target_ids:
  - ENVO:00000011
  evidence_ids:
  - E2
  - E3
  summary: Controlled amendment treatment means support higher extractable phosphorus
    and lower bulk density. They do not establish microbial mineralization, improved
    aeration or a phosphorus-to-plant-yield causal chain.
- assessment_id: A3
  area: provenance
  topic: Shared experiment and conserved source associations
  outcome: supported
  target_ids:
  - ENVO:00000011
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The garden and garden-soil attachments share the same experiment. Two source
    taxon associations are retained without assigning either a measured experimental
    role.
actions:
- action_id: A1
  description: Re-prove and apply the bounded garden-model graph on the later actual
    base.
  finding_ids: []
  target_ids:
  - ENVO:00000011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native EXACT/REVIEWED garden identity, parent, synonyms and two source
    taxon associations.
  - Keep the explicit horticultural-model relation and shared experimental provenance.
  - Restrict edges to measured treatment-mean directions without assigning unsupported
    significance or microbial mediation.
  - Append actual events/history, inspect a forced canary and complete diff, pass
    required gates and save the applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The experiment deliberately represents a garden scenario; the graph does not assert
  that Deers Farm itself has the garden ontology identity.
- The source establishes a controlled amendment response in planted soil plots. No
  universal effect across gardens, animal-display enclosures or compost products is
  inferred.
- The individual extractable-P and bulk-density contrasts have no explicit contrast-specific
  P value in the inspected figure. Multivariate ANOSIM significance is not reassigned
  to these individual endpoints.
- PREGO taxon associations remain source metadata. Pair-level original source texts
  were not recovered or used to assign the trial response to those organisms.
- The same field experiment already supports garden soil; multiple habitat attachments
  do not add independent replication.
- The registered original PDF retains a historical .xml filename. Its PDF identity,
  local object and canonical catalog hashes were reverified; no new download or publication
  was attempted.
- Ignored-inclusive prior-reference searches found green-roof boundary assessments
  and older bulk-soil and zoological-garden context reviews. Their garden/environment
  versus soil/material distinctions were inspected and preserved.
- The original Figure 2 on page 8 was visually re-inspected. Other endpoint figures
  and plant-yield claims are outside this graph.
- Native review-bundle contract tests and all actual application gates remain pending.
links:
- https://doi.org/10.3390/horticulturae7100371
related_reviews: []
```
