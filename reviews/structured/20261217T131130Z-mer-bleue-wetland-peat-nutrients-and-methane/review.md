# Review potential methane production in nutrient-treated wetland peat at Mer Bleue

- Review: 20261217T131130Z-mer-bleue-wetland-peat-nutrients-and-methane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:04:52.214146Z
- Finished UTC: 2026-12-17T13:11:30.226962Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Mer Bleue, peat from plots receiving phosphorus and potassium since 2000 had higher methane-production potential in the 2016 assay than peat from the water-control plots. Adding the same nutrient elements during the assay gave a smaller difference that was statistically unresolved across the four field treatments.

## Scope And Provenance

Evaluate the matched long-term field comparison, its sampled depth and the independent laboratory amendment.

Selection: Frozen GOLD node 7675 places peat under terrestrial wetland soil. The investigators collected peat at the water table inside nutrient-treatment plots on Mer Bleue, a raised ombrotrophic bog in eastern Ontario, Canada. This is a comparison on the peat material from one wetland.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2d4494f634511556287b3ce382901ab56620ed5a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcbbbfaedc | data/habitats/terrestrial/peat.yaml | generated | wetland peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |

## Scientific And Domain Assessments

### Potential methane production in Mer Bleue wetland peat after long-term phosphorus and potassium addition

evidence: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

Experiment I began in 2000. At a single bog in Ontario, three 3 × 3 m plots received phosphorus and potassium together each year and three plots received matched water. In July 2016, the authors took one block of peat per plot at the local water table, which ranged from 20 to 60 cm below the peat surface across the sampled plots. They compared these field arms together with a high-nitrogen arm begun in 2005 and a combined-nutrient arm begun in 2001. The selected control and phosphorus–potassium arms share a start year. For each field plot they assayed parallel portions of the same peat with water or a phosphorus–potassium addition. The outcome was the rate of methane accumulation estimated from headspace measurements during 12 days in the laboratory and normalized by dry peat mass. Methods describe five portions per plot per laboratory condition and Figure 5a reports four to six analytical replicates per plotted mean. The authors averaged the analytical repeats before analysis. Three independently treated plots per field arm supplied the inferential units. Figure 5b gives approximate marginal means of 5.6 and 12.1 µg CH₄ per g dry peat per day for the control and phosphorus–potassium field plots, pooling both laboratory conditions. Error bars are SE. The Bonferroni-adjusted comparison gave P = 0.03. The four-level field-treatment term in the nested analysis gave F = 11.001, P = 0.003. This measured potential applies to recovered peat at the local water table and does not partition effects of individual nutrients, field vegetation or altered water-table depth. Across all four field arms, Figure 5c gives approximate marginal means of 6.1 and 8.4 µg CH₄ per g dry peat per day with water and with phosphorus–potassium added to the incubation, respectively, with SE bars. The laboratory-amendment term had P = 0.086 and the field-treatment by laboratory-amendment interaction P = 0.559. The nonsignificant laboratory effect differs from the long-term field treatment comparison. No organism-specific activity was quantified. The experiment does not attribute methane production to changes in the abundance of a particular microbial group. The seasonal chamber flux measured over intact bog surfaces in 2015 has a different year, compartment and normalization.

## Findings

### F1: Wetland peat soil lacks the Mer Bleue long-term nutrient comparison for methane-production potential

minor / open / confirmed; issue key: mer-bleue-wetland-peat-nutrients-and-methane.

At Mer Bleue, peat from plots receiving phosphorus and potassium since 2000 had higher methane-production potential in the 2016 assay than peat from the water-control plots. Adding the same nutrient elements during the assay gave a smaller difference that was statistically unresolved across the four field treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field-history comparison for laboratory methane production in wetland peat and the short-term amendment comparison.

