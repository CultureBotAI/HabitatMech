# Rainfall responses and peat bulk density at two bog plots north of Slave Lake

- Review: 20261217T053239Z-slave-lake-bog-peat-fire-and-rainfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:31:45.705447Z
- Finished UTC: 2026-12-17T05:32:39.775048Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rain events produced different peat water-table rises at two plots in one Alberta bog. A larger fraction of events showed a rise at the plot burned in 2006. Cores from this plot had higher mean bulk density than cores from the plot last burned around 1935.

## Scope And Provenance

Natural rainfall, peat water-table response and bulk density at two locations within an ombrotrophic peatland north of Slave Lake, Alberta.

Selection: Peat cores and the monitored water table came from a precipitation-fed bog. These field observations are independent of the historical GOLD organism assertions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b4258f2e37c271168691012ff32821dc36267297.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdd860b392 | data/habitats/terrestrial/bog_peat_soil.yaml | generated | bog peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |

## Scientific And Domain Assessments

### Rain-event water-table response and peat bulk density across a historical wildfire boundary

evidence: supported. Targets: habitatmech:GOLD.cdd860b392.

One ombrotrophic peatland about 70 km north of Slave Lake, Alberta, contained two plots 800 m apart. A wildfire had crossed one in September 2006 (BC06). The other lay outside its perimeter and had last burned around 1935 (BC35). The investigators recorded rainfall and peat water-table levels at 20-minute intervals during the 2009 and 2010 field seasons. In summer 2009 and 2010, 42% of rainfall events at BC06 and 54% at BC35 showed no rise in the peat water table. Those events averaged 1.2 mm of rain at BC06 and 1.1 mm at BC35. These percentages use the number of rainfall events observed at each bog plot. At about 17 mm of daily rainfall, the plotted points show a water-table rise of approximately 68 mm at BC06 and 46 mm at BC35. Figure 5.2a plots rainfall against elevation change at each site. Panel b pairs elevation changes for the same rainfall events. In August 2010 the investigators collected three peat cores from hummocks and three from hollows at each location, to 45 cm depth. Across 5-cm sections of the cores the reported mean peat bulk density was 0.085 g/cm³ at BC06 and 0.056 g/cm³ at BC35 (site term P &lt; 0.001). These means summarize sampled profiles.

## Findings

### F1: Alberta field records relate rainfall to measured water-table rises in bog peat

minor / open / confirmed; issue key: slave-lake-bog-peat-fire-and-rainfall.

One ombrotrophic peatland about 70 km north of Slave Lake, Alberta, contained two plots 800 m apart. A wildfire had crossed one in September 2006 (BC06). The other lay outside its perimeter and had last burned around 1935 (BC35). The investigators recorded rainfall and peat water-table levels at 20-minute intervals during the 2009 and 2010 field seasons. In summer 2009 and 2010, 42% of rainfall events at BC06 and 54% at BC35 showed no rise in the peat water table. Those events averaged 1.2 mm of rain at BC06 and 1.1 mm at BC35. These percentages use the number of rainfall events observed at each bog plot. At about 17 mm of daily rainfall, the plotted points show a water-table rise of approximately 68 mm at BC06 and 46 mm at BC35. Figure 5.2a plots rainfall against elevation change at each site. Panel b pairs elevation changes for the same rainfall events. In August 2010 the investigators collected three peat cores from hummocks and three from hollows at each location, to 45 cm depth. Across 5-cm sections of the cores the reported mean peat bulk density was 0.085 g/cm³ at BC06 and 0.056 g/cm³ at BC35 (site term P &lt; 0.001). These means summarize sampled profiles.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed rain responses and associated peat density comparison at BC06 and BC35, retaining the two-site observational scope.

