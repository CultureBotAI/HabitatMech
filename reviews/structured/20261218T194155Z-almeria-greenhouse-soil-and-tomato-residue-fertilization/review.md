# Seasonal soil chemistry after tomato residue incorporation or mineral fertilization in Almería greenhouse plots

- Review: 20261218T194155Z-almeria-greenhouse-soil-and-tomato-residue-fertilization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T19:38:50.138693Z
- Finished UTC: 2026-12-18T19:41:55.457396Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Plot means for extractable potassium varied with fertilizer source and sampling stage. At the start of the third crop, residue plots had more extractable potassium and estimated organic matter than plots receiving inorganic fertilizer. Phosphorus and paste electrical conductivity showed no detected differences between the two fertilized arms at the plotted dates.

## Scope And Provenance

Castillo-Díaz et al. studied a mixture of gully soil and sand at the UAL–ANECOOP Experimental Farm in Almería. This cultivated greenhouse soil is an independent example of ENVO:00005780. The native record carries a GOLD greenhouse-soil attestation and a PREGO taxon attestation.

Selection: Castillo-Díaz et al. studied a mixture of gully soil and sand at the UAL–ANECOOP Experimental Farm in Almería. This cultivated greenhouse soil is an independent example of ENVO:00005780. The native record carries a GOLD greenhouse-soil attestation and a PREGO taxon attestation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b7098e5cf1c4b9892f7580faae78d86741b079ca.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005780 | data/habitats/terrestrial/greenhouse_soil.yaml | generated | greenhouse soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005780 | The native validation passed. |
| overlay | passed | True | ENVO:00005780 | The native validation passed. |
| strict | passed | True | ENVO:00005780 | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal soil chemistry after tomato residue incorporation or mineral fertilization in Almería greenhouse plots

evidence: supported. Targets: ENVO:00005780.

The UAL–ANECOOP Experimental Farm in Almería, Spain, grew three consecutive winter tomato crops in the same greenhouse during 2015–2018. The rooting soil contained sand mixed with gully soil. Physicochemical observations concern composite soil samples along each plot row. Three treatments compared conventional inorganic fertilization during cropping, residue from the previous tomato crop incorporated before summer solarization at 3.5 kg/m², and water alone. All plots underwent solarization. The field design had four plots per arm. Soil chemistry used three 40-m² plots per fertilized arm and one 20-m² water-only plot. The three positions sampled in each plot were composited. The 20–30 cm depth refers to residue incorporation. Figure 6 plots mean ammonium-acetate extractable K in mg/kg soil, with SD for the fertilized arms. In residue versus inorganic soil, respectively, the first September means were about 570 versus 225 (P=.0220), then 240 versus 455 the following April (P=.0114). The second September was about 610 versus 290 (P=.0058). The second April difference was inconclusive (P=.0511). The third September means were about 1,010 versus 375 (P=.0055). Tests compare fertilized arms at each date. Figure 6 shows estimated soil organic matter at the start of season three of about 1.07% with residue versus 0.74% with inorganic fertilizer (P=.0186). The authors multiplied measured oxidizable organic carbon by 1.724 to estimate organic matter. The two comparison arms already had different numerical starting values, approximately 1.03% and 0.87% (P=.2225). The figure ends at the start of season three. Figure 6 shows estimated saturated hydraulic conductivity of approximately 25 versus 40 mm/h at the first September and 50 versus 62 mm/h at the third September for residue versus inorganic plots (P=.0241 and .0484). The Saxton–Rawls model estimated conductivity from the measured particle fractions and estimated soil organic matter. Infiltration and saturated hydraulic flux were not measured in this comparison. Figure 6 compares bicarbonate-extractable soil phosphorus in mg/kg between fertilized arms at each of six plotted dates. At the start of season three, residue and inorganic soil means were approximately 89 versus 85 mg/kg (P=.6877). The six printed between-arm P values all exceeded .05. The saturated-paste electrical conductivity was measured using a conductivity meter. At the start of season three it was about 1.9 versus 1.2 dS/m in residue versus inorganic soil (Figure 6, P=.2968). None of the six date-specific comparisons shown detected a difference between the two fertilized arms. The separate water-only line in the figure describes one plot.

## Findings

### F1: Seasonal soil chemistry under crop-residue reuse lacks direct evidence on this greenhouse soil record

minor / open / confirmed; issue key: almeria-greenhouse-soil-and-tomato-residue-fertilization.

