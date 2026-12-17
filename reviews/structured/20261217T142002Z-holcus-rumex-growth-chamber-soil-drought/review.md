# Review drought and recovery effects on microbial biomass in growth chamber soil

- Review: 20261217T142002Z-holcus-rumex-growth-chamber-soil-drought
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:18:51.598875Z
- Finished UTC: 2026-12-17T14:20:02.372149Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Drought reduced soil microbial biomass carbon and total microbial lipid concentrations in planted growth-chamber soil. The fungal-to-bacterial lipid ratio after rewetting depended on plant species and sampling time.

## Scope And Provenance

Assess the measured microbial C and lipid response in field soil adhering to grass or sorrel roots in pots during an experimental drought and recovery.

Selection: GOLD nodes 7692 and 7693 share the path Engineered &gt; Artificial ecosystem &gt; Plant growth chamber &gt; Soil. The ecosystem inventory reports zero organisms for the path while the separate BioSample table records 88 samples and the curated definition requires soil in a plant growth chamber. The two earlier studies concern a foliar amendment and grassland sod fertilization.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 800c34df283c238f83de38bddb7c33f989b74bb2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e9844fc187 | data/habitats/engineered/soil__5aefc937.yaml | generated | plant growth chamber soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |

## Scientific And Domain Assessments

### Drought and recovery alter microbial biomass and lipid markers in root-adhering growth chamber soil

evidence: supported. Targets: habitatmech:GOLD.e9844fc187.

De Vries and colleagues collected mesotrophic soil in November 2016 from extensively managed grassland in Ingleborough Nature Reserve, Yorkshire Dales, UK. They filled pots with this sieved field soil, grew one grass (Holcus lanatus) or sorrel (Rumex acetosa) plant per pot in a controlled growth chamber, and sampled root-adhering soil from each harvested plant. Forty pots were arranged in a randomized block design in one growth chamber, with five pots per combination of plant species, watering regime and harvest. After ten weeks of growth, controls were maintained around 60% of water-holding capacity and water was withheld from drought pots until they reached 20% of water-holding capacity, which was maintained for the rest of the two-week treatment. Different sets of pots were harvested at the end of drought and after two weeks of recovery at 60%. Each plant supplied 50 g of root-adhering soil. At drought end the Holcus root-adhering soil had approximate median microbial biomass C of 500 µg C per g dry soil under control watering and 345 under drought (Fig. 3a). In the Rumex soil, corresponding medians were about 1,290 and 1,210 µg C per g. Biomass C was estimated by fumigation and extraction. The Results describe reduced biomass under drought across species and harvests. The plotted medians are descriptive group contrasts. At drought end the mean total microbial phospholipid fatty acid concentration in Holcus root-adhering soil was 261.1 ± 14.4 nmol per g dry soil in controls and 215.2 ± 16.6 after drought. At the separate recovery harvest the corresponding concentrations were 289.3 ± 16.8 and 240.9 ± 20.3 nmol per g. Table 1 reports SE and a treatment main effect across both host species and harvests (F₁,₂₈ = 8.5, P = 0.01). These lipid pools are community biomass markers. The median fungal-to-bacterial phospholipid fatty acid ratio in Rumex root-adhering soil was about 0.042 in controls and 0.044 under drought at the end of treatment (Fig. 3c). At the recovery harvest the corresponding medians were about 0.041 and 0.034 (Fig. 3d). The full model reported a species-by-treatment-by-harvest interaction (F₁,₂₇ = 9.7, P = 0.004). The ratio compares biomarker concentrations rather than cell counts. Each harvest used a separate set of pots, and the measurements describe soil closely adhering to roots within one controlled chamber. The plotted medians have interquartile boxes and 1.5-IQR whiskers. The treatment tests span the factorial experiment. The incubations with added root exudates were a separate assay.

## Findings

### F1: Growth chamber soil lacks the Ingleborough microbial biomass and community-lipid response to drought and recovery

minor / open / confirmed; issue key: holcus-rumex-growth-chamber-soil-drought.

Drought reduced soil microbial biomass carbon and total microbial lipid concentrations in planted growth-chamber soil. The fungal-to-bacterial lipid ratio after rewetting depended on plant species and sampling time.

## Recommended Actions And Acceptance Checks

### ACT1

Add the planted soil and moisture treatment, the measured soil microbial C pool, and the soil community lipid pool and ratio.

