# Pollen: scoped extract CFU assay and containing-context parent

- Review: 20261213T155003Z-pollen-extract-cfu-and-parent-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T15:46:41.120354Z
- Finished UTC: 2026-12-13T15:50:03.486819Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph records a processed pollen-extract amendment and the observed 16-hour B. asteroides ESL0170 colony-count response. One exact GOLD parent exclusion removes containing nest context while retaining two ontology superclasses. Both findings remain open until application and acceptance.

## Scope And Provenance

One pollen record and one bounded material assay.

Selection: PO:0025281 from the expanded terrestrial graphless queue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PO:0025281 | data/habitats/terrestrial/pollen__58a9f338.yaml | generated | pollen |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | PO:0025281 | Actual private check; log SHA-256 5b0098d2eb8b44e2c98ed4c614fdd14c58629455bd6ef13a69d43b362369864d. |
| overlay | passed | True | PO:0025281 | Actual private check; log SHA-256 c77e31a53a17ba30466a9d470dacbf816aa259e91a51496f34e0e3e31006399e. |
| projection-strict | passed | True | PO:0025281 | Actual private check; log SHA-256 f546a05af195641c429ec964c6ce91f0a38aaf8631089ae191d52c3d39638eca. |
| Maintained application and complete acceptance | unavailable | True | PO:0025281 | No maintained pollen application has occurred. Actual events/history, forced canary, whole-corpus generation, evidence and ontology checks, rendering and fresh full QC remain. The live gate tests the preceding 53-owner commit. |

## Scientific And Domain Assessments

### Pollen material identity and native status

identity: supported. Targets: PO:0025281.

Retain the existing PO identity, definition, synonyms, category and source attestation. REVIEWED remains derived from the existing contributing ITEM decision, not from this partial graph review.

### Direct extract amendment and observed colony-count endpoint

graph: supported. Targets: PO:0025281.

One material-context edge and one controlled response edge are justified. The graph names the strain, matched water control, culture conditions, 16-hour CFU endpoint and five assay replicates. Conditions also occur in the graph description and notes because the renderer omits full node descriptions.

### Replication and mediation boundaries

evidence: supported. Targets: PO:0025281.

The assay does not establish independent pollen-batch replication or identify which extracted nutrient mediates growth. No flavonoid degradation, intact-grain attack, microbial colonization of native stored pollen or active protein identity is added.

### Containing nest context used as a superclass

consistency: concern. Targets: PO:0025281.

The GOLD source hierarchy supplies an insect-nest parent that expresses containment. The exact guarded exclusion retains both true ontology superclass contributions and all original source provenance.

### Sources, units and acquisition state

provenance: supported. Targets: PO:0025281.

Original counts and units remain unchanged. Experimental strain identity is not promoted to a characteristic taxon of historical GOLD material. Original source bytes remain locally preserved; pending or failed publication is reported truthfully.

### Application and acceptance outstanding

completeness: concern. Targets: PO:0025281.

The current maintained record still lacks this graph and retains the context parent. Canonical review persistence and fresh application gates remain required. No completed corpus coverage is awarded.

## Findings

### F1: Supported pollen-extract assay graph remains private

minor / open / confirmed; issue key: pollen-scoped-extract-cfu-graph-missing.

The maintained pollen record lacks the inspected processed-extract colony-count response graph.

### F2: Pollen inherits a containing insect-nest parent

major / open / confirmed; issue key: pollen-insect-nest-context-is-not-superclass.

The exact GOLD source/path parent expresses a containing nest rather than a strictly broader pollen class.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed pollen overlay and exact containing-context parent exclusion after the running batch is repaired and accepted.

