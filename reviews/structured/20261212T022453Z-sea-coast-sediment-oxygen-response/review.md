# Sea coast: a scoped sediment glucose and oxygen-consumption experiment

- Review: 20261212T022453Z-sea-coast-sediment-oxygen-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T02:15:00Z
- Finished UTC: 2026-12-12T02:24:53Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private two-edge graph captures the glucose-associated increase in oxygen consumption in coastal sediment reactors. The coastal-region identity, source metadata and prior native status remain unchanged. The graph preserves experimental limits and avoids assigning a unique denitrification or taxon-mediated pathway. Application is pending.

## Scope And Provenance

Whole maintained owner, exact native source context, selected original intervention and complete private projection.

Selection: One graphless owner retained in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000303 | data/habitats/terrestrial/sea_coast.yaml | generated | sea coast |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private schema validation | passed | True | ENVO:00000303 | Observed terminal exit 0 and verified log hash. |
| Private strict validation | passed | True | ENVO:00000303 | Observed terminal exit 0 and verified log hash. |
| Complete-concept isolation proof | passed | True | ENVO:00000303 | Only the intended causal_graphs field changes; all 3,217 other complete concepts remain identical. |
| Private evidence format preflight | passed | True | ENVO:00000303 | Two NO_QUOTE items, zero errors; this verifies evidence format and does not independently certify scientific support. |
| Applied repository gates | skipped | True | ENVO:00000303 | No maintained application. Separate full QC runs on clean 69588 and does not validate this private proposal. |

## Scientific And Domain Assessments

### Coastal region and sampled component

identity: supported. Targets: ENVO:00000303.

Retain the region identity and current parent; a sampled beach sediment is an experimental component, not the owner identity. PREGO associations remain independent provenance.

### Manipulation and measured endpoint

graph: supported. Targets: ENVO:00000303.

The controlled glucose comparison supports increased oxygen consumption within these reactor conditions. Retain qualitative direction without a numerical rate or inferred denitrification chain.

### Replication, concentration units and process attribution

evidence: concern. Targets: ENVO:00000303.

Three reactors per treatment do not replicate beaches. Four samples per reactor are repeated measures. DOC is carbon concentration; inconsistent absolute-rate units and absent sterile oxygen controls limit quantitative and mechanism-specific claims.

## Findings

### F1: A measured coastal sediment treatment response is unrepresented

minor / open / confirmed; issue key: envo-00000303-coastal-sediment-graph-gap.

The inspected experiment supports a bounded qualitative oxygen-consumption response, currently absent from this owner.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed overlay after the active clean-snapshot validation and native review cycle.

- Append actual graph and session-history events, force the canary and read the complete regenerated target.
- Preserve all non-graph fields and prior history; no status promotion from the existence of this review.
- Pass schema, strict, evidence, reproduction, products, ontology and full QC gates, then save a linked applied observation.
- Keep the treatment, repeated-measures and process-attribution limits; do not infer nitrate removal or unique microbial mediation from this oxygen endpoint.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sea_coast.yaml; Whole maintained record, exact decision, PREGO, ontology, PATHS and parent-exclusion rows | supports | The sea coast remains a TERRESTRIAL coastal region with sole coast parent (ENVO:01000687). Its PREGO source reports 79 taxa, with 25 selected rows. The earlier ITEM decision separates the coastal-soil source. Those associations and native REVIEWED status are preserved. |
| E2 | https://doi.org/10.3389/fmars.2021.642143; Original Methods pp2-5, Table 1 p4; Results p5 and visually inspected Figure 3A p7 | supports | Glucose addition to nitrate-containing, nearly oxygen-saturated inflow increases dissolved oxygen consumption across repacked beach sediment reactors in spring and autumn collections. The comparison is group E versus B. Three reactors per treatment have four repeated output samples each. |
| E3 | https://doi.org/10.3389/fmars.2021.642143; Original Table 1, Methods and Results unit comparison; selected publisher Discussion | supports | DOC values are total carbon concentration, not glucose molarity. The endpoint does not identify a taxon, pathway or exclusively microbial contribution. The separate autoclaved adsorption experiment does not supply a sterile oxygen-consumption control. Core allocation and raw-data statistical treatment were not established. |
| E4 | src/habitatmech/seed.py; Whole private projection and complete-corpus concept comparison | supports | The three-node two-edge graph is the only record-field change. All source metadata, the 79 TAXON assertion count, 25 displayed rows, prior history and other complete concepts are retained. No actual event or overlay is applied. |

## Limits And Additional Notes

