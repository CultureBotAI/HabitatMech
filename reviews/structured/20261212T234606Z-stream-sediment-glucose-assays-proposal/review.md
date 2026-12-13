# Stream sediment: separate glucose responses in nitrification and oxygen-consumption assays

- Review: 20261212T234606Z-stream-sediment-glucose-assays-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T23:44:19.311987Z
- Finished UTC: 2026-12-12T23:46:06.301742Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Juday Creek sediment experiments support reduced assay-estimated nitrification and increased oxygen consumption after glucose addition. The private five-node, four-edge graph keeps the two assay protocols and experimental units separate. Native projection changes only causal_graphs for the selected owner; the proposal remains unapplied.

## Scope And Provenance

Whole current stream-sediment record, exact native source rows, complete private candidate and native projection; primary-source assessment restricted to experiments 1 and 2 of Strauss and Lamberti 2000.

Selection: One ungraphed soil-adjacent sediment owner from the frozen corpus inventory, selected after material provenance and controlled intervention evidence were obtained.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002127 | data/habitats/terrestrial/stream_sediment.yaml | generated | stream sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native candidate or strict record validation 1 | passed | True | ENVO:00002127 | Observed exit zero; log .temp/soil-causal-20261210/stream-sediment-strauss-v2-overlay-validation.log SHA256 9e1313db30290edaa2e29d29bbc009eef608362854ab30c1ac1a415b38746752. Focused validation only. |
| Native candidate or strict record validation 2 | passed | True | ENVO:00002127 | Observed exit zero; log .temp/soil-causal-20261210/stream-sediment-strauss-v2-current-validation.log SHA256 2ed13d3ad0782eecb98b9f507b65c3a88de2d05498d5619b030df379ab9a9985. Focused validation only. |
| Native candidate or strict record validation 3 | passed | True | ENVO:00002127 | Observed exit zero; log .temp/soil-causal-20261210/stream-sediment-strauss-v2-projection-validation.log SHA256 a1334b62213d746e1c11abc7ee93cbc8f0a55e3ffda5ea6e8162101f1f4e9cc1. Focused validation only. |
| Frozen full corpus quality gate | unavailable | True | ENVO:00002127 | The existing full QC session 18510 is still running on clean dc13 and has emitted a failure marker after 70 percent progress; the terminal diagnostic and exit code are not yet available. It evaluates the committed corpus and does not accept this private proposal. A future maintained application requires its own complete acceptance. |

## Scientific And Domain Assessments

### Generic stream-sediment owner and selected material

identity: supported. Targets: ENVO:00002127.

Juday Creek sand-silt sediment is a bounded example of the generic stream-sediment material owner. The native identifier, category, broader sediment parent and source mint remain unchanged. Sand removed for elemental analysis is not described as removed from the incubations.

### Separate assays and operational endpoints

graph: supported. Targets: ENVO:00002127.

Two EXPERIMENTAL_FACTOR nodes preserve distinct glucose interventions and protocols. One decreases an ENVIRONMENTAL_PARAMETER representing the inhibitor-based nitrification estimate; the other increases consumption of CHEMICAL dissolved oxygen. The two responses are not joined into a demonstrated mediation chain.

### Replication and source interpretation

evidence: supported. Targets: ENVO:00002127.

Four paired-flask units are retained for nitrification and five flasks for oxygen consumption. Original Figure 2 supports each selected treatment contrast at the caption threshold. No exact digitized effect, field flux or independent stream replication is asserted; the paper wording about ammonium competition is treated as a hypothesis.

### Native provenance, source associations and status

consistency: supported. Targets: ENVO:00002127.

The 1445-count TAXON unit, score, 25 imported associations and SEEDED status remain intact. No organism association is promoted to a causal actor or independently verified resident. The missing definition in this record and the ontology slice is retained as context, not adjudicated in this graph-only assessment.

### Supported response absent from maintained graph

completeness: concern. Targets: ENVO:00002127.

The maintained record lacks the source-supported assay responses. The private native projection is suitable for a guarded follow-up but has not been applied or accepted.

## Findings

