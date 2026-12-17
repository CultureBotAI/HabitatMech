# Mineral coatings bridge grains in firm C horizons under tropical lowland forest

- Review: 20261217T175348Z-limon-forest-c-horizon-cementation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:51:27.090998Z
- Finished UTC: 2026-12-17T17:53:48.023444Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Older forested beach-ridge profiles had firmer C horizons, more oxalate-extractable aluminium and silicon, and lower soil-water suspension pH than the younger profile. Microscopy of a separate forested fluvial profile showed aluminosilicate coatings linking grains.

## Scope And Provenance

Jongmans et al. dug soil pits H1–H4 under tropical lowland forest on the Atlantic side of Costa Rica. Table 2 explicitly designates all four sampled layers as C horizons. The authors studied one profile at each location during the May 1995 survey.

Selection: The native GOLD node 6022 identifies the substratum horizon under tropical forest and omits a count. The field pits are independent examples. The earlier Tobón experiment tested the wetting response under an imposed infiltration pulse. Molina and colleagues described boundary depths and profile strain in Cuevas forest. Those graphs and the earlier joint C/E-horizon evidence finding are preserved.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 49e00a0cfecde3ecaab68aad37f6817c04fd431f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c1dd680dc7 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml | generated | tropical forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |

## Scientific And Domain Assessments

### Comparison of beach-ridge C horizons and microscopy of a fluvial profile

evidence: supported. Targets: habitatmech:GOLD.c1dd680dc7.

Table 2 describes H1 at 50 cm as loose, single-grain fine sand. At 55–70 cm, H2 and H3 contained massive fine sand with very firm and firm consistence, respectively. Optical observations identified 10–20 µm coatings bridging sand grains in the firm parts of the older Holocene soils. Such coatings were absent from the younger H1 C horizon. Bulk C-horizon soil sampled at 50 cm in H1 and 70 cm in H2 and H3 yielded 1, 11 and 16 g/kg of oxalate-extractable Al and &lt;1, 5 and 7 g/kg of oxalate-extractable Si, respectively (Table 3). The authors calculated allophane contents of &lt;1, 38 and 54 g/kg from selective chemical extraction. Each value describes one profile and depth. In Table 3 the 1:5 soil–water suspension pH was 6.6 in H1 at 50 cm and 5.1 in both H2 and H3 at 70 cm. These were bulk samples from three separate forest soil profiles. Figure 3A–C shows coatings running between adjacent mineral grains on an undisturbed surface from the firm H4 fluvial C horizon (55–70 cm). Its qualitative X-ray spectrum identified Al and Si in the coatings, with an approximate atomic ratio of two to one. The spectrum and image pertain to the coating. The separately reported bulk extract at 70 cm in H4 contained 13 g Al/kg and 7 g Si/kg by oxalate extraction.

## Findings

### F1: The forest C horizon lacks field evidence for mineral-grain bridging and associated soil chemistry

minor / open / confirmed; issue key: limon-forest-c-horizon-cementation.

Older forested beach-ridge profiles had firmer C horizons, more oxalate-extractable aluminium and silicon, and lower soil-water suspension pH than the younger profile. Microscopy of a separate forested fluvial profile showed aluminosilicate coatings linking grains.

## Recommended Actions And Acceptance Checks

### ACT1

Append the field morphology, horizon-specific chemical comparison, and observed mineral bridges at four forested profiles.

