# Winter grazing and pore space in Tussock Creek pasture soil

- Review: 20261218T162450Z-tussock-creek-pasture-agricultural-soil-winter-sheep-treading
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:23:03.944446Z
- Finished UTC: 2026-12-18T16:24:50.698047Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Intensive winter grazing reduced the soil volume occupied by pores wider than 30 µm at 0–5 cm in 1994. In 1995 the trial found no significant macroporosity difference at any of the three depths. The smaller 1995 contrast in pores wider than 300 µm used a different size threshold.

## Scope And Provenance

Winter grazing contrasts on a single Southland agricultural pasture.

Selection: The GOLD path specifies soil on pasture used as agricultural land. The experiment sampled soil cores in a long-established managed sheep pasture. The three prior graphs concern separate studies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 26dc960d6645dce7b75ecf3da0ce301b61c9aae9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |

## Scientific And Domain Assessments

### Winter grazing and pore space in Tussock Creek pasture soil

evidence: supported. Targets: habitatmech:GOLD.b43776b642.

The trial used a Pukemutu silt loam under ryegrass and white clover at Tussock Creek, Southland, New Zealand. Sheep pasture had occupied the site for at least ten years. In a randomized split-plot trial, three main plots per winter grazing treatment received either 1,800 sheep per hectare for 24 hours or no sheep during that period in each winter from 1993 to 1995. All plots were grazed during the rest of the year. Three weeks after the 1994 treatment, pores wider than 30 µm occupied 16.4% of soil volume without winter grazing and 12.1% under intensive grazing at 0–5 cm (P &lt; 0.05). At 5–10 cm the means were 10.3% and 9.4% (Table 2 marks P &lt; 0.10). At 10–15 cm both means were 10.2%. In August 1995 the nil and intensive winter grazing means for pores wider than 30 µm were 18.0% and 14.0% at 0–5 cm, 14.6% and 13.6% at 5–10 cm, and 12.0% and 11.2% at 10–15 cm. Table 5 reports all three contrasts as nonsignificant. At 5–10 cm in August 1995 the volume fraction of pores wider than 300 µm was 8.9% in the nil treatment and 7.8% under intensive winter grazing (standard error of the difference 0.3 percentage points, P &lt; 0.10). Spring 1994 pasture dry matter production was 21% lower after intensive winter grazing than in the nil treatment (P &lt; 0.10). The authors reported recovery over summer and no significant treatment difference in spring 1995.

## Findings

### F1: A winter grazing trial measured different pore-space responses in two consecutive years

minor / open / confirmed; issue key: tussock-creek-pasture-agricultural-soil-winter-sheep-treading.

The trial used a Pukemutu silt loam under ryegrass and white clover at Tussock Creek, Southland, New Zealand. Sheep pasture had occupied the site for at least ten years. In a randomized split-plot trial, three main plots per winter grazing treatment received either 1,800 sheep per hectare for 24 hours or no sheep during that period in each winter from 1993 to 1995. All plots were grazed during the rest of the year. Three weeks after the 1994 treatment, pores wider than 30 µm occupied 16.4% of soil volume without winter grazing and 12.1% under intensive grazing at 0–5 cm (P &lt; 0.05). At 5–10 cm the means were 10.3% and 9.4% (Table 2 marks P &lt; 0.10). At 10–15 cm both means were 10.2%. In August 1995 the nil and intensive winter grazing means for pores wider than 30 µm were 18.0% and 14.0% at 0–5 cm, 14.6% and 13.6% at 5–10 cm, and 12.0% and 11.2% at 10–15 cm. Table 5 reports all three contrasts as nonsignificant. At 5–10 cm in August 1995 the volume fraction of pores wider than 300 µm was 8.9% in the nil treatment and 7.8% under intensive winter grazing (standard error of the difference 0.3 percentage points, P &lt; 0.10). Spring 1994 pasture dry matter production was 21% lower after intensive winter grazing than in the nil treatment (P &lt; 0.10). The authors reported recovery over summer and no significant treatment difference in spring 1995.

## Recommended Actions And Acceptance Checks

