# Organic carbon accumulation and density fractions in Morteratsch glacier forefield soil

- Review: 20261217T060201Z-morteratsch-forefield-soil-organic-matter
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:59:57.221378Z
- Finished UTC: 2026-12-17T06:02:01.318417Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soils on roughly 140-year-old surfaces at Morteratsch contained about 1–5.5 kg organic carbon per square metre. Material denser than 2 g/cm³ held about 15% of the carbon and 35–40% of the nitrogen in those soils.

## Scope And Provenance

Soils developing on surfaces exposed by the Morteratsch glacier in the Upper Engadine, Switzerland.

Selection: The investigators located their study between the retreating glacier and the terminal moraines deposited in the 1850s. The native habitat describes soils developing along that kind of chronosequence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 82d5986b49235eb5d8f3767381f1b94bf6e6fd17.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c5545d6102 | data/habitats/terrestrial/forefield_soil.yaml | generated | proglacial forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon stocks and density fractions across a glacier forefield soil age sequence

evidence: supported. Targets: habitatmech:GOLD.c5545d6102.

The sampled soils lay in the Morteratsch glacier forefield inside the terminal moraines left in the 1850s. The chronosequence extended from newly exposed surfaces to soils about 140 years old. Egli and colleagues estimated carbon accumulation at 7–36 g C/m²/year across the forefield. Soils on surfaces exposed for about 140 years held roughly 1–5.5 kg C/m². The rates derive from a comparison of soils of different ages. Organic matter in the youngest soils was concentrated in material lighter than 1.6 g/cm³. At about 140 years, the fraction denser than 2 g/cm³ held about 15% of total soil organic carbon and 35–40% of total soil nitrogen.

## Findings

### F1: Dated Morteratsch forefield soils show changes in carbon stocks and organic matter fractions

minor / open / confirmed; issue key: morteratsch-forefield-soil-organic-matter.

The sampled soils lay in the Morteratsch glacier forefield inside the terminal moraines left in the 1850s. The chronosequence extended from newly exposed surfaces to soils about 140 years old. Egli and colleagues estimated carbon accumulation at 7–36 g C/m²/year across the forefield. Soils on surfaces exposed for about 140 years held roughly 1–5.5 kg C/m². The rates derive from a comparison of soils of different ages. Organic matter in the youngest soils was concentrated in material lighter than 1.6 g/cm³. At about 140 years, the fraction denser than 2 g/cm³ held about 15% of total soil organic carbon and 35–40% of total soil nitrogen.

## Recommended Actions And Acceptance Checks

### ACT1

Add the dated soil comparison, estimated stock and rate ranges and dense-fraction carbon and nitrogen shares.

- Verify the study limits, surface age, stock and rate units.
- Check the density thresholds and the separate carbon and nitrogen shares in older soils.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forefield_soil.yaml; Native identity and source attestation | supports | The investigators located their study between the retreating glacier and the terminal moraines deposited in the 1850s. The native habitat describes soils developing along that kind of chronosequence. |
| E2 | https://doi.org/10.1016/j.catena.2010.05.001; Publisher Study area and Conclusions, author abstract and Figure 1 location | supports | The sampled soils lay in the Morteratsch glacier forefield inside the terminal moraines left in the 1850s. The chronosequence extended from newly exposed surfaces to soils about 140 years old. |
| E3 | https://doi.org/10.1016/j.catena.2010.05.001; Author abstract and publisher Conclusions, accumulation estimates and 140-year soil carbon stocks | supports | Egli and colleagues estimated carbon accumulation at 7–36 g C/m²/year across the forefield. Soils on surfaces exposed for about 140 years held roughly 1–5.5 kg C/m². The rates derive from a comparison of soils of different ages. |
| E4 | https://doi.org/10.1016/j.catena.2010.05.001; Author abstract, light and dense soil fractions at the young and old ends of the chronosequence | supports | Organic matter in the youngest soils was concentrated in material lighter than 1.6 g/cm³. At about 140 years, the fraction denser than 2 g/cm³ held about 15% of total soil organic carbon and 35–40% of total soil nitrogen. |

## Limits And Additional Notes

- Soils on different dated surfaces provide a space-for-time comparison. Accumulation estimates do not measure continuous fluxes or repeated changes in an individual profile.
- Density fractionation supports an operational division of soil organic matter. Residence time and mineral binding rates were not measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T060201Z-morteratsch-forefield-soil-organic-matter
kind: record
repository: CultureBotAI/HabitatMech
title: Organic carbon accumulation and density fractions in Morteratsch glacier forefield
  soil
started_at: '2026-12-17T05:59:57.221378Z'
finished_at: '2026-12-17T06:02:01.318417Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher’s Study area, Soil organic matter abundance,
    Discussion and Conclusions, and the University of Zurich author abstract. Checked
    the age range, boundary, areal stock and rate units and both density cutoffs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soils on roughly 140-year-old surfaces at Morteratsch contained about 1–5.5
  kg organic carbon per square metre. Material denser than 2 g/cm³ held about 15%
  of the carbon and 35–40% of the nitrogen in those soils.
