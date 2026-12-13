# Pasture O horizon: a horizon-matched grazing experiment supports measured nitrogen responses

- Review: 20261213T002104Z-pasture-o-grazing-nitrogen-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T00:19:55.362047Z
- Finished UTC: 2026-12-13T00:21:04.328197Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Martinsen et al. 2012 explicitly sampled O horizons in a randomized domestic-sheep grazing experiment. This resolves material applicability for the selected experiment and supports a private four-node, three-edge graph. The existing enrichment finding remains open because no graph has been applied to the maintained record.

## Scope And Provenance

Complete current pasture O-horizon record, exact selected native rows and parent identity, complete private candidate and projection; focused original-source review of the Location C high-density versus sheep-exclusion experiment.

Selection: One remaining graphless soil owner, revisited after a new primary study was identified.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b220a9866e | data/habitats/terrestrial/o_horizen_organic_layer.yaml | generated | pasture soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native candidate or strict record check 1 | passed | True | habitatmech:GOLD.b220a9866e | Actual terminal exit zero; log .temp/soil-causal-20261210/pasture-o-martinsen-overlay-validation.log SHA256 a20bcd03f44c7fe13db6d07c7d3f0efbef1cdbbba7bbbf50f729d6fa576cb769. |
| Native candidate or strict record check 2 | passed | True | habitatmech:GOLD.b220a9866e | Actual terminal exit zero; log .temp/soil-causal-20261210/pasture-o-martinsen-current-validation.log SHA256 186bffab329cbe196da5411ac411f25391bc8c4af62ac01cb061a2bfb6704b26. |
| Native candidate or strict record check 3 | passed | True | habitatmech:GOLD.b220a9866e | Actual terminal exit zero; log .temp/soil-causal-20261210/pasture-o-martinsen-projection-validation.log SHA256 e3f0be43090ef3183097165ff9e69c6d8ec1539708b6cd36ccc758ab79feda93. |
| Complete corpus quality gate | unavailable | True | habitatmech:GOLD.b220a9866e | QC session 14218 is running against frozen clean ed3. It does not include this private candidate. A future maintained application requires its own full acceptance. |

## Scientific And Domain Assessments

### Pasture use and explicit organic-horizon material

identity: supported. Targets: habitatmech:GOLD.b220a9866e.

Domestic-sheep grazing in the low-alpine grasslands provides the pasture setting. The study explicitly samples O horizons after removing Oi, rather than assigning an arbitrary topsoil depth to an O horizon. This is an example of the owner, not proof of experimental identity with later GOLD witnesses.

### Measured responses and their statistical scale

graph: supported. Targets: habitatmech:GOLD.b220a9866e.

An experimental stocking comparison points to two environmental parameters: operational extractable inorganic nitrogen at day zero and its proportional incubation change. A positive log-scale interaction supports the latter. No absolute release contrast, taxon, gene, microbial biomass effect or mediated causal chain is asserted.

### Replication and sample handling

evidence: supported. Targets: habitatmech:GOLD.b220a9866e.

Three enclosures per treatment are the independent units. Plot composites and repeated incubation samples remain nested observations. Day zero follows storage from August to October; it is not immediate field chemistry. Drying and sieving of the separate chemistry subsample are not assigned to the field-moist incubation material.

### Preserved native record and prior review

consistency: supported. Targets: habitatmech:GOLD.b220a9866e.

Identity, parent, source attestation, omitted zero counters, native statuses and existing history remain unchanged. The prior bounded finding is continued with new evidence and no premature resolution.

### New support remains unapplied

completeness: concern. Targets: habitatmech:GOLD.b220a9866e.

The material applicability gap for this new study is resolved, but the maintained owner still lacks a graph. The private projection is ready for guarded application after the frozen QC and persistence sequence.

## Findings

### F1: Supported pasture O-horizon nitrogen responses remain unrepresented

minor / open / confirmed; issue key: gold-b220a9866e-bounded-microbial-causal-evidence-gap.

New primary evidence matches both pasture use and the O horizon and supports two measured treatment responses. The four-node, three-edge candidate is validated privately but has not been applied. The enrichment finding therefore remains open with a narrower remaining action.

