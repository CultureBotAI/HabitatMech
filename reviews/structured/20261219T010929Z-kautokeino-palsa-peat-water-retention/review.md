# Water retention under suction in peat horizons from two Norwegian palsas

- Review: 20261219T010929Z-kautokeino-palsa-peat-water-retention
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T01:08:02.162072Z
- Finished UTC: 2026-12-19T01:09:29.734987Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Wetzel, Fleige and Horn measured water retention in peat sampled from individual palsas near Kautokeino, Norway. The surface and underlying peat of Palsa II held similar volumes of water at saturation but diverged as suction increased. Constant-head measurements also showed different saturated hydraulic conductivities among horizons.

## Scope And Provenance

Water retained under specified suction and saturated hydraulic conductivity of selected peat horizons in Palsa II and III.

Selection: Add measured water retention under pressure and separately measured saturated conductivity to an owner whose existing water-content study measured heat flow in Finnish peat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a5f795fc2cc9a98ce72c248c008220747bd508d7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4ea90c256b | data/habitats/terrestrial/palsa__47f5bccc.yaml | generated | peat palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |

## Scientific And Domain Assessments

### Water retention under suction in peat horizons from two Norwegian palsas

evidence: supported. Targets: habitatmech:GOLD.4ea90c256b.

Four palsas in the wetland between Kautokeino and Ávži in Finnmark supplied peat profiles in late August 2000 and 2001. The hydraulic comparisons use identified organic horizons of Palsas II and III above the segregated ice. The frozen source names peat in a palsa, and its later medium annotation identifies peat soil. At Palsa II, samples from the surface O horizon (0–10 cm) retained 91.4, 37.3 and 26.1 vol% water at saturation, pF 1.8 and pF 2.5. H1 peat (10–19 cm) retained 86.6, 69.3 and 53.4 vol% at the same settings. The investigators used tension plates and pressure chambers. The higher pF setting corresponds to greater suction. At Palsa III, H1 peat (15–35 cm) retained 82.3, 62.7 and 53.6 vol% water at saturation, pF 1.8 and pF 2.5. Deeper H2 peat (35–65 cm) retained 85.4, 72.3 and 64.1 vol%. Each numbered palsa is one field mound. The original gives no hydraulic specimen counts, dispersion or test comparing these horizons. Separate constant-head measurements gave saturated hydraulic conductivity of 1,733 and 159 cm/day in the surface O and underlying H1 horizons of Palsa II, and 461 and 49 cm/day in the H1 and H2 horizons of Palsa III. The tabulated values describe those particular horizons. The four replicates per horizon in the Methods concern mechanical loading.

## Findings

### F1: Kautokeino pressure-dependent water retention in palsa peat has no measured-horizon graph

minor / open / confirmed; issue key: kautokeino-palsa-peat-water-retention.

Wetzel, Fleige and Horn measured water retention in peat sampled from individual palsas near Kautokeino, Norway. The surface and underlying peat of Palsa II held similar volumes of water at saturation but diverged as suction increased. Constant-head measurements also showed different saturated hydraulic conductivities among horizons.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Kautokeino peat water-retention measurements and the distinct saturated-conductivity observations in their identified horizons.

- Preserve the native peat-palsa identity and four previous graphs.
- Check the two pressure columns and saturation against the four selected horizons.
- Keep hydraulic conductivity, water retention and replicated mechanical loading separate.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/palsa__47f5bccc.yaml; GOLD peat palsa soil and the four existing graphs | supports | The frozen source explicitly identifies palsa peat and later inventories include the peat soil medium. |
| E2 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf; Pages 1235–1237, Methods, Figures 1–2 and Tables 2–3, field site and sampled organic horizons | supports | Four palsas in the wetland between Kautokeino and Ávži in Finnmark supplied peat profiles in late August 2000 and 2001. The hydraulic comparisons use identified organic horizons of Palsas II and III above the segregated ice. The frozen source names peat in a palsa, and its later medium annotation identifies peat soil. |
| E3 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf; Page 1236, hydraulic measurements, and page 1238, Table 6, Palsa II O and H1 water contents at three pF settings | supports | At Palsa II, samples from the surface O horizon (0–10 cm) retained 91.4, 37.3 and 26.1 vol% water at saturation, pF 1.8 and pF 2.5. H1 peat (10–19 cm) retained 86.6, 69.3 and 53.4 vol% at the same settings. The investigators used tension plates and pressure chambers. The higher pF setting corresponds to greater suction. |
| E4 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf; Page 1238, Table 7, Palsa III H1 and H2 water contents in vol% | supports | At Palsa III, H1 peat (15–35 cm) retained 82.3, 62.7 and 53.6 vol% water at saturation, pF 1.8 and pF 2.5. Deeper H2 peat (35–65 cm) retained 85.4, 72.3 and 64.1 vol%. Each numbered palsa is one field mound. The original gives no hydraulic specimen counts, dispersion or test comparing these horizons. |
| E5 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf; Pages 1236 and 1238, constant-head measurement, Tables 6–7 Ksat column and mechanical sampling description | supports | Separate constant-head measurements gave saturated hydraulic conductivity of 1,733 and 159 cm/day in the surface O and underlying H1 horizons of Palsa II, and 461 and 49 cm/day in the H1 and H2 horizons of Palsa III. The tabulated values describe those particular horizons. The four replicates per horizon in the Methods concern mechanical loading. |

