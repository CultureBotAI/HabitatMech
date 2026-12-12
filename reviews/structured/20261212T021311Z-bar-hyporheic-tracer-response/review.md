# Bar: a bounded hyporheic field intervention and nitrogen-gas tracer response

- Review: 20261212T021311Z-bar-hyporheic-tracer-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T02:06:00Z
- Finished UTC: 2026-12-12T02:13:11Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-edge graph captures an observed response to a field co-injection in one gravel bar. It preserves the landform identity and independent PREGO associations, and limits the endpoint to nitrogen-gas isotope enrichment. The earlier synonym finding remains open. Application and repository-wide gates remain pending.

## Scope And Provenance

Whole maintained owner and projection, exact source rows, selected original intervention and prior finding continuity.

Selection: One graphless soil-related owner in the frozen inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000167 | data/habitats/aquatic/bar.yaml | generated | bar |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private schema validation | passed | True | ENVO:00000167 | Actual terminal receipt and hashed log confirm this scoped check. |
| Private strict validation | passed | True | ENVO:00000167 | Actual terminal receipt and hashed log confirm this scoped check. |
| Private complete-concept isolation proof | passed | True | ENVO:00000167 | Only the target causal_graphs field changes; all 3,217 other complete concepts remain identical. |
| Applied repository gates | skipped | True | ENVO:00000167 | This proposal is private. The separate clean-69588 full QC remains running and does not validate this unapplied candidate. |

## Scientific And Domain Assessments

### Landform, source units and native status

identity: supported. Targets: ENVO:00000167.

The bar owner is retained as a shoaling landform. A field hyporheic component does not become its identity. The four PREGO associations remain source reports and do not nominate a mediator. Native SEEDED status remains unchanged.

### Manipulation and measured endpoint

graph: supported. Targets: ENVO:00000167.

The whole co-injection has a positive tracer-signal response in the selected receiving wells. Conservative-tracer stability supports the bounded intervention interpretation; no rate, mediator, individual-component specificity or universal effect is inferred.

### Replication, treatment order and source inconsistencies

evidence: concern. Targets: ENVO:00000167.

One intervention, fixed order and repeated well observations limit causal isolation and external validity. The quantitative transport-time summaries and sampling-phase schedule are not adopted. J2 is identified from matching axes, Table2 and Results despite the caption typo.

### Unresolved synonym scope

scope: concern. Targets: ENVO:00000167.

The earlier major finding remains open; this graph-only proposal does not certify synonym interchangeability or refresh upstream terminology.

## Findings

### F1: Related or broader/narrower ontology names are promoted to exact

major / open / confirmed; issue key: envo-00000167-ontology-synonym-scope.

The earlier review established that related and broader ontology names were flattened to exact synonyms. The same current strings remain, including bank, barrier island and seafloor feature. This proposal leaves the finding open and does not repeat the earlier external ontology audit or resolve issue1249.

### F2: A bounded gravel-bar field tracer response is unrepresented

minor / open / confirmed; issue key: envo-00000167-field-tracer-graph-gap.

The inspected intervention supports a narrowly scoped tracer-response graph, with explicit limits on treatment isolation and replication.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed private graph through the maintained overlay after the active validation and review cycle.

- Append actual graph and session-history events; force and inspect the canary and complete regenerated diff.
- Retain all non-graph metadata and prior history, including unchanged native status and unresolved synonym scope.
- Pass schema, strict, evidence, reproduction, products, ontology and full QC gates, then save a linked applied review.
- Preserve the whole-treatment, fixed-order and repeated-observation limits; do not convert tracer enrichment into an absolute process rate.

### A2

Retain the existing issue1249 synonym follow-up and verify typed upstream relations before its separate generator remediation.

