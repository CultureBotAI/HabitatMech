# Verify 30-day carbon yields in Alaskan peat incubations

- Review: 20261218T031330Z-alaska-peat-core-temperature-and-signed-gas-yields
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:10:48.122941Z
- Finished UTC: 2026-12-18T03:13:30.163360Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The two gas endpoints currently identify community processes. The original measurements quantify net headspace gas exchange on different carbon-mass scales.

## Scope And Provenance

All core sections were thawed at 4 °C for 48 h and then equilibrated at the assigned incubation temperature for 24 h. The subzero laboratory arms therefore include a period of cooling after thaw. Treat et al. sampled six Alaskan peatland sites in May–June 2011, four boreal and two tundra. Table 2 lists two field cores at each of five sites and four at Peat Inlet. Each core supplied active-layer and permafrost sections for the laboratory comparison. Repeated gas samples from the same section contribute to its 30-day yield.

Selection: First of three studies on wetland peat soil. The source sampled active-layer and permafrost peat at six sites.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98d717dbe8594de03481006080403c3081f80115.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcbbbfaedc | data/habitats/terrestrial/peat.yaml | generated | wetland peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |

## Scientific And Domain Assessments

### Net carbon gas yield from peat

graph: concern. Targets: habitatmech:GOLD.bcbbbfaedc.

CO₂ and CH₄ were measured as changes in jar headspace concentration over time. The reported 30-day carbon yields have a common denominator of peat carbon. Fig. 2 uses mg CO₂–C per g C on the left and µg CH₄–C per g C on the right. Error bars show standard errors. These are laboratory gas yields from the sampled peat. Gas production and consumption can both contribute to the signed methane measurement. The original measurement leaves their separate rates and biological contributors unresolved.

## Findings

### F1: Carbon yield units, net methane uptake and the limits of biological attribution are missing

minor / open / confirmed; issue key: alaska-peat-core-temperature-and-signed-gas-yields.

CO₂ and CH₄ were measured as changes in jar headspace concentration over time. The reported 30-day carbon yields have a common denominator of peat carbon. Fig. 2 uses mg CO₂–C per g C on the left and µg CH₄–C per g C on the right. Error bars show standard errors. Fig. 2 at 20 °C shows mean cumulative CO₂–C of about 3.6 mg/g peat C under aerobic conditions and 1.9 mg/g peat C in the wetter anaerobic arm. The authors report the anaerobic CO₂ yield as 46.9 ± 2.5% of the aerobic yield. The nearby means of 3.61 ± 0.23 and 1.89 ± 0.15 mg C/g C are combined CO₂–C plus CH₄–C. At −0.5 °C the combined-gas contrast was nonsignificant (P = 0.18). Fig. 2 and the abstract give a pooled aerobic mean at 20 °C of about 3.1 µg CH₄–C/g peat C and a wetter anaerobic mean of 7.1 ± 2.8 µg CH₄–C/g peat C (SE). Fig. 1b and Results report net methane uptake in the aerobic treatments at −5, −0.5 and 4 °C. The positive aerobic mean at 20 °C summarizes peat types and depths with different individual means. Anaerobic comparisons were made at −0.5 and 20 °C. Water content and gas atmosphere varied together.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the measured CO₂ and methane yields as environmental parameters, include their respective carbon-mass units, and document the sign and moisture–oxygen dependence of the observed changes.

- Retain the six-site field design, incubation interval and within-core repeated gas measurements.
- Check both original axes and distinguish the two gases from the combined carbon total.
- Preserve the Bellechasse and Mer Bleue studies and prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1111/gcb.12572; Methods and Table 2, pp. 2676–2677, and Results pp. 2679–2680 | supports | All core sections were thawed at 4 °C for 48 h and then equilibrated at the assigned incubation temperature for 24 h. The subzero laboratory arms therefore include a period of cooling after thaw. Treat et al. sampled six Alaskan peatland sites in May–June 2011, four boreal and two tundra. Table 2 lists two field cores at each of five sites and four at Peat Inlet. Each core supplied active-layer and permafrost sections for the laboratory comparison. Repeated gas samples from the same section contribute to its 30-day yield. CO₂ and CH₄ were measured as changes in jar headspace concentration over time. The reported 30-day carbon yields have a common denominator of peat carbon. Fig. 2 uses mg CO₂–C per g C on the left and µg CH₄–C per g C on the right. Error bars show standard errors. |
| E2 | https://doi.org/10.1111/gcb.12572; p. 2679, Fig. 1a,b and both axes of Fig. 2 | supports | Fig. 1a, 30-day aerobic yields by peat type. At 4 and 20 °C, respectively, the amorphous-peat means are approximately 0.7 and 2.6 mg CO₂–C/g C and the Sphagnum means approximately 1.2 and 4.6. These are approximate plotted means with SE. The pooled temperature response was significant. The relationship between temperature and log cumulative CO₂ did not differ significantly between active-layer and permafrost samples (P = 0.42). Fig. 2 and the abstract give a pooled aerobic mean at 20 °C of about 3.1 µg CH₄–C/g peat C and a wetter anaerobic mean of 7.1 ± 2.8 µg CH₄–C/g peat C (SE). Fig. 1b and Results report net methane uptake in the aerobic treatments at −5, −0.5 and 4 °C. The positive aerobic mean at 20 °C summarizes peat types and depths with different individual means. Anaerobic comparisons were made at −0.5 and 20 °C. Water content and gas atmosphere varied together. |
| E3 | https://doi.org/10.1111/gcb.12572; p. 2679, Results next to Fig. 2, and abstract, p. 2674 | supports | Fig. 2 at 20 °C shows mean cumulative CO₂–C of about 3.6 mg/g peat C under aerobic conditions and 1.9 mg/g peat C in the wetter anaerobic arm. The authors report the anaerobic CO₂ yield as 46.9 ± 2.5% of the aerobic yield. The nearby means of 3.61 ± 0.23 and 1.89 ± 0.15 mg C/g C are combined CO₂–C plus CH₄–C. At −0.5 °C the combined-gas contrast was nonsignificant (P = 0.18). |

