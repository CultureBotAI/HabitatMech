# Agricultural potting mixture: derived-community assays and source-parent correction

- Review: 20261210T185139Z-potting-mixture-causal-and-parent-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T18:47:36Z
- Finished UTC: 2026-12-10T18:51:39Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The five-edge private graph has inspected primary support for a recovered community in two separate assays. One unsupported source-derived soil superclass requires a guarded correction. Native CLOSE identity and source counts remain supported; full publication QC is unavailable.

## Scope And Provenance

Whole native potting-mixture record, all source/parent contributions and five prospective graph edges.

Selection: Next soil-priority plant-growth material lacking a maintained graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f12549dedd14e2ad60c38153306dd2171d1d63fe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000133 | data/habitats/terrestrial/agricultural_potting_mixture.yaml | generated | agricultural potting mixture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current whole-record strict validation | passed | True | ENVO:03000133 | One complete record scanned with zero structural errors; structural validity does not resolve the superclass finding. |
| Private graph and owner validation | passed | True | ENVO:03000133 | One private graph, five edges, validated and read completely; exact ignored-inclusive owner search found no maintained graph. |
| Whole native projection and original source assessment | passed | True | ENVO:03000133 | Whole record, exact GOLD contribution, decision, ontology and context rows, original source methods/results/tables and public PMID identity were inspected. CBORG Valency metadata agrees with the original article; DOI was verified in the original HTML because Valency leaves it blank. |
| Complete publication QC | unavailable | True | ENVO:03000133 | The earlier retained-base publication block remains unresolved; no whole-corpus completion or complete-QC pass is claimed. |

## Scientific And Domain Assessments

### Plant-growth mixture rather than a mineral-soil requirement

identity: supported. Targets: ENVO:03000133.

The source-derived CLOSE mapping and ontology identity are retained; the compost/sand preparation is a scoped mixture example. The GOLD label stays a related synonym and the independent ontology synonym is preserved.

### Exact source-derived parent contribution

grounding: concern. Targets: ENVO:03000133.

Exclude only the GOLD.02b5e64573 contribution of ENVO:00001998. Retain ENVO:0010003, the one ORGANISM assertion, both source node IDs and CLOSE/REVIEWED status.

### Recovered seed community and separate functional assays

graph: supported. Targets: ENVO:03000133.

The graph distinguishes recovery in a compost/sand mixture, transfer to a separate challenged sterile-sand assay and linoleic-acid bioactivity testing. No serial pathway, isolated taxon, protein or direct lipid quantitation is asserted.

## Findings

### F1: Potting-mixture identity inherits a stronger soil superclass from GOLD context

major / open / confirmed; issue key: envo-03000133-gold-soil-superclass.

The resolved identity permits plant-growth mixtures of peat, bark, perlite, compost and sand without requiring soil. The GOLD Soil path therefore cannot establish that every instance is soil. Its contextual classification currently contributes ENVO:00001998 in addition to the independently justified agricultural environmental material parent.

## Recommended Actions And Acceptance Checks

### A1

Add one guarded GOLD-parent exclusion and the assessed mechanism overlay, then regenerate and verify the exact record.

