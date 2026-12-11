# Gravesite sediment: bounded burial-model treatment response

- Review: 20261211T230003Z-gravesite-sediment-burial-model
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T22:49:26Z
- Finished UTC: 2026-12-11T23:00:03Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The existing burial-sediment identity and source handling are supported. A private model graph represents lower measured dermal decomposition under a combined rain-exposure/covering regime in sand. The proposal preserves all existing non-graph content and remains unapplied.

## Scope And Provenance

Whole maintained record, native source and definition rows, selected original-source Methods and Results, original Figure 6d, and complete private projection.

Selection: One remaining graphless owner in the frozen soil-source routes, with a resolved burial-sediment identity.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b72eb9bb96f015426d9653a915ed411143dc3621.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f2b3898665 | data/habitats/terrestrial/sediment__a0cc022c.yaml | generated | gravesite sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Candidate closed-schema validation | passed | True | habitatmech:GOLD.f2b3898665 | Actual tool session 75762 exited 0 with No issues found; receipt SHA256 065f034e60e395eee8f51f6fa73c81afbe798a613012498006c918069eace029 |
| Maintained record strict validation | passed | True | habitatmech:GOLD.f2b3898665 | Actual terminal exit 0; log SHA256 92e8bfd9e3744168838bee25f1fe372451d8a3a21a2bd5a91528ff44eaaf4c5b |
| Private projection strict validation | passed | True | habitatmech:GOLD.f2b3898665 | Actual terminal exit 0; log SHA256 59945f8cf6335942829a4a999de1a7b9c6475db320178d13a355cc22b866f852 |
| Complete private concept conservation | passed | True | habitatmech:GOLD.f2b3898665 | Only the target causal_graphs field changes; 3217 unrelated complete concepts are unchanged. |
| Applied full repository gates | skipped | True | habitatmech:GOLD.f2b3898665 | This graph is a private proposal. The running full QC concerns the preceding committed batch and cannot certify the proposed graph. |

## Scientific And Domain Assessments

### Burial sediment identity, hierarchy and source units

identity: supported. Targets: habitatmech:GOLD.f2b3898665.

Retain the minted burial-sediment identity, sediment parent, reviewed native definition and source attestation. The frozen zero organism count stays omitted and is not replaced by a later BioSample count.

### Composite treatment response in a burial-sand model

graph: supported. Targets: habitatmech:GOLD.f2b3898665.

The model context and directional three-month dermal-score response are supported by original Methods, Results and Figure 6d. The intervention combines rain exposure and plastic covering. The graph does not identify a microbial mediator or isolate moisture.

### Complete-record conservation and application boundary

provenance: supported. Targets: habitatmech:GOLD.f2b3898665.

Exact committed inputs and validated private outputs support a graph-only proposal. No identity, definition, source, history or unrelated concept changes occur. The lack of a prior optional graph is not treated as a schema defect.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed experimental overlay after joint integration proof.

- Preserve every non-graph target field and all unrelated concepts.
- Append actual curation and history events and inspect the generated canary.
- Pass applicable causal, strict, evidence, history, reproduction and full QC checks before claiming maintained completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__a0cc022c.yaml; Whole generated record; exact decision, definition, GOLD source and parent rows | supports | The minted habitat denotes sediment within a burial site. It retains sediment as its broader parent, excludes a bare Sediment alias, and omits the zero-count frozen GOLD assertion count and unit. The later two BioSamples are not substituted for that older organism inventory. |
| E2 | https://doi.org/10.1016/j.jas.2018.10.008; Original accepted manuscript: Methods 2.1, Results 3.1.2 and 3.3, Conclusions 4.1–4.2 | supports | Burial-associated sediment observations support the existing definition. Spatial carbonate depletion does not experimentally isolate decay-induced acidification or a microbial mediator, so those interpretations are not used as causal edges. |
| E3 | https://doi.org/10.4172/2157-7145.1000176; Original PDF Methods pages 2–3; second-experiment Results page 5; original Figure 6d on page 7 visually inspected | supports | A pig-leg burial model uses marine-origin sand matched to a terrestrial grave. Rain-exposed wet containers have lower dermal histological decomposition scores than loosely plastic-covered drier containers at three months. This supports a composite regime response, not an isolated moisture or microbial effect. |
| E4 | src/habitatmech/seed.py; Private graph-only native projection and complete concept comparison | supports | The private proposal adds one three-node, two-edge graph. Only causal_graphs changes in the target concept; all 3217 unrelated complete concepts remain unchanged. No actual curation events or maintained changes have been applied. |
| E5 | scripts/record_review.py; Native inspection before scientific assessment and exact committed-input verification | supports | The complete target and 14 context inputs were captured at b72eb9bb96f015426d9653a915ed411143dc3621. The original PDF and private candidate/projection hashes are bound by the plan and proof. |

## Limits And Additional Notes

