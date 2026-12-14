# Speleothem: scoped culture graph and cave-context parent correction

- Review: 20261214T025846Z-speleothem-culture-graph-and-parent-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T02:43:28Z
- Finished UTC: 2026-12-14T02:58:46Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current cave parent misstates a location as a superclass. A private correction and a bounded culture-precipitation graph passed native projection checks. Both findings remain open until actual curation and acceptance.

## Scope And Provenance

One speleothem record, its exact source-parent contribution and an experimental graph proposal; the complete current record and private projection were inspected.

Selection: ENVO:00000327 from the remaining terrestrial graphless queue; outside the frozen 68-record application plan.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df8c288b3e8f44b9980a2d033fbfe3a77028c09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000327 | data/habitats/terrestrial/speleothem.yaml | generated | speleothem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate | passed | True | ENVO:00000327 | Actual command exited 0; the complete output log and its hash were inspected. |
| just validate-strict | passed | True | ENVO:00000327 | Actual command exited 0; the complete output log and its hash were inspected. |
| just validate-strict | passed | True | ENVO:00000327 | Actual command exited 0; the complete output log and its hash were inspected. |
| just validate-causal | passed | True | ENVO:00000327 | Actual command exited 0; the complete output log and its hash were inspected. |
| just validate-strict | passed | True | ENVO:00000327 | Actual command exited 0; the complete output log and its hash were inspected. |
| Applied curation acceptance | unavailable | True | ENVO:00000327 | No application has occurred. Actual events, session histories, forced canary, full regeneration, render, QC and an applied scientific assessment remain pending. |

## Scientific And Domain Assessments

### Deposit identity and source lifecycle

identity: supported. Targets: ENVO:00000327.

The exact GOLD concept supports the canonical speleothem identity. The proposal preserves its label, definition, category, synonym, reviewed mapping status, source count and existing history.

### Strictly broader parent relation

grounding: concern. Targets: ENVO:00000327.

The cave parent is context rather than a superclass. Excluding only that exact GOLD contribution retains the independent mineral-deposit superclass and does not require redefining the habitat.

### Experimental direction and scope

graph: supported. Targets: ENVO:00000327.

The context edge identifies the isolate source. The causal edge retains live inoculation and both controls as the experimental contrast, with laboratory replication explicit. Only detectable precipitation is asserted; no field-wide rate, enzyme or mediation chain is inferred.

### Private projection preservation

consistency: supported. Targets: ENVO:00000327.

The combined projection changes only the selected parent contribution, its projected event and the new graph. All 3,217 other complete concepts remain equal. A projection is not an applied canary.

## Findings

### F1: Cave location is represented as a speleothem superclass

major / open / confirmed; issue key: speleothem-cave-context-parent.

The generated record inherits habitatmech:GOLD.46abb9a153 from the exact GOLD Speleothems path. That cave is the location where the secondary mineral deposit forms. It is not a strictly broader kind of speleothem. The private exclusion has not been applied.

### F2: Supported culture-precipitation graph remains unapplied

minor / open / confirmed; issue key: speleothem-supported-culture-graph-not-applied.

The maintained record lacks the bounded culture graph represented by the inspected private candidate. Actual event/history, canary, regeneration and applied acceptance are pending. This proposal does not establish a general natural speleothem mechanism.

## Recommended Actions And Acceptance Checks

### A1

After the separate frozen 68-record batch, reconcile current finding heads and apply the exact parent exclusion and scoped overlay through authoritative inputs.

