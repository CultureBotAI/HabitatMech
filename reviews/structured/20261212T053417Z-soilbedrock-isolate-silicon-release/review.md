# Soil-bedrock interface: bounded isolate inoculum effect on basalt silicon release

- Review: 20261212T053417Z-soilbedrock-isolate-silicon-release
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T05:21:50Z
- Finished UTC: 2026-12-12T05:34:17Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph links an interface-derived isolate to the reported inoculum preparation and increased initial silicon release in a basalt batch assay. It preserves the paper-specific B_32 label and preparation-level scope. Maintained application and repository verification remain pending.

## Scope And Provenance

Whole current owner, exact source context and one bounded isolate-assay proposal.

Selection: One graphless owner in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private proposal schema | passed | True | habitatmech:GOLD.1d9982b7bf | Actual terminal exit 0; log hash verified. |
| Private proposal strict | passed | True | habitatmech:GOLD.1d9982b7bf | Actual terminal exit 0; log hash verified. |
| Complete-concept isolation | passed | True | habitatmech:GOLD.1d9982b7bf | Only this owner gains causal_graphs; all other fields and 3,217 other complete concepts are unchanged. |
| Private evidence-format preflight | passed | True | habitatmech:GOLD.1d9982b7bf | Two NO_QUOTE items and zero errors; this checks representation, not scientific support. |
| Applied repository gates | skipped | True | habitatmech:GOLD.1d9982b7bf | No maintained application. The separate baseline QC does not validate this private proposal. |

## Scientific And Domain Assessments

### Contact habitat and provenance

identity: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Retain the native definition, broader environmental-system parent, exact synonym, source attestation, omitted zero counters and UNGROUNDED/REVIEWED statuses. The corrected Arizona-study citation remains in both maintained note cells.

### Preparation-level causal comparison

graph: supported. Targets: habitatmech:GOLD.1d9982b7bf.

B_32 inoculum addition is an intervention with an abiotic comparison. The graph retains complete preparation scope because control-buffer matching is not explicit. An unverified canonical sequence identifier is unnecessary for the explicitly paper-specific isolate label.

### Internal reporting limits

evidence: concern. Targets: habitatmech:GOLD.1d9982b7bf.

Table 2 repeats an accession across B_54 and B_42, the discussion misassigns other isolate names, and the pH passage contains additional inconsistent labels. These details are excluded. The selected B_32 label and Table 3 Si column are clear in the original; no pH or organic-acid mediator is asserted.

### Unapplied proposal

completeness: concern. Targets: habitatmech:GOLD.1d9982b7bf.

The current owner still lacks a maintained graph. This proposal addresses one isolate response only; application, history, regeneration and required gates remain pending.

## Findings

### F1: Supported interface-derived isolate assay remains unrepresented

minor / open / confirmed; issue key: gold-1d9982b7bf-isolate-assay-unrepresented.

The inspected original supports a bounded B_32 inoculum-preparation response, but the current owner has no maintained causal graph. The private proposal is not completion of the curation action.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed overlay through the native writer and complete regeneration and verification.

- Preserve the current identity, hierarchy, source attestation and repaired citations.
- Retain B_32 as a paper-specific isolate label and the complete inoculum-preparation contrast.
- Do not infer a molecular mediator, field rate, community-wide response or exact canonical sequence identity.
- Append actual native curation and session-history events, force a canary, and read the complete generated owner.
- Pass causal, strict, evidence, history, corpus reproduction and full QC gates before saving a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Whole current owner and exact selected native rows | supports | The owner denotes the contact of the soil profile with bedrock. Three GOLD ecosystem nodes share the source path, with zero frozen organism, study and BioSample counts. The environmental-system parent and repaired Arizona-study citations remain unchanged. |
| E2 | https://doi.org/10.4236/aim.2015.513089; Original Methods 2.1, 2.4-2.10; Results 3.2-3.5; relevant Discussion; Tables 2 and 3 visually inspected on repository PDF pages 5 and 11 | supports | Rock-contact soil below visible roots supplied B_32. Its inoculated batch preparation has a greater initial Si-release rate than the abiotic preparation in Table 3. The selected B_32 row is internally consistent; this does not validate other conflicting isolate labels or a specific weathering mediator. |
| E3 | src/habitatmech/seed.py; Whole private projection and complete-concept comparison | supports | A native validated projection adds one graph with three nodes and two edges. The habitat-to-assay edge records provenance; only the preparation-to-release edge is causal. No identity, hierarchy, citation-history or unrelated concept changes. |
| E4 | reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml; Saved citation-repair assessment and retained causal gap | supports | The prior soil citation correction is retained. This successor introduces an interface-derived isolate experiment without reinterpreting the earlier observational field studies as causal evidence. |

## Limits And Additional Notes