- Inspect the applicable ontology release and preserve exact, related and broad synonym distinctions through the extractor and seeder.
- Regenerate through authoritative sources and validate synonym scopes; retain the earlier finding until a linked evidence-backed disposition is saved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/bar.yaml; Whole maintained record and exact PREGO, ontology, PATHS and curation rows | supports | The bar is a depositional shoaling landform under hydrographic feature. One PREGO source reports four taxon associations, all retained with their ranks and score3. No ITEM decision or mechanism overlay is present. Native SEEDED status and all existing metadata remain unchanged. |
| E2 | https://doi.org/10.1029/2011JG001730; Original Methods2.1-2.4 pages3-6; Results3.2/3.3 pages9-10; Figure5 page8 and Table2 page9 visually inspected | supports | A sequential field co-injection of sodium acetate and KBr during nitrate-15/NaCl tracing is followed by increased nitrogen-gas isotope enrichment in K2,K3,J2. Stable conservative-tracer and nitrate-enrichment measurements support the within-system comparison. H2 is excluded because connectivity changes. The endpoint is a tracer signal rather than an absolute process rate. |
| E3 | https://doi.org/10.1029/2011JG001730; Methods2.4, original page6; original Figure5 axes/caption and Methods phase timing | supports | Five repeated observations within each well are treated by the source as independent for paired tests. They are not independent treatment assignments or replicated bars. Treatment order is fixed, and matched counterion-only and simultaneous untreated-bar controls are not established. The Figure5 caption says J3 while its axis, Table2 and Results identify J2; the candidate uses the convergent J2 identity. |
| E4 | src/habitatmech/seed.py; Private whole-corpus concept comparison and complete target projection | supports | A three-node, two-edge proposal changes only causal_graphs in the selected owner. All non-graph fields and prior generated history remain byte-equivalent through the native writer; all other complete concepts are unchanged. No actual graph curation event or maintained overlay has been added. |
| E5 | reviews/structured/20261011T225503Z-bar/review.yaml; Earlier summary, findings, assessments and limitations, compared with current synonyms | supports | The earlier major ontology-synonym finding remains open. The graph proposal preserves those source-derived strings and does not treat broad or related names as interchangeable habitat identities. The original ontology release and earlier taxonomic resolution were not freshly audited. |

## Limits And Additional Notes

