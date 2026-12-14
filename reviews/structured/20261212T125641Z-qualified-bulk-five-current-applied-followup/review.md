# Qualified bulk soils: current material identities and unchanged experimental graphs

- Review: 20261212T125641Z-qualified-bulk-five-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T12:52:12.740301Z
- Finished UTC: 2026-12-12T12:56:41.116199Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Five source-qualified bulk-soil records retain eleven experimental/context edges under explicit native definitions and restored strictly broader soil-material parents. No new confirmed scientific defect is identified in this scope. Full QC, native persistence and exhaustive mechanism coverage remain incomplete.

## Scope And Provenance

Whole current target records, every graph component, changed identity and source fields, native parent routes, and all affected targets of findings disposed here.

Selection: Metadata/identity changes since saved graph reviews; exact graph equality independently established.
Coverage: full; 5 reviewed / 5 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.041f853bab | data/habitats/terrestrial/bulk_soil__e5568696.yaml | generated | agricultural bulk soil |
| habitatmech:GOLD.452b64e218 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml | generated | temperate forest bulk soil |
| habitatmech:GOLD.bcf29a5536 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml | generated | forest bulk soil |
| habitatmech:GOLD.a964ef903a | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml | generated | boreal forest bulk soil |
| habitatmech:GOLD.e2ed60169c | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml | generated | tropical forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict current records | passed | True | habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c | Observed session 44670 exit 0: six files and zero errors. Log SHA256 857c1c1f5f662916ad5929ad6e21294067ae08cc9d9c543d53bc5c5ddc96639a. |
| Current overlay schemas | passed | True | habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c | All six native linkml-validate commands exited 0; exact commands and log hashes are in .temp/soil-causal-20261210/identity-six-current-overlay-checks.json with SHA256 4caf1660c8227f4d623ffd55ab56e7e2a94ab1f5493a153e98f16bbcde61a5d6. |
| Native projection and historical graph equality | passed | True | habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c | Observed session 79780 exit 0. Six native validated projections match maintained bytes; all six graphs equal their earlier reviewed graphs. Log SHA256 4413eed1b9e3ec511062ceb843b596aa74f9efc960ae13ae91cac6d26eea76e2. |
| Complete current quality gate | unavailable | True | habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c | Session 32292 remains live at frozen HEAD 98f7b6; no completed full-QC result or enrichment credit is claimed. |

## Scientific And Domain Assessments

### Native source-qualified material identities

identity: supported. Targets: habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c.

Each full GOLD path distinguishes its bulk-soil compartment and setting. The native definitions supply bulk soil ENVO:00005802 with ADD and maintain qualified labels; broader displaced Bulk soil leaf labels are excluded as exact synonyms. Agricultural land bulk soil and taiga bulk soil retain appropriate setting qualification. ITEM decisions explain REVIEWED/UNGROUNDED status; graph presence alone does not cause that status.

### Restored material parents do not restore ecosystem superclasses

grounding: supported. Targets: habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c.

Five hashed retirements preserve earlier exclusion rows while allowing the now-material source parents. Agricultural soil and forest soil have matching ontology labels and material definitions. The native temperate, boreal and tropical forest-soil definitions are also soil materials. These are strictly broader than the corresponding bulk fractions; the old area/biome/ecosystem classes remain absent.

### Organism counts remain distinct from BioSamples and context triads

provenance: supported. Targets: habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c.

The same GOLD nodes preserve 96, 127, 33, 26 and 20 ORGANISM assertions in target order. Later BioSample totals and broad/local/medium triads are not substituted for those units or made habitat identity. Exact native environment-parameter selection returns no applicable rows for these keys; no parameter or characteristic-taxon claim is introduced.

### New definition citation pairs and contextual limits

evidence: supported. Targets: habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c.

All five PMID/DOI pairs match primary publication/index records. Bakker and Duan explicitly discuss bulk soil; Goss-Souza distinguishes bulk and rhizosphere along forest conversion. Gaimaro and Villani support boreal and tropical forest-soil contexts only; their notes correctly leave the bulk qualification to GOLD. Metadata/abstract checks do not certify new mechanistic edges from those studies.

