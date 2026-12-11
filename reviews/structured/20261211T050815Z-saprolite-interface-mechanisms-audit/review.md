# Saprolite materials and interface: identity, source repair and experimental scope

- Review: 20261211T050815Z-saprolite-interface-mechanisms-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T05:08:15Z
- Finished UTC: 2026-12-11T05:08:15Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

A private interface graph preserves five cited relations for a laboratory oxidation and acid-extraction experiment. Correct two exact setting-parent contributions and the interface definition/citation notes. Keep the generic and vadose-zone material records distinct, with their mechanism leads pending full-text assessment. No maintained scientific input has changed.

## Scope And Provenance

Whole three baseline records, exact authoritative source routes, complete six-node/five-edge private interface draft and bounded primary-source acquisition.

Selection: One vadose-zone saprolite record in the frozen soil-priority cohort, plus its generic material and interface neighbors in the frozen whole-corpus inventory.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 84f9bc4f7a615cda10fd3f47f152bcb135f3c94f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600016 | data/habitats/terrestrial/saprolite.yaml | generated | saprolite |
| habitatmech:GOLD.29bc65288a | data/habitats/terrestrial/saprolite__5f9fb5e6.yaml | generated | Saprolite |
| habitatmech:GOLD.e69b79f3ef | data/habitats/terrestrial/saprolite_bedrock_interface.yaml | generated | saprolite-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Three strict baseline targets | passed | True | ENVO:03600016, habitatmech:GOLD.29bc65288a, habitatmech:GOLD.e69b79f3ef | Three files scanned; zero files or rows with errors. |
| Private interface candidate validation | passed | True | habitatmech:GOLD.e69b79f3ef | One private graph with six nodes and five cited edges passes both LinkML and native overlay/owner validation. An initial draft used an unsupported evidence enum and omitted the required empty history; both private-draft issues were corrected before this pass. |
| Native source-input scope proof | passed | True | ENVO:03600016, habitatmech:GOLD.29bc65288a, habitatmech:GOLD.e69b79f3ef | Private variants change exactly these three concepts among 3209. Raw attestations, grounding status, identifiers, labels and synonyms remain unchanged. Two new ITEM reviews derive reviewed status for the material owners. |
| Complete publication QC | unavailable | True | ENVO:03600016, habitatmech:GOLD.29bc65288a, habitatmech:GOLD.e69b79f3ef | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Separate material, qualified material and interface identities

identity: supported. Targets: ENVO:03600016, habitatmech:GOLD.29bc65288a, habitatmech:GOLD.e69b79f3ef.

Retain generic EXACT saprolite, the minted NARROW vadose-zone source and the minted UNGROUNDED interface. Do not merge setting and material or infer a new formal C-horizon assignment.

### Two exact source setting parents

grounding: concern. Targets: ENVO:03600016, habitatmech:GOLD.29bc65288a.

Remove only the interface contribution to generic saprolite and the vadose-zone contribution to the narrow material. Independent rock and saprolite parents remain respectively.

### Interface definition overstates its microbial requirements

identity: concern. Targets: habitatmech:GOLD.e69b79f3ef.

A microbial occurrence in one weathering profile is not a universal differentia. Replace unrelated citations and remove compulsory depth and iron-/sulfur-oxidizer qualifiers, retaining the weathering transition, environmental-system genus, REPLACE mode and exact synonym.

### Bounded interface inoculation experiment

graph: supported. Targets: habitatmech:GOLD.e69b79f3ef.

The private graph identifies inoculum provenance separately from four measured laboratory treatment responses. Acid extraction follows the culture incubation. It preserves ion-specific directions, extractable-pool scope, nested reactors and the calcium statistical discrepancy.

### Zero vocabulary counts and separately reported samples

evidence: supported. Targets: ENVO:03600016, habitatmech:GOLD.29bc65288a, habitatmech:GOLD.e69b79f3ef.

All selected raw vocabulary paths have zero counts, omitted in the records. The vadose-zone exact path separately has ten BioSamples and one study in triad summaries. Neither those units nor broad/local/medium roles may be combined or substituted for material identity.

### Graphs for the two material records

completeness: unknown. Targets: ENVO:03600016, habitatmech:GOLD.29bc65288a.

