# Salt-mine soil: bounded optical-density response of a source-linked isolate

- Review: 20261212T040249Z-saltmine-soil-isolate-medium-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T03:49:29Z
- Finished UTC: 2026-12-12T04:02:49Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain the current salt-mine-soil identity. A private three-node, two-edge proposal links a source-confirmed soil isolate to a medium-regime experiment and lower maximum optical density in LB20 versus recommended marine broth. This is an isolate culture response with explicit assay limits, not whole-soil ecology. Application and repository gates remain pending.

## Scope And Provenance

Whole maintained target, exact source context, source-linked DSM 26770 experiment and complete private projection.

Selection: One graphless salt-mine-soil owner in the frozen soil-related inventory, following its saved evidence-limited assessment.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema | passed | True | habitatmech:GOLD.a73e965336 | Actual corrected v2 terminal exit 0. The first private scaffold used an invalid node-type label; v2 uses QUALITY for the measured optical-density endpoint. |
| Private generated projection strict validation | passed | True | habitatmech:GOLD.a73e965336 | Actual terminal exit 0; log hash verified. |
| Complete-concept isolation | passed | True | habitatmech:GOLD.a73e965336 | Only causal_graphs change for this target; 3,217 other complete concepts remain unchanged. |
| Private evidence-format preflight | passed | True | habitatmech:GOLD.a73e965336 | Three NO_QUOTE evidence items, zero errors. This checks evidence representation, not scientific support. |
| Applied repository gates | skipped | True | habitatmech:GOLD.a73e965336 | No maintained application. The separate running frozen-baseline QC cannot validate this private proposal. |

## Scientific And Domain Assessments

### Soil material within a subsurface mine

identity: supported. Targets: habitatmech:GOLD.a73e965336.

Retain the native definition, soil parent, one GOLD source concept, ITEM decision, broader source-label exclusion and all prior histories. No grounding change is warranted.

### Exact experimental isolate-source linkage

provenance: supported. Targets: habitatmech:GOLD.a73e965336.

The DSMZ strain number in the study resolves to soil from a Qiaohou mine tunnel wall. The culture-collection record supports provenance; the experimental study supports the response. Taxon identity and habitat identity are not conflated.

### Medium-regime effect on measured maximum optical density

graph: supported. Targets: habitatmech:GOLD.a73e965336.

Select the S7 decrease versus recommended medium, supported by S5 control values. Preserve corresponding precultures, full medium composition differences, reported replication, optical-density proxy and assay limitations. Do not select a separate salt-response edge or infer a single mediator.

### Maintained application still pending

completeness: concern. Targets: habitatmech:GOLD.a73e965336.

The private graph meets the predecessor soil-derived-isolate alternative but is not yet maintained. Empty environmental-parameter and taxon slots, native status, zero-count omissions and existing histories remain unchanged.

## Findings

### F3: A supported soil-derived-isolate experiment remains unrepresented

minor / open / confirmed; issue key: salt-mine-soil-causal-evidence-unresolved.

The 2026 study and exact collection provenance now support a bounded laboratory medium-response graph. Native application remains pending, so the predecessor enrichment finding remains open. This does not resolve the absence of a demonstrated whole-soil mechanism.

## Recommended Actions And Acceptance Checks

### A1

Save this successor assessment, apply the reviewed source-linked isolate overlay with actual native events, and regenerate and validate.

