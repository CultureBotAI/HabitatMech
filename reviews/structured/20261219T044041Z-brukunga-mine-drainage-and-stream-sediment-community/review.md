# Review a microbial community field endpoint in sediments exposed to Brukunga mine drainage

- Review: 20261219T044041Z-brukunga-mine-drainage-and-stream-sediment-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:39:10.346978Z
- Finished UTC: 2026-12-19T04:40:41.775948Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A spring survey measured microbial lipids and sediment chemistry at eight sites in the Dawesley–Bremer stream system. The drainage reach had lower lipid concentrations than the upstream and tributary reference stations and the two lower stations. The lipid minimum lay 2.5 km downstream of the mine.

## Scope And Provenance

A spring survey measured microbial lipids and sediment chemistry at eight sites in the Dawesley–Bremer stream system. The drainage reach had lower lipid concentrations than the upstream and tributary reference stations and the two lower stations. The lipid minimum lay 2.5 km downstream of the mine.

Selection: GOLD leaf 4221 places six organism assertions under terrestrial soil and mine drainage. The curated material definition includes streambed deposits in direct contact with drainage. Ben-David and colleagues sampled the surface sediment below the Brukunga pyrite mine in one spring survey. These study samples are independent of the six source assertions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d7aa4b3a4fee37ff9acdd1f460d41d25bfbcaba3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.acc3f2cd61 | data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml | generated | mine drainage-associated environmental material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.acc3f2cd61 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.acc3f2cd61 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.acc3f2cd61 | The native validation passed. |

## Scientific And Domain Assessments

### Field sediment microbial lipids and associated chemistry in a mine drainage reach

evidence: supported. Targets: habitatmech:GOLD.acc3f2cd61.

Ben-David et al., Table 2 and Results, Microbial Biomass. Total phospholipid fatty acid (PLFA) concentrations were 23.8 and 20.7 nmol/g dry sediment at the tributary and upstream reference stations. Across the four middle-creek stations in downstream order they were 8.0, 8.5, 3.8 and 5.0. The two lower stations had 16.4 and 12.3 nmol/g. The simple mean across the four middle stations was 6.325 versus 22.25 nmol/g at the two reference stations, approximately 72% lower. The closest two middle stations were about 64% and 62% below that reference mean. The lipid concentration indexes microbial biomass. Cell abundances in the same table were calculated from lipids. Ben-David et al., Statistical Analysis and Results, Characterization Using PLFA, pp. 310–311. Bray–Curtis comparisons of the sediment lipid profiles gave average dissimilarities of 26.5% between reference and middle stations, 14.8% between reference and lower stations, and 25.0% between middle and lower stations. The authors measured composition in a single connected stream system. Water acidity, nutrients, salinity, grain size and sediment metals varied among sites. These site comparisons support an association with the combined field conditions.

## Findings

### F1: The mine drainage material lacks an observation of community structure in field sediment

minor / open / confirmed; issue key: brukunga-mine-drainage-and-stream-sediment-community.

The existing pH and mineral graphs describe other systems. The Dawesley–Bremer survey supplies field sediment lipid and chemical measurements at reference and affected stations.

## Recommended Actions And Acceptance Checks

### ACT1

Append the four field observations on sediment identity, dry-mass lipid concentrations, surface-area normalization and community lipid dissimilarity.