- Identify forest vegetation and the genetic C designation directly for each site.
- Read select depths, field consistence and chemical units separately.
- Preserve the Tobón and Cuevas graphs and history, the earlier C/E finding, the profile-level observational design and the difference between measured coatings and inferred genesis.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml; Native GOLD 6022 label, full path and prior causal graphs | supports | The native GOLD node 6022 identifies the substratum horizon under tropical forest and omits a count. The field pits are independent examples. The earlier Tobón experiment tested the wetting response under an imposed infiltration pulse. Molina and colleagues described boundary depths and profile strain in Cuevas forest. Those graphs and the earlier joint C/E-horizon evidence finding are preserved. |
| E2 | DOI:10.2136/sssaj2000.641254x; Jongmans et al., pp. 254–257; field Methods, Tables 1–3 and Fig. 3A–C. | supports | Jongmans et al. dug soil pits H1–H4 under tropical lowland forest on the Atlantic side of Costa Rica. Table 2 explicitly designates all four sampled layers as C horizons. The authors studied one profile at each location during the May 1995 survey. Table 2 describes H1 at 50 cm as loose, single-grain fine sand. At 55–70 cm, H2 and H3 contained massive fine sand with very firm and firm consistence, respectively. Optical observations identified 10–20 µm coatings bridging sand grains in the firm parts of the older Holocene soils. Such coatings were absent from the younger H1 C horizon. Bulk C-horizon soil sampled at 50 cm in H1 and 70 cm in H2 and H3 yielded 1, 11 and 16 g/kg of oxalate-extractable Al and &lt;1, 5 and 7 g/kg of oxalate-extractable Si, respectively (Table 3). The authors calculated allophane contents of &lt;1, 38 and 54 g/kg from selective chemical extraction. Each value describes one profile and depth. In Table 3 the 1:5 soil–water suspension pH was 6.6 in H1 at 50 cm and 5.1 in both H2 and H3 at 70 cm. These were bulk samples from three separate forest soil profiles. Figure 3A–C shows coatings running between adjacent mineral grains on an undisturbed surface from the firm H4 fluvial C horizon (55–70 cm). Its qualitative X-ray spectrum identified Al and Si in the coatings, with an approximate atomic ratio of two to one. The spectrum and image pertain to the coating. The separately reported bulk extract at 70 cm in H4 contained 13 g Al/kg and 7 g Si/kg by oxalate extraction. |
| E3 | reviews/structured/20261216T161255Z-cuevas-polylepis-c-horizon/review.yaml; Cuevas field profiles and preserved historic source scope | supports | The native GOLD node 6022 identifies the substratum horizon under tropical forest and omits a count. The field pits are independent examples. The earlier Tobón experiment tested the wetting response under an imposed infiltration pulse. Molina and colleagues described boundary depths and profile strain in Cuevas forest. Those graphs and the earlier joint C/E-horizon evidence finding are preserved. |
| E4 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml; Source evidence and earlier native observations | supports | The native GOLD node 6022 identifies the substratum horizon under tropical forest and omits a count. The field pits are independent examples. The earlier Tobón experiment tested the wetting response under an imposed infiltration pulse. Molina and colleagues described boundary depths and profile strain in Cuevas forest. Those graphs and the earlier joint C/E-horizon evidence finding are preserved. |

## Limits And Additional Notes

- H1, H2 and H3 formed in fine sandy Holocene beach-ridge deposits. H1 was estimated to be younger than 500 years and H2 and H3 were estimated at 2,000–5,000 years. Their drainage classes and groundwater depths also differ. H4 developed in fluvial sand and supplies a separate observation of mineral-grain coatings.
- The comparison is spatial and observational. Site age, drainage and substrate history were not independently assigned; it does not quantify a temporal rate or isolate the cause of induration. The authors present drying as a hypothesis. No repeated drying series, strength test in force units, profile-level errors or independent replication per site was reported.
- Selective extraction measures operational Al and Si fractions. The tabulated allophane amounts are calculated. Direct TEM identification of allophane spheres and imogolite threads came from H7 and P2 outside the forest sample. The H4 compositional spectrum is qualitative.
- The native GOLD node 6022 identifies the substratum horizon under tropical forest and omits a count. The field pits are independent examples. The earlier Tobón experiment tested the wetting response under an imposed infiltration pulse. Molina and colleagues described boundary depths and profile strain in Cuevas forest. Those graphs and the earlier joint C/E-horizon evidence finding are preserved.
- The Wiley TDM original and its extracted pages remain local. An independently written factual record carries the DOI, units and field limits. No reuse license for the publisher PDF was verified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T175348Z-limon-forest-c-horizon-cementation
kind: record
repository: CultureBotAI/HabitatMech
title: Mineral coatings bridge grains in firm C horizons under tropical lowland forest
started_at: '2026-12-17T17:51:27.090998Z'
finished_at: '2026-12-17T17:53:48.023444Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two independent readers checked the original field design, Tables
    1–3, Figure 3, source material and reported mineralogical methods. The earlier
    owner evidence and native history were compared at the immutable predecessor.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Older forested beach-ridge profiles had firmer C horizons, more oxalate-extractable
  aluminium and silicon, and lower soil-water suspension pH than the younger profile.
  Microscopy of a separate forested fluvial profile showed aluminosilicate coatings
  linking grains.
source:
  git_revision: 49e00a0cfecde3ecaab68aad37f6817c04fd431f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
    sha256: 24bec54164cea1d669448bef7e6e51a8ab06f7aca2ffdfcc17257911e10269b7
    role: target
  - path: reviews/structured/20261211T043621Z-tropical-ec-horizons-applied-identity/review.yaml
    sha256: 703106d00ce4433a13bd97a61cbcfa11fcca2a2dcb7bbf1e4891fb2388aa2c3f
    role: context
  - path: reviews/structured/20261212T022114Z-tropical-ce-horizons-bounded-evidence/review.yaml
    sha256: ac2a4b8a8b2b23b0f43d42f2d91870ba67d4836e24f151c15496656ef250602f
    role: context
  - path: reviews/structured/20261215T103553Z-c-horizon-substratum--d00dc028-post-seven-proposal/review.yaml
    sha256: 0bd039c7b14bc8419cc1f98e320c68a799082fc282dc04c5ea54b404b24938bb
    role: context
  - path: reviews/structured/20261216T161255Z-cuevas-polylepis-c-horizon/review.yaml
    sha256: c0e67704168f1297a7e269028c5673a7ceaffd9744d706f32da960f7c1f41bbc
    role: context