The interface experiment uses fresh bedrock, and groundwater position is unestablished. Two material-specific studies are promising, but full-text acquisition has not supplied the Methods/results needed for defensible treatment edges. No global absence of mechanisms is claimed.

### Definition for the retained NARROW source

completeness: unknown. Targets: habitatmech:GOLD.29bc65288a.

The retained generic-looking label is qualified by its source path and NARROW parent. Native term requests require ITEM-reviewed CONFIRM_UNGROUNDED; do not change a supported narrower mapping merely to fill a definition field.

### Protein and organism causality

evidence: unknown. Targets: habitatmech:GOLD.e69b79f3ef.

Cyc2 and electron-transfer annotations are homology evidence, not direct protein perturbations. No exact protein example or required iron-/sulfur-oxidizing taxon is asserted.

## Findings

### F1: Saprolite materials inherit containing settings as superclasses

major / open / confirmed; issue key: saprolite-material-setting-parents.

The two exact GOLD routes add a weathering interface or vadose zone as parents of saprolite material, without establishing a strictly broader material class.

### F2: Interface definition relies on unrelated citations and unestablished universal biology

major / open / confirmed; issue key: saprolite-interface-unrelated-citations-definition.

The maintained decision and definition notes cite two unrelated papers. Their microbial and depth restrictions are not established as identity criteria by the source path or the inspected interface experiment.

## Recommended Actions And Acceptance Checks

### A1

Apply the three-owner private source proof and one interface graph through maintained inputs.

- Preserve all identities, labels, synonyms, raw attestations and independent ontology parents.
- Record native graph events and append-only curation history.
- Inspect all three forced canaries before bulk regeneration; only three target records may change.
- Keep both material mechanism gaps and full-QC limitation explicit.
- Run affected ontology, evidence, tests, reproduction and generated-product checks, then save an applied scientific follow-up.

### A2

Continue full-text acquisition and scope assessment for Brucker 2020 and Gardner 2020.

