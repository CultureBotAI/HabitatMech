# Asphalt: controlled inoculation assay and material hierarchy

- Review: 20261213T174043Z-asphalt-inoculation-viscosity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T17:39:29.158958Z
- Finished UTC: 2026-12-13T17:40:43.020469Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph records two measured inoculation responses in road-asphalt emulsions. An exact source-parent exclusion and decision-note repair distinguish asphalt material from its containing lake. Maintained application and acceptance remain.

## Scope And Provenance

One asphalt material record and the four-month emulsion experiment of Traxler et al. 1965.

Selection: ENVO:01000460 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000460 | data/habitats/terrestrial/asphalt.yaml | generated | asphalt |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | ENVO:01000460 | Actual private validation; log SHA256 271145978a4b51034e495e41d45f4a634eba46f2e58d463d53440e6ddeba2f04. |
| overlay-v2 | passed | True | ENVO:01000460 | Actual private validation; log SHA256 d836219cf412607484ce7b288265399c6f64505d803097ad3c3fbaff7610a54b. |
| projection-strict-v2 | passed | True | ENVO:01000460 | Actual private validation; log SHA256 a4a6060598800f4000d8e65ee18a4b15c34b328519b10682dc39d96c68ccb216. |
| Maintained application and full acceptance | unavailable | True | ENVO:01000460 | Actual graph event, native histories, forced canary, full regeneration, rendered products and fresh QC remain. Running QC concerns the preceding committed batch. |

## Scientific And Domain Assessments

### Asphalt material and historical Tar label

identity: supported. Targets: ENVO:01000460.

Preserve the broad ontology material, CLOSE source mapping, related GOLD synonym and independent ontology synonyms. No exact-mapping upgrade or specimen identity is inferred.

### Containing asphalt lake is not a material superclass

grounding: concern. Targets: ENVO:01000460.

Exclude only the GOLD lake-context parent. Preserve petroleum as the ontology superclass, the terrestrial category and original provenance.

### Inoculation treatment and recovered viscosity

graph: supported. Targets: ENVO:01000460.

Two context edges and two assay-response edges describe Table 2. Both inoculations have measured responses for 1A/3A; only the N. coeliaca arm includes measurable 6A.

### Replication, controls and mechanistic limits

evidence: supported. Targets: ENVO:01000460.

One flask per condition limits generalization. Whole inoculation is the exposure; cells, saline and biochemical mechanisms were not independently isolated. No statistical significance, exact effect size, resin loss, field rate or exact taxon/protein identity is assigned.

### Count units and original-file access

provenance: supported. Targets: ENVO:01000460.

Keep the three distinct count sources separate. Original page scans are read and preserved locally. Failed PDF and ingestion routes are not represented as successful acquisition or sharing.

### Private proposal awaiting application

completeness: concern. Targets: ENVO:01000460.

The proposal and source-parent correction remain private; canonical review, actual histories, application and fresh acceptance remain. No comprehensive habitat-mechanism coverage is claimed.

## Findings

### F1: Supported asphalt assay graph is not maintained

minor / open / confirmed; issue key: asphalt-inoculation-viscosity-graph-missing.

The final four-node/four-edge proposal remains private.

### F2: Containing lake is asserted as a superclass of asphalt material

minor / open / confirmed; issue key: asphalt-material-containing-lake-parent.

The GOLD path supplies a containing-system parent that does not satisfy strictly-broader material semantics. The proposal excludes only that contribution and updates its item-review explanation.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded asphalt assay graph and strictly-broader parent correction after preceding batch acceptance.

