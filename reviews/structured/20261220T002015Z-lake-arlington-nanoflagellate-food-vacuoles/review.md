# Grazing on lake bacteria by freshwater heterotrophic nanoflagellates

- Review: 20261220T002015Z-lake-arlington-nanoflagellate-food-vacuoles
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T00:17:57.737156Z
- Finished UTC: 2026-12-20T00:20:15.560816Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Lake Arlington nanoflagellates accumulated labelled bacterial prey in their food vacuoles. All three isolates ingested prey with a larger mean cell volume than the available lake bacteria.

## Scope And Provenance

Food vacuoles of three bacterivorous heterotrophic nanoflagellates isolated from Lake Arlington provide a freshwater example of the reviewed host-associated habitat. The comparison follows labelled native lake bacteria into those vacuoles.

Selection: Food vacuoles of three bacterivorous heterotrophic nanoflagellates isolated from Lake Arlington provide a freshwater example of the reviewed host-associated habitat. The comparison follows labelled native lake bacteria into those vacuoles.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1e8f6911f5 | data/habitats/host_associated/heterotrophic_hnf.yaml | generated | heterotrophic nanoflagellate-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1e8f6911f5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1e8f6911f5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1e8f6911f5 | The native validation passed. |

## Scientific And Domain Assessments

### Location, ingestion rate and prey size in food vacuoles

evidence: supported. Targets: habitatmech:GOLD.1e8f6911f5.

Available prey averaged 0.25 ± 0.22 µm³. Ingested prey averaged 0.31 ± 0.18, 0.45 ± 0.30 and 0.28 ± 0.16 µm³ in I3, I5 and I7, respectively (mean ± SD, 100 cells per group). A one-way ANOVA on log cell volumes gave F(3,396) = 23.74, P &lt; 0.01. Student–Newman–Keuls comparisons at α = 0.01 found larger mean prey in each isolate than in the offered pool. The 0.3 µm³ class accounted for 13% of available prey and 34% and 37% of prey ingested by I3 and I7.

## Findings

### F1: The heterotrophic nanoflagellate habitat lacks a directly measured grazing example

minor / open / confirmed; issue key: lake-arlington-nanoflagellate-food-vacuoles.

Lake Arlington nanoflagellates accumulated labelled bacterial prey in their food vacuoles. All three isolates ingested prey with a larger mean cell volume than the available lake bacteria.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Lake Arlington food-vacuole measurements and the offered-versus-ingested prey-size comparison.

- Verify vacuole localization, the offered comparison, and cell-size units.
- Check the rate denominator and sampling unit against Table 1 and Fig. 1.
- Preserve habitat identity and classification history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.1e8f6911f5; Host-associated &gt; Protists &gt; Nanoflagellates &gt; Heterotrophic (HNF) | supports | Food vacuoles of three bacterivorous heterotrophic nanoflagellates isolated from Lake Arlington provide a freshwater example of the reviewed host-associated habitat. The comparison follows labelled native lake bacteria into those vacuoles. |
| E2 | https://gold.jgi.doe.gov/download?mode=site_excel; Host-associated &gt; Protists &gt; Nanoflagellates &gt; Heterotrophic (HNF) | supports | GOLD nodes 7727 and 7728 attest the host classification. The 47 later BioSamples, five-path study Gs0144337 and marine triad originate in separate inventories and do not identify the Lake Arlington specimens. |
| E3 | DOI:10.1128/AEM.58.11.3715-3720.1992; Methods p. 3715, Flagellate predators, and Table 1 p. 3716 | supports | Šimek and Chrzanowski examined food vacuoles of three heterotrophic nanoflagellate isolates (I3, I5 and I7) from Lake Arlington, Texas. Their prey came from the same lake. |
| E4 | DOI:10.1128/AEM.58.11.3715-3720.1992; Table 1 footnote and Results p. 3716, Direct evidence of size selective feeding by flagellates | supports | After 15 minutes, examined food vacuoles contained one to eight fluorescently labelled lake bacteria. The authors measured 100 ingested bacterial cells per isolate and 100 cells from the offered prey. They did not give the number of host cells contributing the ingested prey measurements. |
| E5 | DOI:10.1128/AEM.58.11.3715-3720.1992; Fig. 1 and Table 1 p. 3716, tracer uptake over time and regression-derived grazing rates | supports | Labelled prey accumulated in food vacuoles during the 25-minute series. From the uptake curves the authors estimated grazing rates of 20.2, 29.7 and 6.7 bacteria per flagellate per hour for I3, I5 and I7, respectively. Independent vessel counts and uncertainties for the three rates were unreported. |
| E6 | DOI:10.1128/AEM.58.11.3715-3720.1992; Table 1, Fig. 2, and Results pp. 3716–3717, observed size-class frequencies and multiple comparisons | supports | Available prey averaged 0.25 ± 0.22 µm³. Ingested prey averaged 0.31 ± 0.18, 0.45 ± 0.30 and 0.28 ± 0.16 µm³ in I3, I5 and I7, respectively (mean ± SD, 100 cells per group). A one-way ANOVA on log cell volumes gave F(3,396) = 23.74, P &lt; 0.01. Student–Newman–Keuls comparisons at α = 0.01 found larger mean prey in each isolate than in the offered pool. The 0.3 µm³ class accounted for 13% of available prey and 34% and 37% of prey ingested by I3 and I7. |

