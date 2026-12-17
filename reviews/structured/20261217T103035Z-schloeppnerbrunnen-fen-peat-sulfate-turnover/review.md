# Organic substrates alter sulfate turnover and microbial responses in fen peat

- Review: 20261217T103035Z-schloeppnerbrunnen-fen-peat-sulfate-turnover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:28:23.735434Z
- Finished UTC: 2026-12-17T10:30:35.486762Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In anoxic incubations of fen peat, the organic substrate altered estimated net sulfate turnover. Supplemental sulfate also produced a detectable response in initially rare members of the peat community with some substrates.

## Scope And Provenance

Controlled substrate and sulfate additions to German minerotrophic fen peat. The existing James Bay, Québec and Kiersche Wiede comparisons remain independent.

Selection: The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Fen identifies peat material from a fen. Its frozen inventory lists zero organisms. The amended material in this independent study was fresh peat from 10–20 cm at Schlöppnerbrunnen II in Bavaria. The field description identifies a groundwater-fed minerotrophic fen at those coordinates.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cfd4b7a9c012e1bd17a242f4e571108727acf9f3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7aa9e7da9a | data/habitats/terrestrial/fen_peat_soil.yaml | generated | fen peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7aa9e7da9a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7aa9e7da9a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7aa9e7da9a | The native validation passed. |

## Scientific And Domain Assessments

### Substrate-specific sulfate turnover and the response of initially rare peat microorganisms

evidence: supported. Targets: habitatmech:GOLD.7aa9e7da9a.

Hausmann and colleagues used fresh peat soil collected at 10–20 cm depth at Schlöppnerbrunnen II in Germany. They divided September 2010 peat from a box core among laboratory vessels before homogenization. The study crossed five organic substrates and a no-added-substrate control with sulfate addition or no added sulfate. The design included three vessels per combination and 36 vessels in total. The investigators repeatedly measured sulfate through day 49 and collected material for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate vessel was lost after day 43. Its day-43 community sample was analyzed alongside the other two day-50 samples. At the final sulfate sampling visit (day 49), Figure 1 shows the two remaining butyrate vessels at approximately 160–170 nmol per cm³ fresh peat per day. The three formate vessels span approximately 10–105 in the same units. These are estimates from the slopes of fitted sulfate concentration curves, corrected against sulfate-amended peat with no added organic substrate. Depending on which of butyrate, propionate or lactate was added, five to eleven initially rare microbial groups responded positively to supplemental sulfate. With formate or acetate, the authors detected no significant sulfate-responsive groups. The comparison used relative ribosomal RNA or relative genome abundance and required significant effects of sulfate, organic substrate and time under the authors’ false-discovery-rate criterion (adjusted P &lt; 0.05).

## Findings

### F1: A controlled fen peat experiment links organic substrates to sulfate turnover and community response

minor / open / confirmed; issue key: schloeppnerbrunnen-fen-peat-sulfate-turnover.

Hausmann and colleagues used fresh peat soil collected at 10–20 cm depth at Schlöppnerbrunnen II in Germany. They divided September 2010 peat from a box core among laboratory vessels before homogenization. The study crossed five organic substrates and a no-added-substrate control with sulfate addition or no added sulfate. The design included three vessels per combination and 36 vessels in total. The investigators repeatedly measured sulfate through day 49 and collected material for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate vessel was lost after day 43. Its day-43 community sample was analyzed alongside the other two day-50 samples. At the final sulfate sampling visit (day 49), Figure 1 shows the two remaining butyrate vessels at approximately 160–170 nmol per cm³ fresh peat per day. The three formate vessels span approximately 10–105 in the same units. These are estimates from the slopes of fitted sulfate concentration curves, corrected against sulfate-amended peat with no added organic substrate. Depending on which of butyrate, propionate or lactate was added, five to eleven initially rare microbial groups responded positively to supplemental sulfate. With formate or acetate, the authors detected no significant sulfate-responsive groups. The comparison used relative ribosomal RNA or relative genome abundance and required significant effects of sulfate, organic substrate and time under the authors’ false-discovery-rate criterion (adjusted P &lt; 0.05).

## Recommended Actions And Acceptance Checks

### ACT1

Add controlled comparisons of net sulfate turnover and microbial community responses in Schlöppnerbrunnen fen peat.