- Refresh exact inputs and finding heads after preceding batch acceptance; preserve the review base and save the native partial assessment.
- Apply the final overlay, exact decision-note replacement and exact source-parent exclusion. Preserve identifier, definition, category, CLOSE mapping, synonyms, slug and source counts.
- Append one actual graph event and three native histories: overlay CREATE, decision EDIT and parent-exclusion CREATE, with actual access and check outcomes.
- Validate overlays, force and read the whole native canary, regenerate the complete corpus, and inspect generated and rendered products.
- Pass evidence, ontology-label, reproduction and fresh full QC gates; retain the unreplicated assay, whole-inoculation and road-asphalt limits.
- Save an applied follow-up before resolving F1 and F2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/asphalt.yaml; Whole current record | supports | Asphalt is an ENVO material with CLOSE/REVIEWED mapping, petroleum and containing-lake parents, one GOLD path, two ORGANISM assertions and no causal graph. |
| E2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC1058358/; Original pages 838-841: complete Methods, Results and Discussion; Table 2; Figures 1 and 2 visually read | supports | Each material had separate washed-culture inoculations and an uninoculated sterile control. The selected four-month Table 2 experiment reports increased recovered viscosity in measured inoculated samples. One flask per condition; no variance, significance, matched saline addition or killed-inoculum control. The unmeasurable M. ranae 6A residue is excluded from the measured comparison. |
| E3 | .temp/soil-causal-20261210/asphalt-private/exact-context.json; Decision logical row1712; GOLD path810; BioSample lookup735; triads803-805; ontology terms6749/7358/7955 and subclass edge6196 | supports | The GOLD path contains lake context while the environmental medium is asphalt. Frozen ontology makes asphalt a subclass of petroleum. Two organism assertions, six separate BioSamples and five-sample/two-study triads are different provenance units. |
| E4 | .temp/soil-causal-20261210/asphalt-source-reading-v2.json; Source identity, full-page visual reading, selected experiment and scope correction | supports | Retains page hashes and transport provenance. Road-building material does not prove manufacturing history. Relative-value discrepancies are observed without a guessed explanation. Resin degradation, surface-area mediation, modern strain identities and natural-lake extrapolation are not supported edges. |
| E5 | .temp/soil-causal-20261210/asphalt-projection-proof-v2.json; Final private overlay, native projection, two exact row changes and check logs | supports | Only graph, source-parent contribution and derived history change for this owner. The original isolation proof retains all 3217 other complete concepts unchanged; final regeneration changes only the descriptive scope string. |
| E6 | .temp/soil-causal-20261210/asphalt-proposal-reading.json; Separate content assessment of whole record/projection, overlay, diff and input rows | supports | Supports a bounded four-node/four-edge proposal and the material hierarchy correction. Private validation resolves no maintained finding. |
| E7 | .temp/soil-causal-20261210/asphalt-native-absence-addendum.json; Corrected fixed-string search in four native trees including ignored/hidden files | supports | No exact owner or source-mint references were found in structured reviews, native history, causal overlays or habitat research within the named scope. The correction avoids the earlier regex-escaping limitation. |
| E8 | .temp/soil-causal-20261210/asphalt-traxler1965-page-transports.json; Four successful original PNG transports and unmodified file hashes | supports | The four scanned pages were recovered from observed links in the real PMC HTML after PDF failures. The PDF endpoint returned HTML and was rejected. Originals are copyright-marked and local; no ingestion/publication was attempted. |
| E9 | .temp/soil-causal-20261210/asphalt-pannekens2021-library-ingest-terminal.json; Terminal exit1 and preserved original checksum | supports | The separate Pannekens2021 XML was validated but ingestion failed generically. No successful local import or shared publication is inferred; this source supplies no graph edge. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or comprehensive mechanism coverage.
- Table 2 has one flask per material/inoculation condition. No matched saline-only or killed-inoculum control, biological replication or variance estimate is reported. The graph records only the whole treatment response.
- The road-asphalt emulsion experiment does not establish natural-lake effects, manufacturing history, exact strain identities, resin degradation or a molecular mediator. The M. ranae 6A sample has no measured 25 C viscosity.
- Pannekens2021 supplied background screening only; its microcosms lacked sterile controls. Voskuhl2021/2022 and Wong2015 remain discovery-only. No edge is borrowed from the petroleum parent.
- Copyright-marked original page scans remain local. The separate Pannekens XML ingestion failed; no shared publication is claimed.
- Maintained application, actual history, canonical save and full acceptance await the preceding QC.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T174043Z-asphalt-inoculation-viscosity
kind: record
repository: CultureBotAI/HabitatMech
title: 'Asphalt: controlled inoculation assay and material hierarchy'
started_at: '2026-12-13T17:39:29.158958Z'
finished_at: '2026-12-13T17:40:43.020469Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of complete original page scans,
    current/projected records and authoritative input rows; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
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
  - path: data/habitats/other/petroleum.yaml
    sha256: 85f65ac142f65ffa68e564a5e41d95d4c64cf590603f5adb808726454d640900
    role: context
  - path: data/habitats/terrestrial/asphalt.yaml
    sha256: bcc2cbf809e09f713531998d7112a4e94e6063302ddbe4d666c40e68b316b7c1
    role: target
  - path: data/habitats/terrestrial/asphalt_lake.yaml
    sha256: 78b50a30fedca8419ae890553019b0f0532eecee6c13858d5dd5f6d77defbf16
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000460
  path: data/habitats/terrestrial/asphalt.yaml
  label: asphalt
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/asphalt.yaml
    role: Maintained target input
