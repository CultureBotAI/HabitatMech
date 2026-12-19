# Drawdown timing and microbial biomass carbon in Dongting lakeshore wetland soil

- Review: 20261219T193744Z-dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T19:35:36.394364Z
- Finished UTC: 2026-12-19T19:37:44.644837Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Earlier withdrawal of prepared Dongting lakeshore soil from seasonal inundation increased measured microbial biomass carbon and the aggregate bacterial marker signal. The three withdrawal groups also differed in soil organic matter and moisture at the March harvest. Both were lowest in the intermediate group.

## Scope And Provenance

Methods §2.2 and Figure 2. Wu et al. collected 5–25 cm soil from a seasonally flooded shallow on the Dongting Lake margin in February 2013. They air-dried, sieved and mixed this bulk collection, divided it among nine containers, and added fresh soil from the same site at the surface. The containers experienced seasonal flooding near the collection site. Three were selected at random on each of October 8, October 28 and November 17 and transferred to an emerged part of the shore about 200 m away. These dates advanced exposure by 40, 20 and 0 days, respectively. On March 25, 2014 the authors sampled the 5–15 cm layer in each container.

Selection: GOLD ecosystem 7286 identifies the wetland zone of lakeshore soil. Sections 2.1–2.2 locate the collection on a vegetated, seasonally inundated Dongting Lake shallow at 29°14′10″ N, 113°04′14″ E. Figure 2 documents the submerged and emerged phases on the shore. This is a separate field example of the habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d52a11c55e913331791c656b3c6db6ee410937e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |

## Scientific And Domain Assessments

### Drawdown timing and microbial biomass carbon in Dongting lakeshore wetland soil

evidence: supported. Targets: habitatmech:GOLD.b449dc6329.

Methods §§2.4 and 2.6, Results §3.2 and Figure 4. With exposure advanced by 0, 20 and 40 days, microbial biomass carbon in the soil was approximately 770, 1,010 and 1,260 µg C/g, respectively. These are visually estimated group means from the fumigation–extraction assay, with three containers per group. Tukey letters a, b and c distinguish all three groups at P&lt;0.05. Results §3.2 and Figure 4. At the same endpoint the aggregate bacterial 16S rRNA gene signal was approximately 2.5, 3.2 and 4.0 billion copies/g soil under the 0-, 20- and 40-day advances, respectively. Tukey letters a, b and c distinguish the three means at P&lt;0.05. The measurement quantifies marker copies in each soil sample. Methods §2.3, Results §3.1 and Figure 3. Loss-on-ignition soil organic matter was approximately 11%, 9% and 13% at the March harvest after the 0-, 20- and 40-day advances, respectively. The three means carry different Tukey letters (P&lt;0.05). Organic matter was lowest at the intermediate withdrawal date. Results §3.1 and Figure 3. Gravimetric soil moisture at the common harvest was approximately 21%, 19% and 23% after the 0-, 20- and 40-day advances, respectively. The three means carry different Tukey letters (P&lt;0.05). Moisture was lowest at the intermediate withdrawal date and highest after the earliest withdrawal.

## Findings

### F1: Earlier drawdown in Dongting shore soil lacks an evidence link to measured microbial biomass

minor / open / confirmed; issue key: dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass.

The four previous graphs cover distinct Poyang, Upper Klamath and Okeechobee experiments. Wu et al. measured biomass carbon after three assigned dates of withdrawal from seasonal flooding.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Dongting drawdown comparison for microbial biomass carbon, bacterial marker abundance, soil organic matter and soil moisture.

