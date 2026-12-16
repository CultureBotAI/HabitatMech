# Fertilisation history and bulk-soil chemistry under Douglas-fir at Breuil-Chenue

- Review: 20261216T134212Z-breuil-chenue-forest-bulk-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:38:58.528680Z
- Finished UTC: 2026-12-16T13:42:12.854617Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Root-free soil in a previously fertilised Douglas-fir plot had higher pH and base saturation in both upper mineral-soil layers than soil in the unfertilised plot. The measurements came from pits within two plantation plots at Breuil-Chenue.

## Scope And Provenance

Field observations in root-free forest bulk soil under Douglas-fir. The treatment comparison uses the top two depth intervals beneath the forest floor in June 2000.

Selection: The native forest bulk soil habitat covers soil away from roots in a forest. The authors physically separated root-free soil from the fraction adhering to roots in Douglas-fir stands.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcf29a5536 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml | generated | forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |

## Scientific And Domain Assessments

### Fertilisation history and acidity of forest bulk soil

evidence: supported. Targets: habitatmech:GOLD.bcf29a5536.

At Breuil-Chenue, France, Calvaruso et al. sampled fertilised and unfertilised Douglas-fir stands in June 2000. They removed the forest floor and retained the root-free material as bulk soil. Within each plantation plot they sampled 18–20 pits. The fertilised plot had received phosphorus, potassium and nitrogen in 1979 and phosphorus and calcium in 1983. At 0–3 cm, the mean water-extract pH of bulk soil was 4.5 in the fertilised Douglas-fir plot and 3.9 in the unfertilised plot. At 3–10 cm it was 4.4 and 4.0, respectively. The between-plot bulk-soil comparisons at both depths were significant at the study's 5% threshold. Base saturation in root-free soil was 58.6% in the fertilised plot versus 28.4% in the unfertilised plot at 0–3 cm. The corresponding values at 3–10 cm were 26.0% and 8.1%. Table 2 marks both between-plot bulk-soil comparisons as significant.

## Findings

### F1: Bulk-soil pH and base saturation differed between two Douglas-fir plots with distinct fertilisation histories

minor / open / confirmed; issue key: breuil-chenue-forest-bulk-soil.

At Breuil-Chenue, France, Calvaruso et al. sampled fertilised and unfertilised Douglas-fir stands in June 2000. They removed the forest floor and retained the root-free material as bulk soil. Within each plantation plot they sampled 18–20 pits. The fertilised plot had received phosphorus, potassium and nitrogen in 1979 and phosphorus and calcium in 1983. At 0–3 cm, the mean water-extract pH of bulk soil was 4.5 in the fertilised Douglas-fir plot and 3.9 in the unfertilised plot. At 3–10 cm it was 4.4 and 4.0, respectively. The between-plot bulk-soil comparisons at both depths were significant at the study's 5% threshold. Base saturation in root-free soil was 58.6% in the fertilised plot versus 28.4% in the unfertilised plot at 0–3 cm. The corresponding values at 3–10 cm were 26.0% and 8.1%. Table 2 marks both between-plot bulk-soil comparisons as significant.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Breuil-Chenue comparison of bulk-soil pH and base saturation under Douglas-fir.

