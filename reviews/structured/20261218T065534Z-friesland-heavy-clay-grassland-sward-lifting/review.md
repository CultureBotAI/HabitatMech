# Review sward lifting and physical soil responses in Dutch heavy-clay grassland

- Review: 20261218T065534Z-friesland-heavy-clay-grassland-sward-lifting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:53:55.864028Z
- Finished UTC: 2026-12-18T06:55:34.019107Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A single sward lifting lowered penetration resistance at 10–40 cm on three heavy-clay field visits. After 30 months, organic matter stocks were lower, and bulk density showed no detectable treatment difference at the three measured depths.

## Scope And Provenance

Site 2 in the northern Netherlands was a compacted permanent grassland on heavy marine clay. Its 0–30 cm soil contained 43% clay, 35% silt and 9% sand on a dry-matter basis. The grassland was 20 years old when the experiment began.

Selection: The frozen GOLD node 4228 places six organism assertions in Grasslands under Soil &gt; Clay. The Dutch field experiment independently identifies a 20-year-old permanent grassland on heavy clay. Previous studies of this owner measured responses to litter, crack geometry and a field atmospheric carbon dioxide gradient.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1885b99d5b2686166786e5db72132bb63c829841.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2b17b82ecc | data/habitats/terrestrial/clay_grassland_soil.yaml | generated | clay grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |

## Scientific And Domain Assessments

### Mechanical loosening and subsequent heavy-clay soil properties

evidence: supported. Targets: habitatmech:GOLD.2b17b82ecc.

Site 2 in the northern Netherlands was a compacted permanent grassland on heavy marine clay. Its 0–30 cm soil contained 43% clay, 35% silt and 9% sand on a dry-matter basis. The grassland was 20 years old when the experiment began. On 6 October 2015 the investigators assigned sward lifting and untreated control plots in five randomized complete blocks at the heavy-clay site. The 10 × 2.7 m plots were the experimental units. Lifting disturbed the 0–30 cm layer once. Section 3.1.2 and Figure 1 report lower penetration resistance across the 10–40 cm interval in the lifted plots on each valid heavy-clay visit at 13, 18 and 30 months (P &lt; 0.05). Ten random profiles per plot were measured at 1 cm increments and analyzed in 10 cm layers. Dry soil prevented reliable readings at seven months and a measurement error invalidated the 25-month heavy-clay profile. At 30 months, untreated and lifted dry bulk densities were 0.74 and 0.74 g/cm³ at 5–10 cm (P = 0.83), 1.06 and 1.12 at 15–20 cm (P = 0.17), and 1.14 and 1.10 at 25–30 cm (P = 0.45). The two undisturbed rings per layer and plot were averaged. Table 1 detected no difference at any sampled depth. Table 1 gives 362.8 and 348.4 Mg organic matter/ha in untreated and lifted plots at 0–30 cm after 30 months (P = 0.01). The authors measured organic matter by loss on ignition in samples from ten positions pooled per plot and 10 cm layer. They calculated stocks using control bulk densities for both treatments. The 0–30 cm total carbon stocks at 30 months were 157.2 and 149.2 Mg C/ha in untreated and lifted plots (P = 0.10, Table 1). The carbon assay was dry combustion. Stocks used the control soil bulk densities in both arms. The comparison did not reach the stated 0.05 threshold. At 10–20 cm, untreated and lifted plots had total soil nitrogen stocks of 6480 and 6044 kg N/ha at 30 months (P = 0.01, Section 3.1.1). At 0–30 cm the corresponding stocks were 16122 and 15509 kg N/ha (P = 0.34, Table 1). These endpoints use measured nitrogen concentrations and common control bulk densities. The full-depth stock difference does not measure a nitrogen export flux.

## Findings

### F1: Existing studies lack a controlled comparison of mechanical loosening in clay grassland

minor / open / confirmed; issue key: friesland-heavy-clay-grassland-sward-lifting.

A single sward lifting lowered penetration resistance at 10–40 cm on three heavy-clay field visits. After 30 months, organic matter stocks were lower, and bulk density showed no detectable treatment difference at the three measured depths.

## Recommended Actions And Acceptance Checks

### ACT1

Add the randomized heavy-clay sward-lifting comparison with plot-level resistance, density and soil stock outcomes.

