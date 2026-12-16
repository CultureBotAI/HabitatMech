# Exchangeable calcium and magnesium in softwood soils after the Bear Brook watershed treatment

- Review: 20261216T060555Z-bear-brook-drainage-basin-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T06:04:24.884926Z
- Finished UTC: 2026-12-16T06:05:55.502697Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mean exchangeable calcium in softwood O-horizon soil was 3.4 cmol of charge/kg in treated West Bear and 5.8 cmol of charge/kg in reference East Bear. Mean exchangeable magnesium in softwood O-horizon soil was 1.3 cmol of charge/kg in West Bear and 2.9 cmol of charge/kg in East Bear.

## Scope And Provenance

Ammonium sulfate additions to the 10.3-ha West Bear watershed began in November 1989. The adjacent 11.0-ha East Bear watershed served as the untreated reference. In 1998, the authors excavated soil beneath softwoods dominated by red spruce.

Selection: The native GOLD drainage basin soil is soil within a catchment. O-horizon soil in the softwood stands of the adjacent West Bear and East Bear catchments in eastern Maine fits that definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f3498a50c0 | data/habitats/terrestrial/drainage_basin_soil.yaml | generated | drainage basin soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |

## Scientific And Domain Assessments

### Measured concentrations of exchangeable cations after a catchment-scale field treatment

evidence: supported. Targets: habitatmech:GOLD.f3498a50c0.

The stratified design distributed 40 full excavations and 40 shallow pits across two watersheds, two forest types and two soil series. Each watershed-by-forest-type combination had 20 soil pits, with both pit types contributing the O horizon. Table 2 flags both between-watershed contrasts within softwoods at the 0.05 significance level. Concentrations are per kilogram of oven-dry fine earth and refer to the ammonium-chloride-extractable pool. Each condition comprised one watershed. The pits describe spatial variation within the two watersheds. The 1998 survey supplies a post-treatment contrast without a matched pretreatment soil concentration for the sampled pits. Watershed stocks and stream exports use separate calculations.

## Findings

### F1: The existing soil assay omits a directly measured whole-catchment treatment comparison

minor / open / confirmed; issue key: bear-brook-drainage-basin-soil.

The native GOLD drainage basin soil is soil within a catchment. O-horizon soil in the softwood stands of the adjacent West Bear and East Bear catchments in eastern Maine fits that definition. The earlier Shatto Ditch graph measures stream-water addition to catchment soil aliquots in a denitrification assay. Its corrected core allocation and all historical findings are retained. The native Watershed soil record carries a different GOLD source path; overlap of the two source categories remains an independent issue. The Bear Brook measurements come from a separate field study.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Bear Brook 1998 softwood O-horizon calcium and magnesium comparisons after the West Bear watershed treatment.

- Verify treatment timing, reference watershed, O-horizon softwood columns, charge units and statistical footnotes against the original paper.
- Preserve the Shatto Ditch graph and every existing event and GOLD input. Verify a single changed record among 3,218, canary byte equality, closed schema, strict evidence and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/drainage_basin_soil.yaml; Native definition, GOLD source path and original Shatto Ditch assay | supports | The native GOLD drainage basin soil is soil within a catchment. O-horizon soil in the softwood stands of the adjacent West Bear and East Bear catchments in eastern Maine fits that definition. The earlier Shatto Ditch graph measures stream-water addition to catchment soil aliquots in a denitrification assay. Its corrected core allocation and all historical findings are retained. The native Watershed soil record carries a different GOLD source path; overlap of the two source categories remains an independent issue. The Bear Brook measurements come from a separate field study. |
| E2 | reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml; Roley soil core allocation correction | supports | The earlier Shatto Ditch graph measures stream-water addition to catchment soil aliquots in a denitrification assay. Its corrected core allocation and all historical findings are retained. The native Watershed soil record carries a different GOLD source path; overlap of the two source categories remains an independent issue. The Bear Brook measurements come from a separate field study. |
| E3 | DOI:10.2136/sssaj2003.1909; Fernandez et al. 2003, Soil Sampling and Laboratory Analysis, Table 2 O horizon, East Bear and West Bear softwoods | supports | Ammonium sulfate additions to the 10.3-ha West Bear watershed began in November 1989. The adjacent 11.0-ha East Bear watershed served as the untreated reference. In 1998, the authors excavated soil beneath softwoods dominated by red spruce. Mean exchangeable calcium in softwood O-horizon soil was 3.4 cmol of charge/kg in treated West Bear and 5.8 cmol of charge/kg in reference East Bear. Mean exchangeable magnesium in softwood O-horizon soil was 1.3 cmol of charge/kg in West Bear and 2.9 cmol of charge/kg in East Bear. Table 2 flags both between-watershed contrasts within softwoods at the 0.05 significance level. Concentrations are per kilogram of oven-dry fine earth and refer to the ammonium-chloride-extractable pool. |