- Read complete Methods and original relevant results before adding an edge.
- Separate apatite from saprolite treatments, correlation from intervention, and detection limits from organism eradication.
- Preserve laboratory substrate preparation and hydrologic context; do not generalize model-derived thickness estimates as new experimental observations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saprolite.yaml; Whole three baseline records, exact GOLD routes, all matching source/curation rows and private native source-input comparison | supports | The generic material is EXACT/SEEDED, the vadose-zone source remains minted NARROW/SEEDED, and the interface is UNGROUNDED/REVIEWED. Two source-derived setting parents and the interface definition/citations require correction. The native proof changes exactly three owners. |
| E2 | data/raw/ontology_terms.tsv; ENVO:03600016, ENVO:00001995, ENVO:00000328, ENVO:01001684 and ENVO:01000254 with supplied subclass rows | supports | Saprolite is weathered rock; a vadose zone is an unsaturated interface layer, and an environmental system is a setting. The material is not a narrower kind of its containing zone or weathering interface. Preserve the independently supplied saprolite and rock superclasses. |
| E3 | https://doi.org/10.1073/pnas.1909970117; Napieralski et al.; complete original main text through Methods, Data Availability and acknowledgments; original Figures 1, 2, 6 and 7 with captions | supports | Interface samples supplied natural inocula to duplicate cultures on fresh ground quartz diorite. The experiment supports extractable-pool iron oxidation and later ion-specific acid extraction, not a universal microbial definition, field weathering rate or specific protein intervention. |
| E4 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f53e/6936594/4dbce5665bcb/pnas.1909970117fig02.jpg; Whole original Figure 2 and caption | supports | Live diorite cultures decrease the dilute-HCl-extractable Fe(II)/total-Fe ratio relative to sterile controls. Duplicate reactors are nested in three inocula. The extractable ratio is not bulk-rock oxidation extent. |
| E5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f53e/6936594/93cd99532d3c/pnas.1909970117fig07.jpg; Whole original Figure 7, caption and corresponding Results/Methods | supports | Subsequent nitric-acid extraction releases more calcium and magnesium but less potassium after microbial oxidation. The calcium text P=0.0120 conflicts with the panel double-star P&lt;0.01 legend; only the common P&lt;0.05 direction is used. Aqueous cations and aqueous silicon do not show the corresponding significant increases. |
| E6 | reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml; Prior E2/E3 metadata assessment and explicit saprolite exclusion | supports | PMID 27528551 concerns injured podocytes, while DOI 10.1038/ismej.2016.103 concerns swine-manure/housefly resistomes. Their mismatch is documented independently of the soil-neighbor repair; this saprolite owner was explicitly left pending. |
| E7 | https://github.com/CultureBotAI/HabitatMech/issues/2433; Whole OPEN issue 2433 and exact source contributions | supports | The previously reported environmental-material setting-parent defect includes generic saprolite. The current three-owner review also traces its vadose-zone material sibling; both fixes preserve independent material superclasses. |
| E8 | https://github.com/CultureBotAI/HabitatMech/issues/2439; Whole OPEN issue 2439, saprolite paragraph and acceptance criteria | supports | The issue identifies both unrelated interface citations and explicitly requires a separate assessment of the saprolite definition, including its iron- and sulfur-oxidizer qualifier. |
| E9 | https://www.bayceer.uni-bayreuth.de/soilbcg/de/pub/pub/pub_detail.php?id_obj=155194; Brucker, Kernchen and Spohn, DOI 10.1016/j.soilbio.2020.107737; complete author-hosted abstract and metadata | supports | A saprolite incubation study is a promising material-specific lead. Its Methods, treatment contrasts and original results are not yet inspected, so its carbon-dependence and surface-area statements are not used as graph edges. |
| E10 | https://www.mdpi.com/2076-3417/11/5/2066; Vepraskas, Amoozegar and Gardner; complete extracted main text and bibliography in two contiguous chunks, including extracted tables | supports | The thickness estimates model filtration using earlier column results and measured pore properties. They are not new bacterial-removal experiments at each of twelve sites. The original figures and table layouts are uninspected. Follow reference 11 for the direct experiment. |
| E11 | https://pubmed.ncbi.nlm.nih.gov/33339807/; Gardner et al., DOI 10.2166/wst.2020.514; exact metadata and complete abstract | supports | The direct saprolite-column experiment is a second promising lead. The abstract uses p&lt;=0.10 and reports non-detection in 60-cm outflow; complete Methods and results are needed before selecting treatment or mechanism edges. |

## Limits And Additional Notes

- Separate same-agent adversarial assessment, not independent peer review. No scientific curation/history events are produced by this audit.
- All inspected tracked hashes match 84f9bc4f7a615cda10fd3f47f152bcb135f3c94f. The private graph and source-table variants are prospective only.
- Napieralski main text and original Figures 1, 2, 6 and 7 were inspected; Figures 3–5, supplementary files and full bibliography were not. The original PNAS-license HTML and figures remain private, unregistered and unshared.
- The 864-day incubation uses ground fresh quartz diorite with interface-derived inocula. It does not directly test a natural saprolite material column or establish the inoculum water-table position.
- Figure 7 compares six endpoint biotic reactors, duplicated within three inocula, with ten pooled time-zero and abiotic observations. The calcium text/figure significance discrepancy remains explicit. No digitized effect size or universal cation-release claim is made.
- The original Figure 2 quartz comparator has a different particle-size range. No ATP substrate-comparison edge is selected; alternative metabolism in core C and homologous gene annotations do not establish exclusive iron or protein-specific mediation.
- Brucker and Gardner catalog lookups returned empty results, and get failed generically. Native legal full-text ladders returned exit 2 without selected full text. The known Elsevier key assignment is currently empty, verified without exposing credentials; this is not an authenticated TDM rejection.
- The Vepraskas publisher extraction was read completely, including the bibliography and extracted tables; original table layouts/figures remain uninspected. Its modeled thickness minimum differs between main text and conclusion. The derived response is private and unregistered.
- Bounded ignored-inclusive searches covered the exact IDs, labels, slugs, named curation/review/history/research surfaces and environment-parameter inventory. Search hits in other habitat reports do not establish direct mechanisms for these owners.
- Material-specific leads remain active research tasks. The current audit does not prove that saprolite lacks mechanisms or that every relevant source has been inspected.
- The user-directed local-only Eichorst and Kuske HTML and Romani PDF remain local. Existing publication-tag restrictions remain in force without retry.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050815Z-saprolite-interface-mechanisms-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Saprolite materials and interface: identity, source repair and experimental
  scope'
