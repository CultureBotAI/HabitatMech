# Native soil carbon respiration and microbial lipids after substrate additions to three Taymyr tundra horizons

- Review: 20261219T134154Z-taymyr-tundra-horizons-and-native-carbon-priming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T13:39:34.193318Z
- Finished UTC: 2026-12-19T13:41:54.784148Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a laboratory tracer experiment on a Taymyr tundra soil profile, all four organic additions increased native carbon respiration in mineral subsoil. In buried organic material, only amino acids and protein increased native respiration. Cellulose decreased it in the surface horizon.

## Scope And Provenance

Wild et al. pooled samples horizontally within a single 2 m wide tundra soil profile on the Taymyr Peninsula. In August 2011 the active layer was about 80 cm deep. They sampled organic topsoil (OA), buried organic material (Ajj) and adjoining mineral subsoil (BCg). Both subsoil materials came from 50–70 cm. Four incubation replicates per treatment supplied the respiration series and five supplied the lipid endpoints.

Selection: The native tundra soil is soil that is part of a tundra ecosystem. The original names the Taymyr collection as a shrubby moss tundra and resolves the three field horizons.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 38d2793395747bcb4f4b54c3ea84773b3f3b9563.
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

### Native soil carbon respiration and microbial lipids after substrate additions to three Taymyr tundra horizons

evidence: supported. Targets: habitatmech:GOLD.d808a23d62.

Wild et al. pooled samples horizontally within a single 2 m wide tundra soil profile on the Taymyr Peninsula. In August 2011 the active layer was about 80 cm deep. They sampled organic topsoil (OA), buried organic material (Ajj) and adjoining mineral subsoil (BCg). Both subsoil materials came from 50–70 cm. Four incubation replicates per treatment supplied the respiration series and five supplied the lipid endpoints. The authors used carbon-13-labeled glucose, amino acids, cellulose or protein to separate CO₂ derived from the added substrate from CO₂ derived from native soil organic matter. The comparison used unamended soil at day six for glucose and amino acids and at day ten for cellulose and protein. Supplementary Table 2 reports cumulative native carbon respired in excess of each matching control, in µmol C per g soil C. In the OA horizon, cumulative native carbon respiration relative to matched controls changed by +74.49, −83.25, −127.29 and +147.12 µmol C per g soil C after glucose, amino acids, cellulose and protein, respectively. Only cellulose and protein differed significantly from the controls (P&lt;.05). These corresponded to 14% less and 17% more native carbon respired (Fig. 2 and Supplementary Table 2). In buried Ajj material, the excess native carbon respired was +6.15 for glucose, +89.90 for amino acids, +1.63 for cellulose and +169.65 for protein, in µmol C per g soil C. Amino acids and protein each approximately doubled cumulative native respiration (P&lt;.001). Neither glucose nor cellulose significantly changed it (Fig. 2 and Supplementary Table 2). In BCg mineral subsoil, glucose, amino acids, cellulose and protein increased cumulative respiration of native organic carbon by 739.63, 595.85, 811.25 and 994.56 µmol C per g soil C above the time-matched unamended controls. All four contrasts had P&lt;.001 (Fig. 2 and Supplementary Table 2). At day six, total microbial phospholipid fatty-acid carbon in controls, glucose and amino-acid treatments was 89.9, 122.2 and 131.3 in OA, 21.5, 37.8 and 39.0 in Ajj, and 49.5, 28.3 and 40.5 in BCg, all in µmol C per g soil C. Both additions increased total lipids in OA and Ajj. Only glucose significantly decreased total lipids in BCg (Supplementary Table 3 and Results §3.2). Figure 3 compares relative microbial lipid profiles within each horizon. Glucose and amino acids each altered the profile in the buried Ajj and mineral BCg horizons. No treatment had a significant profile contrast in the OA horizon. Neither cellulose nor protein showed a significant profile contrast in either subsoil. The lipid assay used five portions per treatment from the same horizon composite.

## Findings

### F1: The record lacks the three-horizon Taymyr test of native carbon priming

minor / open / confirmed; issue key: taymyr-tundra-horizons-and-native-carbon-priming.

In a laboratory tracer experiment on a Taymyr tundra soil profile, all four organic additions increased native carbon respiration in mineral subsoil. In buried organic material, only amino acids and protein increased native respiration. Cellulose decreased it in the surface horizon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three horizon-specific native respiration contrasts and measured community lipid responses in Taymyr tundra soil.

