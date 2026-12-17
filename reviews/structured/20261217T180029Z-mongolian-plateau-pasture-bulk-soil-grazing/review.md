# Review the Inner Mongolia sheep-pasture grazing trial on bulk soil

- Review: 20261217T180029Z-mongolian-plateau-pasture-bulk-soil-grazing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:54:38.531986Z
- Finished UTC: 2026-12-17T18:00:29.038776Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Heavy grazing plots had larger Actinobacteria and Ascomycota read shares than ungrazed plots. The authors found no significant difference in bacterial or fungal richness across the four stocking intensities in the non-adhering soil.

## Scope And Provenance

Assess plot-level bacterial and fungal composition and richness in the separated pasture soil.

Selection: Yang and colleagues sampled sheep-grazing paddocks on the Inner Mongolia Plateau. At each of 30 grass bunches per plot, from the surface to 15 cm, they separated the loose non-rhizosphere soil by shaking. The soil that still adhered to the roots was brushed off and analyzed separately. Loose material was composited once per plot.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c914e73a3654569d66b1a397a1bee05222a624c8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3f7014837a | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml | generated | pasture bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3f7014837a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3f7014837a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3f7014837a | The native validation passed. |

## Scientific And Domain Assessments

### Grazing intensity and microbial composition in non-adhering soil of an Inner Mongolia pasture

evidence: supported. Targets: habitatmech:GOLD.3f7014837a.

Yang and colleagues sampled sheep-grazing paddocks on the Inner Mongolia Plateau. At each of 30 grass bunches per plot, from the surface to 15 cm, they separated the loose non-rhizosphere soil by shaking. The soil that still adhered to the roots was brushed off and analyzed separately. Loose material was composited once per plot. In a randomized complete block experiment starting in 2004, twelve fenced 4.4 ha paddocks received zero, light, moderate or heavy sheep grazing, three plots per intensity. Surface soil was sampled in late August 2018. The stocking intensities were 0, 0.15, 0.30 and 0.45 sheep units ha⁻¹ month⁻¹. Actinobacteria accounted for 22.95%, 26.73%, 24.58% and 32.40% of bacterial reads in the non-adhering fraction from zero through heavy grazing. The four-treatment ANOVA was F = 36.88, P &lt; 0.001 (Tables A2 and A4). Ascomycota accounted for 31.07%, 33.75%, 38.07% and 51.60% of fungal reads in the same four groups. The four-treatment ANOVA was F = 68.73, P &lt; 0.001 (Tables A2 and A4). Figure 2 reports no significant grazing-intensity effect on bacterial or fungal OTU richness in this soil fraction. Using the three non-rhizosphere samples per arm in Table A1, the arithmetic means for ungrazed and heavily grazed soil were 3,132.3 and 2,984.3 bacterial OTUs and 1,517 and 1,368 fungal OTUs. The read percentages have separate bacterial and fungal denominators. They measure relative composition at one sampling date. Cell densities, absolute fungal mass and the causal contribution of trampling, plant turnover or soil nutrients were unresolved.

## Findings

### F1: Randomized pasture plots support an experiment on bacterial and fungal read proportions

minor / open / confirmed; issue key: mongolian-plateau-pasture-bulk-soil-grazing.

Heavy grazing plots had larger Actinobacteria and Ascomycota read shares than ungrazed plots. The authors found no significant difference in bacterial or fungal richness across the four stocking intensities in the non-adhering soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the randomized grazing treatment and the measured non-adhering soil microbial community contrasts.

- Preserve the previous three studies and the existing native identity and source attestation.
- Retain the field plot unit and distinct loose and root-adhering soil compartments.
- Retain the richness null and distinguish sequencing proportions from absolute populations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.3f7014837a; GOLD pasture bulk soil identity, source path and existing graph owners. | supports | Yang and colleagues sampled sheep-grazing paddocks on the Inner Mongolia Plateau. At each of 30 grass bunches per plot, from the surface to 15 cm, they separated the loose non-rhizosphere soil by shaking. The soil that still adhered to the roots was brushed off and analyzed separately. Loose material was composited once per plot. |
| E2 | DOI:10.1002/ece3.10300; Yang et al. §2.1–2.3, sample collection and grazing treatment layout. | supports | In a randomized complete block experiment starting in 2004, twelve fenced 4.4 ha paddocks received zero, light, moderate or heavy sheep grazing, three plots per intensity. Surface soil was sampled in late August 2018. The stocking intensities were 0, 0.15, 0.30 and 0.45 sheep units ha⁻¹ month⁻¹. |
| E3 | DOI:10.1002/ece3.10300; Figure 2 and Tables A1, A2 and A4, soil community proportions, group test and richness. | supports | Actinobacteria accounted for 22.95%, 26.73%, 24.58% and 32.40% of bacterial reads in the non-adhering fraction from zero through heavy grazing. The four-treatment ANOVA was F = 36.88, P &lt; 0.001 (Tables A2 and A4). Ascomycota accounted for 31.07%, 33.75%, 38.07% and 51.60% of fungal reads in the same four groups. The four-treatment ANOVA was F = 68.73, P &lt; 0.001 (Tables A2 and A4). Figure 2 reports no significant grazing-intensity effect on bacterial or fungal OTU richness in this soil fraction. Using the three non-rhizosphere samples per arm in Table A1, the arithmetic means for ungrazed and heavily grazed soil were 3,132.3 and 2,984.3 bacterial OTUs and 1,517 and 1,368 fungal OTUs. The read percentages have separate bacterial and fungal denominators. They measure relative composition at one sampling date. Cell densities, absolute fungal mass and the causal contribution of trampling, plant turnover or soil nutrients were unresolved. |
| E4 | 20261217T055037Z-reporoa-pasture-bulk-soil-carbon-and-irrigation; Earlier Reporoa irrigation and soil stocks study. | supports | The three earlier pasture bulk soil studies examined necromass-carbon recovery, long-term fertilizer effects on soil phosphorus, and irrigation and soil carbon and nitrogen stocks. This field experiment addresses microbial community composition in a separately collected non-adhering soil fraction under grazing. |