## Limits And Additional Notes

- These are laboratory gas yields from the sampled peat. Gas production and consumption can both contribute to the signed methane measurement. The original measurement leaves their separate rates and biological contributors unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T031330Z-alaska-peat-core-temperature-and-signed-gas-yields
kind: record
repository: CultureBotAI/HabitatMech
title: Verify 30-day carbon yields in Alaskan peat incubations
started_at: '2026-12-18T03:10:48.122941Z'
finished_at: '2026-12-18T03:13:30.163360Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently inspected the two axes and relative
    magnitudes in the original gas figures, the field core counts and the limits of
    the 30-day comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The two gas endpoints currently identify community processes. The original
  measurements quantify net headspace gas exchange on different carbon-mass scales.
source:
  git_revision: 98d717dbe8594de03481006080403c3081f80115
  state: git_commit
  inputs:
  - path: curation/causal_graphs/peat.yaml
    sha256: d2dd7c5fa2fedb2d111fcdcbb963ed7945fcd323f4bc8a881f34f4dccd34ed36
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
  - path: data/habitats/terrestrial/peat.yaml
    sha256: f2cb70eb182427b4e82f4da839ecda6789418bf51bbad864d565eb4aecf372b8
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
  - path: reviews/structured/20261217T131130Z-mer-bleue-wetland-peat-nutrients-and-methane/review.yaml
    sha256: 82a88432976be93a14a7e3ec4db59805f6ad5a12b276d1925073f5e57c20fd8c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.bcbbbfaedc
  label: wetland peat soil
  path: data/habitats/terrestrial/peat.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
