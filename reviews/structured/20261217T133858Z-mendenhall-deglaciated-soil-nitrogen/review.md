# Review biological nitrogen and enzyme measurements across recently deglaciated soils in Alaska

- Review: 20261217T133858Z-mendenhall-deglaciated-soil-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:35:39.697934Z
- Finished UTC: 2026-12-17T13:38:58.599138Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At one Alaska glacier forefield, soils exposed for eight years had greater urease activity and a higher nitrogen fixation estimate from acetylene reduction than soils exposed for about a month. The endpoint samples showed no significant difference in N-acetylglucosaminidase activity or in the assayed bacterial community profiles.

## Scope And Provenance

Evaluate whole-soil activity and the community comparison in plant-free exposed soil across four field transects.

Selection: GOLD node 8390 places deglaciated soil under the glacier branch of terrestrial soil. Sattin and colleagues sampled bare soils exposed by the retreat of Mendenhall Glacier near Juneau, Alaska. The youngest sampling area was about 1 m from the terminus and the oldest about 220 m away.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 11981b5f58677346031a4ea6651c42cc20009ee8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8fb6349ffa | data/habitats/terrestrial/deglaciated_soil.yaml | generated | deglaciated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8fb6349ffa | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8fb6349ffa | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8fb6349ffa | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogenase and extracellular enzyme activity across plant-free Mendenhall Glacier forefield soils

evidence: supported. Targets: habitatmech:GOLD.8fb6349ffa.

In early June 2006 the investigators sampled one transect per exposure age of approximately one month (called year 0), one year, four years and eight years. For soil chemistry and enzyme activity, they selected five plant-free positions roughly 1–2 m apart on each transect and sampled the top 10 cm. They used ten additional soil cores per transect for the field nitrogenase assay. These four places were surveyed during one visit; the individual cores do not replicate a glacier or follow one soil through time. Table 1 gives mean potential urease activities of 0.00 ± 0.000 and 87.96 ± 39.38 µmol product g⁻¹ soil h⁻¹ in the year-0 and year-8 soils, respectively (means ± SE, different letters, P &lt; 0.05). These are bulk soil enzyme activities measured after collection. The one- and four-year values were 23.69 and 4.24, each sharing a letter with both endpoint groups. The same Table 1 gives potential β-1,4-N-acetylglucosaminidase activity of 0.07 ± 0.034 and 0.40 ± 0.200 nmol product g⁻¹ soil h⁻¹ at year 0 and year 8. Those two groups share a statistical letter. The eight-year soil differed from the one- and four-year groups. This endpoint uses nmol product; the urease column uses µmol. The field cores produced ethylene in an acetylene-reduction assay. The authors converted that response to estimated nitrogen fixation using a 3:1 ratio. Figure 2 gives approximately 0.5 versus 5.3 ng N cm⁻² h⁻¹ in the nominal year-0 and year-8 soils, with different letters at P &lt; 0.05 and SE bars. The four exposure groups supplied ten cores each. This is an assay-based estimate per area and time; there was no direct measurement of nitrogen addition to the whole forefield. At the two endpoint transects, the investigators compared two bacterial community libraries per age, each pooling soil from two locations. Neither phylogenetic distance test detected a difference among libraries after correction for multiple comparisons. The limited sampling did not capture all species-level diversity, and the assays did not identify which organisms supplied the measured activities. Exposure time is confounded with location on one heterogeneous glacier forefield. Plant-free patches were selected despite increasing vegetation near the older transects. The apparent increase in aggregate activity does not identify a causal nutrient limitation, an active taxon or the trajectory of repeated measurements on the same patch.

## Findings

### F1: Deglaciated soil lacks the plant-free Mendenhall field comparison for soil nitrogenase activity and extracellular enzyme responses

minor / open / confirmed; issue key: mendenhall-deglaciated-soil-nitrogen.

At one Alaska glacier forefield, soils exposed for eight years had greater urease activity and a higher nitrogen fixation estimate from acetylene reduction than soils exposed for about a month. The endpoint samples showed no significant difference in N-acetylglucosaminidase activity or in the assayed bacterial community profiles.

## Recommended Actions And Acceptance Checks

### ACT1

Add the independently sampled Mendenhall forefield age gradient, its field-assay estimated nitrogen fixation, soil enzyme activities and the community comparison.