source:
  git_revision: 82d5986b49235eb5d8f3767381f1b94bf6e6fd17
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forefield_soil.yaml
    sha256: 99d6f3b7e1a258d03edc9cd044c93f08ead91f767ce372b6525dad0b9c1f8290
    role: target
  - path: reviews/structured/20261215T221344Z-damma-forefield-soil-clipping/review.yaml
    sha256: 3a8fec04a0b64427ad5e2821ec02250450795282dc473dc27dfd6f5c878de7b2
    role: context
targets:
- target_id: habitatmech:GOLD.c5545d6102
  label: proglacial forefield soil
  path: data/habitats/terrestrial/forefield_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
scope:
  description: Soils developing on surfaces exposed by the Morteratsch glacier in
    the Upper Engadine, Switzerland.
  selection: The investigators located their study between the retreating glacier
    and the terminal moraines deposited in the 1850s. The native habitat describes
    soils developing along that kind of chronosequence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c5545d6102
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forefield_soil.yaml
  locator: Native identity and source attestation
  summary: The investigators located their study between the retreating glacier and
    the terminal moraines deposited in the 1850s. The native habitat describes soils
    developing along that kind of chronosequence.
  snapshot_sha256: 99d6f3b7e1a258d03edc9cd044c93f08ead91f767ce372b6525dad0b9c1f8290
  accessed_at: '2026-12-17T06:02:01.318417Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2010.05.001
  locator: Publisher Study area and Conclusions, author abstract and Figure 1 location
  summary: The sampled soils lay in the Morteratsch glacier forefield inside the terminal
    moraines left in the 1850s. The chronosequence extended from newly exposed surfaces
    to soils about 140 years old.
  snapshot_sha256: 8b012581a9704276b7c0d6edf53931d8ca95d815017523d3e1cb649c0abc9362
  accessed_at: '2026-12-17T06:02:01.318417Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2010.05.001
  locator: Author abstract and publisher Conclusions, accumulation estimates and 140-year
    soil carbon stocks
  summary: Egli and colleagues estimated carbon accumulation at 7–36 g C/m²/year across
    the forefield. Soils on surfaces exposed for about 140 years held roughly 1–5.5
    kg C/m². The rates derive from a comparison of soils of different ages.
  snapshot_sha256: 8b012581a9704276b7c0d6edf53931d8ca95d815017523d3e1cb649c0abc9362
  accessed_at: '2026-12-17T06:02:01.318417Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2010.05.001
  locator: Author abstract, light and dense soil fractions at the young and old ends
    of the chronosequence
  summary: Organic matter in the youngest soils was concentrated in material lighter
    than 1.6 g/cm³. At about 140 years, the fraction denser than 2 g/cm³ held about
    15% of total soil organic carbon and 35–40% of total soil nitrogen.
  snapshot_sha256: 8b012581a9704276b7c0d6edf53931d8ca95d815017523d3e1cb649c0abc9362
  accessed_at: '2026-12-17T06:02:01.318417Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forefield_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/morteratsch-forefield-soil-organic-matter/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/morteratsch-forefield-soil-organic-matter/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/morteratsch-forefield-soil-organic-matter/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon stocks and density fractions across a glacier forefield soil age sequence
  outcome: supported
  summary: The sampled soils lay in the Morteratsch glacier forefield inside the terminal
    moraines left in the 1850s. The chronosequence extended from newly exposed surfaces
    to soils about 140 years old. Egli and colleagues estimated carbon accumulation
    at 7–36 g C/m²/year across the forefield. Soils on surfaces exposed for about
    140 years held roughly 1–5.5 kg C/m². The rates derive from a comparison of soils
    of different ages. Organic matter in the youngest soils was concentrated in material
    lighter than 1.6 g/cm³. At about 140 years, the fraction denser than 2 g/cm³ held
    about 15% of total soil organic carbon and 35–40% of total soil nitrogen.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: morteratsch-forefield-soil-organic-matter
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Dated Morteratsch forefield soils show changes in carbon stocks and organic
    matter fractions
  description: The sampled soils lay in the Morteratsch glacier forefield inside the
    terminal moraines left in the 1850s. The chronosequence extended from newly exposed
    surfaces to soils about 140 years old. Egli and colleagues estimated carbon accumulation
    at 7–36 g C/m²/year across the forefield. Soils on surfaces exposed for about
    140 years held roughly 1–5.5 kg C/m². The rates derive from a comparison of soils
    of different ages. Organic matter in the youngest soils was concentrated in material
    lighter than 1.6 g/cm³. At about 140 years, the fraction denser than 2 g/cm³ held
    about 15% of total soil organic carbon and 35–40% of total soil nitrogen.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c5545d6102
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the dated soil comparison, estimated stock and rate ranges and
    dense-fraction carbon and nitrogen shares.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the study limits, surface age, stock and rate units.
  - Check the density thresholds and the separate carbon and nitrogen shares in older
    soils.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
limitations:
- Soils on different dated surfaces provide a space-for-time comparison. Accumulation
  estimates do not measure continuous fluxes or repeated changes in an individual
  profile.
- Density fractionation supports an operational division of soil organic matter. Residence
  time and mineral binding rates were not measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T221344Z-damma-forefield-soil-clipping
  relationship: The Damma study measures soil carbon dioxide efflux in clipped plots.
    Morteratsch provides independent soil carbon stock and density fraction measurements
    at known exposure ages.
```