- Preserve the five prior studies and habitat identity.
- Check signed carbon differences and same-duration controls in all three horizons.
- Separate phospholipid abundance from relative community composition and record the single field profile.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tundra_soil.yaml; GOLD tundra soil definition and existing graphs | supports | The native tundra soil is soil that is part of a tundra ecosystem. The original names the Taymyr collection as a shrubby moss tundra and resolves the three field horizons. |
| E2 | DOI:10.1016/j.soilbio.2014.04.014; Methods §§2.1–2.6 and Results §§3.1–3.2 | supports | Wild et al. pooled samples horizontally within a single 2 m wide tundra soil profile on the Taymyr Peninsula. In August 2011 the active layer was about 80 cm deep. They sampled organic topsoil (OA), buried organic material (Ajj) and adjoining mineral subsoil (BCg). Both subsoil materials came from 50–70 cm. Four incubation replicates per treatment supplied the respiration series and five supplied the lipid endpoints. The authors used carbon-13-labeled glucose, amino acids, cellulose or protein to separate CO₂ derived from the added substrate from CO₂ derived from native soil organic matter. The comparison used unamended soil at day six for glucose and amino acids and at day ten for cellulose and protein. Supplementary Table 2 reports cumulative native carbon respired in excess of each matching control, in µmol C per g soil C. |
| E3 | DOI:10.1016/j.soilbio.2014.04.014; Supplementary Table 2, four priming rows across OA, Ajj and BCg | supports | In the OA horizon, cumulative native carbon respiration relative to matched controls changed by +74.49, −83.25, −127.29 and +147.12 µmol C per g soil C after glucose, amino acids, cellulose and protein, respectively. Only cellulose and protein differed significantly from the controls (P&lt;.05). These corresponded to 14% less and 17% more native carbon respired (Fig. 2 and Supplementary Table 2). In buried Ajj material, the excess native carbon respired was +6.15 for glucose, +89.90 for amino acids, +1.63 for cellulose and +169.65 for protein, in µmol C per g soil C. Amino acids and protein each approximately doubled cumulative native respiration (P&lt;.001). Neither glucose nor cellulose significantly changed it (Fig. 2 and Supplementary Table 2). In BCg mineral subsoil, glucose, amino acids, cellulose and protein increased cumulative respiration of native organic carbon by 739.63, 595.85, 811.25 and 994.56 µmol C per g soil C above the time-matched unamended controls. All four contrasts had P&lt;.001 (Fig. 2 and Supplementary Table 2). |
| E4 | DOI:10.1016/j.soilbio.2014.04.014; Figure 2, means and significance versus each time-matched control | supports | In the OA horizon, cumulative native carbon respiration relative to matched controls changed by +74.49, −83.25, −127.29 and +147.12 µmol C per g soil C after glucose, amino acids, cellulose and protein, respectively. Only cellulose and protein differed significantly from the controls (P&lt;.05). These corresponded to 14% less and 17% more native carbon respired (Fig. 2 and Supplementary Table 2). In buried Ajj material, the excess native carbon respired was +6.15 for glucose, +89.90 for amino acids, +1.63 for cellulose and +169.65 for protein, in µmol C per g soil C. Amino acids and protein each approximately doubled cumulative native respiration (P&lt;.001). Neither glucose nor cellulose significantly changed it (Fig. 2 and Supplementary Table 2). In BCg mineral subsoil, glucose, amino acids, cellulose and protein increased cumulative respiration of native organic carbon by 739.63, 595.85, 811.25 and 994.56 µmol C per g soil C above the time-matched unamended controls. All four contrasts had P&lt;.001 (Fig. 2 and Supplementary Table 2). |
| E5 | DOI:10.1016/j.soilbio.2014.04.014; Supplementary Table 3, Total row | supports | At day six, total microbial phospholipid fatty-acid carbon in controls, glucose and amino-acid treatments was 89.9, 122.2 and 131.3 in OA, 21.5, 37.8 and 39.0 in Ajj, and 49.5, 28.3 and 40.5 in BCg, all in µmol C per g soil C. Both additions increased total lipids in OA and Ajj. Only glucose significantly decreased total lipids in BCg (Supplementary Table 3 and Results §3.2). |
| E6 | DOI:10.1016/j.soilbio.2014.04.014; Figure 3, comparisons of relative lipid profiles | supports | Figure 3 compares relative microbial lipid profiles within each horizon. Glucose and amino acids each altered the profile in the buried Ajj and mineral BCg horizons. No treatment had a significant profile contrast in the OA horizon. Neither cellulose nor protein showed a significant profile contrast in either subsoil. The lipid assay used five portions per treatment from the same horizon composite. |
| E7 | reviews/structured/20261219T111101Z-abisko-wet-heath-soil-litter-and-microbial-phosphorus/review.yaml; Earlier Abisko field study | supports | The earlier review examined wet-heath warming and litter inputs at Abisko. |