- Recheck the exact target, input, candidate and projection hashes and current native finding heads before writing.
- Append only the reviewed GOLD parent exclusion; preserve the independent ENVO:01000255 superclass and all unrelated source fields.
- Retain the three stable node IDs, two edge IDs and source limits; append a real native graph event and two session histories for the overlay creation and parent-table edit.
- Read a forced canary, regenerate the corpus and site, inspect the complete diff and run the required applied validation and QC gates.
- Save a linked applied scientific assessment; do not close either finding based on this private projection alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/speleothem.yaml; Complete generated record | supports | The current record is an exact, reviewed speleothem concept with one GOLD ORGANISM assertion, two historical events and no causal graph. It has both mineral-deposit and cave parents. |
| E2 | data/raw/ontology_terms.tsv; Speleothem row 6916 and mineral deposit row 7760; ontology_subclass_edges.tsv row 4971 | supports | The frozen ENVO definition identifies a secondary mineral deposit formed in caves. Mineral deposit is its superclass; the place where a deposit forms is not itself a broader kind of deposit. |
| E3 | data/raw/gold_ecosystem_paths.tsv; Ecosystem 5972, row 972; decisions.tsv row 1141; gold_path_triads.tsv rows 824-826 | supports | The exact Speleothems source path contributes the cave-context parent through source concept habitatmech:GOLD.c9e3601950. Its one-organism count and triad context do not establish a mechanism or justify that superclass. |
| E4 | data/habitats/terrestrial/cave__4b02055a.yaml; Complete habitatmech:GOLD.46abb9a153 parent record | supports | The minted parent represents the deep-subsurface cave environment. It is the location of the deposits, not a mineral-deposit superclass. |
| E5 | DOI:10.5038/1827-806X.30.1.6; Ercole et al. (2001), complete extracted article text pp. 69-79; Methods and Results pp. 72-75 | supports | The publisher identity and abstract were inspected. Reproduced original-paper text describes live flowstone-isolate cultures, uninoculated and autoclaved-cell controls, laboratory triplicates and detectable carbonate precipitation absent from controls. Original PDF and figure pixels were unavailable; no quantitative figure-derived effect is selected. |
| E6 | .temp/soil-causal-20261210/speleothem-ercole-private/speleothem.yaml; Complete three-node, two-edge private candidate | supports | The graph distinguishes habitat sampling context from the live-culture contrast. It asserts qualitative detectable carbonate precipitation, with no strain-specific pathway, field formation rate or universal temperature response. |
| E7 | .temp/soil-causal-20261210/speleothem-parent-projection-proof.json; Exact appended exclusion row and complete parent-only projection | supports | Only the cave-context contribution is removed. The mineral-deposit superclass and all unrelated fields remain. Native schema and strict validation passed; 3,217 other complete concepts were unchanged. |
| E8 | .temp/soil-causal-20261210/speleothem-ercole-projection-proof.json; Combined graph and parent projection; whole candidate, projection and logs read | supports | Native overlay and projected strict validation passed. Only the selected owner changes among 3,218 concepts. The proposed source-parent event is projected; no actual graph event, session history or maintained curation is present. |
| E9 | .temp/soil-causal-20261210/speleothem-ercole2001-source-reading.json; Source reading and acquisition limits | supports | The receipt distinguishes the inspected publisher page and reproduced article text from an unavailable original file. Uploader authorship was not verified; no file was acquired, validated, ingested or shared. |

## Limits And Additional Notes

- Private proposal only. Canonical persistence and application are deferred while the existing archive check runs; that check has not been reported as passed.
- The complete extracted article text was read, but the original PDF and figure pixels were unavailable. The uploader identity was not verified and apparent OCR errors remain; no quantitative figure effect is used.
- No source file was acquired or registered, and no shared-library availability is claimed.
- This same-agent review does not establish natural speleothem formation rates, universal mechanisms, species roles or whole-corpus scientific completion.
- No fresh full-corpus QC or applied acceptance is claimed. The frozen 68-record plan remains unchanged.
- Searches for the exact identifier, slug, label and synonym included hidden and ignored files within canonical reviews and overlays; no prior matching canonical review or overlay was found. This bounded search does not establish absence from every private historical note.
- Private source, candidate, projection and reading receipts are preserved with hashes in the preparation record. The projected source-parent event is not an actual curation event.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T025846Z-speleothem-culture-graph-and-parent-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Speleothem: scoped culture graph and cave-context parent correction'
started_at: '2026-12-14T02:43:28Z'
finished_at: '2026-12-14T02:58:46Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific appraisal and complete private projection
    review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 2df8c288b3e8f44b9980a2d033fbfe3a77028c09
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/cave__4b02055a.yaml
    sha256: 44552bd4e5fdfac0c67a4b90183032f8866406c0e26401b1f56986e57ce66ac0
    role: context
  - path: data/habitats/terrestrial/speleothem.yaml
    sha256: 9b031eca0848b2af0ada85608ec3d05df89abb81ca4b6e149cbe4fb57fd68bb1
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
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000327
  path: data/habitats/terrestrial/speleothem.yaml
  label: speleothem
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/speleothem.yaml
    role: Intended authoritative graph overlay; not yet created
summary: The current cave parent misstates a location as a superclass. A private correction
  and a bounded culture-precipitation graph passed native projection checks. Both
  findings remain open until actual curation and acceptance.
scope:
  description: One speleothem record, its exact source-parent contribution and an
    experimental graph proposal; the complete current record and private projection
    were inspected.
  selection: ENVO:00000327 from the remaining terrestrial graphless queue; outside
    the frozen 68-record application plan.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000327
  exclusions:
  - target: Universal natural speleothem formation mechanism, quantitative temperature
      response and strain-specific pathways
    reason: The selected laboratory evidence does not establish these claims; original
      figure pixels were unavailable.
