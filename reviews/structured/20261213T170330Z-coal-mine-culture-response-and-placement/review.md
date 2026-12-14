# Coal mine: controlled substrate responses and excavation placement

- Review: 20261213T170330Z-coal-mine-culture-response-and-placement
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T16:59:27.794031Z
- Finished UTC: 2026-12-13T17:03:30.161521Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private proposal records methane responses to substrate amendment in mine-coal cultures and a qualified reported carbon-to-acetate conversion. It also places the excavation in ENGINEERED and excludes the deep-subsurface context parent. Maintained application and acceptance remain.

## Scope And Provenance

One exact coal-mine record, its single GOLD source concept and bounded laboratory cultures from mine coal.

Selection: ENVO:00002169 from the expanded terrestrial graphless queue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002169 | data/habitats/terrestrial/coal_mine.yaml | generated | coal mine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | ENVO:00002169 | Actual private validation; log SHA256 2be00c0931a3efb0232c41bb5fdc9e02a1496cbb845635ce1b78bf9564a44062. |
| overlay | passed | True | ENVO:00002169 | Actual private validation; log SHA256 e9ef2e7cd4ef3296d9551c3033105ceefd3adceb7f8d2d7296015553036d2c21. |
| projection-strict | passed | True | ENVO:00002169 | Actual private validation; log SHA256 cdcf16de67becf69187c1ec35ad3e49bedea687454cd0d57b2d4b739a7a13c15. |
| Maintained application and full acceptance | unavailable | True | ENVO:00002169 | Actual graph event, histories, forced canary, full generation, category move/redirect sequence, rendering, ontology checks and fresh QC remain. Running QC covers the preceding committed batch. |

## Scientific And Domain Assessments

### Coal-extraction excavation and exact identity

identity: supported. Targets: ENVO:00002169.

Retain ENVO:00002169 coal mine and its mine ontology parent; original coal samples provide an example from this habitat, not equivalence to historical GOLD specimens.

### Engineered category and location-context parent

grounding: concern. Targets: ENVO:00002169.

The excavation belongs in ENGINEERED. Exclude only the exact GOLD deep-subsurface parent contribution; retain the independent mine superclass.

### Comparative methane responses

graph: supported. Targets: ENVO:00002169.

Two material-context and two methane-response edges distinguish acetate from the combined H2/inorganic-carbon intervention. Direction follows Figure 1A without an exact numerical or significance claim.

### Reported tracer conversion and nonexclusive mediation

evidence: supported. Targets: ENVO:00002169.

The fifth edge explicitly represents reported labelled-acetate formation. Figure 1B corroborates acetate presence, not its isotope composition. Neither a concentration increase nor exclusive acetate mediation of methane is asserted.

### Source units, retrieval validation and local originals

provenance: supported. Targets: ENVO:00002169.

Preserve the exact zero-count source provenance. Descendant sediment counts and five measurement replicates are not owner counts or independent mines. The invalid native download is retained as a failed receipt, not cited as an article.

### Private proposal awaits maintained application

completeness: concern. Targets: ENVO:00002169.

The controlled-response graph and placement repair are fully specified privately; canonical review persistence and required application/acceptance are outstanding.

## Findings

### F1: Supported mine-coal culture graph remains private

minor / open / confirmed; issue key: coal-mine-scoped-substrate-response-graph-missing.

The maintained record lacks the inspected bounded substrate-response graph.

### F2: Constructed mine is placed under natural location context

major / open / confirmed; issue key: coal-mine-engineered-category-and-context-parent.

The current terrestrial category and deep-subsurface superclass contribution misstate an engineered excavation; the independent mine superclass remains valid.

## Recommended Actions And Acceptance Checks

### R1

Apply the mine-coal response graph and excavation placement repair after preceding batch acceptance.

