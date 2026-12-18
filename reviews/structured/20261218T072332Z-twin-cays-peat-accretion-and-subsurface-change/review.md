# Review surface deposition and root accumulation in Twin Cays intertidal peat

- Review: 20261218T072332Z-twin-cays-peat-accretion-and-subsurface-change
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:21:25.426149Z
- Finished UTC: 2026-12-18T07:23:32.605404Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Interior control and phosphorus plots had benchmark-relative elevation slopes of −3.7 ± 1.0 and +4.8 ± 1.0 mm yr⁻¹ over three years (Table 1, mean ± SE over three transects per group). At each visit, 36 pin readings were averaged per surface elevation table anchored in underlying limestone. In Figure 2 each of these interior slopes differs from zero. The split-plot fertilizer-by-zone interaction for elevation across all arms was F = 10.1, P ≤ 0.001. Surface material deposited above a white carbonate-sand marker was measured at four positions per core and averaged. The marker tracks the thickness of newly deposited material, including organic matter. At interior plots the three-year slopes were 0.7 ± 0.3 and 3.5 ± 0.1 mm yr⁻¹ in the control and phosphorus groups, respectively (Table 1, mean ± SE over three transects). Figure 2 marks the phosphorus slope as different from zero. The interior control slope did not differ from zero. In the split-plot ANOVA, fertilizer (F = 2.26), zone (F = 0.08) and their interaction (F = 0.63) were each nonsignificant for surface accretion. The within-arm slope tests do not compare the two fertilizer groups.

## Scope And Provenance

McKee, Cahoon and Feller studied interior mangrove peat at three sites in the Twin Cays archipelago, Belize. At each site, one transect was randomly assigned to each of three groups (control, N or P), with one plot in each of the fringe, transition and interior zones on that transect. The 27 plots supplied three independent transects per interior treatment. Controls received the same holes without fertilizer.

Selection: The frozen GOLD path is Environmental &gt; Aquatic &gt; Marine &gt; Intertidal zone &gt; Mangrove soil (50 organism assertions). This independent field study sampled tidal peat beneath the interior mangroves at Twin Cays.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d324a86e837ef1facda3199476a7ea1f6c80433.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.abc3a7c55b | data/habitats/aquatic/mangrove_soil.yaml | generated | marine intertidal mangrove soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.abc3a7c55b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.abc3a7c55b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.abc3a7c55b | The native validation passed. |

## Scientific And Domain Assessments

### Benchmark-relative elevation, direct surface deposition, the subsurface residual, and measured dry root mass

graph: concern. Targets: habitatmech:GOLD.abc3a7c55b.

Fine roots of diameter ≤ 2.5 mm accumulated in duplicate ingrowth bags in the peat. Material recovered at six-month intervals was dried and weighed, and the masses of live and dead roots were combined over a year. Interior control and phosphorus means were 43 ± 24 and 339 ± 44 g m⁻² yr⁻¹ (Table 1, mean ± SE for three transects per arm). The full-design fertilizer-by-zone interaction gave F = 3.95, P ≤ 0.05. Fine roots were measured as accumulated mass, so this result does not quantify their contribution to elevation change. The authors subtracted the measured marker-horizon accretion slope from the benchmark-relative elevation slope. The resulting subsurface change for the interior peat was −4.4 ± 1.1 mm yr⁻¹ in controls and +1.3 ± 0.9 mm yr⁻¹ with phosphorus (Table 1, means ± SE across three transects per group). Negative and positive residuals indicate net contraction and expansion below the marker. The zone-by-fertilizer interaction across the complete design gave F = 4.93, P ≤ 0.01. Root growth, decomposition and compaction contributions to that residual were not independently partitioned by these slope measurements.

## Findings

### F1: The graph types the recovered root mass as a biological process and omits the deposition measurement needed to distinguish surface and subsurface change

minor / open / confirmed; issue key: twin-cays-peat-accretion-and-subsurface-change.

The two field measurements have different reference levels. The benchmark-relative elevation response and a nonzero within-arm accretion slope cannot establish that phosphorus changed material deposition relative to controls. Subsurface change is computed as their difference. The bag endpoint is annual recovered dry root mass.

## Recommended Actions And Acceptance Checks

### ACT1

Record the measured marker-horizon accretion and the calculated subsurface residual. Specify their units, field replication, zone interaction and slope tests, and classify accumulated fine-root dry mass as a measured quantity.

