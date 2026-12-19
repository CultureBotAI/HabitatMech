# Review rain exclusion and community lipid measurements on fallen leaves

- Review: 20261219T045055Z-font-blanche-forest-leaf-litterfall-and-rain-exclusion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:49:18.212076Z
- Finished UTC: 2026-12-19T04:50:55.202056Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Newly fallen leaves and needles decomposed in forest-floor bags for 730 days. Rain exclusion increased the bacterial and fungal lipid indices at Font-Blanche. The same contrasts at the two oak forests were nonsignificant. Across sites, downy oak litter had higher concentrations of both sets of lipid markers than holm oak litter and pine needles.

## Scope And Provenance

Newly fallen leaves and needles decomposed in forest-floor bags for 730 days. Rain exclusion increased the bacterial and fungal lipid indices at Font-Blanche. The same contrasts at the two oak forests were nonsignificant. Across sites, downy oak litter had higher concentrations of both sets of lipid markers than holm oak litter and pine needles.

Selection: GOLD source 5992 denotes fallen leaves under terrestrial plant litterfall, with five organism assertions. Aupic-Samain and colleagues independently collected newly fallen oak leaves and pine needles in litter traps. The communities were assayed on the recovered litter itself.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 86cf9690e9147ab3c46fd19a2fd838e341d4b983.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.62854e626f | data/habitats/terrestrial/leaves.yaml | generated | leaf litterfall |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.62854e626f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.62854e626f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.62854e626f | The native validation passed. |

## Scientific And Domain Assessments

### Rainfall and litter-substrate effects on microbial lipid concentrations

evidence: supported. Targets: habitatmech:GOLD.62854e626f.

Aupic-Samain et al., Methods §2.7, Results §3.2, Table 2 and Fig. 4a. In natural rainfall and rain exclusion respectively, the bacterial lipid biomarker means on recovered litter were approximately 166 and 163 µg/g at the downy oak forest, 174 and 165 at the holm oak forest, and 168 and 218 at Font-Blanche, the Aleppo pine forest. Only the two Font-Blanche means carried different comparison letters. Bars show means and SE for 30 bags per forest and recipient regime. The forest-by-rainfall interaction had F = 3.4 and P &lt; 0.05. The overall rainfall term was nonsignificant (F = 0.9). The mass of selected phospholipid fatty acids in freeze-dried litter provided the bacterial biomass index. Aupic-Samain et al., Results §3.2, Table 2 and Fig. 4b. The fungal lipid biomarker means were approximately 183 and 180 µg/g litter at the downy oak forest, 190 and 180 at the holm oak forest, and 184 and 240 at Font-Blanche under natural rainfall and rain exclusion. Only the Font-Blanche comparison had different letters. The authors describe a 29% increase there in both fungal and bacterial biomarker indices. Means are plotted with SE, with 30 bags in each forest and recipient regime. The forest-by-rainfall interaction had F = 3.4 and P &lt; 0.05. The overall rainfall term was nonsignificant (F = 1.5).

## Findings

### F1: The leaf litterfall record lacks the direct community response measured on litter under field rain exclusion

minor / open / confirmed; issue key: font-blanche-forest-leaf-litterfall-and-rain-exclusion.

The two existing graphs measure hydrolysis in extracts and dry mass loss. The French field study adds litter microbial lipid measurements under an imposed rainfall contrast.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field microbial response with its forest, litter-species and installation-level scope.