- Refresh input hashes and finding heads; preserve the review base and save the scientific assessment through the native helper.
- Apply the overlay, one ITEM REVIEW decision with ENGINEERED category, and the exact GOLD parent exclusion. Preserve identity, label, raw provenance and PATHS slug.
- Append one actual graph event and three actual native histories: overlay CREATE, decision EDIT and parent-exclusion EDIT, with truthful evidence and validation outcomes.
- Validate overlays, force and read the whole canary, then regenerate the full corpus. Remove only the proven stale old category path during full generation.
- Commit the category move before regenerating redirects and rendered products; inspect and commit those products separately.
- Pass evidence, ontology-label, reproduction and fresh full QC gates; retain all culture, replication and reported-data limits.
- Save an applied follow-up before resolving either finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coal_mine.yaml; Whole current record and exact source/owner rows | supports | EXACT/SEEDED coal mine has mine and GOLD deep-subsurface parents, terrestrial category, one GOLD attestation and no graph. Two source node IDs are not two biological samples. Frozen organism and sample tallies are zero. |
| E2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3127600/; Original Methods, Results, Discussion and Table 1/2 cell text | supports | Weathered coal from sealed mine compartments was cultured anoxically in sulfate-free 15-PSU medium. Acetate and combined H2/inorganic-carbon amendments support greater methane accumulation; Results also reports strongly labelled acetate from inorganic carbon, with isotope data not shown. |
| E3 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea27/3127600/cc2de5f8d75c/zam9991021060001.jpg; Original Figure 1, all panels and legend visually inspected | supports | Open-square acetate and open-triangle inorganic-carbon/H2 coal treatments exceed open-circle unamended coal methane at six months. Panel B shows transient acetate in the combined treatment; unamended coal also forms acetate. No effect size or P value digitized. |
| E4 | data/raw/ontology_terms.tsv; Exact coal mine and mine rows, original ENVO 2026-10-23 coal-mine stanza, and whole two parent records | supports | Coal mine is a subtype of mine, an excavation. The GOLD deep terrestrial subsurface environment is location context rather than a broader excavation class. The ontology coal-mine term has no textual definition; no invented definition is needed for the placement repair. |
| E5 | .temp/soil-causal-20261210/coal-mine-projection-proof.json; Complete-corpus private projection and actual validation logs | supports | Only this owner changes: graph, engineered category, derived REVIEWED status/history and context parent removal. All 3217 other complete concepts are unchanged. Three private schema checks pass. |
| E6 | .temp/soil-causal-20261210/coal-mine-source-reading.json; Original-source reading and explicit inference limits | supports | Retain combined intervention, measured gas endpoint, unshown isotope values and assay replication. No exclusive acetate mediation, exact taxon, gene, native coal-carbon conversion or field flux. Figure 2/3 pixels and table shading were not inspected. |
| E7 | .temp/soil-causal-20261210/coal-mine-proposal-reading.json; Whole generated projection, candidate overlay, derived history, exact two input rows and diff | supports | Full content inspected. Identity, label, raw source path and node provenance remain intact. Planned category relocation preserves the PATHS slug and requires commit before redirect generation. |
| E8 | .temp/soil-causal-20261210/coal-mine-library-state.json; Original identity/rights checks and access receipts | supports | Valid PMC article HTML and Figure 1 remain local and unshared. The native PDF route returned an HTML preparation page and is excluded as evidence. Copyright 2011 ASM appears in the original rights section; no upload was attempted. |
| E9 | .temp/soil-causal-20261210/coal-mine-private/exact-context.json; Ignored/hidden-inclusive owner discovery in reviews/structured, history, curation/causal_graphs and research/habitats | supports | Literal owner matches were two other-target review bundles. No current-owner review, overlay or history was found in that bounded discovery scope. |

## Limits And Additional Notes

- Same-agent partial review; not independent or exhaustive mechanism coverage.
- No maintained application or canonical persistence while the preceding full QC holds the tree fixed.
- Methods state at least triplicate incubations; Figure 1 states five measurement replicates. Independent-mine replication is not established.
- Numerical isotope data are not displayed. Figure 2/3 pixels and Table shading were not inspected; exact microbial mediators are not asserted.
- The questionable original Hungate-tube volume is not adopted or silently corrected.
- Copyrighted original article and figure remain local; no registration/publication is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T170330Z-coal-mine-culture-response-and-placement
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coal mine: controlled substrate responses and excavation placement'
started_at: '2026-12-13T16:59:27.794031Z'
finished_at: '2026-12-13T17:03:30.161521Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent reading of complete current/projected content, exact
    owner rows, original Methods/Results and Figure 1. Not independent peer review.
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
  - path: data/habitats/engineered/mine.yaml
    sha256: b7a8d95f14bd3eb02878d6e9c21c192bb76a65834234ca57e73071acbd7000f1
    role: context
  - path: data/habitats/terrestrial/coal_mine.yaml
    sha256: ef7cee2b4da57ba20c4e9c24e0df14929306f9da20a70d19831650317e5611d5
    role: target
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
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
- target_id: ENVO:00002169
  path: data/habitats/terrestrial/coal_mine.yaml
  label: coal mine
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_mine.yaml
    role: Maintained target input
summary: A private proposal records methane responses to substrate amendment in mine-coal
  cultures and a qualified reported carbon-to-acetate conversion. It also places the
  excavation in ENGINEERED and excludes the deep-subsurface context parent. Maintained
  application and acceptance remain.
