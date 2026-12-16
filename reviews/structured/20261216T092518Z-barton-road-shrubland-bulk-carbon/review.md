# Interspace soil carbon six years after shrub removal in Idaho sagebrush steppe

- Review: 20261216T092518Z-barton-road-shrubland-bulk-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:19:59.885629Z
- Finished UTC: 2026-12-16T09:25:18.356062Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 0–5 cm, mean total soil carbon in the open interspaces was 29.7 ± 3.9 g/kg after shrub removal and 19.2 ± 0.9 g/kg in controls. At 5–10 cm the corresponding means were 20.1 ± 1.9 and 14.9 ± 1.2 g/kg (mean ± SE). The combustion analysis included native carbonates.

## Scope And Provenance

The Barton Road Ecological Research Area in southeastern Idaho supported a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces between shrubs separately from soil beneath shrub canopies. In 1997 the researchers randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at ground level, with subsequent regrowth and new shrubs removed; four control plots were undisturbed. In September 2003 the team took five paired canopy and interspace cores per plot, excluded surface litter and divided each core at 5 and 10 cm. They measured total carbon in dried soil passed through a 2 mm sieve.

Selection: The Barton Road Ecological Research Area in southeastern Idaho supported a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces between shrubs separately from soil beneath shrub canopies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e7de4a8838 | data/habitats/terrestrial/bulk_soil__10935218.yaml | generated | shrubland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:GOLD.e7de4a8838 | The native baseline passed. |
| Strict baseline | passed | True | habitatmech:GOLD.e7de4a8838 | The original record passed strict validation. |
| Native overlay | passed | True | habitatmech:GOLD.e7de4a8838 | The two-study overlay passed validation. |
| Projected record | passed | True | habitatmech:GOLD.e7de4a8838 | The projection preserved the laboratory rewetting graph and changed only this owner. |

## Scientific And Domain Assessments

### Bulk soil from shrub interspaces

identity: supported. Targets: habitatmech:GOLD.e7de4a8838.

The Barton Road Ecological Research Area in southeastern Idaho supported a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces between shrubs separately from soil beneath shrub canopies. These interspaces lay 1 m away from current canopies or at least 1 m from shrub stumps. Soil was sampled by location and sieved; no root-adhering soil was selected. Plant responses and mechanisms of carbon accumulation were outside this addition.

### Randomized field treatment and within-plot subsampling

scope: supported. Targets: habitatmech:GOLD.e7de4a8838.

In 1997 the researchers randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at ground level, with subsequent regrowth and new shrubs removed; four control plots were undisturbed. In September 2003 the team took five paired canopy and interspace cores per plot, excluded surface litter and divided each core at 5 and 10 cm. They measured total carbon in dried soil passed through a 2 mm sieve.

### Total carbon in two soil layers

quantity: supported. Targets: habitatmech:GOLD.e7de4a8838.

At 0–5 cm, mean total soil carbon in the open interspaces was 29.7 ± 3.9 g/kg after shrub removal and 19.2 ± 0.9 g/kg in controls. At 5–10 cm the corresponding means were 20.1 ± 1.9 and 14.9 ± 1.2 g/kg (mean ± SE). The combustion analysis included native carbonates.

### Measurement basis and statistical scope

evidence: supported. Targets: habitatmech:GOLD.e7de4a8838.

The plotted and tabulated 2003 groups represent one randomized field experiment. The independent treatment units were three removal plots and four undisturbed plots; five pairs per plot were spatial subsamples and two depths came from each core. The P = 0.003 for the 2003 removal-versus-control treatment term combines both depths and canopy positions. No interspace-specific or individual-depth significance test is applied to the reported means. Total carbon includes inorganic carbonates retained in the assay. This single-date concentration comparison supplies neither a carbon stock nor a sequestration rate. The 1996 pretreatment cores used a different 0–15 cm depth and did not distinguish canopy positions. These interspaces lay 1 m away from current canopies or at least 1 m from shrub stumps. Soil was sampled by location and sieved; no root-adhering soil was selected. Plant responses and mechanisms of carbon accumulation were outside this addition. The field site is a class example independent of the existing Salazar laboratory rewetting study and the separately reviewed Garraf shrubland experiment. No direct match to a frozen GOLD member is asserted.

## Findings

