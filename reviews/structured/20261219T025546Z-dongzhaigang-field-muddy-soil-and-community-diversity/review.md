# Bacterial community richness in root-adhering and nonadherent black muddy soil at Dongzhaigang

- Review: 20261219T025546Z-dongzhaigang-field-muddy-soil-and-community-diversity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:51:49.503606Z
- Finished UTC: 2026-12-19T02:55:46.800633Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On 3 May 2021 the investigators sampled water-saturated black muddy soil around Bruguiera gymnorrhiza at Dongzhaigang, Hainan. Per-sample bacterial richness and the reported diversity summaries differed numerically with proximity to the roots. The across-host test found no significant difference between the two exterior soil compartments.

## Scope And Provenance

Naturally occurring black mud from the field and two external soil compartments from the same tree population.

Selection: The original expressly identifies this substrate as muddy soil. Three prior graphs cover prepared clay gas or paddy field soil physics.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e89ca2aebbddb5d6051540df8ac27c2abb9bcbb7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005771 | data/habitats/terrestrial/muddy_soil.yaml | generated | muddy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005771 | The native validation passed. |
| overlay | passed | True | ENVO:00005771 | The native validation passed. |
| strict | passed | True | ENVO:00005771 | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial community richness in root-adhering and nonadherent black muddy soil at Dongzhaigang

evidence: supported. Targets: ENVO:00005771.

Sui and colleagues describe the soil supporting Bruguiera gymnorrhiza at Dongzhaigang as black muddy soil containing decayed plant material and soaked by seawater year-round. On 3 May 2021 they collected five biological replicates per host, each comprising five pooled subsamples, and separated the soil adhering to the roots from the surrounding nonadherent soil. Root interiors and the sandy or semi-muddy soils of the other hosts were separate samples. The authors classified the mud by field appearance and gave no measured mud mass fraction. In Table S1, nonadherent soil samples BGN11–BGN15 had 1,751, 1,841, 1,791, 1,836 and 1,791 bacterial operational taxonomic units (OTUs). The five root-adhering soils BGS11–BGS15 had 1,582, 1,657, 1,550, 1,669 and 1,599 OTUs. Arithmetic means calculated from the printed rows are 1,802 and 1,611.4 OTUs per composite, respectively. These counts refer to sequence-defined groups in sampled soil. Each composite pooled five subsamples. Table S2 gives compartment-level feature counts of 2,205 and 2,128 for nonadherent and root-adhering soil, respectively. The corresponding Chao1 richness estimates were 2,398 and 2,341.0652, and the ACE estimates were 2,353.4254 and 2,288.8487. These entries summarize the B. gymnorrhiza soil compartments and have a different denominator from the per-sample OTU counts in Table S1. The table provides no compartment-specific uncertainty or significance test. Table S2 reports Shannon diversity of 9.5320 in nonadherent and 8.7493 in root-adhering B. gymnorrhiza soil, and Simpson indices of 0.9973 and 0.9939. Fig. 5 and the Results report no significant difference between the two exterior compartments across all four hosts for Shannon, Simpson, ACE or Chao1. That test pools multiple host and soil settings. The paper gives no host-specific comparison P value for these two black-mud groups.

## Findings

### F1: Muddy soil lacks a directly measured field community on its natural substrate

minor / open / confirmed; issue key: dongzhaigang-field-muddy-soil-and-community-diversity.

On 3 May 2021 the investigators sampled water-saturated black muddy soil around Bruguiera gymnorrhiza at Dongzhaigang, Hainan. Per-sample bacterial richness and the reported diversity summaries differed numerically with proximity to the roots. The across-host test found no significant difference between the two exterior soil compartments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field soil community richness and diversity at Dongzhaigang.

