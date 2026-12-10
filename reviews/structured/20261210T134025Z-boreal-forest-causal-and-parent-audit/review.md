# Boreal forest: causal scope, genomic examples and material parents

- Review: 20261210T134025Z-boreal-forest-causal-and-parent-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T13:35:38Z
- Finished UTC: 2026-12-10T13:40:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three confirmed major findings: causal evidence conflation, mis-scoped genomic protein examples and two invalid material-parent contributions. A private five-edge replacement validates but remains unapplied.

## Scope And Provenance

Whole biome record and authoritative overlay inspected, with exact source contributions, pinned ontology definitions and selected primary evidence checked.

Selection: Soil-priority causal curation: inspect the existing boreal-forest humus graph after the forest-soil review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75cc9eeba893ea0d365548fff90c1d3e9d372555.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000250 | data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml | generated | subpolar coniferous forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record strict validation | passed | True | ENVO:01000250 | One current file scanned; zero errors. Structural validity does not resolve scientific findings. |
| Private overlay schema | passed | False | ENVO:01000250 | One five-edge candidate validates, including all three preserved protein identities. |
| Private overlay owner integrity | passed | False | ENVO:01000250 | One private overlay and graph validate against the live owner. |
| Final offline quality gates | unavailable | True | ENVO:01000250 | Full QC remains active on unchanged committed inputs. No terminal full-QC pass exists. Retained-base tag publication awaits explicit approval. |

## Scientific And Domain Assessments

### Biome identity and source roles

identity: supported. Targets: ENVO:01000250.

Preserve current biome identity, explicit mapping decisions and independent source assertions.

### Intervention, association and protein scope

graph: concern. Targets: ENVO:01000250.

Current graph conflates distinct evidence types; the private candidate separates transcript detection, genomic family examples and the short-term compound intervention.

### Strictly broader parents

grounding: concern. Targets: ENVO:01000250.

Two GOLD sources add the same soil-material parent. Both require guarded exclusion, while independent biome parents remain.

### Unresolved coverage and access limits

provenance: concern. Targets: ENVO:01000250.

Existing taxon findings and incomplete source access prevent a claim of whole-record scientific completion.

## Findings

### F1: Protein-specific causal claims exceed the experiments

major / open / confirmed; issue key: boreal-causal-evidence-conflation.

Replace the composite carbon-stock and mineral-weathering chain with measured, site-scoped endpoints. Keep carbon-stock association and community-level weathering evidence distinct from an isolated enzyme mechanism.

### F2: Genomic fragment examples are conflated with soil transcripts

major / open / confirmed; issue key: boreal-genomic-fragments-misdescribed-as-humus-sequences.

Retain K7RT95, K7R7Q1 and K7R0E4 as exact family examples, annotate their 77-residue sporocarp-genomic origin, and distinguish them from field mRNA detection.

### F3: Two source paths add a material superclass to a biome

major / open / confirmed; issue key: boreal-biome-has-soil-material-parent.

Exclude both guarded GOLD parent contributions to soil while preserving the two independent biome parents, current identity decisions and original source counts/units.

## Recommended Actions And Acceptance Checks

### R1

Apply evidence-scoped overlay correction and both guarded parent exclusions, append native history, inspect forced canaries and regenerate through the native writer.