- Refresh source hashes and current finding heads; persist the review against a retained Git base.
- Preserve the exact processed-extract experiment, strain, matched water control and CFU endpoint; add no molecular mediation or native-resident claim.
- Exclude only GOLD.9f660f860e at its exact path with expected insect-nest parent; retain PO and UBERON superclasses and the current identity, attestation and REVIEWED status.
- Append one actual graph event and two native session histories under pollen__58a9f338: overlay CREATE and parent EDIT.
- Validate, force and read the whole canary, regenerate the corpus, inspect the complete diff, render and pass required evidence, ontology, reproduction and full QC checks.
- Commit accepted changes and save the applied follow-up before resolving F1 or F2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pollen__58a9f338.yaml; Whole current record | supports | EXACT pollen identity and REVIEWED mapping; one GOLD source path, count 1 ORGANISM. Two ontology-derived parents and one GOLD insect-nest context parent. No maintained graph or characteristic-taxon assertion. |
| E2 | curation/decisions.tsv; GOLD.9f660f860e ITEM GROUND row; raw GOLD path 7641 and BioSample tally; PATHS.tsv | supports | The exact source path denotes stored pollen. Existing item-level grounding supports the native REVIEWED derivation. Frozen organism and BioSample counts have different units and are not summed. No historical specimen-to-experimental strain match is inferred. |
| E3 | https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.2003467; In vitro Methods and Results, Figure 5A; S1 Table; S5 Text pages 1 and 3 | supports | B. asteroides ESL0170 received 10% v/v pollen extract or matched water in carbohydrate-free MRS. CFUs were counted at 0 and 16 hours, with five replicates per group. The figure marks the higher treated endpoint P&lt;0.001, Welch t test. S1 Table specifies 34 C anaerobic conditions. |
| E4 | data/raw/ontology_subclass_edges.tsv; PO:0025281 direct subclass rows; corresponding ontology definitions and complete insect-nest record | supports | PO:0025280 microgametophyte and UBERON:0001062 anatomical entity are retained. Insect nest is a containing habitation, not a superclass of pollen. The proposal excludes only the exact GOLD source/path contribution. |
| E5 | .temp/soil-causal-20261210/pollen-kesnerova2017-projection-proof.json; Whole private overlay, complete projected record and generated diff | supports | Current and projected strict validation and overlay validation pass. Exactly one complete concept changes; 3217 remain unchanged. Only causal graphs, parent habitats and projected input-derived history change. |
| E6 | .temp/soil-causal-20261210/pollen-kesnerova2017-source-reading.json; Source and figure reading scope and limitations | supports | One sterilized pollen batch was homogenized, heated, cleared by centrifugation and pooled. Figure 5 was visually inspected and S5 page 3 rendered. The source supports a processed-material culture assay, not intact-grain degradation or a named molecular mediator. No effect size was digitized. |
| E7 | .temp/soil-causal-20261210/pollen-kesnerova2017-library-state.json; Actual acquisition, registration outcomes and verified local source objects | supports | The main original XML is a verified local literature import with publication pending. The two supplement ingests returned generic exit 1 and remain in private staging; no sharing success is claimed. Exact figure state is recorded separately in this receipt. No upload retry is inferred. |
| E8 | .temp/soil-causal-20261210/pollen-kesnerova2017-proposal-reading.json; Complete target/proposal reading and hidden/ignored-inclusive native searches | supports | The complete current record, candidate, projection, diff, capture and selected input rows were read. Exact native searches found no prior owner graph or review in the specified directories, including ignored files. This is not a broad literature absence claim. |

## Limits And Additional Notes

