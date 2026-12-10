# Compost soil and potting mixture: material scope and extract-assay audit

- Review: 20261210T200129Z-compost-soil-and-potting-extract-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:00:02Z
- Finished UTC: 2026-12-10T20:01:29Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The selected commercial potting-mixture experiment supports four additional scoped edges. The narrower compost-soil record retains an explicit evidence gap. Both native identities and all existing claims are preserved; no maintained graph has yet changed.

## Scope And Provenance

Both complete current records, native source projections, material boundaries, unchanged prior potting graph and every new candidate edge.

Selection: One graphless soil-priority record and the existing potting-mixture owner identified by its selected experimental source.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 52bf5e2a2b9b6bfda1aef8cc43ad8a288123ab31.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |
| ENVO:03000133 | data/habitats/terrestrial/agricultural_potting_mixture.yaml | generated | agricultural potting mixture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Both complete current target strict validations | passed | True | ENVO:00005747, ENVO:03000133 | Both current records scanned with zero errors. Structural validity does not establish source-material equivalence. |
| Private overlay validation and full new-graph inspection | passed | True | ENVO:03000133 | One private overlay with two graphs validated; the new four-edge graph was fully read and the existing graph is unchanged. |
| Complete publication QC | unavailable | True | ENVO:00005747, ENVO:03000133 | Existing retained-base publication prerequisite remains blocked; no full-QC or whole-corpus completion claim. |

## Scientific And Domain Assessments

### Keep compost-derived soil and commercial plant-growth mixtures distinct

identity: supported. Targets: ENVO:00005747, ENVO:03000133.

The native compost-soil definition requires soil derived from compost; the potting-mixture definition covers mixed materials used to grow plants. The selected material and assay explicitly satisfy the latter use. The paper wording alone does not establish the former composition, so the candidate is assigned only to potting mixture.

### Preserve native source counts, taxa and hierarchy

provenance: supported. Targets: ENVO:00005747, ENVO:03000133.

No source table, grounding, definition, parent, taxon or lifecycle change is proposed. PREGO TAXON counts and GOLD ORGANISM counts retain their own units. The 25 projected compost taxa are not asserted as experimentally causal or exhaustively verified characteristic organisms.

### Scoped potting-mixture extract experiment

graph: supported. Targets: ENVO:03000133.

The four new edges connect the source mixture, recovered community, controlled inoculation and two parallel responses. Existing five edges are preserved. Shoot growth is represented by its measured fresh-mass endpoint, not a rate. No specific taxon, protein, siderophore or sufficient iron mediator is inferred.

### Compost-soil causal evidence remains unresolved

completeness: concern. Targets: ENVO:00005747.