## Recommended Actions And Acceptance Checks

### R1

Apply the source-scoped native overlay after acceptance and persistence of the frozen work.

- Recheck source, candidate and exact execution-base inputs; keep earlier application batches unchanged.
- Append one actual ADD_CAUSAL_GRAPH event and one native session-history record.
- Inspect the canary and full generated diff; pass causal/strict validation, corpus reproduction, rendering and full QC.
- Preserve enclosure replication, storage/assay conditions and the log-scale interpretation, then save a follow-up review with an evidence-backed disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizen_organic_layer.yaml; Whole current record and native projection | supports | The owner is the organic O horizon of pasture soil, retaining its minted identifier, UNGROUNDED/REVIEWED statuses and ENVO:03600030 soil-horizon parent. No taxa, quantitative parameters or graph are present in the current record. Its one GOLD attestation and four historical events are preserved. |
| E2 | .temp/soil-causal-20261210/pasture-o-martinsen-current-native-context.json; Exact owner decision row 1026, definition row 349, source-label exclusion row 160, PATHS row 2597, GOLD path row 1676 and ontology soil-horizon row 10066 | supports | The qualified identity and REPLACE parent mode agree with the emitted record. Frozen GOLD counts describe one vocabulary node and zero study, organism and BioSample assertions; they are not proof that this habitat is unstudied. Physical recursive searches included hidden and ignored YAML and found no exact-owner maintained overlay. |
| E3 | https://doi.org/10.1657/1938-4246-44.1.67; Published article pages 68 and 70-72: field design, Location C sampling and incubation procedures | supports | Three blocks each contain the high, low and excluded-sheep enclosure treatments. August 2008 O-horizon samples exclude Oi and are pooled per plot. Field-moist subsamples were stored cold, then frozen at day zero or incubated in darkness at 15 C before freezing and KCl extraction. |
| E4 | https://doi.org/10.1657/1938-4246-44.1.67; Original Figure 3 page 71 and Table A2b page 82 visually inspected; Results page 75 | supports | The day zero high-versus-exclusion coefficient is positive on the natural-log concentration scale (0.5737, adjusted P=0.0085). The high-versus-exclusion by day 63-versus-day zero interaction is also positive (0.5745, adjusted P&lt;0.001), supporting a larger proportional incubation response. The final model retains 83 plots, nine enclosures, three blocks and 247 observations. |
| E5 | https://doi.org/10.1657/1938-4246-44.1.67; Discussion pages 75-76 and measured endpoint definitions pages 71-73 | supports | Trampling, nutrient return and substrate effects are proposed explanations, without isolated mediator experiments. The selected graph does not convert the response into gross microbial mineralization or field flux. Results and Discussion differ in how control/low-treatment net changes are summarized; the graph retains the explicit log-model contrast. |
| E6 | .temp/soil-causal-20261210/pasture-o-martinsen-projection-proof.json; Private native projection and three focused checks | supports | Only causal_graphs changes in the selected owner; all 3217 other complete native concepts are unchanged. Overlay and current/projected strict validation returned zero. Actual history, event, maintained application and full acceptance remain future work. |
| E7 | reviews/structured/20261212T073159Z-pasture-o-horizon-litter-experiment-scope/review.yaml; Saved finding F1 and its acceptance criteria | supports | The earlier review retained a bounded applicability gap for separate litter experiments. This new study supplies the missing owner-matched experimental evidence without rewriting the earlier review or pretending those earlier studies acquired an O-horizon designation. |

## Limits And Additional Notes

