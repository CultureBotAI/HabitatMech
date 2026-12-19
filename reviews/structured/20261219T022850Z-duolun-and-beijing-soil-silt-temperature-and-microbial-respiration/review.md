# Warming increased microbial respiration in silt separated from grassland and forest soils

- Review: 20261219T022850Z-duolun-and-beijing-soil-silt-temperature-and-microbial-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:20:19.960830Z
- Finished UTC: 2026-12-19T02:28:50.271349Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Between 5 and 30 °C, first-cycle mean carbon dioxide production rose from approximately 2.5 to 24 µg CO₂-C per gram of fraction organic carbon per hour for grassland silt and from approximately 2.3 to 20 for forest silt. The authors fitted temperature sensitivity to repeated measurements of gas production.

## Scope And Provenance

Ding et al. isolated 2–50 µm silt from a 0–20 cm grassland composite at Duolun and a forest composite at the Beijing Forest Ecosystem Research Station. Each isolated fraction meets the definition of silt. The source soils give independent material examples for the GOLD silt record. Headspace CO₂-C rates are blank-corrected and normalized by organic carbon in the fraction and elapsed time. The experiment had one field composite per source and measured laboratory respiration. It did not establish a replicated ecosystem contrast, partition source carbon isotopically or measure field flux.

Selection: Ding et al. isolated 2–50 µm silt from a 0–20 cm grassland composite at Duolun and a forest composite at the Beijing Forest Ecosystem Research Station. Each isolated fraction meets the definition of silt. The source soils give independent material examples for the GOLD silt record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 684680895d642dbf0b1ed1b78564d6c615b02e3d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000016 | data/habitats/terrestrial/silt.yaml | generated | silt |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000016 | The native validation passed. |
| overlay | passed | True | ENVO:01000016 | The native validation passed. |
| strict | passed | True | ENVO:01000016 | The native validation passed. |

## Scientific And Domain Assessments

### Warming increased microbial respiration in silt separated from grassland and forest soils

evidence: supported. Targets: ENVO:01000016.

Table 1. The Duolun 2–50 µm fraction contained 30.9 g organic C per kg of separated silt. It accounted for 28.0% of soil mass and 40.0% of the original soil organic carbon. Forty 0–20 cm cores were pooled at the grassland station. Table 1. The forest 2–50 µm fraction contained 17.4 g organic C per kg of separated silt. It accounted for 35.1% of soil mass and 20.8% of the original soil organic carbon. Forty 0–20 cm cores were pooled at the Beijing forest station. Figure 2A. Across 5 to 30 °C, first-cycle mean CO₂-C production rose from approximately 2.5 to 24 µg per g of grassland silt organic C per hour. Values are read from the observed red squares and average both temperature directions. The fitted exponential over the range had R² = 0.98 and P &lt; 0.001. Each point summarizes four flasks. Figure 2D. Across 5 to 30 °C, first-cycle mean CO₂-C production rose from approximately 2.3 to 20 µg per g of forest silt organic C per hour. These red-square means summarize four flasks, with SD. The fitted exponential over the range had R² = 0.96 and P = 0.001. Table 2. The grassland silt response had fitted Q10 of 2.41 ± 0.05, 2.45 ± 0.06 and 2.51 ± 0.02 in successive temperature cycles, mean ± SD across four flasks. First-cycle silt and sand shared a comparison letter. The authors used the full-range exponential fit in Equation 3. Table 2. Forest silt Q10 was 2.32 ± 0.08, 2.13 ± 0.08 and 2.23 ± 0.05 in successive cycles, mean ± SD across four flasks. Forest silt and sand shared a letter in cycle two. The across-cycle mean pools 12 flask-cycle estimates from one field composite. The published correction concerns the separate interval calculation in Equation 4.

## Findings

### F1: The silt studies omit a measured microbial respiration response to temperature

minor / open / confirmed; issue key: duolun-and-beijing-soil-silt-temperature-and-microbial-respiration.

The three studies concern mechanical behavior, cementation and field carbon stocks. The laboratory experiment measures respiration of the separated silt materials across assigned temperatures.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured response of microbial respiration to temperature in two soil-derived silts.