scope:
  description: One exact coal-mine record, its single GOLD source concept and bounded
    laboratory cultures from mine coal.
  selection: ENVO:00002169 from the expanded terrestrial graphless queue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002169
  exclusions:
  - target: Mine timber, drainage water and descendant GOLD sediment samples
    reason: Distinct sampled materials or source concepts; not substituted for the
      selected mine-coal cultures or this owner count.
  - target: Field methane flux and exact microbial mediators
    reason: The inspected experiment does not identify these effects or exclusive
      mediation.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/coal_mine.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002169
  summary: Actual private validation; log SHA256 2be00c0931a3efb0232c41bb5fdc9e02a1496cbb845635ce1b78bf9564a44062.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/coal-mine-private/coal_mine.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002169
  summary: Actual private validation; log SHA256 e9ef2e7cd4ef3296d9551c3033105ceefd3adceb7f8d2d7296015553036d2c21.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/coal-mine-private/projection-coal_mine.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002169
  summary: Actual private validation; log SHA256 cdcf16de67becf69187c1ec35ad3e49bedea687454cd0d57b2d4b739a7a13c15.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002169
  summary: Actual graph event, histories, forced canary, full generation, category
    move/redirect sequence, rendering, ontology checks and fresh QC remain. Running
    QC covers the preceding committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coal_mine.yaml
  locator: Whole current record and exact source/owner rows
  summary: EXACT/SEEDED coal mine has mine and GOLD deep-subsurface parents, terrestrial
    category, one GOLD attestation and no graph. Two source node IDs are not two biological
    samples. Frozen organism and sample tallies are zero.
  snapshot_sha256: ef7cee2b4da57ba20c4e9c24e0df14929306f9da20a70d19831650317e5611d5
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3127600/
  locator: Original Methods, Results, Discussion and Table 1/2 cell text
  summary: Weathered coal from sealed mine compartments was cultured anoxically in
    sulfate-free 15-PSU medium. Acetate and combined H2/inorganic-carbon amendments
    support greater methane accumulation; Results also reports strongly labelled acetate
    from inorganic carbon, with isotope data not shown.
  snapshot_sha256: 9958d1423b13f54abd8245c455ca0da3203f0452b2a633ab75c7dee28f6afbb0
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea27/3127600/cc2de5f8d75c/zam9991021060001.jpg
  locator: Original Figure 1, all panels and legend visually inspected
  summary: Open-square acetate and open-triangle inorganic-carbon/H2 coal treatments
    exceed open-circle unamended coal methane at six months. Panel B shows transient
    acetate in the combined treatment; unamended coal also forms acetate. No effect
    size or P value digitized.
  snapshot_sha256: 7cd9d4392739d525785d00a31b79121d439806297feb84078e388f07804789d2
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Exact coal mine and mine rows, original ENVO 2026-10-23 coal-mine stanza,
    and whole two parent records
  summary: Coal mine is a subtype of mine, an excavation. The GOLD deep terrestrial
    subsurface environment is location context rather than a broader excavation class.
    The ontology coal-mine term has no textual definition; no invented definition
    is needed for the placement repair.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/coal-mine-projection-proof.json
  locator: Complete-corpus private projection and actual validation logs
  summary: 'Only this owner changes: graph, engineered category, derived REVIEWED
    status/history and context parent removal. All 3217 other complete concepts are
    unchanged. Three private schema checks pass.'
  snapshot_sha256: 6effe66c3ab670a3153f6bbdf91fddf74e660568ab55e8088bbe4b9aff07ad23
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-mine-source-reading.json
  locator: Original-source reading and explicit inference limits
  summary: Retain combined intervention, measured gas endpoint, unshown isotope values
    and assay replication. No exclusive acetate mediation, exact taxon, gene, native
    coal-carbon conversion or field flux. Figure 2/3 pixels and table shading were
    not inspected.
  snapshot_sha256: bb87a1c90cc07f6ac7bcf51883e0b811fae2ce7e5b4e72fe4675eadfae043118
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-mine-proposal-reading.json
  locator: Whole generated projection, candidate overlay, derived history, exact two
    input rows and diff
  summary: Full content inspected. Identity, label, raw source path and node provenance
    remain intact. Planned category relocation preserves the PATHS slug and requires
    commit before redirect generation.
  snapshot_sha256: 7572331e90f90b4556deb60a0e21543e7b486d95947273f8956b88fbe5c65429
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-mine-library-state.json
  locator: Original identity/rights checks and access receipts
  summary: Valid PMC article HTML and Figure 1 remain local and unshared. The native
    PDF route returned an HTML preparation page and is excluded as evidence. Copyright
    2011 ASM appears in the original rights section; no upload was attempted.
  snapshot_sha256: afb05069095f04cd1401b6a3670e4f9b3b9d5887804bf5cdbde2517be3819dcd
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-mine-private/exact-context.json
  locator: Ignored/hidden-inclusive owner discovery in reviews/structured, history,
    curation/causal_graphs and research/habitats
  summary: Literal owner matches were two other-target review bundles. No current-owner
    review, overlay or history was found in that bounded discovery scope.
  snapshot_sha256: abd1ecab57bb4b760243dd022c2b6cdab04d069c109095ac85b0b99f8a25f49f
  accessed_at: '2026-12-13T17:03:30.161521Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Coal-extraction excavation and exact identity
  outcome: supported
  target_ids:
  - ENVO:00002169
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Retain ENVO:00002169 coal mine and its mine ontology parent; original coal
    samples provide an example from this habitat, not equivalence to historical GOLD
    specimens.