- Private scientific preparation only; no maintained application, actual curation events or whole-goal completion is claimed.
- Same-agent assessment of selected original-source sections and figure, not independent peer review or raw-data statistical reanalysis.
- A single artificial model uses pig legs in marine-origin sand selected to match a terrestrial grave. It is not a universal mechanism for all burial sediments.
- Rain exposure and loose plastic covering differ together; neither moisture nor oxygen is isolated by this comparison.
- The endpoint is an ordinal histological decomposition score, not microbial abundance, respiration, enzyme activity or a decay-rate constant.
- Random allocation, blinded scoring and multiplicity correction are not established by the inspected Methods. No effect size was digitized and unexplained error bars were not reinterpreted.
- The PDF issue/citation year is 2012 while its publication dates and institutional metadata indicate 2013. DOI and title match; the discrepancy is retained.
- The Results and original Figure 6d are used; a Discussion reference to Figure 5 is not followed for the wet/drier comparison.
- Both selected original PDFs were registered durably in the local literature library with exit 2; Drive publication remains pending and neither is reported as shared.
- The original GOLD organism membership is not reconstructed. Experimental study material is not substituted for the source attestation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T230003Z-gravesite-sediment-burial-model
kind: record
repository: CultureBotAI/HabitatMech
title: 'Gravesite sediment: bounded burial-model treatment response'
started_at: '2026-12-11T22:49:26Z'
finished_at: '2026-12-11T23:00:03Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-record, original-source and private-projection
    review; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The existing burial-sediment identity and source handling are supported.
  A private model graph represents lower measured dermal decomposition under a combined
  rain-exposure/covering regime in sand. The proposal preserves all existing non-graph
  content and remains unapplied.
source:
  git_revision: b72eb9bb96f015426d9653a915ed411143dc3621
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 27ceb623659c465cf5d03d2340d91ef04ce212bde559e8d885716fec652fa93b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: b520f36558a8f6de1e589d29b682b701cf1cf3e9a4af36eef59685d5e1ba113e
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: fa95313c8cfb01f7d6e8f527b16105585723ee261820d0a956024633472df8b4
    role: context
  - path: curation/term_requests.tsv
    sha256: 97ad861617bf3f1f0da3caf08b5ac0229990535c8119f08adf90eda23123b87d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/sediment__a0cc022c.yaml
    sha256: 22733aa9f6bb8bb5914d2305f137fb28e15a22c5515c7bc15e353dbc3f603818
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
- target_id: habitatmech:GOLD.f2b3898665
  path: data/habitats/terrestrial/sediment__a0cc022c.yaml
  label: gravesite sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Native experimental graph overlay to create
scope:
  description: Whole maintained record, native source and definition rows, selected
    original-source Methods and Results, original Figure 6d, and complete private
    projection.
  selection: One remaining graphless owner in the frozen soil-source routes, with
    a resolved burial-sediment identity.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f2b3898665
  exclusions:
  - target: Other burial habitats, microbial taxa, genes, proteins and field time-of-death
      estimates
    reason: The selected experimental evidence does not establish these broader identities
      or mechanisms.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__a0cc022c.yaml
  locator: Whole generated record; exact decision, definition, GOLD source and parent
    rows
  summary: The minted habitat denotes sediment within a burial site. It retains sediment
    as its broader parent, excludes a bare Sediment alias, and omits the zero-count
    frozen GOLD assertion count and unit. The later two BioSamples are not substituted
    for that older organism inventory.
  accessed_at: '2026-12-11T22:51:18Z'
  support: supports
  snapshot_sha256: 305e86ecf2f1b006bc7a9fd2f794a746f48067352d948c9eaffd8c834efd4c76
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jas.2018.10.008
  locator: 'Original accepted manuscript: Methods 2.1, Results 3.1.2 and 3.3, Conclusions
    4.1–4.2'
  summary: Burial-associated sediment observations support the existing definition.
    Spatial carbonate depletion does not experimentally isolate decay-induced acidification
    or a microbial mediator, so those interpretations are not used as causal edges.
  accessed_at: '2026-12-11T22:51:18Z'
  support: supports
  snapshot_sha256: ac3feb543fd8e7f7ea1b451dc86fc2a537020884e3a1d349b58200c3f90121ea
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4172/2157-7145.1000176
  locator: Original PDF Methods pages 2–3; second-experiment Results page 5; original
    Figure 6d on page 7 visually inspected
  summary: A pig-leg burial model uses marine-origin sand matched to a terrestrial
    grave. Rain-exposed wet containers have lower dermal histological decomposition
    scores than loosely plastic-covered drier containers at three months. This supports
    a composite regime response, not an isolated moisture or microbial effect.
  accessed_at: '2026-12-11T22:54:51Z'
  support: supports
  snapshot_sha256: d2a26cf35a9705becfedd89c29ebc6c6f35bd7eaa96a479c443aba523301334a
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private graph-only native projection and complete concept comparison
  summary: The private proposal adds one three-node, two-edge graph. Only causal_graphs
    changes in the target concept; all 3217 unrelated complete concepts remain unchanged.
    No actual curation events or maintained changes have been applied.
  accessed_at: '2026-12-11T23:00:03Z'
  support: supports
  snapshot_sha256: 9b516fa66b3d54b4587f7f74e58db0d9814b898218aafeb09d5f0a1bce465dcb
