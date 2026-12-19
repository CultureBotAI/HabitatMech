# Residue incorporation and irrigation in puddled rice soil at Kharagpur

- Review: 20261219T181042Z-kharagpur-field-puddled-soil-residue-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T18:09:08.044733Z
- Finished UTC: 2026-12-19T18:10:42.650165Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Incorporating rice residues increased microbial biomass carbon at tillering, flowering and harvest. The alternate wetting and drying regime showed no significant difference from the corresponding reference at any of those stages.

## Scope And Provenance

At Kharagpur the field team puddled red lateritic sandy loam under 10 cm of standing water before transplanting rice. They measured microbial biomass carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil in three puddled-rice regimes with conventionally tilled wheat in the rotation.

Selection: At Kharagpur the field team puddled red lateritic sandy loam under 10 cm of standing water before transplanting rice. They measured microbial biomass carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil in three puddled-rice regimes with conventionally tilled wheat in the rotation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 16a3923e77aeeadb7178039158b7b5829cf6e657.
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

### How did residue incorporation and alternate wetting and drying affect soil microbial biomass C after field puddling?

evidence: supported. Targets: ENVO:00005771.

At one field site the eight management regimes were assigned in randomized blocks with three 5 × 6 m plots per regime. At each depth and crop stage each plot contributed one composite of three soil positions. Table 5 compares the residue-incorporated and alternate-wetting-and-drying plots separately with the same reference regime. Incorporating rice residues increased microbial biomass carbon at tillering, flowering and harvest. The alternate wetting and drying regime showed no significant difference from the corresponding reference at any of those stages.

## Findings

### F1: Field microbial biomass responses in wet-puddled soil are missing from the current record

minor / open / confirmed; issue key: kharagpur-field-puddled-soil-residue-and-microbial-biomass.

At Kharagpur the field team puddled red lateritic sandy loam under 10 cm of standing water before transplanting rice. They measured microbial biomass carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil in three puddled-rice regimes with conventionally tilled wheat in the rotation. Incorporating rice residues increased microbial biomass carbon at tillering, flowering and harvest. The alternate wetting and drying regime showed no significant difference from the corresponding reference at any of those stages.

## Recommended Actions And Acceptance Checks

### ACT1

Add the matched residue and irrigation comparisons from the explicitly wet-puddled field.

- Retain four prior graphs and their curation history.
- Tie the material to the 10 cm standing water at puddling and the later measurements to 0–15 cm soil from the treated plots.
- Preserve the matched residue response, water-regime null and field replication in Table 5.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/muddy_soil.yaml; Muddy soil definition, original attestations and four prior studies | supports | At Kharagpur the field team puddled red lateritic sandy loam under 10 cm of standing water before transplanting rice. They measured microbial biomass carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil in three puddled-rice regimes with conventionally tilled wheat in the rotation. |
| E2 | PMID:40859140; Methods, Tables 1 and 2, field and sampling design | supports | At Kharagpur the field team puddled red lateritic sandy loam under 10 cm of standing water before transplanting rice. They measured microbial biomass carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil in three puddled-rice regimes with conventionally tilled wheat in the rotation. At one field site the eight management regimes were assigned in randomized blocks with three 5 × 6 m plots per regime. At each depth and crop stage each plot contributed one composite of three soil positions. Table 5 compares the residue-incorporated and alternate-wetting-and-drying plots separately with the same reference regime. |
| E3 | PMID:40859140; Table 5 p. 10, microbial biomass C, three rice-stage columns and treatment letters | supports | Rice topsoil, 0–15 cm, Table 5. With incorporated rice residues, microbial biomass C was 105.6, 121.1 and 106.5 mg C/kg soil at tillering, flowering and harvest. The matched regime without residue incorporation gave 95.3, 115.1 and 95.9 mg C/kg. The stage-specific treatment letters were d versus f, e versus g and c versus e, respectively, indicating a difference at each stage at the 0.05 threshold. Both regimes used puddled transplanted rice and conventional wheat tillage. Rice topsoil, 0–15 cm, Table 5. Under alternate wetting and drying, microbial biomass C was 95.6, 115.4 and 98.3 mg C/kg soil at tillering, flowering and harvest. The corresponding reference gave 95.3, 115.1 and 95.9 mg C/kg. The within-stage groups were f versus f, g versus g and de versus e, with no significant separation at the 0.05 threshold. Both regimes used puddled transplanted rice without residue incorporation and conventionally tilled wheat. The reference was also re-irrigated after surface cracking following its initial ponded phase. |
| E4 | reviews/structured/20261219T025546Z-dongzhaigang-field-muddy-soil-and-community-diversity/review.yaml; Existing Dongzhaigang field mud comparison | supports | Dongzhaigang measured mangrove soil community profiles by sampled compartment. Kharagpur measures microbial biomass C under separately assigned field regimes. |

