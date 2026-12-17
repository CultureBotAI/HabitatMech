# Field soil responses to bark mulch and mowed sod in a Cayuga Lake apple orchard

- Review: 20261217T015501Z-cayuga-apple-orchard-groundcover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:52:04.127733Z
- Finished UTC: 2026-12-17T01:55:01.950473Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 2007, mean soil organic matter was 7.4% under the bark-mulch system and 3.0% under mowed sod. In the first treatment year, 1992, the corresponding means were 4.3% and 3.7% and shared a Tukey letter. In 2007, mean soil pH was 7.5 under the bark-mulch system and 6.8 under mowed sod. In 1992, the corresponding means were 6.7 and 7.1; the table assigns no significance letters to those pH values.

## Scope And Provenance

Atucha, Merwin and Brown studied Ovid silty clay loam in an apple orchard near Cayuga Lake, New York. Four groundcover systems were randomly assigned to 12 plots. Each system had three 9 × 25 m plots with treatments applied in 2-m-wide tree rows.

Selection: Both frozen GOLD attestations denote orchard soil. The Soil &gt; Orchard path was specifically reassigned from the orchard land-use feature to ENVO:00005772. This independent field example sampled orchard soil in place. It does not identify the historical GOLD samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 597c5c6de37a7be9048a1908a0145a5d9a071e97.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005772 | data/habitats/terrestrial/orchard_soil.yaml | generated | orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005772 | The native validation passed. |
| overlay | passed | True | ENVO:00005772 | The native validation passed. |
| strict | passed | True | ENVO:00005772 | The native validation passed. |

## Scientific And Domain Assessments

### Soil organic matter and pH under long-term orchard groundcover management

evidence: supported. Targets: ENVO:00005772.

The 2007 organic matter groups (a versus c) and pH groups (a versus b) differ at Tukey HSD P ≤ 0.05 within outcome and year. Three independently assigned plots contributed to each management mean. Repeated samples and individual trees do not enlarge the treatment replication. Partly decomposed bark formed an uneven layer at the soil interface and could enter the cores. The management comparison includes spot weed control in mulch plots and differences in ground vegetation. It does not isolate the contribution of a single input, measure carbon stocks or establish a microbial mechanism.

## Findings

### F1: The orchard soil record lacks measured topsoil responses to long-term bark-mulch and sod management

minor / open / confirmed; issue key: cayuga-apple-orchard-groundcover.

Existing graphs concern an inhibitor incubation of Hangzhou tea-orchard soil and winter flood irrigation of soil in California almond orchards. Atucha, Merwin and Brown studied Ovid silty clay loam in an apple orchard near Cayuga Lake, New York. Four groundcover systems were randomly assigned to 12 plots. Each system had three 9 × 25 m plots with treatments applied in 2-m-wide tree rows.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured 2007 surface soil organic matter and pH responses to the two Cayuga orchard groundcover systems.

- Preserve both earlier orchard-soil graphs and both exact GOLD attestations.
- Use the 0–20 cm soil measurements, within-year group comparisons and three independent plots per arm.
- Retain the co-intervention, uneven surface layer and first-year comparison limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Two GOLD orchard soil paths | supports | Both frozen GOLD attestations denote orchard soil. The Soil &gt; Orchard path was specifically reassigned from the orchard land-use feature to ENVO:00005772. This independent field example sampled orchard soil in place. It does not identify the historical GOLD samples. |
| E2 | reviews/structured/20261215T155944Z-field-study-treatment-node-types/review.yaml; Existing field treatment review | supports | Existing graphs concern an inhibitor incubation of Hangzhou tea-orchard soil and winter flood irrigation of soil in California almond orchards. |
| E3 | https://doi.org/10.21273/HORTSCI.46.8.1176; Materials and Methods, pp. 1176–1177 | supports | Atucha, Merwin and Brown studied Ovid silty clay loam in an apple orchard near Cayuga Lake, New York. Four groundcover systems were randomly assigned to 12 plots. Each system had three 9 × 25 m plots with treatments applied in 2-m-wide tree rows. The bark-mulch system received six applications of composted hardwood bark between 1992 and 2005 and spot weed control as needed from 1996. The sod system was mowed monthly during the growing season. The comparison estimates the effect of these management systems together. Midsummer soil samples came from 0–20 cm depth. Soil organic matter was measured by loss on ignition. Table 1 reports plot-group means and Tukey comparisons within each year. The number of core samples per plot was unspecified. |
| E4 | https://doi.org/10.21273/HORTSCI.46.8.1176; Table 1, pp. 1180–1182, soil results and discussion | supports | In 2007, mean soil organic matter was 7.4% under the bark-mulch system and 3.0% under mowed sod. In the first treatment year, 1992, the corresponding means were 4.3% and 3.7% and shared a Tukey letter. In 2007, mean soil pH was 7.5 under the bark-mulch system and 6.8 under mowed sod. In 1992, the corresponding means were 6.7 and 7.1; the table assigns no significance letters to those pH values. The 2007 organic matter groups (a versus c) and pH groups (a versus b) differ at Tukey HSD P ≤ 0.05 within outcome and year. Three independently assigned plots contributed to each management mean. Repeated samples and individual trees do not enlarge the treatment replication. |

