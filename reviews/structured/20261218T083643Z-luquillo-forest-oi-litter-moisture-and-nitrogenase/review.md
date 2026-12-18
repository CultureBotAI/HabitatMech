# Nitrogenase activity in Luquillo Oi litter under field nitrogen addition and experimental wetting

- Review: 20261218T083643Z-luquillo-forest-oi-litter-moisture-and-nitrogenase
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T08:34:51.338082Z
- Finished UTC: 2026-12-18T08:36:43.293955Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two Puerto Rican tropical forests, bulk Oi litter from fertilized plots had lower mean nitrogenase activity and lower carbon-to-nitrogen ratios. Increasing moisture in a separate laboratory experiment raised bulk-litter activity. Within the upper forest, paired field samples showed higher activity in leaf litter even though the fine wood held more water.

## Scope And Provenance

Review recognizable leaf and fine woody litter from the full Oi depth at Bisley and Icacos. Compare field fertilization, experimental moisture and paired litter constituents within their respective samples.

Selection: The native GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tropical forest &gt; O horizon/Organic layer (gold.ecosystem:6017). The paper independently documents the sampled layer in Luquillo forest plots. The record has no specimen count connecting the experimental plots to GOLD.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 119610ac2a9b8a7651b13eea79c7d92aa967d5c2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1683146938 | data/habitats/terrestrial/o_horizon_organic_layer.yaml | generated | tropical forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogenase activity of the Luquillo Oi horizon

evidence: supported. Targets: habitatmech:GOLD.1683146938.

The authors sampled the complete recognizable litter layer down to mineral soil, retaining leaf material and pieces of wood under 2 cm in diameter. The field comparison used ten bulk samples per plot in 2004, at Bisley (260 m) and Icacos (640 m). Three pairs of plots in each forest received either the control treatment or 50 kg N/ha/year as ammonium nitrate in two annual applications beginning in 2002. The plot was the treatment unit. Control and fertilized means were 2.0 ± 0.5 and 0.5 ± 0.1 at Bisley, and 1.2 ± 0.2 and 0.1 ± 0.03 at Icacos (nmol acetylene reduced/g dry litter/h, mean ± SE, three plots). Site-specific means share a statistical grouping letter within each forest. Carbon-to-nitrogen ratios in control and fertilized plots were 41 ± 5 and 31 ± 2 at Bisley, and 53 ± 2 and 46 ± 0.3 at Icacos (mean ± SE). Bisley’s groups had distinct letters. The Icacos groups shared a letter. For the 2005 laboratory experiment, litter from ten locations per control plot was pooled by plot and assigned to three moisture regimes. After four days the dry and wet treatments held 0.6 ± 0.1 and 2.7 ± 0.1 g water/g dry material. Across forests and treatments, wetter bulk litter had greater activity. Moisture explained 21% of the variation. The authors reported F = 11 for the moisture effect and P &lt; 0.01. At 30 paired locations in the upper-elevation control plots, researchers measured fallen leaves and fine woody material separately. These paired specimens were distinct from the pooled litter used in the wetting experiment. Leaves had higher nitrogenase activity than fine wood, 1.1 ± 0.2 versus 0.6 ± 0.1 nmol acetylene reduced/g dry material/h. Material type, moisture and their interaction predicted activity. Fine wood contained 1.7 ± 0.1 g water/g dry material compared with 1.2 ± 0.1 in leaf litter. The wetter material therefore had the lower average activity in this field comparison.

## Findings

### F1: The tropical O horizon record lacks the Luquillo litter moisture and nitrogenase measurements

minor / open / confirmed; issue key: luquillo-forest-oi-litter-moisture-and-nitrogenase.