## Limits And Additional Notes

- The heights, materials and developmental categories describe individual mounds at one field locality. The two sites used for these contrasts are not independent replicates of a palsa developmental stage.
- The measurements directly resolve retained water at specified suction and saturated conductivity. The four mechanical compression replicates do not supply the number of water-retention specimens.
- The study infers possible mechanisms of palsa degradation. It supplies no longitudinal record of a single mound changing developmental stages.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T010929Z-kautokeino-palsa-peat-water-retention
kind: record
repository: CultureBotAI/HabitatMech
title: Water retention under suction in peat horizons from two Norwegian palsas
started_at: '2026-12-19T01:08:02.162072Z'
finished_at: '2026-12-19T01:09:29.734987Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field descriptions and printed Tables 6–7.
    A second reader checked the suction labels, four rows and mechanical versus hydraulic
    replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Wetzel, Fleige and Horn measured water retention in peat sampled from individual
  palsas near Kautokeino, Norway. The surface and underlying peat of Palsa II held
  similar volumes of water at saturation but diverged as suction increased. Constant-head
  measurements also showed different saturated hydraulic conductivities among horizons.
source:
  git_revision: a5f795fc2cc9a98ce72c248c008220747bd508d7
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/palsa__47f5bccc.yaml
    sha256: 6f0cb9a697d6788ddf44f2112ab79ac47048de9bd1c37a05d4b8167562fa7d80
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
  - path: reviews/structured/20261218T160511Z-vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity/review.yaml
    sha256: 143188f04808fbfcdaff090d4b562ee5096412f606cb8cbc6aa10a78960d9cdb
    role: context
targets:
- target_id: habitatmech:GOLD.4ea90c256b
  label: peat palsa soil
  path: data/habitats/terrestrial/palsa__47f5bccc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