- Preserve the exact soil identity, parent, source attestation, mapping status and existing history.
- Retain DSM 26770 identity, full-medium and preculture scope, 28-degree temperature, reported n=6 and replication uncertainty.
- Keep the optical-density endpoint and S5/S7 values; do not infer reduced growth rate, viability, a molecular mediator or a whole-soil process.
- Append actual curation and session-history events; force a canary and inspect its complete record.
- Pass causal, strict, evidence, history, reproduction, products and full QC gates; save a linked applied assessment before crediting resolution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__1b8be4ed.yaml; Whole current owner and exact source/decision/definition/exclusion/PATHS rows; canonical soil term | supports | The owner is soil within a subsurface salt mine, with ENVO soil as its sole broader parent. GOLD node 8134 has no nonzero frozen organism, study or BioSample count. No exact-path later BioSample or triad row was found. Identity, source-label exclusion, mapping status and existing history are retained. |
| E2 | https://bacdive.dsmz.de/strain/130352; DSMZ curator reference 21898; strain identity, Isolation and References sections, directly read | supports | DSM 26770 equals YIM QH88 and CCTCC AB 2012965; its source is salt-mine tunnel-wall soil at Qiaohou, Yunnan. This establishes the isolate-source link only. The page is not used to infer a field response, and no local raw-page snapshot is claimed. |
| E3 | https://doi.org/10.3389/fbioe.2026.1923905; Original Methods 2.1-2.3 and 2.6; selected Results 3.3-3.5; whole Discussion; Figure 5 visually inspected | supports | Six reported replicate wells per strain-condition compare complete medium regimes at matched temperature. Precultures use their respective media; independent preculture replication is unclear. Medium-specific blanks are applied, but high optical densities are uncorrected for nonlinearity and lack orthogonal biomass or viability validation. |
| E4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13646132/supplementaryFiles; Original Supplementaryfile1.docx: Tables S1, S5, S7, S8 and S9 DSM 26770 rows with full headers/footnotes; Table S2; Text S1 | supports | For DSM 26770 at 28 degrees Celsius, maximum OD600 is 3.394 +/- 0.624 in recommended medium and 1.862 +/- 0.180 in LB20 (mean +/- SD, n=6). S7 labels this Decrease at p&lt;0.01; specific growth rate is Similar. S8 has no inspected exact strain-specific adjusted p value for LB80 versus LB20, so that separate salt contrast is not selected. |
| E5 | src/habitatmech/seed.py; Complete private projection and all-concept comparison | supports | Only this owner gains causal_graphs; all other fields and existing histories, plus all 3,217 other complete concepts, remain unchanged. |
| E6 | reviews/structured/20261211T125641Z-saltmine-soil-evidence-rebased/review.yaml; Whole saved predecessor assessment, especially F3 and its explicit soil-derived-isolate alternative | supports | The earlier evidence-limited assessment permitted a controlled unambiguously soil-derived isolate assay. The new 2026 source provides that route. Earlier observational, ambiguous-material and pharmacological sources remain limited; their experiments have not been newly reassessed. |

## Limits And Additional Notes

- Private proposal only; no maintained curation event, saved review, applied graph or completion credit.
- Hidden/ignored-inclusive exact-identifier searches cover maintained overlays and saved structured review YAML; they find the predecessor review and no maintained overlay. This is not a literature-absence claim.
- Selected paper Methods and Results, whole Discussion, Figure 5 and original supplement rows/protocol were inspected. Raw deposited measurements, rendered supplementary pages and every other strain were not audited.
- The study-wide incubation range is 46-136 hours. No exact DSM 26770 run duration or independent preculture replication is established.
- OD600 is an uncalibrated optical proxy at high values. No CFU, dry mass or metabolic-viability result validates a cell-number or viable-cell-loss interpretation.
- Culture media and preculture histories differ; pH and oxygen transfer are uncontrolled. No single-ingredient, salt-only, osmoadaptation, gene/protein or field-community mechanism is inferred.
- The source paper uses Halomonas qiaohouensis. BacDive also lists Franzmannia qiaohouensis as a synonym; no taxonomic update or unverified taxon identifier is added.
- Earlier saved source-screening limits are retained through the predecessor assessment, not represented as new whole-source inspections. Seventy-five ontology neighborhood rows captured incidentally were excluded from the new exact-context reading.
- saltmine-thanakarn2026-pdf-authorized: durable local import, publication pending. saltmine-thanakarn2026-supplement-ingest: durable local import, publication pending. Original files remain preserved; neither pending nor running registration is reported as shared.
- CBORG paid allocation is exhausted. Cached earlier discovery and public primary sources are used; no new paid call was made.
- The separate full QC evaluates the committed baseline and does not validate this private proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T040249Z-saltmine-soil-isolate-medium-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Salt-mine soil: bounded optical-density response of a source-linked isolate'
started_at: '2026-12-12T03:49:29Z'
finished_at: '2026-12-12T04:02:49Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the full current target, exact
    inputs, original study and supplement, exact strain provenance, and complete private
    projection; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Retain the current salt-mine-soil identity. A private three-node, two-edge
  proposal links a source-confirmed soil isolate to a medium-regime experiment and
  lower maximum optical density in LB20 versus recommended marine broth. This is an
  isolate culture response with explicit assay limits, not whole-soil ecology. Application
  and repository gates remain pending.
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
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: 8e49dcf4c14772e03094df980887d0033f74f423c0932f4fd4f4711284693da2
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_gold_parent_exclusions.py
    sha256: 87fbd491cee9ae6156c9eca10406d349ee929c4f1164456b1f10d2cd2f546f71
    role: context
targets:
- target_id: habitatmech:GOLD.a73e965336
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  label: salt mine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or generation constraint
  - repository: CultureBotAI/HabitatMech
    path: tests/test_gold_parent_exclusions.py
    role: Authoritative input or generation constraint