- Preserve the existing three silt graphs, owner and GOLD material attestation.
- Keep the fitted Q10 and the graph-read means in their own units.
- Preserve the number of field composites, flask replication and shared comparison letters.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:01000016; Native particulate material silt. | supports | Ding et al. isolated 2–50 µm silt from a 0–20 cm grassland composite at Duolun and a forest composite at the Beijing Forest Ecosystem Research Station. Each isolated fraction meets the definition of silt. The source soils give independent material examples for the GOLD silt record. |
| E2 | DOI:10.1371/journal.pone.0095348; Ding et al., source, Tables 1–2 and Figure 2. | supports | Between 5 and 30 °C, first-cycle mean carbon dioxide production rose from approximately 2.5 to 24 µg CO₂-C per gram of fraction organic carbon per hour for grassland silt and from approximately 2.3 to 20 for forest silt. The authors fitted temperature sensitivity to repeated measurements of gas production. |
| E3 | DOI:10.1371/journal.pone.0095348; Published Figure 2A and D, first-cycle silt means and fitted relationships. | supports | Forty field cores were pooled once per site. Four flasks per fraction supplied repeated measurements in three temperature cycles beginning on days 9, 47 and 100 of a 107-day experiment. The separated particles received a fresh soil suspension. Figure 2 averages the warming and cooling rates at each temperature and plots SD across four flasks. |
| E4 | DOI:10.1371/journal.pone.0103801; Correction to Materials and Methods, Equation 4. | supports | The interval sensitivity uses a ratio of rates. Table 2 instead uses Equation 3, from the full-range fitted curve. |
| E5 | reviews/structured/20261218T062105Z-versailles-bare-fallow-soil-silt-and-organic-carbon/review.yaml; Versailles bare-fallow silt organic carbon. | supports | The published carbon-stock series and this laboratory microbial respiration measurement address distinct endpoints. |

## Limits And Additional Notes

- Headspace CO₂-C rates are blank-corrected and normalized by organic carbon in the fraction and elapsed time. The experiment had one field composite per source and measured laboratory respiration. It did not establish a replicated ecosystem contrast, partition source carbon isotopically or measure field flux.
- Forty field cores were pooled once per site. Four flasks per fraction supplied repeated measurements in three temperature cycles beginning on days 9, 47 and 100 of a 107-day experiment. The separated particles received a fresh soil suspension. Figure 2 averages the warming and cooling rates at each temperature and plots SD across four flasks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T022850Z-duolun-and-beijing-soil-silt-temperature-and-microbial-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Warming increased microbial respiration in silt separated from grassland and
  forest soils
started_at: '2026-12-19T02:20:19.960830Z'
finished_at: '2026-12-19T02:28:50.271349Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two independent readers checked first-cycle silt symbols, the
    Table 2 means and SD, replication and the published correction against the original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Between 5 and 30 °C, first-cycle mean carbon dioxide production rose from
  approximately 2.5 to 24 µg CO₂-C per gram of fraction organic carbon per hour for
  grassland silt and from approximately 2.3 to 20 for forest silt. The authors fitted
  temperature sensitivity to repeated measurements of gas production.
source:
  git_revision: 684680895d642dbf0b1ed1b78564d6c615b02e3d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/silt.yaml
    sha256: 8f48b310f2413327e2eafd545d723dcb20eb278e1872834468c450c6b4cb9041
    role: target
  - path: reviews/structured/20261218T062105Z-versailles-bare-fallow-soil-silt-and-organic-carbon/review.yaml
    sha256: 4f43d9096e400a85eec698684960a6412d8046b89d2968e8b1abde1d49dc678b
    role: context
targets:
- target_id: ENVO:01000016
  label: silt
  path: data/habitats/terrestrial/silt.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
