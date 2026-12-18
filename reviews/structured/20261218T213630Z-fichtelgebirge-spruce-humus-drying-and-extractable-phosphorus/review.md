# Water-extractable phosphorus after drying and rewetting spruce forest humus

- Review: 20261218T213630Z-fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:35:15.337368Z
- Finished UTC: 2026-12-18T21:36:30.509046Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Drying and rewetting the humified forest floor from three German spruce stands increased water-extractable inorganic and organic phosphorus relative to continuously moist material. The site means after the first cycle were 21.1 and 12.7 mg P per kg dry soil above control, respectively.

## Scope And Provenance

Dinh et al. collected the humified Oa horizon below the less decomposed forest-floor layers at three mature Norway spruce stands in Germany. The Wülfersreuth and Oberwarmensteinach samples spanned the lowest 1 cm above the mineral soil, and Waldstein the lowest 0.5 cm. Each homogenized site-layer sample supplied four drying-treatment boxes and four moist-control boxes. The control remained at 50% of maximum water-holding capacity. Water extraction of a dried subsample supplied the first rewetting measurement.

Selection: The frozen GOLD path identifies temperate forest humus. Independent measurements on the Oa horizons directly match the humified forest-floor material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6ff124e977dbbeb0308d23d58dfef98118d493ab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.415be372cd | data/habitats/terrestrial/humus.yaml | generated | temperate forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.415be372cd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.415be372cd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.415be372cd | The native validation passed. |

## Scientific And Domain Assessments

### Water-extractable phosphorus after drying and rewetting spruce forest humus

evidence: supported. Targets: habitatmech:GOLD.415be372cd.

Dinh et al. collected the humified Oa horizon below the less decomposed forest-floor layers at three mature Norway spruce stands in Germany. The Wülfersreuth and Oberwarmensteinach samples spanned the lowest 1 cm above the mineral soil, and Waldstein the lowest 0.5 cm. Each homogenized site-layer sample supplied four drying-treatment boxes and four moist-control boxes. The control remained at 50% of maximum water-holding capacity. Water extraction of a dried subsample supplied the first rewetting measurement. After the first drying and rewetting, the excess of measured water-extractable inorganic phosphorus above the moist control was 27.0, 8.4 and 27.9 mg P per kg dry soil at Wülfersreuth, Waldstein and Oberwarmensteinach, respectively. The site mean difference was 21.1 mg/kg. Each site contrast had P &lt; 0.001. The assay measured inorganic phosphorus in filtered water extracts. Repeating the cycle twice produced no further increase in the released amount. The first drying and rewetting increased water-extractable organic phosphorus above the moist control by 12.3, 10.0 and 16.0 mg P per kg dry soil at Wülfersreuth, Waldstein and Oberwarmensteinach, respectively. The mean difference was 12.7 mg/kg and each site contrast had P &lt; 0.001. The authors estimated organic phosphorus by subtracting measured inorganic phosphorus from total dissolved phosphorus in each filtered extract. They then compared that quantity between treatment and control. The second and third cycles gave no further increase.

## Findings

### F1: The temperate humus record lacks a controlled, site-resolved phosphorus response to drying and rewetting

minor / open / confirmed; issue key: fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus.

Drying and rewetting the humified forest floor from three German spruce stands increased water-extractable inorganic and organic phosphorus relative to continuously moist material. The site means after the first cycle were 21.1 and 12.7 mg P per kg dry soil above control, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured inorganic and calculated organic phosphorus contrasts from the first drying and rewetting of humified forest-floor samples at three spruce sites.