The authors sampled the complete recognizable litter layer down to mineral soil, retaining leaf material and pieces of wood under 2 cm in diameter. The field comparison used ten bulk samples per plot in 2004, at Bisley (260 m) and Icacos (640 m). Three pairs of plots in each forest received either the control treatment or 50 kg N/ha/year as ammonium nitrate in two annual applications beginning in 2002. The plot was the treatment unit. Control and fertilized means were 2.0 ± 0.5 and 0.5 ± 0.1 at Bisley, and 1.2 ± 0.2 and 0.1 ± 0.03 at Icacos (nmol acetylene reduced/g dry litter/h, mean ± SE, three plots). Site-specific means share a statistical grouping letter within each forest. Carbon-to-nitrogen ratios in control and fertilized plots were 41 ± 5 and 31 ± 2 at Bisley, and 53 ± 2 and 46 ± 0.3 at Icacos (mean ± SE). Bisley’s groups had distinct letters. The Icacos groups shared a letter. For the 2005 laboratory experiment, litter from ten locations per control plot was pooled by plot and assigned to three moisture regimes. After four days the dry and wet treatments held 0.6 ± 0.1 and 2.7 ± 0.1 g water/g dry material. Across forests and treatments, wetter bulk litter had greater activity. Moisture explained 21% of the variation. The authors reported F = 11 for the moisture effect and P &lt; 0.01. At 30 paired locations in the upper-elevation control plots, researchers measured fallen leaves and fine woody material separately. These paired specimens were distinct from the pooled litter used in the wetting experiment. Leaves had higher nitrogenase activity than fine wood, 1.1 ± 0.2 versus 0.6 ± 0.1 nmol acetylene reduced/g dry material/h. Material type, moisture and their interaction predicted activity. Fine wood contained 1.7 ± 0.1 g water/g dry material compared with 1.2 ± 0.1 in leaf litter. The wetter material therefore had the lower average activity in this field comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add plot-level Oi fertilization measurements, a controlled litter-moisture experiment and paired leaf and fine wood field measurements.

- Compare the sampled soil compartment, plot replication, units and error estimates against the original Methods and Table 1.
- Check figure-level model results, treatments and the limits of site-specific comparisons in the Results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizon_organic_layer.yaml; Native identity and source attestation | supports | The native GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tropical forest &gt; O horizon/Organic layer (gold.ecosystem:6017). The paper independently documents the sampled layer in Luquillo forest plots. The record has no specimen count connecting the experimental plots to GOLD. |
| E2 | https://doi.org/10.1007/s10021-009-9290-0; Soils and Forest Floor, p. 1302 | supports | The authors sampled the complete recognizable litter layer down to mineral soil, retaining leaf material and pieces of wood under 2 cm in diameter. The field comparison used ten bulk samples per plot in 2004, at Bisley (260 m) and Icacos (640 m). |
| E3 | https://doi.org/10.1007/s10021-009-9290-0; Study Site, p. 1301 | supports | Three pairs of plots in each forest received either the control treatment or 50 kg N/ha/year as ammonium nitrate in two annual applications beginning in 2002. The plot was the treatment unit. |
| E4 | https://doi.org/10.1007/s10021-009-9290-0; Table 1, forest-floor rows and footnote, p. 1306. Effects of Nitrogen Fertilization, p. 1308 | supports | Control and fertilized means were 2.0 ± 0.5 and 0.5 ± 0.1 at Bisley, and 1.2 ± 0.2 and 0.1 ± 0.03 at Icacos (nmol acetylene reduced/g dry litter/h, mean ± SE, three plots). Site-specific means share a statistical grouping letter within each forest. |
| E5 | https://doi.org/10.1007/s10021-009-9290-0; Table 1, forest-floor chemistry rows, p. 1306 | supports | Carbon-to-nitrogen ratios in control and fertilized plots were 41 ± 5 and 31 ± 2 at Bisley, and 53 ± 2 and 46 ± 0.3 at Icacos (mean ± SE). Bisley’s groups had distinct letters. The Icacos groups shared a letter. |
| E6 | https://doi.org/10.1007/s10021-009-9290-0; Soils and Forest Floor, pp. 1302–1303 | supports | For the 2005 laboratory experiment, litter from ten locations per control plot was pooled by plot and assigned to three moisture regimes. After four days the dry and wet treatments held 0.6 ± 0.1 and 2.7 ± 0.1 g water/g dry material. |
| E7 | https://doi.org/10.1007/s10021-009-9290-0; Figure 2B and Environmental Controls on Nitrogen Fixation, p. 1307 | supports | Across forests and treatments, wetter bulk litter had greater activity. Moisture explained 21% of the variation. The authors reported F = 11 for the moisture effect and P &lt; 0.01. |
| E8 | https://doi.org/10.1007/s10021-009-9290-0; Soils and Forest Floor, p. 1302 | supports | At 30 paired locations in the upper-elevation control plots, researchers measured fallen leaves and fine woody material separately. These paired specimens were distinct from the pooled litter used in the wetting experiment. |
| E9 | https://doi.org/10.1007/s10021-009-9290-0; Environmental Controls on Nitrogen Fixation, p. 1307 | supports | Leaves had higher nitrogenase activity than fine wood, 1.1 ± 0.2 versus 0.6 ± 0.1 nmol acetylene reduced/g dry material/h. Material type, moisture and their interaction predicted activity. |
| E10 | https://doi.org/10.1007/s10021-009-9290-0; Environmental Controls on Nitrogen Fixation, p. 1307 | supports | Fine wood contained 1.7 ± 0.1 g water/g dry material compared with 1.2 ± 0.1 in leaf litter. The wetter material therefore had the lower average activity in this field comparison. |