## Limits And Additional Notes

- The read percentages have separate bacterial and fungal denominators. They measure relative composition at one sampling date. Cell densities, absolute fungal mass and the causal contribution of trampling, plant turnover or soil nutrients were unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T180029Z-mongolian-plateau-pasture-bulk-soil-grazing
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Inner Mongolia sheep-pasture grazing trial on bulk soil
started_at: '2026-12-17T17:54:38.531986Z'
finished_at: '2026-12-17T18:00:29.038776Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I verified the native source context and checked Tables A1,
    A2 and A4 against the original. I recalculated richness from the individual rows
    and checked the field units and compartment assignment with an independent reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Heavy grazing plots had larger Actinobacteria and Ascomycota read shares
  than ungrazed plots. The authors found no significant difference in bacterial or
  fungal richness across the four stocking intensities in the non-adhering soil.
source:
  git_revision: c914e73a3654569d66b1a397a1bee05222a624c8
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    sha256: 3881a2e909e1cbf0c5823c9964a5f4862a16e508d8b0bce24e05604fd129d805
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
  - path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
    sha256: aba58831654726535b00c3b6877a4723d89b3657a4459e3c67d86f5fa4ab9308
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T055037Z-reporoa-pasture-bulk-soil-carbon-and-irrigation/review.yaml
    sha256: c336d579d1d2380d5f214db10aa8b61e1754d1aa837aaf575bba49073e31a5b7
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.3f7014837a
  label: pasture bulk soil
  path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative study graph