- Private proposal only; no maintained graph, actual event, saved review or completion credit.
- The whole maintained owner, complete projection and all 25 selected PREGO taxon rows were read. No fresh external taxonomy-resolution or original-isolate audit is claimed.
- The 15-page original publisher PDF was checked for identity and complete extraction. Selected Methods and Results were read; original pages 1, 7 and 15 were visually inspected. No complete bibliography, supplement, raw sequence or raw statistical reanalysis is claimed.
- Three reactor replicates per treatment and four repeated samples per reactor do not establish independent beach replication or documented independent-core allocation.
- The source abstract uses ambiguous glucose molarity wording; the graph records total DOC from Table 1. Rate-normalization units differ between Results prose and Figure 3, so no numerical rate is adopted.
- Oxygen consumption alone does not isolate a unique respiratory pathway or exclusive microbial contribution. The adsorption controls are not matched sterile oxygen-consumption reactors.
- Existing native REVIEWED status derives from the earlier ITEM source decision. This proposal does not newly certify all organism names, ontology synonym scopes or comprehensive habitat mechanisms.
- The library initially rejected a non-Z acquisition timestamp with a generic failure. The corrected timestamp import has a verified durable local object; terminal exit 2 leaves Drive publication pending; shared availability is not claimed.
- The separate clean 69588 full QC is running; private checks do not establish applied or whole-goal completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T022453Z-sea-coast-sediment-oxygen-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Sea coast: a scoped sediment glucose and oxygen-consumption experiment'
started_at: '2026-12-12T02:15:00Z'
finished_at: '2026-12-12T02:24:53Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-owner and original-source assessment with an
    adversarial scope check; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private two-edge graph captures the glucose-associated increase in oxygen
  consumption in coastal sediment reactors. The coastal-region identity, source metadata
  and prior native status remain unchanged. The graph preserves experimental limits
  and avoids assigning a unique denitrification or taxon-mediated pathway. Application
  is pending.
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
  - path: data/habitats/terrestrial/sea_coast.yaml
    sha256: 30bbf92110353f4cac32f9438fbbac088c1c5d19a4a0218e255d727db00ed481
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000303
  path: data/habitats/terrestrial/sea_coast.yaml
  label: sea coast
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
    path: curation/causal_graphs/sea_coast.yaml
    role: Proposed causal overlay; not yet present
scope:
  description: Whole maintained owner, exact native source context, selected original
    intervention and complete private projection.
  selection: One graphless owner retained in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000303
  exclusions:
  - target: Universal coastal mechanisms and taxon-specific denitrification
    reason: The selected experiment does not establish these claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sea_coast.yaml
  locator: Whole maintained record, exact decision, PREGO, ontology, PATHS and parent-exclusion
    rows
  summary: The sea coast remains a TERRESTRIAL coastal region with sole coast parent
    (ENVO:01000687). Its PREGO source reports 79 taxa, with 25 selected rows. The
    earlier ITEM decision separates the coastal-soil source. Those associations and
    native REVIEWED status are preserved.
  accessed_at: '2026-12-12T02:24:53Z'
  support: supports
  snapshot_sha256: c3a52ee4d7d2de6217907c6d88217a3f91bb842e9de75c2fd52e694cb4a0dea0
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2021.642143
  locator: Original Methods pp2-5, Table 1 p4; Results p5 and visually inspected Figure
    3A p7
  summary: Glucose addition to nitrate-containing, nearly oxygen-saturated inflow
    increases dissolved oxygen consumption across repacked beach sediment reactors
    in spring and autumn collections. The comparison is group E versus B. Three reactors
    per treatment have four repeated output samples each.
  accessed_at: '2026-12-12T02:24:53Z'
  support: supports
  snapshot_sha256: 7a37124e9cbfa5f86e948b1f26d62740279b67536a97eb9c722a1c6e49b62f89
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2021.642143
  locator: Original Table 1, Methods and Results unit comparison; selected publisher
    Discussion
  summary: DOC values are total carbon concentration, not glucose molarity. The endpoint
    does not identify a taxon, pathway or exclusively microbial contribution. The
    separate autoclaved adsorption experiment does not supply a sterile oxygen-consumption
    control. Core allocation and raw-data statistical treatment were not established.
  accessed_at: '2026-12-12T02:24:53Z'
  support: supports
  snapshot_sha256: d629aa2b1cbd46ad28c023300a088e8fd1583a3aa940bb4d57a5ae82e762ef7c
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Whole private projection and complete-corpus concept comparison
  summary: The three-node two-edge graph is the only record-field change. All source
    metadata, the 79 TAXON assertion count, 25 displayed rows, prior history and other
    complete concepts are retained. No actual event or overlay is applied.
  accessed_at: '2026-12-12T02:24:53Z'
  support: supports
  snapshot_sha256: 18aca02e704c9efbacc29c0320bcdb3d9f79a1fdbdd922ef551e1012b55ea431
