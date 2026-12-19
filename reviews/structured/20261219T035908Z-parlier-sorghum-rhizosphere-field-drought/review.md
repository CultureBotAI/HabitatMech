# Drought, bacterial diversity and community transcription in the field sorghum rhizosphere

- Review: 20261219T035908Z-parlier-sorghum-rhizosphere-field-drought
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:58:06.838797Z
- Finished UTC: 2026-12-19T03:59:08.830310Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bacterial diversity in the sorghum rhizosphere decreased during drought. At peak preflowering drought the rhizosphere had more genes with elevated relative transcript abundance than the surrounding soil.

## Scope And Provenance

Rhizosphere samples from two sorghum cultivars in the Kearney field trial at Parlier, California.

Selection: The GOLD and PREGO record denotes the soil influenced by roots. The Parlier field trial collected separate rhizosphere, surrounding soil and root-endosphere fractions. The existing root-endosphere record uses different measurements from this trial.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a96519cffbcb32ae968168e68bbc2a13c0260a6c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005801 | data/habitats/host_associated/rhizosphere.yaml | generated | rhizosphere |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005801 | The native validation passed. |
| overlay | passed | True | ENVO:00005801 | The native validation passed. |
| strict | passed | True | ENVO:00005801 | The native validation passed. |

## Scientific And Domain Assessments

### Drought, bacterial diversity and community transcription in the field sorghum rhizosphere

evidence: supported. Targets: ENVO:00005801.

Xu and colleagues sampled the rhizosphere separately from root interiors and surrounding soil in Parlier, California. They followed two cultivars weekly across 17 sampling dates, with regularly irrigated controls and preflowering or postflowering water withholding. In Figure 1B rhizosphere Shannon diversity was lower during preflowering drought than in the irrigated controls. It also fell after postflowering water withholding. The panel shows means with standard-deviation bands. These time courses do not establish separate significant differences on every date. At peak drought, 13,300 genes showed enrichment in the rhizosphere transcript comparison, versus 4,685 genes in surrounding soil. These counts correspond to 61% and 12% of all differentially expressed genes in the respective compartments. A total of 1,457 genes showed drought enrichment in both the rhizosphere and surrounding soil. This overlap measures the response in community RNA. It does not establish ecological exclusivity for the other genes.

## Findings

### F1: The rhizosphere record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: parlier-sorghum-rhizosphere-field-drought.

Xu and colleagues sampled the rhizosphere separately from root interiors and surrounding soil in Parlier, California. They followed two cultivars weekly across 17 sampling dates, with regularly irrigated controls and preflowering or postflowering water withholding. In Figure 1B rhizosphere Shannon diversity was lower during preflowering drought than in the irrigated controls. It also fell after postflowering water withholding. The panel shows means with standard-deviation bands. These time courses do not establish separate significant differences on every date. At peak drought, 13,300 genes showed enrichment in the rhizosphere transcript comparison, versus 4,685 genes in surrounding soil. These counts correspond to 61% and 12% of all differentially expressed genes in the respective compartments. A total of 1,457 genes showed drought enrichment in both the rhizosphere and surrounding soil. This overlap measures the response in community RNA. It does not establish ecological exclusivity for the other genes.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Xu et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizosphere.yaml; Native identity and source attestation | supports | The GOLD and PREGO record denotes the soil influenced by roots. The Parlier field trial collected separate rhizosphere, surrounding soil and root-endosphere fractions. The existing root-endosphere record uses different measurements from this trial. |
| E2 | https://doi.org/10.1073/pnas.1717308115; Field design and Materials and Methods. | supports | Xu and colleagues sampled the rhizosphere separately from root interiors and surrounding soil in Parlier, California. They followed two cultivars weekly across 17 sampling dates, with regularly irrigated controls and preflowering or postflowering water withholding. |
| E3 | https://doi.org/10.1073/pnas.1717308115; Figure 1B and Results on preflowering and postflowering drought. | supports | In Figure 1B rhizosphere Shannon diversity was lower during preflowering drought than in the irrigated controls. It also fell after postflowering water withholding. The panel shows means with standard-deviation bands. These time courses do not establish separate significant differences on every date. |
| E4 | https://doi.org/10.1073/pnas.1717308115; Results on rhizosphere transcription at peak preflowering drought, TP8. | supports | At peak drought, 13,300 genes showed enrichment in the rhizosphere transcript comparison, versus 4,685 genes in surrounding soil. These counts correspond to 61% and 12% of all differentially expressed genes in the respective compartments. |
| E5 | https://doi.org/10.1073/pnas.1717308115; Results on rhizosphere transcription, overlap of enriched genes. | supports | A total of 1,457 genes showed drought enrichment in both the rhizosphere and surrounding soil. This overlap measures the response in community RNA. It does not establish ecological exclusivity for the other genes. |

