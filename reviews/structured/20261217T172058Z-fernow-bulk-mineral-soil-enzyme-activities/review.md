# Review the Fernow watershed field exposure and bulk-soil enzyme assays

- Review: 20261217T172058Z-fernow-bulk-mineral-soil-enzyme-activities
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:17:46.794609Z
- Finished UTC: 2026-12-17T17:20:58.801656Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bulk mineral soil from the ammonium-sulfate-treated watershed showed lower potential β-glucosidase, acid phosphatase and phenol oxidase activity than soil from the ambient reference watershed.

## Scope And Provenance

Assess separate enzymatic activities in physically separated bulk soil from a treated and reference watershed.

Selection: The GOLD inventory records one organism under the exact drainage basin &gt; bulk soil source path. The experimental material independently fits this native definition because the whole watersheds were delineated and the investigators physically separated the bulk mineral-soil fraction from the material adhering to roots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da740222d1a9b99f7355a8a8f8a7a5dd593fa3c5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.48845e371f | data/habitats/terrestrial/bulk_soil__792eb6de.yaml | generated | drainage basin bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |

## Scientific And Domain Assessments

### Potential enzyme activity in Fernow bulk mineral soil after watershed fertilization

evidence: supported. Targets: habitatmech:GOLD.48845e371f.

In the Fernow Experimental Forest, West Virginia, investigators sampled the upper 15 cm of mineral soil after removing the organic horizon. Soil adhering to roots was separated from each mineral sample. The remaining bulk fraction was sieved and assayed separately from rhizosphere and forest-floor material. Watershed 3 received annual ammonium sulfate equivalent to 35 kg N per hectare from 1989. Watershed 7 provided a reference receiving ambient deposition. On visits in June, July and August 2015, three mineral cores were collected per plot from ten 25 × 25 m plots in each watershed. Treatment was applied to one entire watershed and the two watersheds differed in aspect and land-use history. Seasonal mean potential β-glucosidase activity of bulk soil was 52% lower in the fertilized watershed. The reference and treated means in Figure 1a are approximately 0.34 and 0.16 μmol product per gram dry soil per hour. The authors report P &lt; 0.05 for the within-fraction comparison. Bulk-soil acid phosphatase activity was 12% lower in the fertilized watershed (Figure 1b). The seasonal means read approximately 0.88 and 0.78 μmol product per gram dry soil per hour in the reference and treated watersheds, respectively (P &lt; 0.05). Bulk-soil potential phenol oxidase activity was 45% lower in the fertilized watershed (Figure 1d), with seasonal means of approximately 0.73 versus 0.40 μmol product per gram dry soil per hour in the reference and treated watersheds (P &lt; 0.05). Figure 1 reports means and standard errors across the three visits, with ten plots per watershed. The ANOVA included watershed, date and soil fraction and used Tukey–Kramer comparisons. The two catchments have different stand histories and aspects, and the spatial samples and repeated visits do not replicate watershed assignment. The substrate assays measure potential activity of recovered soil; they do not separately measure in situ decomposition, fungal versus bacterial contributions or the proposed effects of root carbon supply.

## Findings

### F1: Drainage basin bulk soil can carry the Fernow soil enzyme comparison

minor / open / confirmed; issue key: fernow-bulk-mineral-soil-enzyme-activities.

Bulk mineral soil from the ammonium-sulfate-treated watershed showed lower potential β-glucosidase, acid phosphatase and phenol oxidase activity than soil from the ambient reference watershed.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Fernow bulk mineral-soil sampling scheme and the three independently assayed potential activities.

