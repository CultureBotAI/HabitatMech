# Review a field girdling experiment on temperate beech forest bulk soil

- Review: 20261217T150224Z-vienna-beech-forest-bulk-soil-girdling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:55:28.755320Z
- Finished UTC: 2026-12-17T15:02:24.597894Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four months after tree girdling, potential peptidase and phosphatase activities were higher in the bulk mineral soil of girdled plots. Relative phospholipid fatty-acid profiles showed no detectable treatment difference.

## Scope And Provenance

Assess potential enzyme activities and the relative lipid-marker profile of root-separated bulk soil four months after field girdling.

Selection: The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest &gt; Bulk soil has 127 organism assertions on node 6005 and 2,572 separately counted BioSample links. The soil triad places forest soil in the medium role. The source-path exclusion applies to forest as contextual environment. The Austrian study directly separated bulk soil from roots and closely adhering soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 35ca77c4863b57a8162a5c70ea18c8828f536b29.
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

### Potential soil enzyme activities and lipid profiles after tree girdling in an Austrian beech forest

evidence: supported. Targets: habitatmech:GOLD.452b64e218.

Koranda and colleagues studied one mature European beech forest southwest of Vienna, Austria. They collected mineral soil in five 14.5 cm deep cores per composite. They removed roots and soil adhering within approximately 2.5 mm of the roots, then sieved the remaining bulk soil. Tree girdling began in May 2008 on three 15 m diameter plots. Six ungirdled 5 × 5 m plots served as controls. The investigators removed understory vegetation from both groups. In September they collected one soil composite from each control plot and two from the inner 5 m of each girdled plot. Four months after girdling, the open bars in Fig. 3a show mean potential peptidase activity of approximately 360 in control bulk soil and 595 in girdled-plot bulk soil, in pmol product g⁻¹ dry soil min⁻¹ (P &lt; 0.01). Error bars show SE across six composites per group. The panel labels the product MUF, whereas the Methods identify aminomethylcoumarin as the peptidase calibration standard. In Fig. 3b, mean potential phosphatase activity in bulk soil was approximately 26,000 in controls and 33,000 in girdled plots (pmol methylumbelliferone g⁻¹ dry soil min⁻¹, P &lt; 0.05). The open bars show means and SE across six soil composites per group. Table 1 compares the relative abundances of phospholipid fatty acids (PLFAs) in bulk soil from control and girdled plots. The aggregate marker profile showed no detectable separation between groups (ANOSIM R = −0.084, P = 0.817). The test applies to the relative marker profile as a whole. The bulk-soil comparisons of potential phenoloxidase and peroxidase activities were also nonsignificant (Fig. 3c,d). Girdling changed several belowground resource supplies. The enzyme assays measured potential activity after collection. Their results do not identify a producing organism or quantify in situ rates.

## Findings

### F1: Temperate forest bulk soil lacks the field-girdling comparison

minor / open / confirmed; issue key: vienna-beech-forest-bulk-soil-girdling.

Four months after tree girdling, potential peptidase and phosphatase activities were higher in the bulk mineral soil of girdled plots. Relative phospholipid fatty-acid profiles showed no detectable treatment difference.

## Recommended Actions And Acceptance Checks

### ACT1

Add the enzyme assays and relative PLFA profile comparison on bulk mineral soil after field girdling.