- Private proposal only. No maintained overlay, actual curation event, saved native review or completion credit is claimed.
- The current maintained record, exact selected source rows and complete generated projection were read. Four native PREGO taxon rows were inspected, without repeating taxonomy-resolution or original-isolate literature audits.
- The original PDF is a USDA-hosted scan of a 13-page publication. Selected Methods and Results were read; pages1,8,9 including Figure5 and Table2 were visually inspected. No complete bibliography, supplement or raw-data reanalysis is claimed.
- The source treats repeated within-well samples as independent for paired tests. This review retains only the qualitative intervention response and does not adopt those repeats as independent bar or treatment replication.
- Fixed order, co-injected KBr/counterions and additional injection flow prevent unique attribution to acetate alone. No contemporaneous untreated bar was established; stable tracers do not remove every time-related confounder.
- No absolute denitrification rate, effect size, nitrous-oxide response or taxon/protein mediator is asserted. The nitrate-derived nitrogen-gas interpretation remains scoped to the tracer experiment.
- The PDF bears AGU copyright. It remains a private local research source, with redistribution permission not established. Catalog lookup was empty and get failed generically; no shared-library upload or successful retrieval is claimed.
- The earlier major synonym finding is carried forward open without an external issue update. Its earlier external ontology and taxonomy audits are not fresh checks in this review.
- The independent clean-69588 full QC is running. Private schema, strict and isolation checks do not establish applied or whole-goal completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T021311Z-bar-hyporheic-tracer-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Bar: a bounded hyporheic field intervention and nitrogen-gas tracer response'
started_at: '2026-12-12T02:06:00Z'
finished_at: '2026-12-12T02:13:11Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-owner, source and projection assessment with
    separate adversarial scope check; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private two-edge graph captures an observed response to a field co-injection
  in one gravel bar. It preserves the landform identity and independent PREGO associations,
  and limits the endpoint to nitrogen-gas isotope enrichment. The earlier synonym
  finding remains open. Application and repository-wide gates remain pending.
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
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/aquatic/bar.yaml
    sha256: a09f0344863eb548732af07f0b9b6724319aec8cc2493b6706f1959be9722452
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
  - path: reviews/structured/20261011T225503Z-bar/review.yaml
    sha256: 9ba422b66b15c2a0dafe288d889676e79250ad9cf9b86dfe5713bb8b18921453
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000167
  path: data/habitats/aquatic/bar.yaml
  label: bar
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected authoritative input or context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Proposed causal overlay; not yet present
scope:
  description: Whole maintained owner and projection, exact source rows, selected
    original intervention and prior finding continuity.
  selection: One graphless soil-related owner in the frozen inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000167
  exclusions:
  - target: Universal denitrification rates and taxon or protein mediation
    reason: No such claims are established by the selected experiment.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/bar.yaml
  locator: Whole maintained record and exact PREGO, ontology, PATHS and curation rows
  summary: The bar is a depositional shoaling landform under hydrographic feature.
    One PREGO source reports four taxon associations, all retained with their ranks
    and score3. No ITEM decision or mechanism overlay is present. Native SEEDED status
    and all existing metadata remain unchanged.
  accessed_at: '2026-12-12T02:13:11Z'
  support: supports
  snapshot_sha256: 8efaa0b5fe4abc2dda999275d6857b5b370a4a97e8c94dcfc1ac05086989eea0
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2011JG001730
  locator: Original Methods2.1-2.4 pages3-6; Results3.2/3.3 pages9-10; Figure5 page8
    and Table2 page9 visually inspected
  summary: A sequential field co-injection of sodium acetate and KBr during nitrate-15/NaCl
    tracing is followed by increased nitrogen-gas isotope enrichment in K2,K3,J2.
    Stable conservative-tracer and nitrate-enrichment measurements support the within-system
    comparison. H2 is excluded because connectivity changes. The endpoint is a tracer
    signal rather than an absolute process rate.
  accessed_at: '2026-12-12T02:13:11Z'
  support: supports
  snapshot_sha256: 725f7b6440d509657790a7720fd6cf677dcba02c8bc1b98d70ef33d1ad60b026
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2011JG001730
  locator: Methods2.4, original page6; original Figure5 axes/caption and Methods phase
    timing
  summary: Five repeated observations within each well are treated by the source as
    independent for paired tests. They are not independent treatment assignments or
    replicated bars. Treatment order is fixed, and matched counterion-only and simultaneous
    untreated-bar controls are not established. The Figure5 caption says J3 while
    its axis, Table2 and Results identify J2; the candidate uses the convergent J2
    identity.
  accessed_at: '2026-12-12T02:13:11Z'
  support: supports
  snapshot_sha256: 78d9cee50f97d801b023e48302acba7dc2f53131a2d1f6b9af877de1e4f2426e
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private whole-corpus concept comparison and complete target projection
  summary: A three-node, two-edge proposal changes only causal_graphs in the selected
    owner. All non-graph fields and prior generated history remain byte-equivalent
    through the native writer; all other complete concepts are unchanged. No actual
    graph curation event or maintained overlay has been added.
  accessed_at: '2026-12-12T02:13:11Z'
  support: supports
  snapshot_sha256: aec04bc77465a3f1ef0db2c4374048de59ee2efc2f0141a5a37d31c0ff33eefb
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261011T225503Z-bar/review.yaml
  locator: Earlier summary, findings, assessments and limitations, compared with current
    synonyms
  summary: The earlier major ontology-synonym finding remains open. The graph proposal
    preserves those source-derived strings and does not treat broad or related names
    as interchangeable habitat identities. The original ontology release and earlier
    taxonomic resolution were not freshly audited.
  accessed_at: '2026-12-12T02:13:11Z'
  support: supports
  snapshot_sha256: 9ba422b66b15c2a0dafe288d889676e79250ad9cf9b86dfe5713bb8b18921453
checks:
- check_id: C1
  name: Private schema validation
  command: just validate-causal .temp/soil-causal-20261210/bar-zarnetske2011-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  summary: Actual terminal receipt and hashed log confirm this scoped check.
- check_id: C2
  name: Private strict validation
  command: just validate-strict .temp/soil-causal-20261210/bar-zarnetske2011-proof/bar.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  summary: Actual terminal receipt and hashed log confirm this scoped check.
- check_id: C3
  name: Private complete-concept isolation proof
  command: uv run python .temp/soil-causal-20261210/prove_bar_zarnetske2011.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  summary: Only the target causal_graphs field changes; all 3,217 other complete concepts
    remain identical.
- check_id: C4
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000167
  summary: This proposal is private. The separate clean-69588 full QC remains running
    and does not validate this unapplied candidate.
findings:
- finding_id: F1
  issue_key: envo-00000167-ontology-synonym-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Related or broader/narrower ontology names are promoted to exact
  description: The earlier review established that related and broader ontology names
    were flattened to exact synonyms. The same current strings remain, including bank,
    barrier island and seafloor feature. This proposal leaves the finding open and
    does not repeat the earlier external ontology audit or resolve issue1249.
  target_ids:
  - ENVO:00000167
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology synonym ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve declared scopes
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material hierarchy, scope, entity typing or comparison-contract
    defect.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261011T225503Z-bar
    finding_id: F1