## Limits And Additional Notes

- Each condition comprised one watershed. The pits describe spatial variation within the two watersheds. The 1998 survey supplies a post-treatment contrast without a matched pretreatment soil concentration for the sampled pits. Watershed stocks and stream exports use separate calculations.
- The earlier Shatto Ditch graph measures stream-water addition to catchment soil aliquots in a denitrification assay. Its corrected core allocation and all historical findings are retained. The native Watershed soil record carries a different GOLD source path; overlap of the two source categories remains an independent issue. The Bear Brook measurements come from a separate field study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T060555Z-bear-brook-drainage-basin-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Exchangeable calcium and magnesium in softwood soils after the Bear Brook watershed
  treatment
started_at: '2026-12-16T06:04:24.884926Z'
finished_at: '2026-12-16T06:05:55.502697Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary paper, sampling design and the
    original image of Table 2. A second reader independently verified the selected
    cells, units, statistical notation, sampling scale and the treatment dates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mean exchangeable calcium in softwood O-horizon soil was 3.4 cmol of charge/kg
  in treated West Bear and 5.8 cmol of charge/kg in reference East Bear. Mean exchangeable
  magnesium in softwood O-horizon soil was 1.3 cmol of charge/kg in West Bear and
  2.9 cmol of charge/kg in East Bear.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 5701fe1a012b31d44564828030ac7506867af164a35e260a67c9f4e3507ee7ef
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
    sha256: b0b2b6dd1e0ba41d46c8e67c2af0a6922524e0cdbf9690b0694fa31f390bf160
    role: context
  - path: reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml
    sha256: cd0b3ceb97b3c0ec4ad4359f079ecc79fe7ea167f5b1d120a115d50c07ed9d51
    role: context
targets:
- target_id: habitatmech:GOLD.f3498a50c0
  label: drainage basin soil
  path: data/habitats/terrestrial/drainage_basin_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
