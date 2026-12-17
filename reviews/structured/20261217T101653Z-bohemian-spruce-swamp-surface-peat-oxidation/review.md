# Methane oxidation potential and methanotrophs in surface peat from a Czech spruce swamp

- Review: 20261217T101653Z-bohemian-spruce-swamp-surface-peat-oxidation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:14:38.831714Z
- Finished UTC: 2026-12-17T10:16:53.414249Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Upper peat from a spruce swamp consumed 48% of the supplied methane in five days under aerobic conditions. Ammonium addition did not yield a statistically detectable change in consumption. The separate community profile detected Methylocystis-like and Methylocella-like sequences.

## Scope And Provenance

Aerobic methane oxidation potential and community composition in upper spruce swamp peat.

Selection: The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce. The open fen was a separate site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b6d7c30aa2ec16a3bf0749032528878c1afbafd8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35031d7053 | data/habitats/terrestrial/forest.yaml | generated | forested peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |

## Scientific And Domain Assessments

### Methane oxidation and methanotrophs in upper spruce swamp peat

evidence: supported. Targets: habitatmech:GOLD.35031d7053.

The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce. The open fen was a separate site. Aerobically incubated swamp peat without added ammonium consumed 48% of the supplied methane in five days. This laboratory comparison used peat from three independent swamp cores. Upper swamp peat had rate constants of −0.10 ± 0.04 and −0.17 ± 0.07 per day without and with ammonium, respectively. The treatment difference was not statistically significant. In upper swamp peat, 2.6% of the prokaryotic community was assigned to methanotrophs. Methylocystis-like and Methylocella-like sequences comprised 1.70% and 0.79% of the prokaryotic community, respectively.

## Findings

### F1: Surface peat from the Czech spruce swamp consumed methane under aerobic conditions

minor / open / confirmed; issue key: bohemian-spruce-swamp-surface-peat-oxidation.

The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce. The open fen was a separate site. Aerobically incubated swamp peat without added ammonium consumed 48% of the supplied methane in five days. This laboratory comparison used peat from three independent swamp cores. Upper swamp peat had rate constants of −0.10 ± 0.04 and −0.17 ± 0.07 per day without and with ammonium, respectively. The treatment difference was not statistically significant. In upper swamp peat, 2.6% of the prokaryotic community was assigned to methanotrophs. Methylocystis-like and Methylocella-like sequences comprised 1.70% and 0.79% of the prokaryotic community, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Add the oxidation potential, its ammonium comparison and the separately measured methanotroph composition.

- Check depth, habitat, replication and experimental conditions.
- Check five-day loss, rate-constant signs, treatment test and sequence denominator against Figure 1 and its text.
- Verify existing graphs and regenerate the record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest.yaml; Native identity and source attestation | supports | The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce. The open fen was a separate site. |
| E2 | https://doi.org/10.1093/femsec/fiae153; Sampling sites and Table 1, upper spruce swamp peat | supports | The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce. The open fen was a separate site. |
| E3 | https://doi.org/10.1093/femsec/fiae153; Figure 1A and results, swamp methane-only treatment | supports | Aerobically incubated swamp peat without added ammonium consumed 48% of the supplied methane in five days. This laboratory comparison used peat from three independent swamp cores. |
| E4 | https://doi.org/10.1093/femsec/fiae153; Figure 1A and results, swamp ammonium comparison | supports | Upper swamp peat had rate constants of −0.10 ± 0.04 and −0.17 ± 0.07 per day without and with ammonium, respectively. The treatment difference was not statistically significant. |
| E5 | https://doi.org/10.1093/femsec/fiae153; Figure 1B and results for the methanotroph community in upper peat | supports | In upper swamp peat, 2.6% of the prokaryotic community was assigned to methanotrophs. Methylocystis-like and Methylocella-like sequences comprised 1.70% and 0.79% of the prokaryotic community, respectively. |

## Limits And Additional Notes

- Methane consumption under aerobic incubation estimates oxidation potential. It does not measure the in situ flux.
- Amplicon profiles cannot partition the measured oxidation rate between the detected taxa.
- The ammonium comparison did not resolve a statistically significant difference under these conditions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T101653Z-bohemian-spruce-swamp-surface-peat-oxidation
kind: record
repository: CultureBotAI/HabitatMech
title: Methane oxidation potential and methanotrophs in surface peat from a Czech
  spruce swamp
started_at: '2026-12-17T10:14:38.831714Z'
finished_at: '2026-12-17T10:16:53.414249Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary study and separated upper swamp peat from open
    fen and deeper anoxic treatments. Checked the sequence-abundance denominator and
    the ammonium contrast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Upper peat from a spruce swamp consumed 48% of the supplied methane in five
  days under aerobic conditions. Ammonium addition did not yield a statistically detectable
  change in consumption. The separate community profile detected Methylocystis-like
  and Methylocella-like sequences.
source:
  git_revision: b6d7c30aa2ec16a3bf0749032528878c1afbafd8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest.yaml
    sha256: fc681c7665074071bee3c0d73e314bdf9c8eeeb4866543adb134d750fb6a1118
    role: target
  - path: reviews/structured/20261216T023402Z-finnish-forested-peat-restoration/review.yaml
    sha256: 5827ebe0de8397a51b1a21abd391503e8c6ae52b206d5d5233004a057cd5dd5f
    role: context
