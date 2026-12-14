# Honey: two conditional assay responses and source-parent correction

- Review: 20261213T141239Z-honey-perturbation-and-parent-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T14:06:05.232039Z
- Finished UTC: 2026-12-13T14:12:39.474525Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two private graphs preserve different treatment responses in the tested honey types and challenge strains. One source-parent exclusion corrects the material-versus-habitation relation. No maintained changes are applied.

## Scope And Provenance

One BTO honey record resolved from GOLD and PREGO, with two narrower material-assay examples.

Selection: BTO:0000605 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0000605 | data/habitats/terrestrial/honey.yaml | generated | honey |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | BTO:0000605 | Actual exit zero; log SHA256 1d67fda7ddb41db5590c8be3f16235a088d0e7ed72a988e21479f03dd72e0ce0. |
| Focused native validation: overlay | passed | True | BTO:0000605 | Actual exit zero; log SHA256 ca7a99c4d7ab1e28ac37a038854fbdd4c98e9c4a7dfdb409f38b34a352471384. |
| Focused native validation: projection-strict | passed | True | BTO:0000605 | Actual exit zero; log SHA256 bb9a1c330636ea381c261202029ca5f5ab256eab493074eb2a10c3f0c25b3ae1. |
| Actual application and full acceptance | unavailable | True | BTO:0000605 | Actual graph event, native histories, maintained canary, regeneration, evidence/ontology/product checks and fresh full QC remain outstanding. |

## Scientific And Domain Assessments

### Merged material identity

identity: supported. Targets: BTO:0000605.

Both source concepts resolve to honey material. Preserve BTO identity, native definition, authored mapping decisions and source synonyms. The selected experimental honeys are examples within the material class, not replacement identities.

### Distinct conditional responses

graph: supported. Targets: BTO:0000605.

Represent two graphs with separate treatment, challenge-strain and exposure-time scopes. Each has one material-context edge and one observed response edge. Enzyme treatment is an experimental factor rather than an unverified protein instance.

### Endpoint, replication and transport limits

evidence: supported. Targets: BTO:0000605.

The endpoint is loss of culturability. Independent incubations and duplicate plating are not independent honey lots. No new numerical effect estimate, sequence identity, native community mechanism or clinical conclusion is inferred.

### Nest context versus material superclass

consistency: concern. Targets: BTO:0000605.

Exclude only the exact GOLD contribution keyed by source concept GOLD.8932cadbbe. This removes the erroneous insect-nest parent without erasing independent hierarchy evidence or changing the canonical BTO owner.

### Counts, PREGO associations and source lifecycle

provenance: supported. Targets: BTO:0000605.

Distinct source units, PREGO score and rank/candidate-pool semantics are preserved. The experimental challenge strains are not assigned as honey residents or as the mechanism of the three PREGO-associated taxa. REVIEWED retains its ITEM-mapping meaning.

### Outstanding application and external validation

completeness: concern. Targets: BTO:0000605.

The private proposal is technically validated and scientifically scoped. Canonical persistence, actual history/events, application and full acceptance remain outstanding. Fresh external BTO/taxon resolution remains unverified. The source is preserved locally; the attempted library registration failed with exit 1, without verified import or publication.

## Findings

### F1: Supported assay responses remain private

minor / open / confirmed; issue key: honey-conditional-perturbation-graphs-missing.

The maintained honey record lacks the two scoped treatment-response graphs.

### F2: Honey inherits a habitation as a superclass

major / open / confirmed; issue key: honey-insect-nest-context-parent.

The GOLD containing-nest contribution is not a strictly broader material identity.

## Recommended Actions And Acceptance Checks

### R1

After acceptance of the frozen 53-owner batch, apply the honey overlay and exact GOLD parent exclusion.