- Same-agent review of one experiment and two endpoints, not a comprehensive biological mechanism survey or independent review.
- Source reading was limited to the recorded PDF sections. Figure 3 and Table A2b were visually checked; figures for other outcomes and the full bibliography were not audited. No plot digitization or raw-data reanalysis was performed.
- The source lists 89 Location C plots, while its two plant-community counts sum to 87. The retained mixed model explicitly gives 83 plots after six exclusions. No cause is inferred for the descriptive count mismatch.
- Results describe low/control immobilization while Discussion reports positive arithmetic mean net release. The graph does not assign an exact absolute net-release contrast or resolve this difference; the directly inspected log-model interaction is the selected endpoint.
- The experiment includes combined grazing consequences, such as defoliation, trampling and excreta return. Their individual effects and microbial mediators are not isolated. No grazing-management recommendation is inferred.
- The shared-library catalog returned an empty object; get failed generically, not as a verified remote absence. Publisher and Academia downloads returned 403 HTML and were rejected. A documented public NVA OpenFile route provided the validated 17-page published article without credentials.
- The original carries a University of Colorado copyright and restricted BioOne use notice, with an institutional copyright-act license. It remains local and is not registered for shared publication. Acquisition does not establish redistribution permission.
- Exact native owner rows were read. The context capture also contains unrelated term requests that share the same parent; these are not adjudicated. Parent identity was verified in the committed ontology slice, not by a new network ontology release check.
- The maintained corpus remains frozen at ed3 during live QC. No canonical save, actual event, native history, maintained overlay, generated corpus edit, commit, push or merge is claimed for this proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T002104Z-pasture-o-grazing-nitrogen-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pasture O horizon: a horizon-matched grazing experiment supports measured
  nitrogen responses'
started_at: '2026-12-13T00:19:55.362047Z'
finished_at: '2026-12-13T00:21:04.328197Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent primary-source, figure, statistical-table
    and private-projection review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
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
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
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
  - path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
    sha256: b8593ba2fc3e324b7bd59e7dcd1f36a2ac3f4072d5fbbb716ad4745cdea6e3f1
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
- target_id: habitatmech:GOLD.b220a9866e
  path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  label: pasture soil O horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
summary: Martinsen et al. 2012 explicitly sampled O horizons in a randomized domestic-sheep
  grazing experiment. This resolves material applicability for the selected experiment
  and supports a private four-node, three-edge graph. The existing enrichment finding
  remains open because no graph has been applied to the maintained record.
scope:
  description: Complete current pasture O-horizon record, exact selected native rows
    and parent identity, complete private candidate and projection; focused original-source
    review of the Location C high-density versus sheep-exclusion experiment.
  selection: One remaining graphless soil owner, revisited after a new primary study
    was identified.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b220a9866e
  exclusions:
  - target: Other owners and other response variables in the article
    reason: The graph is confined to the O-horizon material and Location C extractable-nitrogen
      endpoints. Plant N, PRS probes, water leaching and budget estimates are not
      curated here.
checks:
- check_id: C1
  name: Native candidate or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/pasture-o-martinsen-candidate/o_horizen_organic_layer.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: Actual terminal exit zero; log .temp/soil-causal-20261210/pasture-o-martinsen-overlay-validation.log
    SHA256 a20bcd03f44c7fe13db6d07c7d3f0efbef1cdbbba7bbbf50f729d6fa576cb769.
- check_id: C2
  name: Native candidate or strict record check 2
  command: just validate-strict data/habitats/terrestrial/o_horizen_organic_layer.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: Actual terminal exit zero; log .temp/soil-causal-20261210/pasture-o-martinsen-current-validation.log
    SHA256 186bffab329cbe196da5411ac411f25391bc8c4af62ac01cb061a2bfb6704b26.
- check_id: C3
  name: Native candidate or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/pasture-o-martinsen-projection/o_horizen_organic_layer.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: Actual terminal exit zero; log .temp/soil-causal-20261210/pasture-o-martinsen-projection-validation.log
    SHA256 e3f0be43090ef3183097165ff9e69c6d8ec1539708b6cd36ccc758ab79feda93.
