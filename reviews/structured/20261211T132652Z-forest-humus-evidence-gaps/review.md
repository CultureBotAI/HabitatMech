# Forest humus: material scope and unresolved causal evidence

- Review: 20261211T132652Z-forest-humus-evidence-gaps
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T13:17:45Z
- Finished UTC: 2026-12-11T13:26:52Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The temperate, tropical and boreal humus material records remain distinct and unchanged. Three explicit graph gaps remain after bounded primary-source checks. New supplementary data prevent assigning south-temperate enzyme candidates to tropical or boreal humus and reveal identity and taxonomy details that require reconciliation before graph curation.

## Scope And Provenance

Whole three forest-humus material records and bounded checks of their cited and newly selected mechanism leads.

Selection: Explicit coherent three-owner cohort in the expanded soil-priority queue, distinct from whole forest soils and the conservative 30-owner batch.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.415be372cd | data/habitats/terrestrial/humus.yaml | generated | temperate forest humus |
| habitatmech:GOLD.e2eda4df10 | data/habitats/terrestrial/humus__06910d6f.yaml | generated | tropical forest humus |
| habitatmech:GOLD.68f93ab25d | data/habitats/terrestrial/humus__4ab1afcf.yaml | generated | boreal forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Existing record strict schema | passed | True | habitatmech:GOLD.415be372cd | Observed session 14506 exit 0 for all three commands; log SHA256 106f4cb6de0a69044ca5628d95ecbb9d54dac27484c63d19cd1823a09bf70e95 |
| Existing record strict schema | passed | True | habitatmech:GOLD.e2eda4df10 | Observed session 14506 exit 0 for all three commands; log SHA256 959978225eeb435cadeae8b3617eac31e99f44a8b15980da65123c9706a413f4 |
| Existing record strict schema | passed | True | habitatmech:GOLD.68f93ab25d | Observed session 14506 exit 0 for all three commands; log SHA256 b6b246e03f25e97cc608ba7508e1c8d8ee35b5a2a0e0ce4d070ac2f8a7fe37a8 |
| Full baseline quality gate | skipped | True | habitatmech:GOLD.415be372cd, habitatmech:GOLD.e2eda4df10, habitatmech:GOLD.68f93ab25d | Baseline session 1442 remains active without a terminal result. No duplicate full-QC run was started and no maintained inputs changed. |

## Scientific And Domain Assessments

### Three climate-qualified humus material owners

identity: supported. Targets: habitatmech:GOLD.415be372cd, habitatmech:GOLD.e2eda4df10, habitatmech:GOLD.68f93ab25d.

Retain the current material identities, sole humus parent and climate qualifiers from exact GOLD paths. The native ENVO genus concerns stable organic matter rather than a whole soil or forest biome; a source using forest humus soil requires a separate scope judgment.

### Frozen source observations and source-label exclusion

provenance: supported. Targets: habitatmech:GOLD.415be372cd, habitatmech:GOLD.e2eda4df10, habitatmech:GOLD.68f93ab25d.

Retain one boreal ORGANISM assertion and omitted zero counts for the other two records. Preserve the boreal taiga-humus synonym and existing source-label exclusions. Do not replace source units with later BioSample counts.

### Selected mechanisms and source limits

graph: unknown. Targets: habitatmech:GOLD.415be372cd, habitatmech:GOLD.e2eda4df10, habitatmech:GOLD.68f93ab25d.

No graph is accepted in this assessment. Access limits, contested attribution, material scope and construct provenance remain distinct unresolved questions. The selected south-temperate enzyme candidates cannot serve as tropical or boreal examples.

## Findings

### F1: Temperate humus mechanism remains unselected

minor / open / confirmed; issue key: temperate-humus-causal-evidence-gap.

The cited 1991 source lacks accessible assay details. The new south-temperate metagenome candidates are leads, but whole-soil versus humus-material scope, exact assay-construct identity and assay controls still require resolution. Do not copy a whole-soil response onto the material owner or map similarity-hit proteins as exact examples.

### F2: Selected enzyme candidates do not establish a tropical humus mechanism

minor / open / confirmed; issue key: tropical-humus-causal-evidence-gap.