The preceding studies test different interventions. This greenhouse compared crop residues with inorganic nutrient application at multiple dates under common solarization.

## Recommended Actions And Acceptance Checks

### ACT1

Add the greenhouse fertilizer comparison and its measured and modeled soil endpoints.

- Retain all three previous graphs and their histories.
- Keep three plots per fertilizer separate from the single water-only plot and the dates of the within-date tests.
- Distinguish directly measured soil paste conductivity from model-derived hydraulic conductivity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005780; Native greenhouse soil record with GOLD and PREGO attestations. | supports | Castillo-Díaz et al. studied a mixture of gully soil and sand at the UAL–ANECOOP Experimental Farm in Almería. This cultivated greenhouse soil is an independent example of ENVO:00005780. The native record carries a GOLD greenhouse-soil attestation and a PREGO taxon attestation. |
| E2 | DOI:10.3390/ijerph182111544; Castillo-Díaz et al. (2021), sections 2.2, 2.3.3, 3.3 and Figure 6. | supports | Plot means for extractable potassium varied with fertilizer source and sampling stage. At the start of the third crop, residue plots had more extractable potassium and estimated organic matter than plots receiving inorganic fertilizer. Phosphorus and paste electrical conductivity showed no detected differences between the two fertilized arms at the plotted dates. One greenhouse was followed over three seasons. Physicochemical assays used three plots per fertilized arm and one water-only plot. Three shovel samples along each plot row formed one composite. The study reports four plots per treatment overall. All plots underwent summer solarization. The Methods do not describe random treatment allocation or give a soil collection depth. |
| E3 | DOI:10.3390/ijerph182111544; Original Figure 6, six labeled panels and six dates. | supports | Figure 6 plots mean ammonium-acetate extractable K in mg/kg soil, with SD for the fertilized arms. In residue versus inorganic soil, respectively, the first September means were about 570 versus 225 (P=.0220), then 240 versus 455 the following April (P=.0114). The second September was about 610 versus 290 (P=.0058). The second April difference was inconclusive (P=.0511). The third September means were about 1,010 versus 375 (P=.0055). Tests compare fertilized arms at each date. Figure 6 shows estimated saturated hydraulic conductivity of approximately 25 versus 40 mm/h at the first September and 50 versus 62 mm/h at the third September for residue versus inorganic plots (P=.0241 and .0484). The Saxton–Rawls model estimated conductivity from the measured particle fractions and estimated soil organic matter. Infiltration and saturated hydraulic flux were not measured in this comparison. |
| E4 | reviews/structured/20261217T021009Z-almeria-greenhouse-soil-temperature/review.yaml; Almería film-cover and soil-temperature review. | supports | Castillo-Díaz et al. studied a mixture of gully soil and sand at the UAL–ANECOOP Experimental Farm in Almería. This cultivated greenhouse soil is an independent example of ENVO:00005780. The native record carries a GOLD greenhouse-soil attestation and a PREGO taxon attestation. |

## Limits And Additional Notes

- One greenhouse was followed over three seasons. Physicochemical assays used three plots per fertilized arm and one water-only plot. Three shovel samples along each plot row formed one composite. The study reports four plots per treatment overall. All plots underwent summer solarization. The Methods do not describe random treatment allocation or give a soil collection depth.
- Six dates are displayed in Figure 6 although seven soil collection dates are described. Numeric chart means are approximate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T194155Z-almeria-greenhouse-soil-and-tomato-residue-fertilization
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal soil chemistry after tomato residue incorporation or mineral fertilization
  in Almería greenhouse plots
started_at: '2026-12-18T19:38:50.138693Z'
finished_at: '2026-12-18T19:41:55.457396Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original, inspected Figure 6 and checked sampling units,
    period, direct assays and calculation separately with a second reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Plot means for extractable potassium varied with fertilizer source and sampling
  stage. At the start of the third crop, residue plots had more extractable potassium
  and estimated organic matter than plots receiving inorganic fertilizer. Phosphorus
  and paste electrical conductivity showed no detected differences between the two
  fertilized arms at the plotted dates.
source:
  git_revision: b7098e5cf1c4b9892f7580faae78d86741b079ca
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/greenhouse_soil.yaml
    sha256: 2e7c8ec15bf3b270cb0aaf9e691b5879df4b843ce1d3d99e355695c4ca379376
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T021009Z-almeria-greenhouse-soil-temperature/review.yaml
    sha256: d36f61ecf010df11c47fc928a5ce788e6a4bb64d2d3aa295db142d5e37ce8c3d
    role: context