targets:
- target_id: habitatmech:GOLD.35031d7053
  label: forested peat soil
  path: data/habitats/terrestrial/forest.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
scope:
  description: Aerobic methane oxidation potential and community composition in upper
    spruce swamp peat.
  selection: The authors sampled upper peat (0–10 cm) in a spruce swamp forest in
    the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway
    spruce. The open fen was a separate site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35031d7053
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest.yaml
  locator: Native identity and source attestation
  summary: The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the
    Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce.
    The open fen was a separate site.
  snapshot_sha256: fc681c7665074071bee3c0d73e314bdf9c8eeeb4866543adb134d750fb6a1118
  accessed_at: '2026-12-17T10:16:53.414249Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Sampling sites and Table 1, upper spruce swamp peat
  summary: The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the
    Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce.
    The open fen was a separate site.
  snapshot_sha256: dc70f746a3735992f4e2568e0efdf79e1d6d118a847e24ae6513f26fa790022a
  accessed_at: '2026-12-17T10:16:53.414249Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Figure 1A and results, swamp methane-only treatment
  summary: Aerobically incubated swamp peat without added ammonium consumed 48% of
    the supplied methane in five days. This laboratory comparison used peat from three
    independent swamp cores.
  snapshot_sha256: dc70f746a3735992f4e2568e0efdf79e1d6d118a847e24ae6513f26fa790022a
  accessed_at: '2026-12-17T10:16:53.414249Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Figure 1A and results, swamp ammonium comparison
  summary: Upper swamp peat had rate constants of −0.10 ± 0.04 and −0.17 ± 0.07 per
    day without and with ammonium, respectively. The treatment difference was not
    statistically significant.
  snapshot_sha256: dc70f746a3735992f4e2568e0efdf79e1d6d118a847e24ae6513f26fa790022a
  accessed_at: '2026-12-17T10:16:53.414249Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Figure 1B and results for the methanotroph community in upper peat
  summary: In upper swamp peat, 2.6% of the prokaryotic community was assigned to
    methanotrophs. Methylocystis-like and Methylocella-like sequences comprised 1.70%
    and 0.79% of the prokaryotic community, respectively.
  snapshot_sha256: dc70f746a3735992f4e2568e0efdf79e1d6d118a847e24ae6513f26fa790022a
  accessed_at: '2026-12-17T10:16:53.414249Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/bohemian-spruce-swamp-surface-peat-oxidation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/bohemian-spruce-swamp-surface-peat-oxidation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/bohemian-spruce-swamp-surface-peat-oxidation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane oxidation and methanotrophs in upper spruce swamp peat
  outcome: supported
  summary: The authors sampled upper peat (0–10 cm) in a spruce swamp forest in the
    Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway spruce.
    The open fen was a separate site. Aerobically incubated swamp peat without added
    ammonium consumed 48% of the supplied methane in five days. This laboratory comparison
    used peat from three independent swamp cores. Upper swamp peat had rate constants
    of −0.10 ± 0.04 and −0.17 ± 0.07 per day without and with ammonium, respectively.
    The treatment difference was not statistically significant. In upper swamp peat,
    2.6% of the prokaryotic community was assigned to methanotrophs. Methylocystis-like
    and Methylocella-like sequences comprised 1.70% and 0.79% of the prokaryotic community,
    respectively.
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bohemian-spruce-swamp-surface-peat-oxidation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Surface peat from the Czech spruce swamp consumed methane under aerobic conditions
  description: The authors sampled upper peat (0–10 cm) in a spruce swamp forest in
    the Czech Bohemian Forest. Its vegetation included Sphagnum and scattered Norway
    spruce. The open fen was a separate site. Aerobically incubated swamp peat without
    added ammonium consumed 48% of the supplied methane in five days. This laboratory
    comparison used peat from three independent swamp cores. Upper swamp peat had
    rate constants of −0.10 ± 0.04 and −0.17 ± 0.07 per day without and with ammonium,
    respectively. The treatment difference was not statistically significant. In upper
    swamp peat, 2.6% of the prokaryotic community was assigned to methanotrophs. Methylocystis-like
    and Methylocella-like sequences comprised 1.70% and 0.79% of the prokaryotic community,
    respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the oxidation potential, its ammonium comparison and the separately
    measured methanotroph composition.
  finding_ids:
  - F1
  acceptance_checks:
  - Check depth, habitat, replication and experimental conditions.
  - Check five-day loss, rate-constant signs, treatment test and sequence denominator
    against Figure 1 and its text.
  - Verify existing graphs and regenerate the record.
  target_ids:
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
limitations:
- Methane consumption under aerobic incubation estimates oxidation potential. It does
  not measure the in situ flux.
- Amplicon profiles cannot partition the measured oxidation rate between the detected
  taxa.
- The ammonium comparison did not resolve a statistically significant difference under
  these conditions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T023402Z-finnish-forested-peat-restoration
  relationship: Earlier studies describe deeper anoxic peat and Finnish field restoration.
    This comparison concerns upper spruce swamp peat in an aerobic incubation.
```