- Preserve both earlier field and laboratory studies and history.
- Retain the matched C1 and PK field start year, three plots per arm and analytical replication.
- Distinguish production potential from whole-bog flux and the unconfirmed short-term amendment effect.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.bcbbbfaedc; Native wetland peat soil and frozen GOLD node 7675. | supports | Frozen GOLD node 7675 places peat under terrestrial wetland soil. The investigators collected peat at the water table inside nutrient-treatment plots on Mer Bleue, a raised ombrotrophic bog in eastern Ontario, Canada. This is a comparison on the peat material from one wetland. |
| E2 | https://doi.org/10.1038/s41598-018-22210-2; Original sampling design, Table 1, Study site and Methods. | supports | Experiment I began in 2000. At a single bog in Ontario, three 3 × 3 m plots received phosphorus and potassium together each year and three plots received matched water. In July 2016, the authors took one block of peat per plot at the local water table, which ranged from 20 to 60 cm below the peat surface across the sampled plots. They compared these field arms together with a high-nitrogen arm begun in 2005 and a combined-nutrient arm begun in 2001. The selected control and phosphorus–potassium arms share a start year. |
| E3 | https://doi.org/10.1038/s41598-018-22210-2; Original Figure 5, Table 4 and potential-rate Methods. | supports | For each field plot they assayed parallel portions of the same peat with water or a phosphorus–potassium addition. The outcome was the rate of methane accumulation estimated from headspace measurements during 12 days in the laboratory and normalized by dry peat mass. Methods describe five portions per plot per laboratory condition and Figure 5a reports four to six analytical replicates per plotted mean. The authors averaged the analytical repeats before analysis. Three independently treated plots per field arm supplied the inferential units. Figure 5b gives approximate marginal means of 5.6 and 12.1 µg CH₄ per g dry peat per day for the control and phosphorus–potassium field plots, pooling both laboratory conditions. Error bars are SE. The Bonferroni-adjusted comparison gave P = 0.03. The four-level field-treatment term in the nested analysis gave F = 11.001, P = 0.003. This measured potential applies to recovered peat at the local water table and does not partition effects of individual nutrients, field vegetation or altered water-table depth. Across all four field arms, Figure 5c gives approximate marginal means of 6.1 and 8.4 µg CH₄ per g dry peat per day with water and with phosphorus–potassium added to the incubation, respectively, with SE bars. The laboratory-amendment term had P = 0.086 and the field-treatment by laboratory-amendment interaction P = 0.559. The nonsignificant laboratory effect differs from the long-term field treatment comparison. |
| E4 | 20261216T015521Z-bellechasse-wetland-peat-drawdown; Bellechasse drawdown and earlier wetland peat record. | supports | Earlier graphs describe experimental temperature and oxygen effects on Alaskan peat gas production and peat-surface subsidence following water-table drawdown at Bellechasse. Mer Bleue supplies a distinct long-term nutrient comparison and its laboratory assay. |

## Limits And Additional Notes

- For each field plot they assayed parallel portions of the same peat with water or a phosphorus–potassium addition. The outcome was the rate of methane accumulation estimated from headspace measurements during 12 days in the laboratory and normalized by dry peat mass. Methods describe five portions per plot per laboratory condition and Figure 5a reports four to six analytical replicates per plotted mean. The authors averaged the analytical repeats before analysis. Three independently treated plots per field arm supplied the inferential units.
- No organism-specific activity was quantified. The experiment does not attribute methane production to changes in the abundance of a particular microbial group. The seasonal chamber flux measured over intact bog surfaces in 2015 has a different year, compartment and normalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T131130Z-mer-bleue-wetland-peat-nutrients-and-methane
kind: record
repository: CultureBotAI/HabitatMech
title: Review potential methane production in nutrient-treated wetland peat at Mer
  Bleue
started_at: '2026-12-17T13:04:52.214146Z'
finished_at: '2026-12-17T13:11:30.226962Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I inspected the primary Table 1, Figure 5b/c, Table 4 and Methods.
    A second reader independently read the plotted group means, number of field plots
    and treatment-specific tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Mer Bleue, peat from plots receiving phosphorus and potassium since 2000
  had higher methane-production potential in the 2016 assay than peat from the water-control
  plots. Adding the same nutrient elements during the assay gave a smaller difference
  that was statistically unresolved across the four field treatments.
