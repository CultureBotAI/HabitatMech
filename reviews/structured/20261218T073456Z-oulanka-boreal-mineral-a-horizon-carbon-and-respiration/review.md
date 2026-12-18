# Review the dry-soil and summed-substrate denominators in the Oulanka A-horizon comparison

- Review: 20261218T073456Z-oulanka-boreal-mineral-a-horizon-carbon-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:32:39.844410Z
- Finished UTC: 2026-12-18T07:34:56.513342Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Table 2 gives water-extractable dissolved organic carbon of 0.09 ± 0.02, 0.53 ± 0.04 and 0.58 ± 0.11 mg C g⁻¹ dry soil in the boreal, dry temperate and mesic temperate A horizons, respectively. The means ± SD across five stands have Tukey groups a, b and b (one-way ANOVA within the horizon, α = 0.05). Three technical determinations were averaged per field composite. The extraction used ten parts water per part dry-equivalent soil. These concentrations characterize the source soils. In Table 4 the boreal A-horizon response to L-arginine and to L-lysine was 0.00 ± 0.00 µg CO₂-C g⁻¹ dry soil h⁻¹ after subtracting the water blank, at the reported precision. In dry and mesic temperate A-horizon samples, L-arginine gave 0.26 ± 0.33 and 0.65 ± 0.26, and L-lysine gave 0.24 ± 0.27 and 0.66 ± 0.25 in the same units. Values are means ± SD (five stand composites each). No single-substrate pairwise test is printed in this table.

## Scope And Provenance

The GOLD path identifies boreal forest or taiga A-horizon soil. The primary study sampled the A and O horizons separately. The present observations use the A horizon of five Scots pine stands near Oulanka, with separately sampled A horizons from Polish dry and mesic temperate pine stands as geographic comparisons.

Selection: The GOLD path identifies boreal forest or taiga A-horizon soil. The primary study sampled the A and O horizons separately. The present observations use the A horizon of five Scots pine stands near Oulanka, with separately sampled A horizons from Polish dry and mesic temperate pine stands as geographic comparisons.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a0fcdd0e43220e028d999cefe422352378811c2c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.43959eab56 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml | generated | boreal forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |

## Scientific And Domain Assessments

### Field water-extractable carbon and substrate-specific short-term CO₂-C release

graph: concern. Targets: habitatmech:GOLD.43959eab56.

Table 4 gives the D-malic-acid rate above the water blank as 1.55 ± 0.61 µg CO₂-C g⁻¹ dry soil h⁻¹ in the boreal A horizon. The dry and mesic temperate A-horizon means were 1.21 ± 0.27 and 1.64 ± 0.47 in the same units (means ± SD, five stands per group). D-malic acid contributed 17.8%, 8.3% and 7.5% of summed substrate responses in those groups, respectively. The relative share and the dry-soil-mass rate have different denominators. The table supplies descriptive means and SDs for each substrate. The geographic groups were observed in existing forests. Site characteristics and sampling season varied with location. Respiration includes all CO₂ in the assay, and the water subtraction alone cannot establish how much carbon came from the added substrate. The relative physiological profile is derived from the 22 substrate responses. Table 3 concerns the whole profile and does not test individual substrates.

## Findings

### F1: The selected positive malate response omits two substrate-specific null responses and the field DOC comparison, and its endpoint is typed as a process

minor / open / confirmed; issue key: oulanka-boreal-mineral-a-horizon-carbon-and-respiration.

Table 4 gives the D-malic-acid rate above the water blank as 1.55 ± 0.61 µg CO₂-C g⁻¹ dry soil h⁻¹ in the boreal A horizon. The dry and mesic temperate A-horizon means were 1.21 ± 0.27 and 1.64 ± 0.47 in the same units (means ± SD, five stands per group). D-malic acid contributed 17.8%, 8.3% and 7.5% of summed substrate responses in those groups, respectively. The relative share and the dry-soil-mass rate have different denominators. The table supplies descriptive means and SDs for each substrate. In Table 4 the boreal A-horizon response to L-arginine and to L-lysine was 0.00 ± 0.00 µg CO₂-C g⁻¹ dry soil h⁻¹ after subtracting the water blank, at the reported precision. In dry and mesic temperate A-horizon samples, L-arginine gave 0.26 ± 0.33 and 0.65 ± 0.26, and L-lysine gave 0.24 ± 0.27 and 0.66 ± 0.25 in the same units. Values are means ± SD (five stand composites each). No single-substrate pairwise test is printed in this table. Table 2 gives water-extractable dissolved organic carbon of 0.09 ± 0.02, 0.53 ± 0.04 and 0.58 ± 0.11 mg C g⁻¹ dry soil in the boreal, dry temperate and mesic temperate A horizons, respectively. The means ± SD across five stands have Tukey groups a, b and b (one-way ANOVA within the horizon, α = 0.05). Three technical determinations were averaged per field composite. The extraction used ten parts water per part dry-equivalent soil. These concentrations characterize the source soils.