- Private proposal only; no maintained curation event, saved review, applied graph or completion credit.
- Exact identifier/label/slug searches included hidden and ignored files in maintained overlays and structured reviews. They found two predecessor review bundles and no current overlay; this is not an exhaustive literature-absence claim.
- The original repository PDF has a coversheet plus 16 publisher pages. Its title, DOI and CC BY 4.0 notice were verified, and Tables 2 and 3 were visually read. The selected methods/results and relevant discussion were inspected; no whole raw-data or supplementary audit is claimed.
- Incubation temperature, exact initial-rate fitting interval, table uncertainty definition and independent preculture replication are not established by the selected description. Reported treatment triplicates are retained without upgrading them to independent biological experiments.
- The acid/base adjustment description and exact carrier matching are incomplete. The graph therefore concerns the reported inoculum preparation, not purified cells or an isolated biochemical mediator.
- Other isolate labels/accessions conflict within the article. The 2016 granite paper also has site/material and dataset-identifier inconsistencies and is not selected as corroboration.
- Original oxalate units are micromolar; millimolar text extraction is not used. No acid or siderophore mechanism is inferred from correlated readouts.
- Sequence database lookups did not verify KJ436569; no canonical accession or taxon grounding is added. Community sequence datasets are not used.
- Shared-library registration: durable local import, Drive publication pending, exit 2.
- Earlier generic literature-get failures and public-host errors are not evidence of source absence. The successful university download is preserved unmodified. User-directed local-only articles remain local.
- CBORG paid allocation is exhausted; cached discovery and public primary sources are used. No new paid call or external author message was made.
- The separate full QC evaluates the committed baseline, not this private proposal. Existing historical check outcomes in predecessor reviews are not overwritten.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T053417Z-soilbedrock-isolate-silicon-release
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil-bedrock interface: bounded isolate inoculum effect on basalt silicon
  release'
started_at: '2026-12-12T05:21:50Z'
finished_at: '2026-12-12T05:34:17Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete target, exact
    native context, original experimental passages, original tables and whole private
    projection; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private graph links an interface-derived isolate to the reported inoculum
  preparation and increased initial silicon release in a basalt batch assay. It preserves
  the paper-specific B_32 label and preparation-level scope. Maintained application
  and repository verification remain pending.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: ba754892a82ff1c40f209987f1466c3a1bf8ac2def5c25dd4067da55052ccdd4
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  label: soil-bedrock interface
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Proposed owner-specific causal overlay
scope:
  description: Whole current owner, exact source context and one bounded isolate-assay
    proposal.
  selection: One graphless owner in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
  exclusions:
  - target: Whole interface communities, other isolates, saprolite-bedrock contacts
      and the related 2016 granite study
    reason: These are not established by the selected B_32 experimental comparison.
checks:
- check_id: C1
  name: Private proposal schema
  command: just validate-causal .temp/soil-causal-20261210/soilbedrock-olsson2015-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Actual terminal exit 0; log hash verified.
- check_id: C2
  name: Private proposal strict
  command: just validate-strict .temp/soil-causal-20261210/soilbedrock-olsson2015-proof/soil_bedrock_interface.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Actual terminal exit 0; log hash verified.
- check_id: C3
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/prove_soilbedrock_olsson2015.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Only this owner gains causal_graphs; all other fields and 3,217 other complete
    concepts are unchanged.
- check_id: C4
  name: Private evidence-format preflight
  command: Pinned CLAW evidence validator on the private projection without exception
    waivers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Two NO_QUOTE items and zero errors; this checks representation, not scientific
    support.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: No maintained application. The separate baseline QC does not validate this
    private proposal.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Whole current owner and exact selected native rows
  summary: The owner denotes the contact of the soil profile with bedrock. Three GOLD
    ecosystem nodes share the source path, with zero frozen organism, study and BioSample
    counts. The environmental-system parent and repaired Arizona-study citations remain
    unchanged.
  accessed_at: '2026-12-12T05:34:17Z'
  support: supports
  snapshot_sha256: 6db293dc27f3ef007686a08113e8f0cb0950a4096a3040811f5c2ab780e7361a
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Original Methods 2.1, 2.4-2.10; Results 3.2-3.5; relevant Discussion; Tables
    2 and 3 visually inspected on repository PDF pages 5 and 11
  summary: Rock-contact soil below visible roots supplied B_32. Its inoculated batch
    preparation has a greater initial Si-release rate than the abiotic preparation
    in Table 3. The selected B_32 row is internally consistent; this does not validate
    other conflicting isolate labels or a specific weathering mediator.
  accessed_at: '2026-12-12T05:34:17Z'
  support: supports
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Whole private projection and complete-concept comparison
  summary: A native validated projection adds one graph with three nodes and two edges.
    The habitat-to-assay edge records provenance; only the preparation-to-release
    edge is causal. No identity, hierarchy, citation-history or unrelated concept
    changes.
  accessed_at: '2026-12-12T05:34:17Z'
  support: supports
  snapshot_sha256: 385b40899e722854295ac3d784554a083771a6a4988df3775bb1e36bffa75e3a
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
  locator: Saved citation-repair assessment and retained causal gap
  summary: The prior soil citation correction is retained. This successor introduces
    an interface-derived isolate experiment without reinterpreting the earlier observational
    field studies as causal evidence.
  accessed_at: '2026-12-12T05:34:17Z'
  support: supports
  snapshot_sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
