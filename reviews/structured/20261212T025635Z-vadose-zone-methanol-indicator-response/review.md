# Vadose zone: methanol amendment and a bounded dye response

- Review: 20261212T025635Z-vadose-zone-methanol-indicator-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T02:43:00Z
- Finished UTC: 2026-12-12T02:56:35Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph captures the qualitative resazurin-indicator response to methanol addition in a defined Hanford vadose-sediment experiment. The comparison preserves its duplicate-tube, moisture and time scope. It does not assert measured contaminant removal, field efficacy or an exclusively microbial mechanism. Native identity and provenance remain unchanged; application is pending.

## Scope And Provenance

Whole maintained owner, exact native context, selected original experimental comparison and complete private projection.

Selection: One graphless setting owner retained in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000328 | data/habitats/terrestrial/vadose_zone.yaml | generated | vadose zone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private schema validation | passed | True | ENVO:00000328 | Observed terminal exit 0 and verified log hash. |
| Private strict validation | passed | True | ENVO:00000328 | Observed terminal exit 0 and verified log hash. |
| Complete-concept isolation proof | passed | True | ENVO:00000328 | Only the intended causal_graphs field changes; all 3,217 other complete concepts remain identical. |
| Private evidence format preflight | passed | True | ENVO:00000328 | Two NO_QUOTE items, zero errors; format validation does not independently certify scientific support. |
| Applied repository gates | skipped | True | ENVO:00000328 | No maintained application. The separate clean-snapshot full QC does not validate this private proposal. |

## Scientific And Domain Assessments

### Setting identity and source units

identity: supported. Targets: ENVO:00000328.

Retain the vadose-zone interface and solid-layer parents. A sampled sediment is material from this setting; the setting is not a broader material superclass. Later BioSample summaries do not replace the frozen source counts.

### Treatment and measured endpoint

graph: supported. Targets: ENVO:00000328.

Table 3 supports the selected methanol versus unamended comparison. The endpoint is dye reduction, not quantified microbial respiration, oxygen consumption or chromium speciation.

### Replication and reporting limitations

evidence: concern. Targets: ENVO:00000328.

Two experimental replicates from one core do not establish independent field replication. A generic sterile-control row does not establish a matched sterile methanol contrast. The discussion overstates consistency of other negative controls.

## Findings

### F1: A bounded sediment-incubation response is unrepresented

minor / open / confirmed; issue key: envo-00000328-vadose-sediment-indicator-graph-gap.

The inspected original experiment supports a qualitative treatment response currently absent from this owner. The proposed graph must retain the measured indicator endpoint and its experimental scope.

## Recommended Actions And Acceptance Checks

### A1

Persist the scientific assessment and apply only the reviewed bounded overlay with actual events.

- Append actual curation and session-history events, force the canary and read the whole generated target.
- Preserve identity, parents, source units, existing history and all other non-graph fields.
- Retain the indicator endpoint and selected time/moisture contrast; do not infer field removal or a unique biological mediator.
- Pass causal, strict, evidence, history, reproduction, product, ontology and full QC gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vadose_zone.yaml; Whole maintained record and exact native source, parent, ontology and PATHS rows | supports | The owner is an interface and solid layer. Its contextual soil parent is already excluded. Frozen zero counters are omitted; later 54 BioSamples and one-study triads remain separate source evidence. |
| E2 | https://doi.org/10.2172/1489412; PNNL-28055 Methods section 2.1 and original Table 3, printed pages 7-9 | supports | A methanol treatment of Hanford core C9632 sediment yields pink indicator in both replicates at 4 percent volumetric water content on day 19, while both unamended replicates remain blue. The table and caption were visually inspected. |
| E3 | https://doi.org/10.2172/1489412; Original Methods, Table 3 and Discussion section 2.3 | supports | The indicator measures an ordinal dye response. Contaminant reduction and respiration rates are not directly established by this comparison. Some 8 percent unamended entries contradict the blanket discussion statement about negative controls; those entries are not used. |
| E4 | src/habitatmech/seed.py; Complete native projection and all-concept comparison | supports | Only this owner gains the three-node two-edge graph. All existing fields, history and the other 3,217 complete concepts remain identical. |

## Limits And Additional Notes

