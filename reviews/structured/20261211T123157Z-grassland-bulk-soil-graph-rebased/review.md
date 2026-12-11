# Grassland bulk soil: scoped graph preparation on the reconciled identity

- Review: 20261211T123157Z-grassland-bulk-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:31:57Z
- Finished UTC: 2026-12-11T12:31:57Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current qualified material identity and broader soil parents are supported. The previously inspected laboratory response is still missing from the graph. Add that bounded experiment while preserving all existing non-graph content and upstream provenance.

## Scope And Provenance

Whole current record, retained native source semantics, compatible material identity, and the previously inspected primary experiment.

Selection: One of six already-defined bulk-soil owners in the proven thirty-record graph batch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0455b502 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml | generated | grassland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.af0455b502 | Terminal exit 0 observed; all thirty affected surviving projections validate, with this target changing only in causal_graphs. |
| Current committed full quality gate | unavailable | True | habitatmech:GOLD.af0455b502 | The command is running at the captured commit; no terminal result has been observed for this draft. Applied candidate validation remains required after mutation. |

## Scientific And Domain Assessments

### Qualified root-system-free material

identity: supported. Targets: habitatmech:GOLD.af0455b502.

Retain the existing qualified material identity, definition and strictly broader soil parents. Preserve the current upstream attribution; no additional identity row or parent exclusion is needed.

### Expressed functional diversity in a bulk compartment

graph: supported. Targets: habitatmech:GOLD.af0455b502.

Original Figure 2b supports the selected same-harvest amendment contrast. It does not establish taxonomic diversity, gene-specific mediation or decomposition. Reuse of the experiment is explicit and adds no independent replication.

### Original source counts and triad roles

provenance: supported. Targets: habitatmech:GOLD.af0455b502.

Preserve node 5870 and 2 ORGANISM assertions. Later 354 BioSamples and 71-sample triads provide material-context support only; broad/local/medium roles are not collapsed.

## Findings

### F3: A supported bulk-compartment response is not represented

minor / open / confirmed; issue key: grassland-bulk-soil-detritus-functional-diversity.

Add the selected root-detritus treatment and KEGG transcript Shannon-diversity response in the root-excluded bulk compartment at the final Nuccio harvest. This is the same experiment used by the prepared rhizosphere and microcosm graphs, not independent replication. Do not infer taxonomic diversity, enzyme activity, decomposition, moisture mediation or plant benefits.

## Recommended Actions And Acceptance Checks

### A1

Add the previously inspected experimental graph to the current material owner.