scope:
  description: Ammonium sulfate additions to the 10.3-ha West Bear watershed began
    in November 1989. The adjacent 11.0-ha East Bear watershed served as the untreated
    reference. In 1998, the authors excavated soil beneath softwoods dominated by
    red spruce.
  selection: The native GOLD drainage basin soil is soil within a catchment. O-horizon
    soil in the softwood stands of the adjacent West Bear and East Bear catchments
    in eastern Maine fits that definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f3498a50c0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/drainage_basin_soil.yaml
  locator: Native definition, GOLD source path and original Shatto Ditch assay
  summary: The native GOLD drainage basin soil is soil within a catchment. O-horizon
    soil in the softwood stands of the adjacent West Bear and East Bear catchments
    in eastern Maine fits that definition. The earlier Shatto Ditch graph measures
    stream-water addition to catchment soil aliquots in a denitrification assay. Its
    corrected core allocation and all historical findings are retained. The native
    Watershed soil record carries a different GOLD source path; overlap of the two
    source categories remains an independent issue. The Bear Brook measurements come
    from a separate field study.
  snapshot_sha256: 5701fe1a012b31d44564828030ac7506867af164a35e260a67c9f4e3507ee7ef
  accessed_at: '2026-12-16T06:05:55.502697Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml
  locator: Roley soil core allocation correction
  summary: The earlier Shatto Ditch graph measures stream-water addition to catchment
    soil aliquots in a denitrification assay. Its corrected core allocation and all
    historical findings are retained. The native Watershed soil record carries a different
    GOLD source path; overlap of the two source categories remains an independent
    issue. The Bear Brook measurements come from a separate field study.
  snapshot_sha256: cd0b3ceb97b3c0ec4ad4359f079ecc79fe7ea167f5b1d120a115d50c07ed9d51
  accessed_at: '2026-12-16T06:05:55.502697Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.2136/sssaj2003.1909
  locator: Fernandez et al. 2003, Soil Sampling and Laboratory Analysis, Table 2 O
    horizon, East Bear and West Bear softwoods
  summary: Ammonium sulfate additions to the 10.3-ha West Bear watershed began in
    November 1989. The adjacent 11.0-ha East Bear watershed served as the untreated
    reference. In 1998, the authors excavated soil beneath softwoods dominated by
    red spruce. Mean exchangeable calcium in softwood O-horizon soil was 3.4 cmol
    of charge/kg in treated West Bear and 5.8 cmol of charge/kg in reference East
    Bear. Mean exchangeable magnesium in softwood O-horizon soil was 1.3 cmol of charge/kg
    in West Bear and 2.9 cmol of charge/kg in East Bear. Table 2 flags both between-watershed
    contrasts within softwoods at the 0.05 significance level. Concentrations are
    per kilogram of oven-dry fine earth and refer to the ammonium-chloride-extractable
    pool.
  snapshot_sha256: 1cc9ab947b3fd7eeb19edea13e2e2692e825246282807cbf3973af070ad75893
  accessed_at: '2026-12-16T06:05:55.502697Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/drainage_basin_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/bear-brook-drainage-basin-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/bear-brook-drainage-basin-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/bear-brook-drainage-basin-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured concentrations of exchangeable cations after a catchment-scale field
    treatment
  outcome: supported
  summary: The stratified design distributed 40 full excavations and 40 shallow pits
    across two watersheds, two forest types and two soil series. Each watershed-by-forest-type
    combination had 20 soil pits, with both pit types contributing the O horizon.
    Table 2 flags both between-watershed contrasts within softwoods at the 0.05 significance
    level. Concentrations are per kilogram of oven-dry fine earth and refer to the
    ammonium-chloride-extractable pool. Each condition comprised one watershed. The
    pits describe spatial variation within the two watersheds. The 1998 survey supplies
    a post-treatment contrast without a matched pretreatment soil concentration for
    the sampled pits. Watershed stocks and stream exports use separate calculations.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: bear-brook-drainage-basin-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing soil assay omits a directly measured whole-catchment treatment
    comparison
  description: The native GOLD drainage basin soil is soil within a catchment. O-horizon
    soil in the softwood stands of the adjacent West Bear and East Bear catchments
    in eastern Maine fits that definition. The earlier Shatto Ditch graph measures
    stream-water addition to catchment soil aliquots in a denitrification assay. Its
    corrected core allocation and all historical findings are retained. The native
    Watershed soil record carries a different GOLD source path; overlap of the two
    source categories remains an independent issue. The Bear Brook measurements come
    from a separate field study.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Bear Brook 1998 softwood O-horizon calcium and magnesium comparisons
    after the West Bear watershed treatment.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify treatment timing, reference watershed, O-horizon softwood columns, charge
    units and statistical footnotes against the original paper.
  - Preserve the Shatto Ditch graph and every existing event and GOLD input. Verify
    a single changed record among 3,218, canary byte equality, closed schema, strict
    evidence and history.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
limitations:
- Each condition comprised one watershed. The pits describe spatial variation within
  the two watersheds. The 1998 survey supplies a post-treatment contrast without a
  matched pretreatment soil concentration for the sampled pits. Watershed stocks and
  stream exports use separate calculations.
- The earlier Shatto Ditch graph measures stream-water addition to catchment soil
  aliquots in a denitrification assay. Its corrected core allocation and all historical
  findings are retained. The native Watershed soil record carries a different GOLD
  source path; overlap of the two source categories remains an independent issue.
  The Bear Brook measurements come from a separate field study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T044041Z-roley-six-soil-core-precision-followup
  relationship: Independent study addition retaining the corrected Roley graph and
    all prior finding heads.
```