- Preserve the amino acid tracer and Austre Brøggerbreen studies.
- Distinguish the estimated fixation rate from measured ethylene, and enzyme assay units from one another.
- Keep separate core counts and the nonsignificant endpoint tests explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.8fb6349ffa; Native deglaciated soil and frozen GOLD source node 8390. | supports | GOLD node 8390 places deglaciated soil under the glacier branch of terrestrial soil. Sattin and colleagues sampled bare soils exposed by the retreat of Mendenhall Glacier near Juneau, Alaska. The youngest sampling area was about 1 m from the terminus and the oldest about 220 m away. |
| E2 | https://doi.org/10.1007/s12275-009-0194-7; Methods, sampling scheme and field core assay, pp. 674–675. | supports | In early June 2006 the investigators sampled one transect per exposure age of approximately one month (called year 0), one year, four years and eight years. For soil chemistry and enzyme activity, they selected five plant-free positions roughly 1–2 m apart on each transect and sampled the top 10 cm. They used ten additional soil cores per transect for the field nitrogenase assay. These four places were surveyed during one visit; the individual cores do not replicate a glacier or follow one soil through time. |
| E3 | https://doi.org/10.1007/s12275-009-0194-7; Original Table 1, Figure 2 and Results pp. 676–677. | supports | Table 1 gives mean potential urease activities of 0.00 ± 0.000 and 87.96 ± 39.38 µmol product g⁻¹ soil h⁻¹ in the year-0 and year-8 soils, respectively (means ± SE, different letters, P &lt; 0.05). These are bulk soil enzyme activities measured after collection. The one- and four-year values were 23.69 and 4.24, each sharing a letter with both endpoint groups. The same Table 1 gives potential β-1,4-N-acetylglucosaminidase activity of 0.07 ± 0.034 and 0.40 ± 0.200 nmol product g⁻¹ soil h⁻¹ at year 0 and year 8. Those two groups share a statistical letter. The eight-year soil differed from the one- and four-year groups. This endpoint uses nmol product; the urease column uses µmol. The field cores produced ethylene in an acetylene-reduction assay. The authors converted that response to estimated nitrogen fixation using a 3:1 ratio. Figure 2 gives approximately 0.5 versus 5.3 ng N cm⁻² h⁻¹ in the nominal year-0 and year-8 soils, with different letters at P &lt; 0.05 and SE bars. The four exposure groups supplied ten cores each. This is an assay-based estimate per area and time; there was no direct measurement of nitrogen addition to the whole forefield. At the two endpoint transects, the investigators compared two bacterial community libraries per age, each pooling soil from two locations. Neither phylogenetic distance test detected a difference among libraries after correction for multiple comparisons. The limited sampling did not capture all species-level diversity, and the assays did not identify which organisms supplied the measured activities. |
| E4 | 20261215T235049Z-austre-broggerbreen-deglaciated-soil; Earlier monitored deglaciated soils in Svalbard. | supports | Earlier studies on this owner address amino acid carbon assimilation in a pioneer soil and four years of open-top chamber observations at Austre Brøggerbreen in Svalbard. The Mendenhall transects provide independent ages and soil activity measurements. |

## Limits And Additional Notes

- Exposure time is confounded with location on one heterogeneous glacier forefield. Plant-free patches were selected despite increasing vegetation near the older transects. The apparent increase in aggregate activity does not identify a causal nutrient limitation, an active taxon or the trajectory of repeated measurements on the same patch.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T133858Z-mendenhall-deglaciated-soil-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Review biological nitrogen and enzyme measurements across recently deglaciated
  soils in Alaska
started_at: '2026-12-17T13:35:39.697934Z'
finished_at: '2026-12-17T13:38:58.599138Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I inspected the publisher Table 1 and Figure 2, field and assay
    Methods, community comparison and sampling limitations. An independent reader
    examined the table units, statistics and sampling geometry.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At one Alaska glacier forefield, soils exposed for eight years had greater
  urease activity and a higher nitrogen fixation estimate from acetylene reduction
  than soils exposed for about a month. The endpoint samples showed no significant
  difference in N-acetylglucosaminidase activity or in the assayed bacterial community
  profiles.