- Retain the four prior graphs, source attestation and all previous history.
- Separate field shore origin from preparation and assign three containers per withdrawal date.
- Check the figure-based microbial and soil measurements against their individual treatment letters and axes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_zone.yaml; GOLD ecosystem 7286 and habitat definition | supports | GOLD ecosystem 7286 identifies the wetland zone of lakeshore soil. Sections 2.1–2.2 locate the collection on a vegetated, seasonally inundated Dongting Lake shallow at 29°14′10″ N, 113°04′14″ E. Figure 2 documents the submerged and emerged phases on the shore. This is a separate field example of the habitat. |
| E2 | doi:10.1016/j.ecolind.2015.01.041; Methods §§2.1–2.2 and Figure 2, pp. 129–132 | supports | Methods §2.2 and Figure 2. Wu et al. collected 5–25 cm soil from a seasonally flooded shallow on the Dongting Lake margin in February 2013. They air-dried, sieved and mixed this bulk collection, divided it among nine containers, and added fresh soil from the same site at the surface. The containers experienced seasonal flooding near the collection site. Three were selected at random on each of October 8, October 28 and November 17 and transferred to an emerged part of the shore about 200 m away. These dates advanced exposure by 40, 20 and 0 days, respectively. On March 25, 2014 the authors sampled the 5–15 cm layer in each container. |
| E3 | doi:10.1016/j.ecolind.2015.01.041; Methods §§2.4 and 2.6, Results §3.2 and Figure 4, p. 134 | supports | Methods §§2.4 and 2.6, Results §3.2 and Figure 4. With exposure advanced by 0, 20 and 40 days, microbial biomass carbon in the soil was approximately 770, 1,010 and 1,260 µg C/g, respectively. These are visually estimated group means from the fumigation–extraction assay, with three containers per group. Tukey letters a, b and c distinguish all three groups at P&lt;0.05. Results §3.2 and Figure 4. At the same endpoint the aggregate bacterial 16S rRNA gene signal was approximately 2.5, 3.2 and 4.0 billion copies/g soil under the 0-, 20- and 40-day advances, respectively. Tukey letters a, b and c distinguish the three means at P&lt;0.05. The measurement quantifies marker copies in each soil sample. |
| E4 | doi:10.1016/j.ecolind.2015.01.041; Methods §2.3, Results §3.1 and Figure 3, p. 133 | supports | Methods §2.3, Results §3.1 and Figure 3. Loss-on-ignition soil organic matter was approximately 11%, 9% and 13% at the March harvest after the 0-, 20- and 40-day advances, respectively. The three means carry different Tukey letters (P&lt;0.05). Organic matter was lowest at the intermediate withdrawal date. Results §3.1 and Figure 3. Gravimetric soil moisture at the common harvest was approximately 21%, 19% and 23% after the 0-, 20- and 40-day advances, respectively. The three means carry different Tukey letters (P&lt;0.05). Moisture was lowest at the intermediate withdrawal date and highest after the earliest withdrawal. |
| E5 | reviews/structured/20261219T170140Z-poyang-wetland-soil-submergence-and-bacterial-community/review.yaml; Hao Poyang wetland experiment and retained owner | supports | The previous Poyang review covered a distinct submergence experiment on wetland soil. |

## Limits And Additional Notes

- Nine containers received soil from one mixed field collection. The treatment replicates represent three containers per date at one locality and season.
- The field soil was air-dried, sieved, homogenized and capped with fresh material. The initially sampled 5–25 cm layer and final 5–15 cm layer of the reconstructed soil have different physical contexts.
- Relocation changed the date and duration of exposure to conditions on the emerged shore. The experiment did not isolate oxygen, temperature, final water content or a direct dam effect.
- Figures 3–4 plot means and show error bars without specifying the dispersion statistic. Individual values and exact numerical means were unavailable in the original. The MBC axis gives µg C/g.
- Microbial biomass carbon is an extraction-based estimate. The separate bacterial marker counts copies. Respiration, carbon flux and microbial mediation of the soil organic matter differences were not measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T193744Z-dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Drawdown timing and microbial biomass carbon in Dongting lakeshore wetland
  soil
started_at: '2026-12-19T19:35:36.394364Z'
finished_at: '2026-12-19T19:37:44.644837Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read and calibrated the plotted means and compared the material,
    timing and statistical groups with an independent reading of the original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Earlier withdrawal of prepared Dongting lakeshore soil from seasonal inundation
  increased measured microbial biomass carbon and the aggregate bacterial marker signal.
  The three withdrawal groups also differed in soil organic matter and moisture at
  the March harvest. Both were lowest in the intermediate group.
source:
  git_revision: d52a11c55e913331791c656b3c6db6ee410937e0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: fc321bda6a70f6bf5d8e07bcccb56b365a22a99571e06bb83e8c987582faedaf
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T170140Z-poyang-wetland-soil-submergence-and-bacterial-community/review.yaml
    sha256: 78667f5bd11d738bce0f7a4e4559146f5c1ae93c72c55c24843bb48eeff6c682
    role: context