## Limits And Additional Notes

- Partly decomposed bark formed an uneven layer at the soil interface and could enter the cores. The management comparison includes spot weed control in mulch plots and differences in ground vegetation. It does not isolate the contribution of a single input, measure carbon stocks or establish a microbial mechanism.
- Midsummer soil samples came from 0–20 cm depth. Soil organic matter was measured by loss on ignition. Table 1 reports plot-group means and Tukey comparisons within each year. The number of core samples per plot was unspecified.
- The 1992 samples were taken in the first treatment year and do not provide an untreated pretreatment baseline.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T015501Z-cayuga-apple-orchard-groundcover
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil responses to bark mulch and mowed sod in a Cayuga Lake apple orchard
started_at: '2026-12-17T01:52:04.127733Z'
finished_at: '2026-12-17T01:55:01.950473Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent reading of the published Methods and Table 1 confirmed
    the 1992 and 2007 group means and significance letters, 0–20 cm depth, three plots
    per arm, management-specific weed control and spatial variation in humified bark.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 2007, mean soil organic matter was 7.4% under the bark-mulch system and
  3.0% under mowed sod. In the first treatment year, 1992, the corresponding means
  were 4.3% and 3.7% and shared a Tukey letter. In 2007, mean soil pH was 7.5 under
  the bark-mulch system and 6.8 under mowed sod. In 1992, the corresponding means
  were 6.7 and 7.1; the table assigns no significance letters to those pH values.
source:
  git_revision: 597c5c6de37a7be9048a1908a0145a5d9a071e97
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard_soil.yaml
    sha256: 7d3b51685d71fae5299408fd4a297a851c12a76100c755999a46383a37b1f3e6
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T155944Z-field-study-treatment-node-types/review.yaml
    sha256: 33b35372d1908cb4c5e93dd0a264ce842bc8696c0e93cb76d253d51d53ebbc38
    role: context
targets:
- target_id: ENVO:00005772
  label: orchard soil
  path: data/habitats/terrestrial/orchard_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
