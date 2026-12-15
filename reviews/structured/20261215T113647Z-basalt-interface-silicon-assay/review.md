# In vitro silicon release from basalt with a soil-interface isolate

- Review: 20261215T113647Z-basalt-interface-silicon-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:30:01.753332Z
- Finished UTC: 2026-12-15T11:36:47.713690Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Olsson-Francis et al. connect the rock-contacting soil to the isolate used in a batch culture and measure dissolved silicon from milled basalt. Classify both the isolate-experiment link and its measured response as IN_VITRO, and identify the reported pH adjustment in the abiotic comparison.

## Scope And Provenance

Evidence-item support, experiment design and the measured endpoint in the existing graph.

Selection: Target selected by the integrated soil-material boundary audit, checked against the c384 baseline.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-schema | passed | True | habitatmech:GOLD.1d9982b7bf | Native check completed on the named file. |
| baseline-overlay | passed | True | habitatmech:GOLD.1d9982b7bf | Native check completed on the named file. |
| candidate | passed | True | habitatmech:GOLD.1d9982b7bf | Native check completed on the named file. |

## Scientific And Domain Assessments

### Measured endpoint and experimental source

evidence: supported. Targets: habitatmech:GOLD.1d9982b7bf.

The authors sampled the interface between acid peat soil and basalt outcrops and retained rock-contacting soil. B_32 occurs among the cultured isolates tested with milled basalt. These details support the provenance of the in vitro comparison.

### The basalt culture evidence lacks its specific assay design

evidence: concern. Targets: habitatmech:GOLD.1d9982b7bf.

Olsson-Francis et al. connect the rock-contacting soil to the isolate used in a batch culture and measure dissolved silicon from milled basalt. Classify both the isolate-experiment link and its measured response as IN_VITRO, and identify the reported pH adjustment in the abiotic comparison.

## Findings

### F1: The basalt culture evidence lacks its specific assay design

minor / open / confirmed; issue key: soil-bedrock-isolate-basalt-assay-evidence-design.

Olsson-Francis et al. connect the rock-contacting soil to the isolate used in a batch culture and measure dissolved silicon from milled basalt. Classify both the isolate-experiment link and its measured response as IN_VITRO, and identify the reported pH adjustment in the abiotic comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Olsson-Francis et al. connect the rock-contacting soil to the isolate used in a batch culture and measure dissolved silicon from milled basalt. Classify both the isolate-experiment link and its measured response as IN_VITRO, and identify the reported pH adjustment in the abiotic comparison.

- Apply the reviewed evidence qualification, preserving the identifiers and measured endpoints.
- Run and inspect a forced native canary, then validate the overlay, generated record and appended history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil_bedrock_interface.yaml; soilbedrock_olsson2015_isolate_basalt_assay | supports | The committed overlay uses OTHER for both the source experiment and the silicon-release response. Its note recognizes a laboratory intervention and the node description states that the abiotic preparation may differ in buffer. |
| E2 | https://doi.org/10.4236/aim.2015.513089; Olsson-Francis et al., sections 2.1, 2.4 and 2.5, Tables 1 and 2 | supports | The authors sampled the interface between acid peat soil and basalt outcrops and retained rock-contacting soil. B_32 occurs among the cultured isolates tested with milled basalt. These details support the provenance of the in vitro comparison. |
| E3 | https://doi.org/10.4236/aim.2015.513089; Sections 2.5 and 2.8, Results 3.5 and Table 3 (printed p. 851), Si column | supports | Table 3 reports 2.10 ± 0.23 for B_32 and 1.05 ± 0.06 for the abiotic control in units of 10⁻¹² mol m⁻² s⁻¹. The double asterisk denotes p &lt; 0.01. The authors describe pH adjustment with HCl for the abiotic preparation; they do not explicitly report matched additions of the isolate carrier. |
| E4 | reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml; Earlier assessment of this habitat | context_only | Existing finding heads retain their status. F1 gold-1d9982b7bf-unrelated-interface-citations (resolved). |
| E5 | reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml; Earlier assessment of this habitat | context_only | Prior review of the measured experiment and its stated limits. |
| E6 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; Earlier assessment of this habitat | context_only | Existing finding heads retain their status. F24 gold-1d9982b7bf-isolate-assay-unrepresented (resolved). |
| E7 | reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml; Earlier assessment of this habitat | context_only | Existing finding heads retain their status. F1 nine-soil-assay-endpoints-outside-cellular-state-quality (resolved). |

## Limits And Additional Notes

- The culture comparison supports a preparation-level effect. Matching buffer additions, the initial fitting interval and the uncertainty measure for the table are unspecified. The result cannot isolate a pH mechanism or establish a field weathering rate.
- The scope covers this graph and the cited sources. Other current finding families retain their existing heads.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T113647Z-basalt-interface-silicon-assay
kind: record
repository: CultureBotAI/HabitatMech
title: In vitro silicon release from basalt with a soil-interface isolate
started_at: '2026-12-15T11:30:01.753332Z'
finished_at: '2026-12-15T11:36:47.713690Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator independently read the primary study and checked
    the maintained graph while preparing its correction.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_bedrock_interface.yaml
    sha256: 0861263474d0ae4e70f487c6fcf557320ccfd502c3c6c497ac243ab8a8b22772
    role: context
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: 1fa445f882061df806bff4ddf1f97c910f16fa7f17ecbf7e4bbe921dab181a67
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
    role: context
  - path: reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml
    sha256: fa00e94589523ac0cf971545545c6a26983f7a961ee049a7ff433c451a77a99b
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  label: soil-bedrock interface
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal-graph overlay
summary: Olsson-Francis et al. connect the rock-contacting soil to the isolate used
  in a batch culture and measure dissolved silicon from milled basalt. Classify both
  the isolate-experiment link and its measured response as IN_VITRO, and identify
  the reported pH adjustment in the abiotic comparison.
