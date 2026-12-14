# Fen: applied experimental graphs and incorrect wetland synonym scope

- Review: 20261212T113547Z-fen-current-graph-and-synonym-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T11:28:29.945511Z
- Finished UTC: 2026-12-12T11:35:47.925661Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The two current experimental graphs preserve six supported context or treatment-response edges. The prior material-parent defect is resolved locally after source un-merging. A new confirmed major annotation finding remains: wetland is emitted as an exact synonym although ENVO types it as broad. A guarded private correction changes only that annotation and derived history; it is not applied.

## Scope And Provenance

Whole current canonical fen record, both graphs and all six edges, exact source and decision rows, prior finding and current typed ontology evidence.

Selection: Earlier graph-bearing soil-priority owner with an applied graph and changed source integration since its saved audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000232 | data/habitats/terrestrial/fen.yaml | generated | fen |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | ENVO:00000232 | Observed terminal session 24907 exit 0; log SHA256 b89f70a5117b7276700f97628ccad9a302a662d34ecd0bfe29d9b85729c0346b. |
| Current overlay | passed | True | ENVO:00000232 | Observed terminal session 81041 exit 0; log SHA256 d0a3b1390900fd3c2bab181ae1ecb8c8b223757b66446cef5782e0c4ca086ebb. |
| Native current and historical comparison | passed | True | ENVO:00000232 | Observed terminal session 51950 exit 0; log SHA256 9d3ffefcd594f7bd6e62b3a5a831b225b112c739a65ef274dbf87cbade6bce49. |
| Private guarded synonym proposal | passed | False | ENVO:00000232 | Observed terminal session 11693 exit 0; private native proof SHA256 deb92eb3751db4b3f94de99d10bd01be77c769635a15ce6e5313f05c42921f8d. Maintained inputs unchanged. |
| Private proposed record strict validation | passed | False | ENVO:00000232 | Observed terminal session 1515 exit 0; log SHA256 0049981a78454a30eaa88c2f40e6f1a49ad5ff3cd44d5dd092d4d414aea93438. |
| Complete current quality gate | unavailable | True | ENVO:00000232 | Session 32292 remains live at the frozen base. No full-QC pass, maintained application or final review publication is claimed. |

## Scientific And Domain Assessments

### Canonical ecosystem, material split and strictly broader parent

identity: supported. Targets: ENVO:00000232.

The canonical owner denotes a fen ecosystem and retains its independent peatland parent. The soil-path concept is now a separate material; its definition independently supplies a peat-soil parent. The old exact GOLD exclusion alone is not the full account of the current source split.

### Native status, source counts and microbial association

provenance: supported. Targets: ENVO:00000232.

The sole remaining source concept has an ITEM review, supporting native REVIEWED status. Preserve the one TAXON assertion, PREGO score 4 and annotated-genome/isolate channel. Methanobacterium lacus is a source association, not an identified actor in the Loeb experiment. Later 159 biosamples and five triad samples are separate from the frozen zero-count GOLD inventory and no longer feed canonical fen.

### Source-scoped sodium-sulfate intervention

graph: supported. Targets: ENVO:00000232.

The two context edges identify a floating-fen component; the four treatment-response edges preserve the aquarium versus slurry distinction. Sodium co-addition, separate fen-site and laboratory replication, and parallel measured outcomes are explicit. No sulfate-ion-only effect, microbial guild selection or experimentally isolated methane-mediated sinking is asserted.

### Units, endpoint definitions and inference limits

quantity: supported. Targets: ENVO:00000232.

Original figure and table inspection confirms micromolar pore-water measurements. Reported methane concentrations of 1700 and 370 micromol/L are not production rates; the 275 micromol/L free-sulfide value is not a sulfate-reduction rate. The slurry slope over its linear phase is distinct from cumulative gas or field flux. Table 5 P=0.021 is pooled across soils and is not assigned to the fen contrast.

### Typed wetland synonym

consistency: concern. Targets: ENVO:00000232.

Fresh canonical ontology evidence contradicts EXACT_SYNONYM. A guarded source/item/old-value correction is scientifically and structurally supported, but the maintained record remains wrong until the native input row, history and regenerated outputs are applied and checked.

### Current local findings and remaining gates