scope:
  description: Atucha, Merwin and Brown studied Ovid silty clay loam in an apple orchard
    near Cayuga Lake, New York. Four groundcover systems were randomly assigned to
    12 plots. Each system had three 9 × 25 m plots with treatments applied in 2-m-wide
    tree rows.
  selection: Both frozen GOLD attestations denote orchard soil. The Soil > Orchard
    path was specifically reassigned from the orchard land-use feature to ENVO:00005772.
    This independent field example sampled orchard soil in place. It does not identify
    the historical GOLD samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005772
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Two GOLD orchard soil paths
  summary: Both frozen GOLD attestations denote orchard soil. The Soil > Orchard path
    was specifically reassigned from the orchard land-use feature to ENVO:00005772.
    This independent field example sampled orchard soil in place. It does not identify
    the historical GOLD samples.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T01:55:01.950473Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261215T155944Z-field-study-treatment-node-types/review.yaml
  locator: Existing field treatment review
  summary: Existing graphs concern an inhibitor incubation of Hangzhou tea-orchard
    soil and winter flood irrigation of soil in California almond orchards.
  snapshot_sha256: 33b35372d1908cb4c5e93dd0a264ce842bc8696c0e93cb76d253d51d53ebbc38
  accessed_at: '2026-12-17T01:55:01.950473Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.21273/HORTSCI.46.8.1176
  locator: Materials and Methods, pp. 1176–1177
  summary: Atucha, Merwin and Brown studied Ovid silty clay loam in an apple orchard
    near Cayuga Lake, New York. Four groundcover systems were randomly assigned to
    12 plots. Each system had three 9 × 25 m plots with treatments applied in 2-m-wide
    tree rows. The bark-mulch system received six applications of composted hardwood
    bark between 1992 and 2005 and spot weed control as needed from 1996. The sod
    system was mowed monthly during the growing season. The comparison estimates the
    effect of these management systems together. Midsummer soil samples came from
    0–20 cm depth. Soil organic matter was measured by loss on ignition. Table 1 reports
    plot-group means and Tukey comparisons within each year. The number of core samples
    per plot was unspecified.
  snapshot_sha256: 79d90a443fc7aa55c51abea3cf50bc1d41a31e5ba97eb86d4fb93fb632789ba3
  accessed_at: '2026-12-17T01:55:01.950473Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.21273/HORTSCI.46.8.1176
  locator: Table 1, pp. 1180–1182, soil results and discussion
  summary: In 2007, mean soil organic matter was 7.4% under the bark-mulch system
    and 3.0% under mowed sod. In the first treatment year, 1992, the corresponding
    means were 4.3% and 3.7% and shared a Tukey letter. In 2007, mean soil pH was
    7.5 under the bark-mulch system and 6.8 under mowed sod. In 1992, the corresponding
    means were 6.7 and 7.1; the table assigns no significance letters to those pH
    values. The 2007 organic matter groups (a versus c) and pH groups (a versus b)
    differ at Tukey HSD P ≤ 0.05 within outcome and year. Three independently assigned
    plots contributed to each management mean. Repeated samples and individual trees
    do not enlarge the treatment replication.
  snapshot_sha256: 79d90a443fc7aa55c51abea3cf50bc1d41a31e5ba97eb86d4fb93fb632789ba3
  accessed_at: '2026-12-17T01:55:01.950473Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/orchard_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/cayuga-apple-orchard-groundcover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/cayuga-apple-orchard-groundcover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/cayuga-apple-orchard-groundcover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil organic matter and pH under long-term orchard groundcover management
  outcome: supported
  summary: The 2007 organic matter groups (a versus c) and pH groups (a versus b)
    differ at Tukey HSD P ≤ 0.05 within outcome and year. Three independently assigned
    plots contributed to each management mean. Repeated samples and individual trees
    do not enlarge the treatment replication. Partly decomposed bark formed an uneven
    layer at the soil interface and could enter the cores. The management comparison
    includes spot weed control in mulch plots and differences in ground vegetation.
    It does not isolate the contribution of a single input, measure carbon stocks
    or establish a microbial mechanism.
  target_ids:
  - ENVO:00005772
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: cayuga-apple-orchard-groundcover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The orchard soil record lacks measured topsoil responses to long-term bark-mulch
    and sod management
  description: Existing graphs concern an inhibitor incubation of Hangzhou tea-orchard
    soil and winter flood irrigation of soil in California almond orchards. Atucha,
    Merwin and Brown studied Ovid silty clay loam in an apple orchard near Cayuga
    Lake, New York. Four groundcover systems were randomly assigned to 12 plots. Each
    system had three 9 × 25 m plots with treatments applied in 2-m-wide tree rows.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured 2007 surface soil organic matter and pH responses
    to the two Cayuga orchard groundcover systems.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier orchard-soil graphs and both exact GOLD attestations.
  - Use the 0–20 cm soil measurements, within-year group comparisons and three independent
    plots per arm.
  - Retain the co-intervention, uneven surface layer and first-year comparison limits.
  target_ids:
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
limitations:
- Partly decomposed bark formed an uneven layer at the soil interface and could enter
  the cores. The management comparison includes spot weed control in mulch plots and
  differences in ground vegetation. It does not isolate the contribution of a single
  input, measure carbon stocks or establish a microbial mechanism.
- Midsummer soil samples came from 0–20 cm depth. Soil organic matter was measured
  by loss on ignition. Table 1 reports plot-group means and Tukey comparisons within
  each year. The number of core samples per plot was unspecified.
- The 1992 samples were taken in the first treatment year and do not provide an untreated
  pretreatment baseline.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T155944Z-field-study-treatment-node-types
  relationship: follows_up
```