The 2026 cross-climate catalog supports the existence of forest humus soil sampling, but its three selected candidate clusters trace to South temperate zone samples. A tropical humus causal graph needs an experiment and source provenance specific to its material and climatic scope.

### F3: Boreal humus charcoal mechanism remains unresolved

minor / open / confirmed; issue key: boreal-humus-causal-evidence-gap.

The 2008 carbon-loss interpretation has a published attribution dispute, and the original Methods and full response were not inspected. The 1998 experiment remains abstract-only. Alternative organic-layer and mineral-soil incubations cannot automatically supply a humus-material mechanism.

## Recommended Actions And Acceptance Checks

### A1

Resolve a source-scoped mechanism for temperate forest humus before authoring an overlay.

- Verify the exact material and climate scope, controls, intervention, endpoint and uncertainty from primary Methods and results.
- Do not change the habitat definition to fit a convenient experimental source.
- For Bai2026 candidates, reconcile construct identity and source taxonomy, preserve author gene identifiers and do not equate sequence-similarity hits with tested proteins.
- If an edge becomes supported, use the native event/history, forced-canary, regeneration, evidence and quality-gate workflow and save a linked applied assessment.

### A2

Resolve a source-scoped mechanism for tropical forest humus before authoring an overlay.

- Verify the exact material and climate scope, controls, intervention, endpoint and uncertainty from primary Methods and results.
- Do not change the habitat definition to fit a convenient experimental source.
- For Bai2026 candidates, reconcile construct identity and source taxonomy, preserve author gene identifiers and do not equate sequence-similarity hits with tested proteins.
- If an edge becomes supported, use the native event/history, forced-canary, regeneration, evidence and quality-gate workflow and save a linked applied assessment.

### A3

Resolve a source-scoped mechanism for boreal forest humus before authoring an overlay.

- Verify the exact material and climate scope, controls, intervention, endpoint and uncertainty from primary Methods and results.
- Do not change the habitat definition to fit a convenient experimental source.
- For Bai2026 candidates, reconcile construct identity and source taxonomy, preserve author gene identifiers and do not equate sequence-similarity hits with tested proteins.
- If an edge becomes supported, use the native event/history, forced-canary, regeneration, evidence and quality-gate workflow and save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Whole three generated targets; exact native decision, definition, synonym exclusion, GOLD and ontology rows | supports | The three records explicitly denote humus material qualified by temperate, tropical or boreal forest context. Each retains a minted identity and the sole ENVO:01000000 humus parent. Boreal humus has one ORGANISM assertion; the other frozen paths have zero counts, omitted in generated YAML. The separate 33-BioSample temperate snapshot is not substituted for organism counts. No target has a causal overlay, taxa or environmental-parameter assertions. |
| E2 | https://doi.org/10.1007/BF01688652; Bååth et al. 1991 publisher title, authors, publication metadata and access notice; no Methods or abstract available | supports | The publisher verifies the cited title and DOI, concerning microbial biomass and ATP in smelter-polluted forest humus. The title alone does not establish a controlled metal effect, the full assay design or a general temperate-humus mechanism. Native legal full-text discovery ended NO_LEGAL_OA. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/18451294/; Wardle et al. 2008 bibliographic record and abstract only | supports | The abstract describes a ten-year charcoal/humus experiment at three boreal forest stands, with humus loss associated with microbial activity. The original full Methods and measurements were unavailable through the native legal-access ladder; no mechanistic graph is accepted from the abstract. |
| E4 | https://doi.org/10.1126/science.1160005; Lehmann and Sohi 2008 published comment, inspected abstract | supports | The comment disputes attribution of carbon loss to humus rather than charcoal and distinguishes mineralization from physical export. The original study and full author response were not resolved, so the disagreement remains explicit and no charcoal-to-humus-mineralization edge is selected. |
| E5 | https://doi.org/10.1007/s004420050536; Wardle et al. 1998 publisher abstract and subscription notice | supports | The abstract describes a factorial greenhouse experiment with three boreal humus substrates, charcoal, ericaceous litter and tree seedlings. Microbial biomass and litter-decomposition effects vary by context. Full Methods remained unavailable through the legal-access ladder and author-page extraction; no universal charcoal stimulation edge is selected. |
| E6 | https://doi.org/10.1007/s10533-017-0391-0; Wild et al. 2017 soil sampling and incubation Methods | supports | The study separately sampled Histosols, Podzol organic layers and mineral B horizons, then amended them with glucose or ammonium. These inspected methods do not establish assays of isolated humus material; the organic-layer experiment requires explicit material-scope assessment. |
| E9 | https://www.sciencedirect.com/science/article/pii/S0038071722000724; 2022 boreal-glucose study, Methods 2.1 and 2.2 | supports | The study collected mineral B-horizon soils at 10-20 cm under birch and spruce and compared daily labeled-glucose addition with labeled-water controls. This selected experiment is outside the humus-material target; its carbon responses are not transferred to that owner. |
| E7 | https://doi.org/10.1002/advs.78766; Bai et al. 2026 original XML Results 2.1 and 2.6, Methods 5.1, 5.8 and 5.9, Figure 7/8 captions and data-availability statement | supports | The study sampled composite 0-20-cm forest humus soils across climates. Selected GH candidates were synthesized and tested in an E. coli-derived cell-free system, with purified-protein assays at pH 4 and 55 C. Lignocellulose-associated expression contrasts do not by themselves establish a manipulated environmental cause. The main text does not resolve humus material versus whole-soil provenance or every construct-level identity. |
| E8 | https://europepmc.org/articles/PMC13771400; Original Supporting File 2: Data1 Sheet1 rows142,146,154; Data14 PUL1 row17/PUL2 row13/PUL6 row6; Data13 rows2026,2179,2258; Data3 rows2102,2306,2334; Data8 rows11214,17884 | supports | Single-sample assembly identifiers link the candidate clusters to HS15, HF2 and HF10, which Data1 labels South temperate zone. Thus these candidates do not establish a tropical or boreal graph. Data13 and Data3 assign the GH5-containing HS15 cluster to M3007/Saprospiraceae, whereas the HF2 and HF10 clusters are Mucilaginibacter; blanket genus attribution needs reconciliation. Data8 NCBI protein hits are 82.8% and 76.6% similarity matches, not identity aliases for the tested constructs. |