- evidence_id: E5
  kind: validation
  reference: scripts/record_review.py
  locator: Native inspection before scientific assessment and exact committed-input
    verification
  summary: The complete target and 14 context inputs were captured at b72eb9bb96f015426d9653a915ed411143dc3621.
    The original PDF and private candidate/projection hashes are bound by the plan
    and proof.
  accessed_at: '2026-12-11T22:49:26Z'
  support: supports
  snapshot_sha256: c6447ba0104d070af0cfc1ce4c0a080041eaf9acfd79359848ccf386bec20d84
checks:
- check_id: C1
  name: Candidate closed-schema validation
  command: just validate-causal .temp/soil-causal-20261210/gravesite-sediment-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: Actual tool session 75762 exited 0 with No issues found; receipt SHA256
    065f034e60e395eee8f51f6fa73c81afbe798a613012498006c918069eace029
- check_id: C2
  name: Maintained record strict validation
  command: just validate-strict data/habitats/terrestrial/sediment__a0cc022c.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: Actual terminal exit 0; log SHA256 92e8bfd9e3744168838bee25f1fe372451d8a3a21a2bd5a91528ff44eaaf4c5b
- check_id: C3
  name: Private projection strict validation
  command: just validate-strict .temp/soil-causal-20261210/gravesite-sediment-proof/sediment__a0cc022c.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: Actual terminal exit 0; log SHA256 59945f8cf6335942829a4a999de1a7b9c6475db320178d13a355cc22b866f852
- check_id: C4
  name: Complete private concept conservation
  command: uv run python .temp/soil-causal-20261210/prepare_and_prove_gravesite_sediment.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: Only the target causal_graphs field changes; 3217 unrelated complete concepts
    are unchanged.
- check_id: C5
  name: Applied full repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.f2b3898665
  summary: This graph is a private proposal. The running full QC concerns the preceding
    committed batch and cannot certify the proposed graph.
findings: []
assessments:
- assessment_id: A1
  area: identity
  topic: Burial sediment identity, hierarchy and source units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f2b3898665
  evidence_ids:
  - E1
  - E2
  summary: Retain the minted burial-sediment identity, sediment parent, reviewed native
    definition and source attestation. The frozen zero organism count stays omitted
    and is not replaced by a later BioSample count.
- assessment_id: A2
  area: graph
  topic: Composite treatment response in a burial-sand model
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f2b3898665
  evidence_ids:
  - E3
  summary: The model context and directional three-month dermal-score response are
    supported by original Methods, Results and Figure 6d. The intervention combines
    rain exposure and plastic covering. The graph does not identify a microbial mediator
    or isolate moisture.
- assessment_id: A3
  area: provenance
  topic: Complete-record conservation and application boundary
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f2b3898665
  evidence_ids:
  - E4
  - E5
  summary: Exact committed inputs and validated private outputs support a graph-only
    proposal. No identity, definition, source, history or unrelated concept changes
    occur. The lack of a prior optional graph is not treated as a schema defect.
actions:
- action_id: A1
  description: Apply the reviewed experimental overlay after joint integration proof.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.f2b3898665
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__a0cc022c.yaml
    role: Native experimental graph overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve every non-graph target field and all unrelated concepts.
  - Append actual curation and history events and inspect the generated canary.
  - Pass applicable causal, strict, evidence, history, reproduction and full QC checks
    before claiming maintained completion.
limitations:
- Private scientific preparation only; no maintained application, actual curation
  events or whole-goal completion is claimed.
- Same-agent assessment of selected original-source sections and figure, not independent
  peer review or raw-data statistical reanalysis.
- A single artificial model uses pig legs in marine-origin sand selected to match
  a terrestrial grave. It is not a universal mechanism for all burial sediments.
- Rain exposure and loose plastic covering differ together; neither moisture nor oxygen
  is isolated by this comparison.
- The endpoint is an ordinal histological decomposition score, not microbial abundance,
  respiration, enzyme activity or a decay-rate constant.
- Random allocation, blinded scoring and multiplicity correction are not established
  by the inspected Methods. No effect size was digitized and unexplained error bars
  were not reinterpreted.
- The PDF issue/citation year is 2012 while its publication dates and institutional
  metadata indicate 2013. DOI and title match; the discrepancy is retained.
- The Results and original Figure 6d are used; a Discussion reference to Figure 5
  is not followed for the wet/drier comparison.
- Both selected original PDFs were registered durably in the local literature library
  with exit 2; Drive publication remains pending and neither is reported as shared.
- The original GOLD organism membership is not reconstructed. Experimental study material
  is not substituted for the source attestation.
links:
- https://doi.org/10.1016/j.jas.2018.10.008
- https://doi.org/10.4172/2157-7145.1000176
related_reviews: []
```