completeness: unknown. Targets: ENVO:00000232.

The old parent finding is resolved in current local bytes; the new synonym finding is open. Graph support does not establish complete wetland coverage, exhaustive taxon validity or an available protein instance. Full current QC and native review persistence remain pending.

## Findings

### F1: Fen ecosystem inherits a soil-material superclass

major / resolved / confirmed; issue key: fen-ecosystem-has-peat-soil-parent.

Canonical fen no longer has a peat-soil parent. Subsequent native decisions and definition inputs un-merged GOLD.7aa9e7da9a as fen peat soil, leaving canonical fen with its reviewed PREGO source and independent peatland parent. This resolves the inspected ecosystem-to-material superclass defect locally; it is not a claim that all earlier acceptance details stayed unchanged.

Disposition: Canonical fen no longer has a peat-soil parent. Subsequent native decisions and definition inputs un-merged GOLD.7aa9e7da9a as fen peat soil, leaving canonical fen with its reviewed PREGO source and independent peatland parent. This resolves the inspected ecosystem-to-material superclass defect locally; it is not a claim that all earlier acceptance details stayed unchanged. Full gates and external issue disposition remain pending.

### F2: Broad wetland synonym is emitted as exact

major / open / confirmed; issue key: fen-wetland-ontology-synonym-scope.

Canonical ENVO:00000232 explicitly types wetland as a broad synonym. The current generated record promotes it to EXACT_SYNONYM, falsely implying identity equivalence. Use the guarded native correction table for this bounded instance; the existing global extraction issue remains separate.

## Recommended Actions And Acceptance Checks

### R1

After the frozen quality run and previously prepared application sequence, apply the reviewed guarded fen correction through the authoritative annotation table, append session history and regenerate through the native writer. Keep this proposal outside the exact eighteen-owner batch.

- Only ENVO:00000232 / ENVO / wetland / EXACT_SYNONYM changes to BROAD_SYNONYM.
- Both graph identities, eight nodes, six edges, source support and all unrelated native fields remain unchanged.
- The native derivation adds one ANNOTATION_CORRECTED event; append-only session history records the actual application.
- Inspect the forced canary and whole generated diff, then pass strict validation, reproduction, products, rendering and full QC before final applied disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fen.yaml; Whole current record, both complete graphs and all native history | supports | Current fen is EXACT/REVIEWED, retains only its peatland parent and one PREGO TAXON assertion, and has two graphs with eight nodes and six edges. Its ENVO wetland synonym remains EXACT_SYNONYM. |
| E2 | https://doi.org/10.1007/s10533-007-9135-x; Loeb 2007 original 14-page PDF; selected site, aquarium and slurry Methods and measured-endpoint Results reread; original Tables 1, 2, 4, 5 and Figures 4, 5, 6 visually inspected | supports | Four replicate aquaria or bottles per treatment used material called floating-fen soil from one Meuse oxbow. Sodium rose from 2 to 4 mM with sulfate from 0 to 1 mM. Lower aquarium methane concentration, higher free sulfide and lower raft height are separate from the lower potential methane-production slope in anoxic slurries. |
| E3 | .temp/soil-causal-20261210/fen-current-native-rows-98f7b6.json; decisions.tsv rows 1819/1951; term_requests.tsv row 726; label exclusion row 415; historical parent exclusion row 751; exact ontology, PREGO, GOLD and MIxS rows | supports | GOLD.7aa9e7da9a now denotes a separate fen-peat-soil material through an ungrounded decision and native definition. Only reviewed PREGO.84f0ae0641 feeds canonical fen. Local fen and medium peat soil have different MIxS roles. The old parent-exclusion notes describe the earlier merged state; current identity must be read from the complete inputs. |
| E4 | .temp/soil-causal-20261210/fen-current-bridge-98f7b6.json; Native 3218-record construction, complete selected projection and historical field comparison | supports | The current target is byte-identical to its native projection. Graphs, history, mapping status, source attestations and parents changed since the earlier review; remaining fields did not. |
| E5 | reviews/structured/20261210T130814Z-fen-parent-and-causal-audit/review.yaml; Whole predecessor, exact F1 and original graph/source-access limits | supports | The prior major finding concerned a material superclass on the canonical ecosystem. Its two proposed Loeb graphs are now present. Separate aquatic-source issues, alternate-study identity concerns and old access limitations are not resolved by this follow-up. |
| E6 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00000232; Complete selected OLS4 JSON response retrieved 2026-12-12; canonical nonobsolete ENVO:00000232; obo_synonym[0] | supports | The canonical fen term explicitly types wetland as hasBroadSynonym, with ADL:FTT provenance. This contradicts the current emitted exact scope. The validated original is locally registered; ingest exited 2 with publication pending. |
| E7 | .temp/soil-causal-20261210/fen-synonym-proposal-proof-98f7b6.json; Private full native build with one guarded annotation-correction row and validated writer output | supports | Exactly one of 3218 native documents changes: fen receives BROAD_SYNONYM for the exact ENVO/wetland item and one derived ANNOTATION_CORRECTED event. Both graphs and every other field are unchanged; 3217 other documents remain identical. |
| E8 | https://github.com/CultureBotAI/HabitatMech/issues/1249; Current open issue body read; native untyped synonym extraction and ConceptStore emission inspected | supports | The existing global issue tracks lost ontology synonym scope. This finding is a new bounded fen witness and does not claim to fix the extractor or all affected records. |