## Limits And Additional Notes

- Private partial assessment only. No maintained review save, native input edit, graph, event, history or scientific-completion credit.
- Same-agent assessment, not independent peer review.
- The complete generated records and exact native rows were read. Strict schema checks pass; the full baseline QC remains active.
- Bååth1991, Wardle2008 and Wardle1998 full text were unavailable through the native legal ladder; author-request drafts were generated locally and never sent. Wardle2008 comment and response were not fully audited.
- Only the selected sampling/incubation Methods of the 2017 and 2022 glucose studies were read. No endpoint or figure from those papers is accepted as a humus mechanism.
- Selected Bai2026 XML Methods and Results were read. The original data ZIP was CRC-validated, all 15 workbook headers inspected, and specified source/gene/genome/taxonomy rows traced read-only. This is not an audit of all catalog measurements or genome assemblies.
- The selected gene clusters join through author sample/contig identifiers and the stated single-sample assembly design. No taxon-specific field activity, natural PUL cooperation or causality of the high/low lignocellulose expression contrast is inferred.
- The Data14 PUL6 worksheet reports a formatting-inflated row count of 1048576; direct XML inspection finds stored values/formulas only through row19. Source workbooks were not edited or recalculated.
- The supplementary package timed out and was rejected as an incomplete ZIP. The separate original Data1-15 archive downloaded successfully. The Methods DOCX exceeded the 100 MB acquisition cap and remains incomplete and unused; a header probe also timed out. No partial file was extracted or registered.
- The Bai2026 original XML and data ZIP are durable, independently hash-verified local library objects with publication pending after exit2. They are not reported shared.
- The spreadsheet authoring runtime is unavailable. Existing openpyxl was used only for read-only source analysis under its current documentation; no workbook was authored, saved, reformatted or exported.
- An ignored/hidden-inclusive ID, qualified-label and slug search of maintained causal overlays and structured reviews found no target overlay or review. Private research files were not claimed absent.
- Further source acquisition or independently supported clarification may resolve these gaps. No global evidence-absence or whole-goal completion claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T132652Z-forest-humus-evidence-gaps
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Forest humus: material scope and unresolved causal evidence'
started_at: '2026-12-11T13:17:45Z'
finished_at: '2026-12-11T13:26:52Z'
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
summary: The temperate, tropical and boreal humus material records remain distinct
  and unchanged. Three explicit graph gaps remain after bounded primary-source checks.
  New supplementary data prevent assigning south-temperate enzyme candidates to tropical
  or boreal humus and reveal identity and taxonomy details that require reconciliation
  before graph curation.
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
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/humus.yaml
    sha256: 5ccebc86a37df26bd5bccaeb7ed9bd7347efc6059a104655233a9ea5ed0f125a
    role: target
  - path: data/habitats/terrestrial/humus__06910d6f.yaml
    sha256: 3a7a86db110ee07ab6f527e06720c8e046b0d00f10e21a1c40e1fd286bc69107
    role: target
  - path: data/habitats/terrestrial/humus__4ab1afcf.yaml
    sha256: 00179db495a80d8bc73d649c104e9c89e2a9e7bb785fab19efb922c8682c4327
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.415be372cd
  path: data/habitats/terrestrial/humus.yaml
  label: temperate forest humus
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or constraint
- target_id: habitatmech:GOLD.e2eda4df10
  path: data/habitats/terrestrial/humus__06910d6f.yaml
  label: tropical forest humus
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or constraint
- target_id: habitatmech:GOLD.68f93ab25d
  path: data/habitats/terrestrial/humus__4ab1afcf.yaml
  label: boreal forest humus
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or constraint
scope:
  description: Whole three forest-humus material records and bounded checks of their
    cited and newly selected mechanism leads.
  selection: Explicit coherent three-owner cohort in the expanded soil-priority queue,
    distinct from whole forest soils and the conservative 30-owner batch.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - habitatmech:GOLD.415be372cd
  - habitatmech:GOLD.e2eda4df10
  - habitatmech:GOLD.68f93ab25d
  exclusions:
  - target: Universal absence of mechanisms in the literature
    reason: The searches and access attempts are bounded; unresolved evidence is not
      a claim that no appropriate experiment exists.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Whole three generated targets; exact native decision, definition, synonym
    exclusion, GOLD and ontology rows
  summary: The three records explicitly denote humus material qualified by temperate,
    tropical or boreal forest context. Each retains a minted identity and the sole
    ENVO:01000000 humus parent. Boreal humus has one ORGANISM assertion; the other
    frozen paths have zero counts, omitted in generated YAML. The separate 33-BioSample
    temperate snapshot is not substituted for organism counts. No target has a causal
    overlay, taxa or environmental-parameter assertions.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: 7a3fc07ff5913c9a3b6239ab33e1a92858744287a9b0cca147c207c17b7c29be
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/BF01688652
  locator: Bååth et al. 1991 publisher title, authors, publication metadata and access
    notice; no Methods or abstract available
  summary: The publisher verifies the cited title and DOI, concerning microbial biomass
    and ATP in smelter-polluted forest humus. The title alone does not establish a
    controlled metal effect, the full assay design or a general temperate-humus mechanism.
    Native legal full-text discovery ended NO_LEGAL_OA.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: fe49ad1bfbadb6a39249a1c32a895d0514f8d9ae3a69a65ac3067f82f707b877