targets:
- target_id: habitatmech:GOLD.b449dc6329
  label: lakeshore wetland zone soil
  path: data/habitats/terrestrial/wetland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
scope:
  description: Methods §2.2 and Figure 2. Wu et al. collected 5–25 cm soil from a
    seasonally flooded shallow on the Dongting Lake margin in February 2013. They
    air-dried, sieved and mixed this bulk collection, divided it among nine containers,
    and added fresh soil from the same site at the surface. The containers experienced
    seasonal flooding near the collection site. Three were selected at random on each
    of October 8, October 28 and November 17 and transferred to an emerged part of
    the shore about 200 m away. These dates advanced exposure by 40, 20 and 0 days,
    respectively. On March 25, 2014 the authors sampled the 5–15 cm layer in each
    container.
  selection: GOLD ecosystem 7286 identifies the wetland zone of lakeshore soil. Sections
    2.1–2.2 locate the collection on a vegetated, seasonally inundated Dongting Lake
    shallow at 29°14′10″ N, 113°04′14″ E. Figure 2 documents the submerged and emerged
    phases on the shore. This is a separate field example of the habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_zone.yaml
  locator: GOLD ecosystem 7286 and habitat definition
  summary: GOLD ecosystem 7286 identifies the wetland zone of lakeshore soil. Sections
    2.1–2.2 locate the collection on a vegetated, seasonally inundated Dongting Lake
    shallow at 29°14′10″ N, 113°04′14″ E. Figure 2 documents the submerged and emerged
    phases on the shore. This is a separate field example of the habitat.
  snapshot_sha256: fc321bda6a70f6bf5d8e07bcccb56b365a22a99571e06bb83e8c987582faedaf
  accessed_at: '2026-12-19T19:37:44.644837Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1016/j.ecolind.2015.01.041
  locator: Methods §§2.1–2.2 and Figure 2, pp. 129–132
  summary: Methods §2.2 and Figure 2. Wu et al. collected 5–25 cm soil from a seasonally
    flooded shallow on the Dongting Lake margin in February 2013. They air-dried,
    sieved and mixed this bulk collection, divided it among nine containers, and added
    fresh soil from the same site at the surface. The containers experienced seasonal
    flooding near the collection site. Three were selected at random on each of October
    8, October 28 and November 17 and transferred to an emerged part of the shore
    about 200 m away. These dates advanced exposure by 40, 20 and 0 days, respectively.
    On March 25, 2014 the authors sampled the 5–15 cm layer in each container.
  snapshot_sha256: 4278c32089a9e38c43c2f094f0a8e84feaa1e84377410c2c0d3f43ac2763d46e
  accessed_at: '2026-12-19T19:37:44.644837Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1016/j.ecolind.2015.01.041
  locator: Methods §§2.4 and 2.6, Results §3.2 and Figure 4, p. 134
  summary: Methods §§2.4 and 2.6, Results §3.2 and Figure 4. With exposure advanced
    by 0, 20 and 40 days, microbial biomass carbon in the soil was approximately 770,
    1,010 and 1,260 µg C/g, respectively. These are visually estimated group means
    from the fumigation–extraction assay, with three containers per group. Tukey letters
    a, b and c distinguish all three groups at P<0.05. Results §3.2 and Figure 4.
    At the same endpoint the aggregate bacterial 16S rRNA gene signal was approximately
    2.5, 3.2 and 4.0 billion copies/g soil under the 0-, 20- and 40-day advances,
    respectively. Tukey letters a, b and c distinguish the three means at P<0.05.
    The measurement quantifies marker copies in each soil sample.
  snapshot_sha256: 4278c32089a9e38c43c2f094f0a8e84feaa1e84377410c2c0d3f43ac2763d46e
  accessed_at: '2026-12-19T19:37:44.644837Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.1016/j.ecolind.2015.01.041
  locator: Methods §2.3, Results §3.1 and Figure 3, p. 133
  summary: Methods §2.3, Results §3.1 and Figure 3. Loss-on-ignition soil organic
    matter was approximately 11%, 9% and 13% at the March harvest after the 0-, 20-
    and 40-day advances, respectively. The three means carry different Tukey letters
    (P<0.05). Organic matter was lowest at the intermediate withdrawal date. Results
    §3.1 and Figure 3. Gravimetric soil moisture at the common harvest was approximately
    21%, 19% and 23% after the 0-, 20- and 40-day advances, respectively. The three
    means carry different Tukey letters (P<0.05). Moisture was lowest at the intermediate
    withdrawal date and highest after the earliest withdrawal.
  snapshot_sha256: 4278c32089a9e38c43c2f094f0a8e84feaa1e84377410c2c0d3f43ac2763d46e
  accessed_at: '2026-12-19T19:37:44.644837Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261219T170140Z-poyang-wetland-soil-submergence-and-bacterial-community/review.yaml
  locator: Hao Poyang wetland experiment and retained owner
  summary: The previous Poyang review covered a distinct submergence experiment on
    wetland soil.
  snapshot_sha256: 78667f5bd11d738bce0f7a4e4559146f5c1ae93c72c55c24843bb48eeff6c682
  accessed_at: '2026-12-19T19:37:44.644837Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edmonton-wall/.temp/dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Drawdown timing and microbial biomass carbon in Dongting lakeshore wetland
    soil
  outcome: supported
  summary: Methods §§2.4 and 2.6, Results §3.2 and Figure 4. With exposure advanced
    by 0, 20 and 40 days, microbial biomass carbon in the soil was approximately 770,
    1,010 and 1,260 µg C/g, respectively. These are visually estimated group means
    from the fumigation–extraction assay, with three containers per group. Tukey letters
    a, b and c distinguish all three groups at P<0.05. Results §3.2 and Figure 4.
    At the same endpoint the aggregate bacterial 16S rRNA gene signal was approximately
    2.5, 3.2 and 4.0 billion copies/g soil under the 0-, 20- and 40-day advances,
    respectively. Tukey letters a, b and c distinguish the three means at P<0.05.
    The measurement quantifies marker copies in each soil sample. Methods §2.3, Results
    §3.1 and Figure 3. Loss-on-ignition soil organic matter was approximately 11%,
    9% and 13% at the March harvest after the 0-, 20- and 40-day advances, respectively.
    The three means carry different Tukey letters (P<0.05). Organic matter was lowest
    at the intermediate withdrawal date. Results §3.1 and Figure 3. Gravimetric soil
    moisture at the common harvest was approximately 21%, 19% and 23% after the 0-,
    20- and 40-day advances, respectively. The three means carry different Tukey letters
    (P<0.05). Moisture was lowest at the intermediate withdrawal date and highest
    after the earliest withdrawal.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: dongting-lakeshore-wetland-soil-drawdown-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Earlier drawdown in Dongting shore soil lacks an evidence link to measured
    microbial biomass
  description: The four previous graphs cover distinct Poyang, Upper Klamath and Okeechobee
    experiments. Wu et al. measured biomass carbon after three assigned dates of withdrawal
    from seasonal flooding.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Dongting drawdown comparison for microbial biomass carbon,
    bacterial marker abundance, soil organic matter and soil moisture.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the four prior graphs, source attestation and all previous history.
  - Separate field shore origin from preparation and assign three containers per withdrawal
    date.
  - Check the figure-based microbial and soil measurements against their individual
    treatment letters and axes.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- Nine containers received soil from one mixed field collection. The treatment replicates
  represent three containers per date at one locality and season.
- The field soil was air-dried, sieved, homogenized and capped with fresh material.
  The initially sampled 5–25 cm layer and final 5–15 cm layer of the reconstructed
  soil have different physical contexts.
- Relocation changed the date and duration of exposure to conditions on the emerged
  shore. The experiment did not isolate oxygen, temperature, final water content or
  a direct dam effect.
- Figures 3–4 plot means and show error bars without specifying the dispersion statistic.
  Individual values and exact numerical means were unavailable in the original. The
  MBC axis gives µg C/g.
- Microbial biomass carbon is an extraction-based estimate. The separate bacterial
  marker counts copies. Respiration, carbon flux and microbial mediation of the soil
  organic matter differences were not measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T170140Z-poyang-wetland-soil-submergence-and-bacterial-community
  relationship: The previous Poyang review covered a distinct submergence experiment
    on wetland soil.
```