scope:
  description: Water retained under specified suction and saturated hydraulic conductivity
    of selected peat horizons in Palsa II and III.
  selection: Add measured water retention under pressure and separately measured saturated
    conductivity to an owner whose existing water-content study measured heat flow
    in Finnish peat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4ea90c256b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/palsa__47f5bccc.yaml
  locator: GOLD peat palsa soil and the four existing graphs
  summary: The frozen source explicitly identifies palsa peat and later inventories
    include the peat soil medium.
  snapshot_sha256: 6f0cb9a697d6788ddf44f2112ab79ac47048de9bd1c37a05d4b8167562fa7d80
  accessed_at: '2026-12-19T01:09:29.734987Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf
  locator: Pages 1235–1237, Methods, Figures 1–2 and Tables 2–3, field site and sampled
    organic horizons
  summary: Four palsas in the wetland between Kautokeino and Ávži in Finnmark supplied
    peat profiles in late August 2000 and 2001. The hydraulic comparisons use identified
    organic horizons of Palsas II and III above the segregated ice. The frozen source
    names peat in a palsa, and its later medium annotation identifies peat soil.
  snapshot_sha256: 3c57ee5f0718e298b1b3c95efe6eed4e389f6524ee01ec5372063d9f39ffd06a
  accessed_at: '2026-12-19T01:09:29.734987Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf
  locator: Page 1236, hydraulic measurements, and page 1238, Table 6, Palsa II O and
    H1 water contents at three pF settings
  summary: At Palsa II, samples from the surface O horizon (0–10 cm) retained 91.4,
    37.3 and 26.1 vol% water at saturation, pF 1.8 and pF 2.5. H1 peat (10–19 cm)
    retained 86.6, 69.3 and 53.4 vol% at the same settings. The investigators used
    tension plates and pressure chambers. The higher pF setting corresponds to greater
    suction.
  snapshot_sha256: 3c57ee5f0718e298b1b3c95efe6eed4e389f6524ee01ec5372063d9f39ffd06a
  accessed_at: '2026-12-19T01:09:29.734987Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf
  locator: Page 1238, Table 7, Palsa III H1 and H2 water contents in vol%
  summary: At Palsa III, H1 peat (15–35 cm) retained 82.3, 62.7 and 53.6 vol% water
    at saturation, pF 1.8 and pF 2.5. Deeper H2 peat (35–65 cm) retained 85.4, 72.3
    and 64.1 vol%. Each numbered palsa is one field mound. The original gives no hydraulic
    specimen counts, dispersion or test comparing these horizons.
  snapshot_sha256: 3c57ee5f0718e298b1b3c95efe6eed4e389f6524ee01ec5372063d9f39ffd06a
  accessed_at: '2026-12-19T01:09:29.734987Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_217.pdf
  locator: Pages 1236 and 1238, constant-head measurement, Tables 6–7 Ksat column
    and mechanical sampling description
  summary: Separate constant-head measurements gave saturated hydraulic conductivity
    of 1,733 and 159 cm/day in the surface O and underlying H1 horizons of Palsa II,
    and 461 and 49 cm/day in the H1 and H2 horizons of Palsa III. The tabulated values
    describe those particular horizons. The four replicates per horizon in the Methods
    concern mechanical loading.
  snapshot_sha256: 3c57ee5f0718e298b1b3c95efe6eed4e389f6524ee01ec5372063d9f39ffd06a
  accessed_at: '2026-12-19T01:09:29.734987Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa__47f5bccc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kautokeino-palsa-peat-water-retention/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kautokeino-palsa-peat-water-retention/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kautokeino-palsa-peat-water-retention/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water retention under suction in peat horizons from two Norwegian palsas
  outcome: supported
  summary: Four palsas in the wetland between Kautokeino and Ávži in Finnmark supplied
    peat profiles in late August 2000 and 2001. The hydraulic comparisons use identified
    organic horizons of Palsas II and III above the segregated ice. The frozen source
    names peat in a palsa, and its later medium annotation identifies peat soil. At
    Palsa II, samples from the surface O horizon (0–10 cm) retained 91.4, 37.3 and
    26.1 vol% water at saturation, pF 1.8 and pF 2.5. H1 peat (10–19 cm) retained
    86.6, 69.3 and 53.4 vol% at the same settings. The investigators used tension
    plates and pressure chambers. The higher pF setting corresponds to greater suction.
    At Palsa III, H1 peat (15–35 cm) retained 82.3, 62.7 and 53.6 vol% water at saturation,
    pF 1.8 and pF 2.5. Deeper H2 peat (35–65 cm) retained 85.4, 72.3 and 64.1 vol%.
    Each numbered palsa is one field mound. The original gives no hydraulic specimen
    counts, dispersion or test comparing these horizons. Separate constant-head measurements
    gave saturated hydraulic conductivity of 1,733 and 159 cm/day in the surface O
    and underlying H1 horizons of Palsa II, and 461 and 49 cm/day in the H1 and H2
    horizons of Palsa III. The tabulated values describe those particular horizons.
    The four replicates per horizon in the Methods concern mechanical loading.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kautokeino-palsa-peat-water-retention
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Kautokeino pressure-dependent water retention in palsa peat has no measured-horizon
    graph
  description: Wetzel, Fleige and Horn measured water retention in peat sampled from
    individual palsas near Kautokeino, Norway. The surface and underlying peat of
    Palsa II held similar volumes of water at saturation but diverged as suction increased.
    Constant-head measurements also showed different saturated hydraulic conductivities
    among horizons.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Kautokeino peat water-retention measurements and the distinct
    saturated-conductivity observations in their identified horizons.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the native peat-palsa identity and four previous graphs.
  - Check the two pressure columns and saturation against the four selected horizons.
  - Keep hydraulic conductivity, water retention and replicated mechanical loading
    separate.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
limitations:
- The heights, materials and developmental categories describe individual mounds at
  one field locality. The two sites used for these contrasts are not independent replicates
  of a palsa developmental stage.
- The measurements directly resolve retained water at specified suction and saturated
  conductivity. The four mechanical compression replicates do not supply the number
  of water-retention specimens.
- The study infers possible mechanisms of palsa degradation. It supplies no longitudinal
  record of a single mound changing developmental stages.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T160511Z-vaisjeaggi-surface-palsa-peat-water-and-thermal-conductivity
  relationship: follows_up
```