- Refresh input hashes and finding heads; save the native scientific review against its verified Git base before application.
- Apply two graphs and one exact parent exclusion; preserve both source concepts, BTO identity, existing decisions, taxa, scores, counts and synonyms.
- Record one actual graph-curation event and two append-only native histories with exact slug honey: one CREATE for the overlay and one EDIT for the parent correction.
- Validate overlays, force and read the whole canary, regenerate without pruning, inspect all differences and run required evidence, ontology, product, corpus and full QC gates.
- Commit accepted changes and save an applied follow-up before resolving F1-F2. Preserve the observed literature registration failure and local source provenance; do not report the article shared without a verified publication receipt.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/honey.yaml; Complete current YAML | supports | EXACT/REVIEWED BTO honey record with GOLD/PREGO attestations, two source synonyms, three ranked PREGO taxon associations and an insect-nest parent; no graph. |
| E2 | .temp/soil-causal-20261210/honey-native-context.json; Eighteen selected rows in fourteen native tables; hidden/ignored-inclusive owner/path archive search | supports | Two ITEM decisions support the merged identity. GOLD has two ORGANISM assertions; PREGO has three TAXON associations and score 3. Separate inventories contain seven BioSamples, three triad samples in one study and five study rows. These units are not summed. |
| E3 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0017709; Honey, liquid assay and neutralization Methods; Results and Figures3-4 captions; Discussion | supports | The inspected main article supports separate within-honey perturbations and warns against transferring activity between honey types or bacterial species. The selected endpoints are recovery of culturable challenge bacteria. |
| E4 | data/habitats/terrestrial/insects_nest.yaml; Complete parent record and native BTO honey term row | supports | The parent denotes a constructed habitation. Honey denotes bee-produced material. Containment in a nest does not establish a material superclass. |
| E5 | .temp/soil-causal-20261210/honey-kwakman2011-projection-proof-v2.json; Whole candidate, v2 projection, diff and exact GOLD-source exclusion | supports | All three focused validators pass. Exactly the honey concept changes; 3,217 other complete concepts are unchanged. Identity, source data, taxa, synonyms, mapping status and existing decision dates remain intact. |
| E6 | .temp/soil-causal-20261210/honey-kwakman2011-private-v2/source-reading.json; Source-reading scope and initial library results | supports | Main text and figure captions were read, but figure pixels, Table1 body and raw data were not. The exact DOI catalog query was empty and get failed generically. This receipt predates the subsequent original acquisition. |
| E7 | .temp/soil-causal-20261210/kwakman2011-plos-original.html; Validated original publisher HTML; identity, body and CC BY notice | supports | The selected original was preserved locally with verified DOI, title, complete HTML ending and matching license notice. The subsequent literature ingest command ended with exit 1 and a generic failure; neither durable library import nor publication is verified. |
| E8 | .temp/soil-causal-20261210/honey-literature-status.json; Fresh local status command, actual session 43656 exit 0 | supports | Local status reports ok and a successful last single-record sync receipt, but uses no network and does not prove this selected article is shared. |
| E9 | .temp/soil-causal-20261210/kwakman2011-library-ingest-terminal.json; Registration session 96546, observed terminal exit 1; original retained locally | supports | The executed literature ingest command failed with generic stderr and empty stdout. A subsequent catalog-list output contains an empty object and no stderr; its process handle and outer exit were not recovered. No failure cause, library import, publication, exit-2 state or automatic approval denial is inferred. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive microbial mechanism coverage.
- Whole current and projected records, candidate, capture, generated diff, all 18 selected native rows, whole insect-nest parent and the exact exclusion row were read.
- The full main article was read in the publisher web view, including Methods, Results, Discussion and figure captions. Figure pixels, Table1 body, supplementary files and raw data were not inspected.
- The preserved original HTML is identity-validated and locally durable. Registration session 96546 ended with exit 1 and a generic failure; durable library import and publication are unverified. The earlier source-reading receipt truthfully predates this acquisition. The observed post-ingest catalog output is empty, but its outer exit is unknown.
- The shared-library exact DOI list returned empty, get failed generically, and fresh status reported local configuration ok. No hidden failure cause or automatic authorization denial is inferred.
- Native BTO identity and definition were checked against the pinned slice. The live OLS browser view was inaccessible. The three PREGO taxon identifiers retain source provenance but were not freshly resolved against NCBI.
- No exact active protein or sequence exemplar was verified. Honey batches, native communities, historic specimens and clinical use are outside the supported inference.
- No canonical save, actual graph event, native history, maintained canary, commit or full acceptance occurred. F1-F2 remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T141239Z-honey-perturbation-and-parent-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Honey: two conditional assay responses and source-parent correction'
started_at: '2026-12-13T14:06:05.232039Z'
finished_at: '2026-12-13T14:12:39.474525Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of complete current and projected
    records, original main article, source rows and proposed parent contribution.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 8793f10dd3a3e1d53f2039c989e20e4657995d59
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/honey.yaml
    sha256: 9742bacf983f29a5da03699b5f8b071131ab11a1ae1ef7e6c1ca69d292815a1f
    role: target
  - path: data/habitats/terrestrial/insects_nest.yaml
    sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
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
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: BTO:0000605
  path: data/habitats/terrestrial/honey.yaml
  label: honey
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/honey.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-context exclusion
summary: Two private graphs preserve different treatment responses in the tested honey
  types and challenge strains. One source-parent exclusion corrects the material-versus-habitation
  relation. No maintained changes are applied.