## Limits And Additional Notes

- The field comparison covers two cultivars at one site. The authors combined cultivars in the transcript analysis.
- A count of differentially expressed genes does not directly measure metabolic flux, cell abundance or per-cell transcription.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T035908Z-parlier-sorghum-rhizosphere-field-drought
kind: record
repository: CultureBotAI/HabitatMech
title: Drought, bacterial diversity and community transcription in the field sorghum
  rhizosphere
started_at: '2026-12-19T03:58:06.838797Z'
finished_at: '2026-12-19T03:59:08.830310Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Read the rhizosphere-specific
    Figure 1B and checked the Results against all three compartment-specific transcript
    counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bacterial diversity in the sorghum rhizosphere decreased during drought.
  At peak preflowering drought the rhizosphere had more genes with elevated relative
  transcript abundance than the surrounding soil.
source:
  git_revision: a96519cffbcb32ae968168e68bbc2a13c0260a6c
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizosphere.yaml
    sha256: 065d9714abf2fb7b4bce5d59d7849b7c174d9c5185f547b549db946a24c1b1eb
    role: target
  - path: reviews/structured/20261216T152756Z-lupin-rhizosphere-water/review.yaml
    sha256: 2d4c788cff3d1d09a1b19d77406a499f29637e9cd11752c26c89895cca3b23b0
    role: context
targets:
- target_id: ENVO:00005801
  label: rhizosphere
  path: data/habitats/host_associated/rhizosphere.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizosphere.yaml
    role: Authoritative study graph