- Verify the ombrotrophic peat owner, original GOLD source and both existing graphs.
- Check the paired rain response, field periods, denominators, profile-wide density and nested sections against original sources.
- Regenerate one owner and validate the overlay, generated record, strict evidence and append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bog_peat_soil.yaml; Native identity and source attestation | supports | Peat cores and the monitored water table came from a precipitation-fed bog. These field observations are independent of the historical GOLD organism assertions. |
| E2 | https://doi.org/10.1016/j.jhydrol.2013.01.014; Thompson thesis §§5.3–5.4 and journal field site description | supports | One ombrotrophic peatland about 70 km north of Slave Lake, Alberta, contained two plots 800 m apart. A wildfire had crossed one in September 2006 (BC06). The other lay outside its perimeter and had last burned around 1935 (BC35). The investigators recorded rainfall and peat water-table levels at 20-minute intervals during the 2009 and 2010 field seasons. |
| E3 | https://doi.org/10.1016/j.jhydrol.2013.01.014; Journal rainfall response Results and thesis §5.5.1, pp. 139–140 | supports | In summer 2009 and 2010, 42% of rainfall events at BC06 and 54% at BC35 showed no rise in the peat water table. Those events averaged 1.2 mm of rain at BC06 and 1.1 mm at BC35. These percentages use the number of rainfall events observed at each bog plot. |
| E4 | https://hdl.handle.net/11375/11977; Thompson 2012 thesis Fig. 5.2a,b, printed p. 160, paired points near 17 mm daily precipitation | supports | At about 17 mm of daily rainfall, the plotted points show a water-table rise of approximately 68 mm at BC06 and 46 mm at BC35. Figure 5.2a plots rainfall against elevation change at each site. Panel b pairs elevation changes for the same rainfall events. |
| E5 | https://doi.org/10.1002/wrcr.20278; Methods §2 and Results §3.1, paragraph 12; thesis §§4.3–4.4.1 | supports | In August 2010 the investigators collected three peat cores from hummocks and three from hollows at each location, to 45 cm depth. Across 5-cm sections of the cores the reported mean peat bulk density was 0.085 g/cm³ at BC06 and 0.056 g/cm³ at BC35 (site term P &lt; 0.001). These means summarize sampled profiles. |

## Limits And Additional Notes

- Two plots in one ombrotrophic bog represent one location per fire history. The researchers did not assign fire to plots or monitor either location before the 2006 fire. Pre-existing peat properties, vegetation and fire history may all contribute to differences between the sites.
- The two locations shared the rainfall events. Repeated rain measurements and the paired rises are temporal observations within one bog. A rise in water-table elevation does not directly quantify recharge, runoff, evapotranspiration or a stored water volume.
- The core measurements were made in 2010 on three cores per site and microform. The 5-cm sections within each core are nested samples. The published site test and means refer to sections across the sampled profile and both microforms. A density for a single surface layer or independent fire replicates cannot be inferred from this comparison.
- The rainy-day example is read from the original markers, with no date marked on the graph. Individual site responses overlap. The graph does not attribute the field hydrograph to a particular change in peat pore properties or moss growth.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T053239Z-slave-lake-bog-peat-fire-and-rainfall
kind: record
repository: CultureBotAI/HabitatMech
title: Rainfall responses and peat bulk density at two bog plots north of Slave Lake
started_at: '2026-12-17T05:31:45.705447Z'
finished_at: '2026-12-17T05:32:39.775048Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original field and core studies and the author’s
    thesis for the event denominator, paired plots, original Figure 5.2 and nested
    core sections. A second curator checked the original rain-response points.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rain events produced different peat water-table rises at two plots in one
  Alberta bog. A larger fraction of events showed a rise at the plot burned in 2006.
  Cores from this plot had higher mean bulk density than cores from the plot last
  burned around 1935.
source:
  git_revision: b4258f2e37c271168691012ff32821dc36267297
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bog_peat_soil.yaml
    sha256: 78db209e090cfdf0b48f4af5b6162a7baa466746a724068a717dd784987bb326
    role: target
  - path: reviews/structured/20261215T162613Z-spruce-ombrotrophic-peat-dic-radiocarbon/review.yaml
    sha256: d64764139dc91c8db37087cd37b0632763a4dfbb1c936814e7c5719a7da7eb59
    role: context