- Same-agent partial scientific assessment, not independent peer review or exhaustive mechanism coverage.
- Selected original sections, complete strain table text and Figure 5 pixels were read; most supplements, raw numerical data and the whole paper were not reviewed.
- One pooled extract batch does not establish independent material replication. No exact effect magnitude or specific biochemical mediator is asserted.
- The assay uses processed extract in culture medium; native stored pollen communities, intact grains and historical specimens are outside the experimental scope.
- Fresh external ontology resolution and active taxon/protein identity verification are not part of this proposal; no new such accession is asserted.
- Library registration states are recorded in the source-access receipt. Prior user-designated local-only papers remain local and no upload retry is performed.
- No canonical save, actual curation event/history, maintained application or final acceptance has occurred; F1 and F2 remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T155003Z-pollen-extract-cfu-and-parent-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pollen: scoped extract CFU assay and containing-context parent'
started_at: '2026-12-13T15:46:41.120354Z'
finished_at: '2026-12-13T15:50:03.486819Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of the whole current and projected record,
    exact input rows, primary experiment, selected supplement sections and Figure
    5 pixels. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/insects_nest.yaml
    sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
    role: context
  - path: data/habitats/terrestrial/pollen__58a9f338.yaml
    sha256: 6b6bb8fde8045612117d438a2b3cd256ee8ab428cb390872b4beb3c23f2f3062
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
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
- target_id: PO:0025281
  path: data/habitats/terrestrial/pollen__58a9f338.yaml
  label: pollen
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact context-parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pollen__58a9f338.yaml
    role: Potential native mechanism overlay
summary: A private graph records a processed pollen-extract amendment and the observed
  16-hour B. asteroides ESL0170 colony-count response. One exact GOLD parent exclusion
  removes containing nest context while retaining two ontology superclasses. Both
  findings remain open until application and acceptance.
scope:
  description: One pollen record and one bounded material assay.
  selection: PO:0025281 from the expanded terrestrial graphless queue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - PO:0025281
  exclusions:
  - target: Native stored pollen microbiota, intact grains, historical GOLD specimens
      and independent pollen batches
    reason: The selected single-batch processed-extract culture assay does not establish
      those responses.
  - target: Individual flavonoid, polymer, enzyme, transporter and protein mediation
    reason: The selected growth contrast does not isolate the mediating substrate
      or molecular pathway.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/pollen__58a9f338.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PO:0025281
  summary: Actual private check; log SHA-256 5b0098d2eb8b44e2c98ed4c614fdd14c58629455bd6ef13a69d43b362369864d.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/pollen-kesnerova2017-private/pollen__58a9f338.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PO:0025281
  summary: Actual private check; log SHA-256 c77e31a53a17ba30466a9d470dacbf816aa259e91a51496f34e0e3e31006399e.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/pollen-kesnerova2017-private/projection-pollen__58a9f338.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PO:0025281
  summary: Actual private check; log SHA-256 f546a05af195641c429ec964c6ce91f0a38aaf8631089ae191d52c3d39638eca.