- Retain all three exact protein identities, sequence lengths and CRC64 values, with genomic-fragment scope.
- No direct enzyme-caused 33 percent carbon-storage or mineral-weathering assertion remains.
- Only the two exact GOLD soil-parent contributions are excluded; both ontology biome parents remain.
- Source counts, units, 25 ranked associations, identity decisions and native status are preserved.
- Append native history; forced canary, overlay/strict validation, reproduction, ontology correspondence, rendered site/map and full QC must pass before final scientific completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml; Whole record, four-edge graph, all three protein examples, 25 ranked taxon associations and history | supports | The biome record has two GOLD attestations with one and three ORGANISM assertions, and 1748 PREGO TAXON associations with 25 ranked examples. Soil is included alongside two biome parents. Existing mapping decisions and native EXACT/REVIEWED status are preserved. |
| E2 | curation/causal_graphs/subpolar_coniferous_forest_biome.yaml; All maintained nodes, edges, evidence and append-only overlay history | supports | The graph merges field transcript detection, genomic fragments, nitrogen treatments, carbon-stock association and mineral weathering into protein-specific causal assertions. The 33% carbon-stock difference is stated as an enzyme effect. |
| E3 | https://doi.org/10.1111/nph.12791; Original PDF Methods, Results, relevant Discussion, Tables 1–3; original Figures 1 and 4 visually inspected | supports | Pine-site ammonium-sulfate plots were compared with potassium-sulfate controls after two days; potential extractable activity and extractable ammonium are measured endpoints. Six field transcripts came from two selected pine samples. Sporocarp genomic references JX467501–JX467532 differ from humus transcripts JX467495–JX467500. These observations do not quantify transcriptional repression or isolate a protein-specific carbon flux. |
| E4 | https://doi.org/10.1111/ele.13746; Publisher Methods, Results and Discussion; original PDF DOI/title/license checked | supports | The 33% carbon-stock difference is an adjusted observational association across 173 older forest stands. The authors explicitly retain reverse causation and unmeasured confounding as alternatives. It does not establish a Cortinarius-enzyme causal effect. |
| E5 | https://doi.org/10.1111/nph.19260; Publisher full-text Methods, Results and Discussion; legal PDF access attempts | supports | Mahmood et al., published online 2023 and in 2024, manipulate reconstructed podzol horizon proportions and examine indigenous fungal communities. This does not identify a Cortinarius peroxidase as the mediator of mineral weathering. Full original PDF acquisition was unsuccessful; provider extraction supplies the inspected text. |
| E6 | https://rest.uniprot.org/uniprotkb/K7RT95.json; Current original responses for K7RT95, K7R7Q1 and K7R0E4; EMBL cross-references and fragment flags | supports | All three active unreviewed entries retain taxon 165390, length 77 and their original CRC64 values. Their EMBL records are genomic DNA from specimen AT2005097, corresponding to the paper sporocarp sequence range. They are retained as family examples with corrected scope. |
| E7 | src/habitatmech/seed.py; Native ingest_gold with current committed decisions, ontology and guarded exclusions | supports | Both GOLD.a653b66a73 and GOLD.ea3d4d5d10 resolve to the biome and independently contribute the soil parent. The raw three/one organism counts are separate from 106 path biosamples and 77 triad-annotated samples. Medium forest-soil evidence is contextual, not automatic biome identity. |
| E8 | data/raw/ontology_terms.tsv; Exact biome and soil definitions plus ontology_subclass_edges.tsv | supports | Soil is an environmental material, not a superclass of the biome. The two ontology parents are coniferous forest biome and subpolar biome. Preserve them while excluding the two exact GOLD context-parent contributions. |
| E9 | https://github.com/CultureBotAI/HabitatMech/issues/2306; Current open issue body and matching ranked PREGO taxon 115561 | context_only | A separate open taxon-identifier audit lists this record and an older pinned-taxdump merge of 115561 into 44935. The graph correction does not resolve or freshly re-audit that source-identifier backlog. |
| E10 | https://doi.org/10.1016/j.scitotenv.2024.170741; Verified citation/abstract, indexed Methods fragments and preserved failed retrieval attempts | context_only | Full Forsmark 2024 scientific assessment remains unfinished. Native/public repository requests failed, the former institutional PDF redirects, and the configured Elsevier route did not resolve. No new edge depends on an assumed full-text result. |

## Limits And Additional Notes