No maintained compost-soil overlay was found in an ignored-inclusive bounded owner search. The selected experiment supports a commercial potting-mixture assay; broader compost-amendment and active-composting discovery results do not establish this narrower material identity. Leave the graph gap explicit and continue source discovery; this is not proof that suitable evidence does not exist.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; data/habitats/terrestrial/agricultural_potting_mixture.yaml; Both complete current records; native inventories, exact minted source keys, definitions, parent edges and existing overlay | supports | Compost soil is PREGO-self-grounded to ENVO:00005747, EXACT/SEEDED, with soil as parent. The 105 TAXON assertions are not 105 samples; 25 ranked emitted taxa match the raw projection. The source mint is habitatmech:PREGO.d07c1afc31 and has no item decision in the inspected table. Potting mixture remains CLOSE/REVIEWED with agricultural environmental material as parent, one ORGANISM assertion and two GOLD node IDs. The existing five-edge graph and prior guarded parent correction remain unchanged. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3701873/fullTextXML; Carvalhais et al. 2013, PMID23847639, DOI10.3389/fpls.2013.00235; original Plant cultivation, Plant harvest and element-analysis Methods, shoot-growth and nutritional Results, Figures 1 and 4 | supports | The study calls Greenfingers B2 commercial potting mix compost soil and uses its extract in a 1:1 blend with University of California mix. Unfiltered extract versus 0.22-micrometre-filtered extract increased pooled shoot fresh mass and DTPA-extractable rhizosphere iron. Three reported biological replicates remain distinct from pooled plants and jars. Fe-EDTA did not reproduce the growth response. The article does not characterize a soil derived from compost independently of the commercial growing-medium identity. |
| E3 | reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml; Complete prior native scientific assessment and its unchanged five-edge overlay | supports | The earlier leaf-compost consortium transfer and substrate-bioactivity graph was assessed against its original study, and its source-parent finding was locally resolved. This pass reads the complete current record and graph and reuses that assessment for unchanged claims; it does not claim a fresh full-text audit of PMID12514027. |
| E4 | https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0001.webp; Original publisher Figure 1, visually inspected | supports | The microbial-extract treatment has the marked shoot fresh-mass response; root bars and the Fe-EDTA comparison do not support the same increase. Means and SE use three biological replicates of fifty pooled plants. No exact bar heights are digitized. |
| E5 | https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0004.webp; Original publisher Figure 4, visually inspected | supports | DTPA-extractable iron is the asterisk-marked rhizosphere contrast; the graph adds no significant copper, manganese or zinc response from this figure. Three replicate pools and SE are retained, without digitized values or an iron-to-growth mediator. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Compost soil remains graphless; this bounded search and material assessment is not an exhaustive absence claim. Ignored files were included in the bounded overlay and direct-target review searches.
- The paper uses commercial compost-soil wording without a full formulation. Do not merge or re-ground the two native habitat records on that wording.
- The study compares a mixed unfiltered extract with its filtered control; individual organisms and all filter-sensitive particulate contributions were not isolated.
- Pooled plants and jars are not independent replicate counts. The inconsistent total-plant wording in the separate autoclaving experiment is not used; the selected contrast follows the main Methods and Figure 1 replicate specification.
- The graph uses fresh mass as the shoot-growth readout and DTPA extraction as an operational iron readout. It adds no field efficacy, growth-rate, root-growth or universal material claim.
- The unchanged five-edge graph reuses the linked prior scientific assessment; it was not reacquired or independently peer-reviewed in this pass.
- The original Creative Commons Attribution XML and figures and selected public metadata have durable local literature imports with Drive publication pending. The XML does not state a CC version, and none is invented.
- The gene-expression section, supplements and complete taxonomy of the experimental community were not audited for new claims; none enter the candidate.
- Exact historical input hashes verified at 52bf5e2a2b9b6bfda1aef8cc43ad8a288123ab31. Full publication QC and whole-corpus scientific completion remain unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T200129Z-compost-soil-and-potting-extract-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Compost soil and potting mixture: material scope and extract-assay audit'
started_at: '2026-12-10T20:00:02Z'
finished_at: '2026-12-10T20:01:29Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source and scope pass by the same curation
    agent, not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The selected commercial potting-mixture experiment supports four additional
  scoped edges. The narrower compost-soil record retains an explicit evidence gap.
  Both native identities and all existing claims are preserved; no maintained graph
  has yet changed.
source:
  git_revision: 52bf5e2a2b9b6bfda1aef8cc43ad8a288123ab31
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_potting_mixture.yaml
    sha256: ac80c68971123c6b10f1eae001020e01707f4d9df25d8e51f8cb98dd1aee1292
    role: context
  - path: curation/decisions.tsv
    sha256: 9de09f1d82f7ec6ab09d102d3a33889be5434307155e375da68a2a97dfc9d111
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 7c983bf0f8595b825edf78998c38d796e7c8c5b96b6a1cbe5783521287672373
    role: context
  - path: curation/term_requests.tsv
    sha256: e068e392064bd68cef72fbbdce2246f07cac8417b28ff3438862bd0828cca15b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: e7db481d0301fd87076b064f74f7b65837a134e1c0eb6cf1f6ea79075d01e5c3
    role: target
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: 23e7ad288bdff53e6f731ec127be48f7a29d6e97c48b3234b07a6881fb348ef0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
    sha256: 205ffeb66253e3ef217f6eba9b108969b6ec21523691f42365c851bf161111b5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00005747
  path: data/habitats/terrestrial/compost_soil.yaml
  label: compost soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
    role: Native source, identity or prior scientific assessment