### F1: Supported laboratory glucose responses are not represented

minor / open / confirmed; issue key: stream-sediment-glucose-assay-responses-unrepresented.

The current stream-sediment owner has no graph for the selected nitrification and oxygen-consumption experiments. The figure-checked private candidate supplies a bounded five-node, four-edge representation without adding an ammonium-competition mediator.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed native overlay after the frozen acceptance sequence and a current-base recheck.

- Recheck candidate, original-source and execution-base hashes; preserve separate application scopes.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history carrying the evidence and limitations.
- Inspect the native canary and full generated diff, then complete overlay/strict validation, corpus reproduction, rendering and full QC.
- Retain the assay-specific replication, initial-dose wording, operational endpoint assumptions, native source associations and status.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/stream_sediment.yaml; Whole current record and complete generated projection | supports | The owner ENVO:00002127 is EXACT and SEEDED with sediment ENVO:00002007 as parent. It has one PREGO attestation with 1445 TAXON assertions, score 1.43365, and 25 labeled associations. The private projection preserves these fields, the related plural synonym and seeded history. |
| E2 | .temp/soil-causal-20261210/stream-sediment-current-native-context.json; PATHS row 637; ontology term row 7217, parent edge 5327 and child edge 5336; PREGO habitat row 58 and taxon rows 6081-6105; exact-owner recursive searches | supports | Exact native rows establish the stream-sediment owner. Physical recursive searches included ignored and hidden YAML in maintained overlays, canonical reviews and private review drafts, with no prior exact-owner overlay or review found in those trees. Related cave-stream text is not assigned to this owner. |
| E3 | https://doi.org/10.4319/lo.2000.45.8.1854; Original publisher PDF title and abstract, page 1854; Experimental design, page 1855 | supports | Sand-silt sediment from the margin of a woodland reach of Juday Creek was sieved at 0.64 cm and incubated with unfiltered stream water within 24 hours. The selected amendment is initially 30 mg glucose-carbon/L. Experiments 1 and 2 have four flask pairs and five flasks per treatment, respectively. |
| E4 | https://doi.org/10.4319/lo.2000.45.8.1854; Procedures and Effect of C:N ratio, page 1856; original Figure 2A and caption, page 1857 | supports | The nitrification estimate uses ammonium changes in paired nitrapyrin-plus-DMSO and solvent-control flasks over 72 hours at 27 C with shaking. Glucose-only lowers the estimate to near zero. Original Figure 2A assigns control group a and glucose-only group c; the caption identifies distinct Tukey groups at P &lt; 0.05. |
| E5 | https://doi.org/10.4319/lo.2000.45.8.1854; Procedures, page 1856; Effect of C:N ratio and original Figure 2B, page 1857 | supports | The oxygen assay uses a separate 24-hour preincubation, then vessel filling, sealing and five hours unshaken near 25 C. Glucose-only increases respiration derived from dissolved-oxygen loss, with groups b versus a for the control. The graph retains oxygen consumption rather than a carbon-flux conversion using an assumed respiratory quotient. |
| E6 | .temp/soil-causal-20261210/stream-sediment-strauss-v2-projection-proof.json; Native projection and three focused validations | supports | One graph with five nodes and four edges changes only this owner. All 3217 other complete native concepts are unchanged. Overlay and current/projected strict checks returned zero. No actual event, native history or maintained application occurred. |

## Limits And Additional Notes

