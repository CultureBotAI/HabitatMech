# Soil microcosm: corrected citations and applied nitrogen-pool graph

- Review: 20261212T111159Z-soil-microcosm-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T11:11:10.541045Z
- Finished UTC: 2026-12-12T11:11:59.793284Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both maintained citation notes now identify the inspected soil experiment. The current graph retains one context edge and two measured nitrogen-pool responses within the constructed-system scope. The citation finding is resolved locally; full current quality gates remain pending.

## Scope And Provenance

Whole current soil-microcosm owner, both citation rows and all three applied graph edges.

Selection: Earlier graph-bearing soil owner selected for follow-up of its saved citation finding.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.853ee40b1d | data/habitats/engineered/soil_microcosm.yaml | generated | soil microcosm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict schema | passed | True | habitatmech:GOLD.853ee40b1d | Observed terminal session 17903 exit 0; log SHA256 cc07160f1de3454e0dc89af846447c3567646f8088af06f9aa7b1d836b75f12c. |
| Current overlay schema | passed | True | habitatmech:GOLD.853ee40b1d | Observed terminal session 77591 exit 0; log SHA256 b671ff05941ae70660d0c27a20fb756b6c501db81b35e58e36bdc44c3fcf4a90. |
| Native current and historical fidelity | passed | True | habitatmech:GOLD.853ee40b1d | Observed terminal session 82143 exit 0; log SHA256 d9a5de40efe36a5258189db04f90ce0488c82fc338e5f37f2692287026920f3b. |
| Complete quality and current product gates | unavailable | True | habitatmech:GOLD.853ee40b1d | Session 32292 remains live at this frozen base. No unfinished or historical failed result is reported as a pass. |

## Scientific And Domain Assessments

### Experimental system and broader genus

identity: supported. Targets: habitatmech:GOLD.853ee40b1d.

The constructed soil-containing experimental system fits its retained microcosm genus. Soil in the later medium triad describes the contents; it does not replace the system identity.

### Definition references and source accounting

provenance: supported. Targets: habitatmech:GOLD.853ee40b1d.

The corrected notes identify the inspected paper and distinguish the earlier errors as historical explanations. Frozen zero counts remain omitted; the later 868-biosample aggregate and 24-sample triad evidence remain separate. No taxon or measured-parameter annotation is projected.

### Condition-specific endpoint comparisons

graph: supported. Targets: habitatmech:GOLD.853ee40b1d.

The context edge attaches the experiment to its system owner. Treatment edges preserve separate ammonium and combined oxidized-nitrogen pools, triplicate destructive sampling and the absence of a significant dose difference. No gross mineralization or direct enzyme mechanism is inferred.

### Current final gates and persistence

completeness: unknown. Targets: habitatmech:GOLD.853ee40b1d.

The scoped citation repair and graph are supported in the exact current bytes. Full quality gates, final saving and authorized publication remain pending.

## Findings

### F1: Maintained soil-microcosm references now identify the inspected experiment

major / resolved / confirmed; issue key: soil-microcosm-definition-reference-mismatch.

The exact decision and definition notes now identify Offre et al. 2009 and explain the superseded unrelated citations. The retained definition is supported by its constructed soil-bottle methods.

Disposition: The whole affected record, both maintained rows, native projection and selected primary Methods were inspected. The citation mismatch is resolved in these local bytes. Older reviews remain immutable, required full gates remain pending and no GitHub issue closure is claimed.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil_microcosm.yaml; Whole current generated record and maintained overlay | supports | The engineered soil-containing microcosm remains distinct from its soil contents. Four nodes and three edges describe the controlled acetylene experiment. |
| E2 | Maintained exact source, definition and decision rows; GOLD.853ee40b1d; Engineered &gt; Artificial ecosystem &gt; Soil microcosm | supports | Both citation notes explicitly replace the unrelated references with Offre et al. The source nodes, omitted zero counts, definition, two exact synonyms, microcosm genus and native lifecycle are retained. |
| E3 | https://doi.org/10.1111/j.1574-6941.2009.00725.x; Publisher PDF pp. 99-102: identity, Methods and soil nitrification kinetics | supports | The source used pooled agricultural soil in replicated serum bottles, with acetylene replenished after aeration and destructive sampling. Its chemical assay measured KCl-extractable ammonium and combined nitrite plus nitrate. |
| E4 | https://doi.org/10.1111/j.1574-6941.2009.00725.x; Figure 1 and accompanying Results on publisher p. 102, visually reread | supports | Acetylene treatments accumulated ammonium while controls remained low. Combined nitrite-plus-nitrate increased in controls but not significantly from baseline in treated bottles. Triplicate means and SEM are explicit; doses did not differ significantly. |
| E5 | .temp/soil-causal-20261210/soil-microcosm-current-bridge-98f7b6.json; Complete native corpus construction and exact historical owner comparison | supports | The current record exactly matches the validated native projection. Only graph and history fields differ from the prior target; both maintained rows carry the corrected reference. |
| E6 | reviews/structured/20261210T104544Z-soil-microcosm-citation-audit/review.yaml; F1, soil-microcosm-definition-reference-mismatch | supports | The predecessor identified two unrelated publications in the definition evidence. Its reference-identity assessment and historical limitations remain available. |