### Agricultural bulk soil: parallel ammonium and DNA-marker responses

graph: supported. Targets: habitatmech:GOLD.041f853bab.

All three edges remain within the long-term N versus zero-N comparison with P/K matched and no manure. Four blocks are field replication; pooled within-plot positions are not added replicates. Bulk soil is author-defined below sugar beet with no asserted root distance. Table 4 supports higher ammonium and Figure 3 lower nirK/16S DNA ratio, without ammonia-to-nirK mediation, denitrification flux, expression or a calibration-organism taxon claim.

### Generic and temperate bulk soil: one field-gap experiment

graph: supported. Targets: habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536.

Each two-edge graph retains the combined felling/debris-removal intervention, three large-gap replicates, boundary/beyond-gap stations and August biomass-C endpoint. Root-adjacent soil is explicitly separated. No mineral-horizon restriction is imposed. The generic and temperate applications are the same study, not independent replication; the maintained graph does not infer a nutrient or enzyme mediator.

### Boreal root-excluding mesh bags

graph: supported. Targets: habitatmech:GOLD.a964ef903a.

The two edges concern prepared organic-horizon material retained in 50 versus 1 micrometre mesh bags. Both exclude roots; neither represents an undisturbed naturally root-free patch. The complete mesh/access comparison increases third-harvest total N loss, without claiming significant organic-matter loss or identifying mineralization, leaching or fungal export. Per-harvest allocation uncertainty remains explicit.

### Tropical warming and operational respiration partition

graph: supported. Targets: habitatmech:GOLD.e2ed60169c.

The two edges preserve five paired plots, profile warming, root-exclusion/ingrowth disturbance controls and the calculated soil-derived component. Cores and dates are nested measurements. Fresh litter and existing soil organic matter contribute; this is not a direct stock-loss measurement or mediator test. The graph accurately states experimentally separated scope.

### Bounded review and pending gates

completeness: unknown. Targets: habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c.

No new confirmed defect is identified in the assessed representations. Full current QC, native review persistence, exhaustive mechanisms and exact protein coverage remain incomplete. Prior source figures and supplements were not all freshly reassessed.

## Findings

### F1: Agricultural bulk soil inherits ecosystem context as a strict material superclass

major / resolved / confirmed; issue key: gold-041f853bab-agricultural-ecosystem-context-parent.

The prior ecosystem parent remains absent. The current added agricultural-soil parent is a strictly broader material class, enabled by the exact retirement row after source reconciliation.

Disposition: The prior ecosystem parent remains absent. The current added agricultural-soil parent is a strictly broader material class, enabled by the exact retirement row after source reconciliation. This scoped current observation retains every affected predecessor target and does not close an external issue.

### F2: Four forest bulk-soil records inherit context-only forest parents

major / resolved / confirmed; issue key: habitatmech.forest-bulk-soil-context-parent-as-subclass.

All four forest targets retain bulk soil and now have strictly broader forest-soil material parents. Exact retirement rows preserve old exclusions; no area, ecosystem or biome parent has been reinstated.