started_at: '2026-12-11T05:08:15Z'
finished_at: '2026-12-11T05:08:15Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent adversarial scientific assessment; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: A private interface graph preserves five cited relations for a laboratory
  oxidation and acid-extraction experiment. Correct two exact setting-parent contributions
  and the interface definition/citation notes. Keep the generic and vadose-zone material
  records distinct, with their mechanism leads pending full-text assessment. No maintained
  scientific input has changed.
source:
  git_revision: 84f9bc4f7a615cda10fd3f47f152bcb135f3c94f
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 4fae909ebf15ff8cb9cff8710f614ff03d23ec18428e16fdf20c326fb146e342
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: a1c561f0a7e136f697c3f7174c2896d1cbc9638acf0efe5e2456a1e60e4d0404
    role: context
  - path: curation/term_requests.tsv
    sha256: 99d88689ae0be825000484b4e7ee88c28271a4c798ca02772a3ff357e39aa30a
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/saprolite.yaml
    sha256: 86ad385e2507d8acfd42fa7b4f6a1d58659515509d7ca65a802107c59a586902
    role: target
  - path: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
    sha256: 0fc8d4fba62652cbe1cbc6508ca3bcaff1522b2172f4279ed135e4ac43813825
    role: target
  - path: data/habitats/terrestrial/saprolite_bedrock_interface.yaml
    sha256: b4296691abdd8432de81d32315045bfb2de8a0fa1392c50065601f5dba90adb2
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
  - path: docs/CURATION.md
    sha256: 4826173349f21c20f2609e39a227c08d2389c8e95fe3f656dcf2b1b77cd754e4
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:03600016
  path: data/habitats/terrestrial/saprolite.yaml
  label: saprolite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    role: Inspected maintained input or governing context
- target_id: habitatmech:GOLD.29bc65288a
  path: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
  label: Saprolite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    role: Inspected maintained input or governing context
- target_id: habitatmech:GOLD.e69b79f3ef
  path: data/habitats/terrestrial/saprolite_bedrock_interface.yaml
  label: saprolite-bedrock interface
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Inspected maintained input or governing context
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    role: Inspected maintained input or governing context
scope:
  description: Whole three baseline records, exact authoritative source routes, complete
    six-node/five-edge private interface draft and bounded primary-source acquisition.
  selection: One vadose-zone saprolite record in the frozen soil-priority cohort,
    plus its generic material and interface neighbors in the frozen whole-corpus inventory.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  exclusions:
  - target: Universal interface microbiota, field weathering rates, protein-specific
      mechanisms and uninspected full texts
    reason: These claims are not established by the selected experiment or the still-incomplete
      material-study leads.
checks:
- check_id: C1
  name: Three strict baseline targets
  command: just validate-strict data/habitats/terrestrial/saprolite.yaml data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
    data/habitats/terrestrial/saprolite_bedrock_interface.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  summary: Three files scanned; zero files or rows with errors.
- check_id: C2
  name: Private interface candidate validation
  command: just validate-causal-all --root .temp/soil-causal-20261210/saprolite-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  summary: One private graph with six nodes and five cited edges passes both LinkML
    and native overlay/owner validation. An initial draft used an unsupported evidence
    enum and omitted the required empty history; both private-draft issues were corrected
    before this pass.