- Private partial self-review; maintained science inputs are unchanged at this observation.
- Pine-site nitrogen intervention substitutes ammonium for potassium; sulfate matching does not hold potassium constant.
- Selected transcripts do not quantify expression prevalence, nitrogen repression or the activity of each genomic protein example.
- The 173-stand carbon-stock analysis is observational.
- Forsmark 2024 full-text access and the separate open taxon-identifier issue 2306 remain unresolved.
- Original sources are preserved in durable private staging; individual library receipts determine pending/shared state. No blanket publication claim is made.
- Required full QC and retained-base publication are unfinished.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T134025Z-boreal-forest-causal-and-parent-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Boreal forest: causal scope, genomic examples and material parents'
started_at: '2026-12-10T13:35:38Z'
finished_at: '2026-12-10T13:40:25Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and evidence assessment by the curation agent;
    no independent endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Three confirmed major findings: causal evidence conflation, mis-scoped genomic
  protein examples and two invalid material-parent contributions. A private five-edge
  replacement validates but remains unapplied.'
source:
  git_revision: 75cc9eeba893ea0d365548fff90c1d3e9d372555
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    sha256: d4cd5ed5801ab292755f9a57a94c0842ff30ef2deb9aede4fdf2625554c38126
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
  - path: data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
    sha256: 819e38f0cbdf174add9f632c634800af0465df03398240618224c927dea1ae09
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:01000250
  path: data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
  label: subpolar coniferous forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native harmonization and generated-record writer
scope:
  description: Whole biome record and authoritative overlay inspected, with exact
    source contributions, pinned ontology definitions and selected primary evidence
    checked.
  selection: 'Soil-priority causal curation: inspect the existing boreal-forest humus
    graph after the forest-soil review.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000250
  exclusions:
  - target: Full PREGO taxon-identifier refresh
    reason: The 25 emitted associations were read; the separate open taxon issue 2306
      is retained and not resolved by graph curation.
  - target: Forsmark 2024 complete mechanistic assessment
    reason: Full text remains unavailable through the attempted routes; no prospective
      edge depends on uninspected Methods or Results.
checks:
- check_id: C1
  name: Current record strict validation
  command: just validate-strict data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000250
  summary: One current file scanned; zero errors. Structural validity does not resolve
    scientific findings.
- check_id: C2
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/boreal-next-drafts/subpolar_coniferous_forest_biome.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:01000250
  summary: One five-edge candidate validates, including all three preserved protein
    identities.
- check_id: C3
  name: Private overlay owner integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/boreal-next-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:01000250
  summary: One private overlay and graph validate against the live owner.
- check_id: C4
  name: Final offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000250
  summary: Full QC remains active on unchanged committed inputs. No terminal full-QC
    pass exists. Retained-base tag publication awaits explicit approval.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/subpolar_coniferous_forest_biome.yaml
  locator: Whole record, four-edge graph, all three protein examples, 25 ranked taxon
    associations and history
  summary: The biome record has two GOLD attestations with one and three ORGANISM
    assertions, and 1748 PREGO TAXON associations with 25 ranked examples. Soil is
    included alongside two biome parents. Existing mapping decisions and native EXACT/REVIEWED
    status are preserved.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
  locator: All maintained nodes, edges, evidence and append-only overlay history
  summary: The graph merges field transcript detection, genomic fragments, nitrogen
    treatments, carbon-stock association and mineral weathering into protein-specific
    causal assertions. The 33% carbon-stock difference is stated as an enzyme effect.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.12791
  locator: Original PDF Methods, Results, relevant Discussion, Tables 1–3; original
    Figures 1 and 4 visually inspected
  summary: Pine-site ammonium-sulfate plots were compared with potassium-sulfate controls
    after two days; potential extractable activity and extractable ammonium are measured
    endpoints. Six field transcripts came from two selected pine samples. Sporocarp
    genomic references JX467501–JX467532 differ from humus transcripts JX467495–JX467500.
    These observations do not quantify transcriptional repression or isolate a protein-specific
    carbon flux.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
  snapshot_sha256: 5f78f047c811441fe9363e5a193f0ee30f34db878a185318c571db0af4db6002
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/ele.13746
  locator: Publisher Methods, Results and Discussion; original PDF DOI/title/license
    checked
  summary: The 33% carbon-stock difference is an adjusted observational association
    across 173 older forest stands. The authors explicitly retain reverse causation
    and unmeasured confounding as alternatives. It does not establish a Cortinarius-enzyme
    causal effect.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
  snapshot_sha256: 33a701e04cc07f2cbc135a32d77edfcf724244550d2eb41236db7d33998b8911
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/nph.19260
  locator: Publisher full-text Methods, Results and Discussion; legal PDF access attempts
  summary: Mahmood et al., published online 2023 and in 2024, manipulate reconstructed
    podzol horizon proportions and examine indigenous fungal communities. This does
    not identify a Cortinarius peroxidase as the mediator of mineral weathering. Full
    original PDF acquisition was unsuccessful; provider extraction supplies the inspected
    text.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
  snapshot_sha256: 4592fbf9e6fea75f4f7ec841b6bc9bb938cdee42796bacb2d87c38a740bd81e0