targets:
- target_id: habitatmech:GOLD.c1dd680dc7
  label: tropical forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
scope:
  description: Jongmans et al. dug soil pits H1–H4 under tropical lowland forest on
    the Atlantic side of Costa Rica. Table 2 explicitly designates all four sampled
    layers as C horizons. The authors studied one profile at each location during
    the May 1995 survey.
  selection: The native GOLD node 6022 identifies the substratum horizon under tropical
    forest and omits a count. The field pits are independent examples. The earlier
    Tobón experiment tested the wetting response under an imposed infiltration pulse.
    Molina and colleagues described boundary depths and profile strain in Cuevas forest.
    Those graphs and the earlier joint C/E-horizon evidence finding are preserved.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c1dd680dc7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  locator: Native GOLD 6022 label, full path and prior causal graphs
  summary: The native GOLD node 6022 identifies the substratum horizon under tropical
    forest and omits a count. The field pits are independent examples. The earlier
    Tobón experiment tested the wetting response under an imposed infiltration pulse.
    Molina and colleagues described boundary depths and profile strain in Cuevas forest.
    Those graphs and the earlier joint C/E-horizon evidence finding are preserved.
  snapshot_sha256: 24bec54164cea1d669448bef7e6e51a8ab06f7aca2ffdfcc17257911e10269b7
  accessed_at: '2026-12-17T17:53:48.023444Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.2136/sssaj2000.641254x
  locator: Jongmans et al., pp. 254–257; field Methods, Tables 1–3 and Fig. 3A–C.
  summary: Jongmans et al. dug soil pits H1–H4 under tropical lowland forest on the
    Atlantic side of Costa Rica. Table 2 explicitly designates all four sampled layers
    as C horizons. The authors studied one profile at each location during the May
    1995 survey. Table 2 describes H1 at 50 cm as loose, single-grain fine sand. At
    55–70 cm, H2 and H3 contained massive fine sand with very firm and firm consistence,
    respectively. Optical observations identified 10–20 µm coatings bridging sand
    grains in the firm parts of the older Holocene soils. Such coatings were absent
    from the younger H1 C horizon. Bulk C-horizon soil sampled at 50 cm in H1 and
    70 cm in H2 and H3 yielded 1, 11 and 16 g/kg of oxalate-extractable Al and <1,
    5 and 7 g/kg of oxalate-extractable Si, respectively (Table 3). The authors calculated
    allophane contents of <1, 38 and 54 g/kg from selective chemical extraction. Each
    value describes one profile and depth. In Table 3 the 1:5 soil–water suspension
    pH was 6.6 in H1 at 50 cm and 5.1 in both H2 and H3 at 70 cm. These were bulk
    samples from three separate forest soil profiles. Figure 3A–C shows coatings running
    between adjacent mineral grains on an undisturbed surface from the firm H4 fluvial
    C horizon (55–70 cm). Its qualitative X-ray spectrum identified Al and Si in the
    coatings, with an approximate atomic ratio of two to one. The spectrum and image
    pertain to the coating. The separately reported bulk extract at 70 cm in H4 contained
    13 g Al/kg and 7 g Si/kg by oxalate extraction.
  snapshot_sha256: 5f0bb907fe6d0d1e180ed9f4c58137784c84a2c4edf20b630df52e3cdfabbf6a
  accessed_at: '2026-12-17T17:53:48.023444Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261216T161255Z-cuevas-polylepis-c-horizon/review.yaml
  locator: Cuevas field profiles and preserved historic source scope
  summary: The native GOLD node 6022 identifies the substratum horizon under tropical
    forest and omits a count. The field pits are independent examples. The earlier
    Tobón experiment tested the wetting response under an imposed infiltration pulse.
    Molina and colleagues described boundary depths and profile strain in Cuevas forest.
    Those graphs and the earlier joint C/E-horizon evidence finding are preserved.
  snapshot_sha256: c0e67704168f1297a7e269028c5673a7ceaffd9744d706f32da960f7c1f41bbc
  accessed_at: '2026-12-17T17:53:48.023444Z'
  support: supports