## Limits And Additional Notes

- Each horizon represents one pooled sample from a single profile in shrubby moss tundra. The five assay portions per treatment provide laboratory replication.
- The sampled material was in the seasonally thawed active layer. The laboratory results do not measure an in situ landscape flux or decomposition of continuously frozen soil.
- Monomer and polymer treatments ended at different times and used their own unamended controls. The priming contrasts use native soil carbon as the mass denominator. Relative community profiles and total lipid carbon are separate measurements.
- Possible nutrient constraints and increased extracellular enzyme production were interpretations. Neither was directly measured in this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T134154Z-taymyr-tundra-horizons-and-native-carbon-priming
kind: record
repository: CultureBotAI/HabitatMech
title: Native soil carbon respiration and microbial lipids after substrate additions
  to three Taymyr tundra horizons
started_at: '2026-12-19T13:39:34.193318Z'
finished_at: '2026-12-19T13:41:54.784148Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The original isotope-partitioned measurements and total lipid-carbon
    rows were checked against Supplementary Tables 2 and 3, with an independent read
    of Figures 2 and 3 and the experimental units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a laboratory tracer experiment on a Taymyr tundra soil profile, all four
  organic additions increased native carbon respiration in mineral subsoil. In buried
  organic material, only amino acids and protein increased native respiration. Cellulose
  decreased it in the surface horizon.