- check_id: C3
  name: Native source-input scope proof
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  summary: Private variants change exactly these three concepts among 3209. Raw attestations,
    grounding status, identifiers, labels and synonyms remain unchanged. Two new ITEM
    reviews derive reviewed status for the material owners.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saprolite.yaml
  locator: Whole three baseline records, exact GOLD routes, all matching source/curation
    rows and private native source-input comparison
  summary: The generic material is EXACT/SEEDED, the vadose-zone source remains minted
    NARROW/SEEDED, and the interface is UNGROUNDED/REVIEWED. Two source-derived setting
    parents and the interface definition/citations require correction. The native
    proof changes exactly three owners.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: 05ad1bd101263a8d2e702385cb168378a8132c3dec9253b4054c340f9550a611
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:03600016, ENVO:00001995, ENVO:00000328, ENVO:01001684 and ENVO:01000254
    with supplied subclass rows
  summary: Saprolite is weathered rock; a vadose zone is an unsaturated interface
    layer, and an environmental system is a setting. The material is not a narrower
    kind of its containing zone or weathering interface. Preserve the independently
    supplied saprolite and rock superclasses.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1909970117
  locator: Napieralski et al.; complete original main text through Methods, Data Availability
    and acknowledgments; original Figures 1, 2, 6 and 7 with captions
  summary: Interface samples supplied natural inocula to duplicate cultures on fresh
    ground quartz diorite. The experiment supports extractable-pool iron oxidation
    and later ion-specific acid extraction, not a universal microbial definition,
    field weathering rate or specific protein intervention.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: d1da78f8d03fa71cbfc9e4142bba604cb548e10833f4c1e7748de60cf80cdbfa
- evidence_id: E4
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f53e/6936594/4dbce5665bcb/pnas.1909970117fig02.jpg
  locator: Whole original Figure 2 and caption
  summary: Live diorite cultures decrease the dilute-HCl-extractable Fe(II)/total-Fe
    ratio relative to sterile controls. Duplicate reactors are nested in three inocula.
    The extractable ratio is not bulk-rock oxidation extent.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: f083e90e93d17dfc83dce4142d3324d7ae76bc1d53be6d95341301be2bd53f64
- evidence_id: E5
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f53e/6936594/93cd99532d3c/pnas.1909970117fig07.jpg
  locator: Whole original Figure 7, caption and corresponding Results/Methods
  summary: Subsequent nitric-acid extraction releases more calcium and magnesium but
    less potassium after microbial oxidation. The calcium text P=0.0120 conflicts
    with the panel double-star P<0.01 legend; only the common P<0.05 direction is
    used. Aqueous cations and aqueous silicon do not show the corresponding significant
    increases.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: d95b0040106e793003f60156a931a9803026004fc65253f14ec3ede659275367
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
  locator: Prior E2/E3 metadata assessment and explicit saprolite exclusion
  summary: PMID 27528551 concerns injured podocytes, while DOI 10.1038/ismej.2016.103
    concerns swine-manure/housefly resistomes. Their mismatch is documented independently
    of the soil-neighbor repair; this saprolite owner was explicitly left pending.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2433
  locator: Whole OPEN issue 2433 and exact source contributions
  summary: The previously reported environmental-material setting-parent defect includes
    generic saprolite. The current three-owner review also traces its vadose-zone
    material sibling; both fixes preserve independent material superclasses.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
- evidence_id: E8
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2439
  locator: Whole OPEN issue 2439, saprolite paragraph and acceptance criteria
  summary: The issue identifies both unrelated interface citations and explicitly
    requires a separate assessment of the saprolite definition, including its iron-
    and sulfur-oxidizer qualifier.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://www.bayceer.uni-bayreuth.de/soilbcg/de/pub/pub/pub_detail.php?id_obj=155194
  locator: Brucker, Kernchen and Spohn, DOI 10.1016/j.soilbio.2020.107737; complete
    author-hosted abstract and metadata
  summary: A saprolite incubation study is a promising material-specific lead. Its
    Methods, treatment contrasts and original results are not yet inspected, so its
    carbon-dependence and surface-area statements are not used as graph edges.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: abb074b56277c152526657aa918f5dfada7e82ca67b0cec06727068aa55a2e0b
- evidence_id: E10
  kind: primary_source
  reference: https://www.mdpi.com/2076-3417/11/5/2066
  locator: Vepraskas, Amoozegar and Gardner; complete extracted main text and bibliography
    in two contiguous chunks, including extracted tables
  summary: The thickness estimates model filtration using earlier column results and
    measured pore properties. They are not new bacterial-removal experiments at each
    of twelve sites. The original figures and table layouts are uninspected. Follow
    reference 11 for the direct experiment.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: f5ab6992297c4f08e0df7c94f6c109dd97a407d0d81bca57c54f682d2ea04c8d