## Limits And Additional Notes

- This validated private draft remains unsaved while the frozen whole-repository quality gate runs; no completed-enrichment or publication credit is assigned.
- The earlier primary-source acquisition and reference-identity checks are reused. Materials and methods, nitrogen-pool Results and the rendered Figure 1 page were reread; raw data were not reanalyzed.
- The source soil came from one pooled field plot. Independent incubation bottles do not establish independent field-site replication or field performance.
- Both plotted nitrogen endpoints are operational extractable pools. They do not measure gross mineralization, nitrate leaching, gas emissions or a specific enzyme target.
- The licensed original remains local in this follow-up; no registration or publication retry was made.
- Existing UNGROUNDED and REVIEWED states are preserved without claiming a new exhaustive ontology search. Later biosample and triad aggregates do not reconstruct membership in the earlier frozen source inventory.
- No external issue is closed or otherwise changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T111159Z-soil-microcosm-current-applied-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil microcosm: corrected citations and applied nitrogen-pool graph'
started_at: '2026-12-12T11:11:10.541045Z'
finished_at: '2026-12-12T11:11:59.793284Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up of the prior citation audit and implemented
    graph; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: Both maintained citation notes now identify the inspected soil experiment.
  The current graph retains one context edge and two measured nitrogen-pool responses
  within the constructed-system scope. The citation finding is resolved locally; full
  current quality gates remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_microcosm.yaml
    sha256: 28e92e0746e6ffe28698dca79d34f0724092cd4e4ae622d1faf18db73cd16fe6
    role: context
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
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: 540b9a48538725f0465e08a16d7c3db11677b35cadee6f6a0e1a7349aea617dd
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T104544Z-soil-microcosm-citation-audit/review.yaml
    sha256: 9779318511afaba8cc152a4da39ec6be9660af689de61336c5e27b3c84eb8bdd
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.853ee40b1d
  path: data/habitats/engineered/soil_microcosm.yaml
  label: soil microcosm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or graph input
scope:
  description: Whole current soil-microcosm owner, both citation rows and all three
    applied graph edges.
  selection: Earlier graph-bearing soil owner selected for follow-up of its saved
    citation finding.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.853ee40b1d
  exclusions:
  - target: Other owners, exhaustive ontology discovery and microbial dominance or
      enzyme mechanisms
    reason: The selected review checks the constructed-system identity, citation repair
      and directly measured endpoints.
checks:
- check_id: C1
  name: Current strict schema
  command: just validate-strict data/habitats/engineered/soil_microcosm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: Observed terminal session 17903 exit 0; log SHA256 cc07160f1de3454e0dc89af846447c3567646f8088af06f9aa7b1d836b75f12c.
- check_id: C2
  name: Current overlay schema
  command: just validate-causal curation/causal_graphs/soil_microcosm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: Observed terminal session 77591 exit 0; log SHA256 b671ff05941ae70660d0c27a20fb756b6c501db81b35e58e36bdc44c3fcf4a90.
- check_id: C3
  name: Native current and historical fidelity
  command: uv run python .temp/soil-causal-20261210/bridge_soil_microcosm_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: Observed terminal session 82143 exit 0; log SHA256 d9a5de40efe36a5258189db04f90ce0488c82fc338e5f37f2692287026920f3b.
- check_id: C4
  name: Complete quality and current product gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: Session 32292 remains live at this frozen base. No unfinished or historical
    failed result is reported as a pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil_microcosm.yaml
  locator: Whole current generated record and maintained overlay
  summary: The engineered soil-containing microcosm remains distinct from its soil
    contents. Four nodes and three edges describe the controlled acetylene experiment.
  accessed_at: '2026-12-12T11:11:59.793284Z'
  support: supports
  snapshot_sha256: 540b9a48538725f0465e08a16d7c3db11677b35cadee6f6a0e1a7349aea617dd