## Limits And Additional Notes

- The authors identify the flooded soil and 10 cm water depth at puddling. They do not report a mud fraction or soil moisture for each later biomass sample. Sampling was in the field soil, without separation of a rhizosphere fraction.
- All three selected regimes used puddled transplanted rice with conventionally tilled wheat. Table 5 supplies individual regime means. These comparisons do not isolate puddling itself against an unpuddled control or test a residue-by-water interaction.
- Three randomized field plots per regime at one farm. The three positions per composite, the three crop stages and the two sampled depths are distinct from independent treatment replicates. The 288 samples refer to the wider experiment, including wheat.
- Microbial biomass C is a fumigation–extraction estimate. The source did not trace residue carbon into biomass. Table 5 gives ± values without identifying their dispersion convention in its note. Its title mentions harvest while the table columns and Methods specify three field stages.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T181042Z-kharagpur-field-puddled-soil-residue-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Residue incorporation and irrigation in puddled rice soil at Kharagpur
started_at: '2026-12-19T18:09:08.044733Z'
finished_at: '2026-12-19T18:10:42.650165Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher PDF field description and original Table
    5 against a second reading of its values and within-stage statistical groups.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Incorporating rice residues increased microbial biomass carbon at tillering,
  flowering and harvest. The alternate wetting and drying regime showed no significant
  difference from the corresponding reference at any of those stages.
