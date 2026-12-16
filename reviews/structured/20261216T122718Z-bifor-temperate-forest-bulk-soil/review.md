# Higher ammonium and microbial biomass carbon in temperate forest bulk soil under elevated atmospheric CO₂

- Review: 20261216T122718Z-bifor-temperate-forest-bulk-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:25:19.783259Z
- Finished UTC: 2026-12-16T12:27:18.315839Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In August of the sixth enrichment season, bulk soil from the elevated-CO₂ forest arrays contained more extractable ammonium nitrogen and microbial biomass carbon on average than bulk soil from ambient-air arrays.

## Scope And Provenance

Rumeau and colleagues compared three forest arrays supplied with elevated atmospheric carbon dioxide and three ambient-air arrays at BIFoR FACE in central England. The arrays were in a mature oak-dominated temperate forest. In the sixth growing season, daytime enrichment averaged 135 ± 24 ppm above ambient (mean ± SD). On 13 August 2022 the researchers collected organic-horizon soil from three plots per array, combining three cores per plot after removing surface litter. After gently shaking roots, they separated adhering rhizosphere material from the remaining bulk soil. Table 1 gives nine plot samples per treatment, with three independently treated arrays per group.

Selection: The study explicitly separated bulk from root-adhering soil in a mature temperate oak forest. The organic horizon examined in England is a field example of the named soil compartment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.452b64e218 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml | generated | temperate forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.452b64e218 | The native validation passed. |

## Scientific And Domain Assessments

### Free-air CO₂ enrichment, ammonium nitrogen and microbial biomass carbon in temperate forest bulk soil

evidence: supported. Targets: habitatmech:GOLD.452b64e218.

Rumeau and colleagues compared three forest arrays supplied with elevated atmospheric carbon dioxide and three ambient-air arrays at BIFoR FACE in central England. The arrays were in a mature oak-dominated temperate forest. In the sixth growing season, daytime enrichment averaged 135 ± 24 ppm above ambient (mean ± SD). On 13 August 2022 the researchers collected organic-horizon soil from three plots per array, combining three cores per plot after removing surface litter. After gently shaking roots, they separated adhering rhizosphere material from the remaining bulk soil. Table 1 gives nine plot samples per treatment, with three independently treated arrays per group. Extractable ammonium nitrogen in bulk soil averaged 3.8 ± 0.7 µg N/g soil in ambient arrays and 6.9 ± 1.1 in enriched arrays (means ± SE). Table 1 reports P &lt; 0.001 for the treatment across fractions and P = 0.24 for its interaction with soil fraction. Bulk-soil microbial biomass carbon averaged 695 ± 62 µg C/g soil in ambient arrays and 969 ± 79 in enriched arrays (means ± SE). Table 1 reports P = 0.02 for the treatment across soil fractions and P = 0.36 for the interaction. The p-values in Table 1 test the overall CO₂ treatment and its interaction with soil fraction. The reported bulk-soil means describe the measured fraction. The ammonium pool is a concentration. In the separate 28-day assay the paper reports a significant increase in net mineralization only for the August rhizosphere comparison.

## Findings

### F1: The forest CO₂ experiment measured ammonium and microbial biomass in separated bulk soil

minor / open / confirmed; issue key: bifor-temperate-forest-bulk-soil.

Rumeau and colleagues compared three forest arrays supplied with elevated atmospheric carbon dioxide and three ambient-air arrays at BIFoR FACE in central England. The arrays were in a mature oak-dominated temperate forest. In the sixth growing season, daytime enrichment averaged 135 ± 24 ppm above ambient (mean ± SD). On 13 August 2022 the researchers collected organic-horizon soil from three plots per array, combining three cores per plot after removing surface litter. After gently shaking roots, they separated adhering rhizosphere material from the remaining bulk soil. Table 1 gives nine plot samples per treatment, with three independently treated arrays per group. Extractable ammonium nitrogen in bulk soil averaged 3.8 ± 0.7 µg N/g soil in ambient arrays and 6.9 ± 1.1 in enriched arrays (means ± SE). Table 1 reports P &lt; 0.001 for the treatment across fractions and P = 0.24 for its interaction with soil fraction. Bulk-soil microbial biomass carbon averaged 695 ± 62 µg C/g soil in ambient arrays and 969 ± 79 in enriched arrays (means ± SE). Table 1 reports P = 0.02 for the treatment across soil fractions and P = 0.36 for the interaction. The p-values in Table 1 test the overall CO₂ treatment and its interaction with soil fraction. The reported bulk-soil means describe the measured fraction. The ammonium pool is a concentration. In the separate 28-day assay the paper reports a significant increase in net mineralization only for the August rhizosphere comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the bulk-soil ammonium and microbial biomass carbon measurements from the forest CO₂ experiment.