- Bind field water contact, source leaf and site locations.
- Reproduce Table 2 in site order on both original denominators and the cross-station calculation.
- Distinguish directly measured lipids, site-level associations, inferred biomass and separately reported field repeatability.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.acc3f2cd61; Definition, GOLD source 4221 and the two existing material studies. | supports | The record describes environmental material in contact with drainage from a mine. The prior laboratory pH and wetland ochre studies supply distinct examples of that material. |
| E2 | PMID:15692850; Table 2, total PLFA, nmol/g dry weight and nmol/m² sediment particle surface. Numeric rows read from the author-posted original. | supports | Ben-David et al., Table 2 and Results, Microbial Biomass. Total phospholipid fatty acid (PLFA) concentrations were 23.8 and 20.7 nmol/g dry sediment at the tributary and upstream reference stations. Across the four middle-creek stations in downstream order they were 8.0, 8.5, 3.8 and 5.0. The two lower stations had 16.4 and 12.3 nmol/g. The simple mean across the four middle stations was 6.325 versus 22.25 nmol/g at the two reference stations, approximately 72% lower. The closest two middle stations were about 64% and 62% below that reference mean. The lipid concentration indexes microbial biomass. Cell abundances in the same table were calculated from lipids. Ben-David et al., Table 2 and Discussion. Normalization by sediment specific surface area gave 14.5, 8.7, 5.4 and 7.8 nmol PLFA per m² of sediment surface at the four middle stations. The tributary and upstream values were 43.3 and 39.8, and the lower stations had 19.1 and 19.5 nmol/m². The minimum was at Dawes Bridge, 2.5 km below the mine. These are the same sediment lipid observations on a second denominator. The denominator is the surface area of the sediment particles. |
| E3 | PMID:15692850; Table 1, zinc. Results on lipid profiles, p. 311. Measurements checked against Methods, sample collection, and Fig. 1. | supports | Ben-David et al., Methods, Sample Collection, Fig. 1 and Table 1. Eight stations were sampled on one spring day in the Adelaide Hills. Middle Dawesley Creek received drainage from the Brukunga waste rock and tailings. Its surface sediments opposite the mine, at the gauging station and at Dawes Bridge and Balyarta Ford formed the four affected stations. At the upstream Peggy Buxton Road station and the latter three middle stations, total extractable sediment zinc was 62.3, 193, 1,110 and 1,240 mg/kg, respectively. The authors report five field replicates for a reproducibility check at representative sites. The station table gives no separate sample count for each sediment value. Ben-David et al., Statistical Analysis and Results, Characterization Using PLFA, pp. 310–311. Bray–Curtis comparisons of the sediment lipid profiles gave average dissimilarities of 26.5% between reference and middle stations, 14.8% between reference and lower stations, and 25.0% between middle and lower stations. The authors measured composition in a single connected stream system. Water acidity, nutrients, salinity, grain size and sediment metals varied among sites. These site comparisons support an association with the combined field conditions. |
| E4 | PMID:15692850; Published abstract, Europe PMC record 15692850. Group summary and the two endpoints of the within-reach comparison. | supports | The published abstract compares the middle reach to upstream and reference sites and describes a further decline at the more distant middle stations. |

## Limits And Additional Notes

- The eight stations were observed in one stream network on one day. The two reference locations were affected by nutrient inputs. Salinity, tributary inflows, suspended pollutants and the sediment matrix also varied.
- Five field replicates were reported for the repeatability analysis at representative stations. Table 2 gives one value per location and supplies neither a complete station-by-station sample-size allocation nor confidence intervals for those values.
- Lipid mass is the measured community marker. Values per square metre divide by sediment particle surface area, and cell equivalents are calculated. The approximate 72% difference compares unweighted group means from Table 2.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T044041Z-brukunga-mine-drainage-and-stream-sediment-community
kind: record
repository: CultureBotAI/HabitatMech
title: Review a microbial community field endpoint in sediments exposed to Brukunga
  mine drainage
started_at: '2026-12-19T04:39:10.346978Z'
finished_at: '2026-12-19T04:40:41.775948Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the published field study tables and methods against
    the original abstract, independently calculated station reductions and cross-checked
    the units with a separate reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A spring survey measured microbial lipids and sediment chemistry at eight
  sites in the Dawesley–Bremer stream system. The drainage reach had lower lipid concentrations
  than the upstream and tributary reference stations and the two lower stations. The
  lipid minimum lay 2.5 km downstream of the mine.