- Preserve the three existing graphs, their history and the six organism assertions.
- Retain the valid heavy-clay penetrometer dates and measured density at each depth.
- Report plot units, depth-specific nitrogen results and the common soil-mass basis for stocks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.2b17b82ecc; Frozen clay grassland soil and the three earlier graphs | supports | The frozen GOLD node 4228 places six organism assertions in Grasslands under Soil &gt; Clay. The Dutch field experiment independently identifies a 20-year-old permanent grassland on heavy clay. Previous studies of this owner measured responses to litter, crack geometry and a field atmospheric carbon dioxide gradient. |
| E2 | DOI:10.1016/j.still.2019.104564; Sections 2.1–2.6 and 3.1.1–3.1.2, Table 1 and Figure 1 | supports | Site 2 in the northern Netherlands was a compacted permanent grassland on heavy marine clay. Its 0–30 cm soil contained 43% clay, 35% silt and 9% sand on a dry-matter basis. The grassland was 20 years old when the experiment began. On 6 October 2015 the investigators assigned sward lifting and untreated control plots in five randomized complete blocks at the heavy-clay site. The 10 × 2.7 m plots were the experimental units. Lifting disturbed the 0–30 cm layer once. Section 3.1.2 and Figure 1 report lower penetration resistance across the 10–40 cm interval in the lifted plots on each valid heavy-clay visit at 13, 18 and 30 months (P &lt; 0.05). Ten random profiles per plot were measured at 1 cm increments and analyzed in 10 cm layers. Dry soil prevented reliable readings at seven months and a measurement error invalidated the 25-month heavy-clay profile. At 30 months, untreated and lifted dry bulk densities were 0.74 and 0.74 g/cm³ at 5–10 cm (P = 0.83), 1.06 and 1.12 at 15–20 cm (P = 0.17), and 1.14 and 1.10 at 25–30 cm (P = 0.45). The two undisturbed rings per layer and plot were averaged. Table 1 detected no difference at any sampled depth. Table 1 gives 362.8 and 348.4 Mg organic matter/ha in untreated and lifted plots at 0–30 cm after 30 months (P = 0.01). The authors measured organic matter by loss on ignition in samples from ten positions pooled per plot and 10 cm layer. They calculated stocks using control bulk densities for both treatments. The 0–30 cm total carbon stocks at 30 months were 157.2 and 149.2 Mg C/ha in untreated and lifted plots (P = 0.10, Table 1). The carbon assay was dry combustion. Stocks used the control soil bulk densities in both arms. The comparison did not reach the stated 0.05 threshold. At 10–20 cm, untreated and lifted plots had total soil nitrogen stocks of 6480 and 6044 kg N/ha at 30 months (P = 0.01, Section 3.1.1). At 0–30 cm the corresponding stocks were 16122 and 15509 kg N/ha (P = 0.34, Table 1). These endpoints use measured nitrogen concentrations and common control bulk densities. The full-depth stock difference does not measure a nitrogen export flux. |
| E3 | reviews/structured/20261218T015438Z-riesel-houston-black-clay-grassland-carbon-and-nitrogen/review.yaml; Riesel field soil review of previous litter study | supports | The frozen GOLD node 4228 places six organism assertions in Grasslands under Soil &gt; Clay. The Dutch field experiment independently identifies a 20-year-old permanent grassland on heavy clay. Previous studies of this owner measured responses to litter, crack geometry and a field atmospheric carbon dioxide gradient. |

## Limits And Additional Notes

- Five randomized field blocks supplied the treatment comparison within one heavy-clay grassland. Positions, cores, depth layers and repeated visits were sampled within the same plots. Bulk density and the soil stocks are 30-month endpoints. The separate sandy-loam site supplied the water-drainage measurements.
- The organic matter, carbon and nitrogen quantities per hectare are stocks calculated using the bulk density of the control. This design did not trace nutrient export.
- The frozen GOLD node 4228 places six organism assertions in Grasslands under Soil &gt; Clay. The Dutch field experiment independently identifies a 20-year-old permanent grassland on heavy clay. Previous studies of this owner measured responses to litter, crack geometry and a field atmospheric carbon dioxide gradient.
- The published De Boer et al. article is CC BY 4.0. The authors’ institute distributes the nine-page original. A separate curator-authored reading identifies the study-specific numerical comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T065534Z-friesland-heavy-clay-grassland-sward-lifting
kind: record
repository: CultureBotAI/HabitatMech
title: Review sward lifting and physical soil responses in Dutch heavy-clay grassland
started_at: '2026-12-18T06:53:55.864028Z'
finished_at: '2026-12-18T06:55:34.019107Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the field units, instrument
    measurements, valid dates and endpoint stocks against the investigators’ original
    Methods, Figure 1, Table 1 and Results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A single sward lifting lowered penetration resistance at 10–40 cm on three
  heavy-clay field visits. After 30 months, organic matter stocks were lower, and
  bulk density showed no detectable treatment difference at the three measured depths.
