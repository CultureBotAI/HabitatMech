# Seasonal soil moisture and respiration in reciprocal rainforest and rubber-plantation mesocosms

- Review: 20261218T020522Z-xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:03:11.487825Z
- Finished UTC: 2026-12-18T02:05:22.465916Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil mesocosms in the rubber plantation were wetter than those in the rainforest in both seasons. Across the experiment, wetter soil was associated with higher efflux in the dry season and lower efflux in the rainy season.

## Scope And Provenance

Root-excluded bulk soil in the two stands of Xishuangbanna Tropical Botanical Garden.

Selection: Root-excluded bulk soil in the two stands of Xishuangbanna Tropical Botanical Garden.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3be395d2b17bcde3f86b4e8bd056a62efe04691a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4a93adc46e | data/habitats/terrestrial/bulk_soil__72bc946c.yaml | generated | botanical garden bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal soil moisture and respiration in reciprocal rainforest and rubber-plantation mesocosms

evidence: supported. Targets: habitatmech:GOLD.4a93adc46e.

Five plots per stand held root-excluded mesocosms with soils and litters from a rainforest and a rubber plantation in Xishuangbanna Tropical Botanical Garden. Soil moisture at 5 cm and chamber CO₂ efflux were measured during four visits. Soil moisture averaged 21.49 at the rainforest site and 24.63 at the rubber plantation (P = 0.001). Table 3 labels moisture as v/w. The site means pool soil origins and litter treatments. Rainy-season readings averaged 42.38 at the rainforest site and 47.60 at the rubber plantation (P &lt; 0.001), on the same v/w scale. Across dry-season observations, the Pearson correlation between moisture and soil CO₂ efflux was 0.52 (P &lt; 0.01). This coefficient pools sites and treatments. Across rainy-season observations, the corresponding correlation was −0.29 (0.01 &lt; P &lt; 0.05). The pooled result does not isolate a response to added water.

## Findings

### F1: Seasonal soil moisture and respiration in reciprocal rainforest and rubber-plantation mesocosms

minor / open / confirmed; issue key: xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration.

Five plots per stand held root-excluded mesocosms with soils and litters from a rainforest and a rubber plantation in Xishuangbanna Tropical Botanical Garden. Soil moisture at 5 cm and chamber CO₂ efflux were measured during four visits. Soil moisture averaged 21.49 at the rainforest site and 24.63 at the rubber plantation (P = 0.001). Table 3 labels moisture as v/w. The site means pool soil origins and litter treatments. Rainy-season readings averaged 42.38 at the rainforest site and 47.60 at the rubber plantation (P &lt; 0.001), on the same v/w scale. Across dry-season observations, the Pearson correlation between moisture and soil CO₂ efflux was 0.52 (P &lt; 0.01). This coefficient pools sites and treatments. Across rainy-season observations, the corresponding correlation was −0.29 (0.01 &lt; P &lt; 0.05). The pooled result does not isolate a response to added water.

## Recommended Actions And Acceptance Checks

### ACT1

Record seasonal soil moisture differences and the direction of the two season-specific respiration correlations.

- Verify the seasonal directions, denominators, original data scale and significance levels.
- Check regenerated records and all edge references.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__72bc946c.yaml; Native identity and source attestation | supports | Root-excluded bulk soil in the two stands of Xishuangbanna Tropical Botanical Garden. |
| E2 | https://doi.org/10.1016/j.agrformet.2021.108623; Methods §§2.1–2.2 | supports | Five plots per stand held root-excluded mesocosms with soils and litters from a rainforest and a rubber plantation in Xishuangbanna Tropical Botanical Garden. Soil moisture at 5 cm and chamber CO₂ efflux were measured during four visits. |
| E3 | https://doi.org/10.1016/j.agrformet.2021.108623; Table 3, dry-season moisture | supports | Soil moisture averaged 21.49 at the rainforest site and 24.63 at the rubber plantation (P = 0.001). Table 3 labels moisture as v/w. The site means pool soil origins and litter treatments. |
| E4 | https://doi.org/10.1016/j.agrformet.2021.108623; Table 3, rainy-season moisture | supports | Rainy-season readings averaged 42.38 at the rainforest site and 47.60 at the rubber plantation (P &lt; 0.001), on the same v/w scale. |
| E5 | https://doi.org/10.1016/j.agrformet.2021.108623; Table 4, dry-season moisture | supports | Across dry-season observations, the Pearson correlation between moisture and soil CO₂ efflux was 0.52 (P &lt; 0.01). This coefficient pools sites and treatments. |
| E6 | https://doi.org/10.1016/j.agrformet.2021.108623; Table 4, rainy-season moisture | supports | Across rainy-season observations, the corresponding correlation was −0.29 (0.01 &lt; P &lt; 0.05). The pooled result does not isolate a response to added water. |

## Limits And Additional Notes

- One rainforest stand and one plantation were sampled. Site effects include other differences between the two stands.
- The moisture correlations pool treatments within seasons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T020522Z-xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal soil moisture and respiration in reciprocal rainforest and rubber-plantation
  mesocosms
started_at: '2026-12-18T02:03:11.487825Z'
finished_at: '2026-12-18T02:05:22.465916Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the moisture columns of Tables 3 and 4 from the institutionally
    archived journal PDF and verified study location and units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil mesocosms in the rubber plantation were wetter than those in the rainforest
  in both seasons. Across the experiment, wetter soil was associated with higher efflux
  in the dry season and lower efflux in the rainy season.
source:
  git_revision: 3be395d2b17bcde3f86b4e8bd056a62efe04691a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
    sha256: 862543fcad6fc4ed4fe659b8855c094e5a70082813ccee73150770006fd68ae9
    role: target
  - path: reviews/structured/20261216T114757Z-xishuangbanna-botanical-bulk-soil/review.yaml
    sha256: c11526f44ca00605d7d8d09726f8c366072ffc2d900af3d1661cd7b0cb298099
    role: context