- evidence_id: E3
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/18451294/
  locator: Wardle et al. 2008 bibliographic record and abstract only
  summary: The abstract describes a ten-year charcoal/humus experiment at three boreal
    forest stands, with humus loss associated with microbial activity. The original
    full Methods and measurements were unavailable through the native legal-access
    ladder; no mechanistic graph is accepted from the abstract.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: 9db28a577af842e6bf772bc3a5e2307105388aaee198b3356d66adcebe53d842
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1126/science.1160005
  locator: Lehmann and Sohi 2008 published comment, inspected abstract
  summary: The comment disputes attribution of carbon loss to humus rather than charcoal
    and distinguishes mineralization from physical export. The original study and
    full author response were not resolved, so the disagreement remains explicit and
    no charcoal-to-humus-mineralization edge is selected.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: ce686c0171d610b8aede5b655a9c081c676670fec15f393e240a4829196a73ae
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s004420050536
  locator: Wardle et al. 1998 publisher abstract and subscription notice
  summary: The abstract describes a factorial greenhouse experiment with three boreal
    humus substrates, charcoal, ericaceous litter and tree seedlings. Microbial biomass
    and litter-decomposition effects vary by context. Full Methods remained unavailable
    through the legal-access ladder and author-page extraction; no universal charcoal
    stimulation edge is selected.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: 8157aeeec2a8acd3b509c62c360b541a12ea515aafe3259a79dcbf47deac48c7
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-017-0391-0
  locator: Wild et al. 2017 soil sampling and incubation Methods
  summary: The study separately sampled Histosols, Podzol organic layers and mineral
    B horizons, then amended them with glucose or ammonium. These inspected methods
    do not establish assays of isolated humus material; the organic-layer experiment
    requires explicit material-scope assessment.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: 4857eb890780f70cfe97a82b399bd20376606f76cc557dbc5477ed8290c17ef9