- Private proposal only; no maintained graph, actual event, saved review or completion credit.
- Whole owner, exact current source rows and complete private projection were read. Hidden/ignored-inclusive review search found two saprolite reviews mentioning this setting as context. Their target membership and findings concern three different owners; they are not claimed as full prior reviews of this target.
- The original 34-page report was validated by title, report number, authors and OSTI DOI metadata. Cover, disclaimer and original Methods/Table 3 were visually inspected. Sections 2.1, 2.2 and 2.3 were read; the remaining experiments, bibliography and raw data were not audited.
- Two biological duplicates are reported for the selected tubes. They share one collected core; no independent field replication or formal significance test is claimed.
- The generic sterile-control row is not an explicitly matched sterile methanol treatment. The graph does not isolate biological from chemical contributions to the indicator response.
- Table 3 and the discussion disagree about some unamended 8 percent controls. Only the consistent 4 percent day-19 comparison is selected.
- Methods and the table caption describe dye dose differently; final dye concentration is not reconstructed. Heating to 60 C is stated for moisture determination and is not assumed to describe all experimental sediment preparation.
- The report is a technical interim report, not represented as a peer-reviewed journal article. Ongoing work on the second core C9607 is not transferred to this graph.
- A preceding Waterhouse (2025) lead remains unselected: the repository download returned a browser challenge, the publisher API supplied metadata only, original figures were not visually inspected and manuscript numerical summaries were inconsistent. No causal edge is drawn from that lead.
- The report was acquired from its official OSTI endpoint after the PNNL endpoint returned HTTP 403 and the library get failed generically. These failures do not establish remote absence.
- Automatic approval review rejected registration of the full report because redistribution rights are unknown. The original remains local; the registration process did not start and shared availability is not claimed. No indirect upload or retry was attempted.
- The separate full QC evaluates the committed baseline. This private proposal is not part of that gate and does not establish whole-goal completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T025635Z-vadose-zone-methanol-indicator-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Vadose zone: methanol amendment and a bounded dye response'
started_at: '2026-12-12T02:43:00Z'
finished_at: '2026-12-12T02:56:35Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole owner, exact source
    context and original experimental methods and table; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private graph captures the qualitative resazurin-indicator response to
  methanol addition in a defined Hanford vadose-sediment experiment. The comparison
  preserves its duplicate-tube, moisture and time scope. It does not assert measured
  contaminant removal, field efficacy or an exclusively microbial mechanism. Native
  identity and provenance remain unchanged; application is pending.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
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
  - path: data/habitats/terrestrial/vadose_zone.yaml
    sha256: b5b5f24b0951f518bd2a77ed15b095c659abcdc0c8612d2840fd6764a8573742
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
- target_id: ENVO:00000328
  path: data/habitats/terrestrial/vadose_zone.yaml
  label: vadose zone
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source or parent context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Proposed causal overlay owner; currently absent
scope:
  description: Whole maintained owner, exact native context, selected original experimental
    comparison and complete private projection.
  selection: One graphless setting owner retained in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000328
  exclusions:
  - target: Other substrates, moisture treatments, contaminant-remediation experiments
      and general vadose-zone pathways
    reason: Only the inspected 4 percent water-content, day-19 methanol comparison
      is proposed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vadose_zone.yaml
  locator: Whole maintained record and exact native source, parent, ontology and PATHS
    rows
  summary: The owner is an interface and solid layer. Its contextual soil parent is
    already excluded. Frozen zero counters are omitted; later 54 BioSamples and one-study
    triads remain separate source evidence.
  accessed_at: '2026-12-12T02:56:35Z'
  support: supports
  snapshot_sha256: 8f93d294ebfb9d87ad918fd8ef553fd80947812efb32e60183b7159e8b38ef2b
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2172/1489412
  locator: PNNL-28055 Methods section 2.1 and original Table 3, printed pages 7-9
  summary: A methanol treatment of Hanford core C9632 sediment yields pink indicator
    in both replicates at 4 percent volumetric water content on day 19, while both
    unamended replicates remain blue. The table and caption were visually inspected.
  accessed_at: '2026-12-12T02:56:35Z'
  support: supports
  snapshot_sha256: da3d602302dab5fbd6c8e795ac198607bf5e361d03dd56368f80eefafeddf3e1
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2172/1489412
  locator: Original Methods, Table 3 and Discussion section 2.3
  summary: The indicator measures an ordinal dye response. Contaminant reduction and
    respiration rates are not directly established by this comparison. Some 8 percent
    unamended entries contradict the blanket discussion statement about negative controls;
    those entries are not used.
  accessed_at: '2026-12-12T02:56:35Z'
  support: supports
  snapshot_sha256: 19b3e1d15814d4d5114d6ee910b47207e6e5c40773e2b868d76588a0a6848f40
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete native projection and all-concept comparison
  summary: Only this owner gains the three-node two-edge graph. All existing fields,
    history and the other 3,217 complete concepts remain identical.
  accessed_at: '2026-12-12T02:56:35Z'
  support: supports
  snapshot_sha256: 8fcc239e8d0def7e24d350d5e1f5eaa7ff018fe61e6c0db45458fecd2ecfb2f8
checks:
- check_id: C1
  name: Private schema validation
  command: just validate-causal .temp/soil-causal-20261210/vadose-pnnl28055-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: Observed terminal exit 0 and verified log hash.