targets:
- target_id: habitatmech:GOLD.4a93adc46e
  label: botanical garden bulk soil
  path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
scope:
  description: Root-excluded bulk soil in the two stands of Xishuangbanna Tropical
    Botanical Garden.
  selection: Root-excluded bulk soil in the two stands of Xishuangbanna Tropical Botanical
    Garden.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4a93adc46e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  locator: Native identity and source attestation
  summary: Root-excluded bulk soil in the two stands of Xishuangbanna Tropical Botanical
    Garden.
  snapshot_sha256: 862543fcad6fc4ed4fe659b8855c094e5a70082813ccee73150770006fd68ae9
  accessed_at: '2026-12-18T02:05:22.465916Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2021.108623
  locator: Methods §§2.1–2.2
  summary: Five plots per stand held root-excluded mesocosms with soils and litters
    from a rainforest and a rubber plantation in Xishuangbanna Tropical Botanical
    Garden. Soil moisture at 5 cm and chamber CO₂ efflux were measured during four
    visits.
  snapshot_sha256: 56f689b7c222ab12b7ba94a8f4659453c8f4fe1a3eadedf58f66a7997590ac0d
  accessed_at: '2026-12-18T02:05:22.465916Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2021.108623
  locator: Table 3, dry-season moisture
  summary: Soil moisture averaged 21.49 at the rainforest site and 24.63 at the rubber
    plantation (P = 0.001). Table 3 labels moisture as v/w. The site means pool soil
    origins and litter treatments.
  snapshot_sha256: 56f689b7c222ab12b7ba94a8f4659453c8f4fe1a3eadedf58f66a7997590ac0d
  accessed_at: '2026-12-18T02:05:22.465916Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2021.108623
  locator: Table 3, rainy-season moisture
  summary: Rainy-season readings averaged 42.38 at the rainforest site and 47.60 at
    the rubber plantation (P < 0.001), on the same v/w scale.
  snapshot_sha256: 56f689b7c222ab12b7ba94a8f4659453c8f4fe1a3eadedf58f66a7997590ac0d
  accessed_at: '2026-12-18T02:05:22.465916Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2021.108623
  locator: Table 4, dry-season moisture
  summary: Across dry-season observations, the Pearson correlation between moisture
    and soil CO₂ efflux was 0.52 (P < 0.01). This coefficient pools sites and treatments.
  snapshot_sha256: 56f689b7c222ab12b7ba94a8f4659453c8f4fe1a3eadedf58f66a7997590ac0d
  accessed_at: '2026-12-18T02:05:22.465916Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.agrformet.2021.108623
  locator: Table 4, rainy-season moisture
  summary: Across rainy-season observations, the corresponding correlation was −0.29
    (0.01 < P < 0.05). The pooled result does not isolate a response to added water.
  snapshot_sha256: 56f689b7c222ab12b7ba94a8f4659453c8f4fe1a3eadedf58f66a7997590ac0d
  accessed_at: '2026-12-18T02:05:22.465916Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal soil moisture and respiration in reciprocal rainforest and rubber-plantation
    mesocosms
  outcome: supported
  summary: Five plots per stand held root-excluded mesocosms with soils and litters
    from a rainforest and a rubber plantation in Xishuangbanna Tropical Botanical
    Garden. Soil moisture at 5 cm and chamber CO₂ efflux were measured during four
    visits. Soil moisture averaged 21.49 at the rainforest site and 24.63 at the rubber
    plantation (P = 0.001). Table 3 labels moisture as v/w. The site means pool soil
    origins and litter treatments. Rainy-season readings averaged 42.38 at the rainforest
    site and 47.60 at the rubber plantation (P < 0.001), on the same v/w scale. Across
    dry-season observations, the Pearson correlation between moisture and soil CO₂
    efflux was 0.52 (P < 0.01). This coefficient pools sites and treatments. Across
    rainy-season observations, the corresponding correlation was −0.29 (0.01 < P <
    0.05). The pooled result does not isolate a response to added water.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: xishuangbanna-botanical-bulk-soil-seasonal-moisture-and-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Seasonal soil moisture and respiration in reciprocal rainforest and rubber-plantation
    mesocosms
  description: Five plots per stand held root-excluded mesocosms with soils and litters
    from a rainforest and a rubber plantation in Xishuangbanna Tropical Botanical
    Garden. Soil moisture at 5 cm and chamber CO₂ efflux were measured during four
    visits. Soil moisture averaged 21.49 at the rainforest site and 24.63 at the rubber
    plantation (P = 0.001). Table 3 labels moisture as v/w. The site means pool soil
    origins and litter treatments. Rainy-season readings averaged 42.38 at the rainforest
    site and 47.60 at the rubber plantation (P < 0.001), on the same v/w scale. Across
    dry-season observations, the Pearson correlation between moisture and soil CO₂
    efflux was 0.52 (P < 0.01). This coefficient pools sites and treatments. Across
    rainy-season observations, the corresponding correlation was −0.29 (0.01 < P <
    0.05). The pooled result does not isolate a response to added water.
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
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record seasonal soil moisture differences and the direction of the
    two season-specific respiration correlations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the seasonal directions, denominators, original data scale and significance
    levels.
  - Check regenerated records and all edge references.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
limitations:
- One rainforest stand and one plantation were sampled. Site effects include other
  differences between the two stands.
- The moisture correlations pool treatments within seasons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T114757Z-xishuangbanna-botanical-bulk-soil
  relationship: The same experiment supplied the prior litter contrast in one stand.
    The new endpoints compare locations and report correlations across the full experiment.
```
