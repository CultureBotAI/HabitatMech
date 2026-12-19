# Review measurements of resident methane formation in lignite from two coal deposits

- Review: 20261219T041706Z-belchatow-lignite-and-community-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:13:16.430665Z
- Finished UTC: 2026-12-19T04:17:06.240639Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Lignite from four seam positions released methane in laboratory measurements. Upper Bełchatów lignite showed clear excess release over its inhibited control, supporting contemporary microbial methane formation in that material.

## Scope And Provenance

Szafranek-Nakonieczna et al., Materials and methods, lignite sampling, and first-author account of study A3, p. 13. The upper and lower lignite came from depths of 112 and 156 m at Bełchatów and 170 and 255 m at Turów. These are four mine-by-layer materials. Each depth represents material from a particular seam position. Szafranek-Nakonieczna et al., abstract and first-author account of study A3, p. 13. Methane was measurable from all four lignites, including the portions in which biological methane production was inhibited. Release from the controls supports physical desorption of gas already retained by the rock. The isotope measurements separately supported a biological origin for that retained gas.

Selection: The GOLD leaf identifies lignite. Szafranek-Nakonieczna and colleagues sampled upper and lower lignite from two Polish mines. Their four geological materials provide independent study examples of the rock on this record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 42cc330f1dcf27fcd0114dec9f241b4c0646cd98.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:2000008 | data/habitats/terrestrial/lignite.yaml | generated | lignite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:2000008 | The native validation passed. |
| overlay | passed | True | ENVO:2000008 | The native validation passed. |
| strict | passed | True | ENVO:2000008 | The native validation passed. |

## Scientific And Domain Assessments

### Matched control measurements of contemporary methane formation in field-sampled lignite

evidence: supported. Targets: ENVO:2000008.

Szafranek-Nakonieczna et al., abstract, conclusions and first-author account of study A3, p. 13. Upper Bełchatów lignite (BCB-W1, 112 m) released up to 0.064 ng CH₄ per g lignite per day at 30 °C, nearly three times the matched inhibited rate. The measured difference supports a contribution from the resident community. The published rate includes the total methane released by the untreated portion. First-author account of study A3, p. 13, and Szafranek-Nakonieczna et al., conclusions. Within 340 days the lower Bełchatów and both Turów materials released methane without a clear excess over their matched inhibited portions. The comparison leaves open a slower rate of new methane formation. The cited results do not give an estimate of field methane flux.

## Findings

### F1: The lignite record has no measurement of contemporary resident community activity

minor / open / confirmed; issue key: belchatow-lignite-and-community-carbon-mineralization.

The earlier record has a single-isolate comparison and physicochemical studies. Matched control portions resolve a community contribution to gas release in one of four field-sampled lignites.

## Recommended Actions And Acceptance Checks

### ACT1

Append four source-bound comparisons of methane release from upper and lower Polish lignite materials.

- Verify both mine-by-depth pairs and the one upper Bełchatów specimen label.
- Separate total laboratory release, gas retained in inhibited portions, and inference of present-day methane generation.
- Retain uncertainty about smaller contributions in the other three materials and about field and assay replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:2000008; Record identity and GOLD source leaf 6466. | supports | The GOLD leaf identifies lignite. Szafranek-Nakonieczna and colleagues sampled upper and lower lignite from two Polish mines. Their four geological materials provide independent study examples of the rock on this record. |
| E2 | DOI:10.1016/j.coal.2018.07.010; Publisher abstract, mirrored by the EPA HERO literature index, and journal conclusions. | supports | Szafranek-Nakonieczna et al., abstract, conclusions and first-author account of study A3, p. 13. Upper Bełchatów lignite (BCB-W1, 112 m) released up to 0.064 ng CH₄ per g lignite per day at 30 °C, nearly three times the matched inhibited rate. The measured difference supports a contribution from the resident community. The published rate includes the total methane released by the untreated portion. |
| E3 | DOI:10.1016/j.coal.2018.07.010; Anna Szafranek-Nakonieczna, UMCS research report, §3.2.3, study A3 p. 13, same original investigation. | supports | Szafranek-Nakonieczna et al., Materials and methods, lignite sampling, and first-author account of study A3, p. 13. The upper and lower lignite came from depths of 112 and 156 m at Bełchatów and 170 and 255 m at Turów. These are four mine-by-layer materials. Each depth represents material from a particular seam position. Szafranek-Nakonieczna et al., abstract and first-author account of study A3, p. 13. Methane was measurable from all four lignites, including the portions in which biological methane production was inhibited. Release from the controls supports physical desorption of gas already retained by the rock. The isotope measurements separately supported a biological origin for that retained gas. First-author account of study A3, p. 13, and Szafranek-Nakonieczna et al., conclusions. Within 340 days the lower Bełchatów and both Turów materials released methane without a clear excess over their matched inhibited portions. The comparison leaves open a slower rate of new methane formation. The cited results do not give an estimate of field methane flux. |