## Limits And Additional Notes

- Partial same-agent review. Full current QC remains live; this native-valid private draft is unsaved and assigns no completed-enrichment credit.
- Selected Loeb Methods and Results plus original tables and figures were reinspected. The earlier full-paper review is reused; raw experimental measurements were not independently reanalyzed.
- One author-identified floating-fen site is represented. Soil pore-water chemistry is not substituted for independent groundwater measurements or a universal fen condition.
- Compound sodium-sulfate treatment and laboratory replication limit mediator and landscape attribution. A pooled test is not a fen-specific P value.
- Fresh OLS evidence resolves this synonym scope only. It does not independently revalidate every ontology, NCBI taxon or wetland source boundary.
- The global synonym issue remains open. No issue was posted, commented on or closed; distinct aquatic-source historical findings remain outside this disposition.
- Two literature get attempts failed generically and do not establish remote absence. A selected public OLS response was subsequently acquired and validated; ingest session 82477 exited 2, preserving a verified local object with Drive publication pending.
- The previously retained Loeb original remains locally usable; its earlier pending registration is not newly claimed as shared. All user-designated local-only publications remain local.
- The synonym proposal is private and outside the exact eighteen-owner application sequence. Maintained inputs, HEAD and immutable prior reviews were not changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T113547Z-fen-current-graph-and-synonym-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Fen: applied experimental graphs and incorrect wetland synonym scope'
started_at: '2026-12-12T11:28:29.945511Z'
finished_at: '2026-12-12T11:35:47.925661Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source-by-source follow-up of the earlier audit,
    implemented graphs and intervening source split; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'The two current experimental graphs preserve six supported context or treatment-response
  edges. The prior material-parent defect is resolved locally after source un-merging.
  A new confirmed major annotation finding remains: wetland is emitted as an exact
  synonym although ENVO types it as broad. A guarded private correction changes only
  that annotation and derived history; it is not applied.'
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/fen.yaml
    sha256: 26329fdd69a5e25cf43d277c12f3cf01415ced22968855d1e21de4fd4bd3aeb2
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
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
  - path: data/habitats/aquatic/fen__a3c5fc09.yaml
    sha256: c5c86e83106bded8ffc3d6ce04cd450ad93c578824af1ca612d885bf51ce23f1
    role: context
  - path: data/habitats/terrestrial/fen.yaml
    sha256: 4a43b22d693e7b727fee19e9d9ed6e574e789c51e99c410656a383f2fa0556d6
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml
    sha256: 8614e8265b09596c6cb9e7c40ef19a3ea9471c5003bd42f6aec2bde13b7385e3
    role: context
  - path: reviews/structured/20261210T130814Z-fen-parent-and-causal-audit/review.yaml
    sha256: c48dd585cdb14bf321c022408d4147008d9174f29a792aef93abe5682fe9a8d9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000232
  path: data/habitats/terrestrial/fen.yaml
  label: fen
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or graph input
scope:
  description: Whole current canonical fen record, both graphs and all six edges,
    exact source and decision rows, prior finding and current typed ontology evidence.
  selection: Earlier graph-bearing soil-priority owner with an applied graph and changed
    source integration since its saved audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000232
  exclusions:
  - target: Separate aquatic Fen, fen peat soil, all other wetland records and global
      synonym-extraction repair
    reason: Their source identities or shared implementation provide context; this
      record assessment does not replace their scientific reviews or resolve the whole
      global issue.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/fen.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Observed terminal session 24907 exit 0; log SHA256 b89f70a5117b7276700f97628ccad9a302a662d34ecd0bfe29d9b85729c0346b.
