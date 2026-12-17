# Volatile compounds in a dated human paleofeces specimen and its underlying sediment at Paisley Cave 2

- Review: 20261217T165554Z-paisley-cave-paleofeces-and-burial-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:54:41.570995Z
- Finished UTC: 2026-12-17T16:55:54.181748Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A buried human-attributed specimen from Paisley Cave 2 had a lower camphor signal and a higher furanone signal than the sediment collected directly beneath it. Each material was analyzed in triplicate.

## Scope And Provenance

Paired archaeological measurements from a human-attributed paleofeces specimen and its underlying sediment at Paisley Cave 2 in Oregon

Selection: GOLD node 6674 identifies ancient human feces. The frozen organism inventory counts zero organisms and the habitat record omits the assertion count. The eight later BioSamples Gb0316056–Gb0316063 explicitly name human paleofeces from Utah, Arizona and Mexico; study Gs0156765 spans ancient human feces, modern fecal material and soil. The named Paisley Cave 2 specimens come from an independent archaeological study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.45106d469c | data/habitats/host_associated/paleofeces.yaml | generated | human paleofeces |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.45106d469c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.45106d469c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.45106d469c | The native validation passed. |

## Scientific And Domain Assessments

### Paired archaeological measurements from a human-attributed paleofeces specimen and its underlying sediment at Paisley Cave 2 in Oregon

evidence: supported. Targets: habitatmech:GOLD.45106d469c.

Table 1 identifies specimen 98 as 1896-PC-2/6D-51-12a, recovered in unit LU3 of Paisley Cave 2 and directly dated to 12,515–12,087 calibrated years BP. Zhao and colleagues assigned it a human source from its fecal lipid biomarkers. The excavators collected a sediment control immediately below it. This is one specimen and its underlying sediment from a series of twelve such pairs. The authors measured headspace compounds in recovered materials. Table S2 lists Hu_S98_R1–R3 for the specimen and Hu_C98_R1–R3 for its sediment. These are three analytical replicates of each material. Intensities were log₂-transformed and mean-centered. The resulting values describe relative assay signals. The mean (+)-2-bornanone (camphor) signal was 1.802 in specimen 98 and 2.774 in its sediment (Table S2). These means summarize three analytical readings per material on the transformed scale. Table 2 identifies the compound among the group discriminators; its statistical test pools sample groups. The mean signal for 5-hexyldihydro-2(3H)-furanone was 2.430 in specimen 98 and 1.724 in its sediment (Table S2), with three analytical readings per material on the same transformed scale. It was higher in the specimen while camphor was lower.

## Findings

### F1: Volatile compounds in a dated human paleofeces specimen and its underlying sediment at Paisley Cave 2

minor / open / confirmed; issue key: paisley-cave-paleofeces-and-burial-sediment.

Table 1 identifies specimen 98 as 1896-PC-2/6D-51-12a, recovered in unit LU3 of Paisley Cave 2 and directly dated to 12,515–12,087 calibrated years BP. Zhao and colleagues assigned it a human source from its fecal lipid biomarkers. The excavators collected a sediment control immediately below it. This is one specimen and its underlying sediment from a series of twelve such pairs. The authors measured headspace compounds in recovered materials. Table S2 lists Hu_S98_R1–R3 for the specimen and Hu_C98_R1–R3 for its sediment. These are three analytical replicates of each material. Intensities were log₂-transformed and mean-centered. The resulting values describe relative assay signals. The mean (+)-2-bornanone (camphor) signal was 1.802 in specimen 98 and 2.774 in its sediment (Table S2). These means summarize three analytical readings per material on the transformed scale. Table 2 identifies the compound among the group discriminators; its statistical test pools sample groups. The mean signal for 5-hexyldihydro-2(3H)-furanone was 2.430 in specimen 98 and 1.724 in its sediment (Table S2), with three analytical readings per material on the same transformed scale. It was higher in the specimen while camphor was lower.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched archaeological specimen and sediment measurements.

