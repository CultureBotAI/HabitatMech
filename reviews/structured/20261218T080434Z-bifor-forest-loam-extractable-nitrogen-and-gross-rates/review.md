# Review extractable nitrogen pools and gross nitrogen transformations in the BIFoR forest loam

- Review: 20261218T080434Z-bifor-forest-loam-extractable-nitrogen-and-gross-rates
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T08:03:23.901322Z
- Finished UTC: 2026-12-18T08:04:34.104840Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Moisture-corrected soil N concentrations (µg N/g soil) come from the harvested field soil. The gross transformation rates (µg N/g soil/day) are estimates from separate post-collection isotope assays. Concentrations and rates have different time bases and cannot identify one another. The authors report that gross nitrification was almost always undetectable in O-horizon assays. Figure 3 gives NA for the treatment comparison and displays no O-horizon gross nitrification bars. The standing nitrate pool increased under both field treatments. The available assays do not resolve a treatment contrast in the gross nitrate production rate. The reported 95% higher gross nitrification under high C:N occurred in separate 41 µm exclusion bags.

## Scope And Provenance

At BIFoR in Staffordshire, England, Rumeau et al. applied two artificial root-exudate solutions and a matched water–CaCl₂ control in four blocks adjacent to the forest CO₂ enrichment experiment. Each block contained one 0.96 m² plot per arm. The O horizon was approximately 7 cm thick, with 41% sand, 43% silt and 16% clay. The authors describe it as sandy loam. The frozen record retains its GOLD forest-soil-in-loam scope.

Selection: At BIFoR in Staffordshire, England, Rumeau et al. applied two artificial root-exudate solutions and a matched water–CaCl₂ control in four blocks adjacent to the forest CO₂ enrichment experiment. Each block contained one 0.96 m² plot per arm. The O horizon was approximately 7 cm thick, with 41% sand, 43% silt and 16% clay. The authors describe it as sandy loam. The frozen record retains its GOLD forest-soil-in-loam scope.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d9784fed01adef99d9dff9dab8fa1487d6db0a5d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.355d101579 | data/habitats/terrestrial/forest_soil__401ebd78.yaml | generated | loam forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |

## Scientific And Domain Assessments

### Standing ammonium and nitrate versus post-collection nitrogen transformation rates

graph: concern. Targets: habitatmech:GOLD.355d101579.

In December 2022, after six months, three O-horizon cores were composited per plot (four independent field plots per arm, twelve in all). The low and high C:N solutions had ratios of 4.4 and 7.4 and differed in amino acids, sugars, organic acids and total N. Treatments were mixtures. The O-horizon observations are separate from the 1 and 41 µm exclusion bags. Figure 2a shows approximately 5, 235 and 305 µg extractable NH₄-N g⁻¹ soil in the water control, low-C:N and high-C:N arms, respectively. Bars are means ± SE of four plot composites per arm. Tukey letters b, a and a identify each mixture as higher than the control at P &lt; 0.05; the mixture means share a letter. The researchers measured extracted ammonium and moisture-corrected the soil mass. Figure 2a shows approximately 10, 33 and 54 µg extractable NO₃-N g⁻¹ soil for control, low C:N and high C:N, respectively (means ± SE, four plots per arm). The groups have letters b, a and a. Each mixture differed from the control at P &lt; 0.05. The two mixtures shared a letter. Nitrate concentration describes the standing extractable pool at harvest. For the same three O-horizon treatment arms, Figure 3 shows mean gross N mineralization of approximately 10, 6 and 22 µg N g⁻¹ soil d⁻¹ (control, low C:N and high C:N, respectively, means ± SE, four plots per arm). The values estimate production by ¹⁵N pool dilution over 24 h at 15 °C after field sampling. The P = 0.05 printed on this panel is the overall O-horizon treatment test. It supplies no pairwise P for the high-C:N arm against the control.

## Findings

### F1: Two soil concentrations are represented as chemical identities and a 24 h tracer rate as a community process

minor / open / confirmed; issue key: bifor-forest-loam-extractable-nitrogen-and-gross-rates.