- Same-agent review of one study and two contrasts; not independent review or a complete stream-sediment mechanistic survey.
- The original article text was read in full. Publisher PDF pages 1-4 were visually inspected, including Methods, Figure 2A/B and their caption. No numerical plot digitization or raw-data reanalysis was performed.
- Publisher and USGS metadata verified the DOI and bibliographic identity. Shared-library get failed generically; the public PDF route returned HTTP 403. The existing authenticated Wiley TDM transport returned the validated six-page original, which remains local.
- An earlier private draft called the Academia.edu text copy author-hosted without verifying the uploader. That wording is corrected by the publisher-original provenance in this revision; the historical draft is not used as evidence of authorship.
- The source caption shortens the dose to 30 mg/L glucose, whereas Methods and abstract specify 30 mg glucose-carbon/L. The candidate follows the explicit carbon dose and records the discrepancy.
- The inhibitor-based estimate assumes nitrapyrin does not alter ammonification or heterotrophic ammonium uptake. Oxygen consumption is not allocated to an isolated taxon, gene or exclusively heterotrophic sink.
- Imported taxon identities, residency and characteristic status were not independently reverified. They are outside the graph claim and no actor is inferred from them.
- Full QC has an observed failure marker but no terminal diagnostic yet. No maintained application, actual event, native history, review save, commit or merge occurred during preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T234606Z-stream-sediment-glucose-assays-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Stream sediment: separate glucose responses in nitrification and oxygen-consumption
  assays'
started_at: '2026-12-12T23:44:19.311987Z'
finished_at: '2026-12-12T23:46:06.301742Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent primary-source reading, original-figure inspection
    and private-candidate review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/stream_sediment.yaml
    sha256: c197b42a62281ca13222087d700f9eeaaac887cfd15941ccc6cfd43d90ce7dab
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002127
  path: data/habitats/terrestrial/stream_sediment.yaml
  label: stream sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_sediment.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
summary: Juday Creek sediment experiments support reduced assay-estimated nitrification
  and increased oxygen consumption after glucose addition. The private five-node,
  four-edge graph keeps the two assay protocols and experimental units separate. Native
  projection changes only causal_graphs for the selected owner; the proposal remains
  unapplied.
scope:
  description: Whole current stream-sediment record, exact native source rows, complete
    private candidate and native projection; primary-source assessment restricted
    to experiments 1 and 2 of Strauss and Lamberti 2000.
  selection: One ungraphed soil-adjacent sediment owner from the frozen corpus inventory,
    selected after material provenance and controlled intervention evidence were obtained.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002127
  exclusions:
  - target: Other habitat owners, PREGO organism interpretations and the leaf-leachate
      experiment
    reason: The assessment concerns one generic stream-sediment owner and two glucose-only
      versus control contrasts. It does not adjudicate taxon residency or the entire
      nitrogen cycle.
checks:
- check_id: C1
  name: Native candidate or strict record validation 1
  command: just validate-causal .temp/soil-causal-20261210/stream-sediment-strauss-v2-candidate/stream_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002127
  summary: Observed exit zero; log .temp/soil-causal-20261210/stream-sediment-strauss-v2-overlay-validation.log
    SHA256 9e1313db30290edaa2e29d29bbc009eef608362854ab30c1ac1a415b38746752. Focused
    validation only.
- check_id: C2
  name: Native candidate or strict record validation 2
  command: just validate-strict data/habitats/terrestrial/stream_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002127
  summary: Observed exit zero; log .temp/soil-causal-20261210/stream-sediment-strauss-v2-current-validation.log
    SHA256 2ed13d3ad0782eecb98b9f507b65c3a88de2d05498d5619b030df379ab9a9985. Focused
    validation only.
- check_id: C3
  name: Native candidate or strict record validation 3
  command: just validate-strict .temp/soil-causal-20261210/stream-sediment-strauss-v2-projection/stream_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002127
  summary: Observed exit zero; log .temp/soil-causal-20261210/stream-sediment-strauss-v2-projection-validation.log
    SHA256 a1334b62213d746e1c11abc7ee93cbc8f0a55e3ffda5ea6e8162101f1f4e9cc1. Focused
    validation only.