- Preserve the gap and BIFoR graphs and history.
- Distinguish the three girdled and six control plots from the six assay composites per arm.
- Keep the potential enzyme measurements and relative lipid-marker null distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.452b64e218; GOLD node 6005, material parents and two earlier graphs. | supports | The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Temperate forest &gt; Bulk soil has 127 organism assertions on node 6005 and 2,572 separately counted BioSample links. The soil triad places forest soil in the medium role. The source-path exclusion applies to forest as contextual environment. The Austrian study directly separated bulk soil from roots and closely adhering soil. |
| E2 | https://doi.org/10.1016/j.soilbio.2010.11.022; Sections 2.1 and 2.2, study site, girdling and soil sampling. | supports | Koranda and colleagues studied one mature European beech forest southwest of Vienna, Austria. They collected mineral soil in five 14.5 cm deep cores per composite. They removed roots and soil adhering within approximately 2.5 mm of the roots, then sieved the remaining bulk soil. Tree girdling began in May 2008 on three 15 m diameter plots. Six ungirdled 5 × 5 m plots served as controls. The investigators removed understory vegetation from both groups. In September they collected one soil composite from each control plot and two from the inner 5 m of each girdled plot. |
| E3 | https://doi.org/10.1016/j.soilbio.2010.11.022; Fig. 3a–d, Table 1, original Methods and Results. | supports | Four months after girdling, the open bars in Fig. 3a show mean potential peptidase activity of approximately 360 in control bulk soil and 595 in girdled-plot bulk soil, in pmol product g⁻¹ dry soil min⁻¹ (P &lt; 0.01). Error bars show SE across six composites per group. The panel labels the product MUF, whereas the Methods identify aminomethylcoumarin as the peptidase calibration standard. In Fig. 3b, mean potential phosphatase activity in bulk soil was approximately 26,000 in controls and 33,000 in girdled plots (pmol methylumbelliferone g⁻¹ dry soil min⁻¹, P &lt; 0.05). The open bars show means and SE across six soil composites per group. Table 1 compares the relative abundances of phospholipid fatty acids (PLFAs) in bulk soil from control and girdled plots. The aggregate marker profile showed no detectable separation between groups (ANOSIM R = −0.084, P = 0.817). The test applies to the relative marker profile as a whole. The bulk-soil comparisons of potential phenoloxidase and peroxidase activities were also nonsignificant (Fig. 3c,d). Girdling changed several belowground resource supplies. The enzyme assays measured potential activity after collection. Their results do not identify a producing organism or quantify in situ rates. |
| E4 | 20261216T122718Z-bifor-temperate-forest-bulk-soil; BIFoR bulk forest soil scientific review. | supports | The earlier large-gap biomass comparison and BIFoR free-air CO₂ study used other sites and treatments. |

## Limits And Additional Notes

- Tree girdling began in May 2008 on three 15 m diameter plots. Six ungirdled 5 × 5 m plots served as controls. The investigators removed understory vegetation from both groups. In September they collected one soil composite from each control plot and two from the inner 5 m of each girdled plot.
- The bulk-soil comparisons of potential phenoloxidase and peroxidase activities were also nonsignificant (Fig. 3c,d). Girdling changed several belowground resource supplies. The enzyme assays measured potential activity after collection. Their results do not identify a producing organism or quantify in situ rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T150224Z-vienna-beech-forest-bulk-soil-girdling
kind: record
repository: CultureBotAI/HabitatMech
title: Review a field girdling experiment on temperate beech forest bulk soil
started_at: '2026-12-17T14:55:28.755320Z'
finished_at: '2026-12-17T15:02:24.597894Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original Methods, open bars and annotations in
    Fig. 3, and the bulk control versus girdling row of Table 1. A second reader independently
    checked the field and composite replication, the plotted rates and treatment tests,
    the relative lipid-profile result, and the peptidase axis and calibration-standard
    discrepancy.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Four months after tree girdling, potential peptidase and phosphatase activities
  were higher in the bulk mineral soil of girdled plots. Relative phospholipid fatty-acid
  profiles showed no detectable treatment difference.