- Verify the specimen, radiocarbon measurement, excavation geometry and independent field-pair count.
- Use the transformations and amount of replication specified in the original tables.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/paleofeces.yaml; Native identity and source attestation | supports | GOLD node 6674 identifies ancient human feces. The frozen organism inventory counts zero organisms and the habitat record omits the assertion count. The eight later BioSamples Gb0316056–Gb0316063 explicitly name human paleofeces from Utah, Arizona and Mexico; study Gs0156765 spans ancient human feces, modern fecal material and soil. The named Paisley Cave 2 specimens come from an independent archaeological study. |
| E2 | https://doi.org/10.1016/j.isci.2023.106806; Results, Sample information; Table 1, specimen 98 | supports | Table 1 identifies specimen 98 as 1896-PC-2/6D-51-12a, recovered in unit LU3 of Paisley Cave 2 and directly dated to 12,515–12,087 calibrated years BP. Zhao and colleagues assigned it a human source from its fecal lipid biomarkers. The excavators collected a sediment control immediately below it. This is one specimen and its underlying sediment from a series of twelve such pairs. |
| E3 | https://doi.org/10.1016/j.isci.2023.106806; Table S2 TableS2 worksheet, rows labeled Hu_S98 and Hu_C98; main Methods, data transformation | supports | The authors measured headspace compounds in recovered materials. Table S2 lists Hu_S98_R1–R3 for the specimen and Hu_C98_R1–R3 for its sediment. These are three analytical replicates of each material. Intensities were log₂-transformed and mean-centered. The resulting values describe relative assay signals. |
| E4 | https://doi.org/10.1016/j.isci.2023.106806; Table S2 (+)-2-Bornanone column, six S98 and C98 records; main Table 2 | supports | The mean (+)-2-bornanone (camphor) signal was 1.802 in specimen 98 and 2.774 in its sediment (Table S2). These means summarize three analytical readings per material on the transformed scale. Table 2 identifies the compound among the group discriminators; its statistical test pools sample groups. |
| E5 | https://doi.org/10.1016/j.isci.2023.106806; Table S2 2(3H)-Furanone, 5-hexyldihydro- column, six S98 and C98 records; main Table 2 | supports | The mean signal for 5-hexyldihydro-2(3H)-furanone was 2.430 in specimen 98 and 1.724 in its sediment (Table S2), with three analytical readings per material on the same transformed scale. It was higher in the specimen while camphor was lower. |
| E6 | https://doi.org/10.1016/j.isci.2023.106806; Table S1, specimen S98 fecal sterol and bile acid profile | supports | Table S1 reports the S98 fecal lipid identification as human; this supports the identity of the named specimen. |
| E7 | https://doi.org/10.1016/j.isci.2023.106806; Results and limitations, PCA comparison and possible heat-generated volatiles | supports | The authors observed overlap between coprolite and sediment groups in their ordination and proposed movement of compounds into sediment. They did not measure direction, amount or timing of migration. Heating the recovered materials could also generate some of the volatiles. |

## Limits And Additional Notes

- The quantitative contrast concerns one directly dated specimen and one sediment sample. Neither the paper nor its supplementary table supplies a significance test for that individual pair.
- The authors observed overlap between coprolite and sediment groups in their ordination and proposed movement of compounds into sediment. They did not measure direction, amount or timing of migration. Heating the recovered materials could also generate some of the volatiles.
- The lipid biomarker assignment and the analytical headspace fingerprint are separate determinations. Table S1 documents the lipid profile of the fecal specimen. Table S2 gives transformed analytical signals, without mass concentrations.
- The separate 2020 Paisley study examined a different specimen numbered 283 whose lipid origin was unresolved. Its sediment comparison was excluded. The GOLD organism count, the eight BioSamples and the Oregon field samples describe independent inventories.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T165554Z-paisley-cave-paleofeces-and-burial-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Volatile compounds in a dated human paleofeces specimen and its underlying
  sediment at Paisley Cave 2
started_at: '2026-12-17T16:54:41.570995Z'
finished_at: '2026-12-17T16:55:54.181748Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked specimen identity, excavation
    context, transformation and the triplicate means against the original supplement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A buried human-attributed specimen from Paisley Cave 2 had a lower camphor
  signal and a higher furanone signal than the sediment collected directly beneath
  it. Each material was analyzed in triplicate.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/paleofeces.yaml
    sha256: 8f19a40441849e525c63b9156fa454d0837ddd0672c5b4a165ba46af0b6a4812
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.45106d469c
  label: human paleofeces
  path: data/habitats/host_associated/paleofeces.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paleofeces.yaml
    role: Authoritative study graph