scope:
  description: Whole maintained target, exact source context, source-linked DSM 26770
    experiment and complete private projection.
  selection: One graphless salt-mine-soil owner in the frozen soil-related inventory,
    following its saved evidence-limited assessment.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a73e965336
  exclusions:
  - target: Salt-mine facility, halite, brine, surface salterns, other strains and
      in situ soil communities
    reason: Different habitat identities or unsupported experimental generalizations;
      only source-confirmed DSM 26770 is selected.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__1b8be4ed.yaml
  locator: Whole current owner and exact source/decision/definition/exclusion/PATHS
    rows; canonical soil term
  summary: The owner is soil within a subsurface salt mine, with ENVO soil as its
    sole broader parent. GOLD node 8134 has no nonzero frozen organism, study or BioSample
    count. No exact-path later BioSample or triad row was found. Identity, source-label
    exclusion, mapping status and existing history are retained.
  accessed_at: '2026-12-12T04:02:49Z'
  support: supports
  snapshot_sha256: 6ad01481fc16957f548cf122330c9e0d1fb076ed881eabc52df1266ffa1a8ba1
- evidence_id: E2
  kind: primary_source
  reference: https://bacdive.dsmz.de/strain/130352
  locator: DSMZ curator reference 21898; strain identity, Isolation and References
    sections, directly read
  summary: DSM 26770 equals YIM QH88 and CCTCC AB 2012965; its source is salt-mine
    tunnel-wall soil at Qiaohou, Yunnan. This establishes the isolate-source link
    only. The page is not used to infer a field response, and no local raw-page snapshot
    is claimed.
  accessed_at: '2026-12-12T04:02:49Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fbioe.2026.1923905
  locator: Original Methods 2.1-2.3 and 2.6; selected Results 3.3-3.5; whole Discussion;
    Figure 5 visually inspected
  summary: Six reported replicate wells per strain-condition compare complete medium
    regimes at matched temperature. Precultures use their respective media; independent
    preculture replication is unclear. Medium-specific blanks are applied, but high
    optical densities are uncorrected for nonlinearity and lack orthogonal biomass
    or viability validation.
  accessed_at: '2026-12-12T04:02:49Z'
  support: supports
  snapshot_sha256: 3df4ff6eb4b1fcf64eba3f022621c73f59eac841e855e4fa5d1c1b09da4f1ebf
- evidence_id: E4
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13646132/supplementaryFiles
  locator: 'Original Supplementaryfile1.docx: Tables S1, S5, S7, S8 and S9 DSM 26770
    rows with full headers/footnotes; Table S2; Text S1'
  summary: For DSM 26770 at 28 degrees Celsius, maximum OD600 is 3.394 +/- 0.624 in
    recommended medium and 1.862 +/- 0.180 in LB20 (mean +/- SD, n=6). S7 labels this
    Decrease at p<0.01; specific growth rate is Similar. S8 has no inspected exact
    strain-specific adjusted p value for LB80 versus LB20, so that separate salt contrast
    is not selected.
  accessed_at: '2026-12-12T04:02:49Z'
  support: supports
  snapshot_sha256: 5bb72cfc5f0ec36f8406163470b1d5d7f8a189fd4c32c21f4d74f10ace115639
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private projection and all-concept comparison
  summary: Only this owner gains causal_graphs; all other fields and existing histories,
    plus all 3,217 other complete concepts, remain unchanged.
  accessed_at: '2026-12-12T04:02:49Z'
  support: supports
  snapshot_sha256: ad782f99bb2165c4b661ffc662c27b595742079caaf1eba6b006ee6c7203cb7b
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261211T125641Z-saltmine-soil-evidence-rebased/review.yaml
  locator: Whole saved predecessor assessment, especially F3 and its explicit soil-derived-isolate
    alternative
  summary: The earlier evidence-limited assessment permitted a controlled unambiguously
    soil-derived isolate assay. The new 2026 source provides that route. Earlier observational,
    ambiguous-material and pharmacological sources remain limited; their experiments
    have not been newly reassessed.
  accessed_at: '2026-12-12T04:02:49Z'
  support: supports
  snapshot_sha256: f738ef88724886648c2d7823630048aef30ccde2c7b6c09308e995a526963e8c
checks:
- check_id: C1
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/saltmine-thanakarn2026-candidate-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Actual corrected v2 terminal exit 0. The first private scaffold used an
    invalid node-type label; v2 uses QUALITY for the measured optical-density endpoint.
- check_id: C2
  name: Private generated projection strict validation
  command: just validate-strict .temp/soil-causal-20261210/saltmine-thanakarn2026-proof/soil__1b8be4ed.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Actual terminal exit 0; log hash verified.
- check_id: C3
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/prove_saltmine_thanakarn2026.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Only causal_graphs change for this target; 3,217 other complete concepts
    remain unchanged.