checks:
- check_id: C1
  name: Private schema validation
  command: just validate-causal .temp/soil-causal-20261210/sea-coast-jiang2021-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: Observed terminal exit 0 and verified log hash.
- check_id: C2
  name: Private strict validation
  command: just validate-strict .temp/soil-causal-20261210/sea-coast-jiang2021-proof/sea_coast.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: Observed terminal exit 0 and verified log hash.
- check_id: C3
  name: Complete-concept isolation proof
  command: uv run python .temp/soil-causal-20261210/prove_sea_coast_jiang2021.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000303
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
  - ENVO:00000303
  summary: Two NO_QUOTE items, zero errors; this verifies evidence format and does
    not independently certify scientific support.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000303
  summary: No maintained application. Separate full QC runs on clean 69588 and does
    not validate this private proposal.
findings:
- finding_id: F1
  issue_key: envo-00000303-coastal-sediment-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A measured coastal sediment treatment response is unrepresented
  description: The inspected experiment supports a bounded qualitative oxygen-consumption
    response, currently absent from this owner.
  target_ids:
  - ENVO:00000303
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; absence of a comprehensive universal
    pathway is not a schema defect.
assessments:
- assessment_id: A1
  area: identity
  topic: Coastal region and sampled component
  outcome: supported
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E1
  - E4
  summary: Retain the region identity and current parent; a sampled beach sediment
    is an experimental component, not the owner identity. PREGO associations remain
    independent provenance.
- assessment_id: A2
  area: graph
  topic: Manipulation and measured endpoint
  outcome: supported
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E2
  - E3
  summary: The controlled glucose comparison supports increased oxygen consumption
    within these reactor conditions. Retain qualitative direction without a numerical
    rate or inferred denitrification chain.
- assessment_id: A3
  area: evidence
  topic: Replication, concentration units and process attribution
  outcome: concern
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E2
  - E3
  summary: Three reactors per treatment do not replicate beaches. Four samples per
    reactor are repeated measures. DOC is carbon concentration; inconsistent absolute-rate
    units and absent sterile oxygen controls limit quantitative and mechanism-specific
    claims.
actions:
- action_id: A1
  description: Apply the reviewed overlay after the active clean-snapshot validation
    and native review cycle.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Proposed maintained causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Append actual graph and session-history events, force the canary and read the
    complete regenerated target.
  - Preserve all non-graph fields and prior history; no status promotion from the
    existence of this review.
  - Pass schema, strict, evidence, reproduction, products, ontology and full QC gates,
    then save a linked applied observation.
  - Keep the treatment, repeated-measures and process-attribution limits; do not infer
    nitrate removal or unique microbial mediation from this oxygen endpoint.
limitations:
- Private proposal only; no maintained graph, actual event, saved review or completion
  credit.
- The whole maintained owner, complete projection and all 25 selected PREGO taxon
  rows were read. No fresh external taxonomy-resolution or original-isolate audit
  is claimed.
- The 15-page original publisher PDF was checked for identity and complete extraction.
  Selected Methods and Results were read; original pages 1, 7 and 15 were visually
  inspected. No complete bibliography, supplement, raw sequence or raw statistical
  reanalysis is claimed.
- Three reactor replicates per treatment and four repeated samples per reactor do
  not establish independent beach replication or documented independent-core allocation.
- The source abstract uses ambiguous glucose molarity wording; the graph records total
  DOC from Table 1. Rate-normalization units differ between Results prose and Figure
  3, so no numerical rate is adopted.
- Oxygen consumption alone does not isolate a unique respiratory pathway or exclusive
  microbial contribution. The adsorption controls are not matched sterile oxygen-consumption
  reactors.
- Existing native REVIEWED status derives from the earlier ITEM source decision. This
  proposal does not newly certify all organism names, ontology synonym scopes or comprehensive
  habitat mechanisms.
- The library initially rejected a non-Z acquisition timestamp with a generic failure.
  The corrected timestamp import has a verified durable local object; terminal exit
  2 leaves Drive publication pending; shared availability is not claimed.
- The separate clean 69588 full QC is running; private checks do not establish applied
  or whole-goal completion.
links:
- https://doi.org/10.3389/fmars.2021.642143
```
