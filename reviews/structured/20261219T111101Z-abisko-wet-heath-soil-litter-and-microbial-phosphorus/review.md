# Birch litter addition and microbial phosphorus in subarctic wet-heath soil

- Review: 20261219T111101Z-abisko-wet-heath-soil-litter-and-microbial-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T11:08:16.601714Z
- Finished UTC: 2026-12-19T11:11:01.298550Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Repeated birch-litter additions increased microbial phosphorus in wet-heath organic soil at Abisko. Field warming and litter did not significantly change microbial carbon or nitrogen. The upper 5 cm showed a warming-by-litter interaction in one component of community lipid composition.

## Scope And Provenance

Near Abisko, Sweden, the investigators sampled moist organic soil under mixed dwarf shrubs and graminoids at a 400-m-elevation heath. Table 2 reports soil at depths of 0–5 and 5–10 cm. Intact surface litter and roots were removed before the microbial measurements (§§2.1–2.3).

Selection: Frozen GOLD node 5902 is Environmental &gt; Terrestrial &gt; Soil &gt; Tundra. This example samples root-removed wet-heath organic soil from within a subarctic tundra ecosystem.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7b623189c3bf84827d7b5b9be79949b7298fec75.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d808a23d62 | data/habitats/terrestrial/tundra_soil.yaml | generated | tundra soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d808a23d62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d808a23d62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d808a23d62 | The native validation passed. |

## Scientific And Domain Assessments

### Birch litter addition and microbial phosphorus in subarctic wet-heath soil

evidence: supported. Targets: habitatmech:GOLD.d808a23d62.

Near Abisko, Sweden, the investigators sampled moist organic soil under mixed dwarf shrubs and graminoids at a 400-m-elevation heath. Table 2 reports soil at depths of 0–5 and 5–10 cm. Intact surface litter and roots were removed before the microbial measurements (§§2.1–2.3). The warming, annual birch-leaf litter, combined and unmanipulated treatments occupied 24 plots in six field blocks. Each treatment had six plots. On August 26, 2005, after seven growing seasons of warming and six annual litter additions, three cores were taken per plot (§§2.1–2.2). Added litter increased microbial biomass phosphorus per gram of soil organic matter (Table 2, litter main effect P&lt;0.05, depth P&lt;0.001). The unheated litter-treatment means exceeded the corresponding controls by 25.9% at 0–5 cm and 15.0% at 5–10 cm. In warmed plots the corresponding differences were 21.8% and 4.0%. These percentages describe the individual treatment-cell means. Fig. 2c also shows a significant litter effect on the microbial P pool per unit area over the full organic profile. At 0–5 cm, microbial biomass carbon means were 10.69, 10.66, 10.51 and 10.63 mg C per gram of soil organic matter for control, litter, warming and combined plots, respectively. Microbial nitrogen means were 1.30, 1.22, 1.21 and 1.26 mg N per gram on the same basis. Table 2 gives means and SE from six plots per treatment. Neither C nor N showed a significant treatment effect. C varied by depth (P&lt;0.001). For the 0–5 cm phospholipid fatty acid profiles, the first two principal components (48% and 13% of variation) mainly differentiated blocks. The third (9%) showed a warming-by-litter interaction (P&lt;0.05). Litter-only plots had high scores, and warming and combined plots resembled controls. There were no significant treatment differences among the 5–10 cm profiles (§3.6, Fig. 3). Earlier June sampling after six treatment summers and a winter without warming also showed increased microbial biomass P with litter addition (P&lt;0.05). Microbial biomass C and N showed no significant treatment effect. The warming comparison in June was nonsignificant (2007 Table 1 and Results). The two seasonal assessments draw on the same field plots.

## Findings

### F1: The Abisko wet-heath field microbial P and composition responses are missing

minor / open / confirmed; issue key: abisko-wet-heath-soil-litter-and-microbial-phosphorus.

The existing four graphs cover different perturbations or field sites.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field biomass and community response with the depth and timing limits.