summary: A private graph records two measured inoculation responses in road-asphalt
  emulsions. An exact source-parent exclusion and decision-note repair distinguish
  asphalt material from its containing lake. Maintained application and acceptance
  remain.
scope:
  description: One asphalt material record and the four-month emulsion experiment
    of Traxler et al. 1965.
  selection: ENVO:01000460 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000460
  exclusions:
  - target: Natural asphalt-lake microbial mechanisms
    reason: The selected experiment concerns road-asphalt emulsions and unidentified
      historical cultures. No native GOLD sample equivalence or lake-community response
      is established.
  - target: Petroleum parent graph
    reason: The whole parent record was read for identity and hierarchy. Its causal
      graph is neither inherited nor accepted by this assessment.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/asphalt.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000460
  summary: Actual private validation; log SHA256 271145978a4b51034e495e41d45f4a634eba46f2e58d463d53440e6ddeba2f04.
- check_id: C2
  name: overlay-v2
  command: just validate-causal .temp/soil-causal-20261210/asphalt-private/asphalt-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000460
  summary: Actual private validation; log SHA256 d836219cf412607484ce7b288265399c6f64505d803097ad3c3fbaff7610a54b.
- check_id: C3
  name: projection-strict-v2
  command: just validate-strict .temp/soil-causal-20261210/asphalt-private/projection-asphalt-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000460
  summary: Actual private validation; log SHA256 a4a6060598800f4000d8e65ee18a4b15c34b328519b10682dc39d96c68ccb216.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000460
  summary: Actual graph event, native histories, forced canary, full regeneration,
    rendered products and fresh QC remain. Running QC concerns the preceding committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/asphalt.yaml
  locator: Whole current record
  summary: Asphalt is an ENVO material with CLOSE/REVIEWED mapping, petroleum and
    containing-lake parents, one GOLD path, two ORGANISM assertions and no causal
    graph.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: bcc2cbf809e09f713531998d7112a4e94e6063302ddbe4d666c40e68b316b7c1