- Preserve all current non-graph fields and the complete frozen source observations.
- Record one actual ADD_CAUSAL_GRAPH event and one append-only session history; inspect the complete forced canary.
- Retain every primary-source design, intervention, endpoint and inference limitation stated in this assessment and the candidate graph.
- Apply as part of the proven thirty-record batch; run required strict, causal, ontology, evidence, history, reproduction, site and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml; Whole current record and its exact frozen source attestation | supports | The current record is already defined as grassland bulk soil. Its broader material parents are ENVO:00005750, ENVO:00005802. The bare Bulk soil alias is absent and the source has an ITEM review. Its experimental graph is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:5870", "source_label": "Bulk soil", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Grasslands &gt; Bulk soil", "assertion_count": 2, "assertion_unit": "ORGANISM"}]. No taxon or environmental-parameter list is present. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=grassland%20bulk%20soil&amp;ontology=envo&amp;rows=100; Whole bounded current ENVO response and native ontology rows | supports | No query results were returned; this is not exhaustive ontology absence. Bulk soil is root-system-free soil material, whereas grassland area is landscape context. Retain the qualified source mint and the independent bulk-soil genus. This earlier bounded ontology observation concerns the geographic setting term. Upstream now supplies a material parent for the source path; that current valid soil parent is retained. |
| E3 | https://doi.org/10.1038/s41396-019-0582-x; Nuccio et al. 2020 PMID:31953507; original Methods, statistical analysis, Results and Figure 2b | supports | Each root-excluded 1 micrometre mesh bag held 2 g soil with or without 0.016 g aged oat-root detritus. Original Figure 2b at the final 22-day marked-root-age harvest assigns bulk+D letter b versus bulk c for KEGG transcript Shannon diversity. Three biological replicates and one-SE bars are reported. Figure 2a taxonomic groups ab and b overlap; no taxonomic-diversity increase is selected. |
| E4 | https://doi.org/10.1128/mBio.00746-15; Shi et al. 2015 PMID:26242625; original JATS introductory site paragraph and complete Methods | supports | The earlier soil protocol cited in Nuccio describes annual-grassland soil from Hopland in an Avena-dominated area, with root-excluding mesh compartments in its first season. This is material-origin context, not evidence that studies used identical aliquots or soil-series assignments. Its second-season residual soil is explicitly not pure bulk soil. No Shi causal edge or experimental parameter is transferred into the Nuccio graph. |
| E5 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Current graph-only rebase and complete joint native projection | supports | The eight-material proof adds only causal_graphs to this and seven other already-defined records. The joint thirty-record proof also passes. For this target every current non-graph field, including source observations, definition, parents, label, status and history, remains exactly unchanged. The original four-row identity proposal is superseded by compatible upstream curation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier private identity proposal is obsolete because upstream now provides compatible material definitions and parents. Only a graph addition remains; no maintained mutation or completion credit is claimed.
- Whole exact maintained record and selected native rows read. Other cohort members provide context only. The earlier ignored-inclusive exact-ID search covered structured review YAML and was not a whole-repository absence claim.
- The Nuccio original was already inspected for the rhizosphere/microcosm candidates. This assessment reread original soil/bag/amendment/sampling Methods, statistical analysis and selected Results, and visually checked original Figure 2b. No new supplementary image or separate XLSX-table inspection was performed.
- Nuccio PDF remains local under explicit user instructions; its supplement remains private. No upload or permission retry was made.
- The same Nuccio experiment underlies the prepared rhizosphere and microcosm graphs. A different sampled compartment supplies a distinct habitat-specific response, not independent replication or an additional study.
- The paired bags are root excluded. Figure 2a bulk groups ab and b do not establish a taxonomic Shannon difference; Figure 2b groups b and c support the selected expressed-functional difference.
- Random assignment was not stated. Harvests are independently destructive with three biological replicates per treatment/timepoint. Root-age timing is not assumed amendment age; final moisture covariation does not become a causal drying edge.
- Rarefied transcript Shannon diversity and relaxed 80 percent population-level mapping do not establish exact protein activity, enzyme catalytic rates, absolute abundance, cross-feeding or decomposition.
- Shi2015 original JATS identifiers, license, complete Methods and selected introductory site paragraph were read; Results, figures and supplements were not fully reviewed. Its annual-grassland site context is not evidence of identical soil aliquots or a second causal experiment in the graph.
- Shi2015 and the current OLS response are registered separately through the configured literature workflow; publication status must be read from actual receipts, not assumed shared.
- The OLS search is bounded. This supported example does not complete all mechanistic coverage for the material.
- Primary source text, figures and acquisition limitations are reused from the earlier inspected evidence with their original access times and hashes; upstream publication notes were not freshly re-reviewed. The full committed baseline quality gate is still running at draft preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123157Z-grassland-bulk-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Grassland bulk soil: scoped graph preparation on the reconciled identity'
started_at: '2026-12-11T12:31:57Z'
finished_at: '2026-12-11T12:31:57Z'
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
summary: The current qualified material identity and broader soil parents are supported.
  The previously inspected laboratory response is still missing from the graph. Add
  that bounded experiment while preserving all existing non-graph content and upstream
  provenance.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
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
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
    sha256: fb7b8cd7c783e896b2e50b723bd26f977d373a7926935d3b3aab488957ba56af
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.af0455b502
  path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  label: grassland bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Proposed scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing upstream material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Existing source identity and review
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source observations
scope:
  description: Whole current record, retained native source semantics, compatible
    material identity, and the previously inspected primary experiment.
  selection: One of six already-defined bulk-soil owners in the proven thirty-record
    graph batch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0455b502
  exclusions:
  - target: Other records and upstream publication notes
    reason: The joint proof checks interactions; it does not establish a fresh scientific
      review of their entire content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  locator: Whole current record and its exact frozen source attestation
  summary: 'The current record is already defined as grassland bulk soil. Its broader
    material parents are ENVO:00005750, ENVO:00005802. The bare Bulk soil alias is
    absent and the source has an ITEM review. Its experimental graph is still absent.
    Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:5870", "source_label":
    "Bulk soil", "source_path": "Environmental > Terrestrial > Soil > Grasslands >
    Bulk soil", "assertion_count": 2, "assertion_unit": "ORGANISM"}]. No taxon or
    environmental-parameter list is present.'
  accessed_at: '2026-12-11T12:31:57Z'
  support: supports
  snapshot_sha256: fb7b8cd7c783e896b2e50b723bd26f977d373a7926935d3b3aab488957ba56af
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=grassland%20bulk%20soil&ontology=envo&rows=100
  locator: Whole bounded current ENVO response and native ontology rows
  summary: No query results were returned; this is not exhaustive ontology absence.
    Bulk soil is root-system-free soil material, whereas grassland area is landscape
    context. Retain the qualified source mint and the independent bulk-soil genus.
    This earlier bounded ontology observation concerns the geographic setting term.
    Upstream now supplies a material parent for the source path; that current valid
    soil parent is retained.
  accessed_at: '2026-12-11T09:05:21Z'
  support: supports
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Nuccio et al. 2020 PMID:31953507; original Methods, statistical analysis,
    Results and Figure 2b
  summary: Each root-excluded 1 micrometre mesh bag held 2 g soil with or without
    0.016 g aged oat-root detritus. Original Figure 2b at the final 22-day marked-root-age
    harvest assigns bulk+D letter b versus bulk c for KEGG transcript Shannon diversity.
    Three biological replicates and one-SE bars are reported. Figure 2a taxonomic
    groups ab and b overlap; no taxonomic-diversity increase is selected.
  accessed_at: '2026-12-11T09:05:21Z'
  support: supports
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/mBio.00746-15
  locator: Shi et al. 2015 PMID:26242625; original JATS introductory site paragraph
    and complete Methods
  summary: The earlier soil protocol cited in Nuccio describes annual-grassland soil
    from Hopland in an Avena-dominated area, with root-excluding mesh compartments
    in its first season. This is material-origin context, not evidence that studies
    used identical aliquots or soil-series assignments. Its second-season residual
    soil is explicitly not pure bulk soil. No Shi causal edge or experimental parameter
    is transferred into the Nuccio graph.
  accessed_at: '2026-12-11T09:05:21Z'
  support: supports
  snapshot_sha256: 490a78a699ace566984c7eec47a658567aa73ec1854ce56b0e5b785bb83fec01
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Current graph-only rebase and complete joint native projection
  summary: The eight-material proof adds only causal_graphs to this and seven other
    already-defined records. The joint thirty-record proof also passes. For this target
    every current non-graph field, including source observations, definition, parents,
    label, status and history, remains exactly unchanged. The original four-row identity
    proposal is superseded by compatible upstream curation.
  accessed_at: '2026-12-11T12:31:57Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: grassland-bulk-soil-detritus-functional-diversity
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: A supported bulk-compartment response is not represented
  description: Add the selected root-detritus treatment and KEGG transcript Shannon-diversity
    response in the root-excluded bulk compartment at the final Nuccio harvest. This
    is the same experiment used by the prepared rhizosphere and microcosm graphs,
    not independent replication. Do not infer taxonomic diversity, enzyme activity,
    decomposition, moisture mediation or plant benefits.
  target_ids:
  - habitatmech:GOLD.af0455b502
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Identity and non-broader parent assertions are material curation
    concerns. The graph addition is scoped enrichment under the active goal, not a
    universal schema requirement.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: Terminal exit 0 observed; all thirty affected surviving projections validate,
    with this target changing only in causal_graphs.