### F1: Interspace soil carbon six years after shrub removal in Idaho sagebrush steppe

minor / open / confirmed; issue key: barton-road-shrub-removal-bulk-soil-carbon.

The Barton Road Ecological Research Area in southeastern Idaho supported a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces between shrubs separately from soil beneath shrub canopies. In 1997 the researchers randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at ground level, with subsequent regrowth and new shrubs removed; four control plots were undisturbed. In September 2003 the team took five paired canopy and interspace cores per plot, excluded surface litter and divided each core at 5 and 10 cm. They measured total carbon in dried soil passed through a 2 mm sieve.

## Recommended Actions And Acceptance Checks

### A1

Add the field comparison of total carbon in open interspace soil at two depths.

- Preserve the independent Salazar study, existing source identity, history and resolved finding.
- Verify the original Table 2, native graph, forced canary, strict record, evidence and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__10935218.yaml; Native shrubland bulk soil | supports | Current record contains the Salazar laboratory rewetting graph. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD 7810 | supports | The path ends Shrubland &gt; Bulk soil, with zero counted assertions. |
| E3 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; Applied scientific follow-up F1 | supports | The Salazar rewetting finding F3 was resolved as F1 in the applied review. |
| E4 | https://doi.org/10.1016/j.jaridenv.2007.02.004; Bechtold and Inouye (2007), Methods §§2.1 and 2.2 | supports | The Barton Road Ecological Research Area in southeastern Idaho supported a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces between shrubs separately from soil beneath shrub canopies. In 1997 the researchers randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at ground level, with subsequent regrowth and new shrubs removed; four control plots were undisturbed. In September 2003 the team took five paired canopy and interspace cores per plot, excluded surface litter and divided each core at 5 and 10 cm. They measured total carbon in dried soil passed through a 2 mm sieve. |
| E5 | https://doi.org/10.1016/j.jaridenv.2007.02.004; Table 2 and Results §3 | supports | At 0–5 cm, mean total soil carbon in the open interspaces was 29.7 ± 3.9 g/kg after shrub removal and 19.2 ± 0.9 g/kg in controls. At 5–10 cm the corresponding means were 20.1 ± 1.9 and 14.9 ± 1.2 g/kg (mean ± SE). The combustion analysis included native carbonates. The P = 0.003 for the 2003 removal-versus-control treatment term combines both depths and canopy positions. No interspace-specific or individual-depth significance test is applied to the reported means. |

## Limits And Additional Notes

- The plotted and tabulated 2003 groups represent one randomized field experiment. The independent treatment units were three removal plots and four undisturbed plots; five pairs per plot were spatial subsamples and two depths came from each core.
- The P = 0.003 for the 2003 removal-versus-control treatment term combines both depths and canopy positions. No interspace-specific or individual-depth significance test is applied to the reported means.
- Total carbon includes inorganic carbonates retained in the assay. This single-date concentration comparison supplies neither a carbon stock nor a sequestration rate. The 1996 pretreatment cores used a different 0–15 cm depth and did not distinguish canopy positions.
- These interspaces lay 1 m away from current canopies or at least 1 m from shrub stumps. Soil was sampled by location and sieved; no root-adhering soil was selected. Plant responses and mechanisms of carbon accumulation were outside this addition.
- The field site is a class example independent of the existing Salazar laboratory rewetting study and the separately reviewed Garraf shrubland experiment. No direct match to a frozen GOLD member is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T092518Z-barton-road-shrubland-bulk-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Interspace soil carbon six years after shrub removal in Idaho sagebrush steppe
started_at: '2026-12-16T09:19:59.885629Z'
finished_at: '2026-12-16T09:25:18.356062Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__10935218.yaml
    sha256: a497b86c11f0ccbe4e6f61cd235944d5e7b3d2184bee1e36275d269e8c869ed1
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/bulk_soil__10935218.yaml
    sha256: 226f29fb057215baf37e07fbd0760a070639d8e802a8b0169ec9a3a955b3c980
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T123134Z-shrubland-bulk-soil-graph-rebased/review.yaml
    sha256: b7b1a7cd71f7181aa6aaa4b4e557af5d94655bd6f93a162fb56d3ec2be3c3193
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:GOLD.e7de4a8838
  path: data/habitats/terrestrial/bulk_soil__10935218.yaml
  kind: generated
  label: shrubland bulk soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative shrubland bulk soil overlay
