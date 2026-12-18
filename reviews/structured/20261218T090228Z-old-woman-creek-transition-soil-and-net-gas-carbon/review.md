# Check gas-carbon inventories and their uncertainty in freshwater marsh-edge soil

- Review: 20261218T090228Z-old-woman-creek-transition-soil-and-net-gas-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:00:10.367747Z
- Finished UTC: 2026-12-18T09:02:28.181321Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the last visit (20.85–21.08 days), FW-E aerobic and anaerobic bottles accumulated 13.77 ± 2.14 and 8.92 ± 0.85 mmol CO₂-C per kg dry soil, respectively (mean ± sample SD, three bottles per arm). Figure 7 and Results report a 1.5-fold within-soil aerobic excess and P &lt; 0.05. The archived amounts reproduce the published rounded CO₂ values. The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases, requiring multiplication by 1,000 to express methane in µmol/kg.

## Scope And Provenance

Ward et al. collected soil at about 30 cm depth on 9 December 2021 from one pit at the periodically flooded marsh–forest boundary of Old Woman Creek, Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil. The wetland center and the saline site were separate materials.

Selection: Ward et al. collected soil at about 30 cm depth on 9 December 2021 from one pit at the periodically flooded marsh–forest boundary of Old Woman Creek, Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil. The wetland center and the saline site were separate materials. After four days of anaerobic conditioning, triplicate slurries of the edge soil were incubated at a 1:16.5 soil:water mass ratio in the dark for about 21 days at 19–21 °C. The aerobic treatment used oxygenated water and air headspace. The anaerobic treatment used deoxygenated water and nitrogen headspace.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 94ea041c92b2080d1097093c17d5cd10e1b8e13d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |

## Scientific And Domain Assessments

### Gas accumulation and aqueous ammonium in triplicate edge-soil incubations

graph: concern. Targets: habitatmech:GOLD.04d1069c2d.

The direct gas observations were headspace partial pressures. The investigators estimated both headspace and dissolved inventories with the ideal gas and Henry laws, corrected for sampling and purging, and normalized the cumulative amounts to dry soil mass. These net inventories cannot isolate gross microbial production. At the last visit (20.85–21.08 days), FW-E aerobic and anaerobic bottles accumulated 13.77 ± 2.14 and 8.92 ± 0.85 mmol CO₂-C per kg dry soil, respectively (mean ± sample SD, three bottles per arm). Figure 7 and Results report a 1.5-fold within-soil aerobic excess and P &lt; 0.05. The archived amounts reproduce the published rounded CO₂ values. The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases, requiring multiplication by 1,000 to express methane in µmol/kg. The three final &lt;0.2-µm filtrates from the aerobic and anaerobic edge-soil bottles contained 0.725 ± 0.393 and 2.791 ± 0.154 mg ammonium per L, respectively (mean ± sample SD). The three initial extract entries were recorded as zero, described in the paper as below detection. The authors report an increase from initial samples in both treatments (P &lt; 0.05). The final between-treatment difference is descriptive. This concentration applies to the filtrate and has no soil-mass or time divisor.

## Findings

### F1: Gas inventories are classified as chemicals and the published aerobic methane spread differs from the archived data

minor / open / confirmed; issue key: old-woman-creek-transition-soil-and-net-gas-carbon.

The direct gas observations were headspace partial pressures. The investigators estimated both headspace and dissolved inventories with the ideal gas and Henry laws, corrected for sampling and purging, and normalized the cumulative amounts to dry soil mass. These net inventories cannot isolate gross microbial production. The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases, requiring multiplication by 1,000 to express methane in µmol/kg.

## Recommended Actions And Acceptance Checks

### ACT1

Reclassify both net inventory measurements, report the two methane spreads with provenance, and link the original field material and its aqueous ammonium values.