- target_id: ENVO:03000133
  path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  label: agricultural potting mixture
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Native source, identity or prior scientific assessment
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
    role: Native source, identity or prior scientific assessment
scope:
  description: Both complete current records, native source projections, material
    boundaries, unchanged prior potting graph and every new candidate edge.
  selection: One graphless soil-priority record and the existing potting-mixture owner
    identified by its selected experimental source.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005747
  - ENVO:03000133
  exclusions:
  - target: All compost amendments, active composting, general plant-growth promotion
      and exact microbial mechanisms
    reason: These materials and causal mediators are not established by the selected
      extract assay.
checks:
- check_id: C1
  name: Both complete current target strict validations
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  summary: Both current records scanned with zero errors. Structural validity does
    not establish source-material equivalence.
- check_id: C2
  name: Private overlay validation and full new-graph inspection
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/potting-growth-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: One private overlay with two graphs validated; the new four-edge graph
    was fully read and the existing graph is unchanged.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  summary: Existing retained-base publication prerequisite remains blocked; no full-QC
    or whole-corpus completion claim.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml; data/habitats/terrestrial/agricultural_potting_mixture.yaml
  locator: Both complete current records; native inventories, exact minted source
    keys, definitions, parent edges and existing overlay
  summary: Compost soil is PREGO-self-grounded to ENVO:00005747, EXACT/SEEDED, with
    soil as parent. The 105 TAXON assertions are not 105 samples; 25 ranked emitted
    taxa match the raw projection. The source mint is habitatmech:PREGO.d07c1afc31
    and has no item decision in the inspected table. Potting mixture remains CLOSE/REVIEWED
    with agricultural environmental material as parent, one ORGANISM assertion and
    two GOLD node IDs. The existing five-edge graph and prior guarded parent correction
    remain unchanged.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 2b3f69235aecbea2e8cc3194cd0f2a5689984bc11d39c3b6febc92a035eca3f2
- evidence_id: E2
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3701873/fullTextXML
  locator: Carvalhais et al. 2013, PMID23847639, DOI10.3389/fpls.2013.00235; original
    Plant cultivation, Plant harvest and element-analysis Methods, shoot-growth and
    nutritional Results, Figures 1 and 4
  summary: The study calls Greenfingers B2 commercial potting mix compost soil and
    uses its extract in a 1:1 blend with University of California mix. Unfiltered
    extract versus 0.22-micrometre-filtered extract increased pooled shoot fresh mass
    and DTPA-extractable rhizosphere iron. Three reported biological replicates remain
    distinct from pooled plants and jars. Fe-EDTA did not reproduce the growth response.
    The article does not characterize a soil derived from compost independently of
    the commercial growing-medium identity.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 9c85277dcd8706e651c1266f649c3fd3c151b548bdac753417499c7df5625871
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261210T190639Z-potting-mixture-applied-graph-and-parent/review.yaml
  locator: Complete prior native scientific assessment and its unchanged five-edge
    overlay
  summary: The earlier leaf-compost consortium transfer and substrate-bioactivity
    graph was assessed against its original study, and its source-parent finding was
    locally resolved. This pass reads the complete current record and graph and reuses
    that assessment for unchanged claims; it does not claim a fresh full-text audit
    of PMID12514027.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 205ffeb66253e3ef217f6eba9b108969b6ec21523691f42365c851bf161111b5
- evidence_id: E4
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0001.webp
  locator: Original publisher Figure 1, visually inspected
  summary: The microbial-extract treatment has the marked shoot fresh-mass response;
    root bars and the Fe-EDTA comparison do not support the same increase. Means and
    SE use three biological replicates of fifty pooled plants. No exact bar heights
    are digitized.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 4c2b928493875e7ba80c421b3c7a3e5a47445929af6d25289e335c965b6dcdea
