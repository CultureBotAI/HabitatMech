# Arylsulfatase activity and bacterial communities in soil adhering to potato tubers at Castletownroche

- Review: 20261217T113245Z-castletownroche-potato-tuber-soil-sulfur
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:30:23.719317Z
- Finished UTC: 2026-12-17T11:32:45.458232Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil attached to potato tubers had lower potential arylsulfatase activity than root-adhering soil in both Irish fields. The bacterial community differed detectably between tuber and root soil in one field and between tuber and nearby bulk soil in the other.

## Scope And Provenance

Within-field observational contrasts between tuber-adhering, root-adhering and nearby bulk soil at plant senescence.

Selection: The native GOLD path ends in Stem tuber &gt; Soil, and its definition identifies soil surrounding or adhering to an underground stem tuber. The Irish study sampled soil firmly attached to field-grown potato tubers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9a51abfd257431490688be003df5cd5c87ed7718.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.61fa6361ee | data/habitats/host_associated/soil__ecf8b046.yaml | generated | stem tuber-associated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |

## Scientific And Domain Assessments

### Potato soil compartment, potential arylsulfatase activity and the bacterial community

evidence: supported. Targets: habitatmech:GOLD.61fa6361ee.

On 6 September 2019, Voulgari and Schmalenberger sampled four randomly selected senescing potato plants of each of two cultivars in adjacent sandy-loam fields at Castletownroche, County Cork. Shaking removed loose soil. Brushing the tubers recovered firmly adhering soil. Each field also supplied soil brushed from roots and nearby bulk soil sampled within 1 m of the plants. Kerr’s Pink and Rooster occupied separate fields with different pH, phosphorus, potassium and available sulfur. Table 1 gives potential arylsulfatase activity as µg p-nitrophenol released per g soil per hour (mean ± SE). For tuber, root and bulk soil, respectively, Kerr’s Pink had 111.00 ± 8.90, 156.78 ± 17.49 and 110.00 ± 6.43. Rooster had 189.22 ± 4.27, 220.08 ± 9.97 and 206.28 ± 7.77. Root and tuber means differed within both fields in the LSD comparison at P &lt; 0.05. Tuber and bulk means shared a letter in each field. Using Bray–Curtis dissimilarity, the authors detected a difference in bacterial community composition between tuber and root soil in the Kerr’s Pink field (pairwise P = 0.0425). The comparison between tuber and bulk soil gave P = 0.215. In the Rooster field, the tuber–root comparison gave P = 0.292 and the tuber–bulk comparison gave P = 0.0425.

## Findings

### F1: Irish potato field soils show compartment-specific arylsulfatase activity and differences in bacterial community composition

minor / open / confirmed; issue key: castletownroche-potato-tuber-soil-sulfur.

On 6 September 2019, Voulgari and Schmalenberger sampled four randomly selected senescing potato plants of each of two cultivars in adjacent sandy-loam fields at Castletownroche, County Cork. Shaking removed loose soil. Brushing the tubers recovered firmly adhering soil. Each field also supplied soil brushed from roots and nearby bulk soil sampled within 1 m of the plants. Kerr’s Pink and Rooster occupied separate fields with different pH, phosphorus, potassium and available sulfur. Table 1 gives potential arylsulfatase activity as µg p-nitrophenol released per g soil per hour (mean ± SE). For tuber, root and bulk soil, respectively, Kerr’s Pink had 111.00 ± 8.90, 156.78 ± 17.49 and 110.00 ± 6.43. Rooster had 189.22 ± 4.27, 220.08 ± 9.97 and 206.28 ± 7.77. Root and tuber means differed within both fields in the LSD comparison at P &lt; 0.05. Tuber and bulk means shared a letter in each field. Using Bray–Curtis dissimilarity, the authors detected a difference in bacterial community composition between tuber and root soil in the Kerr’s Pink field (pairwise P = 0.0425). The comparison between tuber and bulk soil gave P = 0.215. In the Rooster field, the tuber–root comparison gave P = 0.292 and the tuber–bulk comparison gave P = 0.0425.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured arylsulfatase activity and bacterial community comparisons in soil adhering to potato tubers.