- check_id: C2
  name: Current committed full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The command is running at the captured commit; no terminal result has been
    observed for this draft. Applied candidate validation remains required after mutation.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified root-system-free material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the existing qualified material identity, definition and strictly
    broader soil parents. Preserve the current upstream attribution; no additional
    identity row or parent exclusion is needed.
- assessment_id: A2
  area: graph
  topic: Expressed functional diversity in a bulk compartment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Original Figure 2b supports the selected same-harvest amendment contrast.
    It does not establish taxonomic diversity, gene-specific mediation or decomposition.
    Reuse of the experiment is explicit and adds no independent replication.
- assessment_id: A3
  area: provenance
  topic: Original source counts and triad roles
  outcome: supported
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E1
  - E5
  summary: Preserve node 5870 and 2 ORGANISM assertions. Later 354 BioSamples and
    71-sample triads provide material-context support only; broad/local/medium roles
    are not collapsed.
actions:
- action_id: A1
  description: Add the previously inspected experimental graph to the current material
    owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Scoped experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all current non-graph fields and the complete frozen source observations.
  - Record one actual ADD_CAUSAL_GRAPH event and one append-only session history;
    inspect the complete forced canary.
  - Retain every primary-source design, intervention, endpoint and inference limitation
    stated in this assessment and the candidate graph.
  - Apply as part of the proven thirty-record batch; run required strict, causal,
    ontology, evidence, history, reproduction, site and full quality gates, then save
    a linked applied assessment.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier
  private identity proposal is obsolete because upstream now provides compatible material
  definitions and parents. Only a graph addition remains; no maintained mutation or
  completion credit is claimed.
