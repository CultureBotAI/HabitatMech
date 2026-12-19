# Tidal reconnection and porewater salinity in mangrove soil on Isla del Carmen

- Review: 20261219T003904Z-isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:37:48.019691Z
- Finished UTC: 2026-12-19T00:39:04.070770Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 35 cm depth, mean porewater salinity on two mangrove-soil transects was lower in the years following tidal-channel restoration than during the works. Each restoration zone contained one transect, with repeated measurements at stations along it.

## Scope And Provenance

Field porewater salinity during and after channel restoration in two impaired mangrove zones.

Selection: The field study sampled porewater at depth in mangrove soil. Its restoration history adds a distinct driver to the three retained native graphs on nitrogen, hurricane deposition and crab exclusion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f1ce110a1ea905b8bc44f5bb3430ca803bab15ae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000138 | data/habitats/terrestrial/mangrove_biome_soil.yaml | generated | mangrove biome soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:02000138 | The native validation passed. |
| overlay | passed | True | ENVO:02000138 | The native validation passed. |
| strict | passed | True | ENVO:02000138 | The native validation passed. |

## Scientific And Domain Assessments

### Tidal reconnection and porewater salinity in mangrove soil on Isla del Carmen

evidence: supported. Targets: ENVO:02000138.

Pérez-Ceballos and colleagues sampled porewater at 35 cm in the soil of two impaired mangrove zones on Isla del Carmen, Campeche, Mexico. Field salinity was measured in aliquots of that water. The source record separately carries 18 GOLD organism assertions for terrestrial mangrove soil. Both zones underwent channel restoration to reconnect the mangrove to Laguna de Términos. The field design used one monitored transect per zone. Figure 7A groups 2010–2012 as during restoration and 2013–2014 as after in Zone I. Figure 7B assigns 2012 to the works and 2013–2014 to the later period in Zone II. The paper calls the earlier means “before” in Results, although work had already begun. The undisturbed reference site took part in a separate seasonal analysis. In Zone I, mean porewater salinity fell from 78.09 during channel restoration to 56.09 afterward. The authors report a two-sided test with t = 15.97, df = 213.96 and P &lt; 0.0001. The horizontal lines in Figure 7A mark medians. These are repeated observations on one field transect. The Zone I worksheet contains 128 measured station-visits on eight dates in 2010–2012 and 139 on nine dates in 2013–2014. Mean practical salinities recalculated from the available values are 78.096 and 56.094. The station IDs span 1–18, while Methods describe ten stations 50 m apart on each 600 m transect. In Zone II, mean porewater salinity fell from 91.32 during restoration to 70.92 afterward. The reported two-sided test gives t = 6.95, df = 75.77 and P &lt; 0.0001. Repeated measurements on this transect provide a local time contrast. Assigning all of the change to restoration would require an untreated temporal comparator. The Zone II worksheet contains 13 station IDs. The 39 measured entries on three 2012 visits and 71 available entries on six later visits reproduce both published means and the reported test. Thirteen additional values dated 30 January 2013 are coded “Before.” Including them with the 2012 observations gives a mean of 89.92. The published values are reproduced when this visit is excluded from both periods.

## Findings

### F1: Mangrove-soil porewater salinity lacks a documented field restoration contrast

minor / open / confirmed; issue key: isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection.

At 35 cm depth, mean porewater salinity on two mangrove-soil transects was lower in the years following tidal-channel restoration than during the works. Each restoration zone contained one transect, with repeated measurements at stations along it.

## Recommended Actions And Acceptance Checks

### ACT1

Add the original mangrove-soil field data from two tidal reconnection transects and the reproduced period comparisons.