- Retain the existing substrate identity, one GOLD attestation and three existing graphs.
- Keep individual samples and group-level summaries distinct.
- Describe the across-host null at its reported scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/muddy_soil.yaml; Native muddy-soil definition, GOLD mud-soil path and all three existing graphs | supports | The GOLD terrestrial soil/mud source gives six organism assertions. The previous three graphs record prepared-clay net methane or field physical measurements. |
| E2 | PMID:37810771; Materials and Methods, Plant materials and sampling; Discussion, host-specific soil descriptions; Fig. 1 | supports | Sui and colleagues describe the soil supporting Bruguiera gymnorrhiza at Dongzhaigang as black muddy soil containing decayed plant material and soaked by seawater year-round. On 3 May 2021 they collected five biological replicates per host, each comprising five pooled subsamples, and separated the soil adhering to the roots from the surrounding nonadherent soil. Root interiors and the sandy or semi-muddy soils of the other hosts were separate samples. The authors classified the mud by field appearance and gave no measured mud mass fraction. |
| E3 | PMID:37810771; Table S1 (Supplemental Information 4), BGN11–BGN15 and BGS11–BGS15, OTU_Num column | supports | In Table S1, nonadherent soil samples BGN11–BGN15 had 1,751, 1,841, 1,791, 1,836 and 1,791 bacterial operational taxonomic units (OTUs). The five root-adhering soils BGS11–BGS15 had 1,582, 1,657, 1,550, 1,669 and 1,599 OTUs. Arithmetic means calculated from the printed rows are 1,802 and 1,611.4 OTUs per composite, respectively. These counts refer to sequence-defined groups in sampled soil. Each composite pooled five subsamples. |
| E4 | PMID:37810771; Table S2 (Supplemental Information 5), BG rows N and S, Feature, Chao1 and ACE columns | supports | Table S2 gives compartment-level feature counts of 2,205 and 2,128 for nonadherent and root-adhering soil, respectively. The corresponding Chao1 richness estimates were 2,398 and 2,341.0652, and the ACE estimates were 2,353.4254 and 2,288.8487. These entries summarize the B. gymnorrhiza soil compartments and have a different denominator from the per-sample OTU counts in Table S1. The table provides no compartment-specific uncertainty or significance test. |
| E5 | PMID:37810771; Table S2 (Supplemental Information 5), BG rows N and S, Shannon and Simpson columns; article Fig. 5 and Results, alpha diversity | supports | Table S2 reports Shannon diversity of 9.5320 in nonadherent and 8.7493 in root-adhering B. gymnorrhiza soil, and Simpson indices of 0.9973 and 0.9939. Fig. 5 and the Results report no significant difference between the two exterior compartments across all four hosts for Shannon, Simpson, ACE or Chao1. That test pools multiple host and soil settings. The paper gives no host-specific comparison P value for these two black-mud groups. |

## Limits And Additional Notes

- One collection date and one mangrove site. Tree species, growth stage, tidal setting and substrate vary in the broader comparison. The B. gymnorrhiza exterior samples describe black mud from one field population.
- The field comparison is observational. Soil community markers represent sequence-defined groups and diversity indices. No microbial process rates, soil texture manipulation or measured root effect were reported.
- The group summaries in Table S2 differ from sample-level counts. Fig. 5 tests aggregate compartments across all hosts, without a B. gymnorrhiza-specific pairwise test.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T025546Z-dongzhaigang-field-muddy-soil-and-community-diversity
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial community richness in root-adhering and nonadherent black muddy soil
  at Dongzhaigang
started_at: '2026-12-19T02:51:49.503606Z'
finished_at: '2026-12-19T02:55:46.800633Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the field description, source
    units, Table S2 and the scope of the significance test.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On 3 May 2021 the investigators sampled water-saturated black muddy soil
  around Bruguiera gymnorrhiza at Dongzhaigang, Hainan. Per-sample bacterial richness
  and the reported diversity summaries differed numerically with proximity to the
  roots. The across-host test found no significant difference between the two exterior
  soil compartments.