- Preserve the two earlier graphs and previously reviewed measurement types.
- Keep pots, source material and destructive harvests explicit.
- Separate the medians, tabulated means with SE and model-wide tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.e9844fc187; Frozen GOLD growth-chamber soil source and prior curation. | supports | GOLD nodes 7692 and 7693 share the path Engineered &gt; Artificial ecosystem &gt; Plant growth chamber &gt; Soil. The ecosystem inventory reports zero organisms for the path while the separate BioSample table records 88 samples and the curated definition requires soil in a plant growth chamber. The two earlier studies concern a foliar amendment and grassland sod fertilization. |
| E2 | https://doi.org/10.1111/nph.16001; Materials and Methods, growth chamber and harvest design. | supports | De Vries and colleagues collected mesotrophic soil in November 2016 from extensively managed grassland in Ingleborough Nature Reserve, Yorkshire Dales, UK. They filled pots with this sieved field soil, grew one grass (Holcus lanatus) or sorrel (Rumex acetosa) plant per pot in a controlled growth chamber, and sampled root-adhering soil from each harvested plant. Forty pots were arranged in a randomized block design in one growth chamber, with five pots per combination of plant species, watering regime and harvest. After ten weeks of growth, controls were maintained around 60% of water-holding capacity and water was withheld from drought pots until they reached 20% of water-holding capacity, which was maintained for the rest of the two-week treatment. Different sets of pots were harvested at the end of drought and after two weeks of recovery at 60%. Each plant supplied 50 g of root-adhering soil. |
| E3 | https://doi.org/10.1111/nph.16001; Fig. 3a–d, Table 1 and Results. | supports | At drought end the Holcus root-adhering soil had approximate median microbial biomass C of 500 µg C per g dry soil under control watering and 345 under drought (Fig. 3a). In the Rumex soil, corresponding medians were about 1,290 and 1,210 µg C per g. Biomass C was estimated by fumigation and extraction. The Results describe reduced biomass under drought across species and harvests. The plotted medians are descriptive group contrasts. At drought end the mean total microbial phospholipid fatty acid concentration in Holcus root-adhering soil was 261.1 ± 14.4 nmol per g dry soil in controls and 215.2 ± 16.6 after drought. At the separate recovery harvest the corresponding concentrations were 289.3 ± 16.8 and 240.9 ± 20.3 nmol per g. Table 1 reports SE and a treatment main effect across both host species and harvests (F₁,₂₈ = 8.5, P = 0.01). These lipid pools are community biomass markers. The median fungal-to-bacterial phospholipid fatty acid ratio in Rumex root-adhering soil was about 0.042 in controls and 0.044 under drought at the end of treatment (Fig. 3c). At the recovery harvest the corresponding medians were about 0.041 and 0.034 (Fig. 3d). The full model reported a species-by-treatment-by-harvest interaction (F₁,₂₇ = 9.7, P = 0.004). The ratio compares biomarker concentrations rather than cell counts. |
| E4 | 20261216T111839Z-kleve-grassland-measurement-types; Prior Kleve measurement-type review. | supports | The original Bowya foliar-amendment graph, the Kleve fertilizer experiment and the subsequent Kleve measurement-type correction supply the preceding record state. |

## Limits And Additional Notes

- Each harvest used a separate set of pots, and the measurements describe soil closely adhering to roots within one controlled chamber. The plotted medians have interquartile boxes and 1.5-IQR whiskers. The treatment tests span the factorial experiment. The incubations with added root exudates were a separate assay.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T142002Z-holcus-rumex-growth-chamber-soil-drought
kind: record
repository: CultureBotAI/HabitatMech
title: Review drought and recovery effects on microbial biomass in growth chamber
  soil
started_at: '2026-12-17T14:18:51.598875Z'
finished_at: '2026-12-17T14:20:02.372149Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the published soil preparation and treatment design and
    matched the original Fig. 3 plots to the quantitative Table 1 means and model
    tests. A second reader independently checked the figure medians and experimental
    units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Drought reduced soil microbial biomass carbon and total microbial lipid concentrations
  in planted growth-chamber soil. The fungal-to-bacterial lipid ratio after rewetting
  depended on plant species and sampling time.