- Verify the two soil fractions, depth intervals, stand species and sample date.
- Read the B and Bf means and B–Bf significance columns directly, and retain the nested sampling design.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml; Native identity and source attestation | supports | The native forest bulk soil habitat covers soil away from roots in a forest. The authors physically separated root-free soil from the fraction adhering to roots in Douglas-fir stands. |
| E2 | https://doi.org/10.1007/s11104-010-0710-x; Materials and methods, Study site and Sampling and sample preparation. Table 2 defines the B and Bf columns. | supports | At Breuil-Chenue, France, Calvaruso et al. sampled fertilised and unfertilised Douglas-fir stands in June 2000. They removed the forest floor and retained the root-free material as bulk soil. Within each plantation plot they sampled 18–20 pits. The fertilised plot had received phosphorus, potassium and nitrogen in 1979 and phosphorus and calcium in 1983. |
| E3 | https://doi.org/10.1007/s11104-010-0710-x; Table 2, Douglas-fir, bulk soil B and Bf, layers I and II, pHwater and BS rows. Results, Fertilisation effect on rhizosphere and bulk soil properties. | supports | At 0–3 cm, the mean water-extract pH of bulk soil was 4.5 in the fertilised Douglas-fir plot and 3.9 in the unfertilised plot. At 3–10 cm it was 4.4 and 4.0, respectively. The between-plot bulk-soil comparisons at both depths were significant at the study's 5% threshold. Base saturation in root-free soil was 58.6% in the fertilised plot versus 28.4% in the unfertilised plot at 0–3 cm. The corresponding values at 3–10 cm were 26.0% and 8.1%. Table 2 marks both between-plot bulk-soil comparisons as significant. |

## Limits And Additional Notes

- The 18–20 pits sampled within each stand do not replicate fertiliser application at independent stands. The contrast describes these plots and does not isolate fertilisation from pre-existing stand differences.
- The sampled plots had a multi-nutrient application history. The data do not attribute the differences to a particular amendment or to the action of roots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T134212Z-breuil-chenue-forest-bulk-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Fertilisation history and bulk-soil chemistry under Douglas-fir at Breuil-Chenue
started_at: '2026-12-16T13:38:58.528680Z'
finished_at: '2026-12-16T13:42:12.854617Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original article, checked the forest and root-free
    sampling criteria, and compared the B and Bf columns in Table 2 at both depths.
    The paper distinguishes within-plot soil pits from the plot-level fertilisation
    history.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Root-free soil in a previously fertilised Douglas-fir plot had higher pH
  and base saturation in both upper mineral-soil layers than soil in the unfertilised
  plot. The measurements came from pits within two plantation plots at Breuil-Chenue.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
    sha256: d9759afe814b26c163abb6c91fab42b0ca0abe0e53d1784c52900efb399cd3a4
    role: target
  - path: reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
    sha256: aaba6271862a5d66fb593b04db78539b4ecde3e61636a8949ad166a7bbbc1d9d
    role: context
targets:
- target_id: habitatmech:GOLD.bcf29a5536
  label: forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