scope:
  description: One BTO honey record resolved from GOLD and PREGO, with two narrower
    material-assay examples.
  selection: BTO:0000605 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0000605
  exclusions:
  - target: Clinical use, all honey lots, native-hive communities and historical specimens
    reason: The inspected material assays do not establish those claims.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/honey.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0000605
  summary: Actual exit zero; log SHA256 1d67fda7ddb41db5590c8be3f16235a088d0e7ed72a988e21479f03dd72e0ce0.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/honey-kwakman2011-private-v2/honey.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0000605
  summary: Actual exit zero; log SHA256 ca7a99c4d7ab1e28ac37a038854fbdd4c98e9c4a7dfdb409f38b34a352471384.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/honey-kwakman2011-private-v2/projection-honey.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0000605
  summary: Actual exit zero; log SHA256 bb9a1c330636ea381c261202029ca5f5ab256eab493074eb2a10c3f0c25b3ae1.
- check_id: C4
  name: Actual application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - BTO:0000605
  summary: Actual graph event, native histories, maintained canary, regeneration,
    evidence/ontology/product checks and fresh full QC remain outstanding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/honey.yaml
  locator: Complete current YAML
  summary: EXACT/REVIEWED BTO honey record with GOLD/PREGO attestations, two source
    synonyms, three ranked PREGO taxon associations and an insect-nest parent; no
    graph.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: 9742bacf983f29a5da03699b5f8b071131ab11a1ae1ef7e6c1ca69d292815a1f
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/honey-native-context.json
  locator: Eighteen selected rows in fourteen native tables; hidden/ignored-inclusive
    owner/path archive search
  summary: Two ITEM decisions support the merged identity. GOLD has two ORGANISM assertions;
    PREGO has three TAXON associations and score 3. Separate inventories contain seven
    BioSamples, three triad samples in one study and five study rows. These units
    are not summed.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: 9af0ee53cf0f70fe0b73c4f60315d3cb1e808bc8f0c7b799c7b7275d06a7c0b2