## Limits And Additional Notes

- The two sites each had three plot pairs. Their control and fertilized activity means share statistical grouping letters within each site. The treatment-by-compartment interaction concerns the wider analysis.
- Methods date the main field litter collection to July and August 2004. One Results comparison with laboratory controls calls it June 2004. The graph identifies the field series by year.
- The laboratory moisture treatment used pooled control-plot litter. The leaf versus fine wood field analysis was confined to 30 paired locations in upper-forest controls. Their substrate contrast includes differences in composition as well as moisture.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T083643Z-luquillo-forest-oi-litter-moisture-and-nitrogenase
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogenase activity in Luquillo Oi litter under field nitrogen addition and
  experimental wetting
started_at: '2026-12-18T08:34:51.338082Z'
finished_at: '2026-12-18T08:36:43.293955Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the publisher article, compared the plot and assay designs
    with the results, and checked the current owner and its previous soil review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In two Puerto Rican tropical forests, bulk Oi litter from fertilized plots
  had lower mean nitrogenase activity and lower carbon-to-nitrogen ratios. Increasing
  moisture in a separate laboratory experiment raised bulk-litter activity. Within
  the upper forest, paired field samples showed higher activity in leaf litter even
  though the fine wood held more water.
source:
  git_revision: 119610ac2a9b8a7651b13eea79c7d92aa967d5c2
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
    sha256: fcd6f98f374c8d3d11a0e29775fb5499eb6abcb5bf78968762cd8e1de5d071e3
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T053128Z-hawaii-young-forest-organic-soil-nitrogen-history/review.yaml
    sha256: 30af8de08e23bd20590471b6174e9b629ac090f429f57e3ae6e4ce24a75ab104
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1683146938
  label: tropical forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