- check_id: C4
  name: Complete corpus quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: QC session 14218 is running against frozen clean ed3. It does not include
    this private candidate. A future maintained application requires its own full
    acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  locator: Whole current record and native projection
  summary: The owner is the organic O horizon of pasture soil, retaining its minted
    identifier, UNGROUNDED/REVIEWED statuses and ENVO:03600030 soil-horizon parent.
    No taxa, quantitative parameters or graph are present in the current record. Its
    one GOLD attestation and four historical events are preserved.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: b8593ba2fc3e324b7bd59e7dcd1f36a2ac3f4072d5fbbb716ad4745cdea6e3f1
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/pasture-o-martinsen-current-native-context.json
  locator: Exact owner decision row 1026, definition row 349, source-label exclusion
    row 160, PATHS row 2597, GOLD path row 1676 and ontology soil-horizon row 10066
  summary: The qualified identity and REPLACE parent mode agree with the emitted record.
    Frozen GOLD counts describe one vocabulary node and zero study, organism and BioSample
    assertions; they are not proof that this habitat is unstudied. Physical recursive
    searches included hidden and ignored YAML and found no exact-owner maintained
    overlay.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: 48a1351e512f9be63be148920e28287cd7c359e2a67e9b3a22de0e43a89ffacb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1657/1938-4246-44.1.67
  locator: 'Published article pages 68 and 70-72: field design, Location C sampling
    and incubation procedures'
  summary: Three blocks each contain the high, low and excluded-sheep enclosure treatments.
    August 2008 O-horizon samples exclude Oi and are pooled per plot. Field-moist
    subsamples were stored cold, then frozen at day zero or incubated in darkness
    at 15 C before freezing and KCl extraction.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: 9203f18b8968edfc927a7a5576c453cc9b080b642943f3affab54a3c04c00839
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1657/1938-4246-44.1.67
  locator: Original Figure 3 page 71 and Table A2b page 82 visually inspected; Results
    page 75
  summary: The day zero high-versus-exclusion coefficient is positive on the natural-log
    concentration scale (0.5737, adjusted P=0.0085). The high-versus-exclusion by
    day 63-versus-day zero interaction is also positive (0.5745, adjusted P<0.001),
    supporting a larger proportional incubation response. The final model retains
    83 plots, nine enclosures, three blocks and 247 observations.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: 9203f18b8968edfc927a7a5576c453cc9b080b642943f3affab54a3c04c00839
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1657/1938-4246-44.1.67
  locator: Discussion pages 75-76 and measured endpoint definitions pages 71-73
  summary: Trampling, nutrient return and substrate effects are proposed explanations,
    without isolated mediator experiments. The selected graph does not convert the
    response into gross microbial mineralization or field flux. Results and Discussion
    differ in how control/low-treatment net changes are summarized; the graph retains
    the explicit log-model contrast.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: 9203f18b8968edfc927a7a5576c453cc9b080b642943f3affab54a3c04c00839
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/pasture-o-martinsen-projection-proof.json
  locator: Private native projection and three focused checks
  summary: Only causal_graphs changes in the selected owner; all 3217 other complete
    native concepts are unchanged. Overlay and current/projected strict validation
    returned zero. Actual history, event, maintained application and full acceptance
    remain future work.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: 341af30a80b1af31c2475902977f20b55f083a0ac56b265f4858b3a81d21e644
- evidence_id: E7
  kind: record_content
  reference: reviews/structured/20261212T073159Z-pasture-o-horizon-litter-experiment-scope/review.yaml
  locator: Saved finding F1 and its acceptance criteria
  summary: The earlier review retained a bounded applicability gap for separate litter
    experiments. This new study supplies the missing owner-matched experimental evidence
    without rewriting the earlier review or pretending those earlier studies acquired
    an O-horizon designation.
  accessed_at: '2026-12-13T00:21:04.328197Z'
  support: supports
  snapshot_sha256: a8ab7fac6c1de9cbd5886cb583aaf809930f2a7cac7cfc7e34d68af032009674
assessments:
- assessment_id: A1
  area: identity
  topic: Pasture use and explicit organic-horizon material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Domestic-sheep grazing in the low-alpine grasslands provides the pasture
    setting. The study explicitly samples O horizons after removing Oi, rather than
    assigning an arbitrary topsoil depth to an O horizon. This is an example of the
    owner, not proof of experimental identity with later GOLD witnesses.
- assessment_id: A2
  area: graph
  topic: Measured responses and their statistical scale
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E3
  - E4
  - E5
  summary: 'An experimental stocking comparison points to two environmental parameters:
    operational extractable inorganic nitrogen at day zero and its proportional incubation
    change. A positive log-scale interaction supports the latter. No absolute release
    contrast, taxon, gene, microbial biomass effect or mediated causal chain is asserted.'
