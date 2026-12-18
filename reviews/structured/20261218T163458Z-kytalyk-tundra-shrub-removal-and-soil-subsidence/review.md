# Ground subsidence and summer thaw after dwarf-birch removal in Kytalyk tundra

- Review: 20261218T163458Z-kytalyk-tundra-shrub-removal-and-soil-subsidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:31:16.273605Z
- Finished UTC: 2026-12-18T16:34:58.979709Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ground elevation fell farther between 2012 and 2015 in plots with dwarf birch removed than in paired controls. Late-July thaw depth remained greater under removal, even as its year-to-year increase slowed.

## Scope And Provenance

Plot-level relative surface elevation, probed thaw depth and calculated permafrost-table change after removal of dwarf birch.

Selection: Ten plots occupied dwarf-shrub patches on frost mounds in a former lake bed within the Kytalyk lowland tundra in northeastern Siberia.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5088ec77a57cb1e252092781c9b644b0187fc006.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000112 | data/habitats/terrestrial/area_of_tundra.yaml | generated | area of tundra |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000112 | The native validation passed. |
| overlay | passed | True | ENVO:00000112 | The native validation passed. |
| strict | passed | True | ENVO:00000112 | The native validation passed. |

## Scientific And Domain Assessments

### Ground subsidence and summer thaw after dwarf-birch removal in Kytalyk tundra

evidence: supported. Targets: ENVO:00000112.

In July 2007 the investigators established five pairs of 10-m plots in one vegetated lowland tundra basin. They removed the aboveground dwarf birch in one member of each pair and retained the other as a control. They clipped regrowth in 2010 and 2013. Plot pairs were the field comparisons. The publication does not specify random allocation. Four naturally occurring thaw ponds supplied a separate vegetation comparison. From 2012 to 2015 the soil surface subsided by 7.6 ± 1.3 cm in removal plots and by 2.3 ± 0.6 cm in controls (between-treatment comparison F₁,₈ = 26.35, P &lt; 0.001). Figure 3 shows the largest decline near the removal-plot centers, from about 14 to 26 cm below the local reference. Elevation was surveyed along two transects per plot relative to the mean of 16 points outside its boundary, assuming those points had changed little. Mean profiles are shown with standard errors for five plots per treatment. Individual surveying points were not exactly relocated. Each July the investigators probed nine positions per plot from the local surface to the frozen ground. Removal/control mean thaw depths in Figure 4 were about 23/25 cm in 2007, 41/26 cm in 2012 and 39/25 cm in 2015. The 2015 treatment comparison gave F₁,₈ = 105.92, P &lt; 0.001. Separate fits to the removal series gave slopes of 5.6 cm/year over 2009–2012 and 0.26 cm/year after 2012. The individual probes are subsamples of the five plots in each treatment. Figure 5 combines the treatment difference in surface elevation with the change in probe depth below the local surface. The authors calculated about 30 cm of relative lowering of the permafrost table over the eight years after shrub removal, with rates of 5.4 cm/year in 2007–2012 and 1.0 cm/year in 2012–2015. The elevation component uses two surveys in 2012 and 2015 and begins at an assumed zero difference in 2007. The Results assign these period rates to the calculated permafrost-table lowering. They give no direct comparison test of the two rates.

## Findings

### F1: Tundra-area records omit relative soil subsidence after dwarf-birch removal in Kytalyk

minor / open / confirmed; issue key: kytalyk-tundra-shrub-removal-and-soil-subsidence.

Ground elevation fell farther between 2012 and 2015 in plots with dwarf birch removed than in paired controls. Late-July thaw depth remained greater under removal, even as its year-to-year increase slowed.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured tundra ground-surface and thaw-depth responses and the separately calculated permafrost-table change.