Figure 2a shows approximately 5, 235 and 305 µg extractable NH₄-N g⁻¹ soil in the water control, low-C:N and high-C:N arms, respectively. Bars are means ± SE of four plot composites per arm. Tukey letters b, a and a identify each mixture as higher than the control at P &lt; 0.05; the mixture means share a letter. The researchers measured extracted ammonium and moisture-corrected the soil mass. Figure 2a shows approximately 10, 33 and 54 µg extractable NO₃-N g⁻¹ soil for control, low C:N and high C:N, respectively (means ± SE, four plots per arm). The groups have letters b, a and a. Each mixture differed from the control at P &lt; 0.05. The two mixtures shared a letter. Nitrate concentration describes the standing extractable pool at harvest. For the same three O-horizon treatment arms, Figure 3 shows mean gross N mineralization of approximately 10, 6 and 22 µg N g⁻¹ soil d⁻¹ (control, low C:N and high C:N, respectively, means ± SE, four plots per arm). The values estimate production by ¹⁵N pool dilution over 24 h at 15 °C after field sampling. The P = 0.05 printed on this panel is the overall O-horizon treatment test. It supplies no pairwise P for the high-C:N arm against the control. The authors report that gross nitrification was almost always undetectable in O-horizon assays. Figure 3 gives NA for the treatment comparison and displays no O-horizon gross nitrification bars. The standing nitrate pool increased under both field treatments. The available assays do not resolve a treatment contrast in the gross nitrate production rate. The reported 95% higher gross nitrification under high C:N occurred in separate 41 µm exclusion bags.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the ammonium and nitrate concentrations and the gross mineralization rate as quantitative endpoints, and distinguish an undetectable nitrate-production contrast from the observed field nitrate concentrations.

- Verify the three O-horizon concentration means and Tukey letters against Figure 2a.
- Check the 24 h assay time and the panel-specific statistical tests and limits in Figure 3.
- Preserve all other studies, the original GOLD path, existing edge IDs and their supported treatment comparisons.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1016/j.soilbio.2025.109856; Methods §§2.1–2.4, design, December composite sampling and field soil extraction | supports | At BIFoR in Staffordshire, England, Rumeau et al. applied two artificial root-exudate solutions and a matched water–CaCl₂ control in four blocks adjacent to the forest CO₂ enrichment experiment. Each block contained one 0.96 m² plot per arm. The O horizon was approximately 7 cm thick, with 41% sand, 43% silt and 16% clay. The authors describe it as sandy loam. The frozen record retains its GOLD forest-soil-in-loam scope. In December 2022, after six months, three O-horizon cores were composited per plot (four independent field plots per arm, twelve in all). The low and high C:N solutions had ratios of 4.4 and 7.4 and differed in amino acids, sugars, organic acids and total N. Treatments were mixtures. The O-horizon observations are separate from the 1 and 41 µm exclusion bags. |
| E2 | DOI:10.1016/j.soilbio.2025.109856; Results §3.1, Fig. 2a and caption, inorganic N pools in unbagged O-horizon soil | supports | Figure 2a shows approximately 5, 235 and 305 µg extractable NH₄-N g⁻¹ soil in the water control, low-C:N and high-C:N arms, respectively. Bars are means ± SE of four plot composites per arm. Tukey letters b, a and a identify each mixture as higher than the control at P &lt; 0.05; the mixture means share a letter. The researchers measured extracted ammonium and moisture-corrected the soil mass. Figure 2a shows approximately 10, 33 and 54 µg extractable NO₃-N g⁻¹ soil for control, low C:N and high C:N, respectively (means ± SE, four plots per arm). The groups have letters b, a and a. Each mixture differed from the control at P &lt; 0.05. The two mixtures shared a letter. Nitrate concentration describes the standing extractable pool at harvest. |
| E3 | DOI:10.1016/j.soilbio.2025.109856; Methods §§2.5–2.6, Results §3.2 and Figure 3, 24 h gross N mineralization and immobilization | supports | For the same three O-horizon treatment arms, Figure 3 shows mean gross N mineralization of approximately 10, 6 and 22 µg N g⁻¹ soil d⁻¹ (control, low C:N and high C:N, respectively, means ± SE, four plots per arm). The values estimate production by ¹⁵N pool dilution over 24 h at 15 °C after field sampling. The P = 0.05 printed on this panel is the overall O-horizon treatment test. It supplies no pairwise P for the high-C:N arm against the control. Figure 3 shows mean ammonium immobilization of approximately 7, 6 and 15 µg N g⁻¹ soil d⁻¹, in control, low-C:N and high-C:N O-horizon soil. The three-arm treatment test gave P = 0.24, with four plot composites per arm. This 24 h laboratory rate was estimated from isotope-pool dilution and concentration change. |
| E4 | DOI:10.1016/j.soilbio.2025.109856; Results §3.2 and Figure 3, caption and O-horizon detection limits | supports | The authors report that gross nitrification was almost always undetectable in O-horizon assays. Figure 3 gives NA for the treatment comparison and displays no O-horizon gross nitrification bars. The standing nitrate pool increased under both field treatments. The available assays do not resolve a treatment contrast in the gross nitrate production rate. The reported 95% higher gross nitrification under high C:N occurred in separate 41 µm exclusion bags. |