- evidence_id: E6
  kind: authority
  reference: https://rest.uniprot.org/uniprotkb/K7RT95.json
  locator: Current original responses for K7RT95, K7R7Q1 and K7R0E4; EMBL cross-references
    and fragment flags
  summary: All three active unreviewed entries retain taxon 165390, length 77 and
    their original CRC64 values. Their EMBL records are genomic DNA from specimen
    AT2005097, corresponding to the paper sporocarp sequence range. They are retained
    as family examples with corrected scope.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
  snapshot_sha256: 5da2086a401c02e1bfea5a4208dbc0a056a5093fd953a705fd2c0c2ae3df3e7c
- evidence_id: E7
  kind: record_content
  reference: src/habitatmech/seed.py
  locator: Native ingest_gold with current committed decisions, ontology and guarded
    exclusions
  summary: Both GOLD.a653b66a73 and GOLD.ea3d4d5d10 resolve to the biome and independently
    contribute the soil parent. The raw three/one organism counts are separate from
    106 path biosamples and 77 triad-annotated samples. Medium forest-soil evidence
    is contextual, not automatic biome identity.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
  snapshot_sha256: 7f229972fcb5e06e78c16946fdba38ab9f14c834f545adf4deba4613f0dc1bc9
- evidence_id: E8
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Exact biome and soil definitions plus ontology_subclass_edges.tsv
  summary: Soil is an environmental material, not a superclass of the biome. The two
    ontology parents are coniferous forest biome and subpolar biome. Preserve them
    while excluding the two exact GOLD context-parent contributions.
  accessed_at: '2026-12-10T13:40:25Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2306
  locator: Current open issue body and matching ranked PREGO taxon 115561
  summary: A separate open taxon-identifier audit lists this record and an older pinned-taxdump
    merge of 115561 into 44935. The graph correction does not resolve or freshly re-audit
    that source-identifier backlog.
  accessed_at: '2026-12-10T13:40:25Z'
  support: context_only
  snapshot_sha256: 345c210c1dbb3b6e481efd8ecc2805530f6a1303e1125b841af0fce39e8cc53c
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2024.170741
  locator: Verified citation/abstract, indexed Methods fragments and preserved failed
    retrieval attempts
  summary: Full Forsmark 2024 scientific assessment remains unfinished. Native/public
    repository requests failed, the former institutional PDF redirects, and the configured
    Elsevier route did not resolve. No new edge depends on an assumed full-text result.
  accessed_at: '2026-12-10T13:40:25Z'
  support: context_only
  snapshot_sha256: b1ee0aa28fbc898133b52843d639a891542b135f97172abdf8c4a71ff9106f69