checks:
- check_id: C1
  name: just validate
  command: just validate data/habitats/terrestrial/speleothem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E7
  summary: Actual command exited 0; the complete output log and its hash were inspected.
- check_id: C2
  name: just validate-strict
  command: just validate-strict data/habitats/terrestrial/speleothem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E7
  summary: Actual command exited 0; the complete output log and its hash were inspected.
- check_id: C3
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/speleothem-parent-private/projection-speleothem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E7
  summary: Actual command exited 0; the complete output log and its hash were inspected.
- check_id: C4
  name: just validate-causal
  command: just validate-causal .temp/soil-causal-20261210/speleothem-ercole-private/speleothem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E8
  summary: Actual command exited 0; the complete output log and its hash were inspected.
- check_id: C5
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/speleothem-ercole-private/projection-speleothem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E8
  summary: Actual command exited 0; the complete output log and its hash were inspected.
- check_id: C6
  name: Applied curation acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000327
  summary: No application has occurred. Actual events, session histories, forced canary,
    full regeneration, render, QC and an applied scientific assessment remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/speleothem.yaml
  locator: Complete generated record
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The current record is an exact, reviewed speleothem concept with one GOLD
    ORGANISM assertion, two historical events and no causal graph. It has both mineral-deposit
    and cave parents.
  snapshot_sha256: 9b031eca0848b2af0ada85608ec3d05df89abb81ca4b6e149cbe4fb57fd68bb1
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Speleothem row 6916 and mineral deposit row 7760; ontology_subclass_edges.tsv
    row 4971
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The frozen ENVO definition identifies a secondary mineral deposit formed
    in caves. Mineral deposit is its superclass; the place where a deposit forms is
    not itself a broader kind of deposit.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Ecosystem 5972, row 972; decisions.tsv row 1141; gold_path_triads.tsv rows
    824-826
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The exact Speleothems source path contributes the cave-context parent through
    source concept habitatmech:GOLD.c9e3601950. Its one-organism count and triad context
    do not establish a mechanism or justify that superclass.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E4
  kind: record_content
  reference: data/habitats/terrestrial/cave__4b02055a.yaml
  locator: Complete habitatmech:GOLD.46abb9a153 parent record
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The minted parent represents the deep-subsurface cave environment. It is
    the location of the deposits, not a mineral-deposit superclass.
  snapshot_sha256: 44552bd4e5fdfac0c67a4b90183032f8866406c0e26401b1f56986e57ce66ac0
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.5038/1827-806X.30.1.6
  locator: Ercole et al. (2001), complete extracted article text pp. 69-79; Methods
    and Results pp. 72-75
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The publisher identity and abstract were inspected. Reproduced original-paper
    text describes live flowstone-isolate cultures, uninoculated and autoclaved-cell
    controls, laboratory triplicates and detectable carbonate precipitation absent
    from controls. Original PDF and figure pixels were unavailable; no quantitative
    figure-derived effect is selected.
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/speleothem-ercole-private/speleothem.yaml
  locator: Complete three-node, two-edge private candidate
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The graph distinguishes habitat sampling context from the live-culture
    contrast. It asserts qualitative detectable carbonate precipitation, with no strain-specific
    pathway, field formation rate or universal temperature response.
  snapshot_sha256: 943ea47c9598aa9f0ffca159ab750f4be3558692ded917bf53f9cdfe83b61478
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/speleothem-parent-projection-proof.json
  locator: Exact appended exclusion row and complete parent-only projection
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: Only the cave-context contribution is removed. The mineral-deposit superclass
    and all unrelated fields remain. Native schema and strict validation passed; 3,217
    other complete concepts were unchanged.
  snapshot_sha256: 556bd9281e064a0cc7a3765da320269409d994abdb876f9629f6d7f20cfa54f1
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/speleothem-ercole-projection-proof.json
  locator: Combined graph and parent projection; whole candidate, projection and logs
    read
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: Native overlay and projected strict validation passed. Only the selected
    owner changes among 3,218 concepts. The proposed source-parent event is projected;
    no actual graph event, session history or maintained curation is present.
  snapshot_sha256: 0744032479a6998c3f7ebfd7378a8971b02433fd6a8c8ade8ac7e635749e7cc7
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/speleothem-ercole2001-source-reading.json
  locator: Source reading and acquisition limits
  accessed_at: '2026-12-14T02:58:46Z'
  support: supports
  summary: The receipt distinguishes the inspected publisher page and reproduced article
    text from an unavailable original file. Uploader authorship was not verified;
    no file was acquired, validated, ingested or shared.
  snapshot_sha256: 2ce4cea723d5f3043145695e3fa7f9f35f929fa1bae9cba3c511731a3a047a6d