- assessment_id: A2
  area: grounding
  topic: Engineered category and location-context parent
  outcome: concern
  target_ids:
  - ENVO:00002169
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The excavation belongs in ENGINEERED. Exclude only the exact GOLD deep-subsurface
    parent contribution; retain the independent mine superclass.
- assessment_id: A3
  area: graph
  topic: Comparative methane responses
  outcome: supported
  target_ids:
  - ENVO:00002169
  evidence_ids:
  - E2
  - E3
  - E5
  - E6
  summary: Two material-context and two methane-response edges distinguish acetate
    from the combined H2/inorganic-carbon intervention. Direction follows Figure 1A
    without an exact numerical or significance claim.
- assessment_id: A4
  area: evidence
  topic: Reported tracer conversion and nonexclusive mediation
  outcome: supported
  target_ids:
  - ENVO:00002169
  evidence_ids:
  - E2
  - E3
  - E6
  summary: The fifth edge explicitly represents reported labelled-acetate formation.
    Figure 1B corroborates acetate presence, not its isotope composition. Neither
    a concentration increase nor exclusive acetate mediation of methane is asserted.
- assessment_id: A5
  area: provenance
  topic: Source units, retrieval validation and local originals
  outcome: supported
  target_ids:
  - ENVO:00002169
  evidence_ids:
  - E1
  - E6
  - E8
  - E9
  summary: Preserve the exact zero-count source provenance. Descendant sediment counts
    and five measurement replicates are not owner counts or independent mines. The
    invalid native download is retained as a failed receipt, not cited as an article.
- assessment_id: A6
  area: completeness
  topic: Private proposal awaits maintained application
  outcome: concern
  target_ids:
  - ENVO:00002169
  evidence_ids:
  - E5
  - E7
  - E8
  summary: The controlled-response graph and placement repair are fully specified
    privately; canonical review persistence and required application/acceptance are
    outstanding.
findings:
- finding_id: F1
  issue_key: coal-mine-scoped-substrate-response-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported mine-coal culture graph remains private
  description: The maintained record lacks the inspected bounded substrate-response
    graph.
  target_ids:
  - ENVO:00002169
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_mine.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Wrong placement/category is major; the optional bounded graph
    gap is minor. Private validation does not resolve maintained findings.
- finding_id: F2
  issue_key: coal-mine-engineered-category-and-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Constructed mine is placed under natural location context
  description: The current terrestrial category and deep-subsurface superclass contribution
    misstate an engineered excavation; the independent mine superclass remains valid.
  target_ids:
  - ENVO:00002169
  field_paths:
  - habitat_category
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Wrong placement/category is major; the optional bounded graph
    gap is minor. Private validation does not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the mine-coal response graph and excavation placement repair
    after preceding batch acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00002169
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_mine.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh input hashes and finding heads; preserve the review base and save the
    scientific assessment through the native helper.
  - Apply the overlay, one ITEM REVIEW decision with ENGINEERED category, and the
    exact GOLD parent exclusion. Preserve identity, label, raw provenance and PATHS
    slug.
  - 'Append one actual graph event and three actual native histories: overlay CREATE,
    decision EDIT and parent-exclusion EDIT, with truthful evidence and validation
    outcomes.'
  - Validate overlays, force and read the whole canary, then regenerate the full corpus.
    Remove only the proven stale old category path during full generation.
  - Commit the category move before regenerating redirects and rendered products;
    inspect and commit those products separately.
  - Pass evidence, ontology-label, reproduction and fresh full QC gates; retain all
    culture, replication and reported-data limits.
  - Save an applied follow-up before resolving either finding.
limitations:
- Same-agent partial review; not independent or exhaustive mechanism coverage.
- No maintained application or canonical persistence while the preceding full QC holds
  the tree fixed.
- Methods state at least triplicate incubations; Figure 1 states five measurement
  replicates. Independent-mine replication is not established.
- Numerical isotope data are not displayed. Figure 2/3 pixels and Table shading were
  not inspected; exact microbial mediators are not asserted.
- The questionable original Hungate-tube volume is not adopted or silently corrected.
- Copyrighted original article and figure remain local; no registration/publication
  is claimed.
links:
- .temp/soil-causal-20261210/coal-mine-projection-proof.json
- .temp/soil-causal-20261210/coal-mine-proposal-reading.json
- https://doi.org/10.1128/AEM.02818-10
```