- evidence_id: E2
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1058358/
  locator: 'Original pages 838-841: complete Methods, Results and Discussion; Table
    2; Figures 1 and 2 visually read'
  summary: Each material had separate washed-culture inoculations and an uninoculated
    sterile control. The selected four-month Table 2 experiment reports increased
    recovered viscosity in measured inoculated samples. One flask per condition; no
    variance, significance, matched saline addition or killed-inoculum control. The
    unmeasurable M. ranae 6A residue is excluded from the measured comparison.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: ac2716c3335bb0676524188ae314d3dbfc753100a710ba0807f2cc688bb7b4d0
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-private/exact-context.json
  locator: Decision logical row1712; GOLD path810; BioSample lookup735; triads803-805;
    ontology terms6749/7358/7955 and subclass edge6196
  summary: The GOLD path contains lake context while the environmental medium is asphalt.
    Frozen ontology makes asphalt a subclass of petroleum. Two organism assertions,
    six separate BioSamples and five-sample/two-study triads are different provenance
    units.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: 55176a5a640dedfc9c1a23be74445412c64d87225c76a6c7807b30c716f68e49
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-source-reading-v2.json
  locator: Source identity, full-page visual reading, selected experiment and scope
    correction
  summary: Retains page hashes and transport provenance. Road-building material does
    not prove manufacturing history. Relative-value discrepancies are observed without
    a guessed explanation. Resin degradation, surface-area mediation, modern strain
    identities and natural-lake extrapolation are not supported edges.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: 883f2c3b9a760dcbb8f277998b70e1d50ff5d1b8495a440f4d77fd9e4067c2c0
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/asphalt-projection-proof-v2.json
  locator: Final private overlay, native projection, two exact row changes and check
    logs
  summary: Only graph, source-parent contribution and derived history change for this
    owner. The original isolation proof retains all 3217 other complete concepts unchanged;
    final regeneration changes only the descriptive scope string.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: 828dd2dae08f9932547f548b74b5a20d343bc118e6961cce81a63fb1e196cb3b
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-proposal-reading.json
  locator: Separate content assessment of whole record/projection, overlay, diff and
    input rows
  summary: Supports a bounded four-node/four-edge proposal and the material hierarchy
    correction. Private validation resolves no maintained finding.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: be14e5f369d9f5921a9deec68817a5f42e0ad3ab6cc50f33d3b9729da6d04557
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-native-absence-addendum.json
  locator: Corrected fixed-string search in four native trees including ignored/hidden
    files
  summary: No exact owner or source-mint references were found in structured reviews,
    native history, causal overlays or habitat research within the named scope. The
    correction avoids the earlier regex-escaping limitation.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: 567788e096b2cdaa83a0bbb6cd10f99016f52153d8c7ba71a77e2dc852e1de6e
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-traxler1965-page-transports.json
  locator: Four successful original PNG transports and unmodified file hashes
  summary: The four scanned pages were recovered from observed links in the real PMC
    HTML after PDF failures. The PDF endpoint returned HTML and was rejected. Originals
    are copyright-marked and local; no ingestion/publication was attempted.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: de2e654a4d18f1a5f3dc7503566d184929bac923215d9c1d29fb0962702f21c4
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-pannekens2021-library-ingest-terminal.json
  locator: Terminal exit1 and preserved original checksum
  summary: The separate Pannekens2021 XML was validated but ingestion failed generically.
    No successful local import or shared publication is inferred; this source supplies
    no graph edge.
  accessed_at: '2026-12-13T17:40:43.020469Z'
  support: supports
  snapshot_sha256: ae48602575289548a848aa59d55356b2b781e570b167a41c88d09763f8d36973
assessments:
- assessment_id: A1
  area: identity
  topic: Asphalt material and historical Tar label
  outcome: supported
  target_ids:
  - ENVO:01000460
  evidence_ids:
  - E1
  - E3
  summary: Preserve the broad ontology material, CLOSE source mapping, related GOLD
    synonym and independent ontology synonyms. No exact-mapping upgrade or specimen
    identity is inferred.
- assessment_id: A2
  area: grounding
  topic: Containing asphalt lake is not a material superclass
  outcome: concern
  target_ids:
  - ENVO:01000460
  evidence_ids:
  - E1
  - E3
  - E5
  summary: Exclude only the GOLD lake-context parent. Preserve petroleum as the ontology
    superclass, the terrestrial category and original provenance.
- assessment_id: A3
  area: graph
  topic: Inoculation treatment and recovered viscosity
  outcome: supported
  target_ids:
  - ENVO:01000460
  evidence_ids:
  - E2
  - E4
  - E5
  - E6
  summary: Two context edges and two assay-response edges describe Table 2. Both inoculations
    have measured responses for 1A/3A; only the N. coeliaca arm includes measurable
    6A.