## Limits And Additional Notes

- Moisture-corrected soil N concentrations (µg N/g soil) come from the harvested field soil. The gross transformation rates (µg N/g soil/day) are estimates from separate post-collection isotope assays. Concentrations and rates have different time bases and cannot identify one another.
- The authors report that gross nitrification was almost always undetectable in O-horizon assays. Figure 3 gives NA for the treatment comparison and displays no O-horizon gross nitrification bars. The standing nitrate pool increased under both field treatments. The available assays do not resolve a treatment contrast in the gross nitrate production rate. The reported 95% higher gross nitrification under high C:N occurred in separate 41 µm exclusion bags.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T080434Z-bifor-forest-loam-extractable-nitrogen-and-gross-rates
kind: record
repository: CultureBotAI/HabitatMech
title: Review extractable nitrogen pools and gross nitrogen transformations in the
  BIFoR forest loam
started_at: '2026-12-18T08:03:23.901322Z'
finished_at: '2026-12-18T08:04:34.104840Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently inspected the whole O-horizon panels,
    concentrations, assay-rate denominators, four-block field replication and limits
    of detection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Moisture-corrected soil N concentrations (µg N/g soil) come from the harvested
  field soil. The gross transformation rates (µg N/g soil/day) are estimates from
  separate post-collection isotope assays. Concentrations and rates have different
  time bases and cannot identify one another. The authors report that gross nitrification
  was almost always undetectable in O-horizon assays. Figure 3 gives NA for the treatment
  comparison and displays no O-horizon gross nitrification bars. The standing nitrate
  pool increased under both field treatments. The available assays do not resolve
  a treatment contrast in the gross nitrate production rate. The reported 95% higher
  gross nitrification under high C:N occurred in separate 41 µm exclusion bags.
source:
  git_revision: d9784fed01adef99d9dff9dab8fa1487d6db0a5d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil__401ebd78.yaml
    sha256: 1158a8d1237b81b007e76b3b07cb2f1aadba482d0cae9e320fefaa3018c7d4ac
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/forest_soil__401ebd78.yaml
    sha256: 87cf9831457c8c57b5311cf99f83a6205567fc62875f119c9c61c11f65048d24
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T122725Z-forest-texture-current-applied-followup/review.yaml
    sha256: 0c59ee95ada3ddeffa6baaf32677dde0bf8c5b131d998c9a229469f1d5e976dd
    role: context
  - path: reviews/structured/20261217T180848Z-barbeau-forest-loam-litter-respiration/review.yaml
    sha256: 096512e3c1ebaf998c98a83a4828ba4f64d7ff66cfdd5c82668971c1a86bf6f1
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.355d101579
  label: loam forest soil
  path: data/habitats/terrestrial/forest_soil__401ebd78.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