source:
  git_revision: d7aa4b3a4fee37ff9acdd1f460d41d25bfbcaba3
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
    sha256: d09d2ef24dd0c121b1df589810ccd6ebd0a37e3b7a5228657f950b95fa9f317e
    role: target
  - path: reviews/structured/20261217T083306Z-mine-drainage-wetland-ochre/review.yaml
    sha256: a360df58ec7aad3129fd4cb337644803b822cdfce7a3925a40335ea493817bd5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.acc3f2cd61
  label: mine drainage-associated environmental material
  path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Authoritative study graph
scope:
  description: A spring survey measured microbial lipids and sediment chemistry at
    eight sites in the Dawesley–Bremer stream system. The drainage reach had lower
    lipid concentrations than the upstream and tributary reference stations and the
    two lower stations. The lipid minimum lay 2.5 km downstream of the mine.
  selection: GOLD leaf 4221 places six organism assertions under terrestrial soil
    and mine drainage. The curated material definition includes streambed deposits
    in direct contact with drainage. Ben-David and colleagues sampled the surface
    sediment below the Brukunga pyrite mine in one spring survey. These study samples
    are independent of the six source assertions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.acc3f2cd61
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.acc3f2cd61
  locator: Definition, GOLD source 4221 and the two existing material studies.
  summary: The record describes environmental material in contact with drainage from
    a mine. The prior laboratory pH and wetland ochre studies supply distinct examples
    of that material.
  snapshot_sha256: d09d2ef24dd0c121b1df589810ccd6ebd0a37e3b7a5228657f950b95fa9f317e
  accessed_at: '2026-12-19T04:40:41.775948Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:15692850
  locator: Table 2, total PLFA, nmol/g dry weight and nmol/m² sediment particle surface.
    Numeric rows read from the author-posted original.
  summary: Ben-David et al., Table 2 and Results, Microbial Biomass. Total phospholipid
    fatty acid (PLFA) concentrations were 23.8 and 20.7 nmol/g dry sediment at the
    tributary and upstream reference stations. Across the four middle-creek stations
    in downstream order they were 8.0, 8.5, 3.8 and 5.0. The two lower stations had
    16.4 and 12.3 nmol/g. The simple mean across the four middle stations was 6.325
    versus 22.25 nmol/g at the two reference stations, approximately 72% lower. The
    closest two middle stations were about 64% and 62% below that reference mean.
    The lipid concentration indexes microbial biomass. Cell abundances in the same
    table were calculated from lipids. Ben-David et al., Table 2 and Discussion. Normalization
    by sediment specific surface area gave 14.5, 8.7, 5.4 and 7.8 nmol PLFA per m²
    of sediment surface at the four middle stations. The tributary and upstream values
    were 43.3 and 39.8, and the lower stations had 19.1 and 19.5 nmol/m². The minimum
    was at Dawes Bridge, 2.5 km below the mine. These are the same sediment lipid
    observations on a second denominator. The denominator is the surface area of the
    sediment particles.
  snapshot_sha256: b9f43da489b3d4da1f92b7c42525364721087453bf52a348aac97af304bde496
  accessed_at: '2026-12-19T04:40:41.775948Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:15692850
  locator: Table 1, zinc. Results on lipid profiles, p. 311. Measurements checked
    against Methods, sample collection, and Fig. 1.
  summary: Ben-David et al., Methods, Sample Collection, Fig. 1 and Table 1. Eight
    stations were sampled on one spring day in the Adelaide Hills. Middle Dawesley
    Creek received drainage from the Brukunga waste rock and tailings. Its surface
    sediments opposite the mine, at the gauging station and at Dawes Bridge and Balyarta
    Ford formed the four affected stations. At the upstream Peggy Buxton Road station
    and the latter three middle stations, total extractable sediment zinc was 62.3,
    193, 1,110 and 1,240 mg/kg, respectively. The authors report five field replicates
    for a reproducibility check at representative sites. The station table gives no
    separate sample count for each sediment value. Ben-David et al., Statistical Analysis
    and Results, Characterization Using PLFA, pp. 310–311. Bray–Curtis comparisons
    of the sediment lipid profiles gave average dissimilarities of 26.5% between reference
    and middle stations, 14.8% between reference and lower stations, and 25.0% between
    middle and lower stations. The authors measured composition in a single connected
    stream system. Water acidity, nutrients, salinity, grain size and sediment metals
    varied among sites. These site comparisons support an association with the combined
    field conditions.
  snapshot_sha256: 39247f4674382b4fba2c22745329993ff34391d8fefb0fe9cdb93c6ad5a4c6da
  accessed_at: '2026-12-19T04:40:41.775948Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:15692850
  locator: Published abstract, Europe PMC record 15692850. Group summary and the two
    endpoints of the within-reach comparison.
  summary: The published abstract compares the middle reach to upstream and reference
    sites and describes a further decline at the more distant middle stations.
  snapshot_sha256: d44158aad558ae5ee8875592e64a4016301dc3fc10f3ed9b688a353a727b2989
  accessed_at: '2026-12-19T04:40:41.775948Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/brukunga-mine-drainage-and-stream-sediment-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/brukunga-mine-drainage-and-stream-sediment-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/brukunga-mine-drainage-and-stream-sediment-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field sediment microbial lipids and associated chemistry in a mine drainage
    reach
  outcome: supported
  summary: Ben-David et al., Table 2 and Results, Microbial Biomass. Total phospholipid
    fatty acid (PLFA) concentrations were 23.8 and 20.7 nmol/g dry sediment at the
    tributary and upstream reference stations. Across the four middle-creek stations
    in downstream order they were 8.0, 8.5, 3.8 and 5.0. The two lower stations had
    16.4 and 12.3 nmol/g. The simple mean across the four middle stations was 6.325
    versus 22.25 nmol/g at the two reference stations, approximately 72% lower. The
    closest two middle stations were about 64% and 62% below that reference mean.
    The lipid concentration indexes microbial biomass. Cell abundances in the same
    table were calculated from lipids. Ben-David et al., Statistical Analysis and
    Results, Characterization Using PLFA, pp. 310–311. Bray–Curtis comparisons of
    the sediment lipid profiles gave average dissimilarities of 26.5% between reference
    and middle stations, 14.8% between reference and lower stations, and 25.0% between
    middle and lower stations. The authors measured composition in a single connected
    stream system. Water acidity, nutrients, salinity, grain size and sediment metals
    varied among sites. These site comparisons support an association with the combined
    field conditions.
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: brukunga-mine-drainage-and-stream-sediment-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mine drainage material lacks an observation of community structure in
    field sediment
  description: The existing pH and mineral graphs describe other systems. The Dawesley–Bremer
    survey supplies field sediment lipid and chemical measurements at reference and
    affected stations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the four field observations on sediment identity, dry-mass lipid
    concentrations, surface-area normalization and community lipid dissimilarity.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind field water contact, source leaf and site locations.
  - Reproduce Table 2 in site order on both original denominators and the cross-station
    calculation.
  - Distinguish directly measured lipids, site-level associations, inferred biomass
    and separately reported field repeatability.
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Authoritative study graph
limitations:
- The eight stations were observed in one stream network on one day. The two reference
  locations were affected by nutrient inputs. Salinity, tributary inflows, suspended
  pollutants and the sediment matrix also varied.
- Five field replicates were reported for the repeatability analysis at representative
  stations. Table 2 gives one value per location and supplies neither a complete station-by-station
  sample-size allocation nor confidence intervals for those values.
- Lipid mass is the measured community marker. Values per square metre divide by sediment
  particle surface area, and cell equivalents are calculated. The approximate 72%
  difference compares unweighted group means from Table 2.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T083306Z-mine-drainage-wetland-ochre
  relationship: The earlier study examined iron minerals in field ochre. The Brukunga
    study measures resident community lipids in field sediment.
```