- Retain the three earlier graphs and the existing GOLD source attestation.
- Distinguish the salinity means tested in the two zones from the plotted medians and seasonal sulfide comparison.
- Document the 35-cm porewater sample, original observation counts and the treatment code for the omitted January visit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mangrove_biome_soil.yaml; Native mangrove biome soil definition, terrestrial GOLD source and three prior graphs | supports | The native record describes soil situated in a mangrove biome; the sampled material was porewater in soil under impaired mangroves. |
| E2 | DOI:10.1371/journal.pone.0227665; Methods, Study site and Biogeochemistry, Figure 1B | supports | Pérez-Ceballos and colleagues sampled porewater at 35 cm in the soil of two impaired mangrove zones on Isla del Carmen, Campeche, Mexico. Field salinity was measured in aliquots of that water. The source record separately carries 18 GOLD organism assertions for terrestrial mangrove soil. |
| E3 | DOI:10.1371/journal.pone.0227665; Methods and Figure 7A–B captions, restoration periods and sampling transects | supports | Both zones underwent channel restoration to reconnect the mangrove to Laguna de Términos. The field design used one monitored transect per zone. Figure 7A groups 2010–2012 as during restoration and 2013–2014 as after in Zone I. Figure 7B assigns 2012 to the works and 2013–2014 to the later period in Zone II. The paper calls the earlier means “before” in Results, although work had already begun. The undisturbed reference site took part in a separate seasonal analysis. |
| E4 | DOI:10.1371/journal.pone.0227665; Results, Biogeochemistry and Figure 7A, Zone I mean contrast | supports | In Zone I, mean porewater salinity fell from 78.09 during channel restoration to 56.09 afterward. The authors report a two-sided test with t = 15.97, df = 213.96 and P &lt; 0.0001. The horizontal lines in Figure 7A mark medians. These are repeated observations on one field transect. |
| E5 | https://figshare.com/articles/dataset/Mangrove_porewater_salinity/11497074/1; Original data v1, Salinity Transect.xls, Hoja1, T1 rows, date, station ID, observed salinity and period | supports | The Zone I worksheet contains 128 measured station-visits on eight dates in 2010–2012 and 139 on nine dates in 2013–2014. Mean practical salinities recalculated from the available values are 78.096 and 56.094. The station IDs span 1–18, while Methods describe ten stations 50 m apart on each 600 m transect. |
| E6 | DOI:10.1371/journal.pone.0227665; Results, Biogeochemistry and Figure 7B, Zone II mean contrast | supports | In Zone II, mean porewater salinity fell from 91.32 during restoration to 70.92 afterward. The reported two-sided test gives t = 6.95, df = 75.77 and P &lt; 0.0001. Repeated measurements on this transect provide a local time contrast. Assigning all of the change to restoration would require an untreated temporal comparator. |
| E7 | https://figshare.com/articles/dataset/Mangrove_porewater_salinity/11497074/1; Original data v1, Salinity Transect.xls, Hoja1, T2 rows, including the 30 January 2013 observations | supports | The Zone II worksheet contains 13 station IDs. The 39 measured entries on three 2012 visits and 71 available entries on six later visits reproduce both published means and the reported test. Thirteen additional values dated 30 January 2013 are coded “Before.” Including them with the 2012 observations gives a mean of 89.92. The published values are reproduced when this visit is excluded from both periods. |

## Limits And Additional Notes

- Temporal changes include natural weather, tides and other changes occurring during restoration. Stations and repeat visits are subsamples within two zones, with one transect per zone.
- The separate minimum/maximum flooding comparison included an undisturbed reference site. Its sulfide measurements do not provide the during/after salinity control.
- The published T2 test can be reproduced from the 2012 observations and the records coded After, omitting an additional January 2013 visit coded Before. The workbook and Methods describe different numbers of station identifiers.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T003904Z-isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection
kind: record
repository: CultureBotAI/HabitatMech
title: Tidal reconnection and porewater salinity in mangrove soil on Isla del Carmen
started_at: '2026-12-19T00:37:48.019691Z'
finished_at: '2026-12-19T00:39:04.070770Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original publication and matched the published tests
    to the authors’ deposited field measurements. A second reader checked the field
    design, dates, tests and reference-site scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 35 cm depth, mean porewater salinity on two mangrove-soil transects was
  lower in the years following tidal-channel restoration than during the works. Each
  restoration zone contained one transect, with repeated measurements at stations
  along it.
source:
  git_revision: f1ce110a1ea905b8bc44f5bb3430ca803bab15ae
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mangrove_biome_soil.yaml
    sha256: c8265ea2a68a4fc72e4df28072dce049fe15a21b030263916875db7c4f5f5e8f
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
  - path: reviews/structured/20261217T180845Z-aracati-mangrove-soil-and-crab-exclusion/review.yaml
    sha256: 967646b8da2b82c4b18ba9436967fd6c65cfee4b87286457a14059ae6df66d6a
    role: context
