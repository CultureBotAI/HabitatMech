# Plant litter: material hierarchy and measured enzyme/leaching endpoints

- Review: 20261210T153820Z-plant-litter-parent-and-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T14:29:07Z
- Finished UTC: 2026-12-10T15:38:20Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed findings concern a material-versus-biome parent and overextended causal claims in selected cited experiments. A private two-graph, eight-edge revision validates; maintained science remains unchanged and unassessed citations remain explicitly unresolved.

## Scope And Provenance

Whole generated record and maintained graph read; native GOLD hierarchy and ontology contributions traced; selected original primary studies assessed for the challenged claims and prospective replacement.

Selection: Existing plant-litter graph in the frozen soil-priority worklist.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75cc9eeba893ea0d365548fff90c1d3e9d372555.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000628 | data/habitats/terrestrial/plant_litter.yaml | generated | plant litter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record validation | passed | True | ENVO:01000628 | One file scanned with zero errors; this does not validate the disputed science. |
| Private replacement overlay checks | passed | True | ENVO:01000628 | The private overlay passes schema and native graph/owner validation with two graphs and eight edges. |
| Final full quality gates | unavailable | True | ENVO:01000628 | The earlier full run is active; no terminal result or retained-base publication is claimed. |

## Scientific And Domain Assessments

### Fallen plant material and source-qualified observations

identity: supported. Targets: ENVO:01000628.

The canonical plant-litter identity is supported. Source associations, parameter bands and mixed assertion units remain distinct from evidence of a causal process.

### Material versus containing biome

grounding: concern. Targets: ENVO:01000628.

One GOLD parent contribution violates the strictly-broader rule; the two ontology parents remain valid independent contributions.

### Observation, substrate assay and causal mediator

graph: concern. Targets: ENVO:01000628.

The inspected papers support bounded enzyme detection/activity and litter-leaching endpoints. They do not establish several mediator chains currently asserted by the graph.

### Remaining succession, lignin and nutrient-transfer evidence

completeness: unknown. Targets: ENVO:01000628.

Those source claims remain to be assessed and are not marked complete or false by the proposed narrower graph.

## Findings

### F1: Plant-litter material inherits a terrestrial biome as a broader kind

major / open / confirmed; issue key: plant-litter-material-biome-parent.

Exclude only the guarded GOLD.e797d3ba16 source-path contribution of ENVO:00000446. Preserve independent organic-material and anatomical-entity parents, identity, category, decisions, source units and the separate Litterfall provenance.

### F2: The graph joins measured assays and inferred ecological mechanisms into an unsupported chain

major / open / confirmed; issue key: plant-litter-assay-observation-causal-overreach.

Narrow the inspected Schneider, Schroeter and Romani edges to actual substrates, compartments, observations and experimental factors. Metaproteomic detection, potential enzyme assays and community associations do not by themselves demonstrate polymer-to-DOM-to-growth-to-mineralization mediation. Preserve the distinction between a source-scope correction and declaring the underlying biology false.

## Recommended Actions And Acceptance Checks

### R1

Exclude the exact context-only parent and revise the maintained overlay to inspected experimental scope, recording retained and retired IDs.