source:
  git_revision: 16a3923e77aeeadb7178039158b7b5829cf6e657
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/muddy_soil.yaml
    sha256: ed00dc1bf4fc154ac69be0f8f698c90479d7b8d0faa18513b6529e53adbf4798
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261219T025546Z-dongzhaigang-field-muddy-soil-and-community-diversity/review.yaml
    sha256: b681b08edb1f6a9936af8eff49ea1622865857de3841cf17499fcd3b448dcc83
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
  description: At Kharagpur the field team puddled red lateritic sandy loam under
    10 cm of standing water before transplanting rice. They measured microbial biomass
    carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil
    in three puddled-rice regimes with conventionally tilled wheat in the rotation.
  selection: At Kharagpur the field team puddled red lateritic sandy loam under 10
    cm of standing water before transplanting rice. They measured microbial biomass
    carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil
    in three puddled-rice regimes with conventionally tilled wheat in the rotation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005771
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/muddy_soil.yaml
  locator: Muddy soil definition, original attestations and four prior studies
  summary: At Kharagpur the field team puddled red lateritic sandy loam under 10 cm
    of standing water before transplanting rice. They measured microbial biomass carbon
    later in soil from the same plots. This comparison concerns 0–15 cm topsoil in
    three puddled-rice regimes with conventionally tilled wheat in the rotation.
  snapshot_sha256: ed00dc1bf4fc154ac69be0f8f698c90479d7b8d0faa18513b6529e53adbf4798
  accessed_at: '2026-12-19T18:10:42.650165Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:40859140
  locator: Methods, Tables 1 and 2, field and sampling design
  summary: At Kharagpur the field team puddled red lateritic sandy loam under 10 cm
    of standing water before transplanting rice. They measured microbial biomass carbon
    later in soil from the same plots. This comparison concerns 0–15 cm topsoil in
    three puddled-rice regimes with conventionally tilled wheat in the rotation. At
    one field site the eight management regimes were assigned in randomized blocks
    with three 5 × 6 m plots per regime. At each depth and crop stage each plot contributed
    one composite of three soil positions. Table 5 compares the residue-incorporated
    and alternate-wetting-and-drying plots separately with the same reference regime.
  snapshot_sha256: d0eb376353e87f08f790100c2ad34bf71673a798a1bf133e34c9c6c48547088f
  accessed_at: '2026-12-19T18:10:42.650165Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:40859140
  locator: Table 5 p. 10, microbial biomass C, three rice-stage columns and treatment
    letters
  summary: Rice topsoil, 0–15 cm, Table 5. With incorporated rice residues, microbial
    biomass C was 105.6, 121.1 and 106.5 mg C/kg soil at tillering, flowering and
    harvest. The matched regime without residue incorporation gave 95.3, 115.1 and
    95.9 mg C/kg. The stage-specific treatment letters were d versus f, e versus g
    and c versus e, respectively, indicating a difference at each stage at the 0.05
    threshold. Both regimes used puddled transplanted rice and conventional wheat
    tillage. Rice topsoil, 0–15 cm, Table 5. Under alternate wetting and drying, microbial
    biomass C was 95.6, 115.4 and 98.3 mg C/kg soil at tillering, flowering and harvest.
    The corresponding reference gave 95.3, 115.1 and 95.9 mg C/kg. The within-stage
    groups were f versus f, g versus g and de versus e, with no significant separation
    at the 0.05 threshold. Both regimes used puddled transplanted rice without residue
    incorporation and conventionally tilled wheat. The reference was also re-irrigated
    after surface cracking following its initial ponded phase.
  snapshot_sha256: 984305875fe90e7b8123bd5c589048d77d725a42530e7ba12c74963cdc3b4237
  accessed_at: '2026-12-19T18:10:42.650165Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261219T025546Z-dongzhaigang-field-muddy-soil-and-community-diversity/review.yaml
  locator: Existing Dongzhaigang field mud comparison
  summary: Dongzhaigang measured mangrove soil community profiles by sampled compartment.
    Kharagpur measures microbial biomass C under separately assigned field regimes.
  snapshot_sha256: b681b08edb1f6a9936af8eff49ea1622865857de3841cf17499fcd3b448dcc83
  accessed_at: '2026-12-19T18:10:42.650165Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/kharagpur-field-puddled-soil-residue-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005771
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/kharagpur-field-puddled-soil-residue-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/kharagpur-field-puddled-soil-residue-and-microbial-biomass/projected.tsv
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
  topic: How did residue incorporation and alternate wetting and drying affect soil
    microbial biomass C after field puddling?
  outcome: supported
  summary: At one field site the eight management regimes were assigned in randomized
    blocks with three 5 × 6 m plots per regime. At each depth and crop stage each
    plot contributed one composite of three soil positions. Table 5 compares the residue-incorporated
    and alternate-wetting-and-drying plots separately with the same reference regime.
    Incorporating rice residues increased microbial biomass carbon at tillering, flowering
    and harvest. The alternate wetting and drying regime showed no significant difference
    from the corresponding reference at any of those stages.
  target_ids:
  - ENVO:00005771
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kharagpur-field-puddled-soil-residue-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field microbial biomass responses in wet-puddled soil are missing from the
    current record
  description: At Kharagpur the field team puddled red lateritic sandy loam under
    10 cm of standing water before transplanting rice. They measured microbial biomass
    carbon later in soil from the same plots. This comparison concerns 0–15 cm topsoil
    in three puddled-rice regimes with conventionally tilled wheat in the rotation.
    Incorporating rice residues increased microbial biomass carbon at tillering, flowering
    and harvest. The alternate wetting and drying regime showed no significant difference
    from the corresponding reference at any of those stages.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the matched residue and irrigation comparisons from the explicitly
    wet-puddled field.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain four prior graphs and their curation history.
  - Tie the material to the 10 cm standing water at puddling and the later measurements
    to 0–15 cm soil from the treated plots.
  - Preserve the matched residue response, water-regime null and field replication
    in Table 5.
  target_ids:
  - ENVO:00005771
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/muddy_soil.yaml
    role: Authoritative study graph
limitations:
- The authors identify the flooded soil and 10 cm water depth at puddling. They do
  not report a mud fraction or soil moisture for each later biomass sample. Sampling
  was in the field soil, without separation of a rhizosphere fraction.
- All three selected regimes used puddled transplanted rice with conventionally tilled
  wheat. Table 5 supplies individual regime means. These comparisons do not isolate
  puddling itself against an unpuddled control or test a residue-by-water interaction.
- Three randomized field plots per regime at one farm. The three positions per composite,
  the three crop stages and the two sampled depths are distinct from independent treatment
  replicates. The 288 samples refer to the wider experiment, including wheat.
- Microbial biomass C is a fumigation–extraction estimate. The source did not trace
  residue carbon into biomass. Table 5 gives ± values without identifying their dispersion
  convention in its note. Its title mentions harvest while the table columns and Methods
  specify three field stages.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T025546Z-dongzhaigang-field-muddy-soil-and-community-diversity
  relationship: follows_up
```