- Verify the Oa horizon and the three field sites, treatment assignments and repeated-sample denominator.
- Confirm six treatment-minus-control values and their significance in the original Table 2.2.
- Distinguish measured inorganic phosphorus from the organic fraction calculated by difference and preserve both earlier graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/humus.yaml; Frozen GOLD 6007 temperate forest humus path, native definition and two preceding study graphs | supports | The study uses Oa forest-floor material from three mature spruce stands, within the material scope of the native term. |
| E2 | https://epub.uni-bayreuth.de/id/eprint/3405/1/Thesis%20of%20Mai-Van%2C%20Dinh.pdf; Chapter 2 §§2.3.1–2.3.3, pp. 43–44, and Table 2.1 p. 55, three spring-sampled spruce forest Oa horizons. | supports | Dinh et al. collected the humified Oa horizon below the less decomposed forest-floor layers at three mature Norway spruce stands in Germany. The Wülfersreuth and Oberwarmensteinach samples spanned the lowest 1 cm above the mineral soil, and Waldstein the lowest 0.5 cm. Each homogenized site-layer sample supplied four drying-treatment boxes and four moist-control boxes. The control remained at 50% of maximum water-holding capacity. Water extraction of a dried subsample supplied the first rewetting measurement. |
| E3 | https://epub.uni-bayreuth.de/id/eprint/3405/1/Thesis%20of%20Mai-Van%2C%20Dinh.pdf; Chapter 2, Table 2.2 p. 56, Oa row per spruce site and Average Spruce, left column and statistical footnote. Figure 2.1E and §2.4.2 pp. 45–46 provide repeated-cycle context. | supports | After the first drying and rewetting, the excess of measured water-extractable inorganic phosphorus above the moist control was 27.0, 8.4 and 27.9 mg P per kg dry soil at Wülfersreuth, Waldstein and Oberwarmensteinach, respectively. The site mean difference was 21.1 mg/kg. Each site contrast had P &lt; 0.001. The assay measured inorganic phosphorus in filtered water extracts. Repeating the cycle twice produced no further increase in the released amount. |
| E4 | https://epub.uni-bayreuth.de/id/eprint/3405/1/Thesis%20of%20Mai-Van%2C%20Dinh.pdf; Chapter 2, Table 2.2 p. 56, right column Oa rows per spruce site and Average Spruce. §2.3.3 p. 44 defines DOP and net release. §2.4.2 p. 46 and Figure 2.2E describe repeat cycles. | supports | The first drying and rewetting increased water-extractable organic phosphorus above the moist control by 12.3, 10.0 and 16.0 mg P per kg dry soil at Wülfersreuth, Waldstein and Oberwarmensteinach, respectively. The mean difference was 12.7 mg/kg and each site contrast had P &lt; 0.001. The authors estimated organic phosphorus by subtracting measured inorganic phosphorus from total dissolved phosphorus in each filtered extract. They then compared that quantity between treatment and control. The second and third cycles gave no further increase. |

## Limits And Additional Notes

- The original forest stands supply three independent locations. Each homogenized site-layer sample supplied four laboratory boxes per arm. Later cycles reused the remaining material in each box.
- The assay estimates the phosphorus extracted into water per dry soil mass. Field soil solution, downhill transport and the biochemical source of the phosphorus were outside this comparison.
- The table supplies no site-specific dispersion for these treatment-control differences. All six Oa site-by-fraction differences have the table’s highest significance mark (P &lt; 0.001).
- The authors sampled Oa material at the spruce sites. The separate beech forest floor and mineral A-horizon experiments address other materials. The first spruce site is spelled Wülfersreuth in the Methods and Wülferseuth in the tables.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T213630Z-fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Water-extractable phosphorus after drying and rewetting spruce forest humus
started_at: '2026-12-18T21:35:15.337368Z'
finished_at: '2026-12-18T21:36:30.509046Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the complete author-deposited chapter, its table against
    the journal abstract, and the site-specific experimental and analytical denominators.
    An independent reader checked all six Oa values and the statistical footnote.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Drying and rewetting the humified forest floor from three German spruce stands
  increased water-extractable inorganic and organic phosphorus relative to continuously
  moist material. The site means after the first cycle were 21.1 and 12.7 mg P per
  kg dry soil above control, respectively.
source:
  git_revision: 6ff124e977dbbeb0308d23d58dfef98118d493ab
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/humus.yaml
    sha256: cb85522234bc2c985f9d870311fcc199584dbb866bbc25e59d532349a4780bea
    role: target
  - path: reviews/structured/20261211T132652Z-forest-humus-evidence-gaps/review.yaml
    sha256: 5699429485dfe57e553c4f833a657dd6afa20f4e44f7a388988665e06a19292e
    role: context
  - path: reviews/structured/20261211T181916Z-temperate-humus-water-regime-responses/review.yaml
    sha256: 787a0a546c3589b21200b760d20cfaeb47c8d5d6ecf1029f052680c1d30ebd2f
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261216T152604Z-rajec-forest-humus-liming/review.yaml
    sha256: a8561a24f0f775474ba8c7a69fcac69a45eab6a37b7cfc9c3136072560eb67aa
    role: context