scope:
  description: At BIFoR in Staffordshire, England, Rumeau et al. applied two artificial
    root-exudate solutions and a matched water–CaCl₂ control in four blocks adjacent
    to the forest CO₂ enrichment experiment. Each block contained one 0.96 m² plot
    per arm. The O horizon was approximately 7 cm thick, with 41% sand, 43% silt and
    16% clay. The authors describe it as sandy loam. The frozen record retains its
    GOLD forest-soil-in-loam scope.
  selection: At BIFoR in Staffordshire, England, Rumeau et al. applied two artificial
    root-exudate solutions and a matched water–CaCl₂ control in four blocks adjacent
    to the forest CO₂ enrichment experiment. Each block contained one 0.96 m² plot
    per arm. The O horizon was approximately 7 cm thick, with 41% sand, 43% silt and
    16% clay. The authors describe it as sandy loam. The frozen record retains its
    GOLD forest-soil-in-loam scope.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.355d101579
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.109856
  locator: Methods §§2.1–2.4, design, December composite sampling and field soil extraction
  summary: At BIFoR in Staffordshire, England, Rumeau et al. applied two artificial
    root-exudate solutions and a matched water–CaCl₂ control in four blocks adjacent
    to the forest CO₂ enrichment experiment. Each block contained one 0.96 m² plot
    per arm. The O horizon was approximately 7 cm thick, with 41% sand, 43% silt and
    16% clay. The authors describe it as sandy loam. The frozen record retains its
    GOLD forest-soil-in-loam scope. In December 2022, after six months, three O-horizon
    cores were composited per plot (four independent field plots per arm, twelve in
    all). The low and high C:N solutions had ratios of 4.4 and 7.4 and differed in
    amino acids, sugars, organic acids and total N. Treatments were mixtures. The
    O-horizon observations are separate from the 1 and 41 µm exclusion bags.
  snapshot_sha256: c87f3731a6390c8d813ea862e198c39db4a430a7906f99d32f429e1ad7cf6500
  accessed_at: '2026-12-18T08:04:34.104840Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.109856
  locator: Results §3.1, Fig. 2a and caption, inorganic N pools in unbagged O-horizon
    soil
  summary: Figure 2a shows approximately 5, 235 and 305 µg extractable NH₄-N g⁻¹ soil
    in the water control, low-C:N and high-C:N arms, respectively. Bars are means
    ± SE of four plot composites per arm. Tukey letters b, a and a identify each mixture
    as higher than the control at P < 0.05; the mixture means share a letter. The
    researchers measured extracted ammonium and moisture-corrected the soil mass.
    Figure 2a shows approximately 10, 33 and 54 µg extractable NO₃-N g⁻¹ soil for
    control, low C:N and high C:N, respectively (means ± SE, four plots per arm).
    The groups have letters b, a and a. Each mixture differed from the control at
    P < 0.05. The two mixtures shared a letter. Nitrate concentration describes the
    standing extractable pool at harvest.
  snapshot_sha256: c87f3731a6390c8d813ea862e198c39db4a430a7906f99d32f429e1ad7cf6500
  accessed_at: '2026-12-18T08:04:34.104840Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.109856
  locator: Methods §§2.5–2.6, Results §3.2 and Figure 3, 24 h gross N mineralization
    and immobilization
  summary: For the same three O-horizon treatment arms, Figure 3 shows mean gross
    N mineralization of approximately 10, 6 and 22 µg N g⁻¹ soil d⁻¹ (control, low
    C:N and high C:N, respectively, means ± SE, four plots per arm). The values estimate
    production by ¹⁵N pool dilution over 24 h at 15 °C after field sampling. The P
    = 0.05 printed on this panel is the overall O-horizon treatment test. It supplies
    no pairwise P for the high-C:N arm against the control. Figure 3 shows mean ammonium
    immobilization of approximately 7, 6 and 15 µg N g⁻¹ soil d⁻¹, in control, low-C:N
    and high-C:N O-horizon soil. The three-arm treatment test gave P = 0.24, with
    four plot composites per arm. This 24 h laboratory rate was estimated from isotope-pool
    dilution and concentration change.
  snapshot_sha256: c87f3731a6390c8d813ea862e198c39db4a430a7906f99d32f429e1ad7cf6500
  accessed_at: '2026-12-18T08:04:34.104840Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.109856
  locator: Results §3.2 and Figure 3, caption and O-horizon detection limits
  summary: The authors report that gross nitrification was almost always undetectable
    in O-horizon assays. Figure 3 gives NA for the treatment comparison and displays
    no O-horizon gross nitrification bars. The standing nitrate pool increased under
    both field treatments. The available assays do not resolve a treatment contrast
    in the gross nitrate production rate. The reported 95% higher gross nitrification
    under high C:N occurred in separate 41 µm exclusion bags.
  snapshot_sha256: c87f3731a6390c8d813ea862e198c39db4a430a7906f99d32f429e1ad7cf6500
  accessed_at: '2026-12-18T08:04:34.104840Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__401ebd78.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bifor-forest-loam-extractable-nitrogen-and-gross-rates/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bifor-forest-loam-extractable-nitrogen-and-gross-rates/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bifor-forest-loam-extractable-nitrogen-and-gross-rates/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Standing ammonium and nitrate versus post-collection nitrogen transformation
    rates
  outcome: concern
  summary: In December 2022, after six months, three O-horizon cores were composited
    per plot (four independent field plots per arm, twelve in all). The low and high
    C:N solutions had ratios of 4.4 and 7.4 and differed in amino acids, sugars, organic
    acids and total N. Treatments were mixtures. The O-horizon observations are separate
    from the 1 and 41 µm exclusion bags. Figure 2a shows approximately 5, 235 and
    305 µg extractable NH₄-N g⁻¹ soil in the water control, low-C:N and high-C:N arms,
    respectively. Bars are means ± SE of four plot composites per arm. Tukey letters
    b, a and a identify each mixture as higher than the control at P < 0.05; the mixture
    means share a letter. The researchers measured extracted ammonium and moisture-corrected
    the soil mass. Figure 2a shows approximately 10, 33 and 54 µg extractable NO₃-N
    g⁻¹ soil for control, low C:N and high C:N, respectively (means ± SE, four plots
    per arm). The groups have letters b, a and a. Each mixture differed from the control
    at P < 0.05. The two mixtures shared a letter. Nitrate concentration describes
    the standing extractable pool at harvest. For the same three O-horizon treatment
    arms, Figure 3 shows mean gross N mineralization of approximately 10, 6 and 22
    µg N g⁻¹ soil d⁻¹ (control, low C:N and high C:N, respectively, means ± SE, four
    plots per arm). The values estimate production by ¹⁵N pool dilution over 24 h
    at 15 °C after field sampling. The P = 0.05 printed on this panel is the overall
    O-horizon treatment test. It supplies no pairwise P for the high-C:N arm against
    the control.
  target_ids:
  - habitatmech:GOLD.355d101579
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bifor-forest-loam-extractable-nitrogen-and-gross-rates
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Two soil concentrations are represented as chemical identities and a 24 h
    tracer rate as a community process
  description: Figure 2a shows approximately 5, 235 and 305 µg extractable NH₄-N g⁻¹
    soil in the water control, low-C:N and high-C:N arms, respectively. Bars are means
    ± SE of four plot composites per arm. Tukey letters b, a and a identify each mixture
    as higher than the control at P < 0.05; the mixture means share a letter. The
    researchers measured extracted ammonium and moisture-corrected the soil mass.
    Figure 2a shows approximately 10, 33 and 54 µg extractable NO₃-N g⁻¹ soil for
    control, low C:N and high C:N, respectively (means ± SE, four plots per arm).
    The groups have letters b, a and a. Each mixture differed from the control at
    P < 0.05. The two mixtures shared a letter. Nitrate concentration describes the
    standing extractable pool at harvest. For the same three O-horizon treatment arms,
    Figure 3 shows mean gross N mineralization of approximately 10, 6 and 22 µg N
    g⁻¹ soil d⁻¹ (control, low C:N and high C:N, respectively, means ± SE, four plots
    per arm). The values estimate production by ¹⁵N pool dilution over 24 h at 15
    °C after field sampling. The P = 0.05 printed on this panel is the overall O-horizon
    treatment test. It supplies no pairwise P for the high-C:N arm against the control.
    The authors report that gross nitrification was almost always undetectable in
    O-horizon assays. Figure 3 gives NA for the treatment comparison and displays
    no O-horizon gross nitrification bars. The standing nitrate pool increased under
    both field treatments. The available assays do not resolve a treatment contrast
    in the gross nitrate production rate. The reported 95% higher gross nitrification
    under high C:N occurred in separate 41 µm exclusion bags.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.355d101579
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify the ammonium and nitrate concentrations and the gross mineralization
    rate as quantitative endpoints, and distinguish an undetectable nitrate-production
    contrast from the observed field nitrate concentrations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three O-horizon concentration means and Tukey letters against Figure
    2a.
  - Check the 24 h assay time and the panel-specific statistical tests and limits
    in Figure 3.
  - Preserve all other studies, the original GOLD path, existing edge IDs and their
    supported treatment comparisons.
  target_ids:
  - habitatmech:GOLD.355d101579
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
limitations:
- Moisture-corrected soil N concentrations (µg N/g soil) come from the harvested field
  soil. The gross transformation rates (µg N/g soil/day) are estimates from separate
  post-collection isotope assays. Concentrations and rates have different time bases
  and cannot identify one another.
- The authors report that gross nitrification was almost always undetectable in O-horizon
  assays. Figure 3 gives NA for the treatment comparison and displays no O-horizon
  gross nitrification bars. The standing nitrate pool increased under both field treatments.
  The available assays do not resolve a treatment contrast in the gross nitrate production
  rate. The reported 95% higher gross nitrification under high C:N occurred in separate
  41 µm exclusion bags.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T122725Z-forest-texture-current-applied-followup
  relationship: Extends the prior reconciliation of the forest texture records with
    direct source measurements of the original O horizon.
```