scope:
  description: Evidence-item support, experiment design and the measured endpoint
    in the existing graph.
  selection: Target selected by the integrated soil-material boundary audit, checked
    against the c384 baseline.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
checks:
- check_id: C1
  name: baseline-schema
  command: just validate data/habitats/terrestrial/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Native check completed on the named file.
- check_id: C2
  name: baseline-overlay
  command: just validate-causal curation/causal_graphs/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Native check completed on the named file.
- check_id: C3
  name: candidate
  command: just validate-causal .temp/mineral/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Native check completed on the named file.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil_bedrock_interface.yaml
  locator: soilbedrock_olsson2015_isolate_basalt_assay
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: supports
  snapshot_sha256: 0861263474d0ae4e70f487c6fcf557320ccfd502c3c6c497ac243ab8a8b22772
  summary: The committed overlay uses OTHER for both the source experiment and the
    silicon-release response. Its note recognizes a laboratory intervention and the
    node description states that the abiotic preparation may differ in buffer.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Olsson-Francis et al., sections 2.1, 2.4 and 2.5, Tables 1 and 2
  summary: The authors sampled the interface between acid peat soil and basalt outcrops
    and retained rock-contacting soil. B_32 occurs among the cultured isolates tested
    with milled basalt. These details support the provenance of the in vitro comparison.
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: supports
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Sections 2.5 and 2.8, Results 3.5 and Table 3 (printed p. 851), Si column
  summary: Table 3 reports 2.10 ± 0.23 for B_32 and 1.05 ± 0.06 for the abiotic control
    in units of 10⁻¹² mol m⁻² s⁻¹. The double asterisk denotes p < 0.01. The authors
    describe pH adjustment with HCl for the abiotic preparation; they do not explicitly
    report matched additions of the isolate carrier.
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: supports
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
  locator: Earlier assessment of this habitat
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: context_only
  snapshot_sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
  summary: Existing finding heads retain their status. F1 gold-1d9982b7bf-unrelated-interface-citations
    (resolved).
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml
  locator: Earlier assessment of this habitat
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: context_only
  snapshot_sha256: fa00e94589523ac0cf971545545c6a26983f7a961ee049a7ff433c451a77a99b
  summary: Prior review of the measured experiment and its stated limits.
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: Earlier assessment of this habitat
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: context_only
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
  summary: Existing finding heads retain their status. F24 gold-1d9982b7bf-isolate-assay-unrepresented
    (resolved).
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
  locator: Earlier assessment of this habitat
  accessed_at: '2026-12-15T11:36:14.656782Z'
  support: context_only
  snapshot_sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
  summary: Existing finding heads retain their status. F1 nine-soil-assay-endpoints-outside-cellular-state-quality
    (resolved).
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured endpoint and experimental source
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The authors sampled the interface between acid peat soil and basalt outcrops
    and retained rock-contacting soil. B_32 occurs among the cultured isolates tested
    with milled basalt. These details support the provenance of the in vitro comparison.
- assessment_id: A2
  area: evidence
  topic: The basalt culture evidence lacks its specific assay design
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Olsson-Francis et al. connect the rock-contacting soil to the isolate used
    in a batch culture and measure dissolved silicon from milled basalt. Classify
    both the isolate-experiment link and its measured response as IN_VITRO, and identify
    the reported pH adjustment in the abiotic comparison.
findings:
- finding_id: F1
  issue_key: soil-bedrock-isolate-basalt-assay-evidence-design
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The basalt culture evidence lacks its specific assay design
  description: Olsson-Francis et al. connect the rock-contacting soil to the isolate
    used in a batch culture and measure dissolved silicon from milled basalt. Classify
    both the isolate-experiment link and its measured response as IN_VITRO, and identify
    the reported pH adjustment in the abiotic comparison.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  field_paths:
  - causal_graphs.edges.evidence.evidence_source
  - causal_graphs.edges.evidence.notes
  - causal_graphs.nodes.description
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal-graph overlay
actions:
- action_id: ACT1
  description: Olsson-Francis et al. connect the rock-contacting soil to the isolate
    used in a batch culture and measure dissolved silicon from milled basalt. Classify
    both the isolate-experiment link and its measured response as IN_VITRO, and identify
    the reported pH adjustment in the abiotic comparison.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal-graph overlay
  acceptance_checks:
  - Apply the reviewed evidence qualification, preserving the identifiers and measured
    endpoints.
  - Run and inspect a forced native canary, then validate the overlay, generated record
    and appended history.
limitations:
- The culture comparison supports a preparation-level effect. Matching buffer additions,
  the initial fitting interval and the uncertainty measure for the table are unspecified.
  The result cannot isolate a pH mechanism or establish a field weathering rate.
- The scope covers this graph and the cited sources. Other current finding families
  retain their existing heads.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T224723Z-soil-bedrock-interface-applied-citations
  relationship: Earlier source interpretation or exact finding lineage for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T053417Z-soilbedrock-isolate-silicon-release
  relationship: Earlier source interpretation or exact finding lineage for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Earlier source interpretation or exact finding lineage for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T011145Z-fifty-three-owners-corrected-applied-followup
  relationship: Earlier source interpretation or exact finding lineage for this owner.
```