source:
  git_revision: 11981b5f58677346031a4ea6651c42cc20009ee8
  state: git_commit
  inputs:
  - path: curation/causal_graphs/deglaciated_soil.yaml
    sha256: b2b6bc5ec882eeaca6cc3afc18c8049edaf3c21064eac363ce8783701189dd65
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
  - path: data/habitats/terrestrial/deglaciated_soil.yaml
    sha256: e468a26110585e74ab7969582ba3c6bde436a90dd4d1119e12fb2b83e41385a4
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
  - path: reviews/structured/20261215T235049Z-austre-broggerbreen-deglaciated-soil/review.yaml
    sha256: f26a4bcdf5a49a2f065b60fef143e3306c1d3b177c76cfe075a8cfaecfd15621
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.8fb6349ffa
  label: deglaciated soil
  path: data/habitats/terrestrial/deglaciated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deglaciated_soil.yaml
    role: Authoritative study graph
scope:
  description: Evaluate whole-soil activity and the community comparison in plant-free
    exposed soil across four field transects.
  selection: GOLD node 8390 places deglaciated soil under the glacier branch of terrestrial
    soil. Sattin and colleagues sampled bare soils exposed by the retreat of Mendenhall
    Glacier near Juneau, Alaska. The youngest sampling area was about 1 m from the
    terminus and the oldest about 220 m away.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8fb6349ffa
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.8fb6349ffa
  locator: Native deglaciated soil and frozen GOLD source node 8390.
  summary: GOLD node 8390 places deglaciated soil under the glacier branch of terrestrial
    soil. Sattin and colleagues sampled bare soils exposed by the retreat of Mendenhall
    Glacier near Juneau, Alaska. The youngest sampling area was about 1 m from the
    terminus and the oldest about 220 m away.
  snapshot_sha256: e468a26110585e74ab7969582ba3c6bde436a90dd4d1119e12fb2b83e41385a4
  accessed_at: '2026-12-17T13:38:58.599138Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s12275-009-0194-7
  locator: Methods, sampling scheme and field core assay, pp. 674–675.
  summary: In early June 2006 the investigators sampled one transect per exposure
    age of approximately one month (called year 0), one year, four years and eight
    years. For soil chemistry and enzyme activity, they selected five plant-free positions
    roughly 1–2 m apart on each transect and sampled the top 10 cm. They used ten
    additional soil cores per transect for the field nitrogenase assay. These four
    places were surveyed during one visit; the individual cores do not replicate a
    glacier or follow one soil through time.
  snapshot_sha256: d59566af4ae5a71a89858f9f5ede4b4878b0f761ce24f206f234e025efb3b96e
  accessed_at: '2026-12-17T13:38:58.599138Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s12275-009-0194-7
  locator: Original Table 1, Figure 2 and Results pp. 676–677.
  summary: Table 1 gives mean potential urease activities of 0.00 ± 0.000 and 87.96
    ± 39.38 µmol product g⁻¹ soil h⁻¹ in the year-0 and year-8 soils, respectively
    (means ± SE, different letters, P < 0.05). These are bulk soil enzyme activities
    measured after collection. The one- and four-year values were 23.69 and 4.24,
    each sharing a letter with both endpoint groups. The same Table 1 gives potential
    β-1,4-N-acetylglucosaminidase activity of 0.07 ± 0.034 and 0.40 ± 0.200 nmol product
    g⁻¹ soil h⁻¹ at year 0 and year 8. Those two groups share a statistical letter.
    The eight-year soil differed from the one- and four-year groups. This endpoint
    uses nmol product; the urease column uses µmol. The field cores produced ethylene
    in an acetylene-reduction assay. The authors converted that response to estimated
    nitrogen fixation using a 3:1 ratio. Figure 2 gives approximately 0.5 versus 5.3
    ng N cm⁻² h⁻¹ in the nominal year-0 and year-8 soils, with different letters at
    P < 0.05 and SE bars. The four exposure groups supplied ten cores each. This is
    an assay-based estimate per area and time; there was no direct measurement of
    nitrogen addition to the whole forefield. At the two endpoint transects, the investigators
    compared two bacterial community libraries per age, each pooling soil from two
    locations. Neither phylogenetic distance test detected a difference among libraries
    after correction for multiple comparisons. The limited sampling did not capture
    all species-level diversity, and the assays did not identify which organisms supplied
    the measured activities.
  snapshot_sha256: 5d97abb0da97b3ae87ff32a8b9695655cd1207c855945e9909294625cd37566c
  accessed_at: '2026-12-17T13:38:58.599138Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261215T235049Z-austre-broggerbreen-deglaciated-soil
  locator: Earlier monitored deglaciated soils in Svalbard.
  summary: Earlier studies on this owner address amino acid carbon assimilation in
    a pioneer soil and four years of open-top chamber observations at Austre Brøggerbreen
    in Svalbard. The Mendenhall transects provide independent ages and soil activity
    measurements.
  snapshot_sha256: f26a4bcdf5a49a2f065b60fef143e3306c1d3b177c76cfe075a8cfaecfd15621
  accessed_at: '2026-12-17T13:38:58.599138Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/deglaciated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mendenhall-deglaciated-soil-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mendenhall-deglaciated-soil-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mendenhall-deglaciated-soil-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogenase and extracellular enzyme activity across plant-free Mendenhall
    Glacier forefield soils
  outcome: supported
  summary: In early June 2006 the investigators sampled one transect per exposure
    age of approximately one month (called year 0), one year, four years and eight
    years. For soil chemistry and enzyme activity, they selected five plant-free positions
    roughly 1–2 m apart on each transect and sampled the top 10 cm. They used ten
    additional soil cores per transect for the field nitrogenase assay. These four
    places were surveyed during one visit; the individual cores do not replicate a
    glacier or follow one soil through time. Table 1 gives mean potential urease activities
    of 0.00 ± 0.000 and 87.96 ± 39.38 µmol product g⁻¹ soil h⁻¹ in the year-0 and
    year-8 soils, respectively (means ± SE, different letters, P < 0.05). These are
    bulk soil enzyme activities measured after collection. The one- and four-year
    values were 23.69 and 4.24, each sharing a letter with both endpoint groups. The
    same Table 1 gives potential β-1,4-N-acetylglucosaminidase activity of 0.07 ±
    0.034 and 0.40 ± 0.200 nmol product g⁻¹ soil h⁻¹ at year 0 and year 8. Those two
    groups share a statistical letter. The eight-year soil differed from the one-
    and four-year groups. This endpoint uses nmol product; the urease column uses
    µmol. The field cores produced ethylene in an acetylene-reduction assay. The authors
    converted that response to estimated nitrogen fixation using a 3:1 ratio. Figure
    2 gives approximately 0.5 versus 5.3 ng N cm⁻² h⁻¹ in the nominal year-0 and year-8
    soils, with different letters at P < 0.05 and SE bars. The four exposure groups
    supplied ten cores each. This is an assay-based estimate per area and time; there
    was no direct measurement of nitrogen addition to the whole forefield. At the
    two endpoint transects, the investigators compared two bacterial community libraries
    per age, each pooling soil from two locations. Neither phylogenetic distance test
    detected a difference among libraries after correction for multiple comparisons.
    The limited sampling did not capture all species-level diversity, and the assays
    did not identify which organisms supplied the measured activities. Exposure time
    is confounded with location on one heterogeneous glacier forefield. Plant-free
    patches were selected despite increasing vegetation near the older transects.
    The apparent increase in aggregate activity does not identify a causal nutrient
    limitation, an active taxon or the trajectory of repeated measurements on the
    same patch.
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: mendenhall-deglaciated-soil-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Deglaciated soil lacks the plant-free Mendenhall field comparison for soil
    nitrogenase activity and extracellular enzyme responses
  description: At one Alaska glacier forefield, soils exposed for eight years had
    greater urease activity and a higher nitrogen fixation estimate from acetylene
    reduction than soils exposed for about a month. The endpoint samples showed no
    significant difference in N-acetylglucosaminidase activity or in the assayed bacterial
    community profiles.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deglaciated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the independently sampled Mendenhall forefield age gradient, its
    field-assay estimated nitrogen fixation, soil enzyme activities and the community
    comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the amino acid tracer and Austre Brøggerbreen studies.
  - Distinguish the estimated fixation rate from measured ethylene, and enzyme assay
    units from one another.
  - Keep separate core counts and the nonsignificant endpoint tests explicit.
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deglaciated_soil.yaml
    role: Authoritative study graph
limitations:
- Exposure time is confounded with location on one heterogeneous glacier forefield.
  Plant-free patches were selected despite increasing vegetation near the older transects.
  The apparent increase in aggregate activity does not identify a causal nutrient
  limitation, an active taxon or the trajectory of repeated measurements on the same
  patch.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T235049Z-austre-broggerbreen-deglaciated-soil
  relationship: Earlier studies on this owner address amino acid carbon assimilation
    in a pioneer soil and four years of open-top chamber observations at Austre Brøggerbreen
    in Svalbard. The Mendenhall transects provide independent ages and soil activity
    measurements.
```