- evidence_id: E11
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/33339807/
  locator: Gardner et al., DOI 10.2166/wst.2020.514; exact metadata and complete abstract
  summary: The direct saprolite-column experiment is a second promising lead. The
    abstract uses p<=0.10 and reports non-detection in 60-cm outflow; complete Methods
    and results are needed before selecting treatment or mechanism edges.
  accessed_at: '2026-12-11T05:08:15Z'
  support: supports
  snapshot_sha256: 12ca3ab6f6969b382601177ed92ed4836548665501dc80add4e1b28b9a7fe38f
assessments:
- assessment_id: A1
  area: identity
  topic: Separate material, qualified material and interface identities
  outcome: supported
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  evidence_ids:
  - E1
  - E2
  summary: Retain generic EXACT saprolite, the minted NARROW vadose-zone source and
    the minted UNGROUNDED interface. Do not merge setting and material or infer a
    new formal C-horizon assignment.
- assessment_id: A2
  area: grounding
  topic: Two exact source setting parents
  outcome: concern
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Remove only the interface contribution to generic saprolite and the vadose-zone
    contribution to the narrow material. Independent rock and saprolite parents remain
    respectively.
- assessment_id: A3
  area: identity
  topic: Interface definition overstates its microbial requirements
  outcome: concern
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  evidence_ids:
  - E1
  - E3
  - E6
  - E8
  summary: A microbial occurrence in one weathering profile is not a universal differentia.
    Replace unrelated citations and remove compulsory depth and iron-/sulfur-oxidizer
    qualifiers, retaining the weathering transition, environmental-system genus, REPLACE
    mode and exact synonym.
- assessment_id: A4
  area: graph
  topic: Bounded interface inoculation experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The private graph identifies inoculum provenance separately from four measured
    laboratory treatment responses. Acid extraction follows the culture incubation.
    It preserves ion-specific directions, extractable-pool scope, nested reactors
    and the calcium statistical discrepancy.
- assessment_id: A5
  area: evidence
  topic: Zero vocabulary counts and separately reported samples
  outcome: supported
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  evidence_ids:
  - E1
  summary: All selected raw vocabulary paths have zero counts, omitted in the records.
    The vadose-zone exact path separately has ten BioSamples and one study in triad
    summaries. Neither those units nor broad/local/medium roles may be combined or
    substituted for material identity.
- assessment_id: A6
  area: completeness
  topic: Graphs for the two material records
  outcome: unknown
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E3
  - E9
  - E10
  - E11
  summary: The interface experiment uses fresh bedrock, and groundwater position is
    unestablished. Two material-specific studies are promising, but full-text acquisition
    has not supplied the Methods/results needed for defensible treatment edges. No
    global absence of mechanisms is claimed.
- assessment_id: A7
  area: completeness
  topic: Definition for the retained NARROW source
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E1
  - E2
  summary: The retained generic-looking label is qualified by its source path and
    NARROW parent. Native term requests require ITEM-reviewed CONFIRM_UNGROUNDED;
    do not change a supported narrower mapping merely to fill a definition field.
- assessment_id: A8
  area: evidence
  topic: Protein and organism causality
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  evidence_ids:
  - E3
  summary: Cyc2 and electron-transfer annotations are homology evidence, not direct
    protein perturbations. No exact protein example or required iron-/sulfur-oxidizing
    taxon is asserted.
findings:
- finding_id: F1
  issue_key: saprolite-material-setting-parents
  category: grounding
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Saprolite materials inherit containing settings as superclasses
  description: The two exact GOLD routes add a weathering interface or vadose zone
    as parents of saprolite material, without establishing a strictly broader material
    class.
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  field_paths:
  - parent_habitats
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Two exact source-path guards
  evidence_ids:
  - E1
  - E2
  - E7
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2433
  rule_id: 'docs/CURATION.md: parent_habitats must be strictly broader'
  normalization_reason: Exact native source routes and the material/setting definitions
    establish the mismatch; absence of an ontology subclass edge alone is not used
    as evidence.