## Limits And Additional Notes

- The study reports four mine-by-layer materials. The primary abstract and the first author’s detailed account do not enumerate independent field collections or assay vessels, variability or pairwise P values.
- Gas release in these ex situ measurements includes desorption of pre-existing methane. The isotope comparison addresses the origin of retained gas, and the rate measures total release from an assay portion.
- The other three materials showed no clear excess of methane over their matched inhibited controls during the reported 340 days. This constrains detectable contemporary activity under the study conditions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041706Z-belchatow-lignite-and-community-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Review measurements of resident methane formation in lignite from two coal
  deposits
started_at: '2026-12-19T04:13:16.430665Z'
finished_at: '2026-12-19T04:17:06.240639Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the first author’s original-language account with the
    journal abstract and conclusions, independently checked strata, rates and evidence
    of retained methane, and audited the three prior graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Lignite from four seam positions released methane in laboratory measurements.
  Upper Bełchatów lignite showed clear excess release over its inhibited control,
  supporting contemporary microbial methane formation in that material.
source:
  git_revision: 42cc330f1dcf27fcd0114dec9f241b4c0646cd98
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/lignite.yaml
    sha256: f2b6266796fa275eca36d327e789c4d1cd0a13953f0b4c57b3e4258f04d62c85
    role: target
  - path: reviews/structured/20261218T233836Z-ashley-dene-pasture-soil-and-new-vale-lignite/review.yaml
    sha256: 3b3a2c55812f70df3488feb8e6b451857211a2a3725dfb455c2378d0acf73652
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:2000008
  label: lignite
  path: data/habitats/terrestrial/lignite.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