- Preserve four earlier graphs and events.
- Keep field treatments, six blocks and measured soil layers explicit.
- Distinguish cell means, areal pools and the source mixed-model effects.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tundra_soil.yaml; Reviewed tundra soil, GOLD 5902 | supports | Frozen GOLD node 5902 is Environmental &gt; Terrestrial &gt; Soil &gt; Tundra. This example samples root-removed wet-heath organic soil from within a subarctic tundra ecosystem. |
| E2 | doi:10.1016/j.apsoil.2007.12.014; Sections 2.1–2.3, pp. 272–273, site and sample design | supports | Near Abisko, Sweden, the investigators sampled moist organic soil under mixed dwarf shrubs and graminoids at a 400-m-elevation heath. Table 2 reports soil at depths of 0–5 and 5–10 cm. Intact surface litter and roots were removed before the microbial measurements (§§2.1–2.3). The warming, annual birch-leaf litter, combined and unmanipulated treatments occupied 24 plots in six field blocks. Each treatment had six plots. On August 26, 2005, after seven growing seasons of warming and six annual litter additions, three cores were taken per plot (§§2.1–2.2). |
| E3 | doi:10.1111/j.1469-8137.2010.03270.x; Faubert et al., original 1999 Abisko field experiment, introduction and site description | supports | The same investigators identify the long-term wet-heath warming and birch-litter field experiment as subarctic tundra. This source establishes the ecosystem identity. The microbial measurements are specific to Rinnan et al. |
| E4 | doi:10.1016/j.apsoil.2007.12.014; Table 2 p. 276, Fig. 2 p. 277, field concentrations and area-based pools | supports | Added litter increased microbial biomass phosphorus per gram of soil organic matter (Table 2, litter main effect P&lt;0.05, depth P&lt;0.001). The unheated litter-treatment means exceeded the corresponding controls by 25.9% at 0–5 cm and 15.0% at 5–10 cm. In warmed plots the corresponding differences were 21.8% and 4.0%. These percentages describe the individual treatment-cell means. Fig. 2c also shows a significant litter effect on the microbial P pool per unit area over the full organic profile. At 0–5 cm, microbial biomass carbon means were 10.69, 10.66, 10.51 and 10.63 mg C per gram of soil organic matter for control, litter, warming and combined plots, respectively. Microbial nitrogen means were 1.30, 1.22, 1.21 and 1.26 mg N per gram on the same basis. Table 2 gives means and SE from six plots per treatment. Neither C nor N showed a significant treatment effect. C varied by depth (P&lt;0.001). |
| E5 | doi:10.1016/j.apsoil.2007.12.014; Figure 3, Results section 3.6, depths and components | supports | For the 0–5 cm phospholipid fatty acid profiles, the first two principal components (48% and 13% of variation) mainly differentiated blocks. The third (9%) showed a warming-by-litter interaction (P&lt;0.05). Litter-only plots had high scores, and warming and combined plots resembled controls. There were no significant treatment differences among the 5–10 cm profiles (§3.6, Fig. 3). |
| E6 | doi:10.1016/j.soilbio.2007.05.035; June soil Results, Table 1 and field design | supports | Earlier June sampling after six treatment summers and a winter without warming also showed increased microbial biomass P with litter addition (P&lt;0.05). Microbial biomass C and N showed no significant treatment effect. The warming comparison in June was nonsignificant (2007 Table 1 and Results). The two seasonal assessments draw on the same field plots. |
| E7 | reviews/structured/20261216T025449Z-daring-lake-tundra-soil/review.yaml; Daring Lake retained review | supports | The previous Daring Lake field trial and Abisko substrate tracing differ in sites or treatments from the subarctic wet-heath factorial study. |

## Limits And Additional Notes

- The 24 plots span six blocks in one heath. Three cores per plot are subsamples, and the June and August visits share experimental plots.
- August Pmic means for control, litter, warming and combined plots are 490/617/510/621 at 0–5 cm and 326/375/353/367 at 5–10 cm. The author-hosted table rendition conflates microgram and milligram prefixes. Relative differences are reported on the shared per-gram soil organic matter basis. The litter test is a factorial main effect.
- The whole-profile areal pool includes deeper organic material. Fumigation-extraction estimates biomass nutrients. The lipid analysis measures a bulk community profile.
- The earlier Abisko graph used substrate tracing in Cassiope-dominated heath. Alaska, Svalbard and Daring Lake supplied independent prior studies. The source example does not describe all 98 GOLD organism assertions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T111101Z-abisko-wet-heath-soil-litter-and-microbial-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Birch litter addition and microbial phosphorus in subarctic wet-heath soil
started_at: '2026-12-19T11:08:16.601714Z'
finished_at: '2026-12-19T11:11:01.298550Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked original soil sampling, Tables 1–2 and Figs. 2–3 against
    the earlier June Results and existing graph identities.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Repeated birch-litter additions increased microbial phosphorus in wet-heath
  organic soil at Abisko. Field warming and litter did not significantly change microbial
  carbon or nitrogen. The upper 5 cm showed a warming-by-litter interaction in one
  component of community lipid composition.
source:
  git_revision: 7b623189c3bf84827d7b5b9be79949b7298fec75
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tundra_soil.yaml
    sha256: c231fb10f76630dd0d0082d7ce5fe93b499af89b146909db1067c84280182e09
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T025449Z-daring-lake-tundra-soil/review.yaml
    sha256: 1cffd967f5fda9e5b3e460a728d64eb55eacacac44c21b017cd2e4d522ff9a00
    role: context