- Append native histories for both maintained changes.
- Run and inspect a forced seed canary, then complete corpus regeneration without pruning.
- Preserve identity, source count/unit, synonyms and independent ontology parent; change only the unsupported parent and add the scoped graph.
- Pass strict targets, overlay/history, evidence, ontology, affected tests, reproduction and generated-site checks; record unavailable publication prerequisites and save a linked finding follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_potting_mixture.yaml; Whole native record and exact GOLD Potting soil source path, decision row 1792, source-parent resolver, biosample context, ontology term row 9670 and subclass row 8070 | supports | The native record retains CLOSE/REVIEWED identity ENVO:03000133, one ORGANISM assertion over GOLD nodes 5778/5779 and the correct agricultural-environmental-material parent. The separate 44-biosample context count is not the assertion count. The soil parent ENVO:00001998 comes only from source mint GOLD.02b5e64573 at Environmental &gt; Terrestrial &gt; Soil &gt; Potting soil. The definition permits mixtures without mineral soil and the ontology parent is ENVO:0010003. No existing graph, characteristic-taxon projection or directly targeted predecessor review was found in bounded ignored-inclusive searches. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/12514027/; Original PMC152418 HTML, Composts, Plant assays, Transplant experiments, Microbial isolations, Disease-suppressive properties, Fatty acid metabolism and Statistics Methods; original consortium Results and Tables 3/5 | supports | McKellar and Nelson 2003 studied cottonseed-colonizing microorganisms recovered from LC99 leaf-compost/quartz-sand medium. In a separate sterile-sand challenge, consortium transfer improved healthy seedling stands and quality compared with the challenged control; removal and filtered-washing controls did not reproduce protection. A separate 16-hour linoleic-acid exposure reduced subsequent germination-stimulating bioactivity, with restoration after fresh linoleate addition. Table 3 reports two-experiment means; the general Methods describes three repetitions. The five-edge candidate represents source recovery and both assays separately without claiming a sole biochemical mediator or a directly measured lipid loss. |
| E3 | https://github.com/CultureBotAI/HabitatMech/issues/2404; New issue body and OPEN-state readback | supports | The exact source-derived superclass finding was filed after a search of open and closed issues for potting returned no matches. The issue proposes a guarded parent exclusion, preserving the native ontology parent and source identity. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The graph remains a private candidate; no maintained coverage increase is counted yet.
- Two compost batches differ in collection year, storage and composition; this is not an isolated ageing or temperature experiment.
- Six cylinders are within-experiment replicates; Table 3 reports means from two experiments despite a three-repeat general Methods statement.
- Original HTML retains ASM copyright and no redistribution license was verified. It remains private; only the verified public PMID metadata has a durable library import with Drive publication pending.
- Source recovery is from seed surfaces, and the transfer assay is conducted outside the original compost/sand habitat preparation.
- The germination biosensor supports altered stimulatory activity; it does not directly quantify linoleate removal, carbon mineralization or exclusive mediation of seedling protection.
- Prior trusted-base diff checking flagged empty trailing TSV category/relation columns in an earlier citation-correction row; no clean branch-wide whitespace result is claimed.
- Historical source hashes were checked against committed blobs at f12549dedd14e2ad60c38153306dd2171d1d63fe. Full publication QC remains unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T185139Z-potting-mixture-causal-and-parent-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Agricultural potting mixture: derived-community assays and source-parent correction'
started_at: '2026-12-10T18:47:36Z'
finished_at: '2026-12-10T18:51:39Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source assessment by the curation agent,
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The five-edge private graph has inspected primary support for a recovered
  community in two separate assays. One unsupported source-derived soil superclass
  requires a guarded correction. Native CLOSE identity and source counts remain supported;
  full publication QC is unavailable.
source:
  git_revision: f12549dedd14e2ad60c38153306dd2171d1d63fe
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: f7ec709f0b8a487bcd214faa1904b3721793d877aecf72e4308b975b602f2b93
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: 5a90282e485bd6f927560d5d6fd7f6e39acb99633f9e8b745c9096930cede1e6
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:03000133
  path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  label: agricultural potting mixture
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole native potting-mixture record, all source/parent contributions
    and five prospective graph edges.
  selection: Next soil-priority plant-growth material lacking a maintained graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000133
  exclusions:
  - target: Universal suppression, particular microbial strains or proteins, field
      efficacy and biochemical mediation
    reason: The experiments establish scoped community-transfer and bioactivity responses,
      not these broader mechanisms.
checks:
- check_id: C1
  name: Current whole-record strict validation
  command: just validate-strict data/habitats/terrestrial/agricultural_potting_mixture.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: One complete record scanned with zero structural errors; structural validity
    does not resolve the superclass finding.
- check_id: C2
  name: Private graph and owner validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/potting-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: One private graph, five edges, validated and read completely; exact ignored-inclusive
    owner search found no maintained graph.
- check_id: C3
  name: Whole native projection and original source assessment
  status: passed
  required: true
  target_ids:
  - ENVO:03000133
  summary: Whole record, exact GOLD contribution, decision, ontology and context rows,
    original source methods/results/tables and public PMID identity were inspected.
    CBORG Valency metadata agrees with the original article; DOI was verified in the
    original HTML because Valency leaves it blank.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:03000133
  summary: The earlier retained-base publication block remains unresolved; no whole-corpus
    completion or complete-QC pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  locator: Whole native record and exact GOLD Potting soil source path, decision row
    1792, source-parent resolver, biosample context, ontology term row 9670 and subclass
    row 8070
  summary: The native record retains CLOSE/REVIEWED identity ENVO:03000133, one ORGANISM
    assertion over GOLD nodes 5778/5779 and the correct agricultural-environmental-material
    parent. The separate 44-biosample context count is not the assertion count. The
    soil parent ENVO:00001998 comes only from source mint GOLD.02b5e64573 at Environmental
    > Terrestrial > Soil > Potting soil. The definition permits mixtures without mineral
    soil and the ontology parent is ENVO:0010003. No existing graph, characteristic-taxon
    projection or directly targeted predecessor review was found in bounded ignored-inclusive
    searches.
  accessed_at: '2026-12-10T18:51:39Z'
  support: supports
  snapshot_sha256: 681dfbd3e152599f3c13aca8cc7f9ca1a342b350c2cf07d588acaee42136a787
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/12514027/
  locator: Original PMC152418 HTML, Composts, Plant assays, Transplant experiments,
    Microbial isolations, Disease-suppressive properties, Fatty acid metabolism and
    Statistics Methods; original consortium Results and Tables 3/5
  summary: McKellar and Nelson 2003 studied cottonseed-colonizing microorganisms recovered
    from LC99 leaf-compost/quartz-sand medium. In a separate sterile-sand challenge,
    consortium transfer improved healthy seedling stands and quality compared with
    the challenged control; removal and filtered-washing controls did not reproduce
    protection. A separate 16-hour linoleic-acid exposure reduced subsequent germination-stimulating
    bioactivity, with restoration after fresh linoleate addition. Table 3 reports
    two-experiment means; the general Methods describes three repetitions. The five-edge
    candidate represents source recovery and both assays separately without claiming
    a sole biochemical mediator or a directly measured lipid loss.
  accessed_at: '2026-12-10T18:51:39Z'
  support: supports
  snapshot_sha256: 4546dc41cd1f60e97602195b4d916a3a036cc11000dd6dc3a9ec35fbad385b04