Disposition: All four forest targets retain bulk soil and now have strictly broader forest-soil material parents. Exact retirement rows preserve old exclusions; no area, ecosystem or biome parent has been reinstated. This scoped current observation retains every affected predecessor target and does not close an external issue.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: habitatmech:GOLD.041f853bab, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.e2ed60169c. Retain each source-qualified bulk-soil identity. Generic forest bulk soil is broader than its climate-qualified examples, and overlapping source context or reuse of one experiment does not establish exact synonymy or authorize merging their source attestations.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/agricultural-bulk-current-bridge-98f7b6.json; Whole current record, native rows, validated private projection and exact historical comparison | supports | Current document matches native generation in the 3218-owner corpus, current graph equals its historical reviewed graph, and all other changed fields are enumerated. |
| E2 | .temp/soil-causal-20261210/temperate-forest-bulk-current-bridge-98f7b6.json; Whole current record, native rows, validated private projection and exact historical comparison | supports | Current document matches native generation in the 3218-owner corpus, current graph equals its historical reviewed graph, and all other changed fields are enumerated. |
| E3 | .temp/soil-causal-20261210/forest-bulk-current-bridge-98f7b6.json; Whole current record, native rows, validated private projection and exact historical comparison | supports | Current document matches native generation in the 3218-owner corpus, current graph equals its historical reviewed graph, and all other changed fields are enumerated. |
| E4 | .temp/soil-causal-20261210/boreal-forest-bulk-current-bridge-98f7b6.json; Whole current record, native rows, validated private projection and exact historical comparison | supports | Current document matches native generation in the 3218-owner corpus, current graph equals its historical reviewed graph, and all other changed fields are enumerated. |
| E5 | .temp/soil-causal-20261210/tropical-forest-bulk-current-bridge-98f7b6.json; Whole current record, native rows, validated private projection and exact historical comparison | supports | Current document matches native generation in the 3218-owner corpus, current graph equals its historical reviewed graph, and all other changed fields are enumerated. |
| E6 | .temp/soil-causal-20261210/identity-six-current-source-reading-98f7b6.json; Fresh Methods/context reading, primary metadata checks, parent rows and source-object continuity | supports | Records the exact scope read now and reused earlier. Local originals match their retained library objects; no new publication or cloud-status verification is implied. |
| E7 | reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml; Human scientific assessment, structured findings and retained original-source locators | supports | Earlier endpoint support and visual checks are reused for unchanged graph claims, with current habitat fit independently reassessed. |
| E8 | reviews/structured/20261210T172409Z-boreal-tropical-bulk-applied-graphs/review.yaml; Human scientific assessment, structured findings and retained original-source locators | supports | Earlier endpoint support and visual checks are reused for unchanged graph claims, with current habitat fit independently reassessed. |
| E9 | reviews/structured/20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent/review.yaml; Human scientific assessment, structured findings and retained original-source locators | supports | Earlier endpoint support and visual checks are reused for unchanged graph claims, with current habitat fit independently reassessed. |
| E10 | https://doi.org/10.3390/genes11040456; Retained original JATS section 2.1 freshly read; Table 4, Figure 3 and supplementary assay details from prior saved assessment | supports | Cardinale explicitly separates below-beet bulk soil from root-adhering rhizosphere soil in an agricultural fertilizer trial. The graph retains parallel ammonium and normalized nirK DNA responses. |
| E11 | https://doi.org/10.5424/fs/2025341-20913; Retained original PDF Methods pages 3-5 freshly read; Results page 9 and Figure 7a from prior assessment | supports | Fei separates remaining bulk soil from soil within two millimetres of fine roots in a warm-temperate plantation. The same August large-gap comparison is applied to generic and temperate owners. |
| E12 | https://doi.org/10.1038/s41467-019-11993-1; Retained original Methods freshly read; Figure 2b and Reporting Summary from prior assessment | supports | Adamczyk uses prepared boreal organic-horizon soil with both selected meshes excluding roots. Greater third-harvest total nitrogen loss is not assigned to a particular export route. |
| E13 | https://doi.org/10.1038/s41586-020-2566-4; Retained manuscript Site and experiment, gas-exchange partitioning and selected Results freshly read; original figure, published table and correction from prior assessment | supports | Nottingham estimates a free-living soil-derived respiration component using root-exclusion/ingrowth ratios multiplied by collar efflux at a tropical forest site. |

## Limits And Additional Notes