- Verify positions, marker and benchmark reference levels and the three independent transects.
- Check the Table 1 accretion null separately from the plotted individual-slope tests.
- Preserve both other native mangrove soil studies and source membership.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1111/j.1466-8238.2007.00317.x; Manipulative experiment and Statistical analyses; Figure 1 | supports | McKee, Cahoon and Feller studied interior mangrove peat at three sites in the Twin Cays archipelago, Belize. At each site, one transect was randomly assigned to each of three groups (control, N or P), with one plot in each of the fringe, transition and interior zones on that transect. The 27 plots supplied three independent transects per interior treatment. Controls received the same holes without fertilizer. |
| E2 | DOI:10.1111/j.1466-8238.2007.00317.x; Figure 2 and Table 1, interior control and phosphorus; column 1 and fertilizer × zone | supports | Interior control and phosphorus plots had benchmark-relative elevation slopes of −3.7 ± 1.0 and +4.8 ± 1.0 mm yr⁻¹ over three years (Table 1, mean ± SE over three transects per group). At each visit, 36 pin readings were averaged per surface elevation table anchored in underlying limestone. In Figure 2 each of these interior slopes differs from zero. The split-plot fertilizer-by-zone interaction for elevation across all arms was F = 10.1, P ≤ 0.001. |
| E3 | DOI:10.1111/j.1466-8238.2007.00317.x; Methods, marker horizons; Table 1, surface accretion and subsurface change | supports | Surface material deposited above a white carbonate-sand marker was measured at four positions per core and averaged. The marker tracks the thickness of newly deposited material, including organic matter. At interior plots the three-year slopes were 0.7 ± 0.3 and 3.5 ± 0.1 mm yr⁻¹ in the control and phosphorus groups, respectively (Table 1, mean ± SE over three transects). Figure 2 marks the phosphorus slope as different from zero. The interior control slope did not differ from zero. In the split-plot ANOVA, fertilizer (F = 2.26), zone (F = 0.08) and their interaction (F = 0.63) were each nonsignificant for surface accretion. The within-arm slope tests do not compare the two fertilizer groups. The authors subtracted the measured marker-horizon accretion slope from the benchmark-relative elevation slope. The resulting subsurface change for the interior peat was −4.4 ± 1.1 mm yr⁻¹ in controls and +1.3 ± 0.9 mm yr⁻¹ with phosphorus (Table 1, means ± SE across three transects per group). Negative and positive residuals indicate net contraction and expansion below the marker. The zone-by-fertilizer interaction across the complete design gave F = 4.93, P ≤ 0.01. Root growth, decomposition and compaction contributions to that residual were not independently partitioned by these slope measurements. |
| E4 | DOI:10.1111/j.1466-8238.2007.00317.x; Methods, root accumulation; Table 1, fine roots | supports | Fine roots of diameter ≤ 2.5 mm accumulated in duplicate ingrowth bags in the peat. Material recovered at six-month intervals was dried and weighed, and the masses of live and dead roots were combined over a year. Interior control and phosphorus means were 43 ± 24 and 339 ± 44 g m⁻² yr⁻¹ (Table 1, mean ± SE for three transects per arm). The full-design fertilizer-by-zone interaction gave F = 3.95, P ≤ 0.05. Fine roots were measured as accumulated mass, so this result does not quantify their contribution to elevation change. |

## Limits And Additional Notes

- Independent fertilizer allocation was at the transect level. Elevation and accretion were estimated from repeated field readings. Their difference yields subsurface movement relative to the limestone benchmark. The geological core history and model of root-derived volume are separate analyses.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T072332Z-twin-cays-peat-accretion-and-subsurface-change
kind: record
repository: CultureBotAI/HabitatMech
title: Review surface deposition and root accumulation in Twin Cays intertidal peat
started_at: '2026-12-18T07:21:25.426149Z'
finished_at: '2026-12-18T07:23:32.605404Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigators’ paper including the field methods, Table
    1 and Figure 2, and compared the three-year slope tests with the split-plot tests
    for fertilizer and zone. A separate reader checked the original measurements,
    design and tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Interior control and phosphorus plots had benchmark-relative elevation slopes
  of −3.7 ± 1.0 and +4.8 ± 1.0 mm yr⁻¹ over three years (Table 1, mean ± SE over three
  transects per group). At each visit, 36 pin readings were averaged per surface elevation
  table anchored in underlying limestone. In Figure 2 each of these interior slopes
  differs from zero. The split-plot fertilizer-by-zone interaction for elevation across
  all arms was F = 10.1, P ≤ 0.001. Surface material deposited above a white carbonate-sand
  marker was measured at four positions per core and averaged. The marker tracks the
  thickness of newly deposited material, including organic matter. At interior plots
  the three-year slopes were 0.7 ± 0.3 and 3.5 ± 0.1 mm yr⁻¹ in the control and phosphorus
  groups, respectively (Table 1, mean ± SE over three transects). Figure 2 marks the
  phosphorus slope as different from zero. The interior control slope did not differ
  from zero. In the split-plot ANOVA, fertilizer (F = 2.26), zone (F = 0.08) and their
  interaction (F = 0.63) were each nonsignificant for surface accretion. The within-arm
  slope tests do not compare the two fertilizer groups.