## Limits And Additional Notes

- GOLD nodes 7727 and 7728 attest the host classification. The 47 later BioSamples, five-path study Gs0144337 and marine triad originate in separate inventories and do not identify the Lake Arlington specimens.
- The microscopy sampled prey cells within flagellates of three isolates. The authors did not report independent vessel counts or the number of hosts contributing the 100 ingested bacterial cells per isolate. The four-group test uses bacterial-cell observations.
- A separate filtered-water experiment measured the surrounding suspended community. It does not measure size selection within these three isolates.
- The unrelated DOI and PMID in the historical definition and grounding notes do not support the Lake Arlington study. The classification and the independent original establish the material match.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T002015Z-lake-arlington-nanoflagellate-food-vacuoles
kind: record
repository: CultureBotAI/HabitatMech
title: Grazing on lake bacteria by freshwater heterotrophic nanoflagellates
started_at: '2026-12-20T00:17:57.737156Z'
finished_at: '2026-12-20T00:20:15.560816Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original facsimile, checked Table 1 and Figures 1–3
    against the Results and an independent reading, and checked the archival classification.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Lake Arlington nanoflagellates accumulated labelled bacterial prey in their
  food vacuoles. All three isolates ingested prey with a larger mean cell volume than
  the available lake bacteria.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/heterotrophic_hnf.yaml
    sha256: daaf5f58b866c5a7d83f62920f7edc7095d87abf2feddc73a43bad663fcd3fa0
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
targets:
- target_id: habitatmech:GOLD.1e8f6911f5
  label: heterotrophic nanoflagellate-associated environment
  path: data/habitats/host_associated/heterotrophic_hnf.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/heterotrophic_hnf.yaml
    role: Authoritative study graph
