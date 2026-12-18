# Soil phosphorus, carbon, pH and trace metals after repeated biosolids application in the Rabbit Island pine plantation

- Review: 20261218T193304Z-rabbit-island-plantation-soil-and-processed-biosolids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T19:31:08.608318Z
- Finished UTC: 2026-12-18T19:33:04.983740Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The high biosolids rate increased extractable phosphorus and acid-digestible copper in both sampled layers. Topsoil carbon increased and pH fell. Total nitrogen concentrations did not differ detectably among the treatment rates at either depth.

## Scope And Provenance

Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial is an independently studied example of tree plantation soil. The frozen GOLD attestation describes 159 organism assertions on the tree plantation soil path.

Selection: Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial is an independently studied example of tree plantation soil. The frozen GOLD attestation describes 159 organism assertions on the tree plantation soil path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 91d6de752490ebb71ff63795b8dd80c3e89368c0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ef5c9d42f2 | data/habitats/terrestrial/tree_plantation.yaml | generated | tree plantation soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |

## Scientific And Domain Assessments

### Soil phosphorus, carbon, pH and trace metals after repeated biosolids application in the Rabbit Island pine plantation

evidence: supported. Targets: habitatmech:GOLD.ef5c9d42f2.

Wang, Kimberley and Wilks identify coarse coastal dune sand beneath a planted radiata pine stand at Rabbit Island, New Zealand. They sampled the litter layer separately from the underlying 0–25 and 25–50 cm soil in August 2007. The soil measurements below concern those two layers. Four randomized blocks received no biosolids, or low and high target rates of 300 and 600 kg N/ha per application, on main plots. The same plots received treated municipal biosolids in 1997, 2000, 2003 and 2006. Each main plot contained three tree-density subplots. Soil was composited across those subplots, giving four samples per treatment and depth. The contrast is the whole biosolids amendment. August 2007 Table 2, control, low and high rates. At 0–25 cm, Olsen P was 29.1, 36.7 and 56.3 mg/kg. At 25–50 cm it was 21.5, 21.5 and 32.8 mg/kg. Both depths carried letters a, a, b under the within-depth LSD test at 0.05. These are soil extract concentrations after treatment. The study did not measure a downward phosphorus flux. Table 2 gives 0–25 cm soil pH values of 5.30, 5.18 and 4.93, letters a, ab and b for control, low and high. The 25–50 cm values were 5.80, 5.70 and 5.33. The individual paper and combined proceedings text renderings disagree on the last subsoil letter, a versus b. The authors explicitly describe significant acidification in the topsoil. Table 2 reports total soil C after dry combustion. The 0–25 cm means were 0.55%, 0.74% and 0.89%, letters a, ab and b, in control, low and high plots. At 25–50 cm they were 0.25%, 0.26% and 0.36%, all a. The endpoints are concentrations in sampled soil. No areal carbon stock was derived in this comparison. At 0–25 cm the Table 2 total N concentrations were 0.03%, 0.04% and 0.05%. At 25–50 cm all three printed values were 0.03%. Within each depth control, low and high shared the same LSD letter. Total N in soil is distinct from the target N loading per application. Table 3 gives acid-digested soil concentrations in mg/kg. At 0–25 cm, control, low and high Cu was 3.9, 4.7 and 6.3 (a, ab, b), Pb 3.9, 4.0 and 4.3 (a, ab, b), and Zn 26.0, 26.5 and 30.5 (a, a, b). At 25–50 cm only Cu among these three had distinct control and high letters, 4.3, 4.5 and 4.9 (a, ab, b). Pb was 4.0 in all three arms and Zn 27.3, 27.3 and 29.3, each series sharing a. These assays do not estimate plant uptake or mineral transport.

## Findings

### F1: The tree plantation soil record lacks direct evidence for repeated biosolids addition and soil chemistry

minor / open / confirmed; issue key: rabbit-island-plantation-soil-and-processed-biosolids.

The existing studies test other plantation treatments and physical conditions. At Rabbit Island, randomized amendment rates directly tested the soil chemical response at two depths.

## Recommended Actions And Acceptance Checks

### ACT1

Add the direct field comparison of two sandy plantation soil layers.