scope:
  description: Field observations in root-free forest bulk soil under Douglas-fir.
    The treatment comparison uses the top two depth intervals beneath the forest floor
    in June 2000.
  selection: The native forest bulk soil habitat covers soil away from roots in a
    forest. The authors physically separated root-free soil from the fraction adhering
    to roots in Douglas-fir stands.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcf29a5536
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  locator: Native identity and source attestation
  summary: The native forest bulk soil habitat covers soil away from roots in a forest.
    The authors physically separated root-free soil from the fraction adhering to
    roots in Douglas-fir stands.
  snapshot_sha256: d9759afe814b26c163abb6c91fab42b0ca0abe0e53d1784c52900efb399cd3a4
  accessed_at: '2026-12-16T13:42:12.854617Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0710-x
  locator: Materials and methods, Study site and Sampling and sample preparation.
    Table 2 defines the B and Bf columns.
  summary: At Breuil-Chenue, France, Calvaruso et al. sampled fertilised and unfertilised
    Douglas-fir stands in June 2000. They removed the forest floor and retained the
    root-free material as bulk soil. Within each plantation plot they sampled 18–20
    pits. The fertilised plot had received phosphorus, potassium and nitrogen in 1979
    and phosphorus and calcium in 1983.
  snapshot_sha256: 48d1b91be8be5e442018c92e628b84efddd0df4e2bd74b65edb6a8af8d0941f1
  accessed_at: '2026-12-16T13:42:12.854617Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-010-0710-x
  locator: Table 2, Douglas-fir, bulk soil B and Bf, layers I and II, pHwater and
    BS rows. Results, Fertilisation effect on rhizosphere and bulk soil properties.
  summary: At 0–3 cm, the mean water-extract pH of bulk soil was 4.5 in the fertilised
    Douglas-fir plot and 3.9 in the unfertilised plot. At 3–10 cm it was 4.4 and 4.0,
    respectively. The between-plot bulk-soil comparisons at both depths were significant
    at the study's 5% threshold. Base saturation in root-free soil was 58.6% in the
    fertilised plot versus 28.4% in the unfertilised plot at 0–3 cm. The corresponding
    values at 3–10 cm were 26.0% and 8.1%. Table 2 marks both between-plot bulk-soil
    comparisons as significant.
  snapshot_sha256: 48d1b91be8be5e442018c92e628b84efddd0df4e2bd74b65edb6a8af8d0941f1
  accessed_at: '2026-12-16T13:42:12.854617Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/breuil-chenue-forest-bulk-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/breuil-chenue-forest-bulk-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/breuil-chenue-forest-bulk-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fertilisation history and acidity of forest bulk soil
  outcome: supported
  summary: At Breuil-Chenue, France, Calvaruso et al. sampled fertilised and unfertilised
    Douglas-fir stands in June 2000. They removed the forest floor and retained the
    root-free material as bulk soil. Within each plantation plot they sampled 18–20
    pits. The fertilised plot had received phosphorus, potassium and nitrogen in 1979
    and phosphorus and calcium in 1983. At 0–3 cm, the mean water-extract pH of bulk
    soil was 4.5 in the fertilised Douglas-fir plot and 3.9 in the unfertilised plot.
    At 3–10 cm it was 4.4 and 4.0, respectively. The between-plot bulk-soil comparisons
    at both depths were significant at the study's 5% threshold. Base saturation in
    root-free soil was 58.6% in the fertilised plot versus 28.4% in the unfertilised
    plot at 0–3 cm. The corresponding values at 3–10 cm were 26.0% and 8.1%. Table
    2 marks both between-plot bulk-soil comparisons as significant.
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: breuil-chenue-forest-bulk-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Bulk-soil pH and base saturation differed between two Douglas-fir plots with
    distinct fertilisation histories
  description: At Breuil-Chenue, France, Calvaruso et al. sampled fertilised and unfertilised
    Douglas-fir stands in June 2000. They removed the forest floor and retained the
    root-free material as bulk soil. Within each plantation plot they sampled 18–20
    pits. The fertilised plot had received phosphorus, potassium and nitrogen in 1979
    and phosphorus and calcium in 1983. At 0–3 cm, the mean water-extract pH of bulk
    soil was 4.5 in the fertilised Douglas-fir plot and 3.9 in the unfertilised plot.
    At 3–10 cm it was 4.4 and 4.0, respectively. The between-plot bulk-soil comparisons
    at both depths were significant at the study's 5% threshold. Base saturation in
    root-free soil was 58.6% in the fertilised plot versus 28.4% in the unfertilised
    plot at 0–3 cm. The corresponding values at 3–10 cm were 26.0% and 8.1%. Table
    2 marks both between-plot bulk-soil comparisons as significant.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Breuil-Chenue comparison of bulk-soil pH and base saturation
    under Douglas-fir.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the two soil fractions, depth intervals, stand species and sample date.
  - Read the B and Bf means and B–Bf significance columns directly, and retain the
    nested sampling design.
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
limitations:
- The 18–20 pits sampled within each stand do not replicate fertiliser application
  at independent stands. The contrast describes these plots and does not isolate fertilisation
  from pre-existing stand differences.
- The sampled plots had a multi-nutrient application history. The data do not attribute
  the differences to a particular amendment or to the action of roots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T171334Z-forest-bulk-corrections-and-graph-followup
  relationship: The prior forest bulk soil review establishes the root-distal forest
    compartment and the existing canopy-gap study. This separate forest comparison
    uses the same compartment.
```