- check_id: C2
  name: Current overlay
  command: just validate-causal curation/causal_graphs/fen.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Observed terminal session 81041 exit 0; log SHA256 d0a3b1390900fd3c2bab181ae1ecb8c8b223757b66446cef5782e0c4ca086ebb.
- check_id: C3
  name: Native current and historical comparison
  command: uv run python .temp/soil-causal-20261210/bridge_fen_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Observed terminal session 51950 exit 0; log SHA256 9d3ffefcd594f7bd6e62b3a5a831b225b112c739a65ef274dbf87cbade6bce49.
- check_id: C4
  name: Private guarded synonym proposal
  command: uv run python .temp/soil-causal-20261210/prepare_fen_synonym_proposal_98.py
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Observed terminal session 11693 exit 0; private native proof SHA256 deb92eb3751db4b3f94de99d10bd01be77c769635a15ce6e5313f05c42921f8d.
    Maintained inputs unchanged.
- check_id: C5
  name: Private proposed record strict validation
  command: just validate-strict .temp/soil-causal-20261210/fen-synonym-proposal/fen.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Observed terminal session 1515 exit 0; log SHA256 0049981a78454a30eaa88c2f40e6f1a49ad5ff3cd44d5dd092d4d414aea93438.
- check_id: C6
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000232
  summary: Session 32292 remains live at the frozen base. No full-QC pass, maintained
    application or final review publication is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fen.yaml
  locator: Whole current record, both complete graphs and all native history
  summary: Current fen is EXACT/REVIEWED, retains only its peatland parent and one
    PREGO TAXON assertion, and has two graphs with eight nodes and six edges. Its
    ENVO wetland synonym remains EXACT_SYNONYM.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: 4a43b22d693e7b727fee19e9d9ed6e574e789c51e99c410656a383f2fa0556d6
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-007-9135-x
  locator: Loeb 2007 original 14-page PDF; selected site, aquarium and slurry Methods
    and measured-endpoint Results reread; original Tables 1, 2, 4, 5 and Figures 4,
    5, 6 visually inspected
  summary: Four replicate aquaria or bottles per treatment used material called floating-fen
    soil from one Meuse oxbow. Sodium rose from 2 to 4 mM with sulfate from 0 to 1
    mM. Lower aquarium methane concentration, higher free sulfide and lower raft height
    are separate from the lower potential methane-production slope in anoxic slurries.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: b148c75cca0c0492a08839ac01e230adc1c1f3d4c4e106e3c186df1846a13576
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/fen-current-native-rows-98f7b6.json
  locator: decisions.tsv rows 1819/1951; term_requests.tsv row 726; label exclusion
    row 415; historical parent exclusion row 751; exact ontology, PREGO, GOLD and
    MIxS rows
  summary: GOLD.7aa9e7da9a now denotes a separate fen-peat-soil material through an
    ungrounded decision and native definition. Only reviewed PREGO.84f0ae0641 feeds
    canonical fen. Local fen and medium peat soil have different MIxS roles. The old
    parent-exclusion notes describe the earlier merged state; current identity must
    be read from the complete inputs.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: 16043c23e8ef5144c219e73ab8022947e66800d1149450855b4f46a3213b021c
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/fen-current-bridge-98f7b6.json
  locator: Native 3218-record construction, complete selected projection and historical
    field comparison
  summary: The current target is byte-identical to its native projection. Graphs,
    history, mapping status, source attestations and parents changed since the earlier
    review; remaining fields did not.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: 87b83f6954ce2a4701842dfb662262d46fda55f1d6218d609f28085d8bf7c80b
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261210T130814Z-fen-parent-and-causal-audit/review.yaml
  locator: Whole predecessor, exact F1 and original graph/source-access limits
  summary: The prior major finding concerned a material superclass on the canonical
    ecosystem. Its two proposed Loeb graphs are now present. Separate aquatic-source
    issues, alternate-study identity concerns and old access limitations are not resolved
    by this follow-up.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: c48dd585cdb14bf321c022408d4147008d9174f29a792aef93abe5682fe9a8d9