- Preserve all four prior graphs and their histories.
- Check randomized main plots separately from pooled stocking subplots.
- Retain both depths, the total soil N null, the subsoil carbon null and the lower pH letter discrepancy.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.ef5c9d42f2; Native GOLD tree plantation soil record and four retained studies. | supports | Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial is an independently studied example of tree plantation soil. The frozen GOLD attestation describes 159 organism assertions on the tree plantation soil path. |
| E2 | https://old.iuss.org/19th%20WCSS/Symposium/pdf/2395.pdf#page=1; Wang, Kimberley and Wilks (2010), pp. 123–126, Methods and Tables 2–3. | supports | The high biosolids rate increased extractable phosphorus and acid-digestible copper in both sampled layers. Topsoil carbon increased and pH fell. Total nitrogen concentrations did not differ detectably among the treatment rates at either depth. One plantation trial used four randomized blocks. Samples from the three tree-density subplots were pooled within each treatment main plot. The August 2007 endpoint followed four applications. Differences between soil depths do not establish a downward transport rate. Differences in treatment letters are interpreted within each depth and analyte. |
| E3 | https://old.iuss.org/19th%20WCSS/Symposium/pdf/2395.pdf; Combined volume rendering of Table 2, 25–50 cm. | supports | Table 2 gives 0–25 cm soil pH values of 5.30, 5.18 and 4.93, letters a, ab and b for control, low and high. The 25–50 cm values were 5.80, 5.70 and 5.33. The individual paper and combined proceedings text renderings disagree on the last subsoil letter, a versus b. The authors explicitly describe significant acidification in the topsoil. |
| E4 | reviews/structured/20261218T061417Z-zhaotuan-plantation-bulk-soil-biomass/review.yaml; Earlier Zhaotuan plantation-soil study review. | supports | Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial is an independently studied example of tree plantation soil. The frozen GOLD attestation describes 159 organism assertions on the tree plantation soil path. |

## Limits And Additional Notes

- One plantation trial used four randomized blocks. Samples from the three tree-density subplots were pooled within each treatment main plot. The August 2007 endpoint followed four applications. Differences between soil depths do not establish a downward transport rate. Differences in treatment letters are interpreted within each depth and analyte.
- The publication was read from the publisher-indexed text rendition; direct PDF transport returned HTTP 403.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T193304Z-rabbit-island-plantation-soil-and-processed-biosolids
kind: record
repository: CultureBotAI/HabitatMech
title: Soil phosphorus, carbon, pH and trace metals after repeated biosolids application
  in the Rabbit Island pine plantation
started_at: '2026-12-18T19:31:08.608318Z'
finished_at: '2026-12-18T19:33:04.983740Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Reviewed the individual proceedings paper, cross-checked the
    two table renderings and asked a second reader to verify the numeric soil contrasts
    and sampling unit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The high biosolids rate increased extractable phosphorus and acid-digestible
  copper in both sampled layers. Topsoil carbon increased and pH fell. Total nitrogen
  concentrations did not differ detectably among the treatment rates at either depth.
source:
  git_revision: 91d6de752490ebb71ff63795b8dd80c3e89368c0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tree_plantation.yaml
    sha256: c1bffc0822b5397c21ad6711c69b495168799bf0bca0371ad69abaf1a70cf9bd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T061417Z-zhaotuan-plantation-bulk-soil-biomass/review.yaml
    sha256: 07280c308261f0557840e25f5dbbb12f2acd8a5d8d6f748ecbde8e11565550bd
    role: context
targets:
- target_id: habitatmech:GOLD.ef5c9d42f2
  label: tree plantation soil
  path: data/habitats/terrestrial/tree_plantation.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