- Same-agent partial follow-up. Source compatibility was freshly checked; unchanged endpoint support relies in part on the explicitly cited prior scientific reviews. This is not independent peer review.
- Fresh reading is limited to the Methods/context sections and primary metadata/abstracts recorded in the source-reading receipt. Endpoint visuals, supplements, original reporting summary and published correction were not all re-opened in this follow-up.
- The primary context-source identifier pairs were checked on PubMed, PMC, USDA ARS or the publisher. No new causal edges are inferred from title/abstract, community association or structural-equation-model wording.
- Four retained graph-source originals have pending publication receipts, including the deferred Nottingham manuscript. Metzler remains a private licensed Wiley original. No transfer, retry, blanket sharing or fresh cloud-status claim occurred.
- Earlier external issue states are not freshly checked or changed. The finding dispositions concern exact local scientific representations only.
- The validated private draft is not a saved native review and earns no completed-enrichment credit. Full QC remains unfinished; the mandatory three-review-before-any-commit and exact eighteen-owner application order remain unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T125641Z-qualified-bulk-five-current-applied-followup
kind: category
repository: CultureBotAI/HabitatMech
title: 'Qualified bulk soils: current material identities and unchanged experimental
  graphs'
started_at: '2026-12-12T12:52:12.740301Z'
finished_at: '2026-12-12T12:56:41.116199Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent current-record assessment with fresh native identity
    and sample-context checks; prior endpoint and figure assessments explicitly reused.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: Five source-qualified bulk-soil records retain eleven experimental/context
  edges under explicit native definitions and restored strictly broader soil-material
  parents. No new confirmed scientific defect is identified in this scope. Full QC,
  native persistence and exhaustive mechanism coverage remain incomplete.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    sha256: 9c389e017f0f3a8edee9e052273abb0bc5b71c8e48de1b67b18654afd56ad892
    role: context
  - path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    sha256: 2eec55c674aa9dc2a86420b02d9f860cb0e9f03bd84fb289e592b686a317c958
    role: context
  - path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    sha256: 2480f146eada37c97a1a4442b20caa05ffcb4efa6e76c96f876848346a30c7f6
    role: context
  - path: curation/causal_graphs/bulk_soil__e5568696.yaml
    sha256: dd4d0d88b51162e1b3069c0c5d8259a3ee2c0e2043089ab9884b1051f18544d4
    role: context
  - path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    sha256: 38c9f56e8eacaa8c5bb584ea1ffa77414a664771690bee3a583e4631c6fe4c91
    role: context
  - path: curation/causal_graphs/tropical_soil.yaml
    sha256: a5bd81902bc785c2a8c560a1ed9514e86623daaaece0fe82a1e7e2105c19896a
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    sha256: 9a572d987c27d5f1fed27fb4ceadfe50540377a88518d87805c5fbd21d87c9ca
    role: target
  - path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
    sha256: 006b23dbaef7dd9faf63e4ced37024dfdbbba487f433c7bac5c6100b8e0ffd49
    role: target
  - path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
    sha256: 9c80318144a322b63d3216968cbb21ca6b42e73bb3e59b825fc7a3ef77f92164
    role: target
  - path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
    sha256: 5e1fee4b836ba95340da90d41cdb170377e806e9e81aab97820f3694a841b182
    role: target
  - path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
    sha256: 3342b9c5813f4892a6c87e672d2ac8e7fe85e0aa4bae29293a921738aefcc082
    role: target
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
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
  - path: reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
    sha256: aaba6271862a5d66fb593b04db78539b4ecde3e61636a8949ad166a7bbbc1d9d
    role: context
  - path: reviews/structured/20261210T172409Z-boreal-tropical-bulk-applied-graphs/review.yaml
    sha256: 8a447fe50219c36720b0457584e2f98257726aa7e17b24c79a61e74356b4d6b4
    role: context
  - path: reviews/structured/20261210T194834Z-agricultural-bulk-soil-causal-audit/review.yaml
    sha256: aeab4a6bebe5f44e54b17b0074b47b9b893e08b559b4b9878a0aa085e184c3d6
    role: context
  - path: reviews/structured/20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent/review.yaml
    sha256: 6961169432b50196cbd092c4e307682ddb423e7a8243e94ac6ccbc217a58330b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.041f853bab
  path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  label: agricultural bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, graph, source or routing input