- check_id: C4
  name: Frozen full corpus quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002127
  summary: The existing full QC session 18510 is still running on clean dc13 and has
    emitted a failure marker after 70 percent progress; the terminal diagnostic and
    exit code are not yet available. It evaluates the committed corpus and does not
    accept this private proposal. A future maintained application requires its own
    complete acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/stream_sediment.yaml
  locator: Whole current record and complete generated projection
  summary: The owner ENVO:00002127 is EXACT and SEEDED with sediment ENVO:00002007
    as parent. It has one PREGO attestation with 1445 TAXON assertions, score 1.43365,
    and 25 labeled associations. The private projection preserves these fields, the
    related plural synonym and seeded history.
  accessed_at: '2026-12-12T23:46:06.301742Z'
  support: supports
  snapshot_sha256: c197b42a62281ca13222087d700f9eeaaac887cfd15941ccc6cfd43d90ce7dab
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/stream-sediment-current-native-context.json
  locator: PATHS row 637; ontology term row 7217, parent edge 5327 and child edge
    5336; PREGO habitat row 58 and taxon rows 6081-6105; exact-owner recursive searches
  summary: Exact native rows establish the stream-sediment owner. Physical recursive
    searches included ignored and hidden YAML in maintained overlays, canonical reviews
    and private review drafts, with no prior exact-owner overlay or review found in
    those trees. Related cave-stream text is not assigned to this owner.
  accessed_at: '2026-12-12T23:46:06.301742Z'
  support: supports
  snapshot_sha256: f0321c61e4bac2c30c86665b6136385a0eedfa7456df293d2841451aa4ecae69
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4319/lo.2000.45.8.1854
  locator: Original publisher PDF title and abstract, page 1854; Experimental design,
    page 1855
  summary: Sand-silt sediment from the margin of a woodland reach of Juday Creek was
    sieved at 0.64 cm and incubated with unfiltered stream water within 24 hours.
    The selected amendment is initially 30 mg glucose-carbon/L. Experiments 1 and
    2 have four flask pairs and five flasks per treatment, respectively.
  accessed_at: '2026-12-12T23:46:06.301742Z'
  support: supports
  snapshot_sha256: 83f8f2fef5e5734d8803c9cddeaf4034a0437a010adbef5463821487246d6690
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4319/lo.2000.45.8.1854
  locator: Procedures and Effect of C:N ratio, page 1856; original Figure 2A and caption,
    page 1857
  summary: The nitrification estimate uses ammonium changes in paired nitrapyrin-plus-DMSO
    and solvent-control flasks over 72 hours at 27 C with shaking. Glucose-only lowers
    the estimate to near zero. Original Figure 2A assigns control group a and glucose-only
    group c; the caption identifies distinct Tukey groups at P < 0.05.
  accessed_at: '2026-12-12T23:46:06.301742Z'
  support: supports
  snapshot_sha256: 83f8f2fef5e5734d8803c9cddeaf4034a0437a010adbef5463821487246d6690
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.4319/lo.2000.45.8.1854
  locator: Procedures, page 1856; Effect of C:N ratio and original Figure 2B, page
    1857
  summary: The oxygen assay uses a separate 24-hour preincubation, then vessel filling,
    sealing and five hours unshaken near 25 C. Glucose-only increases respiration
    derived from dissolved-oxygen loss, with groups b versus a for the control. The
    graph retains oxygen consumption rather than a carbon-flux conversion using an
    assumed respiratory quotient.
  accessed_at: '2026-12-12T23:46:06.301742Z'
  support: supports
  snapshot_sha256: 83f8f2fef5e5734d8803c9cddeaf4034a0437a010adbef5463821487246d6690
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/stream-sediment-strauss-v2-projection-proof.json
  locator: Native projection and three focused validations
  summary: One graph with five nodes and four edges changes only this owner. All 3217
    other complete native concepts are unchanged. Overlay and current/projected strict
    checks returned zero. No actual event, native history or maintained application
    occurred.
  accessed_at: '2026-12-12T23:46:06.301742Z'
  support: supports
  snapshot_sha256: 4a5c73cea7e43ee904c0ec63cf4f1260cd82d4b6aa27af25212e6281cbf3076c
assessments:
- assessment_id: A1
  area: identity
  topic: Generic stream-sediment owner and selected material
  outcome: supported
  target_ids:
  - ENVO:00002127
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Juday Creek sand-silt sediment is a bounded example of the generic stream-sediment
    material owner. The native identifier, category, broader sediment parent and source
    mint remain unchanged. Sand removed for elemental analysis is not described as
    removed from the incubations.