targets:
- target_id: habitatmech:GOLD.cdd860b392
  label: bog peat soil
  path: data/habitats/terrestrial/bog_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: Natural rainfall, peat water-table response and bulk density at two
    locations within an ombrotrophic peatland north of Slave Lake, Alberta.
  selection: Peat cores and the monitored water table came from a precipitation-fed
    bog. These field observations are independent of the historical GOLD organism
    assertions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdd860b392
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bog_peat_soil.yaml
  locator: Native identity and source attestation
  summary: Peat cores and the monitored water table came from a precipitation-fed
    bog. These field observations are independent of the historical GOLD organism
    assertions.
  snapshot_sha256: 78db209e090cfdf0b48f4af5b6162a7baa466746a724068a717dd784987bb326
  accessed_at: '2026-12-17T05:32:39.775048Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2013.01.014
  locator: Thompson thesis §§5.3–5.4 and journal field site description
  summary: One ombrotrophic peatland about 70 km north of Slave Lake, Alberta, contained
    two plots 800 m apart. A wildfire had crossed one in September 2006 (BC06). The
    other lay outside its perimeter and had last burned around 1935 (BC35). The investigators
    recorded rainfall and peat water-table levels at 20-minute intervals during the
    2009 and 2010 field seasons.
  snapshot_sha256: cbfb0c25ea49e8f943a607a90f5201fda6707c78868da6911b171887ec0346f5
  accessed_at: '2026-12-17T05:32:39.775048Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jhydrol.2013.01.014
  locator: Journal rainfall response Results and thesis §5.5.1, pp. 139–140
  summary: In summer 2009 and 2010, 42% of rainfall events at BC06 and 54% at BC35
    showed no rise in the peat water table. Those events averaged 1.2 mm of rain at
    BC06 and 1.1 mm at BC35. These percentages use the number of rainfall events observed
    at each bog plot.
  snapshot_sha256: cbfb0c25ea49e8f943a607a90f5201fda6707c78868da6911b171887ec0346f5
  accessed_at: '2026-12-17T05:32:39.775048Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://hdl.handle.net/11375/11977
  locator: Thompson 2012 thesis Fig. 5.2a,b, printed p. 160, paired points near 17
    mm daily precipitation
  summary: At about 17 mm of daily rainfall, the plotted points show a water-table
    rise of approximately 68 mm at BC06 and 46 mm at BC35. Figure 5.2a plots rainfall
    against elevation change at each site. Panel b pairs elevation changes for the
    same rainfall events.
  snapshot_sha256: cbfb0c25ea49e8f943a607a90f5201fda6707c78868da6911b171887ec0346f5
  accessed_at: '2026-12-17T05:32:39.775048Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/wrcr.20278
  locator: Methods §2 and Results §3.1, paragraph 12; thesis §§4.3–4.4.1
  summary: In August 2010 the investigators collected three peat cores from hummocks
    and three from hollows at each location, to 45 cm depth. Across 5-cm sections
    of the cores the reported mean peat bulk density was 0.085 g/cm³ at BC06 and 0.056
    g/cm³ at BC35 (site term P < 0.001). These means summarize sampled profiles.
  snapshot_sha256: cbfb0c25ea49e8f943a607a90f5201fda6707c78868da6911b171887ec0346f5
  accessed_at: '2026-12-17T05:32:39.775048Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bog_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/slave-lake-bog-peat-fire-and-rainfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/slave-lake-bog-peat-fire-and-rainfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/slave-lake-bog-peat-fire-and-rainfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rain-event water-table response and peat bulk density across a historical
    wildfire boundary
  outcome: supported
  summary: One ombrotrophic peatland about 70 km north of Slave Lake, Alberta, contained
    two plots 800 m apart. A wildfire had crossed one in September 2006 (BC06). The
    other lay outside its perimeter and had last burned around 1935 (BC35). The investigators
    recorded rainfall and peat water-table levels at 20-minute intervals during the
    2009 and 2010 field seasons. In summer 2009 and 2010, 42% of rainfall events at
    BC06 and 54% at BC35 showed no rise in the peat water table. Those events averaged
    1.2 mm of rain at BC06 and 1.1 mm at BC35. These percentages use the number of
    rainfall events observed at each bog plot. At about 17 mm of daily rainfall, the
    plotted points show a water-table rise of approximately 68 mm at BC06 and 46 mm
    at BC35. Figure 5.2a plots rainfall against elevation change at each site. Panel
    b pairs elevation changes for the same rainfall events. In August 2010 the investigators
    collected three peat cores from hummocks and three from hollows at each location,
    to 45 cm depth. Across 5-cm sections of the cores the reported mean peat bulk
    density was 0.085 g/cm³ at BC06 and 0.056 g/cm³ at BC35 (site term P < 0.001).
    These means summarize sampled profiles.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: slave-lake-bog-peat-fire-and-rainfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Alberta field records relate rainfall to measured water-table rises in bog
    peat
  description: One ombrotrophic peatland about 70 km north of Slave Lake, Alberta,
    contained two plots 800 m apart. A wildfire had crossed one in September 2006
    (BC06). The other lay outside its perimeter and had last burned around 1935 (BC35).
    The investigators recorded rainfall and peat water-table levels at 20-minute intervals
    during the 2009 and 2010 field seasons. In summer 2009 and 2010, 42% of rainfall
    events at BC06 and 54% at BC35 showed no rise in the peat water table. Those events
    averaged 1.2 mm of rain at BC06 and 1.1 mm at BC35. These percentages use the
    number of rainfall events observed at each bog plot. At about 17 mm of daily rainfall,
    the plotted points show a water-table rise of approximately 68 mm at BC06 and
    46 mm at BC35. Figure 5.2a plots rainfall against elevation change at each site.
    Panel b pairs elevation changes for the same rainfall events. In August 2010 the
    investigators collected three peat cores from hummocks and three from hollows
    at each location, to 45 cm depth. Across 5-cm sections of the cores the reported
    mean peat bulk density was 0.085 g/cm³ at BC06 and 0.056 g/cm³ at BC35 (site term
    P < 0.001). These means summarize sampled profiles.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed rain responses and associated peat density comparison
    at BC06 and BC35, retaining the two-site observational scope.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the ombrotrophic peat owner, original GOLD source and both existing graphs.
  - Check the paired rain response, field periods, denominators, profile-wide density
    and nested sections against original sources.
  - Regenerate one owner and validate the overlay, generated record, strict evidence
    and append-only history.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
limitations:
- Two plots in one ombrotrophic bog represent one location per fire history. The researchers
  did not assign fire to plots or monitor either location before the 2006 fire. Pre-existing
  peat properties, vegetation and fire history may all contribute to differences between
  the sites.
- The two locations shared the rainfall events. Repeated rain measurements and the
  paired rises are temporal observations within one bog. A rise in water-table elevation
  does not directly quantify recharge, runoff, evapotranspiration or a stored water
  volume.
- The core measurements were made in 2010 on three cores per site and microform. The
  5-cm sections within each core are nested samples. The published site test and means
  refer to sections across the sampled profile and both microforms. A density for
  a single surface layer or independent fire replicates cannot be inferred from this
  comparison.
- The rainy-day example is read from the original markers, with no date marked on
  the graph. Individual site responses overlap. The graph does not attribute the field
  hydrograph to a particular change in peat pore properties or moss growth.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T162613Z-spruce-ombrotrophic-peat-dic-radiocarbon
  relationship: The SPRUCE graph concerns porewater dissolved inorganic carbon radiocarbon
    under peat warming. The earlier Victor Bog graph concerns incubations of surface
    peat. Both remain distinct from these Alberta field measurements.
```