- target_id: habitatmech:GOLD.452b64e218
  path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  label: temperate forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, graph, source or routing input
- target_id: habitatmech:GOLD.bcf29a5536
  path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  label: forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, graph, source or routing input
- target_id: habitatmech:GOLD.a964ef903a
  path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  label: boreal forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, graph, source or routing input
- target_id: habitatmech:GOLD.e2ed60169c
  path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  label: tropical forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, graph, source or routing input
scope:
  description: Whole current target records, every graph component, changed identity
    and source fields, native parent routes, and all affected targets of findings
    disposed here.
  selection: Metadata/identity changes since saved graph reviews; exact graph equality
    independently established.
  coverage: full
  population_size: 5
  reviewed_target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  exclusions:
  - target: Exhaustive mechanism literature, exact protein coverage and raw-data reanalysis
    reason: This is a bounded current-record scientific follow-up, not exhaustive
      biological coverage.
checks:
- check_id: C1
  name: Strict current records
  command: just validate-strict [six exact identity-follow-up targets]
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  summary: 'Observed session 44670 exit 0: six files and zero errors. Log SHA256 857c1c1f5f662916ad5929ad6e21294067ae08cc9d9c543d53bc5c5ddc96639a.'
- check_id: C2
  name: Current overlay schemas
  command: uv run python .temp/soil-causal-20261210/validate_identity_six_overlays_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  summary: All six native linkml-validate commands exited 0; exact commands and log
    hashes are in .temp/soil-causal-20261210/identity-six-current-overlay-checks.json
    with SHA256 4caf1660c8227f4d623ffd55ab56e7e2a94ab1f5493a153e98f16bbcde61a5d6.
- check_id: C3
  name: Native projection and historical graph equality
  command: uv run python .temp/soil-causal-20261210/bridge_identity_six_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  summary: Observed session 79780 exit 0. Six native validated projections match maintained
    bytes; all six graphs equal their earlier reviewed graphs. Log SHA256 4413eed1b9e3ec511062ceb843b596aa74f9efc960ae13ae91cac6d26eea76e2.
- check_id: C4
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  summary: Session 32292 remains live at frozen HEAD 98f7b6; no completed full-QC
    result or enrichment credit is claimed.
evidence:
- evidence_id: E1
  kind: validation
  reference: .temp/soil-causal-20261210/agricultural-bulk-current-bridge-98f7b6.json
  locator: Whole current record, native rows, validated private projection and exact
    historical comparison
  summary: Current document matches native generation in the 3218-owner corpus, current
    graph equals its historical reviewed graph, and all other changed fields are enumerated.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 05b7d7b7e70ca76cb722a1d7307c87864b9e0a5026cb2bc4c179470f53b51d97
- evidence_id: E2
  kind: validation
  reference: .temp/soil-causal-20261210/temperate-forest-bulk-current-bridge-98f7b6.json
  locator: Whole current record, native rows, validated private projection and exact
    historical comparison
  summary: Current document matches native generation in the 3218-owner corpus, current
    graph equals its historical reviewed graph, and all other changed fields are enumerated.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 0b503e2db0e1c3497516ffb0f1ebbd1233a8b61fe19ff2e759b30d841df78c89