scope:
  description: Ding et al. isolated 2–50 µm silt from a 0–20 cm grassland composite
    at Duolun and a forest composite at the Beijing Forest Ecosystem Research Station.
    Each isolated fraction meets the definition of silt. The source soils give independent
    material examples for the GOLD silt record. Headspace CO₂-C rates are blank-corrected
    and normalized by organic carbon in the fraction and elapsed time. The experiment
    had one field composite per source and measured laboratory respiration. It did
    not establish a replicated ecosystem contrast, partition source carbon isotopically
    or measure field flux.
  selection: Ding et al. isolated 2–50 µm silt from a 0–20 cm grassland composite
    at Duolun and a forest composite at the Beijing Forest Ecosystem Research Station.
    Each isolated fraction meets the definition of silt. The source soils give independent
    material examples for the GOLD silt record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000016
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:01000016
  locator: Native particulate material silt.
  summary: Ding et al. isolated 2–50 µm silt from a 0–20 cm grassland composite at
    Duolun and a forest composite at the Beijing Forest Ecosystem Research Station.
    Each isolated fraction meets the definition of silt. The source soils give independent
    material examples for the GOLD silt record.
  snapshot_sha256: 8f48b310f2413327e2eafd545d723dcb20eb278e1872834468c450c6b4cb9041
  accessed_at: '2026-12-19T02:28:50.271349Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0095348
  locator: Ding et al., source, Tables 1–2 and Figure 2.
  summary: Between 5 and 30 °C, first-cycle mean carbon dioxide production rose from
    approximately 2.5 to 24 µg CO₂-C per gram of fraction organic carbon per hour
    for grassland silt and from approximately 2.3 to 20 for forest silt. The authors
    fitted temperature sensitivity to repeated measurements of gas production.
  snapshot_sha256: be859695dd321be41951f6420ca5693c9889f8436ad9a0b8d632fc10d0207425
  accessed_at: '2026-12-19T02:28:50.271349Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0095348
  locator: Published Figure 2A and D, first-cycle silt means and fitted relationships.
  summary: Forty field cores were pooled once per site. Four flasks per fraction supplied
    repeated measurements in three temperature cycles beginning on days 9, 47 and
    100 of a 107-day experiment. The separated particles received a fresh soil suspension.
    Figure 2 averages the warming and cooling rates at each temperature and plots
    SD across four flasks.
  snapshot_sha256: db8bd11e33c336b3c7f38b7d1b81aadd73d7d3f29294c71528ba5cbcc3306761
  accessed_at: '2026-12-19T02:28:50.271349Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0103801
  locator: Correction to Materials and Methods, Equation 4.
  summary: The interval sensitivity uses a ratio of rates. Table 2 instead uses Equation
    3, from the full-range fitted curve.
  snapshot_sha256: d29e811bf3124d479a586dc7fe60933ac434dbcf105952979d4f268861349f2f
  accessed_at: '2026-12-19T02:28:50.271349Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T062105Z-versailles-bare-fallow-soil-silt-and-organic-carbon/review.yaml
  locator: Versailles bare-fallow silt organic carbon.
  summary: The published carbon-stock series and this laboratory microbial respiration
    measurement address distinct endpoints.
  snapshot_sha256: 4f43d9096e400a85eec698684960a6412d8046b89d2968e8b1abde1d49dc678b
  accessed_at: '2026-12-19T02:28:50.271349Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/silt.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/duolun-and-beijing-soil-silt-temperature-and-microbial-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/duolun-and-beijing-soil-silt-temperature-and-microbial-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/duolun-and-beijing-soil-silt-temperature-and-microbial-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Warming increased microbial respiration in silt separated from grassland
    and forest soils
  outcome: supported
  summary: Table 1. The Duolun 2–50 µm fraction contained 30.9 g organic C per kg
    of separated silt. It accounted for 28.0% of soil mass and 40.0% of the original
    soil organic carbon. Forty 0–20 cm cores were pooled at the grassland station.
    Table 1. The forest 2–50 µm fraction contained 17.4 g organic C per kg of separated
    silt. It accounted for 35.1% of soil mass and 20.8% of the original soil organic
    carbon. Forty 0–20 cm cores were pooled at the Beijing forest station. Figure
    2A. Across 5 to 30 °C, first-cycle mean CO₂-C production rose from approximately
    2.5 to 24 µg per g of grassland silt organic C per hour. Values are read from
    the observed red squares and average both temperature directions. The fitted exponential
    over the range had R² = 0.98 and P < 0.001. Each point summarizes four flasks.
    Figure 2D. Across 5 to 30 °C, first-cycle mean CO₂-C production rose from approximately
    2.3 to 20 µg per g of forest silt organic C per hour. These red-square means summarize
    four flasks, with SD. The fitted exponential over the range had R² = 0.96 and
    P = 0.001. Table 2. The grassland silt response had fitted Q10 of 2.41 ± 0.05,
    2.45 ± 0.06 and 2.51 ± 0.02 in successive temperature cycles, mean ± SD across
    four flasks. First-cycle silt and sand shared a comparison letter. The authors
    used the full-range exponential fit in Equation 3. Table 2. Forest silt Q10 was
    2.32 ± 0.08, 2.13 ± 0.08 and 2.23 ± 0.05 in successive cycles, mean ± SD across
    four flasks. Forest silt and sand shared a letter in cycle two. The across-cycle
    mean pools 12 flask-cycle estimates from one field composite. The published correction
    concerns the separate interval calculation in Equation 4.
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: duolun-and-beijing-soil-silt-temperature-and-microbial-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The silt studies omit a measured microbial respiration response to temperature
  description: The three studies concern mechanical behavior, cementation and field
    carbon stocks. The laboratory experiment measures respiration of the separated
    silt materials across assigned temperatures.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured response of microbial respiration to temperature in
    two soil-derived silts.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing three silt graphs, owner and GOLD material attestation.
  - Keep the fitted Q10 and the graph-read means in their own units.
  - Preserve the number of field composites, flask replication and shared comparison
    letters.
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
limitations:
- Headspace CO₂-C rates are blank-corrected and normalized by organic carbon in the
  fraction and elapsed time. The experiment had one field composite per source and
  measured laboratory respiration. It did not establish a replicated ecosystem contrast,
  partition source carbon isotopically or measure field flux.
- Forty field cores were pooled once per site. Four flasks per fraction supplied repeated
  measurements in three temperature cycles beginning on days 9, 47 and 100 of a 107-day
  experiment. The separated particles received a fresh soil suspension. Figure 2 averages
  the warming and cooling rates at each temperature and plots SD across four flasks.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T062105Z-versailles-bare-fallow-soil-silt-and-organic-carbon
  relationship: The Versailles material study tracked a field carbon stock. The new
    controlled experiment measured microbial respiratory flux from different soil-derived
    silt.
```