## Recommended Actions And Acceptance Checks

### ACT1

Type the measured rate as an environmental parameter and scope the positive malate result to its mean. Add separate arginine and lysine assay results at their reported precision and the field-composite DOC comparison.

- Reconcile the observed CO₂-C rates, water blanks, dry-soil units and total-response denominators.
- Verify soil DOC means, uncertainty, Tukey groups and the laboratory and field replication.
- Retain other studies and original source identity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1007/s10342-016-0968-5; Methods pp. 732–734, study sites, sampling and MicroResp | supports | One five-core composite was collected per A horizon at each of five stands per forest type, in June 2013 in Poland and July in Finland. Each substrate was applied separately, with eight technical wells per sample and a distilled-water basal measurement. The assay lasted four hours at 25 °C. Technical wells measured the same field composite. |
| E2 | DOI:10.1007/s10342-016-0968-5; Table 2 p. 736 and soil chemical analyses, A horizon | supports | Table 2 gives water-extractable dissolved organic carbon of 0.09 ± 0.02, 0.53 ± 0.04 and 0.58 ± 0.11 mg C g⁻¹ dry soil in the boreal, dry temperate and mesic temperate A horizons, respectively. The means ± SD across five stands have Tukey groups a, b and b (one-way ANOVA within the horizon, α = 0.05). Three technical determinations were averaged per field composite. The extraction used ten parts water per part dry-equivalent soil. These concentrations characterize the source soils. |
| E3 | DOI:10.1007/s10342-016-0968-5; Table 4 p. 739, D-malic acid and the two separate L-amino-acid arms | supports | Table 4 gives the D-malic-acid rate above the water blank as 1.55 ± 0.61 µg CO₂-C g⁻¹ dry soil h⁻¹ in the boreal A horizon. The dry and mesic temperate A-horizon means were 1.21 ± 0.27 and 1.64 ± 0.47 in the same units (means ± SD, five stands per group). D-malic acid contributed 17.8%, 8.3% and 7.5% of summed substrate responses in those groups, respectively. The relative share and the dry-soil-mass rate have different denominators. The table supplies descriptive means and SDs for each substrate. In Table 4 the boreal A-horizon response to L-arginine and to L-lysine was 0.00 ± 0.00 µg CO₂-C g⁻¹ dry soil h⁻¹ after subtracting the water blank, at the reported precision. In dry and mesic temperate A-horizon samples, L-arginine gave 0.26 ± 0.33 and 0.65 ± 0.26, and L-lysine gave 0.24 ± 0.27 and 0.66 ± 0.25 in the same units. Values are means ± SD (five stand composites each). No single-substrate pairwise test is printed in this table. |
| E4 | DOI:10.1007/s10342-016-0968-5; Table 3 p. 737 and Methods, whole-profile ANOSIM and standardization | supports | The geographic groups were observed in existing forests. Site characteristics and sampling season varied with location. Respiration includes all CO₂ in the assay, and the water subtraction alone cannot establish how much carbon came from the added substrate. The relative physiological profile is derived from the 22 substrate responses. Table 3 concerns the whole profile and does not test individual substrates. |

## Limits And Additional Notes

- The geographic groups were observed in existing forests. Site characteristics and sampling season varied with location. Respiration includes all CO₂ in the assay, and the water subtraction alone cannot establish how much carbon came from the added substrate. The relative physiological profile is derived from the 22 substrate responses. Table 3 concerns the whole profile and does not test individual substrates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T073456Z-oulanka-boreal-mineral-a-horizon-carbon-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review the dry-soil and summed-substrate denominators in the Oulanka A-horizon
  comparison
started_at: '2026-12-18T07:32:39.844410Z'
finished_at: '2026-12-18T07:34:56.513342Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full original and the printed field and assay tables.
    A second reader independently confirmed the concentrations, corrected rates, relative
    shares, sample and technical replication, and statistical scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Table 2 gives water-extractable dissolved organic carbon of 0.09 ± 0.02,
  0.53 ± 0.04 and 0.58 ± 0.11 mg C g⁻¹ dry soil in the boreal, dry temperate and mesic
  temperate A horizons, respectively. The means ± SD across five stands have Tukey
  groups a, b and b (one-way ANOVA within the horizon, α = 0.05). Three technical
  determinations were averaged per field composite. The extraction used ten parts
  water per part dry-equivalent soil. These concentrations characterize the source
  soils. In Table 4 the boreal A-horizon response to L-arginine and to L-lysine was
  0.00 ± 0.00 µg CO₂-C g⁻¹ dry soil h⁻¹ after subtracting the water blank, at the
  reported precision. In dry and mesic temperate A-horizon samples, L-arginine gave
  0.26 ± 0.33 and 0.65 ± 0.26, and L-lysine gave 0.24 ± 0.27 and 0.66 ± 0.25 in the
  same units. Values are means ± SD (five stand composites each). No single-substrate
  pairwise test is printed in this table.