- Preserve EXACT/REVIEWED status, TERRESTRIAL category, source counts/units, taxa, qualitative bands and independent parents.
- Keep metaproteomic detection separate from whole-extract assay activity and causal producer attribution; preserve leaching blanks and assay conditions.
- Do not upload the licensed Romani PDF while its explicit automatic-review rejection remains unresolved.
- Append native history, force and inspect canary, verify complete generated diff and corpus reproduction, and pass required evidence/ontology/site/full quality checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/plant_litter.yaml; Whole 629-line generated record and 252-line maintained overlay | supports | The EXACT/REVIEWED TERRESTRIAL record has a 15-edge cross-study mechanism, three parents, 44 taxon associations and ten source-derived qualitative parameter bands. BACDIVE 625 STRAIN, GOLD 55 ORGANISM and MADIN 19 TAXON assertions have distinct units. The zero-count Litterfall source has no emitted count. The extracellular enzyme pool has no exact protein example. |
| E2 | data/raw/gold_ecosystem_paths.tsv; GOLD.e797d3ba16, Environmental &gt; Terrestrial &gt; Plant litter, nodes 4539/4540/4541; native contribution trace | supports | The source path resolves to plant-litter material while its parent resolves to terrestrial biome ENVO:00000446. The separate Litterfall contribution resolves to the same owner and adds no self-parent. The supplemental 812 BioSamples and 645 triad-annotated samples across eight studies are distinct counts; broad biome, local litter layer and plant-litter medium have different roles. |
| E3 | data/raw/ontology_terms.tsv; ENVO:01000628, ENVO:00000446, ENVO:01000155, UBERON:0001062; subclass table | supports | Plant litter denotes dead fallen plant material. A terrestrial biome is environmental context, not its strictly broader kind. Organic material and anatomical entity are independent ontology superclass contributions and remain intact. |
| E4 | https://doi.org/10.1038/ismej.2012.11; Schneider et al. 2012 original JATS, Methods, Results and Discussion | supports | Beech litter from four Austrian sites was studied with metaproteomics, PLFAs, chemistry and potential hydrolase assays. Fungal extracellular hydrolases were detected. Filtered extracts showed activity on supplied carboxymethyl cellulose and xylan at 40 C. The study does not isolate DOM-supported bacterial growth or succession-caused CO2 mineralization. |
| E5 | https://doi.org/10.1038/s41598-022-11485-1; Schroeter et al. 2022 original JATS, Methods, Results, metaproteomics and Discussion | supports | Water leaching of recently fallen litter mixed with sand has sand-only blanks and repeated DOC measurements. Molecular formula and pathway assignments, bacterial amplicons and metaproteomic observations do not isolate cellulose depolymerization as the cause of DOM release or establish a CO2-mineralization-to-nutrient-release step. |
| E6 | https://doi.org/10.1890/0012-9658(2006)87[2559:IOBAFO]2.0.CO;2; Romani et al. 2006 original licensed PDF; Methods, Results, Discussion, Figure 1/Table 1 and Figure 2 | supports | Autoclaved reed leaves in artificial lake water receive bacteria, a five-strain fungal mixture or both. Biomass proxies and artificial-substrate enzyme activities differ among treatments. MUF-cellobioside and L-DOPA assays do not directly quantify cellulose or lignin polymer depolymerization; transfer of fungal breakdown products is interpreted rather than experimentally isolated. Upper standing-plant leaves are not direct evidence of fallen terrestrial litter. |

## Limits And Additional Notes

- Partial same-agent assessment; no maintained science was changed and no complete habitat mechanism coverage is claimed.
- The narrower replacement intentionally retires unsupported or unassessed general links; this does not prove every retired biological relation false.
- No exact taxon, protein or iModulon assignment is warranted for the multispecies enzyme pool; transcriptomic adapter lookup is not applicable to the scoped examples.
- Schneider original JATS was reused from a verified managed local object; Schroeter original JATS is registered locally with Drive publication pending.
- Automatic approval review rejected shared-library upload of the licensed Romani PDF for lack of specific redistribution authorization. It remains private local evidence, with no shared-copy claim.
- Required final quality checks and review-base publication remain unfinished.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T153820Z-plant-litter-parent-and-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Plant litter: material hierarchy and measured enzyme/leaching endpoints'
started_at: '2026-12-10T14:29:07Z'
finished_at: '2026-12-10T15:38:20Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate scientific assessment by the curation agent; no independent
    endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two confirmed findings concern a material-versus-biome parent and overextended
  causal claims in selected cited experiments. A private two-graph, eight-edge revision
  validates; maintained science remains unchanged and unassessed citations remain
  explicitly unresolved.
source:
  git_revision: 75cc9eeba893ea0d365548fff90c1d3e9d372555
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/plant_litter.yaml
    sha256: b7ff4c1b6399db3c8b7672a4deb1050af6a02683aa4a05763303d28b27496d6f
    role: context
  - path: curation/decisions.tsv
    sha256: d63a8439c9997c2d8352c1e663d4a05191d404d0dfeff5119aa580e0364c9dd3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 76f26607ce13afa5f71e0c4f9ca6db7fe6a89a251754fdf660ec4081d99a4f87
    role: context
  - path: curation/term_requests.tsv
    sha256: 4625b92e89c041c0f467e328567f7bcc53f4637b5938ee796abcec362da01cae
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/plant_litter.yaml
    sha256: 4d1e5b7b6d79bfb3607361476c0a6195ced89507176f05ec61c7aadabd825e8c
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:01000628
  path: data/habitats/terrestrial/plant_litter.yaml
  label: plant litter
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.e797d3ba16 context-only biome parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plant_litter.yaml
    role: Maintained mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator and source harmonization