- evidence_id: E3
  kind: validation
  reference: .temp/soil-causal-20261210/forest-bulk-current-bridge-98f7b6.json
  locator: Whole current record, native rows, validated private projection and exact
    historical comparison
  summary: Current document matches native generation in the 3218-owner corpus, current
    graph equals its historical reviewed graph, and all other changed fields are enumerated.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 05b90d76ed026758c714d23684ca6858cfe77371f3dd06710beb379c8a783399
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/boreal-forest-bulk-current-bridge-98f7b6.json
  locator: Whole current record, native rows, validated private projection and exact
    historical comparison
  summary: Current document matches native generation in the 3218-owner corpus, current
    graph equals its historical reviewed graph, and all other changed fields are enumerated.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 80aaa666069c3eea169222a87a6ba35af56a6151183f73515e2cdf3c5b888fdf
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-forest-bulk-current-bridge-98f7b6.json
  locator: Whole current record, native rows, validated private projection and exact
    historical comparison
  summary: Current document matches native generation in the 3218-owner corpus, current
    graph equals its historical reviewed graph, and all other changed fields are enumerated.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: c401c715ace3381e693401e08762e4b083ee74c5f0eab9676e6cf6a1892bd6ab
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/identity-six-current-source-reading-98f7b6.json
  locator: Fresh Methods/context reading, primary metadata checks, parent rows and
    source-object continuity
  summary: Records the exact scope read now and reused earlier. Local originals match
    their retained library objects; no new publication or cloud-status verification
    is implied.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: fcc96d988edefb1a682ae54c39f30c4a9311dc04c93c622ab909be10f64d1ae6
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
  locator: Human scientific assessment, structured findings and retained original-source
    locators
  summary: Earlier endpoint support and visual checks are reused for unchanged graph
    claims, with current habitat fit independently reassessed.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: aaba6271862a5d66fb593b04db78539b4ecde3e61636a8949ad166a7bbbc1d9d
- evidence_id: E8
  kind: prior_review
  reference: reviews/structured/20261210T172409Z-boreal-tropical-bulk-applied-graphs/review.yaml
  locator: Human scientific assessment, structured findings and retained original-source
    locators
  summary: Earlier endpoint support and visual checks are reused for unchanged graph
    claims, with current habitat fit independently reassessed.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 8a447fe50219c36720b0457584e2f98257726aa7e17b24c79a61e74356b4d6b4
- evidence_id: E9
  kind: prior_review
  reference: reviews/structured/20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent/review.yaml
  locator: Human scientific assessment, structured findings and retained original-source
    locators
  summary: Earlier endpoint support and visual checks are reused for unchanged graph
    claims, with current habitat fit independently reassessed.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 6961169432b50196cbd092c4e307682ddb423e7a8243e94ac6ccbc217a58330b
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.3390/genes11040456
  locator: Retained original JATS section 2.1 freshly read; Table 4, Figure 3 and
    supplementary assay details from prior saved assessment
  summary: Cardinale explicitly separates below-beet bulk soil from root-adhering
    rhizosphere soil in an agricultural fertilizer trial. The graph retains parallel
    ammonium and normalized nirK DNA responses.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 1be39246d6a64f76812acf6171c7d8025e4cda351925c0bb6a3e77ac9186c08a
- evidence_id: E11
  kind: primary_source
  reference: https://doi.org/10.5424/fs/2025341-20913
  locator: Retained original PDF Methods pages 3-5 freshly read; Results page 9 and
    Figure 7a from prior assessment
  summary: Fei separates remaining bulk soil from soil within two millimetres of fine
    roots in a warm-temperate plantation. The same August large-gap comparison is
    applied to generic and temperate owners.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: ff4c831ca69129752ba32e8628ceb10f5894ebcb0408544db1529d008afbcc74
- evidence_id: E12
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-11993-1
  locator: Retained original Methods freshly read; Figure 2b and Reporting Summary
    from prior assessment
  summary: Adamczyk uses prepared boreal organic-horizon soil with both selected meshes
    excluding roots. Greater third-harvest total nitrogen loss is not assigned to
    a particular export route.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 1806f6c72d9e7a13f5e9a818b8ce6de1c4146ea5d2831d8166720d8fe3a2f954
- evidence_id: E13
  kind: primary_source
  reference: https://doi.org/10.1038/s41586-020-2566-4
  locator: Retained manuscript Site and experiment, gas-exchange partitioning and
    selected Results freshly read; original figure, published table and correction
    from prior assessment
  summary: Nottingham estimates a free-living soil-derived respiration component using
    root-exclusion/ingrowth ratios multiplied by collar efflux at a tropical forest
    site.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 166b625286b968958e4d0e1b4cf7f99de4cafea04c5540b023e8b40b3465645a