- evidence_id: E9
  kind: primary_source
  reference: https://www.sciencedirect.com/science/article/pii/S0038071722000724
  locator: 2022 boreal-glucose study, Methods 2.1 and 2.2
  summary: The study collected mineral B-horizon soils at 10-20 cm under birch and
    spruce and compared daily labeled-glucose addition with labeled-water controls.
    This selected experiment is outside the humus-material target; its carbon responses
    are not transferred to that owner.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: 4857eb890780f70cfe97a82b399bd20376606f76cc557dbc5477ed8290c17ef9
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1002/advs.78766
  locator: Bai et al. 2026 original XML Results 2.1 and 2.6, Methods 5.1, 5.8 and
    5.9, Figure 7/8 captions and data-availability statement
  summary: The study sampled composite 0-20-cm forest humus soils across climates.
    Selected GH candidates were synthesized and tested in an E. coli-derived cell-free
    system, with purified-protein assays at pH 4 and 55 C. Lignocellulose-associated
    expression contrasts do not by themselves establish a manipulated environmental
    cause. The main text does not resolve humus material versus whole-soil provenance
    or every construct-level identity.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: 964e6f68540fafee7fb55d04a82dd4f30e8f9d36d77710d6e062739223e63d61
- evidence_id: E8
  kind: primary_source
  reference: https://europepmc.org/articles/PMC13771400
  locator: 'Original Supporting File 2: Data1 Sheet1 rows142,146,154; Data14 PUL1
    row17/PUL2 row13/PUL6 row6; Data13 rows2026,2179,2258; Data3 rows2102,2306,2334;
    Data8 rows11214,17884'
  summary: Single-sample assembly identifiers link the candidate clusters to HS15,
    HF2 and HF10, which Data1 labels South temperate zone. Thus these candidates do
    not establish a tropical or boreal graph. Data13 and Data3 assign the GH5-containing
    HS15 cluster to M3007/Saprospiraceae, whereas the HF2 and HF10 clusters are Mucilaginibacter;
    blanket genus attribution needs reconciliation. Data8 NCBI protein hits are 82.8%
    and 76.6% similarity matches, not identity aliases for the tested constructs.
  accessed_at: '2026-12-11T13:26:52Z'
  support: supports
  snapshot_sha256: db4fa9c09d364d975892b33da00d393fb0446c808f3246da11513ae960d89698
findings:
- finding_id: F1
  issue_key: temperate-humus-causal-evidence-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Temperate humus mechanism remains unselected
  description: The cited 1991 source lacks accessible assay details. The new south-temperate
    metagenome candidates are leads, but whole-soil versus humus-material scope, exact
    assay-construct identity and assay controls still require resolution. Do not copy
    a whole-soil response onto the material owner or map similarity-hit proteins as
    exact examples.
  target_ids:
  - habitatmech:GOLD.415be372cd
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Future native overlay, only after source support is established
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Open enrichment gap under the active goal; an absent optional
    graph is not a schema defect, and bounded access/search failures do not prove
    no relevant experiment exists.