source:
  git_revision: 2d4494f634511556287b3ce382901ab56620ed5a
  state: git_commit
  inputs:
  - path: curation/causal_graphs/peat.yaml
    sha256: db013001cfe726e1c499d0fae74f4f81af120dc5bcef1e8eea7fc9e179f27964
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/peat.yaml
    sha256: 5f139ae3edeb4be881ea1c992d2ccea0b722298d103a0ba420128d8830e9cfa6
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
  - path: reviews/structured/20261216T015521Z-bellechasse-wetland-peat-drawdown/review.yaml
    sha256: 8e532580e05b43f213b06ed3d7a53ef2870401a58e6faf205ec2cc62e6e2169e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.bcbbbfaedc
  label: wetland peat soil
  path: data/habitats/terrestrial/peat.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
scope:
  description: Evaluate the matched long-term field comparison, its sampled depth
    and the independent laboratory amendment.
  selection: Frozen GOLD node 7675 places peat under terrestrial wetland soil. The
    investigators collected peat at the water table inside nutrient-treatment plots
    on Mer Bleue, a raised ombrotrophic bog in eastern Ontario, Canada. This is a
    comparison on the peat material from one wetland.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcbbbfaedc
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.bcbbbfaedc
  locator: Native wetland peat soil and frozen GOLD node 7675.
  summary: Frozen GOLD node 7675 places peat under terrestrial wetland soil. The investigators
    collected peat at the water table inside nutrient-treatment plots on Mer Bleue,
    a raised ombrotrophic bog in eastern Ontario, Canada. This is a comparison on
    the peat material from one wetland.
  snapshot_sha256: 5f139ae3edeb4be881ea1c992d2ccea0b722298d103a0ba420128d8830e9cfa6
  accessed_at: '2026-12-17T13:11:30.226962Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-22210-2
  locator: Original sampling design, Table 1, Study site and Methods.
  summary: Experiment I began in 2000. At a single bog in Ontario, three 3 × 3 m plots
    received phosphorus and potassium together each year and three plots received
    matched water. In July 2016, the authors took one block of peat per plot at the
    local water table, which ranged from 20 to 60 cm below the peat surface across
    the sampled plots. They compared these field arms together with a high-nitrogen
    arm begun in 2005 and a combined-nutrient arm begun in 2001. The selected control
    and phosphorus–potassium arms share a start year.
  snapshot_sha256: 2aa7015a046457733d608197cfb665db1ab81c6a5aec994bf59fddb9d388f23b
  accessed_at: '2026-12-17T13:11:30.226962Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-22210-2
  locator: Original Figure 5, Table 4 and potential-rate Methods.
  summary: For each field plot they assayed parallel portions of the same peat with
    water or a phosphorus–potassium addition. The outcome was the rate of methane
    accumulation estimated from headspace measurements during 12 days in the laboratory
    and normalized by dry peat mass. Methods describe five portions per plot per laboratory
    condition and Figure 5a reports four to six analytical replicates per plotted
    mean. The authors averaged the analytical repeats before analysis. Three independently
    treated plots per field arm supplied the inferential units. Figure 5b gives approximate
    marginal means of 5.6 and 12.1 µg CH₄ per g dry peat per day for the control and
    phosphorus–potassium field plots, pooling both laboratory conditions. Error bars
    are SE. The Bonferroni-adjusted comparison gave P = 0.03. The four-level field-treatment
    term in the nested analysis gave F = 11.001, P = 0.003. This measured potential
    applies to recovered peat at the local water table and does not partition effects
    of individual nutrients, field vegetation or altered water-table depth. Across
    all four field arms, Figure 5c gives approximate marginal means of 6.1 and 8.4
    µg CH₄ per g dry peat per day with water and with phosphorus–potassium added to
    the incubation, respectively, with SE bars. The laboratory-amendment term had
    P = 0.086 and the field-treatment by laboratory-amendment interaction P = 0.559.
    The nonsignificant laboratory effect differs from the long-term field treatment
    comparison.
  snapshot_sha256: 408ad505c3268c6cd6845c5a718d8d6e468f14d4c96f09bf48be65466546b39d
  accessed_at: '2026-12-17T13:11:30.226962Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T015521Z-bellechasse-wetland-peat-drawdown
  locator: Bellechasse drawdown and earlier wetland peat record.
  summary: Earlier graphs describe experimental temperature and oxygen effects on
    Alaskan peat gas production and peat-surface subsidence following water-table
    drawdown at Bellechasse. Mer Bleue supplies a distinct long-term nutrient comparison
    and its laboratory assay.
  snapshot_sha256: 8e532580e05b43f213b06ed3d7a53ef2870401a58e6faf205ec2cc62e6e2169e
  accessed_at: '2026-12-17T13:11:30.226962Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mer-bleue-wetland-peat-nutrients-and-methane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mer-bleue-wetland-peat-nutrients-and-methane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mer-bleue-wetland-peat-nutrients-and-methane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Potential methane production in Mer Bleue wetland peat after long-term phosphorus
    and potassium addition
  outcome: supported
  summary: Experiment I began in 2000. At a single bog in Ontario, three 3 × 3 m plots
    received phosphorus and potassium together each year and three plots received
    matched water. In July 2016, the authors took one block of peat per plot at the
    local water table, which ranged from 20 to 60 cm below the peat surface across
    the sampled plots. They compared these field arms together with a high-nitrogen
    arm begun in 2005 and a combined-nutrient arm begun in 2001. The selected control
    and phosphorus–potassium arms share a start year. For each field plot they assayed
    parallel portions of the same peat with water or a phosphorus–potassium addition.
    The outcome was the rate of methane accumulation estimated from headspace measurements
    during 12 days in the laboratory and normalized by dry peat mass. Methods describe
    five portions per plot per laboratory condition and Figure 5a reports four to
    six analytical replicates per plotted mean. The authors averaged the analytical
    repeats before analysis. Three independently treated plots per field arm supplied
    the inferential units. Figure 5b gives approximate marginal means of 5.6 and 12.1
    µg CH₄ per g dry peat per day for the control and phosphorus–potassium field plots,
    pooling both laboratory conditions. Error bars are SE. The Bonferroni-adjusted
    comparison gave P = 0.03. The four-level field-treatment term in the nested analysis
    gave F = 11.001, P = 0.003. This measured potential applies to recovered peat
    at the local water table and does not partition effects of individual nutrients,
    field vegetation or altered water-table depth. Across all four field arms, Figure
    5c gives approximate marginal means of 6.1 and 8.4 µg CH₄ per g dry peat per day
    with water and with phosphorus–potassium added to the incubation, respectively,
    with SE bars. The laboratory-amendment term had P = 0.086 and the field-treatment
    by laboratory-amendment interaction P = 0.559. The nonsignificant laboratory effect
    differs from the long-term field treatment comparison. No organism-specific activity
    was quantified. The experiment does not attribute methane production to changes
    in the abundance of a particular microbial group. The seasonal chamber flux measured
    over intact bog surfaces in 2015 has a different year, compartment and normalization.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: mer-bleue-wetland-peat-nutrients-and-methane
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Wetland peat soil lacks the Mer Bleue long-term nutrient comparison for methane-production
    potential
  description: At Mer Bleue, peat from plots receiving phosphorus and potassium since
    2000 had higher methane-production potential in the 2016 assay than peat from
    the water-control plots. Adding the same nutrient elements during the assay gave
    a smaller difference that was statistically unresolved across the four field treatments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field-history comparison for laboratory methane production
    in wetland peat and the short-term amendment comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier field and laboratory studies and history.
  - Retain the matched C1 and PK field start year, three plots per arm and analytical
    replication.
  - Distinguish production potential from whole-bog flux and the unconfirmed short-term
    amendment effect.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
limitations:
- For each field plot they assayed parallel portions of the same peat with water or
  a phosphorus–potassium addition. The outcome was the rate of methane accumulation
  estimated from headspace measurements during 12 days in the laboratory and normalized
  by dry peat mass. Methods describe five portions per plot per laboratory condition
  and Figure 5a reports four to six analytical replicates per plotted mean. The authors
  averaged the analytical repeats before analysis. Three independently treated plots
  per field arm supplied the inferential units.
- No organism-specific activity was quantified. The experiment does not attribute
  methane production to changes in the abundance of a particular microbial group.
  The seasonal chamber flux measured over intact bog surfaces in 2015 has a different
  year, compartment and normalization.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T015521Z-bellechasse-wetland-peat-drawdown
  relationship: Earlier graphs describe experimental temperature and oxygen effects
    on Alaskan peat gas production and peat-surface subsidence following water-table
    drawdown at Bellechasse. Mer Bleue supplies a distinct long-term nutrient comparison
    and its laboratory assay.
```