scope:
  description: Food vacuoles of three bacterivorous heterotrophic nanoflagellates
    isolated from Lake Arlington provide a freshwater example of the reviewed host-associated
    habitat. The comparison follows labelled native lake bacteria into those vacuoles.
  selection: Food vacuoles of three bacterivorous heterotrophic nanoflagellates isolated
    from Lake Arlington provide a freshwater example of the reviewed host-associated
    habitat. The comparison follows labelled native lake bacteria into those vacuoles.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1e8f6911f5
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.1e8f6911f5
  locator: Host-associated > Protists > Nanoflagellates > Heterotrophic (HNF)
  summary: Food vacuoles of three bacterivorous heterotrophic nanoflagellates isolated
    from Lake Arlington provide a freshwater example of the reviewed host-associated
    habitat. The comparison follows labelled native lake bacteria into those vacuoles.
  snapshot_sha256: daaf5f58b866c5a7d83f62920f7edc7095d87abf2feddc73a43bad663fcd3fa0
  accessed_at: '2026-12-20T00:20:15.560816Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Host-associated > Protists > Nanoflagellates > Heterotrophic (HNF)
  summary: GOLD nodes 7727 and 7728 attest the host classification. The 47 later BioSamples,
    five-path study Gs0144337 and marine triad originate in separate inventories and
    do not identify the Lake Arlington specimens.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-20T00:20:15.560816Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1128/AEM.58.11.3715-3720.1992
  locator: Methods p. 3715, Flagellate predators, and Table 1 p. 3716
  summary: Šimek and Chrzanowski examined food vacuoles of three heterotrophic nanoflagellate
    isolates (I3, I5 and I7) from Lake Arlington, Texas. Their prey came from the
    same lake.
  snapshot_sha256: c3eef8552b3d7a120a104ba46b489f3492b8a5b526e1ea8c7bcb1167271eb50c
  accessed_at: '2026-12-20T00:20:15.560816Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1128/AEM.58.11.3715-3720.1992
  locator: Table 1 footnote and Results p. 3716, Direct evidence of size selective
    feeding by flagellates
  summary: After 15 minutes, examined food vacuoles contained one to eight fluorescently
    labelled lake bacteria. The authors measured 100 ingested bacterial cells per
    isolate and 100 cells from the offered prey. They did not give the number of host
    cells contributing the ingested prey measurements.
  snapshot_sha256: c3eef8552b3d7a120a104ba46b489f3492b8a5b526e1ea8c7bcb1167271eb50c
  accessed_at: '2026-12-20T00:20:15.560816Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1128/AEM.58.11.3715-3720.1992
  locator: Fig. 1 and Table 1 p. 3716, tracer uptake over time and regression-derived
    grazing rates
  summary: Labelled prey accumulated in food vacuoles during the 25-minute series.
    From the uptake curves the authors estimated grazing rates of 20.2, 29.7 and 6.7
    bacteria per flagellate per hour for I3, I5 and I7, respectively. Independent
    vessel counts and uncertainties for the three rates were unreported.
  snapshot_sha256: c3eef8552b3d7a120a104ba46b489f3492b8a5b526e1ea8c7bcb1167271eb50c
  accessed_at: '2026-12-20T00:20:15.560816Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1128/AEM.58.11.3715-3720.1992
  locator: Table 1, Fig. 2, and Results pp. 3716–3717, observed size-class frequencies
    and multiple comparisons
  summary: Available prey averaged 0.25 ± 0.22 µm³. Ingested prey averaged 0.31 ±
    0.18, 0.45 ± 0.30 and 0.28 ± 0.16 µm³ in I3, I5 and I7, respectively (mean ± SD,
    100 cells per group). A one-way ANOVA on log cell volumes gave F(3,396) = 23.74,
    P < 0.01. Student–Newman–Keuls comparisons at α = 0.01 found larger mean prey
    in each isolate than in the offered pool. The 0.3 µm³ class accounted for 13%
    of available prey and 34% and 37% of prey ingested by I3 and I7.
  snapshot_sha256: c3eef8552b3d7a120a104ba46b489f3492b8a5b526e1ea8c7bcb1167271eb50c
  accessed_at: '2026-12-20T00:20:15.560816Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/heterotrophic_hnf.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1e8f6911f5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/lake-arlington-nanoflagellate-food-vacuoles/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1e8f6911f5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/lake-arlington-nanoflagellate-food-vacuoles/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/lake-arlington-nanoflagellate-food-vacuoles/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1e8f6911f5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Location, ingestion rate and prey size in food vacuoles
  outcome: supported
  summary: Available prey averaged 0.25 ± 0.22 µm³. Ingested prey averaged 0.31 ±
    0.18, 0.45 ± 0.30 and 0.28 ± 0.16 µm³ in I3, I5 and I7, respectively (mean ± SD,
    100 cells per group). A one-way ANOVA on log cell volumes gave F(3,396) = 23.74,
    P < 0.01. Student–Newman–Keuls comparisons at α = 0.01 found larger mean prey
    in each isolate than in the offered pool. The 0.3 µm³ class accounted for 13%
    of available prey and 34% and 37% of prey ingested by I3 and I7.
  target_ids:
  - habitatmech:GOLD.1e8f6911f5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: lake-arlington-nanoflagellate-food-vacuoles
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The heterotrophic nanoflagellate habitat lacks a directly measured grazing
    example
  description: Lake Arlington nanoflagellates accumulated labelled bacterial prey
    in their food vacuoles. All three isolates ingested prey with a larger mean cell
    volume than the available lake bacteria.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.1e8f6911f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/heterotrophic_hnf.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Lake Arlington food-vacuole measurements and the offered-versus-ingested
    prey-size comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify vacuole localization, the offered comparison, and cell-size units.
  - Check the rate denominator and sampling unit against Table 1 and Fig. 1.
  - Preserve habitat identity and classification history.
  target_ids:
  - habitatmech:GOLD.1e8f6911f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/heterotrophic_hnf.yaml
    role: Authoritative study graph
limitations:
- GOLD nodes 7727 and 7728 attest the host classification. The 47 later BioSamples,
  five-path study Gs0144337 and marine triad originate in separate inventories and
  do not identify the Lake Arlington specimens.
- The microscopy sampled prey cells within flagellates of three isolates. The authors
  did not report independent vessel counts or the number of hosts contributing the
  100 ingested bacterial cells per isolate. The four-group test uses bacterial-cell
  observations.
- A separate filtered-water experiment measured the surrounding suspended community.
  It does not measure size selection within these three isolates.
- The unrelated DOI and PMID in the historical definition and grounding notes do not
  support the Lake Arlington study. The classification and the independent original
  establish the material match.
related_reviews: []
```