- Preserve the existing three graphs and their history.
- Keep fresh peat volume, fitted turnover, vessel replication and dates explicit. Attribute community responses only to the observed relative-abundance measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fen_peat_soil.yaml; Native identity and source attestation | supports | The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Fen identifies peat material from a fen. Its frozen inventory lists zero organisms. The amended material in this independent study was fresh peat from 10–20 cm at Schlöppnerbrunnen II in Bavaria. The field description identifies a groundwater-fed minerotrophic fen at those coordinates. |
| E2 | https://doi.org/10.1038/ismej.2016.42; Materials and methods, peat soil microcosms and chemical analysis | supports | Hausmann and colleagues used fresh peat soil collected at 10–20 cm depth at Schlöppnerbrunnen II in Germany. They divided September 2010 peat from a box core among laboratory vessels before homogenization. The study crossed five organic substrates and a no-added-substrate control with sulfate addition or no added sulfate. The design included three vessels per combination and 36 vessels in total. The investigators repeatedly measured sulfate through day 49 and collected material for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate vessel was lost after day 43. Its day-43 community sample was analyzed alongside the other two day-50 samples. |
| E3 | https://doi.org/10.1038/ismej.2016.42; Figure 1 and Results, substrate-specific sulfate turnover | supports | At the final sulfate sampling visit (day 49), Figure 1 shows the two remaining butyrate vessels at approximately 160–170 nmol per cm³ fresh peat per day. The three formate vessels span approximately 10–105 in the same units. These are estimates from the slopes of fitted sulfate concentration curves, corrected against sulfate-amended peat with no added organic substrate. |
| E4 | https://doi.org/10.1038/ismej.2016.42; Figure 2, Results on abundant and rare groups, and statistical analysis | supports | Depending on which of butyrate, propionate or lactate was added, five to eleven initially rare microbial groups responded positively to supplemental sulfate. With formate or acetate, the authors detected no significant sulfate-responsive groups. The comparison used relative ribosomal RNA or relative genome abundance and required significant effects of sulfate, organic substrate and time under the authors’ false-discovery-rate criterion (adjusted P &lt; 0.05). |
| E5 | https://doi.org/10.1038/ismej.2016.42; Supplementary Methods, soil sampling site, microcosm sampling and statistical analysis (pp. 1 and 3) | supports | The study crossed five organic substrates and a no-added-substrate control with sulfate addition or no added sulfate. The design included three vessels per combination and 36 vessels in total. The investigators repeatedly measured sulfate through day 49 and collected material for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate vessel was lost after day 43. Its day-43 community sample was analyzed alongside the other two day-50 samples. Results reports terminal means of 174 with butyrate and 16 with formate. The three final formate trajectories in Figure 1 do not average to 16. The graph gives the visible ranges for vessels with final sulfate samples. The study reports no pairwise test for those ranges. To convert concentration to a fresh-peat-volume rate, the authors used 78% water content from a separate 2013 core and a published bulk density. |
| E6 | https://doi.org/10.1029/2008JG000853; Methods section 2.1, location, soil and groundwater, Figure 1 | supports | Reiche and colleagues identify the Schlöppnerbrunnen site in the Lehstenbach catchment as an acidic minerotrophic fen on granite, with groundwater flowing through its peat. Their site coordinates coincide to within a second of arc with the site reported by Hausmann and colleagues. |

## Limits And Additional Notes

- Replication was at the incubation-vessel level within one field site. A divergent propionate-plus-sulfate vessel was excluded from the statistical analyses of community abundance. The formate group also showed variation among vessels.
- Results reports terminal means of 174 with butyrate and 16 with formate. The three final formate trajectories in Figure 1 do not average to 16. The graph gives the visible ranges for vessels with final sulfate samples. The study reports no pairwise test for those ranges. To convert concentration to a fresh-peat-volume rate, the authors used 78% water content from a separate 2013 core and a published bulk density.
- The community response counts are based on relative abundance measurements. They do not assign sulfate reduction to each responsive group. Methane was measured in a separate 27-day experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T103035Z-schloeppnerbrunnen-fen-peat-sulfate-turnover
kind: record
repository: CultureBotAI/HabitatMech
title: Organic substrates alter sulfate turnover and microbial responses in fen peat
started_at: '2026-12-17T10:28:23.735434Z'
finished_at: '2026-12-17T10:30:35.486762Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary study methods and results, checked the site
    against the independent field description, and obtained a second reading of the
    depth, vessel and time structure, rates and community-response criteria.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In anoxic incubations of fen peat, the organic substrate altered estimated
  net sulfate turnover. Supplemental sulfate also produced a detectable response in
  initially rare members of the peat community with some substrates.
source:
  git_revision: cfd4b7a9c012e1bd17a242f4e571108727acf9f3
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/fen_peat_soil.yaml
    sha256: 7036206d3eef93b192d788d3ad3628c49e2a4ad50481fc3a22753bf93b43bfbe
    role: target
  - path: reviews/structured/20261216T133413Z-kiersche-wiede-fen-peat-inundation/review.yaml
    sha256: b1b2d03f9186a89beeb7b210c1a6a4ad1d5f08305a4ae3f472ef0a85ae5fbb88
    role: context