scope:
  description: Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata
    plantation growing on coarse coastal dune sand near Nelson, New Zealand. Their
    field trial is an independently studied example of tree plantation soil. The frozen
    GOLD attestation describes 159 organism assertions on the tree plantation soil
    path.
  selection: Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation
    growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial
    is an independently studied example of tree plantation soil. The frozen GOLD attestation
    describes 159 organism assertions on the tree plantation soil path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ef5c9d42f2
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.ef5c9d42f2
  locator: Native GOLD tree plantation soil record and four retained studies.
  summary: Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation
    growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial
    is an independently studied example of tree plantation soil. The frozen GOLD attestation
    describes 159 organism assertions on the tree plantation soil path.
  snapshot_sha256: c1bffc0822b5397c21ad6711c69b495168799bf0bca0371ad69abaf1a70cf9bd
  accessed_at: '2026-12-18T19:33:04.983740Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://old.iuss.org/19th%20WCSS/Symposium/pdf/2395.pdf#page=1
  locator: Wang, Kimberley and Wilks (2010), pp. 123–126, Methods and Tables 2–3.
  summary: The high biosolids rate increased extractable phosphorus and acid-digestible
    copper in both sampled layers. Topsoil carbon increased and pH fell. Total nitrogen
    concentrations did not differ detectably among the treatment rates at either depth.
    One plantation trial used four randomized blocks. Samples from the three tree-density
    subplots were pooled within each treatment main plot. The August 2007 endpoint
    followed four applications. Differences between soil depths do not establish a
    downward transport rate. Differences in treatment letters are interpreted within
    each depth and analyte.
  snapshot_sha256: 00d7485ca7cfc0efb82f71cedf37de431d06df845f369e51636d4df6e15ca32c
  accessed_at: '2026-12-18T19:33:04.983740Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://old.iuss.org/19th%20WCSS/Symposium/pdf/2395.pdf
  locator: Combined volume rendering of Table 2, 25–50 cm.
  summary: Table 2 gives 0–25 cm soil pH values of 5.30, 5.18 and 4.93, letters a,
    ab and b for control, low and high. The 25–50 cm values were 5.80, 5.70 and 5.33.
    The individual paper and combined proceedings text renderings disagree on the
    last subsoil letter, a versus b. The authors explicitly describe significant acidification
    in the topsoil.
  snapshot_sha256: d3c75c847a5b0b2e339a72309fd189e799a4dcf54e5e8e3827e409b12901234a
  accessed_at: '2026-12-18T19:33:04.983740Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261218T061417Z-zhaotuan-plantation-bulk-soil-biomass/review.yaml
  locator: Earlier Zhaotuan plantation-soil study review.
  summary: Wang, Kimberley and Wilks sampled soil from a managed Pinus radiata plantation
    growing on coarse coastal dune sand near Nelson, New Zealand. Their field trial
    is an independently studied example of tree plantation soil. The frozen GOLD attestation
    describes 159 organism assertions on the tree plantation soil path.
  snapshot_sha256: 07280c308261f0557840e25f5dbbb12f2acd8a5d8d6f748ecbde8e11565550bd
  accessed_at: '2026-12-18T19:33:04.983740Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tree_plantation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/rabbit-island-plantation-soil-and-processed-biosolids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/rabbit-island-plantation-soil-and-processed-biosolids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/rabbit-island-plantation-soil-and-processed-biosolids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil phosphorus, carbon, pH and trace metals after repeated biosolids application
    in the Rabbit Island pine plantation
  outcome: supported
  summary: Wang, Kimberley and Wilks identify coarse coastal dune sand beneath a planted
    radiata pine stand at Rabbit Island, New Zealand. They sampled the litter layer
    separately from the underlying 0–25 and 25–50 cm soil in August 2007. The soil
    measurements below concern those two layers. Four randomized blocks received no
    biosolids, or low and high target rates of 300 and 600 kg N/ha per application,
    on main plots. The same plots received treated municipal biosolids in 1997, 2000,
    2003 and 2006. Each main plot contained three tree-density subplots. Soil was
    composited across those subplots, giving four samples per treatment and depth.
    The contrast is the whole biosolids amendment. August 2007 Table 2, control, low
    and high rates. At 0–25 cm, Olsen P was 29.1, 36.7 and 56.3 mg/kg. At 25–50 cm
    it was 21.5, 21.5 and 32.8 mg/kg. Both depths carried letters a, a, b under the
    within-depth LSD test at 0.05. These are soil extract concentrations after treatment.
    The study did not measure a downward phosphorus flux. Table 2 gives 0–25 cm soil
    pH values of 5.30, 5.18 and 4.93, letters a, ab and b for control, low and high.
    The 25–50 cm values were 5.80, 5.70 and 5.33. The individual paper and combined
    proceedings text renderings disagree on the last subsoil letter, a versus b. The
    authors explicitly describe significant acidification in the topsoil. Table 2
    reports total soil C after dry combustion. The 0–25 cm means were 0.55%, 0.74%
    and 0.89%, letters a, ab and b, in control, low and high plots. At 25–50 cm they
    were 0.25%, 0.26% and 0.36%, all a. The endpoints are concentrations in sampled
    soil. No areal carbon stock was derived in this comparison. At 0–25 cm the Table
    2 total N concentrations were 0.03%, 0.04% and 0.05%. At 25–50 cm all three printed
    values were 0.03%. Within each depth control, low and high shared the same LSD
    letter. Total N in soil is distinct from the target N loading per application.
    Table 3 gives acid-digested soil concentrations in mg/kg. At 0–25 cm, control,
    low and high Cu was 3.9, 4.7 and 6.3 (a, ab, b), Pb 3.9, 4.0 and 4.3 (a, ab, b),
    and Zn 26.0, 26.5 and 30.5 (a, a, b). At 25–50 cm only Cu among these three had
    distinct control and high letters, 4.3, 4.5 and 4.9 (a, ab, b). Pb was 4.0 in
    all three arms and Zn 27.3, 27.3 and 29.3, each series sharing a. These assays
    do not estimate plant uptake or mineral transport.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: rabbit-island-plantation-soil-and-processed-biosolids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tree plantation soil record lacks direct evidence for repeated biosolids
    addition and soil chemistry
  description: The existing studies test other plantation treatments and physical
    conditions. At Rabbit Island, randomized amendment rates directly tested the soil
    chemical response at two depths.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the direct field comparison of two sandy plantation soil layers.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all four prior graphs and their histories.
  - Check randomized main plots separately from pooled stocking subplots.
  - Retain both depths, the total soil N null, the subsoil carbon null and the lower
    pH letter discrepancy.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
limitations:
- One plantation trial used four randomized blocks. Samples from the three tree-density
  subplots were pooled within each treatment main plot. The August 2007 endpoint followed
  four applications. Differences between soil depths do not establish a downward transport
  rate. Differences in treatment letters are interpreted within each depth and analyte.
- The publication was read from the publisher-indexed text rendition; direct PDF transport
  returned HTTP 403.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T061417Z-zhaotuan-plantation-bulk-soil-biomass
  relationship: The Zhaotuan gap study addresses plantation canopy disturbance. The
    Rabbit Island amendment trial supplies an independent intervention.
```