- check_id: C2
  name: Private strict validation
  command: just validate-strict .temp/soil-causal-20261210/vadose-pnnl28055-proof/vadose_zone.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: Observed terminal exit 0 and verified log hash.
- check_id: C3
  name: Complete-concept isolation proof
  command: uv run python .temp/soil-causal-20261210/prove_vadose_pnnl28055.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: Only the intended causal_graphs field changes; all 3,217 other complete
    concepts remain identical.
- check_id: C4
  name: Private evidence format preflight
  command: Pinned CLAW evidence validator on private projection without exception
    waivers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: Two NO_QUOTE items, zero errors; format validation does not independently
    certify scientific support.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000328
  summary: No maintained application. The separate clean-snapshot full QC does not
    validate this private proposal.
findings:
- finding_id: F1
  issue_key: envo-00000328-vadose-sediment-indicator-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A bounded sediment-incubation response is unrepresented
  description: The inspected original experiment supports a qualitative treatment
    response currently absent from this owner. The proposed graph must retain the
    measured indicator endpoint and its experimental scope.
  target_ids:
  - ENVO:00000328
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not a claim that every vadose-zone
    mechanism is known or required by the schema.
assessments:
- assessment_id: A1
  area: identity
  topic: Setting identity and source units
  outcome: supported
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E4
  summary: Retain the vadose-zone interface and solid-layer parents. A sampled sediment
    is material from this setting; the setting is not a broader material superclass.
    Later BioSample summaries do not replace the frozen source counts.
- assessment_id: A2
  area: graph
  topic: Treatment and measured endpoint
  outcome: supported
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E2
  - E3
  summary: Table 3 supports the selected methanol versus unamended comparison. The
    endpoint is dye reduction, not quantified microbial respiration, oxygen consumption
    or chromium speciation.
- assessment_id: A3
  area: evidence
  topic: Replication and reporting limitations
  outcome: concern
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E2
  - E3
  summary: Two experimental replicates from one core do not establish independent
    field replication. A generic sterile-control row does not establish a matched
    sterile methanol contrast. The discussion overstates consistency of other negative
    controls.
actions:
- action_id: A1
  description: Persist the scientific assessment and apply only the reviewed bounded
    overlay with actual events.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Proposed maintained causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Append actual curation and session-history events, force the canary and read the
    whole generated target.
  - Preserve identity, parents, source units, existing history and all other non-graph
    fields.
  - Retain the indicator endpoint and selected time/moisture contrast; do not infer
    field removal or a unique biological mediator.
  - Pass causal, strict, evidence, history, reproduction, product, ontology and full
    QC gates; save a linked applied assessment.
limitations:
- Private proposal only; no maintained graph, actual event, saved review or completion
  credit.
- Whole owner, exact current source rows and complete private projection were read.
  Hidden/ignored-inclusive review search found two saprolite reviews mentioning this
  setting as context. Their target membership and findings concern three different
  owners; they are not claimed as full prior reviews of this target.
- The original 34-page report was validated by title, report number, authors and OSTI
  DOI metadata. Cover, disclaimer and original Methods/Table 3 were visually inspected.
  Sections 2.1, 2.2 and 2.3 were read; the remaining experiments, bibliography and
  raw data were not audited.
- Two biological duplicates are reported for the selected tubes. They share one collected
  core; no independent field replication or formal significance test is claimed.
- The generic sterile-control row is not an explicitly matched sterile methanol treatment.
  The graph does not isolate biological from chemical contributions to the indicator
  response.
- Table 3 and the discussion disagree about some unamended 8 percent controls. Only
  the consistent 4 percent day-19 comparison is selected.
- Methods and the table caption describe dye dose differently; final dye concentration
  is not reconstructed. Heating to 60 C is stated for moisture determination and is
  not assumed to describe all experimental sediment preparation.
- The report is a technical interim report, not represented as a peer-reviewed journal
  article. Ongoing work on the second core C9607 is not transferred to this graph.
- 'A preceding Waterhouse (2025) lead remains unselected: the repository download
  returned a browser challenge, the publisher API supplied metadata only, original
  figures were not visually inspected and manuscript numerical summaries were inconsistent.
  No causal edge is drawn from that lead.'
- The report was acquired from its official OSTI endpoint after the PNNL endpoint
  returned HTTP 403 and the library get failed generically. These failures do not
  establish remote absence.
- Automatic approval review rejected registration of the full report because redistribution
  rights are unknown. The original remains local; the registration process did not
  start and shared availability is not claimed. No indirect upload or retry was attempted.
- The separate full QC evaluates the committed baseline. This private proposal is
  not part of that gate and does not establish whole-goal completion.
links:
- https://doi.org/10.2172/1489412
- https://www.osti.gov/servlets/purl/1489412
```