- evidence_id: E3
  kind: primary_source
  reference: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0017709
  locator: Honey, liquid assay and neutralization Methods; Results and Figures3-4
    captions; Discussion
  summary: The inspected main article supports separate within-honey perturbations
    and warns against transferring activity between honey types or bacterial species.
    The selected endpoints are recovery of culturable challenge bacteria.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/habitats/terrestrial/insects_nest.yaml
  locator: Complete parent record and native BTO honey term row
  summary: The parent denotes a constructed habitation. Honey denotes bee-produced
    material. Containment in a nest does not establish a material superclass.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/honey-kwakman2011-projection-proof-v2.json
  locator: Whole candidate, v2 projection, diff and exact GOLD-source exclusion
  summary: All three focused validators pass. Exactly the honey concept changes; 3,217
    other complete concepts are unchanged. Identity, source data, taxa, synonyms,
    mapping status and existing decision dates remain intact.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: 64d4b254d47fd60315242666ab953716f46e4d9f12b6259f7ba6cfed9cade975
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/honey-kwakman2011-private-v2/source-reading.json
  locator: Source-reading scope and initial library results
  summary: Main text and figure captions were read, but figure pixels, Table1 body
    and raw data were not. The exact DOI catalog query was empty and get failed generically.
    This receipt predates the subsequent original acquisition.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: b90f799c0ed032b830c8e15d1791515acd0cfd8065a2a2b97ad619dd57d3cc70
- evidence_id: E7
  kind: primary_source
  reference: .temp/soil-causal-20261210/kwakman2011-plos-original.html
  locator: Validated original publisher HTML; identity, body and CC BY notice
  summary: The selected original was preserved locally with verified DOI, title, complete
    HTML ending and matching license notice. The subsequent literature ingest command
    ended with exit 1 and a generic failure; neither durable library import nor publication
    is verified.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: 24b167238aff5c3e5aa0f81df31c54d59aed52aeae97bca9ee209dd9d47abe3f
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/honey-literature-status.json
  locator: Fresh local status command, actual session 43656 exit 0
  summary: Local status reports ok and a successful last single-record sync receipt,
    but uses no network and does not prove this selected article is shared.
  accessed_at: '2026-12-13T14:09:18.337109Z'
  support: supports
  snapshot_sha256: 25253efeb40876eca3d4d217e4540cdd644eeb98d930ad9bea716949f5c4d2d0
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/kwakman2011-library-ingest-terminal.json
  locator: Registration session 96546, observed terminal exit 1; original retained
    locally
  summary: The executed literature ingest command failed with generic stderr and empty
    stdout. A subsequent catalog-list output contains an empty object and no stderr;
    its process handle and outer exit were not recovered. No failure cause, library
    import, publication, exit-2 state or automatic approval denial is inferred.
  accessed_at: '2026-12-13T14:12:39.474525Z'
  support: supports
  snapshot_sha256: c3229a962f148aff024fe2aa3fac791b4a4dd16169fcc0f8463967ade74bb388
assessments:
- assessment_id: A1
  area: identity
  topic: Merged material identity
  outcome: supported
  target_ids:
  - BTO:0000605
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Both source concepts resolve to honey material. Preserve BTO identity,
    native definition, authored mapping decisions and source synonyms. The selected
    experimental honeys are examples within the material class, not replacement identities.
- assessment_id: A2
  area: graph
  topic: Distinct conditional responses
  outcome: supported
  target_ids:
  - BTO:0000605
  evidence_ids:
  - E3
  - E5
  - E6
  summary: Represent two graphs with separate treatment, challenge-strain and exposure-time
    scopes. Each has one material-context edge and one observed response edge. Enzyme
    treatment is an experimental factor rather than an unverified protein instance.
- assessment_id: A3
  area: evidence
  topic: Endpoint, replication and transport limits
  outcome: supported
  target_ids:
  - BTO:0000605
  evidence_ids:
  - E3
  - E5
  - E6
  - E7
  summary: The endpoint is loss of culturability. Independent incubations and duplicate
    plating are not independent honey lots. No new numerical effect estimate, sequence
    identity, native community mechanism or clinical conclusion is inferred.
- assessment_id: A4
  area: consistency
  topic: Nest context versus material superclass
  outcome: concern
  target_ids:
  - BTO:0000605
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: Exclude only the exact GOLD contribution keyed by source concept GOLD.8932cadbbe.
    This removes the erroneous insect-nest parent without erasing independent hierarchy
    evidence or changing the canonical BTO owner.