- evidence_id: E2
  kind: record_content
  reference: Maintained exact source, definition and decision rows
  locator: GOLD.853ee40b1d; Engineered > Artificial ecosystem > Soil microcosm
  summary: Both citation notes explicitly replace the unrelated references with Offre
    et al. The source nodes, omitted zero counts, definition, two exact synonyms,
    microcosm genus and native lifecycle are retained.
  accessed_at: '2026-12-12T11:11:59.793284Z'
  support: supports
  snapshot_sha256: f65697c87a7e6a7f69c7daf02eb7d9e46f4cd5bfea4b8ef6b7aa1ad81009cee2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2009.00725.x
  locator: 'Publisher PDF pp. 99-102: identity, Methods and soil nitrification kinetics'
  summary: The source used pooled agricultural soil in replicated serum bottles, with
    acetylene replenished after aeration and destructive sampling. Its chemical assay
    measured KCl-extractable ammonium and combined nitrite plus nitrate.
  accessed_at: '2026-12-12T11:11:59.793284Z'
  support: supports
  snapshot_sha256: e2f445b0c9764a4d746f7127b635c60b321294145c59f31ef3029053bfcdfbf6
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2009.00725.x
  locator: Figure 1 and accompanying Results on publisher p. 102, visually reread
  summary: Acetylene treatments accumulated ammonium while controls remained low.
    Combined nitrite-plus-nitrate increased in controls but not significantly from
    baseline in treated bottles. Triplicate means and SEM are explicit; doses did
    not differ significantly.
  accessed_at: '2026-12-12T11:11:59.793284Z'
  support: supports
  snapshot_sha256: 0785830268980035df75cdac5c7a67a913b2e2b9c25bdf4dc91dc3313733135f
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/soil-microcosm-current-bridge-98f7b6.json
  locator: Complete native corpus construction and exact historical owner comparison
  summary: The current record exactly matches the validated native projection. Only
    graph and history fields differ from the prior target; both maintained rows carry
    the corrected reference.
  accessed_at: '2026-12-12T11:11:59.793284Z'
  support: supports
  snapshot_sha256: 7d52e712f3c90816604e2ed557692f61afba3e3e837d40542bd8d6de809b5d60
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T104544Z-soil-microcosm-citation-audit/review.yaml
  locator: F1, soil-microcosm-definition-reference-mismatch
  summary: The predecessor identified two unrelated publications in the definition
    evidence. Its reference-identity assessment and historical limitations remain
    available.
  accessed_at: '2026-12-12T11:11:59.793284Z'
  support: supports
  snapshot_sha256: 9779318511afaba8cc152a4da39ec6be9660af689de61336c5e27b3c84eb8bdd
assessments:
- assessment_id: A1
  area: identity
  topic: Experimental system and broader genus
  outcome: supported
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The constructed soil-containing experimental system fits its retained microcosm
    genus. Soil in the later medium triad describes the contents; it does not replace
    the system identity.
- assessment_id: A2
  area: provenance
  topic: Definition references and source accounting
  outcome: supported
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E2
  - E3
  - E5
  - E6
  summary: The corrected notes identify the inspected paper and distinguish the earlier
    errors as historical explanations. Frozen zero counts remain omitted; the later
    868-biosample aggregate and 24-sample triad evidence remain separate. No taxon
    or measured-parameter annotation is projected.
- assessment_id: A3
  area: graph
  topic: Condition-specific endpoint comparisons
  outcome: supported
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The context edge attaches the experiment to its system owner. Treatment
    edges preserve separate ammonium and combined oxidized-nitrogen pools, triplicate
    destructive sampling and the absence of a significant dose difference. No gross
    mineralization or direct enzyme mechanism is inferred.
- assessment_id: A4
  area: completeness
  topic: Current final gates and persistence
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E5
  summary: The scoped citation repair and graph are supported in the exact current
    bytes. Full quality gates, final saving and authorized publication remain pending.
findings:
- finding_id: F1
  issue_key: soil-microcosm-definition-reference-mismatch
  category: provenance
  severity: major
  status: resolved
  certainty: confirmed
  title: Maintained soil-microcosm references now identify the inspected experiment
  description: The exact decision and definition notes now identify Offre et al. 2009
    and explain the superseded unrelated citations. The retained definition is supported
    by its constructed soil-bottle methods.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T104544Z-soil-microcosm-citation-audit
    finding_id: F1
  disposition_reason: The whole affected record, both maintained rows, native projection
    and selected primary Methods were inspected. The citation mismatch is resolved
    in these local bytes. Older reviews remain immutable, required full gates remain
    pending and no GitHub issue closure is claimed.
actions: []
limitations:
- This validated private draft remains unsaved while the frozen whole-repository quality
  gate runs; no completed-enrichment or publication credit is assigned.
- The earlier primary-source acquisition and reference-identity checks are reused.
  Materials and methods, nitrogen-pool Results and the rendered Figure 1 page were
  reread; raw data were not reanalyzed.
- The source soil came from one pooled field plot. Independent incubation bottles
  do not establish independent field-site replication or field performance.
- Both plotted nitrogen endpoints are operational extractable pools. They do not measure
  gross mineralization, nitrate leaching, gas emissions or a specific enzyme target.
- The licensed original remains local in this follow-up; no registration or publication
  retry was made.
- Existing UNGROUNDED and REVIEWED states are preserved without claiming a new exhaustive
  ontology search. Later biosample and triad aggregates do not reconstruct membership
  in the earlier frozen source inventory.
- No external issue is closed or otherwise changed.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T104544Z-soil-microcosm-citation-audit
  relationship: Reassesses the current owner and corrected maintained citation rows;
    resolves the scoped mismatch finding while retaining pending full gates.
```