source:
  git_revision: e89ca2aebbddb5d6051540df8ac27c2abb9bcbb7
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/muddy_soil.yaml
    sha256: eda5dc59202f167a1a22b4914080894270085ca0424d1c93c3dec70ee7d76a58
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T081505Z-thai-muddy-clay-amendment-and-net-methane/review.yaml
    sha256: 75725ca815e704643e74dbbd040c9ad719b660dd8122571066dcce83e48e2424
    role: context
targets:
- target_id: ENVO:00005771
  label: muddy soil
  path: data/habitats/terrestrial/muddy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
scope:
  description: Naturally occurring black mud from the field and two external soil
    compartments from the same tree population.
  selection: The original expressly identifies this substrate as muddy soil. Three
    prior graphs cover prepared clay gas or paddy field soil physics.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005771
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/muddy_soil.yaml
  locator: Native muddy-soil definition, GOLD mud-soil path and all three existing
    graphs
  summary: The GOLD terrestrial soil/mud source gives six organism assertions. The
    previous three graphs record prepared-clay net methane or field physical measurements.
  snapshot_sha256: eda5dc59202f167a1a22b4914080894270085ca0424d1c93c3dec70ee7d76a58
  accessed_at: '2026-12-19T02:55:46.800633Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:37810771
  locator: Materials and Methods, Plant materials and sampling; Discussion, host-specific
    soil descriptions; Fig. 1
  summary: Sui and colleagues describe the soil supporting Bruguiera gymnorrhiza at
    Dongzhaigang as black muddy soil containing decayed plant material and soaked
    by seawater year-round. On 3 May 2021 they collected five biological replicates
    per host, each comprising five pooled subsamples, and separated the soil adhering
    to the roots from the surrounding nonadherent soil. Root interiors and the sandy
    or semi-muddy soils of the other hosts were separate samples. The authors classified
    the mud by field appearance and gave no measured mud mass fraction.
  snapshot_sha256: 43e85aba12f1c37e8e1e6e06d2a17b9406dfc181839c37b14bd695e8e432590e
  accessed_at: '2026-12-19T02:55:46.800633Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:37810771
  locator: Table S1 (Supplemental Information 4), BGN11–BGN15 and BGS11–BGS15, OTU_Num
    column
  summary: In Table S1, nonadherent soil samples BGN11–BGN15 had 1,751, 1,841, 1,791,
    1,836 and 1,791 bacterial operational taxonomic units (OTUs). The five root-adhering
    soils BGS11–BGS15 had 1,582, 1,657, 1,550, 1,669 and 1,599 OTUs. Arithmetic means
    calculated from the printed rows are 1,802 and 1,611.4 OTUs per composite, respectively.
    These counts refer to sequence-defined groups in sampled soil. Each composite
    pooled five subsamples.
  snapshot_sha256: 3815bab17dbeb6a351bcfbdd1e1b77cc6c555e74f60975a4b0f56dbf1787ae40
  accessed_at: '2026-12-19T02:55:46.800633Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:37810771
  locator: Table S2 (Supplemental Information 5), BG rows N and S, Feature, Chao1
    and ACE columns
  summary: Table S2 gives compartment-level feature counts of 2,205 and 2,128 for
    nonadherent and root-adhering soil, respectively. The corresponding Chao1 richness
    estimates were 2,398 and 2,341.0652, and the ACE estimates were 2,353.4254 and
    2,288.8487. These entries summarize the B. gymnorrhiza soil compartments and have
    a different denominator from the per-sample OTU counts in Table S1. The table
    provides no compartment-specific uncertainty or significance test.
  snapshot_sha256: 8a85fa64c0e997371314a1b5ceb6ac01be6d24ff91050a62d82c82bb4cc26d8c
  accessed_at: '2026-12-19T02:55:46.800633Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:37810771
  locator: Table S2 (Supplemental Information 5), BG rows N and S, Shannon and Simpson
    columns; article Fig. 5 and Results, alpha diversity
  summary: Table S2 reports Shannon diversity of 9.5320 in nonadherent and 8.7493
    in root-adhering B. gymnorrhiza soil, and Simpson indices of 0.9973 and 0.9939.
    Fig. 5 and the Results report no significant difference between the two exterior
    compartments across all four hosts for Shannon, Simpson, ACE or Chao1. That test
    pools multiple host and soil settings. The paper gives no host-specific comparison
    P value for these two black-mud groups.
  snapshot_sha256: 8a85fa64c0e997371314a1b5ceb6ac01be6d24ff91050a62d82c82bb4cc26d8c
  accessed_at: '2026-12-19T02:55:46.800633Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/muddy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/dongzhaigang-field-muddy-soil-and-community-diversity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/dongzhaigang-field-muddy-soil-and-community-diversity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/dongzhaigang-field-muddy-soil-and-community-diversity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial community richness in root-adhering and nonadherent black muddy
    soil at Dongzhaigang
  outcome: supported
  summary: Sui and colleagues describe the soil supporting Bruguiera gymnorrhiza at
    Dongzhaigang as black muddy soil containing decayed plant material and soaked
    by seawater year-round. On 3 May 2021 they collected five biological replicates
    per host, each comprising five pooled subsamples, and separated the soil adhering
    to the roots from the surrounding nonadherent soil. Root interiors and the sandy
    or semi-muddy soils of the other hosts were separate samples. The authors classified
    the mud by field appearance and gave no measured mud mass fraction. In Table S1,
    nonadherent soil samples BGN11–BGN15 had 1,751, 1,841, 1,791, 1,836 and 1,791
    bacterial operational taxonomic units (OTUs). The five root-adhering soils BGS11–BGS15
    had 1,582, 1,657, 1,550, 1,669 and 1,599 OTUs. Arithmetic means calculated from
    the printed rows are 1,802 and 1,611.4 OTUs per composite, respectively. These
    counts refer to sequence-defined groups in sampled soil. Each composite pooled
    five subsamples. Table S2 gives compartment-level feature counts of 2,205 and
    2,128 for nonadherent and root-adhering soil, respectively. The corresponding
    Chao1 richness estimates were 2,398 and 2,341.0652, and the ACE estimates were
    2,353.4254 and 2,288.8487. These entries summarize the B. gymnorrhiza soil compartments
    and have a different denominator from the per-sample OTU counts in Table S1. The
    table provides no compartment-specific uncertainty or significance test. Table
    S2 reports Shannon diversity of 9.5320 in nonadherent and 8.7493 in root-adhering
    B. gymnorrhiza soil, and Simpson indices of 0.9973 and 0.9939. Fig. 5 and the
    Results report no significant difference between the two exterior compartments
    across all four hosts for Shannon, Simpson, ACE or Chao1. That test pools multiple
    host and soil settings. The paper gives no host-specific comparison P value for
    these two black-mud groups.
  target_ids:
  - ENVO:00005771
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: dongzhaigang-field-muddy-soil-and-community-diversity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Muddy soil lacks a directly measured field community on its natural substrate
  description: On 3 May 2021 the investigators sampled water-saturated black muddy
    soil around Bruguiera gymnorrhiza at Dongzhaigang, Hainan. Per-sample bacterial
    richness and the reported diversity summaries differed numerically with proximity
    to the roots. The across-host test found no significant difference between the
    two exterior soil compartments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field soil community richness and diversity at Dongzhaigang.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the existing substrate identity, one GOLD attestation and three existing
    graphs.
  - Keep individual samples and group-level summaries distinct.
  - Describe the across-host null at its reported scope.
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
limitations:
- One collection date and one mangrove site. Tree species, growth stage, tidal setting
  and substrate vary in the broader comparison. The B. gymnorrhiza exterior samples
  describe black mud from one field population.
- The field comparison is observational. Soil community markers represent sequence-defined
  groups and diversity indices. No microbial process rates, soil texture manipulation
  or measured root effect were reported.
- The group summaries in Table S2 differ from sample-level counts. Fig. 5 tests aggregate
  compartments across all hosts, without a B. gymnorrhiza-specific pairwise test.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T081505Z-thai-muddy-clay-amendment-and-net-methane
  relationship: follows_up
```