- Verify soil collection, the two fields, units, standard errors and within-field comparison groups against the journal article.
- Check the assay and the bacterial community as distinct endpoints, including the differing tuber–root and tuber–bulk comparisons across fields.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/soil__ecf8b046.yaml; Native identity and source attestation | supports | The native GOLD path ends in Stem tuber &gt; Soil, and its definition identifies soil surrounding or adhering to an underground stem tuber. The Irish study sampled soil firmly attached to field-grown potato tubers. |
| E2 | https://doi.org/10.1016/j.pedobi.2024.150935; Section 2.1, locations, fields and collection of tuber, root and bulk soils | supports | On 6 September 2019, Voulgari and Schmalenberger sampled four randomly selected senescing potato plants of each of two cultivars in adjacent sandy-loam fields at Castletownroche, County Cork. Shaking removed loose soil. Brushing the tubers recovered firmly adhering soil. Each field also supplied soil brushed from roots and nearby bulk soil sampled within 1 m of the plants. Kerr’s Pink and Rooster occupied separate fields with different pH, phosphorus, potassium and available sulfur. |
| E3 | https://doi.org/10.1016/j.pedobi.2024.150935; Sections 2.2 and 3.1 and Table 1, enzyme activity and within-field LSD groups | supports | Table 1 gives potential arylsulfatase activity as µg p-nitrophenol released per g soil per hour (mean ± SE). For tuber, root and bulk soil, respectively, Kerr’s Pink had 111.00 ± 8.90, 156.78 ± 17.49 and 110.00 ± 6.43. Rooster had 189.22 ± 4.27, 220.08 ± 9.97 and 206.28 ± 7.77. Root and tuber means differed within both fields in the LSD comparison at P &lt; 0.05. Tuber and bulk means shared a letter in each field. |
| E4 | https://doi.org/10.1016/j.pedobi.2024.150935; Sections 2.3 and 3.2, Figure 2 and pairwise comparisons of bacterial community composition | supports | Using Bray–Curtis dissimilarity, the authors detected a difference in bacterial community composition between tuber and root soil in the Kerr’s Pink field (pairwise P = 0.0425). The comparison between tuber and bulk soil gave P = 0.215. In the Rooster field, the tuber–root comparison gave P = 0.292 and the tuber–bulk comparison gave P = 0.0425. |

## Limits And Additional Notes

- Each cultivar occupied one field, and the field chemistries differed. The comparison within each field was observational. The design cannot separate cultivar effects from field effects.
- Arylsulfatase activity was measured on sampled soil under assay conditions. The study supplies no in situ sulfur mineralization flux, plant sulfur uptake measurement or assignment of the measured activity to a particular microbial population.
- One tuber soil sample was excluded from community sequencing analysis because it yielded few usable reads. Sequence-based community composition and potential enzyme activity are distinct outcomes, and their associations with soil location do not demonstrate mediation. Four plants were selected per field. Table 1 does not separately report the number of independent enzyme determinations for each entry.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T113245Z-castletownroche-potato-tuber-soil-sulfur
kind: record
repository: CultureBotAI/HabitatMech
title: Arylsulfatase activity and bacterial communities in soil adhering to potato
  tubers at Castletownroche
started_at: '2026-12-17T11:30:23.719317Z'
finished_at: '2026-12-17T11:32:45.458232Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published tables, field design and community comparisons.
    A second reader verified the field sampling, Table 1 enzyme means, units, uncertainties
    and comparison groups from the published article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil attached to potato tubers had lower potential arylsulfatase activity
  than root-adhering soil in both Irish fields. The bacterial community differed detectably
  between tuber and root soil in one field and between tuber and nearby bulk soil
  in the other.