scope:
  description: Szafranek-Nakonieczna et al., Materials and methods, lignite sampling,
    and first-author account of study A3, p. 13. The upper and lower lignite came
    from depths of 112 and 156 m at Bełchatów and 170 and 255 m at Turów. These are
    four mine-by-layer materials. Each depth represents material from a particular
    seam position. Szafranek-Nakonieczna et al., abstract and first-author account
    of study A3, p. 13. Methane was measurable from all four lignites, including the
    portions in which biological methane production was inhibited. Release from the
    controls supports physical desorption of gas already retained by the rock. The
    isotope measurements separately supported a biological origin for that retained
    gas.
  selection: The GOLD leaf identifies lignite. Szafranek-Nakonieczna and colleagues
    sampled upper and lower lignite from two Polish mines. Their four geological materials
    provide independent study examples of the rock on this record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:2000008
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:2000008
  locator: Record identity and GOLD source leaf 6466.
  summary: The GOLD leaf identifies lignite. Szafranek-Nakonieczna and colleagues
    sampled upper and lower lignite from two Polish mines. Their four geological materials
    provide independent study examples of the rock on this record.
  snapshot_sha256: f2b6266796fa275eca36d327e789c4d1cd0a13953f0b4c57b3e4258f04d62c85
  accessed_at: '2026-12-19T04:17:06.240639Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.coal.2018.07.010
  locator: Publisher abstract, mirrored by the EPA HERO literature index, and journal
    conclusions.
  summary: Szafranek-Nakonieczna et al., abstract, conclusions and first-author account
    of study A3, p. 13. Upper Bełchatów lignite (BCB-W1, 112 m) released up to 0.064
    ng CH₄ per g lignite per day at 30 °C, nearly three times the matched inhibited
    rate. The measured difference supports a contribution from the resident community.
    The published rate includes the total methane released by the untreated portion.
  snapshot_sha256: 6f94369c5ff1284fc97a2f70d198ee761c102136df676d5e892a79f6ee017ffe
  accessed_at: '2026-12-19T04:17:06.240639Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.coal.2018.07.010
  locator: Anna Szafranek-Nakonieczna, UMCS research report, §3.2.3, study A3 p. 13,
    same original investigation.
  summary: Szafranek-Nakonieczna et al., Materials and methods, lignite sampling,
    and first-author account of study A3, p. 13. The upper and lower lignite came
    from depths of 112 and 156 m at Bełchatów and 170 and 255 m at Turów. These are
    four mine-by-layer materials. Each depth represents material from a particular
    seam position. Szafranek-Nakonieczna et al., abstract and first-author account
    of study A3, p. 13. Methane was measurable from all four lignites, including the
    portions in which biological methane production was inhibited. Release from the
    controls supports physical desorption of gas already retained by the rock. The
    isotope measurements separately supported a biological origin for that retained
    gas. First-author account of study A3, p. 13, and Szafranek-Nakonieczna et al.,
    conclusions. Within 340 days the lower Bełchatów and both Turów materials released
    methane without a clear excess over their matched inhibited portions. The comparison
    leaves open a slower rate of new methane formation. The cited results do not give
    an estimate of field methane flux.
  snapshot_sha256: e85e0dfa2aa0392857dc9155ea703129f7eb99bd6dae06b65fff2e2fb17714f6
  accessed_at: '2026-12-19T04:17:06.240639Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lignite.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/belchatow-lignite-and-community-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/belchatow-lignite-and-community-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/belchatow-lignite-and-community-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Matched control measurements of contemporary methane formation in field-sampled
    lignite
  outcome: supported
  summary: Szafranek-Nakonieczna et al., abstract, conclusions and first-author account
    of study A3, p. 13. Upper Bełchatów lignite (BCB-W1, 112 m) released up to 0.064
    ng CH₄ per g lignite per day at 30 °C, nearly three times the matched inhibited
    rate. The measured difference supports a contribution from the resident community.
    The published rate includes the total methane released by the untreated portion.
    First-author account of study A3, p. 13, and Szafranek-Nakonieczna et al., conclusions.
    Within 340 days the lower Bełchatów and both Turów materials released methane
    without a clear excess over their matched inhibited portions. The comparison leaves
    open a slower rate of new methane formation. The cited results do not give an
    estimate of field methane flux.
  target_ids:
  - ENVO:2000008
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: belchatow-lignite-and-community-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lignite record has no measurement of contemporary resident community
    activity
  description: The earlier record has a single-isolate comparison and physicochemical
    studies. Matched control portions resolve a community contribution to gas release
    in one of four field-sampled lignites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append four source-bound comparisons of methane release from upper
    and lower Polish lignite materials.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify both mine-by-depth pairs and the one upper Bełchatów specimen label.
  - Separate total laboratory release, gas retained in inhibited portions, and inference
    of present-day methane generation.
  - Retain uncertainty about smaller contributions in the other three materials and
    about field and assay replication.
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
limitations:
- The study reports four mine-by-layer materials. The primary abstract and the first
  author’s detailed account do not enumerate independent field collections or assay
  vessels, variability or pairwise P values.
- Gas release in these ex situ measurements includes desorption of pre-existing methane.
  The isotope comparison addresses the origin of retained gas, and the rate measures
  total release from an assay portion.
- The other three materials showed no clear excess of methane over their matched inhibited
  controls during the reported 340 days. This constrains detectable contemporary activity
  under the study conditions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T233836Z-ashley-dene-pasture-soil-and-new-vale-lignite
  relationship: Adds methane observations from four sampled lignite seam positions
    to the existing physical and single-isolate studies.
```