- check_id: C4
  name: Maintained application and complete acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - PO:0025281
  summary: No maintained pollen application has occurred. Actual events/history, forced
    canary, whole-corpus generation, evidence and ontology checks, rendering and fresh
    full QC remain. The live gate tests the preceding 53-owner commit.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pollen__58a9f338.yaml
  locator: Whole current record
  summary: EXACT pollen identity and REVIEWED mapping; one GOLD source path, count
    1 ORGANISM. Two ontology-derived parents and one GOLD insect-nest context parent.
    No maintained graph or characteristic-taxon assertion.
  snapshot_sha256: 6b6bb8fde8045612117d438a2b3cd256ee8ab428cb390872b4beb3c23f2f3062
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: GOLD.9f660f860e ITEM GROUND row; raw GOLD path 7641 and BioSample tally;
    PATHS.tsv
  summary: The exact source path denotes stored pollen. Existing item-level grounding
    supports the native REVIEWED derivation. Frozen organism and BioSample counts
    have different units and are not summed. No historical specimen-to-experimental
    strain match is inferred.
  snapshot_sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.2003467
  locator: In vitro Methods and Results, Figure 5A; S1 Table; S5 Text pages 1 and
    3
  summary: B. asteroides ESL0170 received 10% v/v pollen extract or matched water
    in carbohydrate-free MRS. CFUs were counted at 0 and 16 hours, with five replicates
    per group. The figure marks the higher treated endpoint P<0.001, Welch t test.
    S1 Table specifies 34 C anaerobic conditions.
  snapshot_sha256: d07372597fe4285f02b57d87eb59d73931ba59a834e8a84838b59948a96d4d11
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/raw/ontology_subclass_edges.tsv
  locator: PO:0025281 direct subclass rows; corresponding ontology definitions and
    complete insect-nest record
  summary: PO:0025280 microgametophyte and UBERON:0001062 anatomical entity are retained.
    Insect nest is a containing habitation, not a superclass of pollen. The proposal
    excludes only the exact GOLD source/path contribution.
  snapshot_sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/pollen-kesnerova2017-projection-proof.json
  locator: Whole private overlay, complete projected record and generated diff
  summary: Current and projected strict validation and overlay validation pass. Exactly
    one complete concept changes; 3217 remain unchanged. Only causal graphs, parent
    habitats and projected input-derived history change.
  snapshot_sha256: 3561032adfd87a6ad48e5c533e7176f9e35bfe30429bc8ba8bc9cb69ce6ee5c2
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/pollen-kesnerova2017-source-reading.json
  locator: Source and figure reading scope and limitations
  summary: One sterilized pollen batch was homogenized, heated, cleared by centrifugation
    and pooled. Figure 5 was visually inspected and S5 page 3 rendered. The source
    supports a processed-material culture assay, not intact-grain degradation or a
    named molecular mediator. No effect size was digitized.
  snapshot_sha256: 5d88c335d68f4e9f61d413eeb66d85f68e473d44ef35b35c7da2413ae1858d8c
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/pollen-kesnerova2017-library-state.json
  locator: Actual acquisition, registration outcomes and verified local source objects
  summary: The main original XML is a verified local literature import with publication
    pending. The two supplement ingests returned generic exit 1 and remain in private
    staging; no sharing success is claimed. Exact figure state is recorded separately
    in this receipt. No upload retry is inferred.
  snapshot_sha256: da7cfc37a2832c45c7c782da3936ea4fb1696d794d97c7f6221852f13ebe877c
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/pollen-kesnerova2017-proposal-reading.json
  locator: Complete target/proposal reading and hidden/ignored-inclusive native searches
  summary: The complete current record, candidate, projection, diff, capture and selected
    input rows were read. Exact native searches found no prior owner graph or review
    in the specified directories, including ignored files. This is not a broad literature
    absence claim.
  snapshot_sha256: b9dcdf8b66ed1e95178ca868004e1c8176b40e1437683879b56d47732c15bef1
  accessed_at: '2026-12-13T15:50:03.486819Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Pollen material identity and native status
  outcome: supported
  target_ids:
  - PO:0025281
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Retain the existing PO identity, definition, synonyms, category and source
    attestation. REVIEWED remains derived from the existing contributing ITEM decision,
    not from this partial graph review.
- assessment_id: A2
  area: graph
  topic: Direct extract amendment and observed colony-count endpoint
  outcome: supported
  target_ids:
  - PO:0025281
  evidence_ids:
  - E3
  - E5
  - E6
  summary: One material-context edge and one controlled response edge are justified.
    The graph names the strain, matched water control, culture conditions, 16-hour
    CFU endpoint and five assay replicates. Conditions also occur in the graph description
    and notes because the renderer omits full node descriptions.
- assessment_id: A3
  area: evidence
  topic: Replication and mediation boundaries
  outcome: supported
  target_ids:
  - PO:0025281
  evidence_ids:
  - E3
  - E6
  summary: The assay does not establish independent pollen-batch replication or identify
    which extracted nutrient mediates growth. No flavonoid degradation, intact-grain
    attack, microbial colonization of native stored pollen or active protein identity
    is added.
- assessment_id: A4
  area: consistency
  topic: Containing nest context used as a superclass
  outcome: concern
  target_ids:
  - PO:0025281
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The GOLD source hierarchy supplies an insect-nest parent that expresses
    containment. The exact guarded exclusion retains both true ontology superclass
    contributions and all original source provenance.