targets:
- target_id: ENVO:02000138
  label: mangrove biome soil
  path: data/habitats/terrestrial/mangrove_biome_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Authoritative study graph
scope:
  description: Field porewater salinity during and after channel restoration in two
    impaired mangrove zones.
  selection: The field study sampled porewater at depth in mangrove soil. Its restoration
    history adds a distinct driver to the three retained native graphs on nitrogen,
    hurricane deposition and crab exclusion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:02000138
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mangrove_biome_soil.yaml
  locator: Native mangrove biome soil definition, terrestrial GOLD source and three
    prior graphs
  summary: The native record describes soil situated in a mangrove biome; the sampled
    material was porewater in soil under impaired mangroves.
  snapshot_sha256: c8265ea2a68a4fc72e4df28072dce049fe15a21b030263916875db7c4f5f5e8f
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0227665
  locator: Methods, Study site and Biogeochemistry, Figure 1B
  summary: Pérez-Ceballos and colleagues sampled porewater at 35 cm in the soil of
    two impaired mangrove zones on Isla del Carmen, Campeche, Mexico. Field salinity
    was measured in aliquots of that water. The source record separately carries 18
    GOLD organism assertions for terrestrial mangrove soil.
  snapshot_sha256: 989aa7db2afc7bb343f5d1c474582deaeed3779b7d5f0393ee6150d71762ece3
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0227665
  locator: Methods and Figure 7A–B captions, restoration periods and sampling transects
  summary: Both zones underwent channel restoration to reconnect the mangrove to Laguna
    de Términos. The field design used one monitored transect per zone. Figure 7A
    groups 2010–2012 as during restoration and 2013–2014 as after in Zone I. Figure
    7B assigns 2012 to the works and 2013–2014 to the later period in Zone II. The
    paper calls the earlier means “before” in Results, although work had already begun.
    The undisturbed reference site took part in a separate seasonal analysis.
  snapshot_sha256: 989aa7db2afc7bb343f5d1c474582deaeed3779b7d5f0393ee6150d71762ece3
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0227665
  locator: Results, Biogeochemistry and Figure 7A, Zone I mean contrast
  summary: In Zone I, mean porewater salinity fell from 78.09 during channel restoration
    to 56.09 afterward. The authors report a two-sided test with t = 15.97, df = 213.96
    and P < 0.0001. The horizontal lines in Figure 7A mark medians. These are repeated
    observations on one field transect.
  snapshot_sha256: 989aa7db2afc7bb343f5d1c474582deaeed3779b7d5f0393ee6150d71762ece3
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://figshare.com/articles/dataset/Mangrove_porewater_salinity/11497074/1
  locator: Original data v1, Salinity Transect.xls, Hoja1, T1 rows, date, station
    ID, observed salinity and period
  summary: The Zone I worksheet contains 128 measured station-visits on eight dates
    in 2010–2012 and 139 on nine dates in 2013–2014. Mean practical salinities recalculated
    from the available values are 78.096 and 56.094. The station IDs span 1–18, while
    Methods describe ten stations 50 m apart on each 600 m transect.
  snapshot_sha256: 7d40259073a99271cdbe8c3d81166e115c00e764e4d85260f82b3bdf68a7983b
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0227665
  locator: Results, Biogeochemistry and Figure 7B, Zone II mean contrast
  summary: In Zone II, mean porewater salinity fell from 91.32 during restoration
    to 70.92 afterward. The reported two-sided test gives t = 6.95, df = 75.77 and
    P < 0.0001. Repeated measurements on this transect provide a local time contrast.
    Assigning all of the change to restoration would require an untreated temporal
    comparator.
  snapshot_sha256: 989aa7db2afc7bb343f5d1c474582deaeed3779b7d5f0393ee6150d71762ece3
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://figshare.com/articles/dataset/Mangrove_porewater_salinity/11497074/1
  locator: Original data v1, Salinity Transect.xls, Hoja1, T2 rows, including the
    30 January 2013 observations
  summary: The Zone II worksheet contains 13 station IDs. The 39 measured entries
    on three 2012 visits and 71 available entries on six later visits reproduce both
    published means and the reported test. Thirteen additional values dated 30 January
    2013 are coded “Before.” Including them with the 2012 observations gives a mean
    of 89.92. The published values are reproduced when this visit is excluded from
    both periods.
  snapshot_sha256: 7d40259073a99271cdbe8c3d81166e115c00e764e4d85260f82b3bdf68a7983b
  accessed_at: '2026-12-19T00:39:04.070770Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mangrove_biome_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000138
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tidal reconnection and porewater salinity in mangrove soil on Isla del Carmen
  outcome: supported
  summary: Pérez-Ceballos and colleagues sampled porewater at 35 cm in the soil of
    two impaired mangrove zones on Isla del Carmen, Campeche, Mexico. Field salinity
    was measured in aliquots of that water. The source record separately carries 18
    GOLD organism assertions for terrestrial mangrove soil. Both zones underwent channel
    restoration to reconnect the mangrove to Laguna de Términos. The field design
    used one monitored transect per zone. Figure 7A groups 2010–2012 as during restoration
    and 2013–2014 as after in Zone I. Figure 7B assigns 2012 to the works and 2013–2014
    to the later period in Zone II. The paper calls the earlier means “before” in
    Results, although work had already begun. The undisturbed reference site took
    part in a separate seasonal analysis. In Zone I, mean porewater salinity fell
    from 78.09 during channel restoration to 56.09 afterward. The authors report a
    two-sided test with t = 15.97, df = 213.96 and P < 0.0001. The horizontal lines
    in Figure 7A mark medians. These are repeated observations on one field transect.
    The Zone I worksheet contains 128 measured station-visits on eight dates in 2010–2012
    and 139 on nine dates in 2013–2014. Mean practical salinities recalculated from
    the available values are 78.096 and 56.094. The station IDs span 1–18, while Methods
    describe ten stations 50 m apart on each 600 m transect. In Zone II, mean porewater
    salinity fell from 91.32 during restoration to 70.92 afterward. The reported two-sided
    test gives t = 6.95, df = 75.77 and P < 0.0001. Repeated measurements on this
    transect provide a local time contrast. Assigning all of the change to restoration
    would require an untreated temporal comparator. The Zone II worksheet contains
    13 station IDs. The 39 measured entries on three 2012 visits and 71 available
    entries on six later visits reproduce both published means and the reported test.
    Thirteen additional values dated 30 January 2013 are coded “Before.” Including
    them with the 2012 observations gives a mean of 89.92. The published values are
    reproduced when this visit is excluded from both periods.
  target_ids:
  - ENVO:02000138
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
  issue_key: isla-del-carmen-mangrove-soil-porewater-and-tidal-reconnection
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Mangrove-soil porewater salinity lacks a documented field restoration contrast
  description: At 35 cm depth, mean porewater salinity on two mangrove-soil transects
    was lower in the years following tidal-channel restoration than during the works.
    Each restoration zone contained one transect, with repeated measurements at stations
    along it.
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
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the original mangrove-soil field data from two tidal reconnection
    transects and the reproduced period comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the three earlier graphs and the existing GOLD source attestation.
  - Distinguish the salinity means tested in the two zones from the plotted medians
    and seasonal sulfide comparison.
  - Document the 35-cm porewater sample, original observation counts and the treatment
    code for the omitted January visit.
  target_ids:
  - ENVO:02000138
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome_soil.yaml
    role: Authoritative study graph
limitations:
- Temporal changes include natural weather, tides and other changes occurring during
  restoration. Stations and repeat visits are subsamples within two zones, with one
  transect per zone.
- The separate minimum/maximum flooding comparison included an undisturbed reference
  site. Its sulfide measurements do not provide the during/after salinity control.
- The published T2 test can be reproduced from the 2012 observations and the records
  coded After, omitting an additional January 2013 visit coded Before. The workbook
  and Methods describe different numbers of station identifiers.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T180845Z-aracati-mangrove-soil-and-crab-exclusion
  relationship: follows_up
```