source:
  git_revision: 800c34df283c238f83de38bddb7c33f989b74bb2
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil__5aefc937.yaml
    sha256: 684b64f0b505bba5b6aa0dae896e45a6f378091302f059ca0167f5e50d11cf72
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
  - path: data/habitats/engineered/soil__5aefc937.yaml
    sha256: 6088c3776535750dbbfdde9b05ad894c26e077749e06dff1e1aeed8fcec39ba6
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
  - path: reviews/structured/20261216T111839Z-kleve-grassland-measurement-types/review.yaml
    sha256: 7c6fea7919bcb184e50b55c41119bf54e06d2de7e01c134f915ecbcc57d236c4
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e9844fc187
  label: plant growth chamber soil
  path: data/habitats/engineered/soil__5aefc937.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
scope:
  description: Assess the measured microbial C and lipid response in field soil adhering
    to grass or sorrel roots in pots during an experimental drought and recovery.
  selection: GOLD nodes 7692 and 7693 share the path Engineered > Artificial ecosystem
    > Plant growth chamber > Soil. The ecosystem inventory reports zero organisms
    for the path while the separate BioSample table records 88 samples and the curated
    definition requires soil in a plant growth chamber. The two earlier studies concern
    a foliar amendment and grassland sod fertilization.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e9844fc187
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.e9844fc187
  locator: Frozen GOLD growth-chamber soil source and prior curation.
  summary: GOLD nodes 7692 and 7693 share the path Engineered > Artificial ecosystem
    > Plant growth chamber > Soil. The ecosystem inventory reports zero organisms
    for the path while the separate BioSample table records 88 samples and the curated
    definition requires soil in a plant growth chamber. The two earlier studies concern
    a foliar amendment and grassland sod fertilization.
  snapshot_sha256: 6088c3776535750dbbfdde9b05ad894c26e077749e06dff1e1aeed8fcec39ba6
  accessed_at: '2026-12-17T14:20:02.372149Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/nph.16001
  locator: Materials and Methods, growth chamber and harvest design.
  summary: De Vries and colleagues collected mesotrophic soil in November 2016 from
    extensively managed grassland in Ingleborough Nature Reserve, Yorkshire Dales,
    UK. They filled pots with this sieved field soil, grew one grass (Holcus lanatus)
    or sorrel (Rumex acetosa) plant per pot in a controlled growth chamber, and sampled
    root-adhering soil from each harvested plant. Forty pots were arranged in a randomized
    block design in one growth chamber, with five pots per combination of plant species,
    watering regime and harvest. After ten weeks of growth, controls were maintained
    around 60% of water-holding capacity and water was withheld from drought pots
    until they reached 20% of water-holding capacity, which was maintained for the
    rest of the two-week treatment. Different sets of pots were harvested at the end
    of drought and after two weeks of recovery at 60%. Each plant supplied 50 g of
    root-adhering soil.
  snapshot_sha256: 37606d4c17f391a7aafb4dc94ad3d26b10997d3a61bd2daa3edcb6685ede6f88
  accessed_at: '2026-12-17T14:20:02.372149Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.16001
  locator: Fig. 3a–d, Table 1 and Results.
  summary: At drought end the Holcus root-adhering soil had approximate median microbial
    biomass C of 500 µg C per g dry soil under control watering and 345 under drought
    (Fig. 3a). In the Rumex soil, corresponding medians were about 1,290 and 1,210
    µg C per g. Biomass C was estimated by fumigation and extraction. The Results
    describe reduced biomass under drought across species and harvests. The plotted
    medians are descriptive group contrasts. At drought end the mean total microbial
    phospholipid fatty acid concentration in Holcus root-adhering soil was 261.1 ±
    14.4 nmol per g dry soil in controls and 215.2 ± 16.6 after drought. At the separate
    recovery harvest the corresponding concentrations were 289.3 ± 16.8 and 240.9
    ± 20.3 nmol per g. Table 1 reports SE and a treatment main effect across both
    host species and harvests (F₁,₂₈ = 8.5, P = 0.01). These lipid pools are community
    biomass markers. The median fungal-to-bacterial phospholipid fatty acid ratio
    in Rumex root-adhering soil was about 0.042 in controls and 0.044 under drought
    at the end of treatment (Fig. 3c). At the recovery harvest the corresponding medians
    were about 0.041 and 0.034 (Fig. 3d). The full model reported a species-by-treatment-by-harvest
    interaction (F₁,₂₇ = 9.7, P = 0.004). The ratio compares biomarker concentrations
    rather than cell counts.
  snapshot_sha256: 839bc97f369f37bcd65be4f6f5852780a7068234eef69a5f7b70327084ad00c3
  accessed_at: '2026-12-17T14:20:02.372149Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T111839Z-kleve-grassland-measurement-types
  locator: Prior Kleve measurement-type review.
  summary: The original Bowya foliar-amendment graph, the Kleve fertilizer experiment
    and the subsequent Kleve measurement-type correction supply the preceding record
    state.
  snapshot_sha256: 7c6fea7919bcb184e50b55c41119bf54e06d2de7e01c134f915ecbcc57d236c4
  accessed_at: '2026-12-17T14:20:02.372149Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5aefc937.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/holcus-rumex-growth-chamber-soil-drought/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/holcus-rumex-growth-chamber-soil-drought/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/holcus-rumex-growth-chamber-soil-drought/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Drought and recovery alter microbial biomass and lipid markers in root-adhering
    growth chamber soil
  outcome: supported
  summary: De Vries and colleagues collected mesotrophic soil in November 2016 from
    extensively managed grassland in Ingleborough Nature Reserve, Yorkshire Dales,
    UK. They filled pots with this sieved field soil, grew one grass (Holcus lanatus)
    or sorrel (Rumex acetosa) plant per pot in a controlled growth chamber, and sampled
    root-adhering soil from each harvested plant. Forty pots were arranged in a randomized
    block design in one growth chamber, with five pots per combination of plant species,
    watering regime and harvest. After ten weeks of growth, controls were maintained
    around 60% of water-holding capacity and water was withheld from drought pots
    until they reached 20% of water-holding capacity, which was maintained for the
    rest of the two-week treatment. Different sets of pots were harvested at the end
    of drought and after two weeks of recovery at 60%. Each plant supplied 50 g of
    root-adhering soil. At drought end the Holcus root-adhering soil had approximate
    median microbial biomass C of 500 µg C per g dry soil under control watering and
    345 under drought (Fig. 3a). In the Rumex soil, corresponding medians were about
    1,290 and 1,210 µg C per g. Biomass C was estimated by fumigation and extraction.
    The Results describe reduced biomass under drought across species and harvests.
    The plotted medians are descriptive group contrasts. At drought end the mean total
    microbial phospholipid fatty acid concentration in Holcus root-adhering soil was
    261.1 ± 14.4 nmol per g dry soil in controls and 215.2 ± 16.6 after drought. At
    the separate recovery harvest the corresponding concentrations were 289.3 ± 16.8
    and 240.9 ± 20.3 nmol per g. Table 1 reports SE and a treatment main effect across
    both host species and harvests (F₁,₂₈ = 8.5, P = 0.01). These lipid pools are
    community biomass markers. The median fungal-to-bacterial phospholipid fatty acid
    ratio in Rumex root-adhering soil was about 0.042 in controls and 0.044 under
    drought at the end of treatment (Fig. 3c). At the recovery harvest the corresponding
    medians were about 0.041 and 0.034 (Fig. 3d). The full model reported a species-by-treatment-by-harvest
    interaction (F₁,₂₇ = 9.7, P = 0.004). The ratio compares biomarker concentrations
    rather than cell counts. Each harvest used a separate set of pots, and the measurements
    describe soil closely adhering to roots within one controlled chamber. The plotted
    medians have interquartile boxes and 1.5-IQR whiskers. The treatment tests span
    the factorial experiment. The incubations with added root exudates were a separate
    assay.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: holcus-rumex-growth-chamber-soil-drought
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Growth chamber soil lacks the Ingleborough microbial biomass and community-lipid
    response to drought and recovery
  description: Drought reduced soil microbial biomass carbon and total microbial lipid
    concentrations in planted growth-chamber soil. The fungal-to-bacterial lipid ratio
    after rewetting depended on plant species and sampling time.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.e9844fc187
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the planted soil and moisture treatment, the measured soil microbial
    C pool, and the soil community lipid pool and ratio.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two earlier graphs and previously reviewed measurement types.
  - Keep pots, source material and destructive harvests explicit.
  - Separate the medians, tabulated means with SE and model-wide tests.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
limitations:
- Each harvest used a separate set of pots, and the measurements describe soil closely
  adhering to roots within one controlled chamber. The plotted medians have interquartile
  boxes and 1.5-IQR whiskers. The treatment tests span the factorial experiment. The
  incubations with added root exudates were a separate assay.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T111839Z-kleve-grassland-measurement-types
  relationship: The original Bowya foliar-amendment graph, the Kleve fertilizer experiment
    and the subsequent Kleve measurement-type correction supply the preceding record
    state.
```