- evidence_id: E3
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2404
  locator: New issue body and OPEN-state readback
  summary: The exact source-derived superclass finding was filed after a search of
    open and closed issues for potting returned no matches. The issue proposes a guarded
    parent exclusion, preserving the native ontology parent and source identity.
  accessed_at: '2026-12-10T18:51:39Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Plant-growth mixture rather than a mineral-soil requirement
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
  summary: The source-derived CLOSE mapping and ontology identity are retained; the
    compost/sand preparation is a scoped mixture example. The GOLD label stays a related
    synonym and the independent ontology synonym is preserved.
- assessment_id: A2
  area: grounding
  topic: Exact source-derived parent contribution
  outcome: concern
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E3
  summary: Exclude only the GOLD.02b5e64573 contribution of ENVO:00001998. Retain
    ENVO:0010003, the one ORGANISM assertion, both source node IDs and CLOSE/REVIEWED
    status.
- assessment_id: A3
  area: graph
  topic: Recovered seed community and separate functional assays
  outcome: supported
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E2
  summary: The graph distinguishes recovery in a compost/sand mixture, transfer to
    a separate challenged sterile-sand assay and linoleic-acid bioactivity testing.
    No serial pathway, isolated taxon, protein or direct lipid quantitation is asserted.
findings:
- finding_id: F1
  issue_key: envo-03000133-gold-soil-superclass
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Potting-mixture identity inherits a stronger soil superclass from GOLD context
  description: The resolved identity permits plant-growth mixtures of peat, bark,
    perlite, compost and sand without requiring soil. The GOLD Soil path therefore
    cannot establish that every instance is soil. Its contextual classification currently
    contributes ENVO:00001998 in addition to the independently justified agricultural
    environmental material parent.
  target_ids:
  - ENVO:03000133
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path and expected-parent guards
  rule_id: 'docs/CURATION.md: parent_habitats is strictly broader'
  native_severity: major
  normalization_reason: Unsupported material superclass changes the habitat hierarchy.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2404
actions:
- action_id: A1
  description: Add one guarded GOLD-parent exclusion and the assessed mechanism overlay,
    then regenerate and verify the exact record.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact path and parent guard
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Mechanism curation
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append native histories for both maintained changes.
  - Run and inspect a forced seed canary, then complete corpus regeneration without
    pruning.
  - Preserve identity, source count/unit, synonyms and independent ontology parent;
    change only the unsupported parent and add the scoped graph.
  - Pass strict targets, overlay/history, evidence, ontology, affected tests, reproduction
    and generated-site checks; record unavailable publication prerequisites and save
    a linked finding follow-up.
limitations:
- Same-agent assessment, not independent peer review.
- The graph remains a private candidate; no maintained coverage increase is counted
  yet.
- Two compost batches differ in collection year, storage and composition; this is
  not an isolated ageing or temperature experiment.
- Six cylinders are within-experiment replicates; Table 3 reports means from two experiments
  despite a three-repeat general Methods statement.
- Original HTML retains ASM copyright and no redistribution license was verified.
  It remains private; only the verified public PMID metadata has a durable library
  import with Drive publication pending.
- Source recovery is from seed surfaces, and the transfer assay is conducted outside
  the original compost/sand habitat preparation.
- The germination biosensor supports altered stimulatory activity; it does not directly
  quantify linoleate removal, carbon mineralization or exclusive mediation of seedling
  protection.
- Prior trusted-base diff checking flagged empty trailing TSV category/relation columns
  in an earlier citation-correction row; no clean branch-wide whitespace result is
  claimed.
- Historical source hashes were checked against committed blobs at f12549dedd14e2ad60c38153306dd2171d1d63fe.
  Full publication QC remains unavailable.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2404
```