- assessment_id: A4
  area: evidence
  topic: Replication, controls and mechanistic limits
  outcome: supported
  target_ids:
  - ENVO:01000460
  evidence_ids:
  - E2
  - E4
  summary: One flask per condition limits generalization. Whole inoculation is the
    exposure; cells, saline and biochemical mechanisms were not independently isolated.
    No statistical significance, exact effect size, resin loss, field rate or exact
    taxon/protein identity is assigned.
- assessment_id: A5
  area: provenance
  topic: Count units and original-file access
  outcome: supported
  target_ids:
  - ENVO:01000460
  evidence_ids:
  - E3
  - E7
  - E8
  - E9
  summary: Keep the three distinct count sources separate. Original page scans are
    read and preserved locally. Failed PDF and ingestion routes are not represented
    as successful acquisition or sharing.
- assessment_id: A6
  area: completeness
  topic: Private proposal awaiting application
  outcome: concern
  target_ids:
  - ENVO:01000460
  evidence_ids:
  - E5
  - E6
  summary: The proposal and source-parent correction remain private; canonical review,
    actual histories, application and fresh acceptance remain. No comprehensive habitat-mechanism
    coverage is claimed.
findings:
- finding_id: F1
  issue_key: asphalt-inoculation-viscosity-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported asphalt assay graph is not maintained
  description: The final four-node/four-edge proposal remains private.
  target_ids:
  - ENVO:01000460
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/asphalt.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Scoped graph and hierarchy corrections preserve identity and
    source provenance; private checks do not resolve maintained findings.
- finding_id: F2
  issue_key: asphalt-material-containing-lake-parent
  category: grounding
  severity: minor
  status: open
  certainty: confirmed
  title: Containing lake is asserted as a superclass of asphalt material
  description: The GOLD path supplies a containing-system parent that does not satisfy
    strictly-broader material semantics. The proposal excludes only that contribution
    and updates its item-review explanation.
  target_ids:
  - ENVO:01000460
  field_paths:
  - parent_habitats
  - curation_history
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Scoped graph and hierarchy corrections preserve identity and
    source provenance; private checks do not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the bounded asphalt assay graph and strictly-broader parent correction
    after preceding batch acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:01000460
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/asphalt.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh exact inputs and finding heads after preceding batch acceptance; preserve
    the review base and save the native partial assessment.
  - Apply the final overlay, exact decision-note replacement and exact source-parent
    exclusion. Preserve identifier, definition, category, CLOSE mapping, synonyms,
    slug and source counts.
  - 'Append one actual graph event and three native histories: overlay CREATE, decision
    EDIT and parent-exclusion CREATE, with actual access and check outcomes.'
  - Validate overlays, force and read the whole native canary, regenerate the complete
    corpus, and inspect generated and rendered products.
  - Pass evidence, ontology-label, reproduction and fresh full QC gates; retain the
    unreplicated assay, whole-inoculation and road-asphalt limits.
  - Save an applied follow-up before resolving F1 and F2.
limitations:
- Same-agent partial review, not independent peer review or comprehensive mechanism
  coverage.
- Table 2 has one flask per material/inoculation condition. No matched saline-only
  or killed-inoculum control, biological replication or variance estimate is reported.
  The graph records only the whole treatment response.
- The road-asphalt emulsion experiment does not establish natural-lake effects, manufacturing
  history, exact strain identities, resin degradation or a molecular mediator. The
  M. ranae 6A sample has no measured 25 C viscosity.
- Pannekens2021 supplied background screening only; its microcosms lacked sterile
  controls. Voskuhl2021/2022 and Wong2015 remain discovery-only. No edge is borrowed
  from the petroleum parent.
- Copyright-marked original page scans remain local. The separate Pannekens XML ingestion
  failed; no shared publication is claimed.
- Maintained application, actual history, canonical save and full acceptance await
  the preceding QC.
links:
- .temp/soil-causal-20261210/asphalt-projection-proof-v2.json
- .temp/soil-causal-20261210/asphalt-proposal-reading.json
- https://pmc.ncbi.nlm.nih.gov/articles/PMC1058358/
```