- evidence_id: E6
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00000232
  locator: Complete selected OLS4 JSON response retrieved 2026-12-12; canonical nonobsolete
    ENVO:00000232; obo_synonym[0]
  summary: The canonical fen term explicitly types wetland as hasBroadSynonym, with
    ADL:FTT provenance. This contradicts the current emitted exact scope. The validated
    original is locally registered; ingest exited 2 with publication pending.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: d05918cf5f5adffb8d832b0e07e281e06db1c514c0b6022616640f999d6ca3c9
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/fen-synonym-proposal-proof-98f7b6.json
  locator: Private full native build with one guarded annotation-correction row and
    validated writer output
  summary: 'Exactly one of 3218 native documents changes: fen receives BROAD_SYNONYM
    for the exact ENVO/wetland item and one derived ANNOTATION_CORRECTED event. Both
    graphs and every other field are unchanged; 3217 other documents remain identical.'
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
  snapshot_sha256: deb92eb3751db4b3f94de99d10bd01be77c769635a15ce6e5313f05c42921f8d
- evidence_id: E8
  kind: record_content
  reference: https://github.com/CultureBotAI/HabitatMech/issues/1249
  locator: Current open issue body read; native untyped synonym extraction and ConceptStore
    emission inspected
  summary: The existing global issue tracks lost ontology synonym scope. This finding
    is a new bounded fen witness and does not claim to fix the extractor or all affected
    records.
  accessed_at: '2026-12-12T11:35:47.925661Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Canonical ecosystem, material split and strictly broader parent
  outcome: supported
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: The canonical owner denotes a fen ecosystem and retains its independent
    peatland parent. The soil-path concept is now a separate material; its definition
    independently supplies a peat-soil parent. The old exact GOLD exclusion alone
    is not the full account of the current source split.
- assessment_id: A2
  area: provenance
  topic: Native status, source counts and microbial association
  outcome: supported
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The sole remaining source concept has an ITEM review, supporting native
    REVIEWED status. Preserve the one TAXON assertion, PREGO score 4 and annotated-genome/isolate
    channel. Methanobacterium lacus is a source association, not an identified actor
    in the Loeb experiment. Later 159 biosamples and five triad samples are separate
    from the frozen zero-count GOLD inventory and no longer feed canonical fen.
- assessment_id: A3
  area: graph
  topic: Source-scoped sodium-sulfate intervention
  outcome: supported
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The two context edges identify a floating-fen component; the four treatment-response
    edges preserve the aquarium versus slurry distinction. Sodium co-addition, separate
    fen-site and laboratory replication, and parallel measured outcomes are explicit.
    No sulfate-ion-only effect, microbial guild selection or experimentally isolated
    methane-mediated sinking is asserted.
- assessment_id: A4
  area: quantity
  topic: Units, endpoint definitions and inference limits
  outcome: supported
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E2
  summary: Original figure and table inspection confirms micromolar pore-water measurements.
    Reported methane concentrations of 1700 and 370 micromol/L are not production
    rates; the 275 micromol/L free-sulfide value is not a sulfate-reduction rate.
    The slurry slope over its linear phase is distinct from cumulative gas or field
    flux. Table 5 P=0.021 is pooled across soils and is not assigned to the fen contrast.
- assessment_id: A5
  area: consistency
  topic: Typed wetland synonym
  outcome: concern
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E3
  - E6
  - E7
  - E8
  summary: Fresh canonical ontology evidence contradicts EXACT_SYNONYM. A guarded
    source/item/old-value correction is scientifically and structurally supported,
    but the maintained record remains wrong until the native input row, history and
    regenerated outputs are applied and checked.