assessments:
- assessment_id: A1
  area: identity
  topic: Native source-qualified material identities
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  summary: Each full GOLD path distinguishes its bulk-soil compartment and setting.
    The native definitions supply bulk soil ENVO:00005802 with ADD and maintain qualified
    labels; broader displaced Bulk soil leaf labels are excluded as exact synonyms.
    Agricultural land bulk soil and taiga bulk soil retain appropriate setting qualification.
    ITEM decisions explain REVIEWED/UNGROUNDED status; graph presence alone does not
    cause that status.
- assessment_id: A2
  area: grounding
  topic: Restored material parents do not restore ecosystem superclasses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  summary: Five hashed retirements preserve earlier exclusion rows while allowing
    the now-material source parents. Agricultural soil and forest soil have matching
    ontology labels and material definitions. The native temperate, boreal and tropical
    forest-soil definitions are also soil materials. These are strictly broader than
    the corresponding bulk fractions; the old area/biome/ecosystem classes remain
    absent.
- assessment_id: A3
  area: provenance
  topic: Organism counts remain distinct from BioSamples and context triads
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The same GOLD nodes preserve 96, 127, 33, 26 and 20 ORGANISM assertions
    in target order. Later BioSample totals and broad/local/medium triads are not
    substituted for those units or made habitat identity. Exact native environment-parameter
    selection returns no applicable rows for these keys; no parameter or characteristic-taxon
    claim is introduced.
- assessment_id: A4
  area: evidence
  topic: New definition citation pairs and contextual limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E6
  summary: All five PMID/DOI pairs match primary publication/index records. Bakker
    and Duan explicitly discuss bulk soil; Goss-Souza distinguishes bulk and rhizosphere
    along forest conversion. Gaimaro and Villani support boreal and tropical forest-soil
    contexts only; their notes correctly leave the bulk qualification to GOLD. Metadata/abstract
    checks do not certify new mechanistic edges from those studies.
- assessment_id: A5
  area: graph
  topic: 'Agricultural bulk soil: parallel ammonium and DNA-marker responses'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E10
  - E7
  - E8
  - E9
  summary: All three edges remain within the long-term N versus zero-N comparison
    with P/K matched and no manure. Four blocks are field replication; pooled within-plot
    positions are not added replicates. Bulk soil is author-defined below sugar beet
    with no asserted root distance. Table 4 supports higher ammonium and Figure 3
    lower nirK/16S DNA ratio, without ammonia-to-nirK mediation, denitrification flux,
    expression or a calibration-organism taxon claim.
- assessment_id: A6
  area: graph
  topic: 'Generic and temperate bulk soil: one field-gap experiment'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  evidence_ids:
  - E11
  - E7
  - E8
  - E9
  summary: Each two-edge graph retains the combined felling/debris-removal intervention,
    three large-gap replicates, boundary/beyond-gap stations and August biomass-C
    endpoint. Root-adjacent soil is explicitly separated. No mineral-horizon restriction
    is imposed. The generic and temperate applications are the same study, not independent
    replication; the maintained graph does not infer a nutrient or enzyme mediator.
- assessment_id: A7
  area: graph
  topic: Boreal root-excluding mesh bags
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a964ef903a
  evidence_ids:
  - E12
  - E7
  - E8
  - E9
  summary: The two edges concern prepared organic-horizon material retained in 50
    versus 1 micrometre mesh bags. Both exclude roots; neither represents an undisturbed
    naturally root-free patch. The complete mesh/access comparison increases third-harvest
    total N loss, without claiming significant organic-matter loss or identifying
    mineralization, leaching or fungal export. Per-harvest allocation uncertainty
    remains explicit.
- assessment_id: A8
  area: graph
  topic: Tropical warming and operational respiration partition
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E13
  - E7
  - E8
  - E9
  summary: The two edges preserve five paired plots, profile warming, root-exclusion/ingrowth
    disturbance controls and the calculated soil-derived component. Cores and dates
    are nested measurements. Fresh litter and existing soil organic matter contribute;
    this is not a direct stock-loss measurement or mediator test. The graph accurately
    states experimentally separated scope.