- check_id: C4
  name: Private evidence-format preflight
  command: Pinned CLAW evidence validator on private projection without exception
    waivers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Three NO_QUOTE evidence items, zero errors. This checks evidence representation,
    not scientific support.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: No maintained application. The separate running frozen-baseline QC cannot
    validate this private proposal.
findings:
- finding_id: F3
  issue_key: salt-mine-soil-causal-evidence-unresolved
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: A supported soil-derived-isolate experiment remains unrepresented
  description: The 2026 study and exact collection provenance now support a bounded
    laboratory medium-response graph. Native application remains pending, so the predecessor
    enrichment finding remains open. This does not resolve the absence of a demonstrated
    whole-soil mechanism.
  target_ids:
  - habitatmech:GOLD.a73e965336
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Proposed owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not a universal schema requirement.
    A soil-derived isolate assay is an explicit alternative in the predecessor action.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261211T125641Z-saltmine-soil-evidence-rebased
    finding_id: F3
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material within a subsurface mine
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E6
  summary: Retain the native definition, soil parent, one GOLD source concept, ITEM
    decision, broader source-label exclusion and all prior histories. No grounding
    change is warranted.
- assessment_id: A2
  area: provenance
  topic: Exact experimental isolate-source linkage
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The DSMZ strain number in the study resolves to soil from a Qiaohou mine
    tunnel wall. The culture-collection record supports provenance; the experimental
    study supports the response. Taxon identity and habitat identity are not conflated.
- assessment_id: A3
  area: graph
  topic: Medium-regime effect on measured maximum optical density
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E3
  - E4
  summary: Select the S7 decrease versus recommended medium, supported by S5 control
    values. Preserve corresponding precultures, full medium composition differences,
    reported replication, optical-density proxy and assay limitations. Do not select
    a separate salt-response edge or infer a single mediator.
- assessment_id: A4
  area: completeness
  topic: Maintained application still pending
  outcome: concern
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The private graph meets the predecessor soil-derived-isolate alternative
    but is not yet maintained. Empty environmental-parameter and taxon slots, native
    status, zero-count omissions and existing histories remain unchanged.
actions:
- action_id: A1
  description: Save this successor assessment, apply the reviewed source-linked isolate
    overlay with actual native events, and regenerate and validate.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Proposed owner-specific causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve the exact soil identity, parent, source attestation, mapping status and
    existing history.
  - Retain DSM 26770 identity, full-medium and preculture scope, 28-degree temperature,
    reported n=6 and replication uncertainty.
  - Keep the optical-density endpoint and S5/S7 values; do not infer reduced growth
    rate, viability, a molecular mediator or a whole-soil process.
  - Append actual curation and session-history events; force a canary and inspect
    its complete record.
  - Pass causal, strict, evidence, history, reproduction, products and full QC gates;
    save a linked applied assessment before crediting resolution.
limitations:
- Private proposal only; no maintained curation event, saved review, applied graph
  or completion credit.
- Hidden/ignored-inclusive exact-identifier searches cover maintained overlays and
  saved structured review YAML; they find the predecessor review and no maintained
  overlay. This is not a literature-absence claim.
- Selected paper Methods and Results, whole Discussion, Figure 5 and original supplement
  rows/protocol were inspected. Raw deposited measurements, rendered supplementary
  pages and every other strain were not audited.
- The study-wide incubation range is 46-136 hours. No exact DSM 26770 run duration
  or independent preculture replication is established.
- OD600 is an uncalibrated optical proxy at high values. No CFU, dry mass or metabolic-viability
  result validates a cell-number or viable-cell-loss interpretation.
- Culture media and preculture histories differ; pH and oxygen transfer are uncontrolled.
  No single-ingredient, salt-only, osmoadaptation, gene/protein or field-community
  mechanism is inferred.
- The source paper uses Halomonas qiaohouensis. BacDive also lists Franzmannia qiaohouensis
  as a synonym; no taxonomic update or unverified taxon identifier is added.
- Earlier saved source-screening limits are retained through the predecessor assessment,
  not represented as new whole-source inspections. Seventy-five ontology neighborhood
  rows captured incidentally were excluded from the new exact-context reading.
- 'saltmine-thanakarn2026-pdf-authorized: durable local import, publication pending.
  saltmine-thanakarn2026-supplement-ingest: durable local import, publication pending.
  Original files remain preserved; neither pending nor running registration is reported
  as shared.'
- CBORG paid allocation is exhausted. Cached earlier discovery and public primary
  sources are used; no new paid call was made.
- The separate full QC evaluates the committed baseline and does not validate this
  private proposal.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T125641Z-saltmine-soil-evidence-rebased
  relationship: Successor evidence assessment; retains F3 open pending maintained
    application.
links:
- https://doi.org/10.3389/fbioe.2026.1923905
- https://bacdive.dsmz.de/strain/130352
```