source:
  git_revision: 1885b99d5b2686166786e5db72132bb63c829841
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay_grassland_soil.yaml
    sha256: 0fafbf589d184fb189fc060e7efb95a8f788c50e29f424431c5ac67c33cec823
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T015438Z-riesel-houston-black-clay-grassland-carbon-and-nitrogen/review.yaml
    sha256: 35ed8f17c6b887e4d8d1e4a9adabf33af8f0064c6a778cd023069db791f5502b
    role: context
targets:
- target_id: habitatmech:GOLD.2b17b82ecc
  label: clay grassland soil
  path: data/habitats/terrestrial/clay_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Site 2 in the northern Netherlands was a compacted permanent grassland
    on heavy marine clay. Its 0–30 cm soil contained 43% clay, 35% silt and 9% sand
    on a dry-matter basis. The grassland was 20 years old when the experiment began.
  selection: The frozen GOLD node 4228 places six organism assertions in Grasslands
    under Soil > Clay. The Dutch field experiment independently identifies a 20-year-old
    permanent grassland on heavy clay. Previous studies of this owner measured responses
    to litter, crack geometry and a field atmospheric carbon dioxide gradient.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2b17b82ecc
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.2b17b82ecc
  locator: Frozen clay grassland soil and the three earlier graphs
  summary: The frozen GOLD node 4228 places six organism assertions in Grasslands
    under Soil > Clay. The Dutch field experiment independently identifies a 20-year-old
    permanent grassland on heavy clay. Previous studies of this owner measured responses
    to litter, crack geometry and a field atmospheric carbon dioxide gradient.
  snapshot_sha256: 0fafbf589d184fb189fc060e7efb95a8f788c50e29f424431c5ac67c33cec823
  accessed_at: '2026-12-18T06:55:34.019107Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.still.2019.104564
  locator: Sections 2.1–2.6 and 3.1.1–3.1.2, Table 1 and Figure 1
  summary: Site 2 in the northern Netherlands was a compacted permanent grassland
    on heavy marine clay. Its 0–30 cm soil contained 43% clay, 35% silt and 9% sand
    on a dry-matter basis. The grassland was 20 years old when the experiment began.
    On 6 October 2015 the investigators assigned sward lifting and untreated control
    plots in five randomized complete blocks at the heavy-clay site. The 10 × 2.7
    m plots were the experimental units. Lifting disturbed the 0–30 cm layer once.
    Section 3.1.2 and Figure 1 report lower penetration resistance across the 10–40
    cm interval in the lifted plots on each valid heavy-clay visit at 13, 18 and 30
    months (P < 0.05). Ten random profiles per plot were measured at 1 cm increments
    and analyzed in 10 cm layers. Dry soil prevented reliable readings at seven months
    and a measurement error invalidated the 25-month heavy-clay profile. At 30 months,
    untreated and lifted dry bulk densities were 0.74 and 0.74 g/cm³ at 5–10 cm (P
    = 0.83), 1.06 and 1.12 at 15–20 cm (P = 0.17), and 1.14 and 1.10 at 25–30 cm (P
    = 0.45). The two undisturbed rings per layer and plot were averaged. Table 1 detected
    no difference at any sampled depth. Table 1 gives 362.8 and 348.4 Mg organic matter/ha
    in untreated and lifted plots at 0–30 cm after 30 months (P = 0.01). The authors
    measured organic matter by loss on ignition in samples from ten positions pooled
    per plot and 10 cm layer. They calculated stocks using control bulk densities
    for both treatments. The 0–30 cm total carbon stocks at 30 months were 157.2 and
    149.2 Mg C/ha in untreated and lifted plots (P = 0.10, Table 1). The carbon assay
    was dry combustion. Stocks used the control soil bulk densities in both arms.
    The comparison did not reach the stated 0.05 threshold. At 10–20 cm, untreated
    and lifted plots had total soil nitrogen stocks of 6480 and 6044 kg N/ha at 30
    months (P = 0.01, Section 3.1.1). At 0–30 cm the corresponding stocks were 16122
    and 15509 kg N/ha (P = 0.34, Table 1). These endpoints use measured nitrogen concentrations
    and common control bulk densities. The full-depth stock difference does not measure
    a nitrogen export flux.
  snapshot_sha256: 0b77830f22eaddbaaecfce3df7fd4c3c42c25a8910669bb7df5ef899f1299cfb
  accessed_at: '2026-12-18T06:55:34.019107Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261218T015438Z-riesel-houston-black-clay-grassland-carbon-and-nitrogen/review.yaml
  locator: Riesel field soil review of previous litter study
  summary: The frozen GOLD node 4228 places six organism assertions in Grasslands
    under Soil > Clay. The Dutch field experiment independently identifies a 20-year-old
    permanent grassland on heavy clay. Previous studies of this owner measured responses
    to litter, crack geometry and a field atmospheric carbon dioxide gradient.
  snapshot_sha256: 35ed8f17c6b887e4d8d1e4a9adabf33af8f0064c6a778cd023069db791f5502b
  accessed_at: '2026-12-18T06:55:34.019107Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/friesland-heavy-clay-grassland-sward-lifting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/friesland-heavy-clay-grassland-sward-lifting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/friesland-heavy-clay-grassland-sward-lifting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Mechanical loosening and subsequent heavy-clay soil properties
  outcome: supported
  summary: Site 2 in the northern Netherlands was a compacted permanent grassland
    on heavy marine clay. Its 0–30 cm soil contained 43% clay, 35% silt and 9% sand
    on a dry-matter basis. The grassland was 20 years old when the experiment began.
    On 6 October 2015 the investigators assigned sward lifting and untreated control
    plots in five randomized complete blocks at the heavy-clay site. The 10 × 2.7
    m plots were the experimental units. Lifting disturbed the 0–30 cm layer once.
    Section 3.1.2 and Figure 1 report lower penetration resistance across the 10–40
    cm interval in the lifted plots on each valid heavy-clay visit at 13, 18 and 30
    months (P < 0.05). Ten random profiles per plot were measured at 1 cm increments
    and analyzed in 10 cm layers. Dry soil prevented reliable readings at seven months
    and a measurement error invalidated the 25-month heavy-clay profile. At 30 months,
    untreated and lifted dry bulk densities were 0.74 and 0.74 g/cm³ at 5–10 cm (P
    = 0.83), 1.06 and 1.12 at 15–20 cm (P = 0.17), and 1.14 and 1.10 at 25–30 cm (P
    = 0.45). The two undisturbed rings per layer and plot were averaged. Table 1 detected
    no difference at any sampled depth. Table 1 gives 362.8 and 348.4 Mg organic matter/ha
    in untreated and lifted plots at 0–30 cm after 30 months (P = 0.01). The authors
    measured organic matter by loss on ignition in samples from ten positions pooled
    per plot and 10 cm layer. They calculated stocks using control bulk densities
    for both treatments. The 0–30 cm total carbon stocks at 30 months were 157.2 and
    149.2 Mg C/ha in untreated and lifted plots (P = 0.10, Table 1). The carbon assay
    was dry combustion. Stocks used the control soil bulk densities in both arms.
    The comparison did not reach the stated 0.05 threshold. At 10–20 cm, untreated
    and lifted plots had total soil nitrogen stocks of 6480 and 6044 kg N/ha at 30
    months (P = 0.01, Section 3.1.1). At 0–30 cm the corresponding stocks were 16122
    and 15509 kg N/ha (P = 0.34, Table 1). These endpoints use measured nitrogen concentrations
    and common control bulk densities. The full-depth stock difference does not measure
    a nitrogen export flux.
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: friesland-heavy-clay-grassland-sward-lifting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Existing studies lack a controlled comparison of mechanical loosening in
    clay grassland
  description: A single sward lifting lowered penetration resistance at 10–40 cm on
    three heavy-clay field visits. After 30 months, organic matter stocks were lower,
    and bulk density showed no detectable treatment difference at the three measured
    depths.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the randomized heavy-clay sward-lifting comparison with plot-level
    resistance, density and soil stock outcomes.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three existing graphs, their history and the six organism assertions.
  - Retain the valid heavy-clay penetrometer dates and measured density at each depth.
  - Report plot units, depth-specific nitrogen results and the common soil-mass basis
    for stocks.
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- Five randomized field blocks supplied the treatment comparison within one heavy-clay
  grassland. Positions, cores, depth layers and repeated visits were sampled within
  the same plots. Bulk density and the soil stocks are 30-month endpoints. The separate
  sandy-loam site supplied the water-drainage measurements.
- The organic matter, carbon and nitrogen quantities per hectare are stocks calculated
  using the bulk density of the control. This design did not trace nutrient export.
- The frozen GOLD node 4228 places six organism assertions in Grasslands under Soil
  > Clay. The Dutch field experiment independently identifies a 20-year-old permanent
  grassland on heavy clay. Previous studies of this owner measured responses to litter,
  crack geometry and a field atmospheric carbon dioxide gradient.
- The published De Boer et al. article is CC BY 4.0. The authors’ institute distributes
  the nine-page original. A separate curator-authored reading identifies the study-specific
  numerical comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T015438Z-riesel-houston-black-clay-grassland-carbon-and-nitrogen
  relationship: Adds a distinct replicated field intervention to the previously reviewed
    clay grassland soil.
```