- Whole exact maintained record and selected native rows read. Other cohort members
  provide context only. The earlier ignored-inclusive exact-ID search covered structured
  review YAML and was not a whole-repository absence claim.
- The Nuccio original was already inspected for the rhizosphere/microcosm candidates.
  This assessment reread original soil/bag/amendment/sampling Methods, statistical
  analysis and selected Results, and visually checked original Figure 2b. No new supplementary
  image or separate XLSX-table inspection was performed.
- Nuccio PDF remains local under explicit user instructions; its supplement remains
  private. No upload or permission retry was made.
- The same Nuccio experiment underlies the prepared rhizosphere and microcosm graphs.
  A different sampled compartment supplies a distinct habitat-specific response, not
  independent replication or an additional study.
- The paired bags are root excluded. Figure 2a bulk groups ab and b do not establish
  a taxonomic Shannon difference; Figure 2b groups b and c support the selected expressed-functional
  difference.
- Random assignment was not stated. Harvests are independently destructive with three
  biological replicates per treatment/timepoint. Root-age timing is not assumed amendment
  age; final moisture covariation does not become a causal drying edge.
- Rarefied transcript Shannon diversity and relaxed 80 percent population-level mapping
  do not establish exact protein activity, enzyme catalytic rates, absolute abundance,
  cross-feeding or decomposition.
- Shi2015 original JATS identifiers, license, complete Methods and selected introductory
  site paragraph were read; Results, figures and supplements were not fully reviewed.
  Its annual-grassland site context is not evidence of identical soil aliquots or
  a second causal experiment in the graph.
- Shi2015 and the current OLS response are registered separately through the configured
  literature workflow; publication status must be read from actual receipts, not assumed
  shared.
- The OLS search is bounded. This supported example does not complete all mechanistic
  coverage for the material.
- Primary source text, figures and acquisition limitations are reused from the earlier
  inspected evidence with their original access times and hashes; upstream publication
  notes were not freshly re-reviewed. The full committed baseline quality gate is
  still running at draft preparation.
links:
- https://doi.org/10.1038/s41396-019-0582-x
- https://doi.org/10.1128/mBio.00746-15
```