- assessment_id: A2
  area: graph
  topic: Separate assays and operational endpoints
  outcome: supported
  target_ids:
  - ENVO:00002127
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Two EXPERIMENTAL_FACTOR nodes preserve distinct glucose interventions and
    protocols. One decreases an ENVIRONMENTAL_PARAMETER representing the inhibitor-based
    nitrification estimate; the other increases consumption of CHEMICAL dissolved
    oxygen. The two responses are not joined into a demonstrated mediation chain.
- assessment_id: A3
  area: evidence
  topic: Replication and source interpretation
  outcome: supported
  target_ids:
  - ENVO:00002127
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Four paired-flask units are retained for nitrification and five flasks
    for oxygen consumption. Original Figure 2 supports each selected treatment contrast
    at the caption threshold. No exact digitized effect, field flux or independent
    stream replication is asserted; the paper wording about ammonium competition is
    treated as a hypothesis.
- assessment_id: A4
  area: consistency
  topic: Native provenance, source associations and status
  outcome: supported
  target_ids:
  - ENVO:00002127
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The 1445-count TAXON unit, score, 25 imported associations and SEEDED status
    remain intact. No organism association is promoted to a causal actor or independently
    verified resident. The missing definition in this record and the ontology slice
    is retained as context, not adjudicated in this graph-only assessment.
- assessment_id: A5
  area: completeness
  topic: Supported response absent from maintained graph
  outcome: concern
  target_ids:
  - ENVO:00002127
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  summary: The maintained record lacks the source-supported assay responses. The private
    native projection is suitable for a guarded follow-up but has not been applied
    or accepted.
findings:
- finding_id: F1
  issue_key: stream-sediment-glucose-assay-responses-unrepresented
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:00002127
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_sediment.yaml
    role: Proposed native causal overlay for stream sediment
  title: Supported laboratory glucose responses are not represented
  description: The current stream-sediment owner has no graph for the selected nitrification
    and oxygen-consumption experiments. The figure-checked private candidate supplies
    a bounded five-node, four-edge representation without adding an ammonium-competition
    mediator.
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Non-blocking goal-specific enrichment supported by an inspected
    primary experiment; no unsupported existing causal edge is alleged.
actions:
- action_id: R1
  description: Apply the reviewed native overlay after the frozen acceptance sequence
    and a current-base recheck.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_sediment.yaml
    role: Proposed native causal overlay for stream sediment
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck candidate, original-source and execution-base hashes; preserve separate
    application scopes.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history carrying
    the evidence and limitations.
  - Inspect the native canary and full generated diff, then complete overlay/strict
    validation, corpus reproduction, rendering and full QC.
  - Retain the assay-specific replication, initial-dose wording, operational endpoint
    assumptions, native source associations and status.
limitations:
- Same-agent review of one study and two contrasts; not independent review or a complete
  stream-sediment mechanistic survey.
- The original article text was read in full. Publisher PDF pages 1-4 were visually
  inspected, including Methods, Figure 2A/B and their caption. No numerical plot digitization
  or raw-data reanalysis was performed.
- Publisher and USGS metadata verified the DOI and bibliographic identity. Shared-library
  get failed generically; the public PDF route returned HTTP 403. The existing authenticated
  Wiley TDM transport returned the validated six-page original, which remains local.
- An earlier private draft called the Academia.edu text copy author-hosted without
  verifying the uploader. That wording is corrected by the publisher-original provenance
  in this revision; the historical draft is not used as evidence of authorship.
- The source caption shortens the dose to 30 mg/L glucose, whereas Methods and abstract
  specify 30 mg glucose-carbon/L. The candidate follows the explicit carbon dose and
  records the discrepancy.
- The inhibitor-based estimate assumes nitrapyrin does not alter ammonification or
  heterotrophic ammonium uptake. Oxygen consumption is not allocated to an isolated
  taxon, gene or exclusively heterotrophic sink.
- Imported taxon identities, residency and characteristic status were not independently
  reverified. They are outside the graph claim and no actor is inferred from them.
- Full QC has an observed failure marker but no terminal diagnostic yet. No maintained
  application, actual event, native history, review save, commit or merge occurred
  during preparation.
```