- Check the site and five field pairs and distinguish elevation surveys from repeated within-plot probes.
- Verify the measured 2012–2015 changes, thaw depth and treatment tests.
- Verify the 2007 assumption and the calculation behind Figure 5, preserving both existing studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/area_of_tundra.yaml; Native ENVO area-of-tundra record, PREGO material and two existing study graphs | supports | Ten plots occupied dwarf-shrub patches on frost mounds in a former lake bed within the Kytalyk lowland tundra in northeastern Siberia. |
| E2 | https://doi.org/10.1007/s11104-017-3369-8; Materials and methods, pp. 149–150, removal experiment in a former thermokarst lake bed | supports | In July 2007 the investigators established five pairs of 10-m plots in one vegetated lowland tundra basin. They removed the aboveground dwarf birch in one member of each pair and retained the other as a control. They clipped regrowth in 2010 and 2013. Plot pairs were the field comparisons. The publication does not specify random allocation. Four naturally occurring thaw ponds supplied a separate vegetation comparison. |
| E3 | https://doi.org/10.1007/s11104-017-3369-8; Abiotic changes, p. 151, and Fig. 3, p. 152, relative surface elevation in 2012 and 2015; elevation reference in Methods | supports | From 2012 to 2015 the soil surface subsided by 7.6 ± 1.3 cm in removal plots and by 2.3 ± 0.6 cm in controls (between-treatment comparison F₁,₈ = 26.35, P &lt; 0.001). Figure 3 shows the largest decline near the removal-plot centers, from about 14 to 26 cm below the local reference. Elevation was surveyed along two transects per plot relative to the mean of 16 points outside its boundary, assuming those points had changed little. Mean profiles are shown with standard errors for five plots per treatment. Individual surveying points were not exactly relocated. |
| E4 | https://doi.org/10.1007/s11104-017-3369-8; Late-July thaw depth, pp. 150–151 and Fig. 4, p. 153, means ± SEM for five plots per arm | supports | Each July the investigators probed nine positions per plot from the local surface to the frozen ground. Removal/control mean thaw depths in Figure 4 were about 23/25 cm in 2007, 41/26 cm in 2012 and 39/25 cm in 2015. The 2015 treatment comparison gave F₁,₈ = 105.92, P &lt; 0.001. Separate fits to the removal series gave slopes of 5.6 cm/year over 2009–2012 and 0.26 cm/year after 2012. The individual probes are subsamples of the five plots in each treatment. |
| E5 | https://doi.org/10.1007/s11104-017-3369-8; Abiotic changes, p. 151 and Fig. 5, p. 153, relative ground elevation, thaw-depth difference and calculated permafrost-table change | supports | Figure 5 combines the treatment difference in surface elevation with the change in probe depth below the local surface. The authors calculated about 30 cm of relative lowering of the permafrost table over the eight years after shrub removal, with rates of 5.4 cm/year in 2007–2012 and 1.0 cm/year in 2012–2015. The elevation component uses two surveys in 2012 and 2015 and begins at an assumed zero difference in 2007. The Results assign these period rates to the calculated permafrost-table lowering. They give no direct comparison test of the two rates. |

## Limits And Additional Notes

- Five plot pairs were selected in a single drained thaw-lake basin; the allocation sequence within pairs is unspecified. The four natural ponds were a distinct observational comparison.
- Relative elevation uses external points assumed stable. Elevations were surveyed only in 2012 and 2015. Figure 5 sets the 2007 treatment difference to zero.
- The Results give an F statistic and P value for the within-control elevation change that are inconsistent with one another. The graph uses the separately reported between-treatment subsidence test. The Abstract describes the rounded early and late rates as subsidence, whereas Figure 5 and Results assign 5.4 and 1.0 cm/year to calculated permafrost-table lowering.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T163458Z-kytalyk-tundra-shrub-removal-and-soil-subsidence
kind: record
repository: CultureBotAI/HabitatMech
title: Ground subsidence and summer thaw after dwarf-birch removal in Kytalyk tundra
started_at: '2026-12-18T16:31:16.273605Z'
finished_at: '2026-12-18T16:34:58.979709Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary Methods, Results, and original figures. An
    independent second reader checked the number of plot pairs, the survey reference,
    the late-July thaw-depth comparison and the meaning of the period estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ground elevation fell farther between 2012 and 2015 in plots with dwarf birch
  removed than in paired controls. Late-July thaw depth remained greater under removal,
  even as its year-to-year increase slowed.
source:
  git_revision: 5088ec77a57cb1e252092781c9b644b0187fc006
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/area_of_tundra.yaml
    sha256: b7c9fc91472e7ca0d1a469b3952f50e430865abf5d2693fe103310d46408a1de
    role: target
  - path: reviews/structured/20261216T014058Z-spitsbergen-tundra-moss-depth/review.yaml
    sha256: 9e6710475130005af79b75772ea6ffb6184fb62fe9b3629df5b54a5748a2bc8f
    role: context