- Recalculate both final normalized gas inventories from six identified FW-E bottles.
- Keep each gas unit, the filtrate concentration unit and the one-pit design explicit.
- Attach the reported tests to the original groups and preserve the other three graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1371/journal.pone.0316341; Soil collections, incubations, statistical analyses and limitations | supports | Ward et al. collected soil at about 30 cm depth on 9 December 2021 from one pit at the periodically flooded marsh–forest boundary of Old Woman Creek, Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil. The wetland center and the saline site were separate materials. The direct gas observations were headspace partial pressures. The investigators estimated both headspace and dissolved inventories with the ideal gas and Henry laws, corrected for sampling and purging, and normalized the cumulative amounts to dry soil mass. These net inventories cannot isolate gross microbial production. |
| E2 | DOI:10.1371/journal.pone.0316341; Results and Figure 7, freshwater edge | supports | At the last visit (20.85–21.08 days), FW-E aerobic and anaerobic bottles accumulated 13.77 ± 2.14 and 8.92 ± 0.85 mmol CO₂-C per kg dry soil, respectively (mean ± sample SD, three bottles per arm). Figure 7 and Results report a 1.5-fold within-soil aerobic excess and P &lt; 0.05. The archived amounts reproduce the published rounded CO₂ values. |
| E3 | DOI:10.1371/journal.pone.0316341; Results and Figure 8, freshwater edge | supports | The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases, requiring multiplication by 1,000 to express methane in µmol/kg. The Results describe the anaerobic FW-E methane value as higher with P &lt; 0.05 and separately compare soil types. The aerobic among-soil sentence calls the differences significant while printing P &gt; 0.05. Those among-soil statements do not give a separate test for these six FW-E values. |
| E4 | DOI:10.6084/m9.figshare.24112953.v3; GHG Data final OWC_WTE rows and Chemistry Data &lt;0.2 µm OWC_WTE filtrate | supports | The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases, requiring multiplication by 1,000 to express methane in µmol/kg. The three final &lt;0.2-µm filtrates from the aerobic and anaerobic edge-soil bottles contained 0.725 ± 0.393 and 2.791 ± 0.154 mg ammonium per L, respectively (mean ± sample SD). The three initial extract entries were recorded as zero, described in the paper as below detection. The authors report an increase from initial samples in both treatments (P &lt; 0.05). The final between-treatment difference is descriptive. This concentration applies to the filtrate and has no soil-mass or time divisor. |

## Limits And Additional Notes

- Ward et al. collected soil at about 30 cm depth on 9 December 2021 from one pit at the periodically flooded marsh–forest boundary of Old Woman Creek, Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil. The wetland center and the saline site were separate materials.
- The Results describe the anaerobic FW-E methane value as higher with P &lt; 0.05 and separately compare soil types. The aerobic among-soil sentence calls the differences significant while printing P &gt; 0.05. Those among-soil statements do not give a separate test for these six FW-E values.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T090228Z-old-woman-creek-transition-soil-and-net-gas-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Check gas-carbon inventories and their uncertainty in freshwater marsh-edge
  soil
started_at: '2026-12-18T09:00:10.367747Z'
finished_at: '2026-12-18T09:02:28.181321Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read both gas panels and the Methods, recalculated the terminal
    bottle means and sample SDs in the archived workbook and obtained a separate reader’s
    cross-check.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the last visit (20.85–21.08 days), FW-E aerobic and anaerobic bottles
  accumulated 13.77 ± 2.14 and 8.92 ± 0.85 mmol CO₂-C per kg dry soil, respectively
  (mean ± sample SD, three bottles per arm). Figure 7 and Results report a 1.5-fold
  within-soil aerobic excess and P < 0.05. The archived amounts reproduce the published
  rounded CO₂ values. The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil
  in the aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles
  per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845
  ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final
  values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both
  gases, requiring multiplication by 1,000 to express methane in µmol/kg.