- Keep the two previous bulk-soil studies, source path and count.
- State that the watershed exposure is unreplicated, separate bulk soil from the other soil fractions, and distinguish dates, plots and cores.
- Use substrate-assay units and within-fraction comparisons from Figure 1; keep root-carbon and field decomposition mechanisms as interpretations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.48845e371f; Drainage-basin bulk-soil record, source path and GOLD count. | supports | The GOLD inventory records one organism under the exact drainage basin &gt; bulk soil source path. The experimental material independently fits this native definition because the whole watersheds were delineated and the investigators physically separated the bulk mineral-soil fraction from the material adhering to roots. |
| E2 | DOI:10.1111/gcb.14081; Methods 2.1–2.4, field history and mineral-soil separation. | supports | In the Fernow Experimental Forest, West Virginia, investigators sampled the upper 15 cm of mineral soil after removing the organic horizon. Soil adhering to roots was separated from each mineral sample. The remaining bulk fraction was sieved and assayed separately from rhizosphere and forest-floor material. Watershed 3 received annual ammonium sulfate equivalent to 35 kg N per hectare from 1989. Watershed 7 provided a reference receiving ambient deposition. On visits in June, July and August 2015, three mineral cores were collected per plot from ten 25 × 25 m plots in each watershed. Treatment was applied to one entire watershed and the two watersheds differed in aspect and land-use history. |
| E3 | DOI:10.1111/gcb.14081; Figure 1a,b,d and section 3.2, potential activities measured on recovered bulk mineral soil. | supports | Seasonal mean potential β-glucosidase activity of bulk soil was 52% lower in the fertilized watershed. The reference and treated means in Figure 1a are approximately 0.34 and 0.16 μmol product per gram dry soil per hour. The authors report P &lt; 0.05 for the within-fraction comparison. Bulk-soil acid phosphatase activity was 12% lower in the fertilized watershed (Figure 1b). The seasonal means read approximately 0.88 and 0.78 μmol product per gram dry soil per hour in the reference and treated watersheds, respectively (P &lt; 0.05). Bulk-soil potential phenol oxidase activity was 45% lower in the fertilized watershed (Figure 1d), with seasonal means of approximately 0.73 versus 0.40 μmol product per gram dry soil per hour in the reference and treated watersheds (P &lt; 0.05). Figure 1 reports means and standard errors across the three visits, with ten plots per watershed. The ANOVA included watershed, date and soil fraction and used Tukey–Kramer comparisons. The two catchments have different stand histories and aspects, and the spatial samples and repeated visits do not replicate watershed assignment. The substrate assays measure potential activity of recovered soil; they do not separately measure in situ decomposition, fungal versus bacterial contributions or the proposed effects of root carbon supply. |
| E4 | 20261216T074913Z-falls-brook-drainage-bulk-soil; Falls Brook field chemistry and prior bulk-soil environmental response. | supports | The existing drainage-basin bulk-soil studies measured oxygen-dependent respiration in Alaska and soil chemistry at Falls Brook. A separate watershed-soil record at Fernow describes July 2015 pH and extractable metals in the top 5 cm under DOI 10.1002/jeq2.20113. Both Fernow studies share the long-term Watershed 3 installation. The enzyme paper measured an independently identified bulk fraction from 0–15 cm and included three months of observation. |

## Limits And Additional Notes

- Figure 1 reports means and standard errors across the three visits, with ten plots per watershed. The ANOVA included watershed, date and soil fraction and used Tukey–Kramer comparisons. The two catchments have different stand histories and aspects, and the spatial samples and repeated visits do not replicate watershed assignment. The substrate assays measure potential activity of recovered soil; they do not separately measure in situ decomposition, fungal versus bacterial contributions or the proposed effects of root carbon supply.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T172058Z-fernow-bulk-mineral-soil-enzyme-activities
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Fernow watershed field exposure and bulk-soil enzyme assays
started_at: '2026-12-17T17:17:46.794609Z'
finished_at: '2026-12-17T17:20:58.801656Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original methods, field and sample allocation, Fig.
    1 mean bars and error convention, Results 3.2, Table 1 and statistical methods.
    I compared this paper with the distinct earlier Fernow soil chemistry article
    and a second reader checked the field design and bulk-soil endpoints.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bulk mineral soil from the ammonium-sulfate-treated watershed showed lower
  potential β-glucosidase, acid phosphatase and phenol oxidase activity than soil
  from the ambient reference watershed.
source:
  git_revision: da740222d1a9b99f7355a8a8f8a7a5dd593fa3c5
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    sha256: 2edd104b9225c1c98f36167a711830dd6154a962b740f05f1c40d83d085a0a8f
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
    sha256: 6080528374709b5ce03b1abadf6666405a8da66943afb89b27753c70b9c07535
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T074913Z-falls-brook-drainage-bulk-soil/review.yaml
    sha256: 8baacefdc2669cbde11972197a70501ef5e66c7143171f84bc8fbc68c7ba445b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.48845e371f
  label: drainage basin bulk soil
  path: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