assessments:
- assessment_id: A1
  area: identity
  topic: Biome identity and source roles
  outcome: supported
  summary: Preserve current biome identity, explicit mapping decisions and independent
    source assertions.
  target_ids:
  - ENVO:01000250
  evidence_ids:
  - E1
  - E7
  - E8
- assessment_id: A2
  area: graph
  topic: Intervention, association and protein scope
  outcome: concern
  summary: Current graph conflates distinct evidence types; the private candidate
    separates transcript detection, genomic family examples and the short-term compound
    intervention.
  target_ids:
  - ENVO:01000250
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  - E6
- assessment_id: A3
  area: grounding
  topic: Strictly broader parents
  outcome: concern
  summary: Two GOLD sources add the same soil-material parent. Both require guarded
    exclusion, while independent biome parents remain.
  target_ids:
  - ENVO:01000250
  evidence_ids:
  - E7
  - E8
- assessment_id: A4
  area: provenance
  topic: Unresolved coverage and access limits
  outcome: concern
  summary: Existing taxon findings and incomplete source access prevent a claim of
    whole-record scientific completion.
  target_ids:
  - ENVO:01000250
  evidence_ids:
  - E9
  - E10
findings:
- finding_id: F1
  issue_key: boreal-causal-evidence-conflation
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Protein-specific causal claims exceed the experiments
  description: Replace the composite carbon-stock and mineral-weathering chain with
    measured, site-scoped endpoints. Keep carbon-stock association and community-level
    weathering evidence distinct from an isolated enzyme mechanism.
  target_ids:
  - ENVO:01000250
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2393
- finding_id: F2
  issue_key: boreal-genomic-fragments-misdescribed-as-humus-sequences
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Genomic fragment examples are conflated with soil transcripts
  description: Retain K7RT95, K7R7Q1 and K7R0E4 as exact family examples, annotate
    their 77-residue sporocarp-genomic origin, and distinguish them from field mRNA
    detection.
  target_ids:
  - ENVO:01000250
  field_paths:
  - causal_graphs.nodes.protein_examples
  evidence_ids:
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2393
- finding_id: F3
  issue_key: boreal-biome-has-soil-material-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Two source paths add a material superclass to a biome
  description: Exclude both guarded GOLD parent contributions to soil while preserving
    the two independent biome parents, current identity decisions and original source
    counts/units.
  target_ids:
  - ENVO:01000250
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2393
actions:
- action_id: R1
  description: Apply evidence-scoped overlay correction and both guarded parent exclusions,
    append native history, inspect forced canaries and regenerate through the native
    writer.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:01000250
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subpolar_coniferous_forest_biome.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native harmonization and generated-record writer
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Retain all three exact protein identities, sequence lengths and CRC64 values,
    with genomic-fragment scope.
  - No direct enzyme-caused 33 percent carbon-storage or mineral-weathering assertion
    remains.
  - Only the two exact GOLD soil-parent contributions are excluded; both ontology
    biome parents remain.
  - Source counts, units, 25 ranked associations, identity decisions and native status
    are preserved.
  - Append native history; forced canary, overlay/strict validation, reproduction,
    ontology correspondence, rendered site/map and full QC must pass before final
    scientific completion.
limitations:
- Private partial self-review; maintained science inputs are unchanged at this observation.
- Pine-site nitrogen intervention substitutes ammonium for potassium; sulfate matching
  does not hold potassium constant.
- Selected transcripts do not quantify expression prevalence, nitrogen repression
  or the activity of each genomic protein example.
- The 173-stand carbon-stock analysis is observational.
- Forsmark 2024 full-text access and the separate open taxon-identifier issue 2306
  remain unresolved.
- Original sources are preserved in durable private staging; individual library receipts
  determine pending/shared state. No blanket publication claim is made.
- Required full QC and retained-base publication are unfinished.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2393
- https://github.com/CultureBotAI/HabitatMech/issues/2306
```