targets:
- target_id: habitatmech:GOLD.415be372cd
  label: temperate forest humus
  path: data/habitats/terrestrial/humus.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
scope:
  description: Dinh et al. collected the humified Oa horizon below the less decomposed
    forest-floor layers at three mature Norway spruce stands in Germany. The Wülfersreuth
    and Oberwarmensteinach samples spanned the lowest 1 cm above the mineral soil,
    and Waldstein the lowest 0.5 cm. Each homogenized site-layer sample supplied four
    drying-treatment boxes and four moist-control boxes. The control remained at 50%
    of maximum water-holding capacity. Water extraction of a dried subsample supplied
    the first rewetting measurement.
  selection: The frozen GOLD path identifies temperate forest humus. Independent measurements
    on the Oa horizons directly match the humified forest-floor material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.415be372cd
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/humus.yaml
  locator: Frozen GOLD 6007 temperate forest humus path, native definition and two
    preceding study graphs
  summary: The study uses Oa forest-floor material from three mature spruce stands,
    within the material scope of the native term.
  snapshot_sha256: cb85522234bc2c985f9d870311fcc199584dbb866bbc25e59d532349a4780bea
  accessed_at: '2026-12-18T21:36:30.509046Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://epub.uni-bayreuth.de/id/eprint/3405/1/Thesis%20of%20Mai-Van%2C%20Dinh.pdf
  locator: Chapter 2 §§2.3.1–2.3.3, pp. 43–44, and Table 2.1 p. 55, three spring-sampled
    spruce forest Oa horizons.
  summary: Dinh et al. collected the humified Oa horizon below the less decomposed
    forest-floor layers at three mature Norway spruce stands in Germany. The Wülfersreuth
    and Oberwarmensteinach samples spanned the lowest 1 cm above the mineral soil,
    and Waldstein the lowest 0.5 cm. Each homogenized site-layer sample supplied four
    drying-treatment boxes and four moist-control boxes. The control remained at 50%
    of maximum water-holding capacity. Water extraction of a dried subsample supplied
    the first rewetting measurement.
  snapshot_sha256: 00ed1440ae0a4ce27548e193d17555141a91a796b2670c4e2df829d47c41234b
  accessed_at: '2026-12-18T21:36:30.509046Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://epub.uni-bayreuth.de/id/eprint/3405/1/Thesis%20of%20Mai-Van%2C%20Dinh.pdf
  locator: Chapter 2, Table 2.2 p. 56, Oa row per spruce site and Average Spruce,
    left column and statistical footnote. Figure 2.1E and §2.4.2 pp. 45–46 provide
    repeated-cycle context.
  summary: After the first drying and rewetting, the excess of measured water-extractable
    inorganic phosphorus above the moist control was 27.0, 8.4 and 27.9 mg P per kg
    dry soil at Wülfersreuth, Waldstein and Oberwarmensteinach, respectively. The
    site mean difference was 21.1 mg/kg. Each site contrast had P < 0.001. The assay
    measured inorganic phosphorus in filtered water extracts. Repeating the cycle
    twice produced no further increase in the released amount.
  snapshot_sha256: 00ed1440ae0a4ce27548e193d17555141a91a796b2670c4e2df829d47c41234b
  accessed_at: '2026-12-18T21:36:30.509046Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://epub.uni-bayreuth.de/id/eprint/3405/1/Thesis%20of%20Mai-Van%2C%20Dinh.pdf
  locator: Chapter 2, Table 2.2 p. 56, right column Oa rows per spruce site and Average
    Spruce. §2.3.3 p. 44 defines DOP and net release. §2.4.2 p. 46 and Figure 2.2E
    describe repeat cycles.
  summary: The first drying and rewetting increased water-extractable organic phosphorus
    above the moist control by 12.3, 10.0 and 16.0 mg P per kg dry soil at Wülfersreuth,
    Waldstein and Oberwarmensteinach, respectively. The mean difference was 12.7 mg/kg
    and each site contrast had P < 0.001. The authors estimated organic phosphorus
    by subtracting measured inorganic phosphorus from total dissolved phosphorus in
    each filtered extract. They then compared that quantity between treatment and
    control. The second and third cycles gave no further increase.
  snapshot_sha256: 00ed1440ae0a4ce27548e193d17555141a91a796b2670c4e2df829d47c41234b
  accessed_at: '2026-12-18T21:36:30.509046Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/humus.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water-extractable phosphorus after drying and rewetting spruce forest humus
  outcome: supported
  summary: Dinh et al. collected the humified Oa horizon below the less decomposed
    forest-floor layers at three mature Norway spruce stands in Germany. The Wülfersreuth
    and Oberwarmensteinach samples spanned the lowest 1 cm above the mineral soil,
    and Waldstein the lowest 0.5 cm. Each homogenized site-layer sample supplied four
    drying-treatment boxes and four moist-control boxes. The control remained at 50%
    of maximum water-holding capacity. Water extraction of a dried subsample supplied
    the first rewetting measurement. After the first drying and rewetting, the excess
    of measured water-extractable inorganic phosphorus above the moist control was
    27.0, 8.4 and 27.9 mg P per kg dry soil at Wülfersreuth, Waldstein and Oberwarmensteinach,
    respectively. The site mean difference was 21.1 mg/kg. Each site contrast had
    P < 0.001. The assay measured inorganic phosphorus in filtered water extracts.
    Repeating the cycle twice produced no further increase in the released amount.
    The first drying and rewetting increased water-extractable organic phosphorus
    above the moist control by 12.3, 10.0 and 16.0 mg P per kg dry soil at Wülfersreuth,
    Waldstein and Oberwarmensteinach, respectively. The mean difference was 12.7 mg/kg
    and each site contrast had P < 0.001. The authors estimated organic phosphorus
    by subtracting measured inorganic phosphorus from total dissolved phosphorus in
    each filtered extract. They then compared that quantity between treatment and
    control. The second and third cycles gave no further increase.
  target_ids:
  - habitatmech:GOLD.415be372cd
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: fichtelgebirge-spruce-humus-drying-and-extractable-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The temperate humus record lacks a controlled, site-resolved phosphorus response
    to drying and rewetting
  description: Drying and rewetting the humified forest floor from three German spruce
    stands increased water-extractable inorganic and organic phosphorus relative to
    continuously moist material. The site means after the first cycle were 21.1 and
    12.7 mg P per kg dry soil above control, respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured inorganic and calculated organic phosphorus contrasts
    from the first drying and rewetting of humified forest-floor samples at three
    spruce sites.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the Oa horizon and the three field sites, treatment assignments and repeated-sample
    denominator.
  - Confirm six treatment-minus-control values and their significance in the original
    Table 2.2.
  - Distinguish measured inorganic phosphorus from the organic fraction calculated
    by difference and preserve both earlier graphs.
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Authoritative study graph
limitations:
- The original forest stands supply three independent locations. Each homogenized
  site-layer sample supplied four laboratory boxes per arm. Later cycles reused the
  remaining material in each box.
- The assay estimates the phosphorus extracted into water per dry soil mass. Field
  soil solution, downhill transport and the biochemical source of the phosphorus were
  outside this comparison.
- The table supplies no site-specific dispersion for these treatment-control differences.
  All six Oa site-by-fraction differences have the table’s highest significance mark
  (P < 0.001).
- The authors sampled Oa material at the spruce sites. The separate beech forest floor
  and mineral A-horizon experiments address other materials. The first spruce site
  is spelled Wülfersreuth in the Methods and Wülferseuth in the tables.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T152604Z-rajec-forest-humus-liming
  relationship: The earlier Rájec study provides an independent field liming comparison
    for spruce humus. The Maryland study concerns other solutes and material. The
    present experiment compares the two water-extractable phosphorus fractions in
    German spruce Oa horizons.
```