scope:
  description: Whole generated record and maintained graph read; native GOLD hierarchy
    and ontology contributions traced; selected original primary studies assessed
    for the challenged claims and prospective replacement.
  selection: Existing plant-litter graph in the frozen soil-priority worklist.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000628
  exclusions:
  - target: Independent biological verification of all 44 source taxon associations
      and qualitative bands
    reason: Source units, ranks, candidate pools and values were read and are preserved;
      they are not experimental mechanism assignments.
  - target: Full source assessment of the remaining Osono, Voriskova, Tlaskal and
      Purahong references
    reason: The present confirmed findings use three inspected original studies. No
      claim is made that every paper or every retired edge was scientifically disproved.
checks:
- check_id: C1
  name: Current strict record validation
  command: just validate-strict data/habitats/terrestrial/plant_litter.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000628
  summary: One file scanned with zero errors; this does not validate the disputed
    science.
- check_id: C2
  name: Private replacement overlay checks
  command: just validate-causal .temp/soil-causal-20261210/plant-litter-next-drafts/plant_litter.yaml;
    just validate-causal-all --root .temp/soil-causal-20261210/plant-litter-next-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000628
  summary: The private overlay passes schema and native graph/owner validation with
    two graphs and eight edges.
- check_id: C3
  name: Final full quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000628
  summary: The earlier full run is active; no terminal result or retained-base publication
    is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/plant_litter.yaml
  locator: Whole 629-line generated record and 252-line maintained overlay
  summary: The EXACT/REVIEWED TERRESTRIAL record has a 15-edge cross-study mechanism,
    three parents, 44 taxon associations and ten source-derived qualitative parameter
    bands. BACDIVE 625 STRAIN, GOLD 55 ORGANISM and MADIN 19 TAXON assertions have
    distinct units. The zero-count Litterfall source has no emitted count. The extracellular
    enzyme pool has no exact protein example.
  accessed_at: '2026-12-10T15:38:20Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD.e797d3ba16, Environmental > Terrestrial > Plant litter, nodes 4539/4540/4541;
    native contribution trace
  summary: The source path resolves to plant-litter material while its parent resolves
    to terrestrial biome ENVO:00000446. The separate Litterfall contribution resolves
    to the same owner and adds no self-parent. The supplemental 812 BioSamples and
    645 triad-annotated samples across eight studies are distinct counts; broad biome,
    local litter layer and plant-litter medium have different roles.
  accessed_at: '2026-12-10T15:38:20Z'
  support: supports
  snapshot_sha256: ef990476a3bb24884effeae218f6692df8358167a87c9b76ac09511d15eb797c
- evidence_id: E3
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:01000628, ENVO:00000446, ENVO:01000155, UBERON:0001062; subclass table
  summary: Plant litter denotes dead fallen plant material. A terrestrial biome is
    environmental context, not its strictly broader kind. Organic material and anatomical
    entity are independent ontology superclass contributions and remain intact.
  accessed_at: '2026-12-10T15:38:20Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.11
  locator: Schneider et al. 2012 original JATS, Methods, Results and Discussion
  summary: Beech litter from four Austrian sites was studied with metaproteomics,
    PLFAs, chemistry and potential hydrolase assays. Fungal extracellular hydrolases
    were detected. Filtered extracts showed activity on supplied carboxymethyl cellulose
    and xylan at 40 C. The study does not isolate DOM-supported bacterial growth or
    succession-caused CO2 mineralization.
  accessed_at: '2026-12-10T15:38:20Z'
  support: supports
  snapshot_sha256: 7e301c79af6b3116dcf8a0e0dd19270880c3961f0834de6b615e5e746a452f17
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-022-11485-1
  locator: Schroeter et al. 2022 original JATS, Methods, Results, metaproteomics and
    Discussion
  summary: Water leaching of recently fallen litter mixed with sand has sand-only
    blanks and repeated DOC measurements. Molecular formula and pathway assignments,
    bacterial amplicons and metaproteomic observations do not isolate cellulose depolymerization
    as the cause of DOM release or establish a CO2-mineralization-to-nutrient-release
    step.
  accessed_at: '2026-12-10T15:38:20Z'
  support: supports
  snapshot_sha256: 8301fd8a266730442ba40a91c46d6676e52bdf956d81a4c649d3420e3a32bdd6
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1890/0012-9658(2006)87[2559:IOBAFO]2.0.CO;2
  locator: Romani et al. 2006 original licensed PDF; Methods, Results, Discussion,
    Figure 1/Table 1 and Figure 2
  summary: Autoclaved reed leaves in artificial lake water receive bacteria, a five-strain
    fungal mixture or both. Biomass proxies and artificial-substrate enzyme activities
    differ among treatments. MUF-cellobioside and L-DOPA assays do not directly quantify
    cellulose or lignin polymer depolymerization; transfer of fungal breakdown products
    is interpreted rather than experimentally isolated. Upper standing-plant leaves
    are not direct evidence of fallen terrestrial litter.
  accessed_at: '2026-12-10T15:38:20Z'
  support: supports
  snapshot_sha256: c0627567465bcc4a394809318678760329d5cc563474b39b81180ef56fb03b08