assessments:
- assessment_id: A1
  area: identity
  topic: Contact habitat and provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E4
  summary: Retain the native definition, broader environmental-system parent, exact
    synonym, source attestation, omitted zero counters and UNGROUNDED/REVIEWED statuses.
    The corrected Arizona-study citation remains in both maintained note cells.
- assessment_id: A2
  area: graph
  topic: Preparation-level causal comparison
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E2
  - E3
  summary: B_32 inoculum addition is an intervention with an abiotic comparison. The
    graph retains complete preparation scope because control-buffer matching is not
    explicit. An unverified canonical sequence identifier is unnecessary for the explicitly
    paper-specific isolate label.
- assessment_id: A3
  area: evidence
  topic: Internal reporting limits
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E2
  summary: Table 2 repeats an accession across B_54 and B_42, the discussion misassigns
    other isolate names, and the pH passage contains additional inconsistent labels.
    These details are excluded. The selected B_32 label and Table 3 Si column are
    clear in the original; no pH or organic-acid mediator is asserted.
- assessment_id: A4
  area: completeness
  topic: Unapplied proposal
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E3
  summary: The current owner still lacks a maintained graph. This proposal addresses
    one isolate response only; application, history, regeneration and required gates
    remain pending.
findings:
- finding_id: F1
  issue_key: gold-1d9982b7bf-isolate-assay-unrepresented
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported interface-derived isolate assay remains unrepresented
  description: The inspected original supports a bounded B_32 inoculum-preparation
    response, but the current owner has no maintained causal graph. The private proposal
    is not completion of the curation action.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Proposed owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not an invalid habitat identity
    or schema violation.
actions:
- action_id: A1
  description: Apply the reviewed overlay through the native writer and complete regeneration
    and verification.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Proposed owner-specific causal overlay
  acceptance_checks:
  - Preserve the current identity, hierarchy, source attestation and repaired citations.
  - Retain B_32 as a paper-specific isolate label and the complete inoculum-preparation
    contrast.
  - Do not infer a molecular mediator, field rate, community-wide response or exact
    canonical sequence identity.
  - Append actual native curation and session-history events, force a canary, and
    read the complete generated owner.
  - Pass causal, strict, evidence, history, corpus reproduction and full QC gates
    before saving a linked applied assessment.
limitations:
- Private proposal only; no maintained curation event, saved review, applied graph
  or completion credit.
- Exact identifier/label/slug searches included hidden and ignored files in maintained
  overlays and structured reviews. They found two predecessor review bundles and no
  current overlay; this is not an exhaustive literature-absence claim.
- The original repository PDF has a coversheet plus 16 publisher pages. Its title,
  DOI and CC BY 4.0 notice were verified, and Tables 2 and 3 were visually read. The
  selected methods/results and relevant discussion were inspected; no whole raw-data
  or supplementary audit is claimed.
- Incubation temperature, exact initial-rate fitting interval, table uncertainty definition
  and independent preculture replication are not established by the selected description.
  Reported treatment triplicates are retained without upgrading them to independent
  biological experiments.
- The acid/base adjustment description and exact carrier matching are incomplete.
  The graph therefore concerns the reported inoculum preparation, not purified cells
  or an isolated biochemical mediator.
- Other isolate labels/accessions conflict within the article. The 2016 granite paper
  also has site/material and dataset-identifier inconsistencies and is not selected
  as corroboration.
- Original oxalate units are micromolar; millimolar text extraction is not used. No
  acid or siderophore mechanism is inferred from correlated readouts.
- Sequence database lookups did not verify KJ436569; no canonical accession or taxon
  grounding is added. Community sequence datasets are not used.
- 'Shared-library registration: durable local import, Drive publication pending, exit
  2.'
- Earlier generic literature-get failures and public-host errors are not evidence
  of source absence. The successful university download is preserved unmodified. User-directed
  local-only articles remain local.
- CBORG paid allocation is exhausted; cached discovery and public primary sources
  are used. No new paid call or external author message was made.
- The separate full QC evaluates the committed baseline, not this private proposal.
  Existing historical check outcomes in predecessor reviews are not overwritten.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T224723Z-soil-bedrock-interface-applied-citations
  relationship: Successor experimental-evidence assessment; preserves the earlier
    citation repair and proposes a bounded graph.
links:
- https://doi.org/10.4236/aim.2015.513089
- https://pure.hw.ac.uk/ws/files/10832700/AiM_2015121515450754.pdf
```