source:
  git_revision: 38d2793395747bcb4f4b54c3ea84773b3f3b9563
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tundra_soil.yaml
    sha256: b6f98c7febbff11493f4aa477155e04bdf35f28dc650668512d81410e8047980
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T111101Z-abisko-wet-heath-soil-litter-and-microbial-phosphorus/review.yaml
    sha256: 96d859d8e9ed3a414d511abe2ce61e95d7bc0b1ab80c140498835e211d409ad1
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
  description: Wild et al. pooled samples horizontally within a single 2 m wide tundra
    soil profile on the Taymyr Peninsula. In August 2011 the active layer was about
    80 cm deep. They sampled organic topsoil (OA), buried organic material (Ajj) and
    adjoining mineral subsoil (BCg). Both subsoil materials came from 50–70 cm. Four
    incubation replicates per treatment supplied the respiration series and five supplied
    the lipid endpoints.
  selection: The native tundra soil is soil that is part of a tundra ecosystem. The
    original names the Taymyr collection as a shrubby moss tundra and resolves the
    three field horizons.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d808a23d62
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tundra_soil.yaml
  locator: GOLD tundra soil definition and existing graphs
  summary: The native tundra soil is soil that is part of a tundra ecosystem. The
    original names the Taymyr collection as a shrubby moss tundra and resolves the
    three field horizons.
  snapshot_sha256: b6f98c7febbff11493f4aa477155e04bdf35f28dc650668512d81410e8047980
  accessed_at: '2026-12-19T13:41:54.784148Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2014.04.014
  locator: Methods §§2.1–2.6 and Results §§3.1–3.2
  summary: Wild et al. pooled samples horizontally within a single 2 m wide tundra
    soil profile on the Taymyr Peninsula. In August 2011 the active layer was about
    80 cm deep. They sampled organic topsoil (OA), buried organic material (Ajj) and
    adjoining mineral subsoil (BCg). Both subsoil materials came from 50–70 cm. Four
    incubation replicates per treatment supplied the respiration series and five supplied
    the lipid endpoints. The authors used carbon-13-labeled glucose, amino acids,
    cellulose or protein to separate CO₂ derived from the added substrate from CO₂
    derived from native soil organic matter. The comparison used unamended soil at
    day six for glucose and amino acids and at day ten for cellulose and protein.
    Supplementary Table 2 reports cumulative native carbon respired in excess of each
    matching control, in µmol C per g soil C.
  snapshot_sha256: 5a974f6bbd77cf62862f6ba3471c55d696ac4379beba65e6bcdce87db1ff26a2
  accessed_at: '2026-12-19T13:41:54.784148Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2014.04.014
  locator: Supplementary Table 2, four priming rows across OA, Ajj and BCg
  summary: In the OA horizon, cumulative native carbon respiration relative to matched
    controls changed by +74.49, −83.25, −127.29 and +147.12 µmol C per g soil C after
    glucose, amino acids, cellulose and protein, respectively. Only cellulose and
    protein differed significantly from the controls (P<.05). These corresponded to
    14% less and 17% more native carbon respired (Fig. 2 and Supplementary Table 2).
    In buried Ajj material, the excess native carbon respired was +6.15 for glucose,
    +89.90 for amino acids, +1.63 for cellulose and +169.65 for protein, in µmol C
    per g soil C. Amino acids and protein each approximately doubled cumulative native
    respiration (P<.001). Neither glucose nor cellulose significantly changed it (Fig.
    2 and Supplementary Table 2). In BCg mineral subsoil, glucose, amino acids, cellulose
    and protein increased cumulative respiration of native organic carbon by 739.63,
    595.85, 811.25 and 994.56 µmol C per g soil C above the time-matched unamended
    controls. All four contrasts had P<.001 (Fig. 2 and Supplementary Table 2).
  snapshot_sha256: c7d978736a3a6c72c4e7a156dba55334d1ad22f2fe7c5cbd727ebdd5947331e2
  accessed_at: '2026-12-19T13:41:54.784148Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2014.04.014
  locator: Figure 2, means and significance versus each time-matched control
  summary: In the OA horizon, cumulative native carbon respiration relative to matched
    controls changed by +74.49, −83.25, −127.29 and +147.12 µmol C per g soil C after
    glucose, amino acids, cellulose and protein, respectively. Only cellulose and
    protein differed significantly from the controls (P<.05). These corresponded to
    14% less and 17% more native carbon respired (Fig. 2 and Supplementary Table 2).
    In buried Ajj material, the excess native carbon respired was +6.15 for glucose,
    +89.90 for amino acids, +1.63 for cellulose and +169.65 for protein, in µmol C
    per g soil C. Amino acids and protein each approximately doubled cumulative native
    respiration (P<.001). Neither glucose nor cellulose significantly changed it (Fig.
    2 and Supplementary Table 2). In BCg mineral subsoil, glucose, amino acids, cellulose
    and protein increased cumulative respiration of native organic carbon by 739.63,
    595.85, 811.25 and 994.56 µmol C per g soil C above the time-matched unamended
    controls. All four contrasts had P<.001 (Fig. 2 and Supplementary Table 2).
  snapshot_sha256: 202acac8f9bdbd2f18a1105c79abca003dd92a4e74dd929a32fd2560cd6d50c6
  accessed_at: '2026-12-19T13:41:54.784148Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2014.04.014
  locator: Supplementary Table 3, Total row
  summary: At day six, total microbial phospholipid fatty-acid carbon in controls,
    glucose and amino-acid treatments was 89.9, 122.2 and 131.3 in OA, 21.5, 37.8
    and 39.0 in Ajj, and 49.5, 28.3 and 40.5 in BCg, all in µmol C per g soil C. Both
    additions increased total lipids in OA and Ajj. Only glucose significantly decreased
    total lipids in BCg (Supplementary Table 3 and Results §3.2).
  snapshot_sha256: c7d978736a3a6c72c4e7a156dba55334d1ad22f2fe7c5cbd727ebdd5947331e2
  accessed_at: '2026-12-19T13:41:54.784148Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2014.04.014
  locator: Figure 3, comparisons of relative lipid profiles
  summary: Figure 3 compares relative microbial lipid profiles within each horizon.
    Glucose and amino acids each altered the profile in the buried Ajj and mineral
    BCg horizons. No treatment had a significant profile contrast in the OA horizon.
    Neither cellulose nor protein showed a significant profile contrast in either
    subsoil. The lipid assay used five portions per treatment from the same horizon
    composite.
  snapshot_sha256: 673ae4a34f2538f20e7bd9186f7aee86da5abe519dcb6620546b587dbb76bb9c
  accessed_at: '2026-12-19T13:41:54.784148Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261219T111101Z-abisko-wet-heath-soil-litter-and-microbial-phosphorus/review.yaml
  locator: Earlier Abisko field study
  summary: The earlier review examined wet-heath warming and litter inputs at Abisko.
  snapshot_sha256: 96d859d8e9ed3a414d511abe2ce61e95d7bc0b1ab80c140498835e211d409ad1
  accessed_at: '2026-12-19T13:41:54.784148Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/taymyr-tundra-horizons-and-native-carbon-priming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d808a23d62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/taymyr-tundra-horizons-and-native-carbon-priming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/taymyr-tundra-horizons-and-native-carbon-priming/projected.tsv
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
  topic: Native soil carbon respiration and microbial lipids after substrate additions
    to three Taymyr tundra horizons
  outcome: supported
  summary: Wild et al. pooled samples horizontally within a single 2 m wide tundra
    soil profile on the Taymyr Peninsula. In August 2011 the active layer was about
    80 cm deep. They sampled organic topsoil (OA), buried organic material (Ajj) and
    adjoining mineral subsoil (BCg). Both subsoil materials came from 50–70 cm. Four
    incubation replicates per treatment supplied the respiration series and five supplied
    the lipid endpoints. The authors used carbon-13-labeled glucose, amino acids,
    cellulose or protein to separate CO₂ derived from the added substrate from CO₂
    derived from native soil organic matter. The comparison used unamended soil at
    day six for glucose and amino acids and at day ten for cellulose and protein.
    Supplementary Table 2 reports cumulative native carbon respired in excess of each
    matching control, in µmol C per g soil C. In the OA horizon, cumulative native
    carbon respiration relative to matched controls changed by +74.49, −83.25, −127.29
    and +147.12 µmol C per g soil C after glucose, amino acids, cellulose and protein,
    respectively. Only cellulose and protein differed significantly from the controls
    (P<.05). These corresponded to 14% less and 17% more native carbon respired (Fig.
    2 and Supplementary Table 2). In buried Ajj material, the excess native carbon
    respired was +6.15 for glucose, +89.90 for amino acids, +1.63 for cellulose and
    +169.65 for protein, in µmol C per g soil C. Amino acids and protein each approximately
    doubled cumulative native respiration (P<.001). Neither glucose nor cellulose
    significantly changed it (Fig. 2 and Supplementary Table 2). In BCg mineral subsoil,
    glucose, amino acids, cellulose and protein increased cumulative respiration of
    native organic carbon by 739.63, 595.85, 811.25 and 994.56 µmol C per g soil C
    above the time-matched unamended controls. All four contrasts had P<.001 (Fig.
    2 and Supplementary Table 2). At day six, total microbial phospholipid fatty-acid
    carbon in controls, glucose and amino-acid treatments was 89.9, 122.2 and 131.3
    in OA, 21.5, 37.8 and 39.0 in Ajj, and 49.5, 28.3 and 40.5 in BCg, all in µmol
    C per g soil C. Both additions increased total lipids in OA and Ajj. Only glucose
    significantly decreased total lipids in BCg (Supplementary Table 3 and Results
    §3.2). Figure 3 compares relative microbial lipid profiles within each horizon.
    Glucose and amino acids each altered the profile in the buried Ajj and mineral
    BCg horizons. No treatment had a significant profile contrast in the OA horizon.
    Neither cellulose nor protein showed a significant profile contrast in either
    subsoil. The lipid assay used five portions per treatment from the same horizon
    composite.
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
  issue_key: taymyr-tundra-horizons-and-native-carbon-priming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks the three-horizon Taymyr test of native carbon priming
  description: In a laboratory tracer experiment on a Taymyr tundra soil profile,
    all four organic additions increased native carbon respiration in mineral subsoil.
    In buried organic material, only amino acids and protein increased native respiration.
    Cellulose decreased it in the surface horizon.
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
  description: Add the three horizon-specific native respiration contrasts and measured
    community lipid responses in Taymyr tundra soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the five prior studies and habitat identity.
  - Check signed carbon differences and same-duration controls in all three horizons.
  - Separate phospholipid abundance from relative community composition and record
    the single field profile.
  target_ids:
  - habitatmech:GOLD.d808a23d62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_soil.yaml
    role: Authoritative study graph
limitations:
- Each horizon represents one pooled sample from a single profile in shrubby moss
  tundra. The five assay portions per treatment provide laboratory replication.
- The sampled material was in the seasonally thawed active layer. The laboratory results
  do not measure an in situ landscape flux or decomposition of continuously frozen
  soil.
- Monomer and polymer treatments ended at different times and used their own unamended
  controls. The priming contrasts use native soil carbon as the mass denominator.
  Relative community profiles and total lipid carbon are separate measurements.
- Possible nutrient constraints and increased extracellular enzyme production were
  interpretations. Neither was directly measured in this comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T111101Z-abisko-wet-heath-soil-litter-and-microbial-phosphorus
  relationship: The earlier review examined wet-heath warming and litter inputs at
    Abisko.
```