source:
  git_revision: 94ea041c92b2080d1097093c17d5cd10e1b8e13d
  state: working_tree
  inputs:
  - path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: f45ee923ea2eca7d7da8783add3b5d8e51dc904826b1e27b53046b0c7bab54fc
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
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 18e1cba27f47f8f3cde3196287cd8dd6965987d2e23057752eee1aaa29d17e30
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
  - path: reviews/structured/20261218T022800Z-old-woman-creek-marsh-edge-soil-water-retention/review.yaml
    sha256: 4ddf5da18bf1c1d11249cc8851c66adaa80b36516ac7ecc4128eb188ae3f7822
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  label: wetland-upland transition freshwater marsh soil
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
scope:
  description: Ward et al. collected soil at about 30 cm depth on 9 December 2021
    from one pit at the periodically flooded marsh–forest boundary of Old Woman Creek,
    Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil.
    The wetland center and the saline site were separate materials.
  selection: Ward et al. collected soil at about 30 cm depth on 9 December 2021 from
    one pit at the periodically flooded marsh–forest boundary of Old Woman Creek,
    Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil.
    The wetland center and the saline site were separate materials. After four days
    of anaerobic conditioning, triplicate slurries of the edge soil were incubated
    at a 1:16.5 soil:water mass ratio in the dark for about 21 days at 19–21 °C. The
    aerobic treatment used oxygenated water and air headspace. The anaerobic treatment
    used deoxygenated water and nitrogen headspace.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0316341
  locator: Soil collections, incubations, statistical analyses and limitations
  summary: Ward et al. collected soil at about 30 cm depth on 9 December 2021 from
    one pit at the periodically flooded marsh–forest boundary of Old Woman Creek,
    Ohio (FW-E). The three bottles per treatment drew on the same homogenized soil.
    The wetland center and the saline site were separate materials. The direct gas
    observations were headspace partial pressures. The investigators estimated both
    headspace and dissolved inventories with the ideal gas and Henry laws, corrected
    for sampling and purging, and normalized the cumulative amounts to dry soil mass.
    These net inventories cannot isolate gross microbial production.
  snapshot_sha256: a62a895e9e8c6f3c4711f0c9cad42f983da4073a3c7562c99318c5524dd2dc57
  accessed_at: '2026-12-18T09:02:28.181321Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0316341
  locator: Results and Figure 7, freshwater edge
  summary: At the last visit (20.85–21.08 days), FW-E aerobic and anaerobic bottles
    accumulated 13.77 ± 2.14 and 8.92 ± 0.85 mmol CO₂-C per kg dry soil, respectively
    (mean ± sample SD, three bottles per arm). Figure 7 and Results report a 1.5-fold
    within-soil aerobic excess and P < 0.05. The archived amounts reproduce the published
    rounded CO₂ values.
  snapshot_sha256: e7035ea0e91c690e6ef7a5adfc7f5f9240300c565a19667b4d7a01948dc95c53
  accessed_at: '2026-12-18T09:02:28.181321Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0316341
  locator: Results and Figure 8, freshwater edge
  summary: The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic
    and anaerobic bottles, respectively. Sample SDs from the three bottles per arm
    are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186.
    The aerobic spread differs from the deposited sample SD. Its three final values
    are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases,
    requiring multiplication by 1,000 to express methane in µmol/kg. The Results describe
    the anaerobic FW-E methane value as higher with P < 0.05 and separately compare
    soil types. The aerobic among-soil sentence calls the differences significant
    while printing P > 0.05. Those among-soil statements do not give a separate test
    for these six FW-E values.
  snapshot_sha256: decf1fcdf35796ba605befbc52242d52a69cc1854631c2f9e476f54c617d8a08
  accessed_at: '2026-12-18T09:02:28.181321Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.6084/m9.figshare.24112953.v3
  locator: GHG Data final OWC_WTE rows and Chemistry Data <0.2 µm OWC_WTE filtrate
  summary: The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic
    and anaerobic bottles, respectively. Sample SDs from the three bottles per arm
    are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186.
    The aerobic spread differs from the deposited sample SD. Its three final values
    are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases,
    requiring multiplication by 1,000 to express methane in µmol/kg. The three final
    <0.2-µm filtrates from the aerobic and anaerobic edge-soil bottles contained 0.725
    ± 0.393 and 2.791 ± 0.154 mg ammonium per L, respectively (mean ± sample SD).
    The three initial extract entries were recorded as zero, described in the paper
    as below detection. The authors report an increase from initial samples in both
    treatments (P < 0.05). The final between-treatment difference is descriptive.
    This concentration applies to the filtrate and has no soil-mass or time divisor.
  snapshot_sha256: 201563e1bd7b7987c1db6a18feaaab9f021d7df3015227953b7b3ddf0c3cb238
  accessed_at: '2026-12-18T09:02:28.181321Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/old-woman-creek-transition-soil-and-net-gas-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/old-woman-creek-transition-soil-and-net-gas-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/old-woman-creek-transition-soil-and-net-gas-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Gas accumulation and aqueous ammonium in triplicate edge-soil incubations
  outcome: concern
  summary: The direct gas observations were headspace partial pressures. The investigators
    estimated both headspace and dissolved inventories with the ideal gas and Henry
    laws, corrected for sampling and purging, and normalized the cumulative amounts
    to dry soil mass. These net inventories cannot isolate gross microbial production.
    At the last visit (20.85–21.08 days), FW-E aerobic and anaerobic bottles accumulated
    13.77 ± 2.14 and 8.92 ± 0.85 mmol CO₂-C per kg dry soil, respectively (mean ±
    sample SD, three bottles per arm). Figure 7 and Results report a 1.5-fold within-soil
    aerobic excess and P < 0.05. The archived amounts reproduce the published rounded
    CO₂ values. The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the
    aerobic and anaerobic bottles, respectively. Sample SDs from the three bottles
    per arm are 19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845
    ± 1,186. The aerobic spread differs from the deposited sample SD. Its three final
    values are 63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both
    gases, requiring multiplication by 1,000 to express methane in µmol/kg. The three
    final <0.2-µm filtrates from the aerobic and anaerobic edge-soil bottles contained
    0.725 ± 0.393 and 2.791 ± 0.154 mg ammonium per L, respectively (mean ± sample
    SD). The three initial extract entries were recorded as zero, described in the
    paper as below detection. The authors report an increase from initial samples
    in both treatments (P < 0.05). The final between-treatment difference is descriptive.
    This concentration applies to the filtrate and has no soil-mass or time divisor.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: old-woman-creek-transition-soil-and-net-gas-carbon
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Gas inventories are classified as chemicals and the published aerobic methane
    spread differs from the archived data
  description: The direct gas observations were headspace partial pressures. The investigators
    estimated both headspace and dissolved inventories with the ideal gas and Henry
    laws, corrected for sampling and purging, and normalized the cumulative amounts
    to dry soil mass. These net inventories cannot isolate gross microbial production.
    The CH₄-C means were 49.77 and 1,845.71 µmol per kg dry soil in the aerobic and
    anaerobic bottles, respectively. Sample SDs from the three bottles per arm are
    19.05 and 1,185.89 µmol/kg. The Results print 49.7 ± 47.0 and 1,845 ± 1,186. The
    aerobic spread differs from the deposited sample SD. Its three final values are
    63.97, 28.13 and 57.22 µmol/kg. The workbook reports mmol/kg for both gases, requiring
    multiplication by 1,000 to express methane in µmol/kg.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Reclassify both net inventory measurements, report the two methane
    spreads with provenance, and link the original field material and its aqueous
    ammonium values.
  finding_ids:
  - F1
  acceptance_checks:
  - Recalculate both final normalized gas inventories from six identified FW-E bottles.
  - Keep each gas unit, the filtrate concentration unit and the one-pit design explicit.
  - Attach the reported tests to the original groups and preserve the other three
    graphs.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- Ward et al. collected soil at about 30 cm depth on 9 December 2021 from one pit
  at the periodically flooded marsh–forest boundary of Old Woman Creek, Ohio (FW-E).
  The three bottles per treatment drew on the same homogenized soil. The wetland center
  and the saline site were separate materials.
- The Results describe the anaerobic FW-E methane value as higher with P < 0.05 and
  separately compare soil types. The aerobic among-soil sentence calls the differences
  significant while printing P > 0.05. Those among-soil statements do not give a separate
  test for these six FW-E values.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T022800Z-old-woman-creek-marsh-edge-soil-water-retention
  relationship: The previous review concerns drying curves on this soil owner. This
    correction concerns the earlier Ward slurry measurements.
```