- Check litter-trap material, elapsed field time and plot-vs-bag replication.
- Check the field interaction and both oak-forest nulls against Table 2 and the original Fig. 4.
- Separate rainfall contrasts in the receiving environment from donor effects, species summaries and biomass estimates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.62854e626f; Plant litterfall definition and GOLD source path 5992. | supports | GOLD source 5992 denotes fallen leaves under terrestrial plant litterfall, with five organism assertions. Aupic-Samain and colleagues independently collected newly fallen oak leaves and pine needles in litter traps. The communities were assayed on the recovered litter itself. |
| E2 | DOI:10.1016/j.soilbio.2020.108122; Methods §§2.1–2.3 and 2.7. Results §3.2, Table 2, Figs. 3a–b and 4a–b. HAL journal pre-proof pp. 36, 40–41. | supports | Aupic-Samain et al., Methods §§2.1–2.3 and Fig. 1. Freshly fallen oak leaves and pine needles from the rain-exclusion and natural-rainfall plots at three French forests were redistributed among those forests in December 2014. The exclusion devices removed about 30% of rainfall. The authors recovered the litter after 730 days. The 180 bags represented three forest sites, three litter species, two donor rainfall regimes and two recipient rainfall regimes, with five bags per combination. Each forest had one rain-exclusion installation. The bags sampled each plot repeatedly in space. Aupic-Samain et al., Methods §2.7, Results §3.2, Table 2 and Fig. 4a. In natural rainfall and rain exclusion respectively, the bacterial lipid biomarker means on recovered litter were approximately 166 and 163 µg/g at the downy oak forest, 174 and 165 at the holm oak forest, and 168 and 218 at Font-Blanche, the Aleppo pine forest. Only the two Font-Blanche means carried different comparison letters. Bars show means and SE for 30 bags per forest and recipient regime. The forest-by-rainfall interaction had F = 3.4 and P &lt; 0.05. The overall rainfall term was nonsignificant (F = 0.9). The mass of selected phospholipid fatty acids in freeze-dried litter provided the bacterial biomass index. |
| E3 | DOI:10.1016/j.soilbio.2020.108122; Approximate means from bar tops in Figs. 3 and 4, field design from §§2.1–2.3. Means use µg per g litter. | supports | Aupic-Samain et al., Results §3.2, Table 2 and Fig. 4b. The fungal lipid biomarker means were approximately 183 and 180 µg/g litter at the downy oak forest, 190 and 180 at the holm oak forest, and 184 and 240 at Font-Blanche under natural rainfall and rain exclusion. Only the Font-Blanche comparison had different letters. The authors describe a 29% increase there in both fungal and bacterial biomarker indices. Means are plotted with SE, with 30 bags in each forest and recipient regime. The forest-by-rainfall interaction had F = 3.4 and P &lt; 0.05. The overall rainfall term was nonsignificant (F = 1.5). Aupic-Samain et al., Table 2 and Fig. 3a–b. Across the three forests and both rainfall regimes, the bacterial lipid means on downy oak, holm oak and Aleppo pine litter were approximately 193, 167 and 167 µg/g litter. Corresponding fungal lipid means were approximately 211, 184 and 184 µg/g. Each mean and SE summarizes 60 litterbags. Downy oak carried a different letter from the other two litter types in both comparisons. The species tests gave F = 7.6 for the bacterial index and F = 7.5 for the fungal index, both P &lt; 0.001. The donor-plot rainfall regime dropped out of the selected models. |

## Limits And Additional Notes

- The three forests had one rain-exclusion installation apiece. Comparisons within one forest shared the recipient plot. The 30 bags in a site-by-rainfall group were litter subsamples.
- The lipid concentrations estimate bacterial and fungal biomass from marker compounds per gram of litter. The study supplies neither absolute microbial cell counts nor litter respiration measurements.
- Figure numbers are approximate readings of plotted means. The treatment estimates concern the receiving environment over two years. The donor-plot treatment was absent from the selected models.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T045055Z-font-blanche-forest-leaf-litterfall-and-rain-exclusion
kind: record
repository: CultureBotAI/HabitatMech
title: Review rain exclusion and community lipid measurements on fallen leaves
started_at: '2026-12-19T04:49:18.212076Z'
finished_at: '2026-12-19T04:50:55.202056Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full primary in the authors’ repository, checked the
    plotted means against the printed axes and distinguished plot and bag replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Newly fallen leaves and needles decomposed in forest-floor bags for 730 days.
  Rain exclusion increased the bacterial and fungal lipid indices at Font-Blanche.
  The same contrasts at the two oak forests were nonsignificant. Across sites, downy
  oak litter had higher concentrations of both sets of lipid markers than holm oak
  litter and pine needles.