source:
  git_revision: 9a51abfd257431490688be003df5cd5c87ed7718
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__ecf8b046.yaml
    sha256: ae4bfe815a9057e428fb4f666ab5b40ff0c68f397c32d4fcabdcf46eb4e82687
    role: target
  - path: reviews/structured/20261216T141112Z-belgian-potato-tuber-adhering-soil/review.yaml
    sha256: 039ef9120df8da241a8f13f94f51a1febc12e448430aecfea01a1f0ca855610b
    role: context
targets:
- target_id: habitatmech:GOLD.61fa6361ee
  label: stem tuber-associated soil
  path: data/habitats/host_associated/soil__ecf8b046.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
scope:
  description: Within-field observational contrasts between tuber-adhering, root-adhering
    and nearby bulk soil at plant senescence.
  selection: The native GOLD path ends in Stem tuber > Soil, and its definition identifies
    soil surrounding or adhering to an underground stem tuber. The Irish study sampled
    soil firmly attached to field-grown potato tubers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.61fa6361ee
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/soil__ecf8b046.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path ends in Stem tuber > Soil, and its definition identifies
    soil surrounding or adhering to an underground stem tuber. The Irish study sampled
    soil firmly attached to field-grown potato tubers.
  snapshot_sha256: ae4bfe815a9057e428fb4f666ab5b40ff0c68f397c32d4fcabdcf46eb4e82687
  accessed_at: '2026-12-17T11:32:45.458232Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.pedobi.2024.150935
  locator: Section 2.1, locations, fields and collection of tuber, root and bulk soils
  summary: On 6 September 2019, Voulgari and Schmalenberger sampled four randomly
    selected senescing potato plants of each of two cultivars in adjacent sandy-loam
    fields at Castletownroche, County Cork. Shaking removed loose soil. Brushing the
    tubers recovered firmly adhering soil. Each field also supplied soil brushed from
    roots and nearby bulk soil sampled within 1 m of the plants. Kerr’s Pink and Rooster
    occupied separate fields with different pH, phosphorus, potassium and available
    sulfur.
  snapshot_sha256: a208a5716851ceea8a9512081f21ef6ac52c4a3498d546ffa227f3d3515068fd
  accessed_at: '2026-12-17T11:32:45.458232Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.pedobi.2024.150935
  locator: Sections 2.2 and 3.1 and Table 1, enzyme activity and within-field LSD
    groups
  summary: Table 1 gives potential arylsulfatase activity as µg p-nitrophenol released
    per g soil per hour (mean ± SE). For tuber, root and bulk soil, respectively,
    Kerr’s Pink had 111.00 ± 8.90, 156.78 ± 17.49 and 110.00 ± 6.43. Rooster had 189.22
    ± 4.27, 220.08 ± 9.97 and 206.28 ± 7.77. Root and tuber means differed within
    both fields in the LSD comparison at P < 0.05. Tuber and bulk means shared a letter
    in each field.
  snapshot_sha256: a208a5716851ceea8a9512081f21ef6ac52c4a3498d546ffa227f3d3515068fd
  accessed_at: '2026-12-17T11:32:45.458232Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.pedobi.2024.150935
  locator: Sections 2.3 and 3.2, Figure 2 and pairwise comparisons of bacterial community
    composition
  summary: Using Bray–Curtis dissimilarity, the authors detected a difference in bacterial
    community composition between tuber and root soil in the Kerr’s Pink field (pairwise
    P = 0.0425). The comparison between tuber and bulk soil gave P = 0.215. In the
    Rooster field, the tuber–root comparison gave P = 0.292 and the tuber–bulk comparison
    gave P = 0.0425.
  snapshot_sha256: a208a5716851ceea8a9512081f21ef6ac52c4a3498d546ffa227f3d3515068fd
  accessed_at: '2026-12-17T11:32:45.458232Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__ecf8b046.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/castletownroche-potato-tuber-soil-sulfur/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/castletownroche-potato-tuber-soil-sulfur/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/castletownroche-potato-tuber-soil-sulfur/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Potato soil compartment, potential arylsulfatase activity and the bacterial
    community
  outcome: supported
  summary: On 6 September 2019, Voulgari and Schmalenberger sampled four randomly
    selected senescing potato plants of each of two cultivars in adjacent sandy-loam
    fields at Castletownroche, County Cork. Shaking removed loose soil. Brushing the
    tubers recovered firmly adhering soil. Each field also supplied soil brushed from
    roots and nearby bulk soil sampled within 1 m of the plants. Kerr’s Pink and Rooster
    occupied separate fields with different pH, phosphorus, potassium and available
    sulfur. Table 1 gives potential arylsulfatase activity as µg p-nitrophenol released
    per g soil per hour (mean ± SE). For tuber, root and bulk soil, respectively,
    Kerr’s Pink had 111.00 ± 8.90, 156.78 ± 17.49 and 110.00 ± 6.43. Rooster had 189.22
    ± 4.27, 220.08 ± 9.97 and 206.28 ± 7.77. Root and tuber means differed within
    both fields in the LSD comparison at P < 0.05. Tuber and bulk means shared a letter
    in each field. Using Bray–Curtis dissimilarity, the authors detected a difference
    in bacterial community composition between tuber and root soil in the Kerr’s Pink
    field (pairwise P = 0.0425). The comparison between tuber and bulk soil gave P
    = 0.215. In the Rooster field, the tuber–root comparison gave P = 0.292 and the
    tuber–bulk comparison gave P = 0.0425.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: castletownroche-potato-tuber-soil-sulfur
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Irish potato field soils show compartment-specific arylsulfatase activity
    and differences in bacterial community composition
  description: On 6 September 2019, Voulgari and Schmalenberger sampled four randomly
    selected senescing potato plants of each of two cultivars in adjacent sandy-loam
    fields at Castletownroche, County Cork. Shaking removed loose soil. Brushing the
    tubers recovered firmly adhering soil. Each field also supplied soil brushed from
    roots and nearby bulk soil sampled within 1 m of the plants. Kerr’s Pink and Rooster
    occupied separate fields with different pH, phosphorus, potassium and available
    sulfur. Table 1 gives potential arylsulfatase activity as µg p-nitrophenol released
    per g soil per hour (mean ± SE). For tuber, root and bulk soil, respectively,
    Kerr’s Pink had 111.00 ± 8.90, 156.78 ± 17.49 and 110.00 ± 6.43. Rooster had 189.22
    ± 4.27, 220.08 ± 9.97 and 206.28 ± 7.77. Root and tuber means differed within
    both fields in the LSD comparison at P < 0.05. Tuber and bulk means shared a letter
    in each field. Using Bray–Curtis dissimilarity, the authors detected a difference
    in bacterial community composition between tuber and root soil in the Kerr’s Pink
    field (pairwise P = 0.0425). The comparison between tuber and bulk soil gave P
    = 0.215. In the Rooster field, the tuber–root comparison gave P = 0.292 and the
    tuber–bulk comparison gave P = 0.0425.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured arylsulfatase activity and bacterial community comparisons
    in soil adhering to potato tubers.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify soil collection, the two fields, units, standard errors and within-field
    comparison groups against the journal article.
  - Check the assay and the bacterial community as distinct endpoints, including the
    differing tuber–root and tuber–bulk comparisons across fields.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
limitations:
- Each cultivar occupied one field, and the field chemistries differed. The comparison
  within each field was observational. The design cannot separate cultivar effects
  from field effects.
- Arylsulfatase activity was measured on sampled soil under assay conditions. The
  study supplies no in situ sulfur mineralization flux, plant sulfur uptake measurement
  or assignment of the measured activity to a particular microbial population.
- One tuber soil sample was excluded from community sequencing analysis because it
  yielded few usable reads. Sequence-based community composition and potential enzyme
  activity are distinct outcomes, and their associations with soil location do not
  demonstrate mediation. Four plants were selected per field. Table 1 does not separately
  report the number of independent enzyme determinations for each entry.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T141112Z-belgian-potato-tuber-adhering-soil
  relationship: follows_up
```