scope:
  description: The Barton Road Ecological Research Area in southeastern Idaho supported
    a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces
    between shrubs separately from soil beneath shrub canopies. In 1997 the researchers
    randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at
    ground level, with subsequent regrowth and new shrubs removed; four control plots
    were undisturbed. In September 2003 the team took five paired canopy and interspace
    cores per plot, excluded surface litter and divided each core at 5 and 10 cm.
    They measured total carbon in dried soil passed through a 2 mm sieve.
  selection: The Barton Road Ecological Research Area in southeastern Idaho supported
    a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces
    between shrubs separately from soil beneath shrub canopies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e7de4a8838
summary: At 0–5 cm, mean total soil carbon in the open interspaces was 29.7 ± 3.9
  g/kg after shrub removal and 19.2 ± 0.9 g/kg in controls. At 5–10 cm the corresponding
  means were 20.1 ± 1.9 and 14.9 ± 1.2 g/kg (mean ± SE). The combustion analysis included
  native carbonates.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/terrestrial/bulk_soil__10935218.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The native baseline passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/bulk_soil__10935218.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The original record passed strict validation.
- check_id: C3
  name: Native overlay
  command: just validate-causal .temp/barton-road-shrubland-bulk-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The two-study overlay passed validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/barton-road-shrubland-bulk-carbon/bulk_soil__10935218.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The projection preserved the laboratory rewetting graph and changed only
    this owner.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__10935218.yaml
  locator: Native shrubland bulk soil
  summary: Current record contains the Salazar laboratory rewetting graph.
  support: supports
  accessed_at: '2026-12-16T09:25:18.349756Z'
  snapshot_sha256: 226f29fb057215baf37e07fbd0760a070639d8e802a8b0169ec9a3a955b3c980
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD 7810
  summary: The path ends Shrubland > Bulk soil, with zero counted assertions.
  support: supports
  accessed_at: '2026-12-16T09:25:18.349756Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: Applied scientific follow-up F1
  summary: The Salazar rewetting finding F3 was resolved as F1 in the applied review.
  support: supports
  accessed_at: '2026-12-16T09:25:18.349756Z'
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: Bechtold and Inouye (2007), Methods §§2.1 and 2.2
  summary: The Barton Road Ecological Research Area in southeastern Idaho supported
    a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces
    between shrubs separately from soil beneath shrub canopies. In 1997 the researchers
    randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at
    ground level, with subsequent regrowth and new shrubs removed; four control plots
    were undisturbed. In September 2003 the team took five paired canopy and interspace
    cores per plot, excluded surface litter and divided each core at 5 and 10 cm.
    They measured total carbon in dried soil passed through a 2 mm sieve.
  support: supports
  accessed_at: '2026-12-16T09:25:18.349756Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.jaridenv.2007.02.004
  locator: Table 2 and Results §3
  summary: At 0–5 cm, mean total soil carbon in the open interspaces was 29.7 ± 3.9
    g/kg after shrub removal and 19.2 ± 0.9 g/kg in controls. At 5–10 cm the corresponding
    means were 20.1 ± 1.9 and 14.9 ± 1.2 g/kg (mean ± SE). The combustion analysis
    included native carbonates. The P = 0.003 for the 2003 removal-versus-control
    treatment term combines both depths and canopy positions. No interspace-specific
    or individual-depth significance test is applied to the reported means.
  support: supports
  accessed_at: '2026-12-16T09:25:18.349756Z'
assessments:
- assessment_id: A1
  area: identity
  topic: Bulk soil from shrub interspaces
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The Barton Road Ecological Research Area in southeastern Idaho supported
    a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces
    between shrubs separately from soil beneath shrub canopies. These interspaces
    lay 1 m away from current canopies or at least 1 m from shrub stumps. Soil was
    sampled by location and sieved; no root-adhering soil was selected. Plant responses
    and mechanisms of carbon accumulation were outside this addition.
- assessment_id: A2
  area: scope
  topic: Randomized field treatment and within-plot subsampling
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E3
  - E4
  summary: In 1997 the researchers randomly assigned treatments to 20 × 20 m plots.
    Three plots had shrubs cut at ground level, with subsequent regrowth and new shrubs
    removed; four control plots were undisturbed. In September 2003 the team took
    five paired canopy and interspace cores per plot, excluded surface litter and
    divided each core at 5 and 10 cm. They measured total carbon in dried soil passed
    through a 2 mm sieve.