- finding_id: F2
  issue_key: tropical-humus-causal-evidence-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Selected enzyme candidates do not establish a tropical humus mechanism
  description: The 2026 cross-climate catalog supports the existence of forest humus
    soil sampling, but its three selected candidate clusters trace to South temperate
    zone samples. A tropical humus causal graph needs an experiment and source provenance
    specific to its material and climatic scope.
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Future native overlay, only after source support is established
  evidence_ids:
  - E1
  - E7
  - E8
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Open enrichment gap under the active goal; an absent optional
    graph is not a schema defect, and bounded access/search failures do not prove
    no relevant experiment exists.
- finding_id: F3
  issue_key: boreal-humus-causal-evidence-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Boreal humus charcoal mechanism remains unresolved
  description: The 2008 carbon-loss interpretation has a published attribution dispute,
    and the original Methods and full response were not inspected. The 1998 experiment
    remains abstract-only. Alternative organic-layer and mineral-soil incubations
    cannot automatically supply a humus-material mechanism.
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Future native overlay, only after source support is established
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E9
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Open enrichment gap under the active goal; an absent optional
    graph is not a schema defect, and bounded access/search failures do not prove
    no relevant experiment exists.
checks:
- check_id: C1
  name: Existing record strict schema
  command: just validate-strict data/habitats/terrestrial/humus.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: Observed session 14506 exit 0 for all three commands; log SHA256 106f4cb6de0a69044ca5628d95ecbb9d54dac27484c63d19cd1823a09bf70e95
- check_id: C2
  name: Existing record strict schema
  command: just validate-strict data/habitats/terrestrial/humus__06910d6f.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: Observed session 14506 exit 0 for all three commands; log SHA256 959978225eeb435cadeae8b3617eac31e99f44a8b15980da65123c9706a413f4
- check_id: C3
  name: Existing record strict schema
  command: just validate-strict data/habitats/terrestrial/humus__4ab1afcf.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  summary: Observed session 14506 exit 0 for all three commands; log SHA256 b6b246e03f25e97cc608ba7508e1c8d8ee35b5a2a0e0ce4d070ac2f8a7fe37a8
- check_id: C4
  name: Full baseline quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.415be372cd
  - habitatmech:GOLD.e2eda4df10
  - habitatmech:GOLD.68f93ab25d
  summary: Baseline session 1442 remains active without a terminal result. No duplicate
    full-QC run was started and no maintained inputs changed.
assessments:
- assessment_id: A1
  area: identity
  topic: Three climate-qualified humus material owners
  outcome: supported
  target_ids:
  - habitatmech:GOLD.415be372cd
  - habitatmech:GOLD.e2eda4df10
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  summary: Retain the current material identities, sole humus parent and climate qualifiers
    from exact GOLD paths. The native ENVO genus concerns stable organic matter rather
    than a whole soil or forest biome; a source using forest humus soil requires a
    separate scope judgment.
- assessment_id: A2
  area: provenance
  topic: Frozen source observations and source-label exclusion
  outcome: supported
  target_ids:
  - habitatmech:GOLD.415be372cd
  - habitatmech:GOLD.e2eda4df10
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E1
  summary: Retain one boreal ORGANISM assertion and omitted zero counts for the other
    two records. Preserve the boreal taiga-humus synonym and existing source-label
    exclusions. Do not replace source units with later BioSample counts.
- assessment_id: A3
  area: graph
  topic: Selected mechanisms and source limits
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.415be372cd
  - habitatmech:GOLD.e2eda4df10
  - habitatmech:GOLD.68f93ab25d
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  summary: No graph is accepted in this assessment. Access limits, contested attribution,
    material scope and construct provenance remain distinct unresolved questions.
    The selected south-temperate enzyme candidates cannot serve as tropical or boreal
    examples.