scope:
  description: Rhizosphere samples from two sorghum cultivars in the Kearney field
    trial at Parlier, California.
  selection: The GOLD and PREGO record denotes the soil influenced by roots. The Parlier
    field trial collected separate rhizosphere, surrounding soil and root-endosphere
    fractions. The existing root-endosphere record uses different measurements from
    this trial.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizosphere.yaml
  locator: Native identity and source attestation
  summary: The GOLD and PREGO record denotes the soil influenced by roots. The Parlier
    field trial collected separate rhizosphere, surrounding soil and root-endosphere
    fractions. The existing root-endosphere record uses different measurements from
    this trial.
  snapshot_sha256: 065d9714abf2fb7b4bce5d59d7849b7c174d9c5185f547b549db946a24c1b1eb
  accessed_at: '2026-12-19T03:59:08.830310Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Field design and Materials and Methods.
  summary: Xu and colleagues sampled the rhizosphere separately from root interiors
    and surrounding soil in Parlier, California. They followed two cultivars weekly
    across 17 sampling dates, with regularly irrigated controls and preflowering or
    postflowering water withholding.
  snapshot_sha256: 2b91834a14c6561325c1a40e5a8f93593ac39e2f3c2884c8524b418383707030
  accessed_at: '2026-12-19T03:59:08.830310Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Figure 1B and Results on preflowering and postflowering drought.
  summary: In Figure 1B rhizosphere Shannon diversity was lower during preflowering
    drought than in the irrigated controls. It also fell after postflowering water
    withholding. The panel shows means with standard-deviation bands. These time courses
    do not establish separate significant differences on every date.
  snapshot_sha256: 2b91834a14c6561325c1a40e5a8f93593ac39e2f3c2884c8524b418383707030
  accessed_at: '2026-12-19T03:59:08.830310Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Results on rhizosphere transcription at peak preflowering drought, TP8.
  summary: At peak drought, 13,300 genes showed enrichment in the rhizosphere transcript
    comparison, versus 4,685 genes in surrounding soil. These counts correspond to
    61% and 12% of all differentially expressed genes in the respective compartments.
  snapshot_sha256: 2b91834a14c6561325c1a40e5a8f93593ac39e2f3c2884c8524b418383707030
  accessed_at: '2026-12-19T03:59:08.830310Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1717308115
  locator: Results on rhizosphere transcription, overlap of enriched genes.
  summary: A total of 1,457 genes showed drought enrichment in both the rhizosphere
    and surrounding soil. This overlap measures the response in community RNA. It
    does not establish ecological exclusivity for the other genes.
  snapshot_sha256: 2b91834a14c6561325c1a40e5a8f93593ac39e2f3c2884c8524b418383707030
  accessed_at: '2026-12-19T03:59:08.830310Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizosphere.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/parlier-sorghum-rhizosphere-field-drought/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/parlier-sorghum-rhizosphere-field-drought/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/parlier-sorghum-rhizosphere-field-drought/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Drought, bacterial diversity and community transcription in the field sorghum
    rhizosphere
  outcome: supported
  summary: Xu and colleagues sampled the rhizosphere separately from root interiors
    and surrounding soil in Parlier, California. They followed two cultivars weekly
    across 17 sampling dates, with regularly irrigated controls and preflowering or
    postflowering water withholding. In Figure 1B rhizosphere Shannon diversity was
    lower during preflowering drought than in the irrigated controls. It also fell
    after postflowering water withholding. The panel shows means with standard-deviation
    bands. These time courses do not establish separate significant differences on
    every date. At peak drought, 13,300 genes showed enrichment in the rhizosphere
    transcript comparison, versus 4,685 genes in surrounding soil. These counts correspond
    to 61% and 12% of all differentially expressed genes in the respective compartments.
    A total of 1,457 genes showed drought enrichment in both the rhizosphere and surrounding
    soil. This overlap measures the response in community RNA. It does not establish
    ecological exclusivity for the other genes.
  target_ids:
  - ENVO:00005801
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: parlier-sorghum-rhizosphere-field-drought
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The rhizosphere record lacks a microbial measurement from this field comparison
  description: Xu and colleagues sampled the rhizosphere separately from root interiors
    and surrounding soil in Parlier, California. They followed two cultivars weekly
    across 17 sampling dates, with regularly irrigated controls and preflowering or
    postflowering water withholding. In Figure 1B rhizosphere Shannon diversity was
    lower during preflowering drought than in the irrigated controls. It also fell
    after postflowering water withholding. The panel shows means with standard-deviation
    bands. These time courses do not establish separate significant differences on
    every date. At peak drought, 13,300 genes showed enrichment in the rhizosphere
    transcript comparison, versus 4,685 genes in surrounding soil. These counts correspond
    to 61% and 12% of all differentially expressed genes in the respective compartments.
    A total of 1,457 genes showed drought enrichment in both the rhizosphere and surrounding
    soil. This overlap measures the response in community RNA. It does not establish
    ecological exclusivity for the other genes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizosphere.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Xu et al. and preserve its sample-level
    limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - ENVO:00005801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizosphere.yaml
    role: Authoritative study graph
limitations:
- The field comparison covers two cultivars at one site. The authors combined cultivars
  in the transcript analysis.
- A count of differentially expressed genes does not directly measure metabolic flux,
  cell abundance or per-cell transcription.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T152756Z-lupin-rhizosphere-water
  relationship: The earlier lupin study measured soil water. The sorghum trial adds
    rhizosphere microbial community measurements.
```