scope:
  description: Assess plot-level bacterial and fungal composition and richness in
    the separated pasture soil.
  selection: Yang and colleagues sampled sheep-grazing paddocks on the Inner Mongolia
    Plateau. At each of 30 grass bunches per plot, from the surface to 15 cm, they
    separated the loose non-rhizosphere soil by shaking. The soil that still adhered
    to the roots was brushed off and analyzed separately. Loose material was composited
    once per plot.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3f7014837a
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.3f7014837a
  locator: GOLD pasture bulk soil identity, source path and existing graph owners.
  summary: Yang and colleagues sampled sheep-grazing paddocks on the Inner Mongolia
    Plateau. At each of 30 grass bunches per plot, from the surface to 15 cm, they
    separated the loose non-rhizosphere soil by shaking. The soil that still adhered
    to the roots was brushed off and analyzed separately. Loose material was composited
    once per plot.
  snapshot_sha256: aba58831654726535b00c3b6877a4723d89b3657a4459e3c67d86f5fa4ab9308
  accessed_at: '2026-12-17T18:00:29.038776Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1002/ece3.10300
  locator: Yang et al. §2.1–2.3, sample collection and grazing treatment layout.
  summary: In a randomized complete block experiment starting in 2004, twelve fenced
    4.4 ha paddocks received zero, light, moderate or heavy sheep grazing, three plots
    per intensity. Surface soil was sampled in late August 2018. The stocking intensities
    were 0, 0.15, 0.30 and 0.45 sheep units ha⁻¹ month⁻¹.
  snapshot_sha256: 02b52b438fd45519f7c953eb7eac7c628c6583d68c83605fb31fc9c528a219c2
  accessed_at: '2026-12-17T18:00:29.038776Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1002/ece3.10300
  locator: Figure 2 and Tables A1, A2 and A4, soil community proportions, group test
    and richness.
  summary: Actinobacteria accounted for 22.95%, 26.73%, 24.58% and 32.40% of bacterial
    reads in the non-adhering fraction from zero through heavy grazing. The four-treatment
    ANOVA was F = 36.88, P < 0.001 (Tables A2 and A4). Ascomycota accounted for 31.07%,
    33.75%, 38.07% and 51.60% of fungal reads in the same four groups. The four-treatment
    ANOVA was F = 68.73, P < 0.001 (Tables A2 and A4). Figure 2 reports no significant
    grazing-intensity effect on bacterial or fungal OTU richness in this soil fraction.
    Using the three non-rhizosphere samples per arm in Table A1, the arithmetic means
    for ungrazed and heavily grazed soil were 3,132.3 and 2,984.3 bacterial OTUs and
    1,517 and 1,368 fungal OTUs. The read percentages have separate bacterial and
    fungal denominators. They measure relative composition at one sampling date. Cell
    densities, absolute fungal mass and the causal contribution of trampling, plant
    turnover or soil nutrients were unresolved.
  snapshot_sha256: 16baf6f0cf2531998a900d9dc56f452922d02ee8d955d8d8fda84f34885e95e5
  accessed_at: '2026-12-17T18:00:29.038776Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261217T055037Z-reporoa-pasture-bulk-soil-carbon-and-irrigation
  locator: Earlier Reporoa irrigation and soil stocks study.
  summary: The three earlier pasture bulk soil studies examined necromass-carbon recovery,
    long-term fertilizer effects on soil phosphorus, and irrigation and soil carbon
    and nitrogen stocks. This field experiment addresses microbial community composition
    in a separately collected non-adhering soil fraction under grazing.
  snapshot_sha256: c336d579d1d2380d5f214db10aa8b61e1754d1aa837aaf575bba49073e31a5b7
  accessed_at: '2026-12-17T18:00:29.038776Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mongolian-plateau-pasture-bulk-soil-grazing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mongolian-plateau-pasture-bulk-soil-grazing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/mongolian-plateau-pasture-bulk-soil-grazing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Grazing intensity and microbial composition in non-adhering soil of an Inner
    Mongolia pasture
  outcome: supported
  summary: Yang and colleagues sampled sheep-grazing paddocks on the Inner Mongolia
    Plateau. At each of 30 grass bunches per plot, from the surface to 15 cm, they
    separated the loose non-rhizosphere soil by shaking. The soil that still adhered
    to the roots was brushed off and analyzed separately. Loose material was composited
    once per plot. In a randomized complete block experiment starting in 2004, twelve
    fenced 4.4 ha paddocks received zero, light, moderate or heavy sheep grazing,
    three plots per intensity. Surface soil was sampled in late August 2018. The stocking
    intensities were 0, 0.15, 0.30 and 0.45 sheep units ha⁻¹ month⁻¹. Actinobacteria
    accounted for 22.95%, 26.73%, 24.58% and 32.40% of bacterial reads in the non-adhering
    fraction from zero through heavy grazing. The four-treatment ANOVA was F = 36.88,
    P < 0.001 (Tables A2 and A4). Ascomycota accounted for 31.07%, 33.75%, 38.07%
    and 51.60% of fungal reads in the same four groups. The four-treatment ANOVA was
    F = 68.73, P < 0.001 (Tables A2 and A4). Figure 2 reports no significant grazing-intensity
    effect on bacterial or fungal OTU richness in this soil fraction. Using the three
    non-rhizosphere samples per arm in Table A1, the arithmetic means for ungrazed
    and heavily grazed soil were 3,132.3 and 2,984.3 bacterial OTUs and 1,517 and
    1,368 fungal OTUs. The read percentages have separate bacterial and fungal denominators.
    They measure relative composition at one sampling date. Cell densities, absolute
    fungal mass and the causal contribution of trampling, plant turnover or soil nutrients
    were unresolved.
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: mongolian-plateau-pasture-bulk-soil-grazing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Randomized pasture plots support an experiment on bacterial and fungal read
    proportions
  description: Heavy grazing plots had larger Actinobacteria and Ascomycota read shares
    than ungrazed plots. The authors found no significant difference in bacterial
    or fungal richness across the four stocking intensities in the non-adhering soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the randomized grazing treatment and the measured non-adhering
    soil microbial community contrasts.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the previous three studies and the existing native identity and source
    attestation.
  - Retain the field plot unit and distinct loose and root-adhering soil compartments.
  - Retain the richness null and distinguish sequencing proportions from absolute
    populations.
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative study graph
limitations:
- The read percentages have separate bacterial and fungal denominators. They measure
  relative composition at one sampling date. Cell densities, absolute fungal mass
  and the causal contribution of trampling, plant turnover or soil nutrients were
  unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T055037Z-reporoa-pasture-bulk-soil-carbon-and-irrigation
  relationship: The three earlier pasture bulk soil studies examined necromass-carbon
    recovery, long-term fertilizer effects on soil phosphorus, and irrigation and
    soil carbon and nitrogen stocks. This field experiment addresses microbial community
    composition in a separately collected non-adhering soil fraction under grazing.
```