targets:
- target_id: habitatmech:GOLD.d808a23d62
  label: tundra soil
  path: data/habitats/terrestrial/tundra_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
scope:
  description: Near Abisko, Sweden, the investigators sampled moist organic soil under
    mixed dwarf shrubs and graminoids at a 400-m-elevation heath. Table 2 reports
    soil at depths of 0–5 and 5–10 cm. Intact surface litter and roots were removed
    before the microbial measurements (§§2.1–2.3).
  selection: Frozen GOLD node 5902 is Environmental > Terrestrial > Soil > Tundra.
    This example samples root-removed wet-heath organic soil from within a subarctic
    tundra ecosystem.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d808a23d62
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tundra_soil.yaml
  locator: Reviewed tundra soil, GOLD 5902
  summary: Frozen GOLD node 5902 is Environmental > Terrestrial > Soil > Tundra. This
    example samples root-removed wet-heath organic soil from within a subarctic tundra
    ecosystem.
  snapshot_sha256: c231fb10f76630dd0d0082d7ce5fe93b499af89b146909db1067c84280182e09
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1016/j.apsoil.2007.12.014
  locator: Sections 2.1–2.3, pp. 272–273, site and sample design
  summary: Near Abisko, Sweden, the investigators sampled moist organic soil under
    mixed dwarf shrubs and graminoids at a 400-m-elevation heath. Table 2 reports
    soil at depths of 0–5 and 5–10 cm. Intact surface litter and roots were removed
    before the microbial measurements (§§2.1–2.3). The warming, annual birch-leaf
    litter, combined and unmanipulated treatments occupied 24 plots in six field blocks.
    Each treatment had six plots. On August 26, 2005, after seven growing seasons
    of warming and six annual litter additions, three cores were taken per plot (§§2.1–2.2).
  snapshot_sha256: 23a1c0b6c61cff4539b23333d651d6307c6e06ce0c73662d0c3f5229cd794a42
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1111/j.1469-8137.2010.03270.x
  locator: Faubert et al., original 1999 Abisko field experiment, introduction and
    site description
  summary: The same investigators identify the long-term wet-heath warming and birch-litter
    field experiment as subarctic tundra. This source establishes the ecosystem identity.
    The microbial measurements are specific to Rinnan et al.
  snapshot_sha256: 587776982d5e59bf508b1bc776b01f3075dc95c054f4a2de33d4165f95957685
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.1016/j.apsoil.2007.12.014
  locator: Table 2 p. 276, Fig. 2 p. 277, field concentrations and area-based pools
  summary: Added litter increased microbial biomass phosphorus per gram of soil organic
    matter (Table 2, litter main effect P<0.05, depth P<0.001). The unheated litter-treatment
    means exceeded the corresponding controls by 25.9% at 0–5 cm and 15.0% at 5–10
    cm. In warmed plots the corresponding differences were 21.8% and 4.0%. These percentages
    describe the individual treatment-cell means. Fig. 2c also shows a significant
    litter effect on the microbial P pool per unit area over the full organic profile.
    At 0–5 cm, microbial biomass carbon means were 10.69, 10.66, 10.51 and 10.63 mg
    C per gram of soil organic matter for control, litter, warming and combined plots,
    respectively. Microbial nitrogen means were 1.30, 1.22, 1.21 and 1.26 mg N per
    gram on the same basis. Table 2 gives means and SE from six plots per treatment.
    Neither C nor N showed a significant treatment effect. C varied by depth (P<0.001).
  snapshot_sha256: 274adacb965a860fc8449fcedc50b7f57beff6ed644fd9906a934762895531ab
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: doi:10.1016/j.apsoil.2007.12.014
  locator: Figure 3, Results section 3.6, depths and components
  summary: For the 0–5 cm phospholipid fatty acid profiles, the first two principal
    components (48% and 13% of variation) mainly differentiated blocks. The third
    (9%) showed a warming-by-litter interaction (P<0.05). Litter-only plots had high
    scores, and warming and combined plots resembled controls. There were no significant
    treatment differences among the 5–10 cm profiles (§3.6, Fig. 3).
  snapshot_sha256: c07cc952aaa860b596049755487ea69227373c865625825d74e26aeb3943c6df
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: doi:10.1016/j.soilbio.2007.05.035
  locator: June soil Results, Table 1 and field design
  summary: Earlier June sampling after six treatment summers and a winter without
    warming also showed increased microbial biomass P with litter addition (P<0.05).
    Microbial biomass C and N showed no significant treatment effect. The warming
    comparison in June was nonsignificant (2007 Table 1 and Results). The two seasonal
    assessments draw on the same field plots.
  snapshot_sha256: 478c17757e6e1c61b7f96025f5a0f2fe178cb43179aa47f7254f44cdfe062cb0
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261216T025449Z-daring-lake-tundra-soil/review.yaml
  locator: Daring Lake retained review
  summary: The previous Daring Lake field trial and Abisko substrate tracing differ
    in sites or treatments from the subarctic wet-heath factorial study.
  snapshot_sha256: 1cffd967f5fda9e5b3e460a728d64eb55eacacac44c21b017cd2e4d522ff9a00
  accessed_at: '2026-12-19T11:11:01.298550Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tundra_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/abisko-wet-heath-soil-litter-and-microbial-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/abisko-wet-heath-soil-litter-and-microbial-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/abisko-wet-heath-soil-litter-and-microbial-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Birch litter addition and microbial phosphorus in subarctic wet-heath soil
  outcome: supported
  summary: Near Abisko, Sweden, the investigators sampled moist organic soil under
    mixed dwarf shrubs and graminoids at a 400-m-elevation heath. Table 2 reports
    soil at depths of 0–5 and 5–10 cm. Intact surface litter and roots were removed
    before the microbial measurements (§§2.1–2.3). The warming, annual birch-leaf
    litter, combined and unmanipulated treatments occupied 24 plots in six field blocks.
    Each treatment had six plots. On August 26, 2005, after seven growing seasons
    of warming and six annual litter additions, three cores were taken per plot (§§2.1–2.2).
    Added litter increased microbial biomass phosphorus per gram of soil organic matter
    (Table 2, litter main effect P<0.05, depth P<0.001). The unheated litter-treatment
    means exceeded the corresponding controls by 25.9% at 0–5 cm and 15.0% at 5–10
    cm. In warmed plots the corresponding differences were 21.8% and 4.0%. These percentages
    describe the individual treatment-cell means. Fig. 2c also shows a significant
    litter effect on the microbial P pool per unit area over the full organic profile.
    At 0–5 cm, microbial biomass carbon means were 10.69, 10.66, 10.51 and 10.63 mg
    C per gram of soil organic matter for control, litter, warming and combined plots,
    respectively. Microbial nitrogen means were 1.30, 1.22, 1.21 and 1.26 mg N per
    gram on the same basis. Table 2 gives means and SE from six plots per treatment.
    Neither C nor N showed a significant treatment effect. C varied by depth (P<0.001).
    For the 0–5 cm phospholipid fatty acid profiles, the first two principal components
    (48% and 13% of variation) mainly differentiated blocks. The third (9%) showed
    a warming-by-litter interaction (P<0.05). Litter-only plots had high scores, and
    warming and combined plots resembled controls. There were no significant treatment
    differences among the 5–10 cm profiles (§3.6, Fig. 3). Earlier June sampling after
    six treatment summers and a winter without warming also showed increased microbial
    biomass P with litter addition (P<0.05). Microbial biomass C and N showed no significant
    treatment effect. The warming comparison in June was nonsignificant (2007 Table
    1 and Results). The two seasonal assessments draw on the same field plots.
  target_ids:
  - habitatmech:GOLD.d808a23d62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: abisko-wet-heath-soil-litter-and-microbial-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Abisko wet-heath field microbial P and composition responses are missing
  description: The existing four graphs cover different perturbations or field sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.d808a23d62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field biomass and community response with the depth and
    timing limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve four earlier graphs and events.
  - Keep field treatments, six blocks and measured soil layers explicit.
  - Distinguish cell means, areal pools and the source mixed-model effects.
  target_ids:
  - habitatmech:GOLD.d808a23d62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
limitations:
- The 24 plots span six blocks in one heath. Three cores per plot are subsamples,
  and the June and August visits share experimental plots.
- August Pmic means for control, litter, warming and combined plots are 490/617/510/621
  at 0–5 cm and 326/375/353/367 at 5–10 cm. The author-hosted table rendition conflates
  microgram and milligram prefixes. Relative differences are reported on the shared
  per-gram soil organic matter basis. The litter test is a factorial main effect.
- The whole-profile areal pool includes deeper organic material. Fumigation-extraction
  estimates biomass nutrients. The lipid analysis measures a bulk community profile.
- The earlier Abisko graph used substrate tracing in Cassiope-dominated heath. Alaska,
  Svalbard and Daring Lake supplied independent prior studies. The source example
  does not describe all 98 GOLD organism assertions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T025449Z-daring-lake-tundra-soil
  relationship: The previous Daring Lake field trial and Abisko substrate tracing
    differ in sites or treatments from the subarctic wet-heath factorial study.
```