- assessment_id: A3
  area: quantity
  topic: Total carbon in two soil layers
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E4
  - E5
  summary: At 0–5 cm, mean total soil carbon in the open interspaces was 29.7 ± 3.9
    g/kg after shrub removal and 19.2 ± 0.9 g/kg in controls. At 5–10 cm the corresponding
    means were 20.1 ± 1.9 and 14.9 ± 1.2 g/kg (mean ± SE). The combustion analysis
    included native carbonates.
- assessment_id: A4
  area: evidence
  topic: Measurement basis and statistical scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E4
  - E5
  summary: The plotted and tabulated 2003 groups represent one randomized field experiment.
    The independent treatment units were three removal plots and four undisturbed
    plots; five pairs per plot were spatial subsamples and two depths came from each
    core. The P = 0.003 for the 2003 removal-versus-control treatment term combines
    both depths and canopy positions. No interspace-specific or individual-depth significance
    test is applied to the reported means. Total carbon includes inorganic carbonates
    retained in the assay. This single-date concentration comparison supplies neither
    a carbon stock nor a sequestration rate. The 1996 pretreatment cores used a different
    0–15 cm depth and did not distinguish canopy positions. These interspaces lay
    1 m away from current canopies or at least 1 m from shrub stumps. Soil was sampled
    by location and sieved; no root-adhering soil was selected. Plant responses and
    mechanisms of carbon accumulation were outside this addition. The field site is
    a class example independent of the existing Salazar laboratory rewetting study
    and the separately reviewed Garraf shrubland experiment. No direct match to a
    frozen GOLD member is asserted.
findings:
- finding_id: F1
  issue_key: barton-road-shrub-removal-bulk-soil-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Interspace soil carbon six years after shrub removal in Idaho sagebrush steppe
  description: The Barton Road Ecological Research Area in southeastern Idaho supported
    a big sagebrush stand on calcareous silt loam. The field team sampled open interspaces
    between shrubs separately from soil beneath shrub canopies. In 1997 the researchers
    randomly assigned treatments to 20 × 20 m plots. Three plots had shrubs cut at
    ground level, with subsequent regrowth and new shrubs removed; four control plots
    were undisturbed. In September 2003 the team took five paired canopy and interspace
    cores per plot, excluded surface litter and divided each core at 5 and 10 cm.
    They measured total carbon in dried soil passed through a 2 mm sieve.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative shrubland bulk soil overlay
actions:
- action_id: A1
  description: Add the field comparison of total carbon in open interspace soil at
    two depths.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Authoritative shrubland bulk soil overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve the independent Salazar study, existing source identity, history and
    resolved finding.
  - Verify the original Table 2, native graph, forced canary, strict record, evidence
    and history.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123134Z-shrubland-bulk-soil-graph-rebased
  relationship: Prior study of laboratory rewetting and respiration in recovered shrubland
    soil.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: Follow-up resolved the original laboratory rewetting finding. The
    current field trial addressed total soil carbon after shrub removal.
limitations:
- The plotted and tabulated 2003 groups represent one randomized field experiment.
  The independent treatment units were three removal plots and four undisturbed plots;
  five pairs per plot were spatial subsamples and two depths came from each core.
- The P = 0.003 for the 2003 removal-versus-control treatment term combines both depths
  and canopy positions. No interspace-specific or individual-depth significance test
  is applied to the reported means.
- Total carbon includes inorganic carbonates retained in the assay. This single-date
  concentration comparison supplies neither a carbon stock nor a sequestration rate.
  The 1996 pretreatment cores used a different 0–15 cm depth and did not distinguish
  canopy positions.
- These interspaces lay 1 m away from current canopies or at least 1 m from shrub
  stumps. Soil was sampled by location and sieved; no root-adhering soil was selected.
  Plant responses and mechanisms of carbon accumulation were outside this addition.
- The field site is a class example independent of the existing Salazar laboratory
  rewetting study and the separately reviewed Garraf shrubland experiment. No direct
  match to a frozen GOLD member is asserted.
```