targets:
- target_id: habitatmech:GOLD.7aa9e7da9a
  label: fen peat soil
  path: data/habitats/terrestrial/fen_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: Controlled substrate and sulfate additions to German minerotrophic
    fen peat. The existing James Bay, Québec and Kiersche Wiede comparisons remain
    independent.
  selection: The GOLD path Environmental > Terrestrial > Soil > Peat > Fen identifies
    peat material from a fen. Its frozen inventory lists zero organisms. The amended
    material in this independent study was fresh peat from 10–20 cm at Schlöppnerbrunnen
    II in Bavaria. The field description identifies a groundwater-fed minerotrophic
    fen at those coordinates.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7aa9e7da9a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fen_peat_soil.yaml
  locator: Native identity and source attestation
  summary: The GOLD path Environmental > Terrestrial > Soil > Peat > Fen identifies
    peat material from a fen. Its frozen inventory lists zero organisms. The amended
    material in this independent study was fresh peat from 10–20 cm at Schlöppnerbrunnen
    II in Bavaria. The field description identifies a groundwater-fed minerotrophic
    fen at those coordinates.
  snapshot_sha256: 7036206d3eef93b192d788d3ad3628c49e2a4ad50481fc3a22753bf93b43bfbe
  accessed_at: '2026-12-17T10:30:35.486762Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2016.42
  locator: Materials and methods, peat soil microcosms and chemical analysis
  summary: Hausmann and colleagues used fresh peat soil collected at 10–20 cm depth
    at Schlöppnerbrunnen II in Germany. They divided September 2010 peat from a box
    core among laboratory vessels before homogenization. The study crossed five organic
    substrates and a no-added-substrate control with sulfate addition or no added
    sulfate. The design included three vessels per combination and 36 vessels in total.
    The investigators repeatedly measured sulfate through day 49 and collected material
    for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate vessel
    was lost after day 43. Its day-43 community sample was analyzed alongside the
    other two day-50 samples.
  snapshot_sha256: c30d8208f7179cfc4a9ba5e71730ca95b567d053faa9f1e28f8340eda5788bb3
  accessed_at: '2026-12-17T10:30:35.486762Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2016.42
  locator: Figure 1 and Results, substrate-specific sulfate turnover
  summary: At the final sulfate sampling visit (day 49), Figure 1 shows the two remaining
    butyrate vessels at approximately 160–170 nmol per cm³ fresh peat per day. The
    three formate vessels span approximately 10–105 in the same units. These are estimates
    from the slopes of fitted sulfate concentration curves, corrected against sulfate-amended
    peat with no added organic substrate.
  snapshot_sha256: c30d8208f7179cfc4a9ba5e71730ca95b567d053faa9f1e28f8340eda5788bb3
  accessed_at: '2026-12-17T10:30:35.486762Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2016.42
  locator: Figure 2, Results on abundant and rare groups, and statistical analysis
  summary: Depending on which of butyrate, propionate or lactate was added, five to
    eleven initially rare microbial groups responded positively to supplemental sulfate.
    With formate or acetate, the authors detected no significant sulfate-responsive
    groups. The comparison used relative ribosomal RNA or relative genome abundance
    and required significant effects of sulfate, organic substrate and time under
    the authors’ false-discovery-rate criterion (adjusted P < 0.05).
  snapshot_sha256: c30d8208f7179cfc4a9ba5e71730ca95b567d053faa9f1e28f8340eda5788bb3
  accessed_at: '2026-12-17T10:30:35.486762Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2016.42
  locator: Supplementary Methods, soil sampling site, microcosm sampling and statistical
    analysis (pp. 1 and 3)
  summary: The study crossed five organic substrates and a no-added-substrate control
    with sulfate addition or no added sulfate. The design included three vessels per
    combination and 36 vessels in total. The investigators repeatedly measured sulfate
    through day 49 and collected material for community measurements on days 5, 26
    and 50. One sulfate-plus-butyrate vessel was lost after day 43. Its day-43 community
    sample was analyzed alongside the other two day-50 samples. Results reports terminal
    means of 174 with butyrate and 16 with formate. The three final formate trajectories
    in Figure 1 do not average to 16. The graph gives the visible ranges for vessels
    with final sulfate samples. The study reports no pairwise test for those ranges.
    To convert concentration to a fresh-peat-volume rate, the authors used 78% water
    content from a separate 2013 core and a published bulk density.
  snapshot_sha256: dbed3ba0a621503a3098015956235c40c51e6716cb7c2a1974c528214f4fe926
  accessed_at: '2026-12-17T10:30:35.486762Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1029/2008JG000853
  locator: Methods section 2.1, location, soil and groundwater, Figure 1
  summary: Reiche and colleagues identify the Schlöppnerbrunnen site in the Lehstenbach
    catchment as an acidic minerotrophic fen on granite, with groundwater flowing
    through its peat. Their site coordinates coincide to within a second of arc with
    the site reported by Hausmann and colleagues.
  snapshot_sha256: aa4b587cd875667a420cc2663bf12697181191e8cae03105c761411e7cfd56b7
  accessed_at: '2026-12-17T10:30:35.486762Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/fen_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/schloeppnerbrunnen-fen-peat-sulfate-turnover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/schloeppnerbrunnen-fen-peat-sulfate-turnover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/schloeppnerbrunnen-fen-peat-sulfate-turnover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Substrate-specific sulfate turnover and the response of initially rare peat
    microorganisms
  outcome: supported
  summary: Hausmann and colleagues used fresh peat soil collected at 10–20 cm depth
    at Schlöppnerbrunnen II in Germany. They divided September 2010 peat from a box
    core among laboratory vessels before homogenization. The study crossed five organic
    substrates and a no-added-substrate control with sulfate addition or no added
    sulfate. The design included three vessels per combination and 36 vessels in total.
    The investigators repeatedly measured sulfate through day 49 and collected material
    for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate vessel
    was lost after day 43. Its day-43 community sample was analyzed alongside the
    other two day-50 samples. At the final sulfate sampling visit (day 49), Figure
    1 shows the two remaining butyrate vessels at approximately 160–170 nmol per cm³
    fresh peat per day. The three formate vessels span approximately 10–105 in the
    same units. These are estimates from the slopes of fitted sulfate concentration
    curves, corrected against sulfate-amended peat with no added organic substrate.
    Depending on which of butyrate, propionate or lactate was added, five to eleven
    initially rare microbial groups responded positively to supplemental sulfate.
    With formate or acetate, the authors detected no significant sulfate-responsive
    groups. The comparison used relative ribosomal RNA or relative genome abundance
    and required significant effects of sulfate, organic substrate and time under
    the authors’ false-discovery-rate criterion (adjusted P < 0.05).
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: schloeppnerbrunnen-fen-peat-sulfate-turnover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled fen peat experiment links organic substrates to sulfate turnover
    and community response
  description: Hausmann and colleagues used fresh peat soil collected at 10–20 cm
    depth at Schlöppnerbrunnen II in Germany. They divided September 2010 peat from
    a box core among laboratory vessels before homogenization. The study crossed five
    organic substrates and a no-added-substrate control with sulfate addition or no
    added sulfate. The design included three vessels per combination and 36 vessels
    in total. The investigators repeatedly measured sulfate through day 49 and collected
    material for community measurements on days 5, 26 and 50. One sulfate-plus-butyrate
    vessel was lost after day 43. Its day-43 community sample was analyzed alongside
    the other two day-50 samples. At the final sulfate sampling visit (day 49), Figure
    1 shows the two remaining butyrate vessels at approximately 160–170 nmol per cm³
    fresh peat per day. The three formate vessels span approximately 10–105 in the
    same units. These are estimates from the slopes of fitted sulfate concentration
    curves, corrected against sulfate-amended peat with no added organic substrate.
    Depending on which of butyrate, propionate or lactate was added, five to eleven
    initially rare microbial groups responded positively to supplemental sulfate.
    With formate or acetate, the authors detected no significant sulfate-responsive
    groups. The comparison used relative ribosomal RNA or relative genome abundance
    and required significant effects of sulfate, organic substrate and time under
    the authors’ false-discovery-rate criterion (adjusted P < 0.05).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add controlled comparisons of net sulfate turnover and microbial community
    responses in Schlöppnerbrunnen fen peat.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing three graphs and their history.
  - Keep fresh peat volume, fitted turnover, vessel replication and dates explicit.
    Attribute community responses only to the observed relative-abundance measurements.
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Authoritative study graph
limitations:
- Replication was at the incubation-vessel level within one field site. A divergent
  propionate-plus-sulfate vessel was excluded from the statistical analyses of community
  abundance. The formate group also showed variation among vessels.
- Results reports terminal means of 174 with butyrate and 16 with formate. The three
  final formate trajectories in Figure 1 do not average to 16. The graph gives the
  visible ranges for vessels with final sulfate samples. The study reports no pairwise
  test for those ranges. To convert concentration to a fresh-peat-volume rate, the
  authors used 78% water content from a separate 2013 core and a published bulk density.
- The community response counts are based on relative abundance measurements. They
  do not assign sulfate reduction to each responsive group. Methane was measured in
  a separate 27-day experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T133413Z-kiersche-wiede-fen-peat-inundation
  relationship: follows_up
```