assessments:
- assessment_id: A1
  area: identity
  topic: Deposit identity and source lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The exact GOLD concept supports the canonical speleothem identity. The
    proposal preserves its label, definition, category, synonym, reviewed mapping
    status, source count and existing history.
- assessment_id: A2
  area: grounding
  topic: Strictly broader parent relation
  outcome: concern
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  summary: The cave parent is context rather than a superclass. Excluding only that
    exact GOLD contribution retains the independent mineral-deposit superclass and
    does not require redefining the habitat.
- assessment_id: A3
  area: graph
  topic: Experimental direction and scope
  outcome: supported
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E5
  - E6
  - E9
  summary: The context edge identifies the isolate source. The causal edge retains
    live inoculation and both controls as the experimental contrast, with laboratory
    replication explicit. Only detectable precipitation is asserted; no field-wide
    rate, enzyme or mediation chain is inferred.
- assessment_id: A4
  area: consistency
  topic: Private projection preservation
  outcome: supported
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E7
  - E8
  summary: The combined projection changes only the selected parent contribution,
    its projected event and the new graph. All 3,217 other complete concepts remain
    equal. A projection is not an applied canary.
findings:
- finding_id: F1
  issue_key: speleothem-cave-context-parent
  category: grounding
  title: Cave location is represented as a speleothem superclass
  severity: major
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:00000327
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent contribution
  description: The generated record inherits habitatmech:GOLD.46abb9a153 from the
    exact GOLD Speleothems path. That cave is the location where the secondary mineral
    deposit forms. It is not a strictly broader kind of speleothem. The private exclusion
    has not been applied.
  normalization_reason: A confirmed hierarchy error affecting the meaning of the parent
    relation; the exact correction is isolated and preserves the independent ontology
    superclass.
- finding_id: F2
  issue_key: speleothem-supported-culture-graph-not-applied
  category: completeness
  title: Supported culture-precipitation graph remains unapplied
  severity: minor
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:00000327
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  - E6
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/speleothem.yaml
    role: Intended authoritative graph overlay; not yet created
  description: The maintained record lacks the bounded culture graph represented by
    the inspected private candidate. Actual event/history, canary, regeneration and
    applied acceptance are pending. This proposal does not establish a general natural
    speleothem mechanism.
  normalization_reason: A supported enrichment within the graph goal; absence of this
    optional experimental example does not invalidate habitat identity.
actions:
- action_id: A1
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000327
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/speleothem.yaml
    role: Intended authoritative graph overlay; not yet created
  description: After the separate frozen 68-record batch, reconcile current finding
    heads and apply the exact parent exclusion and scoped overlay through authoritative
    inputs.
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck the exact target, input, candidate and projection hashes and current native
    finding heads before writing.
  - Append only the reviewed GOLD parent exclusion; preserve the independent ENVO:01000255
    superclass and all unrelated source fields.
  - Retain the three stable node IDs, two edge IDs and source limits; append a real
    native graph event and two session histories for the overlay creation and parent-table
    edit.
  - Read a forced canary, regenerate the corpus and site, inspect the complete diff
    and run the required applied validation and QC gates.
  - Save a linked applied scientific assessment; do not close either finding based
    on this private projection alone.
limitations:
- Private proposal only. Canonical persistence and application are deferred while
  the existing archive check runs; that check has not been reported as passed.
- The complete extracted article text was read, but the original PDF and figure pixels
  were unavailable. The uploader identity was not verified and apparent OCR errors
  remain; no quantitative figure effect is used.
- No source file was acquired or registered, and no shared-library availability is
  claimed.
- This same-agent review does not establish natural speleothem formation rates, universal
  mechanisms, species roles or whole-corpus scientific completion.
- No fresh full-corpus QC or applied acceptance is claimed. The frozen 68-record plan
  remains unchanged.
notes:
- Searches for the exact identifier, slug, label and synonym included hidden and ignored
  files within canonical reviews and overlays; no prior matching canonical review
  or overlay was found. This bounded search does not establish absence from every
  private historical note.
- Private source, candidate, projection and reading receipts are preserved with hashes
  in the preparation record. The projected source-parent event is not an actual curation
  event.
links:
- https://digitalcommons.usf.edu/ijs/vol30/iss1/6/
- https://www.academia.edu/49959507/Deposition_of_calcium_carbonate_in_karst_caves_role_of_bacteria_in_Stiffes_Cave
```