- evidence_id: E4
  kind: database
  reference: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  locator: Source evidence and earlier native observations
  summary: The native GOLD node 6022 identifies the substratum horizon under tropical
    forest and omits a count. The field pits are independent examples. The earlier
    Tobón experiment tested the wetting response under an imposed infiltration pulse.
    Molina and colleagues described boundary depths and profile strain in Cuevas forest.
    Those graphs and the earlier joint C/E-horizon evidence finding are preserved.
  snapshot_sha256: 535a81a35e43230b7815579c6991dc7dd2981e8b3227bedf05da148c3e81d9ce
  accessed_at: '2026-12-17T17:53:48.023444Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-limon-forest-c-horizon/.temp/limon-forest-c-horizon-cementation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-limon-forest-c-horizon/.temp/limon-forest-c-horizon-cementation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-limon-forest-c-horizon/.temp/limon-forest-c-horizon-cementation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Comparison of beach-ridge C horizons and microscopy of a fluvial profile
  outcome: supported
  summary: Table 2 describes H1 at 50 cm as loose, single-grain fine sand. At 55–70
    cm, H2 and H3 contained massive fine sand with very firm and firm consistence,
    respectively. Optical observations identified 10–20 µm coatings bridging sand
    grains in the firm parts of the older Holocene soils. Such coatings were absent
    from the younger H1 C horizon. Bulk C-horizon soil sampled at 50 cm in H1 and
    70 cm in H2 and H3 yielded 1, 11 and 16 g/kg of oxalate-extractable Al and <1,
    5 and 7 g/kg of oxalate-extractable Si, respectively (Table 3). The authors calculated
    allophane contents of <1, 38 and 54 g/kg from selective chemical extraction. Each
    value describes one profile and depth. In Table 3 the 1:5 soil–water suspension
    pH was 6.6 in H1 at 50 cm and 5.1 in both H2 and H3 at 70 cm. These were bulk
    samples from three separate forest soil profiles. Figure 3A–C shows coatings running
    between adjacent mineral grains on an undisturbed surface from the firm H4 fluvial
    C horizon (55–70 cm). Its qualitative X-ray spectrum identified Al and Si in the
    coatings, with an approximate atomic ratio of two to one. The spectrum and image
    pertain to the coating. The separately reported bulk extract at 70 cm in H4 contained
    13 g Al/kg and 7 g Si/kg by oxalate extraction.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: limon-forest-c-horizon-cementation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest C horizon lacks field evidence for mineral-grain bridging and
    associated soil chemistry
  description: Older forested beach-ridge profiles had firmer C horizons, more oxalate-extractable
    aluminium and silicon, and lower soil-water suspension pH than the younger profile.
    Microscopy of a separate forested fluvial profile showed aluminosilicate coatings
    linking grains.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the field morphology, horizon-specific chemical comparison,
    and observed mineral bridges at four forested profiles.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify forest vegetation and the genetic C designation directly for each site.
  - Read select depths, field consistence and chemical units separately.
  - Preserve the Tobón and Cuevas graphs and history, the earlier C/E finding, the
    profile-level observational design and the difference between measured coatings
    and inferred genesis.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
limitations:
- H1, H2 and H3 formed in fine sandy Holocene beach-ridge deposits. H1 was estimated
  to be younger than 500 years and H2 and H3 were estimated at 2,000–5,000 years.
  Their drainage classes and groundwater depths also differ. H4 developed in fluvial
  sand and supplies a separate observation of mineral-grain coatings.
- The comparison is spatial and observational. Site age, drainage and substrate history
  were not independently assigned; it does not quantify a temporal rate or isolate
  the cause of induration. The authors present drying as a hypothesis. No repeated
  drying series, strength test in force units, profile-level errors or independent
  replication per site was reported.
- Selective extraction measures operational Al and Si fractions. The tabulated allophane
  amounts are calculated. Direct TEM identification of allophane spheres and imogolite
  threads came from H7 and P2 outside the forest sample. The H4 compositional spectrum
  is qualitative.
- The native GOLD node 6022 identifies the substratum horizon under tropical forest
  and omits a count. The field pits are independent examples. The earlier Tobón experiment
  tested the wetting response under an imposed infiltration pulse. Molina and colleagues
  described boundary depths and profile strain in Cuevas forest. Those graphs and
  the earlier joint C/E-horizon evidence finding are preserved.
- The Wiley TDM original and its extracted pages remain local. An independently written
  factual record carries the DOI, units and field limits. No reuse license for the
  publisher PDF was verified.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T161255Z-cuevas-polylepis-c-horizon
  relationship: Preserves the Cuevas follow-up, the earlier Tobón infiltration graph
    and prior limits on the joint C/E source evidence.
```