source:
  git_revision: a0fcdd0e43220e028d999cefe422352378811c2c
  state: git_commit
  inputs:
  - path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    sha256: d168ecdec1122e26fdc5f039c7e09027690ebc77c56e7741e5d97cf4e1cde5d9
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
  - path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
    sha256: da4090db279f1025fab4d9db3c9c0591b29005c8f7873d08e756e10a6cd247f2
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
  - path: reviews/structured/20261211T152333Z-boreal-subtropical-forest-a-horizon-evidence/review.yaml
    sha256: acbbe33fe364a93fff35ea8a3f26c2164996cf384b0135aaa5a2ee767b71fc09
    role: context
  - path: reviews/structured/20261217T181053Z-greater-khingan-boreal-a-horizon-wildfire/review.yaml
    sha256: 1330c2916dce733c3742634b417bcbbd1a83383c8b75ab9d75f8b555fbae63d3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.43959eab56
  label: boreal forest soil A horizon
  path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: The GOLD path identifies boreal forest or taiga A-horizon soil. The
    primary study sampled the A and O horizons separately. The present observations
    use the A horizon of five Scots pine stands near Oulanka, with separately sampled
    A horizons from Polish dry and mesic temperate pine stands as geographic comparisons.
  selection: The GOLD path identifies boreal forest or taiga A-horizon soil. The primary
    study sampled the A and O horizons separately. The present observations use the
    A horizon of five Scots pine stands near Oulanka, with separately sampled A horizons
    from Polish dry and mesic temperate pine stands as geographic comparisons.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.43959eab56
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1007/s10342-016-0968-5
  locator: Methods pp. 732–734, study sites, sampling and MicroResp
  summary: One five-core composite was collected per A horizon at each of five stands
    per forest type, in June 2013 in Poland and July in Finland. Each substrate was
    applied separately, with eight technical wells per sample and a distilled-water
    basal measurement. The assay lasted four hours at 25 °C. Technical wells measured
    the same field composite.
  snapshot_sha256: e60ae072a99450f0598bec1b4c11c432fb66f6a4aa690335c1d178a296f53093
  accessed_at: '2026-12-18T07:34:56.513342Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s10342-016-0968-5
  locator: Table 2 p. 736 and soil chemical analyses, A horizon
  summary: Table 2 gives water-extractable dissolved organic carbon of 0.09 ± 0.02,
    0.53 ± 0.04 and 0.58 ± 0.11 mg C g⁻¹ dry soil in the boreal, dry temperate and
    mesic temperate A horizons, respectively. The means ± SD across five stands have
    Tukey groups a, b and b (one-way ANOVA within the horizon, α = 0.05). Three technical
    determinations were averaged per field composite. The extraction used ten parts
    water per part dry-equivalent soil. These concentrations characterize the source
    soils.
  snapshot_sha256: e60ae072a99450f0598bec1b4c11c432fb66f6a4aa690335c1d178a296f53093
  accessed_at: '2026-12-18T07:34:56.513342Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s10342-016-0968-5
  locator: Table 4 p. 739, D-malic acid and the two separate L-amino-acid arms
  summary: Table 4 gives the D-malic-acid rate above the water blank as 1.55 ± 0.61
    µg CO₂-C g⁻¹ dry soil h⁻¹ in the boreal A horizon. The dry and mesic temperate
    A-horizon means were 1.21 ± 0.27 and 1.64 ± 0.47 in the same units (means ± SD,
    five stands per group). D-malic acid contributed 17.8%, 8.3% and 7.5% of summed
    substrate responses in those groups, respectively. The relative share and the
    dry-soil-mass rate have different denominators. The table supplies descriptive
    means and SDs for each substrate. In Table 4 the boreal A-horizon response to
    L-arginine and to L-lysine was 0.00 ± 0.00 µg CO₂-C g⁻¹ dry soil h⁻¹ after subtracting
    the water blank, at the reported precision. In dry and mesic temperate A-horizon
    samples, L-arginine gave 0.26 ± 0.33 and 0.65 ± 0.26, and L-lysine gave 0.24 ±
    0.27 and 0.66 ± 0.25 in the same units. Values are means ± SD (five stand composites
    each). No single-substrate pairwise test is printed in this table.
  snapshot_sha256: e60ae072a99450f0598bec1b4c11c432fb66f6a4aa690335c1d178a296f53093
  accessed_at: '2026-12-18T07:34:56.513342Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s10342-016-0968-5
  locator: Table 3 p. 737 and Methods, whole-profile ANOSIM and standardization
  summary: The geographic groups were observed in existing forests. Site characteristics
    and sampling season varied with location. Respiration includes all CO₂ in the
    assay, and the water subtraction alone cannot establish how much carbon came from
    the added substrate. The relative physiological profile is derived from the 22
    substrate responses. Table 3 concerns the whole profile and does not test individual
    substrates.
  snapshot_sha256: e60ae072a99450f0598bec1b4c11c432fb66f6a4aa690335c1d178a296f53093
  accessed_at: '2026-12-18T07:34:56.513342Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/oulanka-boreal-mineral-a-horizon-carbon-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/oulanka-boreal-mineral-a-horizon-carbon-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/oulanka-boreal-mineral-a-horizon-carbon-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Field water-extractable carbon and substrate-specific short-term CO₂-C release
  outcome: concern
  summary: Table 4 gives the D-malic-acid rate above the water blank as 1.55 ± 0.61
    µg CO₂-C g⁻¹ dry soil h⁻¹ in the boreal A horizon. The dry and mesic temperate
    A-horizon means were 1.21 ± 0.27 and 1.64 ± 0.47 in the same units (means ± SD,
    five stands per group). D-malic acid contributed 17.8%, 8.3% and 7.5% of summed
    substrate responses in those groups, respectively. The relative share and the
    dry-soil-mass rate have different denominators. The table supplies descriptive
    means and SDs for each substrate. The geographic groups were observed in existing
    forests. Site characteristics and sampling season varied with location. Respiration
    includes all CO₂ in the assay, and the water subtraction alone cannot establish
    how much carbon came from the added substrate. The relative physiological profile
    is derived from the 22 substrate responses. Table 3 concerns the whole profile
    and does not test individual substrates.
  target_ids:
  - habitatmech:GOLD.43959eab56
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: oulanka-boreal-mineral-a-horizon-carbon-and-respiration
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The selected positive malate response omits two substrate-specific null responses
    and the field DOC comparison, and its endpoint is typed as a process
  description: Table 4 gives the D-malic-acid rate above the water blank as 1.55 ±
    0.61 µg CO₂-C g⁻¹ dry soil h⁻¹ in the boreal A horizon. The dry and mesic temperate
    A-horizon means were 1.21 ± 0.27 and 1.64 ± 0.47 in the same units (means ± SD,
    five stands per group). D-malic acid contributed 17.8%, 8.3% and 7.5% of summed
    substrate responses in those groups, respectively. The relative share and the
    dry-soil-mass rate have different denominators. The table supplies descriptive
    means and SDs for each substrate. In Table 4 the boreal A-horizon response to
    L-arginine and to L-lysine was 0.00 ± 0.00 µg CO₂-C g⁻¹ dry soil h⁻¹ after subtracting
    the water blank, at the reported precision. In dry and mesic temperate A-horizon
    samples, L-arginine gave 0.26 ± 0.33 and 0.65 ± 0.26, and L-lysine gave 0.24 ±
    0.27 and 0.66 ± 0.25 in the same units. Values are means ± SD (five stand composites
    each). No single-substrate pairwise test is printed in this table. Table 2 gives
    water-extractable dissolved organic carbon of 0.09 ± 0.02, 0.53 ± 0.04 and 0.58
    ± 0.11 mg C g⁻¹ dry soil in the boreal, dry temperate and mesic temperate A horizons,
    respectively. The means ± SD across five stands have Tukey groups a, b and b (one-way
    ANOVA within the horizon, α = 0.05). Three technical determinations were averaged
    per field composite. The extraction used ten parts water per part dry-equivalent
    soil. These concentrations characterize the source soils.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Type the measured rate as an environmental parameter and scope the
    positive malate result to its mean. Add separate arginine and lysine assay results
    at their reported precision and the field-composite DOC comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Reconcile the observed CO₂-C rates, water blanks, dry-soil units and total-response
    denominators.
  - Verify soil DOC means, uncertainty, Tukey groups and the laboratory and field
    replication.
  - Retain other studies and original source identity.
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The geographic groups were observed in existing forests. Site characteristics and
  sampling season varied with location. Respiration includes all CO₂ in the assay,
  and the water subtraction alone cannot establish how much carbon came from the added
  substrate. The relative physiological profile is derived from the 22 substrate responses.
  Table 3 concerns the whole profile and does not test individual substrates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T152333Z-boreal-subtropical-forest-a-horizon-evidence
  relationship: Rechecks the quantitative interpretation of the previous A-horizon
    substrate comparison and adds the distinct soil and assay results in the original.
```