- finding_id: F2
  issue_key: saprolite-interface-unrelated-citations-definition
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Interface definition relies on unrelated citations and unestablished universal
    biology
  description: The maintained decision and definition notes cite two unrelated papers.
    Their microbial and depth restrictions are not established as identity criteria
    by the source path or the inspected interface experiment.
  target_ids:
  - habitatmech:GOLD.e69b79f3ef
  field_paths:
  - definition
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Interface ITEM decision notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Interface definition and notes
  evidence_ids:
  - E1
  - E3
  - E6
  - E8
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2439
  rule_id: 'docs/CURATION.md: definitions and causal claims require scoped evidence'
  normalization_reason: Primary metadata proves the citation mismatch; the selected
    experiment supplies a positive bounded mechanism without making its organisms
    universal habitat requirements.
actions:
- action_id: A1
  description: Apply the three-owner private source proof and one interface graph
    through maintained inputs.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  - habitatmech:GOLD.e69b79f3ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Three exact source concepts
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Interface definition/notes
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Two exact source paths
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    role: Prospective experimental overlay
  acceptance_checks:
  - Preserve all identities, labels, synonyms, raw attestations and independent ontology
    parents.
  - Record native graph events and append-only curation history.
  - Inspect all three forced canaries before bulk regeneration; only three target
    records may change.
  - Keep both material mechanism gaps and full-QC limitation explicit.
  - Run affected ontology, evidence, tests, reproduction and generated-product checks,
    then save an applied scientific follow-up.
- action_id: A2
  description: Continue full-text acquisition and scope assessment for Brucker 2020
    and Gardner 2020.
  finding_ids: []
  target_ids:
  - ENVO:03600016
  - habitatmech:GOLD.29bc65288a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite.yaml
    role: Potential generic-material graph after complete evidence assessment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Potential narrower graph only if unsaturated context is established
  acceptance_checks:
  - Read complete Methods and original relevant results before adding an edge.
  - Separate apatite from saprolite treatments, correlation from intervention, and
    detection limits from organism eradication.
  - Preserve laboratory substrate preparation and hydrologic context; do not generalize
    model-derived thickness estimates as new experimental observations.
limitations:
- Separate same-agent adversarial assessment, not independent peer review. No scientific
  curation/history events are produced by this audit.
- All inspected tracked hashes match 84f9bc4f7a615cda10fd3f47f152bcb135f3c94f. The
  private graph and source-table variants are prospective only.
- Napieralski main text and original Figures 1, 2, 6 and 7 were inspected; Figures
  3–5, supplementary files and full bibliography were not. The original PNAS-license
  HTML and figures remain private, unregistered and unshared.
- The 864-day incubation uses ground fresh quartz diorite with interface-derived inocula.
  It does not directly test a natural saprolite material column or establish the inoculum
  water-table position.
- Figure 7 compares six endpoint biotic reactors, duplicated within three inocula,
  with ten pooled time-zero and abiotic observations. The calcium text/figure significance
  discrepancy remains explicit. No digitized effect size or universal cation-release
  claim is made.
- The original Figure 2 quartz comparator has a different particle-size range. No
  ATP substrate-comparison edge is selected; alternative metabolism in core C and
  homologous gene annotations do not establish exclusive iron or protein-specific
  mediation.
- Brucker and Gardner catalog lookups returned empty results, and get failed generically.
  Native legal full-text ladders returned exit 2 without selected full text. The known
  Elsevier key assignment is currently empty, verified without exposing credentials;
  this is not an authenticated TDM rejection.
- The Vepraskas publisher extraction was read completely, including the bibliography
  and extracted tables; original table layouts/figures remain uninspected. Its modeled
  thickness minimum differs between main text and conclusion. The derived response
  is private and unregistered.
- Bounded ignored-inclusive searches covered the exact IDs, labels, slugs, named curation/review/history/research
  surfaces and environment-parameter inventory. Search hits in other habitat reports
  do not establish direct mechanisms for these owners.
- Material-specific leads remain active research tasks. The current audit does not
  prove that saprolite lacks mechanisms or that every relevant source has been inspected.
- The user-directed local-only Eichorst and Kuske HTML and Romani PDF remain local.
  Existing publication-tag restrictions remain in force without retry.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2433
- https://github.com/CultureBotAI/HabitatMech/issues/2439
- https://doi.org/10.1073/pnas.1909970117
- https://doi.org/10.1016/j.soilbio.2020.107737
- https://doi.org/10.2166/wst.2020.514
```