source:
  git_revision: 35ca77c4863b57a8162a5c70ea18c8828f536b29
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    sha256: 3d59f34c77354fee4e3f6e523d5a7c4e2250fd7e9b3dce50ad74770e83d821a6
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    sha256: a89dfa846198afdb650a2f204e464e1ed54bbab416900654cf8f0a024b4f3204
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
  - path: reviews/structured/20261216T122718Z-bifor-temperate-forest-bulk-soil/review.yaml
    sha256: 189d60973a01481af8d6fd3758bff991d30303af48327f0eb34b269acc7d8a7e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Assess potential enzyme activities and the relative lipid-marker profile
    of root-separated bulk soil four months after field girdling.
  selection: The frozen GOLD path Environmental > Terrestrial > Soil > Temperate forest
    > Bulk soil has 127 organism assertions on node 6005 and 2,572 separately counted
    BioSample links. The soil triad places forest soil in the medium role. The source-path
    exclusion applies to forest as contextual environment. The Austrian study directly
    separated bulk soil from roots and closely adhering soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.452b64e218
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.452b64e218
  locator: GOLD node 6005, material parents and two earlier graphs.
  summary: The frozen GOLD path Environmental > Terrestrial > Soil > Temperate forest
    > Bulk soil has 127 organism assertions on node 6005 and 2,572 separately counted
    BioSample links. The soil triad places forest soil in the medium role. The source-path
    exclusion applies to forest as contextual environment. The Austrian study directly
    separated bulk soil from roots and closely adhering soil.
  snapshot_sha256: a89dfa846198afdb650a2f204e464e1ed54bbab416900654cf8f0a024b4f3204
  accessed_at: '2026-12-17T15:02:24.597894Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2010.11.022
  locator: Sections 2.1 and 2.2, study site, girdling and soil sampling.
  summary: Koranda and colleagues studied one mature European beech forest southwest
    of Vienna, Austria. They collected mineral soil in five 14.5 cm deep cores per
    composite. They removed roots and soil adhering within approximately 2.5 mm of
    the roots, then sieved the remaining bulk soil. Tree girdling began in May 2008
    on three 15 m diameter plots. Six ungirdled 5 × 5 m plots served as controls.
    The investigators removed understory vegetation from both groups. In September
    they collected one soil composite from each control plot and two from the inner
    5 m of each girdled plot.
  snapshot_sha256: 669ec125de9253e0fa637b45f041e6123ea7112ae9dabab19f8ac8877633873b
  accessed_at: '2026-12-17T15:02:24.597894Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2010.11.022
  locator: Fig. 3a–d, Table 1, original Methods and Results.
  summary: Four months after girdling, the open bars in Fig. 3a show mean potential
    peptidase activity of approximately 360 in control bulk soil and 595 in girdled-plot
    bulk soil, in pmol product g⁻¹ dry soil min⁻¹ (P < 0.01). Error bars show SE across
    six composites per group. The panel labels the product MUF, whereas the Methods
    identify aminomethylcoumarin as the peptidase calibration standard. In Fig. 3b,
    mean potential phosphatase activity in bulk soil was approximately 26,000 in controls
    and 33,000 in girdled plots (pmol methylumbelliferone g⁻¹ dry soil min⁻¹, P <
    0.05). The open bars show means and SE across six soil composites per group. Table
    1 compares the relative abundances of phospholipid fatty acids (PLFAs) in bulk
    soil from control and girdled plots. The aggregate marker profile showed no detectable
    separation between groups (ANOSIM R = −0.084, P = 0.817). The test applies to
    the relative marker profile as a whole. The bulk-soil comparisons of potential
    phenoloxidase and peroxidase activities were also nonsignificant (Fig. 3c,d).
    Girdling changed several belowground resource supplies. The enzyme assays measured
    potential activity after collection. Their results do not identify a producing
    organism or quantify in situ rates.
  snapshot_sha256: 7a0b73215e20bc442b382d64d13a906bd9b4fa04c5207130856f2fde6f1dd0a3
  accessed_at: '2026-12-17T15:02:24.597894Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T122718Z-bifor-temperate-forest-bulk-soil
  locator: BIFoR bulk forest soil scientific review.
  summary: The earlier large-gap biomass comparison and BIFoR free-air CO₂ study used
    other sites and treatments.
  snapshot_sha256: 189d60973a01481af8d6fd3758bff991d30303af48327f0eb34b269acc7d8a7e
  accessed_at: '2026-12-17T15:02:24.597894Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/vienna-beech-forest-bulk-soil-girdling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.452b64e218
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/vienna-beech-forest-bulk-soil-girdling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/vienna-beech-forest-bulk-soil-girdling/projected.tsv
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
  topic: Potential soil enzyme activities and lipid profiles after tree girdling in
    an Austrian beech forest
  outcome: supported
  summary: Koranda and colleagues studied one mature European beech forest southwest
    of Vienna, Austria. They collected mineral soil in five 14.5 cm deep cores per
    composite. They removed roots and soil adhering within approximately 2.5 mm of
    the roots, then sieved the remaining bulk soil. Tree girdling began in May 2008
    on three 15 m diameter plots. Six ungirdled 5 × 5 m plots served as controls.
    The investigators removed understory vegetation from both groups. In September
    they collected one soil composite from each control plot and two from the inner
    5 m of each girdled plot. Four months after girdling, the open bars in Fig. 3a
    show mean potential peptidase activity of approximately 360 in control bulk soil
    and 595 in girdled-plot bulk soil, in pmol product g⁻¹ dry soil min⁻¹ (P < 0.01).
    Error bars show SE across six composites per group. The panel labels the product
    MUF, whereas the Methods identify aminomethylcoumarin as the peptidase calibration
    standard. In Fig. 3b, mean potential phosphatase activity in bulk soil was approximately
    26,000 in controls and 33,000 in girdled plots (pmol methylumbelliferone g⁻¹ dry
    soil min⁻¹, P < 0.05). The open bars show means and SE across six soil composites
    per group. Table 1 compares the relative abundances of phospholipid fatty acids
    (PLFAs) in bulk soil from control and girdled plots. The aggregate marker profile
    showed no detectable separation between groups (ANOSIM R = −0.084, P = 0.817).
    The test applies to the relative marker profile as a whole. The bulk-soil comparisons
    of potential phenoloxidase and peroxidase activities were also nonsignificant
    (Fig. 3c,d). Girdling changed several belowground resource supplies. The enzyme
    assays measured potential activity after collection. Their results do not identify
    a producing organism or quantify in situ rates.
  target_ids:
  - habitatmech:GOLD.452b64e218
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: vienna-beech-forest-bulk-soil-girdling
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Temperate forest bulk soil lacks the field-girdling comparison
  description: Four months after tree girdling, potential peptidase and phosphatase
    activities were higher in the bulk mineral soil of girdled plots. Relative phospholipid
    fatty-acid profiles showed no detectable treatment difference.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the enzyme assays and relative PLFA profile comparison on bulk
    mineral soil after field girdling.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the gap and BIFoR graphs and history.
  - Distinguish the three girdled and six control plots from the six assay composites
    per arm.
  - Keep the potential enzyme measurements and relative lipid-marker null distinct.
  target_ids:
  - habitatmech:GOLD.452b64e218
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Authoritative study graph
limitations:
- Tree girdling began in May 2008 on three 15 m diameter plots. Six ungirdled 5 ×
  5 m plots served as controls. The investigators removed understory vegetation from
  both groups. In September they collected one soil composite from each control plot
  and two from the inner 5 m of each girdled plot.
- The bulk-soil comparisons of potential phenoloxidase and peroxidase activities were
  also nonsignificant (Fig. 3c,d). Girdling changed several belowground resource supplies.
  The enzyme assays measured potential activity after collection. Their results do
  not identify a producing organism or quantify in situ rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T122718Z-bifor-temperate-forest-bulk-soil
  relationship: The earlier large-gap biomass comparison and BIFoR free-air CO₂ study
    used other sites and treatments.
```