- assessment_id: A6
  area: completeness
  topic: Current local findings and remaining gates
  outcome: unknown
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E4
  - E5
  - E7
  summary: The old parent finding is resolved in current local bytes; the new synonym
    finding is open. Graph support does not establish complete wetland coverage, exhaustive
    taxon validity or an available protein instance. Full current QC and native review
    persistence remain pending.
findings:
- finding_id: F1
  issue_key: fen-ecosystem-has-peat-soil-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Fen ecosystem inherits a soil-material superclass
  description: Canonical fen no longer has a peat-soil parent. Subsequent native decisions
    and definition inputs un-merged GOLD.7aa9e7da9a as fen peat soil, leaving canonical
    fen with its reviewed PREGO source and independent peatland parent. This resolves
    the inspected ecosystem-to-material superclass defect locally; it is not a claim
    that all earlier acceptance details stayed unchanged.
  target_ids:
  - ENVO:00000232
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2391
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T130814Z-fen-parent-and-causal-audit
    finding_id: F1
  disposition_reason: Canonical fen no longer has a peat-soil parent. Subsequent native
    decisions and definition inputs un-merged GOLD.7aa9e7da9a as fen peat soil, leaving
    canonical fen with its reviewed PREGO source and independent peatland parent.
    This resolves the inspected ecosystem-to-material superclass defect locally; it
    is not a claim that all earlier acceptance details stayed unchanged. Full gates
    and external issue disposition remain pending.
- finding_id: F2
  issue_key: fen-wetland-ontology-synonym-scope
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Broad wetland synonym is emitted as exact
  description: Canonical ENVO:00000232 explicitly types wetland as a broad synonym.
    The current generated record promotes it to EXACT_SYNONYM, falsely implying identity
    equivalence. Use the guarded native correction table for this bounded instance;
    the existing global extraction issue remains separate.
  target_ids:
  - ENVO:00000232
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E3
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded exact record/source/text/old-value annotation correction
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
actions:
- action_id: R1
  description: After the frozen quality run and previously prepared application sequence,
    apply the reviewed guarded fen correction through the authoritative annotation
    table, append session history and regenerate through the native writer. Keep this
    proposal outside the exact eighteen-owner batch.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000232
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded exact record/source/text/old-value annotation correction
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Only ENVO:00000232 / ENVO / wetland / EXACT_SYNONYM changes to BROAD_SYNONYM.
  - Both graph identities, eight nodes, six edges, source support and all unrelated
    native fields remain unchanged.
  - The native derivation adds one ANNOTATION_CORRECTED event; append-only session
    history records the actual application.
  - Inspect the forced canary and whole generated diff, then pass strict validation,
    reproduction, products, rendering and full QC before final applied disposition.
limitations:
- Partial same-agent review. Full current QC remains live; this native-valid private
  draft is unsaved and assigns no completed-enrichment credit.
- Selected Loeb Methods and Results plus original tables and figures were reinspected.
  The earlier full-paper review is reused; raw experimental measurements were not
  independently reanalyzed.
- One author-identified floating-fen site is represented. Soil pore-water chemistry
  is not substituted for independent groundwater measurements or a universal fen condition.
- Compound sodium-sulfate treatment and laboratory replication limit mediator and
  landscape attribution. A pooled test is not a fen-specific P value.
- Fresh OLS evidence resolves this synonym scope only. It does not independently revalidate
  every ontology, NCBI taxon or wetland source boundary.
- The global synonym issue remains open. No issue was posted, commented on or closed;
  distinct aquatic-source historical findings remain outside this disposition.
- Two literature get attempts failed generically and do not establish remote absence.
  A selected public OLS response was subsequently acquired and validated; ingest session
  82477 exited 2, preserving a verified local object with Drive publication pending.
- The previously retained Loeb original remains locally usable; its earlier pending
  registration is not newly claimed as shared. All user-designated local-only publications
  remain local.
- The synonym proposal is private and outside the exact eighteen-owner application
  sequence. Maintained inputs, HEAD and immutable prior reviews were not changed.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T130814Z-fen-parent-and-causal-audit
  relationship: Current applied follow-up of the exact parent finding and prospective
    graph assessment, with a new scoped synonym finding.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2391
- https://github.com/CultureBotAI/HabitatMech/issues/1249
```