- finding_id: F2
  issue_key: envo-00000167-field-tracer-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A bounded gravel-bar field tracer response is unrepresented
  description: The inspected intervention supports a narrowly scoped tracer-response
    graph, with explicit limits on treatment isolation and replication.
  target_ids:
  - ENVO:00000167
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Proposed maintained graph overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; no universal process or taxa-mediated
    pathway is required.
assessments:
- assessment_id: A1
  area: identity
  topic: Landform, source units and native status
  outcome: supported
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E1
  - E4
  summary: The bar owner is retained as a shoaling landform. A field hyporheic component
    does not become its identity. The four PREGO associations remain source reports
    and do not nominate a mediator. Native SEEDED status remains unchanged.
- assessment_id: A2
  area: graph
  topic: Manipulation and measured endpoint
  outcome: supported
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The whole co-injection has a positive tracer-signal response in the selected
    receiving wells. Conservative-tracer stability supports the bounded intervention
    interpretation; no rate, mediator, individual-component specificity or universal
    effect is inferred.
- assessment_id: A3
  area: evidence
  topic: Replication, treatment order and source inconsistencies
  outcome: concern
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E2
  - E3
  summary: One intervention, fixed order and repeated well observations limit causal
    isolation and external validity. The quantitative transport-time summaries and
    sampling-phase schedule are not adopted. J2 is identified from matching axes,
    Table2 and Results despite the caption typo.
- assessment_id: A4
  area: scope
  topic: Unresolved synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E1
  - E5
  summary: The earlier major finding remains open; this graph-only proposal does not
    certify synonym interchangeability or refresh upstream terminology.
actions:
- action_id: A1
  description: Apply the reviewed private graph through the maintained overlay after
    the active validation and review cycle.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000167
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Proposed maintained graph overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Append actual graph and session-history events; force and inspect the canary and
    complete regenerated diff.
  - Retain all non-graph metadata and prior history, including unchanged native status
    and unresolved synonym scope.
  - Pass schema, strict, evidence, reproduction, products, ontology and full QC gates,
    then save a linked applied review.
  - Preserve the whole-treatment, fixed-order and repeated-observation limits; do
    not convert tracer enrichment into an absolute process rate.
- action_id: A2
  description: Retain the existing issue1249 synonym follow-up and verify typed upstream
    relations before its separate generator remediation.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000167
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology synonym ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve declared scopes
  acceptance_checks:
  - Inspect the applicable ontology release and preserve exact, related and broad
    synonym distinctions through the extractor and seeder.
  - Regenerate through authoritative sources and validate synonym scopes; retain the
    earlier finding until a linked evidence-backed disposition is saved.
limitations:
- Private proposal only. No maintained overlay, actual curation event, saved native
  review or completion credit is claimed.
- The current maintained record, exact selected source rows and complete generated
  projection were read. Four native PREGO taxon rows were inspected, without repeating
  taxonomy-resolution or original-isolate literature audits.
- The original PDF is a USDA-hosted scan of a 13-page publication. Selected Methods
  and Results were read; pages1,8,9 including Figure5 and Table2 were visually inspected.
  No complete bibliography, supplement or raw-data reanalysis is claimed.
- The source treats repeated within-well samples as independent for paired tests.
  This review retains only the qualitative intervention response and does not adopt
  those repeats as independent bar or treatment replication.
- Fixed order, co-injected KBr/counterions and additional injection flow prevent unique
  attribution to acetate alone. No contemporaneous untreated bar was established;
  stable tracers do not remove every time-related confounder.
- No absolute denitrification rate, effect size, nitrous-oxide response or taxon/protein
  mediator is asserted. The nitrate-derived nitrogen-gas interpretation remains scoped
  to the tracer experiment.
- The PDF bears AGU copyright. It remains a private local research source, with redistribution
  permission not established. Catalog lookup was empty and get failed generically;
  no shared-library upload or successful retrieval is claimed.
- The earlier major synonym finding is carried forward open without an external issue
  update. Its earlier external ontology and taxonomy audits are not fresh checks in
  this review.
- The independent clean-69588 full QC is running. Private schema, strict and isolation
  checks do not establish applied or whole-goal completion.
links:
- https://doi.org/10.1029/2011JG001730
- https://github.com/CultureBotAI/HabitatMech/issues/1249
```