- evidence_id: E5
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/49996/xml-images/fpls-04-00235-g0004.webp
  locator: Original publisher Figure 4, visually inspected
  summary: DTPA-extractable iron is the asterisk-marked rhizosphere contrast; the
    graph adds no significant copper, manganese or zinc response from this figure.
    Three replicate pools and SE are retained, without digitized values or an iron-to-growth
    mediator.
  accessed_at: '2026-12-10T20:01:29Z'
  support: supports
  snapshot_sha256: 246466de5a78e51650afb33a81a96a3b847f981c2937b83ce499d5ae3ce5c54f
assessments:
- assessment_id: A1
  area: identity
  topic: Keep compost-derived soil and commercial plant-growth mixtures distinct
  outcome: supported
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
  summary: The native compost-soil definition requires soil derived from compost;
    the potting-mixture definition covers mixed materials used to grow plants. The
    selected material and assay explicitly satisfy the latter use. The paper wording
    alone does not establish the former composition, so the candidate is assigned
    only to potting mixture.
- assessment_id: A2
  area: provenance
  topic: Preserve native source counts, taxa and hierarchy
  outcome: supported
  target_ids:
  - ENVO:00005747
  - ENVO:03000133
  evidence_ids:
  - E1
  - E3
  summary: No source table, grounding, definition, parent, taxon or lifecycle change
    is proposed. PREGO TAXON counts and GOLD ORGANISM counts retain their own units.
    The 25 projected compost taxa are not asserted as experimentally causal or exhaustively
    verified characteristic organisms.
- assessment_id: A3
  area: graph
  topic: Scoped potting-mixture extract experiment
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E2
  - E4
  - E5
  summary: The four new edges connect the source mixture, recovered community, controlled
    inoculation and two parallel responses. Existing five edges are preserved. Shoot
    growth is represented by its measured fresh-mass endpoint, not a rate. No specific
    taxon, protein, siderophore or sufficient iron mediator is inferred.
- assessment_id: A4
  area: completeness
  topic: Compost-soil causal evidence remains unresolved
  outcome: concern
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  summary: No maintained compost-soil overlay was found in an ignored-inclusive bounded
    owner search. The selected experiment supports a commercial potting-mixture assay;
    broader compost-amendment and active-composting discovery results do not establish
    this narrower material identity. Leave the graph gap explicit and continue source
    discovery; this is not proof that suitable evidence does not exist.
findings: []
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- Compost soil remains graphless; this bounded search and material assessment is not
  an exhaustive absence claim. Ignored files were included in the bounded overlay
  and direct-target review searches.
- The paper uses commercial compost-soil wording without a full formulation. Do not
  merge or re-ground the two native habitat records on that wording.
- The study compares a mixed unfiltered extract with its filtered control; individual
  organisms and all filter-sensitive particulate contributions were not isolated.
- Pooled plants and jars are not independent replicate counts. The inconsistent total-plant
  wording in the separate autoclaving experiment is not used; the selected contrast
  follows the main Methods and Figure 1 replicate specification.
- The graph uses fresh mass as the shoot-growth readout and DTPA extraction as an
  operational iron readout. It adds no field efficacy, growth-rate, root-growth or
  universal material claim.
- The unchanged five-edge graph reuses the linked prior scientific assessment; it
  was not reacquired or independently peer-reviewed in this pass.
- The original Creative Commons Attribution XML and figures and selected public metadata
  have durable local literature imports with Drive publication pending. The XML does
  not state a CC version, and none is invented.
- The gene-expression section, supplements and complete taxonomy of the experimental
  community were not audited for new claims; none enter the candidate.
- Exact historical input hashes verified at 52bf5e2a2b9b6bfda1aef8cc43ad8a288123ab31.
  Full publication QC and whole-corpus scientific completion remain unavailable.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T190639Z-potting-mixture-applied-graph-and-parent
  relationship: Extends the prior assessed potting graph with a separate experiment
    while preserving its resolved local finding and original graph
links:
- https://doi.org/10.3389/fpls.2013.00235
```