scope:
  description: All core sections were thawed at 4 °C for 48 h and then equilibrated
    at the assigned incubation temperature for 24 h. The subzero laboratory arms therefore
    include a period of cooling after thaw. Treat et al. sampled six Alaskan peatland
    sites in May–June 2011, four boreal and two tundra. Table 2 lists two field cores
    at each of five sites and four at Peat Inlet. Each core supplied active-layer
    and permafrost sections for the laboratory comparison. Repeated gas samples from
    the same section contribute to its 30-day yield.
  selection: First of three studies on wetland peat soil. The source sampled active-layer
    and permafrost peat at six sites.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcbbbfaedc
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12572
  locator: Methods and Table 2, pp. 2676–2677, and Results pp. 2679–2680
  summary: All core sections were thawed at 4 °C for 48 h and then equilibrated at
    the assigned incubation temperature for 24 h. The subzero laboratory arms therefore
    include a period of cooling after thaw. Treat et al. sampled six Alaskan peatland
    sites in May–June 2011, four boreal and two tundra. Table 2 lists two field cores
    at each of five sites and four at Peat Inlet. Each core supplied active-layer
    and permafrost sections for the laboratory comparison. Repeated gas samples from
    the same section contribute to its 30-day yield. CO₂ and CH₄ were measured as
    changes in jar headspace concentration over time. The reported 30-day carbon yields
    have a common denominator of peat carbon. Fig. 2 uses mg CO₂–C per g C on the
    left and µg CH₄–C per g C on the right. Error bars show standard errors.
  snapshot_sha256: aae23a39d0ec734797182c131f1104b6d71aacbc5d359c1de9f83b6880a25b9a
  accessed_at: '2026-12-18T03:13:30.163360Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12572
  locator: p. 2679, Fig. 1a,b and both axes of Fig. 2
  summary: Fig. 1a, 30-day aerobic yields by peat type. At 4 and 20 °C, respectively,
    the amorphous-peat means are approximately 0.7 and 2.6 mg CO₂–C/g C and the Sphagnum
    means approximately 1.2 and 4.6. These are approximate plotted means with SE.
    The pooled temperature response was significant. The relationship between temperature
    and log cumulative CO₂ did not differ significantly between active-layer and permafrost
    samples (P = 0.42). Fig. 2 and the abstract give a pooled aerobic mean at 20 °C
    of about 3.1 µg CH₄–C/g peat C and a wetter anaerobic mean of 7.1 ± 2.8 µg CH₄–C/g
    peat C (SE). Fig. 1b and Results report net methane uptake in the aerobic treatments
    at −5, −0.5 and 4 °C. The positive aerobic mean at 20 °C summarizes peat types
    and depths with different individual means. Anaerobic comparisons were made at
    −0.5 and 20 °C. Water content and gas atmosphere varied together.
  snapshot_sha256: 0ebe647c715515cecd9636568ecfe880f903800f70fab7c844d8a7aa65bbec4f
  accessed_at: '2026-12-18T03:13:30.163360Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12572
  locator: p. 2679, Results next to Fig. 2, and abstract, p. 2674
  summary: Fig. 2 at 20 °C shows mean cumulative CO₂–C of about 3.6 mg/g peat C under
    aerobic conditions and 1.9 mg/g peat C in the wetter anaerobic arm. The authors
    report the anaerobic CO₂ yield as 46.9 ± 2.5% of the aerobic yield. The nearby
    means of 3.61 ± 0.23 and 1.89 ± 0.15 mg C/g C are combined CO₂–C plus CH₄–C. At
    −0.5 °C the combined-gas contrast was nonsignificant (P = 0.18).
  snapshot_sha256: aae23a39d0ec734797182c131f1104b6d71aacbc5d359c1de9f83b6880a25b9a
  accessed_at: '2026-12-18T03:13:30.163360Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/alaska-peat-core-temperature-and-signed-gas-yields/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/alaska-peat-core-temperature-and-signed-gas-yields/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/alaska-peat-core-temperature-and-signed-gas-yields/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Net carbon gas yield from peat
  outcome: concern
  summary: CO₂ and CH₄ were measured as changes in jar headspace concentration over
    time. The reported 30-day carbon yields have a common denominator of peat carbon.
    Fig. 2 uses mg CO₂–C per g C on the left and µg CH₄–C per g C on the right. Error
    bars show standard errors. These are laboratory gas yields from the sampled peat.
    Gas production and consumption can both contribute to the signed methane measurement.
    The original measurement leaves their separate rates and biological contributors
    unresolved.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: alaska-peat-core-temperature-and-signed-gas-yields
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Carbon yield units, net methane uptake and the limits of biological attribution
    are missing
  description: CO₂ and CH₄ were measured as changes in jar headspace concentration
    over time. The reported 30-day carbon yields have a common denominator of peat
    carbon. Fig. 2 uses mg CO₂–C per g C on the left and µg CH₄–C per g C on the right.
    Error bars show standard errors. Fig. 2 at 20 °C shows mean cumulative CO₂–C of
    about 3.6 mg/g peat C under aerobic conditions and 1.9 mg/g peat C in the wetter
    anaerobic arm. The authors report the anaerobic CO₂ yield as 46.9 ± 2.5% of the
    aerobic yield. The nearby means of 3.61 ± 0.23 and 1.89 ± 0.15 mg C/g C are combined
    CO₂–C plus CH₄–C. At −0.5 °C the combined-gas contrast was nonsignificant (P =
    0.18). Fig. 2 and the abstract give a pooled aerobic mean at 20 °C of about 3.1
    µg CH₄–C/g peat C and a wetter anaerobic mean of 7.1 ± 2.8 µg CH₄–C/g peat C (SE).
    Fig. 1b and Results report net methane uptake in the aerobic treatments at −5,
    −0.5 and 4 °C. The positive aerobic mean at 20 °C summarizes peat types and depths
    with different individual means. Anaerobic comparisons were made at −0.5 and 20
    °C. Water content and gas atmosphere varied together.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify the measured CO₂ and methane yields as environmental parameters,
    include their respective carbon-mass units, and document the sign and moisture–oxygen
    dependence of the observed changes.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the six-site field design, incubation interval and within-core repeated
    gas measurements.
  - Check both original axes and distinguish the two gases from the combined carbon
    total.
  - Preserve the Bellechasse and Mer Bleue studies and prior history.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
limitations:
- These are laboratory gas yields from the sampled peat. Gas production and consumption
  can both contribute to the signed methane measurement. The original measurement
  leaves their separate rates and biological contributors unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T131130Z-mer-bleue-wetland-peat-nutrients-and-methane
  relationship: Retains the independent Mer Bleue field nutrient and laboratory methane
    comparison on wetland peat soil.
```