- Verify the number of FACE arrays, the achieved enrichment, sampling date, organic horizon, within-array subsamples and operational bulk-soil definition.
- Read the bulk-soil columns for ammonium and microbial biomass carbon. Check the standard errors and distinguish the whole-model treatment test from a fraction-specific comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml; Native identity and source attestation | supports | The study explicitly separated bulk from root-adhering soil in a mature temperate oak forest. The organic horizon examined in England is a field example of the named soil compartment. |
| E2 | https://doi.org/10.1016/j.soilbio.2024.109537; Sections 2.1–2.3, field arrays, soil collection and fraction separation. | supports | Three arrays per treatment received ambient or elevated CO₂. Remaining soil after the rhizosphere separation was identified as bulk soil. |
| E3 | https://doi.org/10.1016/j.soilbio.2024.109537; Section 3.1, Table 1, bulk soil columns and ANOVA columns; section 3.2.1 for the separate mineralization analysis. | supports | Table 1 reports ammonium nitrogen and microbial biomass carbon as pools with means and standard errors. |

## Limits And Additional Notes

- The p-values in Table 1 test the overall CO₂ treatment and its interaction with soil fraction. The reported bulk-soil means describe the measured fraction. The ammonium pool is a concentration. In the separate 28-day assay the paper reports a significant increase in net mineralization only for the August rhizosphere comparison.
- Measurements in one organic horizon and growing season do not establish persistence across seasons, deeper soil or other forests. The GOLD count of 127 organism assertions has a separate source.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T122718Z-bifor-temperate-forest-bulk-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Higher ammonium and microbial biomass carbon in temperate forest bulk soil
  under elevated atmospheric CO₂
started_at: '2026-12-16T12:25:19.783259Z'
finished_at: '2026-12-16T12:27:18.315839Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original experimental design, operational separation
    of soil compartments, and the treatment means and ANOVA columns in Table 1. Checked
    the existing large-gap graph and native record identity.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In August of the sixth enrichment season, bulk soil from the elevated-CO₂
  forest arrays contained more extractable ammonium nitrogen and microbial biomass
  carbon on average than bulk soil from ambient-air arrays.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    sha256: 8ca98214963c33188eb24c2107cf803e609af4bdcd463dc8f6ad6ca2be4ac903
    role: target
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
targets:
- target_id: habitatmech:GOLD.452b64e218
  label: temperate forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