targets:
- target_id: ENVO:00005780
  label: greenhouse soil
  path: data/habitats/terrestrial/greenhouse_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/greenhouse_soil.yaml
    role: Authoritative study graph
scope:
  description: Castillo-Díaz et al. studied a mixture of gully soil and sand at the
    UAL–ANECOOP Experimental Farm in Almería. This cultivated greenhouse soil is an
    independent example of ENVO:00005780. The native record carries a GOLD greenhouse-soil
    attestation and a PREGO taxon attestation.
  selection: Castillo-Díaz et al. studied a mixture of gully soil and sand at the
    UAL–ANECOOP Experimental Farm in Almería. This cultivated greenhouse soil is an
    independent example of ENVO:00005780. The native record carries a GOLD greenhouse-soil
    attestation and a PREGO taxon attestation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005780
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005780
  locator: Native greenhouse soil record with GOLD and PREGO attestations.
  summary: Castillo-Díaz et al. studied a mixture of gully soil and sand at the UAL–ANECOOP
    Experimental Farm in Almería. This cultivated greenhouse soil is an independent
    example of ENVO:00005780. The native record carries a GOLD greenhouse-soil attestation
    and a PREGO taxon attestation.
  snapshot_sha256: 2e7c8ec15bf3b270cb0aaf9e691b5879df4b843ce1d3d99e355695c4ca379376
  accessed_at: '2026-12-18T19:41:55.457396Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/ijerph182111544
  locator: Castillo-Díaz et al. (2021), sections 2.2, 2.3.3, 3.3 and Figure 6.
  summary: Plot means for extractable potassium varied with fertilizer source and
    sampling stage. At the start of the third crop, residue plots had more extractable
    potassium and estimated organic matter than plots receiving inorganic fertilizer.
    Phosphorus and paste electrical conductivity showed no detected differences between
    the two fertilized arms at the plotted dates. One greenhouse was followed over
    three seasons. Physicochemical assays used three plots per fertilized arm and
    one water-only plot. Three shovel samples along each plot row formed one composite.
    The study reports four plots per treatment overall. All plots underwent summer
    solarization. The Methods do not describe random treatment allocation or give
    a soil collection depth.
  snapshot_sha256: eeaa6316be8c34d8c91ed07cef513f778f87846387c261e1afcede9a42d06c2f
  accessed_at: '2026-12-18T19:41:55.457396Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/ijerph182111544
  locator: Original Figure 6, six labeled panels and six dates.
  summary: Figure 6 plots mean ammonium-acetate extractable K in mg/kg soil, with
    SD for the fertilized arms. In residue versus inorganic soil, respectively, the
    first September means were about 570 versus 225 (P=.0220), then 240 versus 455
    the following April (P=.0114). The second September was about 610 versus 290 (P=.0058).
    The second April difference was inconclusive (P=.0511). The third September means
    were about 1,010 versus 375 (P=.0055). Tests compare fertilized arms at each date.
    Figure 6 shows estimated saturated hydraulic conductivity of approximately 25
    versus 40 mm/h at the first September and 50 versus 62 mm/h at the third September
    for residue versus inorganic plots (P=.0241 and .0484). The Saxton–Rawls model
    estimated conductivity from the measured particle fractions and estimated soil
    organic matter. Infiltration and saturated hydraulic flux were not measured in
    this comparison.
  snapshot_sha256: e0696e04a7dd78696d28d458d2ce339ec65e156e3c522dda6bb97e4ebb8333b6
  accessed_at: '2026-12-18T19:41:55.457396Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261217T021009Z-almeria-greenhouse-soil-temperature/review.yaml
  locator: Almería film-cover and soil-temperature review.
  summary: Castillo-Díaz et al. studied a mixture of gully soil and sand at the UAL–ANECOOP
    Experimental Farm in Almería. This cultivated greenhouse soil is an independent
    example of ENVO:00005780. The native record carries a GOLD greenhouse-soil attestation
    and a PREGO taxon attestation.
  snapshot_sha256: d36f61ecf010df11c47fc928a5ce788e6a4bb64d2d3aa295db142d5e37ce8c3d
  accessed_at: '2026-12-18T19:41:55.457396Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/greenhouse_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005780
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/almeria-greenhouse-soil-and-tomato-residue-fertilization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005780
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/almeria-greenhouse-soil-and-tomato-residue-fertilization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/almeria-greenhouse-soil-and-tomato-residue-fertilization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005780
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal soil chemistry after tomato residue incorporation or mineral fertilization
    in Almería greenhouse plots
  outcome: supported
  summary: The UAL–ANECOOP Experimental Farm in Almería, Spain, grew three consecutive
    winter tomato crops in the same greenhouse during 2015–2018. The rooting soil
    contained sand mixed with gully soil. Physicochemical observations concern composite
    soil samples along each plot row. Three treatments compared conventional inorganic
    fertilization during cropping, residue from the previous tomato crop incorporated
    before summer solarization at 3.5 kg/m², and water alone. All plots underwent
    solarization. The field design had four plots per arm. Soil chemistry used three
    40-m² plots per fertilized arm and one 20-m² water-only plot. The three positions
    sampled in each plot were composited. The 20–30 cm depth refers to residue incorporation.
    Figure 6 plots mean ammonium-acetate extractable K in mg/kg soil, with SD for
    the fertilized arms. In residue versus inorganic soil, respectively, the first
    September means were about 570 versus 225 (P=.0220), then 240 versus 455 the following
    April (P=.0114). The second September was about 610 versus 290 (P=.0058). The
    second April difference was inconclusive (P=.0511). The third September means
    were about 1,010 versus 375 (P=.0055). Tests compare fertilized arms at each date.
    Figure 6 shows estimated soil organic matter at the start of season three of about
    1.07% with residue versus 0.74% with inorganic fertilizer (P=.0186). The authors
    multiplied measured oxidizable organic carbon by 1.724 to estimate organic matter.
    The two comparison arms already had different numerical starting values, approximately
    1.03% and 0.87% (P=.2225). The figure ends at the start of season three. Figure
    6 shows estimated saturated hydraulic conductivity of approximately 25 versus
    40 mm/h at the first September and 50 versus 62 mm/h at the third September for
    residue versus inorganic plots (P=.0241 and .0484). The Saxton–Rawls model estimated
    conductivity from the measured particle fractions and estimated soil organic matter.
    Infiltration and saturated hydraulic flux were not measured in this comparison.
    Figure 6 compares bicarbonate-extractable soil phosphorus in mg/kg between fertilized
    arms at each of six plotted dates. At the start of season three, residue and inorganic
    soil means were approximately 89 versus 85 mg/kg (P=.6877). The six printed between-arm
    P values all exceeded .05. The saturated-paste electrical conductivity was measured
    using a conductivity meter. At the start of season three it was about 1.9 versus
    1.2 dS/m in residue versus inorganic soil (Figure 6, P=.2968). None of the six
    date-specific comparisons shown detected a difference between the two fertilized
    arms. The separate water-only line in the figure describes one plot.
  target_ids:
  - ENVO:00005780
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: almeria-greenhouse-soil-and-tomato-residue-fertilization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Seasonal soil chemistry under crop-residue reuse lacks direct evidence on
    this greenhouse soil record
  description: The preceding studies test different interventions. This greenhouse
    compared crop residues with inorganic nutrient application at multiple dates under
    common solarization.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/greenhouse_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the greenhouse fertilizer comparison and its measured and modeled
    soil endpoints.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all three previous graphs and their histories.
  - Keep three plots per fertilizer separate from the single water-only plot and the
    dates of the within-date tests.
  - Distinguish directly measured soil paste conductivity from model-derived hydraulic
    conductivity.
  target_ids:
  - ENVO:00005780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/greenhouse_soil.yaml
    role: Authoritative study graph
limitations:
- One greenhouse was followed over three seasons. Physicochemical assays used three
  plots per fertilized arm and one water-only plot. Three shovel samples along each
  plot row formed one composite. The study reports four plots per treatment overall.
  All plots underwent summer solarization. The Methods do not describe random treatment
  allocation or give a soil collection depth.
- Six dates are displayed in Figure 6 although seven soil collection dates are described.
  Numeric chart means are approximate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T021009Z-almeria-greenhouse-soil-temperature
  relationship: The earlier Almería review concerns field soil temperatures under
    film and by depth. The current experiment concerns repeated tomato-residue incorporation
    and soil chemistry.
```