scope:
  description: Review recognizable leaf and fine woody litter from the full Oi depth
    at Bisley and Icacos. Compare field fertilization, experimental moisture and paired
    litter constituents within their respective samples.
  selection: The native GOLD path is Environmental > Terrestrial > Soil > Tropical
    forest > O horizon/Organic layer (gold.ecosystem:6017). The paper independently
    documents the sampled layer in Luquillo forest plots. The record has no specimen
    count connecting the experimental plots to GOLD.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1683146938
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path is Environmental > Terrestrial > Soil > Tropical forest
    > O horizon/Organic layer (gold.ecosystem:6017). The paper independently documents
    the sampled layer in Luquillo forest plots. The record has no specimen count connecting
    the experimental plots to GOLD.
  snapshot_sha256: fcd6f98f374c8d3d11a0e29775fb5499eb6abcb5bf78968762cd8e1de5d071e3
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Soils and Forest Floor, p. 1302
  summary: The authors sampled the complete recognizable litter layer down to mineral
    soil, retaining leaf material and pieces of wood under 2 cm in diameter. The field
    comparison used ten bulk samples per plot in 2004, at Bisley (260 m) and Icacos
    (640 m).
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Study Site, p. 1301
  summary: Three pairs of plots in each forest received either the control treatment
    or 50 kg N/ha/year as ammonium nitrate in two annual applications beginning in
    2002. The plot was the treatment unit.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Table 1, forest-floor rows and footnote, p. 1306. Effects of Nitrogen Fertilization,
    p. 1308
  summary: Control and fertilized means were 2.0 ± 0.5 and 0.5 ± 0.1 at Bisley, and
    1.2 ± 0.2 and 0.1 ± 0.03 at Icacos (nmol acetylene reduced/g dry litter/h, mean
    ± SE, three plots). Site-specific means share a statistical grouping letter within
    each forest.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Table 1, forest-floor chemistry rows, p. 1306
  summary: Carbon-to-nitrogen ratios in control and fertilized plots were 41 ± 5 and
    31 ± 2 at Bisley, and 53 ± 2 and 46 ± 0.3 at Icacos (mean ± SE). Bisley’s groups
    had distinct letters. The Icacos groups shared a letter.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Soils and Forest Floor, pp. 1302–1303
  summary: For the 2005 laboratory experiment, litter from ten locations per control
    plot was pooled by plot and assigned to three moisture regimes. After four days
    the dry and wet treatments held 0.6 ± 0.1 and 2.7 ± 0.1 g water/g dry material.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Figure 2B and Environmental Controls on Nitrogen Fixation, p. 1307
  summary: Across forests and treatments, wetter bulk litter had greater activity.
    Moisture explained 21% of the variation. The authors reported F = 11 for the moisture
    effect and P < 0.01.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Soils and Forest Floor, p. 1302
  summary: At 30 paired locations in the upper-elevation control plots, researchers
    measured fallen leaves and fine woody material separately. These paired specimens
    were distinct from the pooled litter used in the wetting experiment.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Environmental Controls on Nitrogen Fixation, p. 1307
  summary: Leaves had higher nitrogenase activity than fine wood, 1.1 ± 0.2 versus
    0.6 ± 0.1 nmol acetylene reduced/g dry material/h. Material type, moisture and
    their interaction predicted activity.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-009-9290-0
  locator: Environmental Controls on Nitrogen Fixation, p. 1307
  summary: Fine wood contained 1.7 ± 0.1 g water/g dry material compared with 1.2
    ± 0.1 in leaf litter. The wetter material therefore had the lower average activity
    in this field comparison.
  snapshot_sha256: dbd93f13ad5e5db48fc2a9e972c057e33c73af836a375b3cade1119a15c64fe8
  accessed_at: '2026-12-18T08:36:43.293955Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/luquillo-forest-oi-litter-moisture-and-nitrogenase/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/luquillo-forest-oi-litter-moisture-and-nitrogenase/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/luquillo-forest-oi-litter-moisture-and-nitrogenase/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogenase activity of the Luquillo Oi horizon
  outcome: supported
  summary: The authors sampled the complete recognizable litter layer down to mineral
    soil, retaining leaf material and pieces of wood under 2 cm in diameter. The field
    comparison used ten bulk samples per plot in 2004, at Bisley (260 m) and Icacos
    (640 m). Three pairs of plots in each forest received either the control treatment
    or 50 kg N/ha/year as ammonium nitrate in two annual applications beginning in
    2002. The plot was the treatment unit. Control and fertilized means were 2.0 ±
    0.5 and 0.5 ± 0.1 at Bisley, and 1.2 ± 0.2 and 0.1 ± 0.03 at Icacos (nmol acetylene
    reduced/g dry litter/h, mean ± SE, three plots). Site-specific means share a statistical
    grouping letter within each forest. Carbon-to-nitrogen ratios in control and fertilized
    plots were 41 ± 5 and 31 ± 2 at Bisley, and 53 ± 2 and 46 ± 0.3 at Icacos (mean
    ± SE). Bisley’s groups had distinct letters. The Icacos groups shared a letter.
    For the 2005 laboratory experiment, litter from ten locations per control plot
    was pooled by plot and assigned to three moisture regimes. After four days the
    dry and wet treatments held 0.6 ± 0.1 and 2.7 ± 0.1 g water/g dry material. Across
    forests and treatments, wetter bulk litter had greater activity. Moisture explained
    21% of the variation. The authors reported F = 11 for the moisture effect and
    P < 0.01. At 30 paired locations in the upper-elevation control plots, researchers
    measured fallen leaves and fine woody material separately. These paired specimens
    were distinct from the pooled litter used in the wetting experiment. Leaves had
    higher nitrogenase activity than fine wood, 1.1 ± 0.2 versus 0.6 ± 0.1 nmol acetylene
    reduced/g dry material/h. Material type, moisture and their interaction predicted
    activity. Fine wood contained 1.7 ± 0.1 g water/g dry material compared with 1.2
    ± 0.1 in leaf litter. The wetter material therefore had the lower average activity
    in this field comparison.
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
findings:
- finding_id: F1
  issue_key: luquillo-forest-oi-litter-moisture-and-nitrogenase
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical O horizon record lacks the Luquillo litter moisture and nitrogenase
    measurements
  description: The authors sampled the complete recognizable litter layer down to
    mineral soil, retaining leaf material and pieces of wood under 2 cm in diameter.
    The field comparison used ten bulk samples per plot in 2004, at Bisley (260 m)
    and Icacos (640 m). Three pairs of plots in each forest received either the control
    treatment or 50 kg N/ha/year as ammonium nitrate in two annual applications beginning
    in 2002. The plot was the treatment unit. Control and fertilized means were 2.0
    ± 0.5 and 0.5 ± 0.1 at Bisley, and 1.2 ± 0.2 and 0.1 ± 0.03 at Icacos (nmol acetylene
    reduced/g dry litter/h, mean ± SE, three plots). Site-specific means share a statistical
    grouping letter within each forest. Carbon-to-nitrogen ratios in control and fertilized
    plots were 41 ± 5 and 31 ± 2 at Bisley, and 53 ± 2 and 46 ± 0.3 at Icacos (mean
    ± SE). Bisley’s groups had distinct letters. The Icacos groups shared a letter.
    For the 2005 laboratory experiment, litter from ten locations per control plot
    was pooled by plot and assigned to three moisture regimes. After four days the
    dry and wet treatments held 0.6 ± 0.1 and 2.7 ± 0.1 g water/g dry material. Across
    forests and treatments, wetter bulk litter had greater activity. Moisture explained
    21% of the variation. The authors reported F = 11 for the moisture effect and
    P < 0.01. At 30 paired locations in the upper-elevation control plots, researchers
    measured fallen leaves and fine woody material separately. These paired specimens
    were distinct from the pooled litter used in the wetting experiment. Leaves had
    higher nitrogenase activity than fine wood, 1.1 ± 0.2 versus 0.6 ± 0.1 nmol acetylene
    reduced/g dry material/h. Material type, moisture and their interaction predicted
    activity. Fine wood contained 1.7 ± 0.1 g water/g dry material compared with 1.2
    ± 0.1 in leaf litter. The wetter material therefore had the lower average activity
    in this field comparison.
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
  - E8
  - E9
  - E10
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add plot-level Oi fertilization measurements, a controlled litter-moisture
    experiment and paired leaf and fine wood field measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the sampled soil compartment, plot replication, units and error estimates
    against the original Methods and Table 1.
  - Check figure-level model results, treatments and the limits of site-specific comparisons
    in the Results.
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
limitations:
- The two sites each had three plot pairs. Their control and fertilized activity means
  share statistical grouping letters within each site. The treatment-by-compartment
  interaction concerns the wider analysis.
- Methods date the main field litter collection to July and August 2004. One Results
  comparison with laboratory controls calls it June 2004. The graph identifies the
  field series by year.
- The laboratory moisture treatment used pooled control-plot litter. The leaf versus
  fine wood field analysis was confined to 30 paired locations in upper-forest controls.
  Their substrate contrast includes differences in composition as well as moisture.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T053128Z-hawaii-young-forest-organic-soil-nitrogen-history
  relationship: follows_up
```