- assessment_id: A5
  area: provenance
  topic: Sources, units and acquisition state
  outcome: supported
  target_ids:
  - PO:0025281
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Original counts and units remain unchanged. Experimental strain identity
    is not promoted to a characteristic taxon of historical GOLD material. Original
    source bytes remain locally preserved; pending or failed publication is reported
    truthfully.
- assessment_id: A6
  area: completeness
  topic: Application and acceptance outstanding
  outcome: concern
  target_ids:
  - PO:0025281
  evidence_ids:
  - E5
  - E8
  summary: The current maintained record still lacks this graph and retains the context
    parent. Canonical review persistence and fresh application gates remain required.
    No completed corpus coverage is awarded.
findings:
- finding_id: F1
  issue_key: pollen-scoped-extract-cfu-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported pollen-extract assay graph remains private
  description: The maintained pollen record lacks the inspected processed-extract
    colony-count response graph.
  target_ids:
  - PO:0025281
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pollen__58a9f338.yaml
    role: Potential native mechanism overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A bounded supported graph is a completeness improvement; an
    incorrect superclass is a major consistency defect. A private proposal does not
    resolve either maintained finding.
- finding_id: F2
  issue_key: pollen-insect-nest-context-is-not-superclass
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Pollen inherits a containing insect-nest parent
  description: The exact GOLD source/path parent expresses a containing nest rather
    than a strictly broader pollen class.
  target_ids:
  - PO:0025281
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
    role: Exact context-parent contribution
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A bounded supported graph is a completeness improvement; an
    incorrect superclass is a major consistency defect. A private proposal does not
    resolve either maintained finding.
actions:
- action_id: R1
  description: Apply the reviewed pollen overlay and exact containing-context parent
    exclusion after the running batch is repaired and accepted.
  finding_ids:
  - F1
  - F2
  target_ids:
  - PO:0025281
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact context-parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pollen__58a9f338.yaml
    role: Potential native mechanism overlay
  generator: Native overlay/parent loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh source hashes and current finding heads; persist the review against a
    retained Git base.
  - Preserve the exact processed-extract experiment, strain, matched water control
    and CFU endpoint; add no molecular mediation or native-resident claim.
  - Exclude only GOLD.9f660f860e at its exact path with expected insect-nest parent;
    retain PO and UBERON superclasses and the current identity, attestation and REVIEWED
    status.
  - 'Append one actual graph event and two native session histories under pollen__58a9f338:
    overlay CREATE and parent EDIT.'
  - Validate, force and read the whole canary, regenerate the corpus, inspect the
    complete diff, render and pass required evidence, ontology, reproduction and full
    QC checks.
  - Commit accepted changes and save the applied follow-up before resolving F1 or
    F2.
limitations:
- Same-agent partial scientific assessment, not independent peer review or exhaustive
  mechanism coverage.
- Selected original sections, complete strain table text and Figure 5 pixels were
  read; most supplements, raw numerical data and the whole paper were not reviewed.
- One pooled extract batch does not establish independent material replication. No
  exact effect magnitude or specific biochemical mediator is asserted.
- The assay uses processed extract in culture medium; native stored pollen communities,
  intact grains and historical specimens are outside the experimental scope.
- Fresh external ontology resolution and active taxon/protein identity verification
  are not part of this proposal; no new such accession is asserted.
- Library registration states are recorded in the source-access receipt. Prior user-designated
  local-only papers remain local and no upload retry is performed.
- No canonical save, actual curation event/history, maintained application or final
  acceptance has occurred; F1 and F2 remain open.
links:
- https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.2003467
- .temp/soil-causal-20261210/pollen-kesnerova2017-projection-proof.json
- .temp/soil-causal-20261210/pollen-kesnerova2017-proposal-reading.json
```