source:
  git_revision: 4d324a86e837ef1facda3199476a7ea1f6c80433
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mangrove_soil.yaml
    sha256: f87f9e96089384eeccfd46ece78c5209b499d4b585b1a2a4b6c1d0b110c1a2f0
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
  - path: data/habitats/aquatic/mangrove_soil.yaml
    sha256: f26574234fabdf05370a1754e23e0c37d267db54e9affe84689ac992fa2e2c08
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261215T224928Z-twin-cays-mangrove-soil/review.yaml
    sha256: cd5a19d1615f935a0d6452cb9bf60cc4a90a2dfa59a5d4182edbbcaa94b21140
    role: context
  - path: reviews/structured/20261217T124941Z-thuwal-mangrove-biome-soil-carbon-and-nitrogen/review.yaml
    sha256: a54dc68910334cdf033b584ab2793399b50a6d3c692e4f87a3d9a1c1e84d98d0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.abc3a7c55b
  label: marine intertidal mangrove soil
  path: data/habitats/aquatic/mangrove_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Authoritative study graph
scope:
  description: McKee, Cahoon and Feller studied interior mangrove peat at three sites
    in the Twin Cays archipelago, Belize. At each site, one transect was randomly
    assigned to each of three groups (control, N or P), with one plot in each of the
    fringe, transition and interior zones on that transect. The 27 plots supplied
    three independent transects per interior treatment. Controls received the same
    holes without fertilizer.
  selection: The frozen GOLD path is Environmental > Aquatic > Marine > Intertidal
    zone > Mangrove soil (50 organism assertions). This independent field study sampled
    tidal peat beneath the interior mangroves at Twin Cays.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.abc3a7c55b
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1111/j.1466-8238.2007.00317.x
  locator: Manipulative experiment and Statistical analyses; Figure 1
  summary: McKee, Cahoon and Feller studied interior mangrove peat at three sites
    in the Twin Cays archipelago, Belize. At each site, one transect was randomly
    assigned to each of three groups (control, N or P), with one plot in each of the
    fringe, transition and interior zones on that transect. The 27 plots supplied
    three independent transects per interior treatment. Controls received the same
    holes without fertilizer.
  snapshot_sha256: 4a55bc369fd88d25d25175d515f5454576d8a15bb37adae97932886e305c9990
  accessed_at: '2026-12-18T07:23:32.605404Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/j.1466-8238.2007.00317.x
  locator: Figure 2 and Table 1, interior control and phosphorus; column 1 and fertilizer
    × zone
  summary: Interior control and phosphorus plots had benchmark-relative elevation
    slopes of −3.7 ± 1.0 and +4.8 ± 1.0 mm yr⁻¹ over three years (Table 1, mean ±
    SE over three transects per group). At each visit, 36 pin readings were averaged
    per surface elevation table anchored in underlying limestone. In Figure 2 each
    of these interior slopes differs from zero. The split-plot fertilizer-by-zone
    interaction for elevation across all arms was F = 10.1, P ≤ 0.001.
  snapshot_sha256: 4a55bc369fd88d25d25175d515f5454576d8a15bb37adae97932886e305c9990
  accessed_at: '2026-12-18T07:23:32.605404Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/j.1466-8238.2007.00317.x
  locator: Methods, marker horizons; Table 1, surface accretion and subsurface change
  summary: Surface material deposited above a white carbonate-sand marker was measured
    at four positions per core and averaged. The marker tracks the thickness of newly
    deposited material, including organic matter. At interior plots the three-year
    slopes were 0.7 ± 0.3 and 3.5 ± 0.1 mm yr⁻¹ in the control and phosphorus groups,
    respectively (Table 1, mean ± SE over three transects). Figure 2 marks the phosphorus
    slope as different from zero. The interior control slope did not differ from zero.
    In the split-plot ANOVA, fertilizer (F = 2.26), zone (F = 0.08) and their interaction
    (F = 0.63) were each nonsignificant for surface accretion. The within-arm slope
    tests do not compare the two fertilizer groups. The authors subtracted the measured
    marker-horizon accretion slope from the benchmark-relative elevation slope. The
    resulting subsurface change for the interior peat was −4.4 ± 1.1 mm yr⁻¹ in controls
    and +1.3 ± 0.9 mm yr⁻¹ with phosphorus (Table 1, means ± SE across three transects
    per group). Negative and positive residuals indicate net contraction and expansion
    below the marker. The zone-by-fertilizer interaction across the complete design
    gave F = 4.93, P ≤ 0.01. Root growth, decomposition and compaction contributions
    to that residual were not independently partitioned by these slope measurements.
  snapshot_sha256: 4a55bc369fd88d25d25175d515f5454576d8a15bb37adae97932886e305c9990
  accessed_at: '2026-12-18T07:23:32.605404Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1111/j.1466-8238.2007.00317.x
  locator: Methods, root accumulation; Table 1, fine roots
  summary: Fine roots of diameter ≤ 2.5 mm accumulated in duplicate ingrowth bags
    in the peat. Material recovered at six-month intervals was dried and weighed,
    and the masses of live and dead roots were combined over a year. Interior control
    and phosphorus means were 43 ± 24 and 339 ± 44 g m⁻² yr⁻¹ (Table 1, mean ± SE
    for three transects per arm). The full-design fertilizer-by-zone interaction gave
    F = 3.95, P ≤ 0.05. Fine roots were measured as accumulated mass, so this result
    does not quantify their contribution to elevation change.
  snapshot_sha256: 4a55bc369fd88d25d25175d515f5454576d8a15bb37adae97932886e305c9990
  accessed_at: '2026-12-18T07:23:32.605404Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/mangrove_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/twin-cays-peat-accretion-and-subsurface-change/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/twin-cays-peat-accretion-and-subsurface-change/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/twin-cays-peat-accretion-and-subsurface-change/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Benchmark-relative elevation, direct surface deposition, the subsurface residual,
    and measured dry root mass
  outcome: concern
  summary: Fine roots of diameter ≤ 2.5 mm accumulated in duplicate ingrowth bags
    in the peat. Material recovered at six-month intervals was dried and weighed,
    and the masses of live and dead roots were combined over a year. Interior control
    and phosphorus means were 43 ± 24 and 339 ± 44 g m⁻² yr⁻¹ (Table 1, mean ± SE
    for three transects per arm). The full-design fertilizer-by-zone interaction gave
    F = 3.95, P ≤ 0.05. Fine roots were measured as accumulated mass, so this result
    does not quantify their contribution to elevation change. The authors subtracted
    the measured marker-horizon accretion slope from the benchmark-relative elevation
    slope. The resulting subsurface change for the interior peat was −4.4 ± 1.1 mm
    yr⁻¹ in controls and +1.3 ± 0.9 mm yr⁻¹ with phosphorus (Table 1, means ± SE across
    three transects per group). Negative and positive residuals indicate net contraction
    and expansion below the marker. The zone-by-fertilizer interaction across the
    complete design gave F = 4.93, P ≤ 0.01. Root growth, decomposition and compaction
    contributions to that residual were not independently partitioned by these slope
    measurements.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: twin-cays-peat-accretion-and-subsurface-change
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph types the recovered root mass as a biological process and omits
    the deposition measurement needed to distinguish surface and subsurface change
  description: The two field measurements have different reference levels. The benchmark-relative
    elevation response and a nonzero within-arm accretion slope cannot establish that
    phosphorus changed material deposition relative to controls. Subsurface change
    is computed as their difference. The bag endpoint is annual recovered dry root
    mass.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the measured marker-horizon accretion and the calculated subsurface
    residual. Specify their units, field replication, zone interaction and slope tests,
    and classify accumulated fine-root dry mass as a measured quantity.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify positions, marker and benchmark reference levels and the three independent
    transects.
  - Check the Table 1 accretion null separately from the plotted individual-slope
    tests.
  - Preserve both other native mangrove soil studies and source membership.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Authoritative study graph
limitations:
- Independent fertilizer allocation was at the transect level. Elevation and accretion
  were estimated from repeated field readings. Their difference yields subsurface
  movement relative to the limestone benchmark. The geological core history and model
  of root-derived volume are separate analyses.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224928Z-twin-cays-mangrove-soil
  relationship: Rechecks soil elevation and root mass in the same field comparison
    and distinguishes additional physical measurements.
```