- assessment_id: A3
  area: evidence
  topic: Replication and sample handling
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E3
  - E4
  summary: Three enclosures per treatment are the independent units. Plot composites
    and repeated incubation samples remain nested observations. Day zero follows storage
    from August to October; it is not immediate field chemistry. Drying and sieving
    of the separate chemistry subsample are not assigned to the field-moist incubation
    material.
- assessment_id: A4
  area: consistency
  topic: Preserved native record and prior review
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: Identity, parent, source attestation, omitted zero counters, native statuses
    and existing history remain unchanged. The prior bounded finding is continued
    with new evidence and no premature resolution.
- assessment_id: A5
  area: completeness
  topic: New support remains unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  summary: The material applicability gap for this new study is resolved, but the
    maintained owner still lacks a graph. The private projection is ready for guarded
    application after the frozen QC and persistence sequence.
findings:
- finding_id: F1
  issue_key: gold-b220a9866e-bounded-microbial-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported pasture O-horizon nitrogen responses remain unrepresented
  description: New primary evidence matches both pasture use and the O horizon and
    supports two measured treatment responses. The four-node, three-edge candidate
    is validated privately but has not been applied. The enrichment finding therefore
    remains open with a narrower remaining action.
  target_ids:
  - habitatmech:GOLD.b220a9866e
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Proposed native pasture O-horizon overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Continue the existing goal-specific enrichment issue; evidence
    availability has improved while maintained implementation remains absent.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T073159Z-pasture-o-horizon-litter-experiment-scope
    finding_id: F1
actions:
- action_id: R1
  description: Apply the source-scoped native overlay after acceptance and persistence
    of the frozen work.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.b220a9866e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Proposed native pasture O-horizon overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck source, candidate and exact execution-base inputs; keep earlier application
    batches unchanged.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session-history record.
  - Inspect the canary and full generated diff; pass causal/strict validation, corpus
    reproduction, rendering and full QC.
  - Preserve enclosure replication, storage/assay conditions and the log-scale interpretation,
    then save a follow-up review with an evidence-backed disposition.
limitations:
- Same-agent review of one experiment and two endpoints, not a comprehensive biological
  mechanism survey or independent review.
- Source reading was limited to the recorded PDF sections. Figure 3 and Table A2b
  were visually checked; figures for other outcomes and the full bibliography were
  not audited. No plot digitization or raw-data reanalysis was performed.
- The source lists 89 Location C plots, while its two plant-community counts sum to
  87. The retained mixed model explicitly gives 83 plots after six exclusions. No
  cause is inferred for the descriptive count mismatch.
- Results describe low/control immobilization while Discussion reports positive arithmetic
  mean net release. The graph does not assign an exact absolute net-release contrast
  or resolve this difference; the directly inspected log-model interaction is the
  selected endpoint.
- The experiment includes combined grazing consequences, such as defoliation, trampling
  and excreta return. Their individual effects and microbial mediators are not isolated.
  No grazing-management recommendation is inferred.
- The shared-library catalog returned an empty object; get failed generically, not
  as a verified remote absence. Publisher and Academia downloads returned 403 HTML
  and were rejected. A documented public NVA OpenFile route provided the validated
  17-page published article without credentials.
- The original carries a University of Colorado copyright and restricted BioOne use
  notice, with an institutional copyright-act license. It remains local and is not
  registered for shared publication. Acquisition does not establish redistribution
  permission.
- Exact native owner rows were read. The context capture also contains unrelated term
  requests that share the same parent; these are not adjudicated. Parent identity
  was verified in the committed ontology slice, not by a new network ontology release
  check.
- The maintained corpus remains frozen at ed3 during live QC. No canonical save, actual
  event, native history, maintained overlay, generated corpus edit, commit, push or
  merge is claimed for this proposal.
links:
- https://doi.org/10.1657/1938-4246-44.1.67
- https://hdl.handle.net/11250/2467498
```