- assessment_id: A9
  area: completeness
  topic: Bounded review and pending gates
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  summary: No new confirmed defect is identified in the assessed representations.
    Full current QC, native review persistence, exhaustive mechanisms and exact protein
    coverage remain incomplete. Prior source figures and supplements were not all
    freshly reassessed.
findings:
- finding_id: F1
  issue_key: gold-041f853bab-agricultural-ecosystem-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Agricultural bulk soil inherits ecosystem context as a strict material superclass
  description: The prior ecosystem parent remains absent. The current added agricultural-soil
    parent is a strictly broader material class, enabled by the exact retirement row
    after source reconciliation.
  target_ids:
  - habitatmech:GOLD.041f853bab
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-specific parent exclusion
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: A contextual ecosystem is incorrectly represented as a strict
    material superclass.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2408
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent
    finding_id: F1
  disposition_reason: The prior ecosystem parent remains absent. The current added
    agricultural-soil parent is a strictly broader material class, enabled by the
    exact retirement row after source reconciliation. This scoped current observation
    retains every affected predecessor target and does not close an external issue.
- finding_id: F2
  issue_key: habitatmech.forest-bulk-soil-context-parent-as-subclass
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  target_ids:
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source-path exclusion of context-only GOLD parent contributions
  title: Four forest bulk-soil records inherit context-only forest parents
  description: All four forest targets retain bulk soil and now have strictly broader
    forest-soil material parents. Exact retirement rows preserve old exclusions; no
    area, ecosystem or biome parent has been reinstated.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T171334Z-forest-bulk-corrections-and-graph-followup
    finding_id: F1
  disposition_reason: All four forest targets retain bulk soil and now have strictly
    broader forest-soil material parents. Exact retirement rows preserve old exclusions;
    no area, ecosystem or biome parent has been reinstated. This scoped current observation
    retains every affected predecessor target and does not close an external issue.
actions: []
limitations:
- Same-agent partial follow-up. Source compatibility was freshly checked; unchanged
  endpoint support relies in part on the explicitly cited prior scientific reviews.
  This is not independent peer review.
- Fresh reading is limited to the Methods/context sections and primary metadata/abstracts
  recorded in the source-reading receipt. Endpoint visuals, supplements, original
  reporting summary and published correction were not all re-opened in this follow-up.
- The primary context-source identifier pairs were checked on PubMed, PMC, USDA ARS
  or the publisher. No new causal edges are inferred from title/abstract, community
  association or structural-equation-model wording.
- Four retained graph-source originals have pending publication receipts, including
  the deferred Nottingham manuscript. Metzler remains a private licensed Wiley original.
  No transfer, retry, blanket sharing or fresh cloud-status claim occurred.
- Earlier external issue states are not freshly checked or changed. The finding dispositions
  concern exact local scientific representations only.
- The validated private draft is not a saved native review and earns no completed-enrichment
  credit. Full QC remains unfinished; the mandatory three-review-before-any-commit
  and exact eighteen-owner application order remain unchanged.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T171334Z-forest-bulk-corrections-and-graph-followup
  relationship: Current applied follow-up; prior endpoint/figure evidence reused with
    explicit fresh-reading limits.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T172409Z-boreal-tropical-bulk-applied-graphs
  relationship: Current applied follow-up; prior endpoint/figure evidence reused with
    explicit fresh-reading limits.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent
  relationship: Current applied follow-up; prior endpoint/figure evidence reused with
    explicit fresh-reading limits.
boundary_decisions:
- action: retain
  target_ids:
  - habitatmech:GOLD.041f853bab
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rationale: Retain each source-qualified bulk-soil identity. Generic forest bulk
    soil is broader than its climate-qualified examples, and overlapping source context
    or reuse of one experiment does not establish exact synonymy or authorize merging
    their source attestations.
```