targets:
- target_id: ENVO:00000112
  label: area of tundra
  path: data/habitats/terrestrial/area_of_tundra.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_of_tundra.yaml
    role: Authoritative study graph
scope:
  description: Plot-level relative surface elevation, probed thaw depth and calculated
    permafrost-table change after removal of dwarf birch.
  selection: Ten plots occupied dwarf-shrub patches on frost mounds in a former lake
    bed within the Kytalyk lowland tundra in northeastern Siberia.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000112
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/area_of_tundra.yaml
  locator: Native ENVO area-of-tundra record, PREGO material and two existing study
    graphs
  summary: Ten plots occupied dwarf-shrub patches on frost mounds in a former lake
    bed within the Kytalyk lowland tundra in northeastern Siberia.
  snapshot_sha256: b7c9fc91472e7ca0d1a469b3952f50e430865abf5d2693fe103310d46408a1de
  accessed_at: '2026-12-18T16:34:58.979709Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-017-3369-8
  locator: Materials and methods, pp. 149–150, removal experiment in a former thermokarst
    lake bed
  summary: In July 2007 the investigators established five pairs of 10-m plots in
    one vegetated lowland tundra basin. They removed the aboveground dwarf birch in
    one member of each pair and retained the other as a control. They clipped regrowth
    in 2010 and 2013. Plot pairs were the field comparisons. The publication does
    not specify random allocation. Four naturally occurring thaw ponds supplied a
    separate vegetation comparison.
  snapshot_sha256: af550d1006c51dcb9d159f4a95f2bedc3e536b0864042fbf564aa5781eb9e911
  accessed_at: '2026-12-18T16:34:58.979709Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-017-3369-8
  locator: Abiotic changes, p. 151, and Fig. 3, p. 152, relative surface elevation
    in 2012 and 2015; elevation reference in Methods
  summary: From 2012 to 2015 the soil surface subsided by 7.6 ± 1.3 cm in removal
    plots and by 2.3 ± 0.6 cm in controls (between-treatment comparison F₁,₈ = 26.35,
    P < 0.001). Figure 3 shows the largest decline near the removal-plot centers,
    from about 14 to 26 cm below the local reference. Elevation was surveyed along
    two transects per plot relative to the mean of 16 points outside its boundary,
    assuming those points had changed little. Mean profiles are shown with standard
    errors for five plots per treatment. Individual surveying points were not exactly
    relocated.
  snapshot_sha256: af550d1006c51dcb9d159f4a95f2bedc3e536b0864042fbf564aa5781eb9e911
  accessed_at: '2026-12-18T16:34:58.979709Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-017-3369-8
  locator: Late-July thaw depth, pp. 150–151 and Fig. 4, p. 153, means ± SEM for five
    plots per arm
  summary: Each July the investigators probed nine positions per plot from the local
    surface to the frozen ground. Removal/control mean thaw depths in Figure 4 were
    about 23/25 cm in 2007, 41/26 cm in 2012 and 39/25 cm in 2015. The 2015 treatment
    comparison gave F₁,₈ = 105.92, P < 0.001. Separate fits to the removal series
    gave slopes of 5.6 cm/year over 2009–2012 and 0.26 cm/year after 2012. The individual
    probes are subsamples of the five plots in each treatment.
  snapshot_sha256: af550d1006c51dcb9d159f4a95f2bedc3e536b0864042fbf564aa5781eb9e911
  accessed_at: '2026-12-18T16:34:58.979709Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-017-3369-8
  locator: Abiotic changes, p. 151 and Fig. 5, p. 153, relative ground elevation,
    thaw-depth difference and calculated permafrost-table change
  summary: Figure 5 combines the treatment difference in surface elevation with the
    change in probe depth below the local surface. The authors calculated about 30
    cm of relative lowering of the permafrost table over the eight years after shrub
    removal, with rates of 5.4 cm/year in 2007–2012 and 1.0 cm/year in 2012–2015.
    The elevation component uses two surveys in 2012 and 2015 and begins at an assumed
    zero difference in 2007. The Results assign these period rates to the calculated
    permafrost-table lowering. They give no direct comparison test of the two rates.
  snapshot_sha256: af550d1006c51dcb9d159f4a95f2bedc3e536b0864042fbf564aa5781eb9e911
  accessed_at: '2026-12-18T16:34:58.979709Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/area_of_tundra.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000112
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kytalyk-tundra-shrub-removal-and-soil-subsidence/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000112
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kytalyk-tundra-shrub-removal-and-soil-subsidence/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kytalyk-tundra-shrub-removal-and-soil-subsidence/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000112
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Ground subsidence and summer thaw after dwarf-birch removal in Kytalyk tundra
  outcome: supported
  summary: In July 2007 the investigators established five pairs of 10-m plots in
    one vegetated lowland tundra basin. They removed the aboveground dwarf birch in
    one member of each pair and retained the other as a control. They clipped regrowth
    in 2010 and 2013. Plot pairs were the field comparisons. The publication does
    not specify random allocation. Four naturally occurring thaw ponds supplied a
    separate vegetation comparison. From 2012 to 2015 the soil surface subsided by
    7.6 ± 1.3 cm in removal plots and by 2.3 ± 0.6 cm in controls (between-treatment
    comparison F₁,₈ = 26.35, P < 0.001). Figure 3 shows the largest decline near the
    removal-plot centers, from about 14 to 26 cm below the local reference. Elevation
    was surveyed along two transects per plot relative to the mean of 16 points outside
    its boundary, assuming those points had changed little. Mean profiles are shown
    with standard errors for five plots per treatment. Individual surveying points
    were not exactly relocated. Each July the investigators probed nine positions
    per plot from the local surface to the frozen ground. Removal/control mean thaw
    depths in Figure 4 were about 23/25 cm in 2007, 41/26 cm in 2012 and 39/25 cm
    in 2015. The 2015 treatment comparison gave F₁,₈ = 105.92, P < 0.001. Separate
    fits to the removal series gave slopes of 5.6 cm/year over 2009–2012 and 0.26
    cm/year after 2012. The individual probes are subsamples of the five plots in
    each treatment. Figure 5 combines the treatment difference in surface elevation
    with the change in probe depth below the local surface. The authors calculated
    about 30 cm of relative lowering of the permafrost table over the eight years
    after shrub removal, with rates of 5.4 cm/year in 2007–2012 and 1.0 cm/year in
    2012–2015. The elevation component uses two surveys in 2012 and 2015 and begins
    at an assumed zero difference in 2007. The Results assign these period rates to
    the calculated permafrost-table lowering. They give no direct comparison test
    of the two rates.
  target_ids:
  - ENVO:00000112
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kytalyk-tundra-shrub-removal-and-soil-subsidence
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tundra-area records omit relative soil subsidence after dwarf-birch removal
    in Kytalyk
  description: Ground elevation fell farther between 2012 and 2015 in plots with dwarf
    birch removed than in paired controls. Late-July thaw depth remained greater under
    removal, even as its year-to-year increase slowed.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000112
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_of_tundra.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured tundra ground-surface and thaw-depth responses and
    the separately calculated permafrost-table change.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the site and five field pairs and distinguish elevation surveys from repeated
    within-plot probes.
  - Verify the measured 2012–2015 changes, thaw depth and treatment tests.
  - Verify the 2007 assumption and the calculation behind Figure 5, preserving both
    existing studies.
  target_ids:
  - ENVO:00000112
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_of_tundra.yaml
    role: Authoritative study graph
limitations:
- Five plot pairs were selected in a single drained thaw-lake basin; the allocation
  sequence within pairs is unspecified. The four natural ponds were a distinct observational
  comparison.
- Relative elevation uses external points assumed stable. Elevations were surveyed
  only in 2012 and 2015. Figure 5 sets the 2007 treatment difference to zero.
- The Results give an F statistic and P value for the within-control elevation change
  that are inconsistent with one another. The graph uses the separately reported between-treatment
  subsidence test. The Abstract describes the rounded early and late rates as subsidence,
  whereas Figure 5 and Results assign 5.4 and 1.0 cm/year to calculated permafrost-table
  lowering.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T014058Z-spitsbergen-tundra-moss-depth
  relationship: The Spitsbergen experiment changed moss depth. At Kytalyk, dwarf-birch
    removal altered surface elevation and the seasonal depth to frozen ground.
```