### ACT1

Add the treatment, depth and year contrasts from the Tussock Creek field trial.

- Confirm site and native pasture-soil habitat identity.
- Compare both sampling years by depth, pore-size cutoff and table-specific threshold.
- Check the separate spring production comparison and preserve all three prior graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml; Native identity and source attestation | supports | The GOLD path specifies soil on pasture used as agricultural land. The experiment sampled soil cores in a long-established managed sheep pasture. The three prior graphs concern separate studies. |
| E2 | https://doi.org/10.1080/00288233.1999.9513399; Site and field design, pp. 494–495 | supports | The trial used a Pukemutu silt loam under ryegrass and white clover at Tussock Creek, Southland, New Zealand. Sheep pasture had occupied the site for at least ten years. |
| E3 | https://doi.org/10.1080/00288233.1999.9513399; Field design and Table 1, pp. 494–495 | supports | In a randomized split-plot trial, three main plots per winter grazing treatment received either 1,800 sheep per hectare for 24 hours or no sheep during that period in each winter from 1993 to 1995. All plots were grazed during the rest of the year. |
| E4 | https://doi.org/10.1080/00288233.1999.9513399; Table 2 and Results, pp. 495–496 | supports | Three weeks after the 1994 treatment, pores wider than 30 µm occupied 16.4% of soil volume without winter grazing and 12.1% under intensive grazing at 0–5 cm (P &lt; 0.05). At 5–10 cm the means were 10.3% and 9.4% (Table 2 marks P &lt; 0.10). At 10–15 cm both means were 10.2%. |
| E5 | https://doi.org/10.1080/00288233.1999.9513399; Table 5, p. 497 | supports | In August 1995 the nil and intensive winter grazing means for pores wider than 30 µm were 18.0% and 14.0% at 0–5 cm, 14.6% and 13.6% at 5–10 cm, and 12.0% and 11.2% at 10–15 cm. Table 5 reports all three contrasts as nonsignificant. |
| E6 | https://doi.org/10.1080/00288233.1999.9513399; Table 4, p. 497 | supports | At 5–10 cm in August 1995 the volume fraction of pores wider than 300 µm was 8.9% in the nil treatment and 7.8% under intensive winter grazing (standard error of the difference 0.3 percentage points, P &lt; 0.10). |
| E7 | https://doi.org/10.1080/00288233.1999.9513399; Figure 2 and seasonal production results, p. 497 | supports | Spring 1994 pasture dry matter production was 21% lower after intensive winter grazing than in the nil treatment (P &lt; 0.10). The authors reported recovery over summer and no significant treatment difference in spring 1995. |

## Limits And Additional Notes

- Three independent main-plot replicates per winter treatment at one site. The three subplots per main plot are nested subsamples for these grazing comparisons.
- The 1994 results prose calls both upper depth contrasts significant at P &lt; 0.05. Table 2 marks the 5–10 cm comparison with one star (P &lt; 0.10). The graph uses the table-specific threshold.
- The authors measured pasture production separately. The experiment did not establish how much of the difference in pasture production was mediated by changes in soil pore space.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T162450Z-tussock-creek-pasture-agricultural-soil-winter-sheep-treading
kind: record
repository: CultureBotAI/HabitatMech
title: Winter grazing and pore space in Tussock Creek pasture soil
started_at: '2026-12-18T16:23:03.944446Z'
finished_at: '2026-12-18T16:24:50.698047Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the randomized field design, depth bands, pore-size
    thresholds, volume units, significance symbols and separate pasture production
    data against the original publication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Intensive winter grazing reduced the soil volume occupied by pores wider
  than 30 µm at 0–5 cm in 1994. In 1995 the trial found no significant macroporosity
  difference at any of the three depths. The smaller 1995 contrast in pores wider
  than 300 µm used a different size threshold.