source:
  git_revision: 86cf9690e9147ab3c46fd19a2fd838e341d4b983
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/leaves.yaml
    sha256: e25044a27c76d21fbd157e2d9789a995f119d814c68890b79c52cea1115b8877
    role: target
  - path: reviews/structured/20261216T014427Z-changbai-leaf-litterfall/review.yaml
    sha256: dd342ef13d5337cc855bd82a98ffceb83161350b6996a50532e1dece9c2a464a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.62854e626f
  label: leaf litterfall
  path: data/habitats/terrestrial/leaves.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Authoritative study graph
scope:
  description: Newly fallen leaves and needles decomposed in forest-floor bags for
    730 days. Rain exclusion increased the bacterial and fungal lipid indices at Font-Blanche.
    The same contrasts at the two oak forests were nonsignificant. Across sites, downy
    oak litter had higher concentrations of both sets of lipid markers than holm oak
    litter and pine needles.
  selection: GOLD source 5992 denotes fallen leaves under terrestrial plant litterfall,
    with five organism assertions. Aupic-Samain and colleagues independently collected
    newly fallen oak leaves and pine needles in litter traps. The communities were
    assayed on the recovered litter itself.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.62854e626f
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.62854e626f
  locator: Plant litterfall definition and GOLD source path 5992.
  summary: GOLD source 5992 denotes fallen leaves under terrestrial plant litterfall,
    with five organism assertions. Aupic-Samain and colleagues independently collected
    newly fallen oak leaves and pine needles in litter traps. The communities were
    assayed on the recovered litter itself.
  snapshot_sha256: e25044a27c76d21fbd157e2d9789a995f119d814c68890b79c52cea1115b8877
  accessed_at: '2026-12-19T04:50:55.202056Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2020.108122
  locator: Methods §§2.1–2.3 and 2.7. Results §3.2, Table 2, Figs. 3a–b and 4a–b.
    HAL journal pre-proof pp. 36, 40–41.
  summary: Aupic-Samain et al., Methods §§2.1–2.3 and Fig. 1. Freshly fallen oak leaves
    and pine needles from the rain-exclusion and natural-rainfall plots at three French
    forests were redistributed among those forests in December 2014. The exclusion
    devices removed about 30% of rainfall. The authors recovered the litter after
    730 days. The 180 bags represented three forest sites, three litter species, two
    donor rainfall regimes and two recipient rainfall regimes, with five bags per
    combination. Each forest had one rain-exclusion installation. The bags sampled
    each plot repeatedly in space. Aupic-Samain et al., Methods §2.7, Results §3.2,
    Table 2 and Fig. 4a. In natural rainfall and rain exclusion respectively, the
    bacterial lipid biomarker means on recovered litter were approximately 166 and
    163 µg/g at the downy oak forest, 174 and 165 at the holm oak forest, and 168
    and 218 at Font-Blanche, the Aleppo pine forest. Only the two Font-Blanche means
    carried different comparison letters. Bars show means and SE for 30 bags per forest
    and recipient regime. The forest-by-rainfall interaction had F = 3.4 and P < 0.05.
    The overall rainfall term was nonsignificant (F = 0.9). The mass of selected phospholipid
    fatty acids in freeze-dried litter provided the bacterial biomass index.
  snapshot_sha256: f0b7871bb6fb630188d2bd89c67835b5dcd6e064eeec9c66e020dc69d89d976e
  accessed_at: '2026-12-19T04:50:55.202056Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2020.108122
  locator: Approximate means from bar tops in Figs. 3 and 4, field design from §§2.1–2.3.
    Means use µg per g litter.
  summary: Aupic-Samain et al., Results §3.2, Table 2 and Fig. 4b. The fungal lipid
    biomarker means were approximately 183 and 180 µg/g litter at the downy oak forest,
    190 and 180 at the holm oak forest, and 184 and 240 at Font-Blanche under natural
    rainfall and rain exclusion. Only the Font-Blanche comparison had different letters.
    The authors describe a 29% increase there in both fungal and bacterial biomarker
    indices. Means are plotted with SE, with 30 bags in each forest and recipient
    regime. The forest-by-rainfall interaction had F = 3.4 and P < 0.05. The overall
    rainfall term was nonsignificant (F = 1.5). Aupic-Samain et al., Table 2 and Fig.
    3a–b. Across the three forests and both rainfall regimes, the bacterial lipid
    means on downy oak, holm oak and Aleppo pine litter were approximately 193, 167
    and 167 µg/g litter. Corresponding fungal lipid means were approximately 211,
    184 and 184 µg/g. Each mean and SE summarizes 60 litterbags. Downy oak carried
    a different letter from the other two litter types in both comparisons. The species
    tests gave F = 7.6 for the bacterial index and F = 7.5 for the fungal index, both
    P < 0.001. The donor-plot rainfall regime dropped out of the selected models.
  snapshot_sha256: 84e851616cdd95f9742593f6a4fd377011f2c7be7fe6ee6b321e749bc07e4723
  accessed_at: '2026-12-19T04:50:55.202056Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/leaves.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/font-blanche-forest-leaf-litterfall-and-rain-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/font-blanche-forest-leaf-litterfall-and-rain-exclusion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/font-blanche-forest-leaf-litterfall-and-rain-exclusion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rainfall and litter-substrate effects on microbial lipid concentrations
  outcome: supported
  summary: Aupic-Samain et al., Methods §2.7, Results §3.2, Table 2 and Fig. 4a. In
    natural rainfall and rain exclusion respectively, the bacterial lipid biomarker
    means on recovered litter were approximately 166 and 163 µg/g at the downy oak
    forest, 174 and 165 at the holm oak forest, and 168 and 218 at Font-Blanche, the
    Aleppo pine forest. Only the two Font-Blanche means carried different comparison
    letters. Bars show means and SE for 30 bags per forest and recipient regime. The
    forest-by-rainfall interaction had F = 3.4 and P < 0.05. The overall rainfall
    term was nonsignificant (F = 0.9). The mass of selected phospholipid fatty acids
    in freeze-dried litter provided the bacterial biomass index. Aupic-Samain et al.,
    Results §3.2, Table 2 and Fig. 4b. The fungal lipid biomarker means were approximately
    183 and 180 µg/g litter at the downy oak forest, 190 and 180 at the holm oak forest,
    and 184 and 240 at Font-Blanche under natural rainfall and rain exclusion. Only
    the Font-Blanche comparison had different letters. The authors describe a 29%
    increase there in both fungal and bacterial biomarker indices. Means are plotted
    with SE, with 30 bags in each forest and recipient regime. The forest-by-rainfall
    interaction had F = 3.4 and P < 0.05. The overall rainfall term was nonsignificant
    (F = 1.5).
  target_ids:
  - habitatmech:GOLD.62854e626f
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: font-blanche-forest-leaf-litterfall-and-rain-exclusion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The leaf litterfall record lacks the direct community response measured on
    litter under field rain exclusion
  description: The two existing graphs measure hydrolysis in extracts and dry mass
    loss. The French field study adds litter microbial lipid measurements under an
    imposed rainfall contrast.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.62854e626f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field microbial response with its forest, litter-species
    and installation-level scope.
  finding_ids:
  - F1
  acceptance_checks:
  - Check litter-trap material, elapsed field time and plot-vs-bag replication.
  - Check the field interaction and both oak-forest nulls against Table 2 and the
    original Fig. 4.
  - Separate rainfall contrasts in the receiving environment from donor effects, species
    summaries and biomass estimates.
  target_ids:
  - habitatmech:GOLD.62854e626f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Authoritative study graph
limitations:
- The three forests had one rain-exclusion installation apiece. Comparisons within
  one forest shared the recipient plot. The 30 bags in a site-by-rainfall group were
  litter subsamples.
- The lipid concentrations estimate bacterial and fungal biomass from marker compounds
  per gram of litter. The study supplies neither absolute microbial cell counts nor
  litter respiration measurements.
- Figure numbers are approximate readings of plotted means. The treatment estimates
  concern the receiving environment over two years. The donor-plot treatment was absent
  from the selected models.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T014427Z-changbai-leaf-litterfall
  relationship: Changbai examined loss of mass under seasonal light conditions. The
    French forests furnished a separate field treatment and measured community lipid
    markers on the recovered plant material.
```