assessments:
- assessment_id: A1
  area: identity
  topic: Fallen plant material and source-qualified observations
  outcome: supported
  target_ids:
  - ENVO:01000628
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The canonical plant-litter identity is supported. Source associations,
    parameter bands and mixed assertion units remain distinct from evidence of a causal
    process.
- assessment_id: A2
  area: grounding
  topic: Material versus containing biome
  outcome: concern
  target_ids:
  - ENVO:01000628
  evidence_ids:
  - E1
  - E2
  - E3
  summary: One GOLD parent contribution violates the strictly-broader rule; the two
    ontology parents remain valid independent contributions.
- assessment_id: A3
  area: graph
  topic: Observation, substrate assay and causal mediator
  outcome: concern
  target_ids:
  - ENVO:01000628
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  summary: The inspected papers support bounded enzyme detection/activity and litter-leaching
    endpoints. They do not establish several mediator chains currently asserted by
    the graph.
- assessment_id: A4
  area: completeness
  topic: Remaining succession, lignin and nutrient-transfer evidence
  outcome: unknown
  target_ids:
  - ENVO:01000628
  evidence_ids:
  - E1
  summary: Those source claims remain to be assessed and are not marked complete or
    false by the proposed narrower graph.
findings:
- finding_id: F1
  issue_key: plant-litter-material-biome-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Plant-litter material inherits a terrestrial biome as a broader kind
  description: Exclude only the guarded GOLD.e797d3ba16 source-path contribution of
    ENVO:00000446. Preserve independent organic-material and anatomical-entity parents,
    identity, category, decisions, source units and the separate Litterfall provenance.
  target_ids:
  - ENVO:01000628
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.e797d3ba16 context-only biome parent contribution
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator and source harmonization
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2397
- finding_id: F2
  issue_key: plant-litter-assay-observation-causal-overreach
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: The graph joins measured assays and inferred ecological mechanisms into an
    unsupported chain
  description: Narrow the inspected Schneider, Schroeter and Romani edges to actual
    substrates, compartments, observations and experimental factors. Metaproteomic
    detection, potential enzyme assays and community associations do not by themselves
    demonstrate polymer-to-DOM-to-growth-to-mineralization mediation. Preserve the
    distinction between a source-scope correction and declaring the underlying biology
    false.
  target_ids:
  - ENVO:01000628
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plant_litter.yaml
    role: Maintained mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2397
actions:
- action_id: R1
  description: Exclude the exact context-only parent and revise the maintained overlay
    to inspected experimental scope, recording retained and retired IDs.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:01000628
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.e797d3ba16 context-only biome parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plant_litter.yaml
    role: Maintained mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator and source harmonization
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Preserve EXACT/REVIEWED status, TERRESTRIAL category, source counts/units, taxa,
    qualitative bands and independent parents.
  - Keep metaproteomic detection separate from whole-extract assay activity and causal
    producer attribution; preserve leaching blanks and assay conditions.
  - Do not upload the licensed Romani PDF while its explicit automatic-review rejection
    remains unresolved.
  - Append native history, force and inspect canary, verify complete generated diff
    and corpus reproduction, and pass required evidence/ontology/site/full quality
    checks.
limitations:
- Partial same-agent assessment; no maintained science was changed and no complete
  habitat mechanism coverage is claimed.
- The narrower replacement intentionally retires unsupported or unassessed general
  links; this does not prove every retired biological relation false.
- No exact taxon, protein or iModulon assignment is warranted for the multispecies
  enzyme pool; transcriptomic adapter lookup is not applicable to the scoped examples.
- Schneider original JATS was reused from a verified managed local object; Schroeter
  original JATS is registered locally with Drive publication pending.
- Automatic approval review rejected shared-library upload of the licensed Romani
  PDF for lack of specific redistribution authorization. It remains private local
  evidence, with no shared-copy claim.
- Required final quality checks and review-base publication remain unfinished.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2397
```