scope:
  description: Rumeau and colleagues compared three forest arrays supplied with elevated
    atmospheric carbon dioxide and three ambient-air arrays at BIFoR FACE in central
    England. The arrays were in a mature oak-dominated temperate forest. In the sixth
    growing season, daytime enrichment averaged 135 ± 24 ppm above ambient (mean ±
    SD). On 13 August 2022 the researchers collected organic-horizon soil from three
    plots per array, combining three cores per plot after removing surface litter.
    After gently shaking roots, they separated adhering rhizosphere material from
    the remaining bulk soil. Table 1 gives nine plot samples per treatment, with three
    independently treated arrays per group.
  selection: The study explicitly separated bulk from root-adhering soil in a mature
    temperate oak forest. The organic horizon examined in England is a field example
    of the named soil compartment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.452b64e218
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  locator: Native identity and source attestation
  summary: The study explicitly separated bulk from root-adhering soil in a mature
    temperate oak forest. The organic horizon examined in England is a field example
    of the named soil compartment.
  snapshot_sha256: 8ca98214963c33188eb24c2107cf803e609af4bdcd463dc8f6ad6ca2be4ac903
  accessed_at: '2026-12-16T12:27:18.315839Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2024.109537
  locator: Sections 2.1–2.3, field arrays, soil collection and fraction separation.
  summary: Three arrays per treatment received ambient or elevated CO₂. Remaining
    soil after the rhizosphere separation was identified as bulk soil.
  snapshot_sha256: 3d16719633ccc2ed8c5d4b387b5555a461e40a3c3d6c4851c61dd536a87b7407
  accessed_at: '2026-12-16T12:27:18.315839Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2024.109537
  locator: Section 3.1, Table 1, bulk soil columns and ANOVA columns; section 3.2.1
    for the separate mineralization analysis.
  summary: Table 1 reports ammonium nitrogen and microbial biomass carbon as pools
    with means and standard errors.
  snapshot_sha256: 3d16719633ccc2ed8c5d4b387b5555a461e40a3c3d6c4851c61dd536a87b7407
  accessed_at: '2026-12-16T12:27:18.315839Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/bifor-temperate-forest-bulk-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/bifor-temperate-forest-bulk-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/bifor-temperate-forest-bulk-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Free-air CO₂ enrichment, ammonium nitrogen and microbial biomass carbon in
    temperate forest bulk soil
  outcome: supported
  summary: Rumeau and colleagues compared three forest arrays supplied with elevated
    atmospheric carbon dioxide and three ambient-air arrays at BIFoR FACE in central
    England. The arrays were in a mature oak-dominated temperate forest. In the sixth
    growing season, daytime enrichment averaged 135 ± 24 ppm above ambient (mean ±
    SD). On 13 August 2022 the researchers collected organic-horizon soil from three
    plots per array, combining three cores per plot after removing surface litter.
    After gently shaking roots, they separated adhering rhizosphere material from
    the remaining bulk soil. Table 1 gives nine plot samples per treatment, with three
    independently treated arrays per group. Extractable ammonium nitrogen in bulk
    soil averaged 3.8 ± 0.7 µg N/g soil in ambient arrays and 6.9 ± 1.1 in enriched
    arrays (means ± SE). Table 1 reports P < 0.001 for the treatment across fractions
    and P = 0.24 for its interaction with soil fraction. Bulk-soil microbial biomass
    carbon averaged 695 ± 62 µg C/g soil in ambient arrays and 969 ± 79 in enriched
    arrays (means ± SE). Table 1 reports P = 0.02 for the treatment across soil fractions
    and P = 0.36 for the interaction. The p-values in Table 1 test the overall CO₂
    treatment and its interaction with soil fraction. The reported bulk-soil means
    describe the measured fraction. The ammonium pool is a concentration. In the separate
    28-day assay the paper reports a significant increase in net mineralization only
    for the August rhizosphere comparison.
  target_ids:
  - habitatmech:GOLD.452b64e218
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: bifor-temperate-forest-bulk-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest CO₂ experiment measured ammonium and microbial biomass in separated
    bulk soil
  description: Rumeau and colleagues compared three forest arrays supplied with elevated
    atmospheric carbon dioxide and three ambient-air arrays at BIFoR FACE in central
    England. The arrays were in a mature oak-dominated temperate forest. In the sixth
    growing season, daytime enrichment averaged 135 ± 24 ppm above ambient (mean ±
    SD). On 13 August 2022 the researchers collected organic-horizon soil from three
    plots per array, combining three cores per plot after removing surface litter.
    After gently shaking roots, they separated adhering rhizosphere material from
    the remaining bulk soil. Table 1 gives nine plot samples per treatment, with three
    independently treated arrays per group. Extractable ammonium nitrogen in bulk
    soil averaged 3.8 ± 0.7 µg N/g soil in ambient arrays and 6.9 ± 1.1 in enriched
    arrays (means ± SE). Table 1 reports P < 0.001 for the treatment across fractions
    and P = 0.24 for its interaction with soil fraction. Bulk-soil microbial biomass
    carbon averaged 695 ± 62 µg C/g soil in ambient arrays and 969 ± 79 in enriched
    arrays (means ± SE). Table 1 reports P = 0.02 for the treatment across soil fractions
    and P = 0.36 for the interaction. The p-values in Table 1 test the overall CO₂
    treatment and its interaction with soil fraction. The reported bulk-soil means
    describe the measured fraction. The ammonium pool is a concentration. In the separate
    28-day assay the paper reports a significant increase in net mineralization only
    for the August rhizosphere comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the bulk-soil ammonium and microbial biomass carbon measurements
    from the forest CO₂ experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the number of FACE arrays, the achieved enrichment, sampling date, organic
    horizon, within-array subsamples and operational bulk-soil definition.
  - Read the bulk-soil columns for ammonium and microbial biomass carbon. Check the
    standard errors and distinguish the whole-model treatment test from a fraction-specific
    comparison.
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
limitations:
- The p-values in Table 1 test the overall CO₂ treatment and its interaction with
  soil fraction. The reported bulk-soil means describe the measured fraction. The
  ammonium pool is a concentration. In the separate 28-day assay the paper reports
  a significant increase in net mineralization only for the August rhizosphere comparison.
- Measurements in one organic horizon and growing season do not establish persistence
  across seasons, deeper soil or other forests. The GOLD count of 127 organism assertions
  has a separate source.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: The earlier review covered the existing canopy-gap mechanism. The
    free-air enrichment experiment supplies a different exposure and a measured bulk-soil
    nitrogen pool.
```