source:
  git_revision: 26dc960d6645dce7b75ecf3da0ce301b61c9aae9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: 7e0fa80dd98afd980477a96e8b8a3ac2152d126d1d5d613c5bf33b775deb5e5e
    role: target
  - path: reviews/structured/20261217T120904Z-bulls-pasture-soil-co2-and-microbial-biomass/review.yaml
    sha256: 830da197b1b8e5cf70d22752bdde208620d131661d01bb171648e9c4651cdb20
    role: context
targets:
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
scope:
  description: Winter grazing contrasts on a single Southland agricultural pasture.
  selection: The GOLD path specifies soil on pasture used as agricultural land. The
    experiment sampled soil cores in a long-established managed sheep pasture. The
    three prior graphs concern separate studies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b43776b642
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  locator: Native identity and source attestation
  summary: The GOLD path specifies soil on pasture used as agricultural land. The
    experiment sampled soil cores in a long-established managed sheep pasture. The
    three prior graphs concern separate studies.
  snapshot_sha256: 7e0fa80dd98afd980477a96e8b8a3ac2152d126d1d5d613c5bf33b775deb5e5e
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.1999.9513399
  locator: Site and field design, pp. 494–495
  summary: The trial used a Pukemutu silt loam under ryegrass and white clover at
    Tussock Creek, Southland, New Zealand. Sheep pasture had occupied the site for
    at least ten years.
  snapshot_sha256: ca08964444c2ef2ca8c42e173f7a7a2b2c8bc76cb98897bfe9c4bfc877ae4029
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.1999.9513399
  locator: Field design and Table 1, pp. 494–495
  summary: In a randomized split-plot trial, three main plots per winter grazing treatment
    received either 1,800 sheep per hectare for 24 hours or no sheep during that period
    in each winter from 1993 to 1995. All plots were grazed during the rest of the
    year.
  snapshot_sha256: ca08964444c2ef2ca8c42e173f7a7a2b2c8bc76cb98897bfe9c4bfc877ae4029
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.1999.9513399
  locator: Table 2 and Results, pp. 495–496
  summary: Three weeks after the 1994 treatment, pores wider than 30 µm occupied 16.4%
    of soil volume without winter grazing and 12.1% under intensive grazing at 0–5
    cm (P < 0.05). At 5–10 cm the means were 10.3% and 9.4% (Table 2 marks P < 0.10).
    At 10–15 cm both means were 10.2%.
  snapshot_sha256: ca08964444c2ef2ca8c42e173f7a7a2b2c8bc76cb98897bfe9c4bfc877ae4029
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.1999.9513399
  locator: Table 5, p. 497
  summary: In August 1995 the nil and intensive winter grazing means for pores wider
    than 30 µm were 18.0% and 14.0% at 0–5 cm, 14.6% and 13.6% at 5–10 cm, and 12.0%
    and 11.2% at 10–15 cm. Table 5 reports all three contrasts as nonsignificant.
  snapshot_sha256: ca08964444c2ef2ca8c42e173f7a7a2b2c8bc76cb98897bfe9c4bfc877ae4029
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.1999.9513399
  locator: Table 4, p. 497
  summary: At 5–10 cm in August 1995 the volume fraction of pores wider than 300 µm
    was 8.9% in the nil treatment and 7.8% under intensive winter grazing (standard
    error of the difference 0.3 percentage points, P < 0.10).
  snapshot_sha256: ca08964444c2ef2ca8c42e173f7a7a2b2c8bc76cb98897bfe9c4bfc877ae4029
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1080/00288233.1999.9513399
  locator: Figure 2 and seasonal production results, p. 497
  summary: Spring 1994 pasture dry matter production was 21% lower after intensive
    winter grazing than in the nil treatment (P < 0.10). The authors reported recovery
    over summer and no significant treatment difference in spring 1995.
  snapshot_sha256: ca08964444c2ef2ca8c42e173f7a7a2b2c8bc76cb98897bfe9c4bfc877ae4029
  accessed_at: '2026-12-18T16:24:50.698047Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tussock-creek-pasture-agricultural-soil-winter-sheep-treading/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tussock-creek-pasture-agricultural-soil-winter-sheep-treading/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tussock-creek-pasture-agricultural-soil-winter-sheep-treading/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Winter grazing and pore space in Tussock Creek pasture soil
  outcome: supported
  summary: The trial used a Pukemutu silt loam under ryegrass and white clover at
    Tussock Creek, Southland, New Zealand. Sheep pasture had occupied the site for
    at least ten years. In a randomized split-plot trial, three main plots per winter
    grazing treatment received either 1,800 sheep per hectare for 24 hours or no sheep
    during that period in each winter from 1993 to 1995. All plots were grazed during
    the rest of the year. Three weeks after the 1994 treatment, pores wider than 30
    µm occupied 16.4% of soil volume without winter grazing and 12.1% under intensive
    grazing at 0–5 cm (P < 0.05). At 5–10 cm the means were 10.3% and 9.4% (Table
    2 marks P < 0.10). At 10–15 cm both means were 10.2%. In August 1995 the nil and
    intensive winter grazing means for pores wider than 30 µm were 18.0% and 14.0%
    at 0–5 cm, 14.6% and 13.6% at 5–10 cm, and 12.0% and 11.2% at 10–15 cm. Table
    5 reports all three contrasts as nonsignificant. At 5–10 cm in August 1995 the
    volume fraction of pores wider than 300 µm was 8.9% in the nil treatment and 7.8%
    under intensive winter grazing (standard error of the difference 0.3 percentage
    points, P < 0.10). Spring 1994 pasture dry matter production was 21% lower after
    intensive winter grazing than in the nil treatment (P < 0.10). The authors reported
    recovery over summer and no significant treatment difference in spring 1995.
  target_ids:
  - habitatmech:GOLD.b43776b642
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
  issue_key: tussock-creek-pasture-agricultural-soil-winter-sheep-treading
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A winter grazing trial measured different pore-space responses in two consecutive
    years
  description: The trial used a Pukemutu silt loam under ryegrass and white clover
    at Tussock Creek, Southland, New Zealand. Sheep pasture had occupied the site
    for at least ten years. In a randomized split-plot trial, three main plots per
    winter grazing treatment received either 1,800 sheep per hectare for 24 hours
    or no sheep during that period in each winter from 1993 to 1995. All plots were
    grazed during the rest of the year. Three weeks after the 1994 treatment, pores
    wider than 30 µm occupied 16.4% of soil volume without winter grazing and 12.1%
    under intensive grazing at 0–5 cm (P < 0.05). At 5–10 cm the means were 10.3%
    and 9.4% (Table 2 marks P < 0.10). At 10–15 cm both means were 10.2%. In August
    1995 the nil and intensive winter grazing means for pores wider than 30 µm were
    18.0% and 14.0% at 0–5 cm, 14.6% and 13.6% at 5–10 cm, and 12.0% and 11.2% at
    10–15 cm. Table 5 reports all three contrasts as nonsignificant. At 5–10 cm in
    August 1995 the volume fraction of pores wider than 300 µm was 8.9% in the nil
    treatment and 7.8% under intensive winter grazing (standard error of the difference
    0.3 percentage points, P < 0.10). Spring 1994 pasture dry matter production was
    21% lower after intensive winter grazing than in the nil treatment (P < 0.10).
    The authors reported recovery over summer and no significant treatment difference
    in spring 1995.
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
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the treatment, depth and year contrasts from the Tussock Creek
    field trial.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm site and native pasture-soil habitat identity.
  - Compare both sampling years by depth, pore-size cutoff and table-specific threshold.
  - Check the separate spring production comparison and preserve all three prior graphs.
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
limitations:
- Three independent main-plot replicates per winter treatment at one site. The three
  subplots per main plot are nested subsamples for these grazing comparisons.
- The 1994 results prose calls both upper depth contrasts significant at P < 0.05.
  Table 2 marks the 5–10 cm comparison with one star (P < 0.10). The graph uses the
  table-specific threshold.
- The authors measured pasture production separately. The experiment did not establish
  how much of the difference in pasture production was mediated by changes in soil
  pore space.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T120904Z-bulls-pasture-soil-co2-and-microbial-biomass
  relationship: follows_up
```