- assessment_id: A5
  area: provenance
  topic: Counts, PREGO associations and source lifecycle
  outcome: supported
  target_ids:
  - BTO:0000605
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Distinct source units, PREGO score and rank/candidate-pool semantics are
    preserved. The experimental challenge strains are not assigned as honey residents
    or as the mechanism of the three PREGO-associated taxa. REVIEWED retains its ITEM-mapping
    meaning.
- assessment_id: A6
  area: completeness
  topic: Outstanding application and external validation
  outcome: concern
  target_ids:
  - BTO:0000605
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
  - E9
  summary: The private proposal is technically validated and scientifically scoped.
    Canonical persistence, actual history/events, application and full acceptance
    remain outstanding. Fresh external BTO/taxon resolution remains unverified. The
    source is preserved locally; the attempted library registration failed with exit
    1, without verified import or publication.
findings:
- finding_id: F1
  issue_key: honey-conditional-perturbation-graphs-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported assay responses remain private
  description: The maintained honey record lacks the two scoped treatment-response
    graphs.
  target_ids:
  - BTO:0000605
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/honey.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Private proposals do not resolve maintained defects; both
    findings remain open.
- finding_id: F2
  issue_key: honey-insect-nest-context-parent
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Honey inherits a habitation as a superclass
  description: The GOLD containing-nest contribution is not a strictly broader material
    identity.
  target_ids:
  - BTO:0000605
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-context exclusion
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Private proposals do not resolve maintained defects; both
    findings remain open.
actions:
- action_id: R1
  description: After acceptance of the frozen 53-owner batch, apply the honey overlay
    and exact GOLD parent exclusion.
  finding_ids:
  - F1
  - F2
  target_ids:
  - BTO:0000605
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/honey.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-context exclusion
  generator: Native causal-overlay and GOLD-parent loaders; seeder and write_validated_habitat
  acceptance_checks:
  - Refresh input hashes and finding heads; save the native scientific review against
    its verified Git base before application.
  - Apply two graphs and one exact parent exclusion; preserve both source concepts,
    BTO identity, existing decisions, taxa, scores, counts and synonyms.
  - 'Record one actual graph-curation event and two append-only native histories with
    exact slug honey: one CREATE for the overlay and one EDIT for the parent correction.'
  - Validate overlays, force and read the whole canary, regenerate without pruning,
    inspect all differences and run required evidence, ontology, product, corpus and
    full QC gates.
  - Commit accepted changes and save an applied follow-up before resolving F1-F2.
    Preserve the observed literature registration failure and local source provenance;
    do not report the article shared without a verified publication receipt.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive microbial
  mechanism coverage.
- Whole current and projected records, candidate, capture, generated diff, all 18
  selected native rows, whole insect-nest parent and the exact exclusion row were
  read.
- The full main article was read in the publisher web view, including Methods, Results,
  Discussion and figure captions. Figure pixels, Table1 body, supplementary files
  and raw data were not inspected.
- The preserved original HTML is identity-validated and locally durable. Registration
  session 96546 ended with exit 1 and a generic failure; durable library import and
  publication are unverified. The earlier source-reading receipt truthfully predates
  this acquisition. The observed post-ingest catalog output is empty, but its outer
  exit is unknown.
- The shared-library exact DOI list returned empty, get failed generically, and fresh
  status reported local configuration ok. No hidden failure cause or automatic authorization
  denial is inferred.
- Native BTO identity and definition were checked against the pinned slice. The live
  OLS browser view was inaccessible. The three PREGO taxon identifiers retain source
  provenance but were not freshly resolved against NCBI.
- No exact active protein or sequence exemplar was verified. Honey batches, native
  communities, historic specimens and clinical use are outside the supported inference.
- No canonical save, actual graph event, native history, maintained canary, commit
  or full acceptance occurred. F1-F2 remain open.
links:
- https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0017709
- .temp/soil-causal-20261210/honey-kwakman2011-projection-proof-v2.json
- .temp/soil-causal-20261210/honey-kwakman2011-proposal-reading.json
- .temp/soil-causal-20261210/kwakman2011-library-ingest-terminal.json
```