scope:
  description: Paired archaeological measurements from a human-attributed paleofeces
    specimen and its underlying sediment at Paisley Cave 2 in Oregon
  selection: GOLD node 6674 identifies ancient human feces. The frozen organism inventory
    counts zero organisms and the habitat record omits the assertion count. The eight
    later BioSamples Gb0316056–Gb0316063 explicitly name human paleofeces from Utah,
    Arizona and Mexico; study Gs0156765 spans ancient human feces, modern fecal material
    and soil. The named Paisley Cave 2 specimens come from an independent archaeological
    study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.45106d469c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/paleofeces.yaml
  locator: Native identity and source attestation
  summary: GOLD node 6674 identifies ancient human feces. The frozen organism inventory
    counts zero organisms and the habitat record omits the assertion count. The eight
    later BioSamples Gb0316056–Gb0316063 explicitly name human paleofeces from Utah,
    Arizona and Mexico; study Gs0156765 spans ancient human feces, modern fecal material
    and soil. The named Paisley Cave 2 specimens come from an independent archaeological
    study.
  snapshot_sha256: 8f19a40441849e525c63b9156fa454d0837ddd0672c5b4a165ba46af0b6a4812
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2023.106806
  locator: Results, Sample information; Table 1, specimen 98
  summary: Table 1 identifies specimen 98 as 1896-PC-2/6D-51-12a, recovered in unit
    LU3 of Paisley Cave 2 and directly dated to 12,515–12,087 calibrated years BP.
    Zhao and colleagues assigned it a human source from its fecal lipid biomarkers.
    The excavators collected a sediment control immediately below it. This is one
    specimen and its underlying sediment from a series of twelve such pairs.
  snapshot_sha256: acefe069b2fb7e64f1c2eacfeb0952dcb7dbf38cf4b6d42c28fe661515adba46
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2023.106806
  locator: Table S2 TableS2 worksheet, rows labeled Hu_S98 and Hu_C98; main Methods,
    data transformation
  summary: The authors measured headspace compounds in recovered materials. Table
    S2 lists Hu_S98_R1–R3 for the specimen and Hu_C98_R1–R3 for its sediment. These
    are three analytical replicates of each material. Intensities were log₂-transformed
    and mean-centered. The resulting values describe relative assay signals.
  snapshot_sha256: ccec47d1f778971f6d9e2c74072097f4f81ab25b922f25eb0879a681d83f7317
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2023.106806
  locator: Table S2 (+)-2-Bornanone column, six S98 and C98 records; main Table 2
  summary: The mean (+)-2-bornanone (camphor) signal was 1.802 in specimen 98 and
    2.774 in its sediment (Table S2). These means summarize three analytical readings
    per material on the transformed scale. Table 2 identifies the compound among the
    group discriminators; its statistical test pools sample groups.
  snapshot_sha256: ccec47d1f778971f6d9e2c74072097f4f81ab25b922f25eb0879a681d83f7317
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2023.106806
  locator: Table S2 2(3H)-Furanone, 5-hexyldihydro- column, six S98 and C98 records;
    main Table 2
  summary: The mean signal for 5-hexyldihydro-2(3H)-furanone was 2.430 in specimen
    98 and 1.724 in its sediment (Table S2), with three analytical readings per material
    on the same transformed scale. It was higher in the specimen while camphor was
    lower.
  snapshot_sha256: ccec47d1f778971f6d9e2c74072097f4f81ab25b922f25eb0879a681d83f7317
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2023.106806
  locator: Table S1, specimen S98 fecal sterol and bile acid profile
  summary: Table S1 reports the S98 fecal lipid identification as human; this supports
    the identity of the named specimen.
  snapshot_sha256: b7a9099ed5e1ee3969b9543d416517216a6ddb67cb875c454caea910d95c18e7
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2023.106806
  locator: Results and limitations, PCA comparison and possible heat-generated volatiles
  summary: The authors observed overlap between coprolite and sediment groups in their
    ordination and proposed movement of compounds into sediment. They did not measure
    direction, amount or timing of migration. Heating the recovered materials could
    also generate some of the volatiles.
  snapshot_sha256: acefe069b2fb7e64f1c2eacfeb0952dcb7dbf38cf4b6d42c28fe661515adba46
  accessed_at: '2026-12-17T16:55:54.181748Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/paleofeces.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.45106d469c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/paisley-cave-paleofeces-and-burial-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.45106d469c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/paisley-cave-paleofeces-and-burial-sediment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/paisley-cave-paleofeces-and-burial-sediment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.45106d469c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Paired archaeological measurements from a human-attributed paleofeces specimen
    and its underlying sediment at Paisley Cave 2 in Oregon
  outcome: supported
  summary: Table 1 identifies specimen 98 as 1896-PC-2/6D-51-12a, recovered in unit
    LU3 of Paisley Cave 2 and directly dated to 12,515–12,087 calibrated years BP.
    Zhao and colleagues assigned it a human source from its fecal lipid biomarkers.
    The excavators collected a sediment control immediately below it. This is one
    specimen and its underlying sediment from a series of twelve such pairs. The authors
    measured headspace compounds in recovered materials. Table S2 lists Hu_S98_R1–R3
    for the specimen and Hu_C98_R1–R3 for its sediment. These are three analytical
    replicates of each material. Intensities were log₂-transformed and mean-centered.
    The resulting values describe relative assay signals. The mean (+)-2-bornanone
    (camphor) signal was 1.802 in specimen 98 and 2.774 in its sediment (Table S2).
    These means summarize three analytical readings per material on the transformed
    scale. Table 2 identifies the compound among the group discriminators; its statistical
    test pools sample groups. The mean signal for 5-hexyldihydro-2(3H)-furanone was
    2.430 in specimen 98 and 1.724 in its sediment (Table S2), with three analytical
    readings per material on the same transformed scale. It was higher in the specimen
    while camphor was lower.
  target_ids:
  - habitatmech:GOLD.45106d469c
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
  issue_key: paisley-cave-paleofeces-and-burial-sediment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Volatile compounds in a dated human paleofeces specimen and its underlying
    sediment at Paisley Cave 2
  description: Table 1 identifies specimen 98 as 1896-PC-2/6D-51-12a, recovered in
    unit LU3 of Paisley Cave 2 and directly dated to 12,515–12,087 calibrated years
    BP. Zhao and colleagues assigned it a human source from its fecal lipid biomarkers.
    The excavators collected a sediment control immediately below it. This is one
    specimen and its underlying sediment from a series of twelve such pairs. The authors
    measured headspace compounds in recovered materials. Table S2 lists Hu_S98_R1–R3
    for the specimen and Hu_C98_R1–R3 for its sediment. These are three analytical
    replicates of each material. Intensities were log₂-transformed and mean-centered.
    The resulting values describe relative assay signals. The mean (+)-2-bornanone
    (camphor) signal was 1.802 in specimen 98 and 2.774 in its sediment (Table S2).
    These means summarize three analytical readings per material on the transformed
    scale. Table 2 identifies the compound among the group discriminators; its statistical
    test pools sample groups. The mean signal for 5-hexyldihydro-2(3H)-furanone was
    2.430 in specimen 98 and 1.724 in its sediment (Table S2), with three analytical
    readings per material on the same transformed scale. It was higher in the specimen
    while camphor was lower.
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
  - habitatmech:GOLD.45106d469c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paleofeces.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched archaeological specimen and sediment measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the specimen, radiocarbon measurement, excavation geometry and independent
    field-pair count.
  - Use the transformations and amount of replication specified in the original tables.
  target_ids:
  - habitatmech:GOLD.45106d469c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paleofeces.yaml
    role: Authoritative study graph
limitations:
- The quantitative contrast concerns one directly dated specimen and one sediment
  sample. Neither the paper nor its supplementary table supplies a significance test
  for that individual pair.
- The authors observed overlap between coprolite and sediment groups in their ordination
  and proposed movement of compounds into sediment. They did not measure direction,
  amount or timing of migration. Heating the recovered materials could also generate
  some of the volatiles.
- The lipid biomarker assignment and the analytical headspace fingerprint are separate
  determinations. Table S1 documents the lipid profile of the fecal specimen. Table
  S2 gives transformed analytical signals, without mass concentrations.
- The separate 2020 Paisley study examined a different specimen numbered 283 whose
  lipid origin was unresolved. Its sediment comparison was excluded. The GOLD organism
  count, the eight BioSamples and the Oregon field samples describe independent inventories.
related_reviews: []
```