scope:
  description: Assess separate enzymatic activities in physically separated bulk soil
    from a treated and reference watershed.
  selection: The GOLD inventory records one organism under the exact drainage basin
    > bulk soil source path. The experimental material independently fits this native
    definition because the whole watersheds were delineated and the investigators
    physically separated the bulk mineral-soil fraction from the material adhering
    to roots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.48845e371f
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.48845e371f
  locator: Drainage-basin bulk-soil record, source path and GOLD count.
  summary: The GOLD inventory records one organism under the exact drainage basin
    > bulk soil source path. The experimental material independently fits this native
    definition because the whole watersheds were delineated and the investigators
    physically separated the bulk mineral-soil fraction from the material adhering
    to roots.
  snapshot_sha256: 6080528374709b5ce03b1abadf6666405a8da66943afb89b27753c70b9c07535
  accessed_at: '2026-12-17T17:20:58.801656Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/gcb.14081
  locator: Methods 2.1–2.4, field history and mineral-soil separation.
  summary: In the Fernow Experimental Forest, West Virginia, investigators sampled
    the upper 15 cm of mineral soil after removing the organic horizon. Soil adhering
    to roots was separated from each mineral sample. The remaining bulk fraction was
    sieved and assayed separately from rhizosphere and forest-floor material. Watershed
    3 received annual ammonium sulfate equivalent to 35 kg N per hectare from 1989.
    Watershed 7 provided a reference receiving ambient deposition. On visits in June,
    July and August 2015, three mineral cores were collected per plot from ten 25
    × 25 m plots in each watershed. Treatment was applied to one entire watershed
    and the two watersheds differed in aspect and land-use history.
  snapshot_sha256: 683d305fbe9c3a00e37cc463c88f43d917132837299bb5199a0078e335bbca60
  accessed_at: '2026-12-17T17:20:58.801656Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/gcb.14081
  locator: Figure 1a,b,d and section 3.2, potential activities measured on recovered
    bulk mineral soil.
  summary: Seasonal mean potential β-glucosidase activity of bulk soil was 52% lower
    in the fertilized watershed. The reference and treated means in Figure 1a are
    approximately 0.34 and 0.16 μmol product per gram dry soil per hour. The authors
    report P < 0.05 for the within-fraction comparison. Bulk-soil acid phosphatase
    activity was 12% lower in the fertilized watershed (Figure 1b). The seasonal means
    read approximately 0.88 and 0.78 μmol product per gram dry soil per hour in the
    reference and treated watersheds, respectively (P < 0.05). Bulk-soil potential
    phenol oxidase activity was 45% lower in the fertilized watershed (Figure 1d),
    with seasonal means of approximately 0.73 versus 0.40 μmol product per gram dry
    soil per hour in the reference and treated watersheds (P < 0.05). Figure 1 reports
    means and standard errors across the three visits, with ten plots per watershed.
    The ANOVA included watershed, date and soil fraction and used Tukey–Kramer comparisons.
    The two catchments have different stand histories and aspects, and the spatial
    samples and repeated visits do not replicate watershed assignment. The substrate
    assays measure potential activity of recovered soil; they do not separately measure
    in situ decomposition, fungal versus bacterial contributions or the proposed effects
    of root carbon supply.
  snapshot_sha256: ad12d3da6df7c5c98805b210b478e64108339ec60e5613991032ee9fc7d127cc
  accessed_at: '2026-12-17T17:20:58.801656Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T074913Z-falls-brook-drainage-bulk-soil
  locator: Falls Brook field chemistry and prior bulk-soil environmental response.
  summary: The existing drainage-basin bulk-soil studies measured oxygen-dependent
    respiration in Alaska and soil chemistry at Falls Brook. A separate watershed-soil
    record at Fernow describes July 2015 pH and extractable metals in the top 5 cm
    under DOI 10.1002/jeq2.20113. Both Fernow studies share the long-term Watershed
    3 installation. The enzyme paper measured an independently identified bulk fraction
    from 0–15 cm and included three months of observation.
  snapshot_sha256: 8baacefdc2669cbde11972197a70501ef5e66c7143171f84bc8fbc68c7ba445b
  accessed_at: '2026-12-17T17:20:58.801656Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/fernow-bulk-mineral-soil-enzyme-activities/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/fernow-bulk-mineral-soil-enzyme-activities/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/fernow-bulk-mineral-soil-enzyme-activities/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Potential enzyme activity in Fernow bulk mineral soil after watershed fertilization
  outcome: supported
  summary: In the Fernow Experimental Forest, West Virginia, investigators sampled
    the upper 15 cm of mineral soil after removing the organic horizon. Soil adhering
    to roots was separated from each mineral sample. The remaining bulk fraction was
    sieved and assayed separately from rhizosphere and forest-floor material. Watershed
    3 received annual ammonium sulfate equivalent to 35 kg N per hectare from 1989.
    Watershed 7 provided a reference receiving ambient deposition. On visits in June,
    July and August 2015, three mineral cores were collected per plot from ten 25
    × 25 m plots in each watershed. Treatment was applied to one entire watershed
    and the two watersheds differed in aspect and land-use history. Seasonal mean
    potential β-glucosidase activity of bulk soil was 52% lower in the fertilized
    watershed. The reference and treated means in Figure 1a are approximately 0.34
    and 0.16 μmol product per gram dry soil per hour. The authors report P < 0.05
    for the within-fraction comparison. Bulk-soil acid phosphatase activity was 12%
    lower in the fertilized watershed (Figure 1b). The seasonal means read approximately
    0.88 and 0.78 μmol product per gram dry soil per hour in the reference and treated
    watersheds, respectively (P < 0.05). Bulk-soil potential phenol oxidase activity
    was 45% lower in the fertilized watershed (Figure 1d), with seasonal means of
    approximately 0.73 versus 0.40 μmol product per gram dry soil per hour in the
    reference and treated watersheds (P < 0.05). Figure 1 reports means and standard
    errors across the three visits, with ten plots per watershed. The ANOVA included
    watershed, date and soil fraction and used Tukey–Kramer comparisons. The two catchments
    have different stand histories and aspects, and the spatial samples and repeated
    visits do not replicate watershed assignment. The substrate assays measure potential
    activity of recovered soil; they do not separately measure in situ decomposition,
    fungal versus bacterial contributions or the proposed effects of root carbon supply.
  target_ids:
  - habitatmech:GOLD.48845e371f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: fernow-bulk-mineral-soil-enzyme-activities
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Drainage basin bulk soil can carry the Fernow soil enzyme comparison
  description: Bulk mineral soil from the ammonium-sulfate-treated watershed showed
    lower potential β-glucosidase, acid phosphatase and phenol oxidase activity than
    soil from the ambient reference watershed.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.48845e371f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Fernow bulk mineral-soil sampling scheme and the three independently
    assayed potential activities.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the two previous bulk-soil studies, source path and count.
  - State that the watershed exposure is unreplicated, separate bulk soil from the
    other soil fractions, and distinguish dates, plots and cores.
  - Use substrate-assay units and within-fraction comparisons from Figure 1; keep
    root-carbon and field decomposition mechanisms as interpretations.
  target_ids:
  - habitatmech:GOLD.48845e371f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
limitations:
- Figure 1 reports means and standard errors across the three visits, with ten plots
  per watershed. The ANOVA included watershed, date and soil fraction and used Tukey–Kramer
  comparisons. The two catchments have different stand histories and aspects, and
  the spatial samples and repeated visits do not replicate watershed assignment. The
  substrate assays measure potential activity of recovered soil; they do not separately
  measure in situ decomposition, fungal versus bacterial contributions or the proposed
  effects of root carbon supply.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T074913Z-falls-brook-drainage-bulk-soil
  relationship: The existing drainage-basin bulk-soil studies measured oxygen-dependent
    respiration in Alaska and soil chemistry at Falls Brook. A separate watershed-soil
    record at Fernow describes July 2015 pH and extractable metals in the top 5 cm
    under DOI 10.1002/jeq2.20113. Both Fernow studies share the long-term Watershed
    3 installation. The enzyme paper measured an independently identified bulk fraction
    from 0–15 cm and included three months of observation.
```