actions:
- action_id: A1
  description: Resolve a source-scoped mechanism for temperate forest humus before
    authoring an overlay.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Conditional native overlay owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Identity clarification only if independently supported
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Verify the exact material and climate scope, controls, intervention, endpoint
    and uncertainty from primary Methods and results.
  - Do not change the habitat definition to fit a convenient experimental source.
  - For Bai2026 candidates, reconcile construct identity and source taxonomy, preserve
    author gene identifiers and do not equate sequence-similarity hits with tested
    proteins.
  - If an edge becomes supported, use the native event/history, forced-canary, regeneration,
    evidence and quality-gate workflow and save a linked applied assessment.
- action_id: A2
  description: Resolve a source-scoped mechanism for tropical forest humus before
    authoring an overlay.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Conditional native overlay owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Identity clarification only if independently supported
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Verify the exact material and climate scope, controls, intervention, endpoint
    and uncertainty from primary Methods and results.
  - Do not change the habitat definition to fit a convenient experimental source.
  - For Bai2026 candidates, reconcile construct identity and source taxonomy, preserve
    author gene identifiers and do not equate sequence-similarity hits with tested
    proteins.
  - If an edge becomes supported, use the native event/history, forced-canary, regeneration,
    evidence and quality-gate workflow and save a linked applied assessment.
- action_id: A3
  description: Resolve a source-scoped mechanism for boreal forest humus before authoring
    an overlay.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.68f93ab25d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__4ab1afcf.yaml
    role: Conditional native overlay owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Identity clarification only if independently supported
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Verify the exact material and climate scope, controls, intervention, endpoint
    and uncertainty from primary Methods and results.
  - Do not change the habitat definition to fit a convenient experimental source.
  - For Bai2026 candidates, reconcile construct identity and source taxonomy, preserve
    author gene identifiers and do not equate sequence-similarity hits with tested
    proteins.
  - If an edge becomes supported, use the native event/history, forced-canary, regeneration,
    evidence and quality-gate workflow and save a linked applied assessment.
limitations:
- Private partial assessment only. No maintained review save, native input edit, graph,
  event, history or scientific-completion credit.
- Same-agent assessment, not independent peer review.
- The complete generated records and exact native rows were read. Strict schema checks
  pass; the full baseline QC remains active.
- Bååth1991, Wardle2008 and Wardle1998 full text were unavailable through the native
  legal ladder; author-request drafts were generated locally and never sent. Wardle2008
  comment and response were not fully audited.
- Only the selected sampling/incubation Methods of the 2017 and 2022 glucose studies
  were read. No endpoint or figure from those papers is accepted as a humus mechanism.
- Selected Bai2026 XML Methods and Results were read. The original data ZIP was CRC-validated,
  all 15 workbook headers inspected, and specified source/gene/genome/taxonomy rows
  traced read-only. This is not an audit of all catalog measurements or genome assemblies.
- The selected gene clusters join through author sample/contig identifiers and the
  stated single-sample assembly design. No taxon-specific field activity, natural
  PUL cooperation or causality of the high/low lignocellulose expression contrast
  is inferred.
- The Data14 PUL6 worksheet reports a formatting-inflated row count of 1048576; direct
  XML inspection finds stored values/formulas only through row19. Source workbooks
  were not edited or recalculated.
- The supplementary package timed out and was rejected as an incomplete ZIP. The separate
  original Data1-15 archive downloaded successfully. The Methods DOCX exceeded the
  100 MB acquisition cap and remains incomplete and unused; a header probe also timed
  out. No partial file was extracted or registered.
- The Bai2026 original XML and data ZIP are durable, independently hash-verified local
  library objects with publication pending after exit2. They are not reported shared.
- The spreadsheet authoring runtime is unavailable. Existing openpyxl was used only
  for read-only source analysis under its current documentation; no workbook was authored,
  saved, reformatted or exported.
- An ignored/hidden-inclusive ID, qualified-label and slug search of maintained causal
  overlays and structured reviews found no target overlay or review. Private research
  files were not claimed absent.
- Further source acquisition or independently supported clarification may resolve
  these gaps. No global evidence-absence or whole-goal completion claim is made.
links:
- https://doi.org/10.1007/BF01688652
- https://doi.org/10.1126/science.1154960
- https://doi.org/10.1126/science.1160005
- https://doi.org/10.1007/s004420050536
- https://doi.org/10.1007/s10533-017-0391-0
- https://doi.org/10.1002/advs.78766
```
