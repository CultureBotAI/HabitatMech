# Thickness and carbon storage in fertilized deep organic tundra soil near Toolik Lake

- Review: 20261216T130101Z-toolik-tundra-organic-horizon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:59:07.772147Z
- Finished UTC: 2026-12-16T13:01:01.076426Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mack et al. established four replicate field blocks in moist acidic tundra near Toolik Lake, Alaska. Each block contained four 5 × 20 m plots with randomly assigned treatments. The study compared a control plot and a plot receiving annual N and P in each block, beginning in spring 1981. In late July 2000 five destructive quadrats per plot supplied separate organic soil monoliths. The authors combined quadrat subsamples by plot for elemental analysis. Supplementary Table 1 gives mean thickness of the deep organic layer as 11.6 ± 1.7 cm in controls and 6.8 ± 1.1 cm after fertilization (mean ± SE, n = 4 plots per treatment, nested ANOVA P &lt; 0.01). Thickness is the extent of organic soil below the upper 5 cm. Figure 2b shows approximately 3,100 g C/m² in the deep organic soil of control plots and 1,900 g C/m² in fertilized plots (graphical estimates of means, bars ± 1 SE, n = 4 plots per treatment, P &lt; 0.05). The investigators estimated stock per quadrat from soil mass and the plot-level carbon concentration.

## Scope And Provenance

Review the controlled field comparison in separately sampled organic soil of an Alaskan tundra.

Selection: GOLD records an organic layer of tundra soil under node 7801, with zero organism, study and biosample assertions in the frozen inventory. The field plots near Toolik Lake furnish an independently documented example. The sampled material is the organic soil deeper than 5 cm and above the mineral soil. Surface litter, roots and mineral soil were separate compartments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9c5489a2c7 | data/habitats/terrestrial/organic_layer.yaml | generated | tundra soil organic horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9c5489a2c7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9c5489a2c7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9c5489a2c7 | The native validation passed. |

## Scientific And Domain Assessments

### Deep organic soil thickness and carbon stock under long-term field fertilization

evidence: supported. Targets: habitatmech:GOLD.9c5489a2c7.

Supplementary Table 1 gives mean thickness of the deep organic layer as 11.6 ± 1.7 cm in controls and 6.8 ± 1.1 cm after fertilization (mean ± SE, n = 4 plots per treatment, nested ANOVA P &lt; 0.01). Thickness is the extent of organic soil below the upper 5 cm. Figure 2b shows approximately 3,100 g C/m² in the deep organic soil of control plots and 1,900 g C/m² in fertilized plots (graphical estimates of means, bars ± 1 SE, n = 4 plots per treatment, P &lt; 0.05). The investigators estimated stock per quadrat from soil mass and the plot-level carbon concentration.

## Findings

### F1: The tundra organic horizon lacks direct field evidence for long-term nutrient effects on thickness and stored carbon

minor / open / confirmed; issue key: toolik-tundra-organic-horizon.

The existing Abisko incubation measures how supplied compounds contribute carbon to extractable microbial lipids. It gives no field-scale carbon stock or layer-thickness comparison under long-term nutrient addition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Toolik field comparison of deep organic soil thickness and estimated carbon stock after long-term combined N and P addition.

- Verify the control, plot-scale treatment replication, organic layer boundary and distinction between measured thickness and estimated stock.
- Preserve the original Abisko graph, habitat identity and previous history. Check native canary, schema and strict evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/organic_layer.yaml; GOLD node 7801, primary organic layer graph and source hierarchy | supports | GOLD records an organic layer of tundra soil under node 7801, with zero organism, study and biosample assertions in the frozen inventory. The field plots near Toolik Lake furnish an independently documented example. The sampled material is the organic soil deeper than 5 cm and above the mineral soil. Surface litter, roots and mineral soil were separate compartments. The existing Abisko incubation measures how supplied compounds contribute carbon to extractable microbial lipids. It gives no field-scale carbon stock or layer-thickness comparison under long-term nutrient addition. |
| E2 | DOI:10.1038/nature02887; Mack et al. 2004, Methods pp. 442–443 and Results p. 441 | supports | Mack et al. established four replicate field blocks in moist acidic tundra near Toolik Lake, Alaska. Each block contained four 5 × 20 m plots with randomly assigned treatments. The study compared a control plot and a plot receiving annual N and P in each block, beginning in spring 1981. In late July 2000 five destructive quadrats per plot supplied separate organic soil monoliths. The authors combined quadrat subsamples by plot for elemental analysis. This is a single harvest after 20 annual applications in one tundra ecosystem. The graph compares endpoint soil thickness and carbon stocks. The experiment provides no separate nitrogen-only or phosphorus-only estimate for this contrast, no paired initial carbon inventory and no direct decomposition or soil carbon flux measurement. The authors found no significant treatment difference in deep organic soil carbon percentage or bulk density. |
| E3 | https://static-content.springer.com/esm/art%3A10.1038%2Fnature02887/MediaObjects/41586_2004_BFnature02887_MOESM2_ESM.doc; Original Supplementary Table 1, depth row, deep organic (&gt;5 cm) columns | supports | Supplementary Table 1 gives mean thickness of the deep organic layer as 11.6 ± 1.7 cm in controls and 6.8 ± 1.1 cm after fertilization (mean ± SE, n = 4 plots per treatment, nested ANOVA P &lt; 0.01). Thickness is the extent of organic soil below the upper 5 cm. |
| E4 | https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fnature02887/MediaObjects/41586_2004_Article_BFnature02887_Fig2_HTML.jpg; Original Figure 2b, organic soil (&gt;5 cm) paired bars, caption p. 441 | supports | Figure 2b shows approximately 3,100 g C/m² in the deep organic soil of control plots and 1,900 g C/m² in fertilized plots (graphical estimates of means, bars ± 1 SE, n = 4 plots per treatment, P &lt; 0.05). The investigators estimated stock per quadrat from soil mass and the plot-level carbon concentration. |

## Limits And Additional Notes

- This is a single harvest after 20 annual applications in one tundra ecosystem. The graph compares endpoint soil thickness and carbon stocks. The experiment provides no separate nitrogen-only or phosphorus-only estimate for this contrast, no paired initial carbon inventory and no direct decomposition or soil carbon flux measurement. The authors found no significant treatment difference in deep organic soil carbon percentage or bulk density.
- GOLD records an organic layer of tundra soil under node 7801, with zero organism, study and biosample assertions in the frozen inventory. The field plots near Toolik Lake furnish an independently documented example. The sampled material is the organic soil deeper than 5 cm and above the mineral soil. Surface litter, roots and mineral soil were separate compartments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T130101Z-toolik-tundra-organic-horizon
kind: record
repository: CultureBotAI/HabitatMech
title: Thickness and carbon storage in fertilized deep organic tundra soil near Toolik
  Lake
started_at: '2026-12-16T12:59:07.772147Z'
finished_at: '2026-12-16T13:01:01.076426Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original paper, supplement and figure
    and compared the source node and existing graph. An independent reader corroborated
    treatment assignment, means, units, inferential tests and the stock calculation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mack et al. established four replicate field blocks in moist acidic tundra
  near Toolik Lake, Alaska. Each block contained four 5 × 20 m plots with randomly
  assigned treatments. The study compared a control plot and a plot receiving annual
  N and P in each block, beginning in spring 1981. In late July 2000 five destructive
  quadrats per plot supplied separate organic soil monoliths. The authors combined
  quadrat subsamples by plot for elemental analysis. Supplementary Table 1 gives mean
  thickness of the deep organic layer as 11.6 ± 1.7 cm in controls and 6.8 ± 1.1 cm
  after fertilization (mean ± SE, n = 4 plots per treatment, nested ANOVA P < 0.01).
  Thickness is the extent of organic soil below the upper 5 cm. Figure 2b shows approximately
  3,100 g C/m² in the deep organic soil of control plots and 1,900 g C/m² in fertilized
  plots (graphical estimates of means, bars ± 1 SE, n = 4 plots per treatment, P <
  0.05). The investigators estimated stock per quadrat from soil mass and the plot-level
  carbon concentration.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/organic_layer.yaml
    sha256: cb5cf71dc57d61936b535c7238db8e513425e41fd811151c00e111c951ee2ae7
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T124552Z-organic-layer-current-applied-followup/review.yaml
    sha256: 938fbfb833a33754d17ce7d8dbd9c168fea78a15283db8b5cdb6866d1e7ae3e1
    role: context
targets:
- target_id: habitatmech:GOLD.9c5489a2c7
  label: tundra soil organic horizon
  path: data/habitats/terrestrial/organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_layer.yaml
    role: Authoritative study graph
scope:
  description: Review the controlled field comparison in separately sampled organic
    soil of an Alaskan tundra.
  selection: GOLD records an organic layer of tundra soil under node 7801, with zero
    organism, study and biosample assertions in the frozen inventory. The field plots
    near Toolik Lake furnish an independently documented example. The sampled material
    is the organic soil deeper than 5 cm and above the mineral soil. Surface litter,
    roots and mineral soil were separate compartments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9c5489a2c7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/organic_layer.yaml
  locator: GOLD node 7801, primary organic layer graph and source hierarchy
  summary: GOLD records an organic layer of tundra soil under node 7801, with zero
    organism, study and biosample assertions in the frozen inventory. The field plots
    near Toolik Lake furnish an independently documented example. The sampled material
    is the organic soil deeper than 5 cm and above the mineral soil. Surface litter,
    roots and mineral soil were separate compartments. The existing Abisko incubation
    measures how supplied compounds contribute carbon to extractable microbial lipids.
    It gives no field-scale carbon stock or layer-thickness comparison under long-term
    nutrient addition.
  snapshot_sha256: cb5cf71dc57d61936b535c7238db8e513425e41fd811151c00e111c951ee2ae7
  accessed_at: '2026-12-16T13:01:01.076426Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/nature02887
  locator: Mack et al. 2004, Methods pp. 442–443 and Results p. 441
  summary: Mack et al. established four replicate field blocks in moist acidic tundra
    near Toolik Lake, Alaska. Each block contained four 5 × 20 m plots with randomly
    assigned treatments. The study compared a control plot and a plot receiving annual
    N and P in each block, beginning in spring 1981. In late July 2000 five destructive
    quadrats per plot supplied separate organic soil monoliths. The authors combined
    quadrat subsamples by plot for elemental analysis. This is a single harvest after
    20 annual applications in one tundra ecosystem. The graph compares endpoint soil
    thickness and carbon stocks. The experiment provides no separate nitrogen-only
    or phosphorus-only estimate for this contrast, no paired initial carbon inventory
    and no direct decomposition or soil carbon flux measurement. The authors found
    no significant treatment difference in deep organic soil carbon percentage or
    bulk density.
  snapshot_sha256: ba239041e59afe14b910a48db4afb61febec19e5b955c0fbeafffaa4a0507dab
  accessed_at: '2026-12-16T13:01:01.076426Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fnature02887/MediaObjects/41586_2004_BFnature02887_MOESM2_ESM.doc
  locator: Original Supplementary Table 1, depth row, deep organic (>5 cm) columns
  summary: Supplementary Table 1 gives mean thickness of the deep organic layer as
    11.6 ± 1.7 cm in controls and 6.8 ± 1.1 cm after fertilization (mean ± SE, n =
    4 plots per treatment, nested ANOVA P < 0.01). Thickness is the extent of organic
    soil below the upper 5 cm.
  snapshot_sha256: 07548689c187e2db67bd5681a5f547d586966b82189e3139fd4a42a9ebf9a75e
  accessed_at: '2026-12-16T13:01:01.076426Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fnature02887/MediaObjects/41586_2004_Article_BFnature02887_Fig2_HTML.jpg
  locator: Original Figure 2b, organic soil (>5 cm) paired bars, caption p. 441
  summary: Figure 2b shows approximately 3,100 g C/m² in the deep organic soil of
    control plots and 1,900 g C/m² in fertilized plots (graphical estimates of means,
    bars ± 1 SE, n = 4 plots per treatment, P < 0.05). The investigators estimated
    stock per quadrat from soil mass and the plot-level carbon concentration.
  snapshot_sha256: cceb234d0c138c3364e4856057850e6f34c6a625cc0f571e667ed7c6aa98c381
  accessed_at: '2026-12-16T13:01:01.076426Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/toolik-tundra-organic-horizon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/toolik-tundra-organic-horizon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/toolik-tundra-organic-horizon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Deep organic soil thickness and carbon stock under long-term field fertilization
  outcome: supported
  summary: Supplementary Table 1 gives mean thickness of the deep organic layer as
    11.6 ± 1.7 cm in controls and 6.8 ± 1.1 cm after fertilization (mean ± SE, n =
    4 plots per treatment, nested ANOVA P < 0.01). Thickness is the extent of organic
    soil below the upper 5 cm. Figure 2b shows approximately 3,100 g C/m² in the deep
    organic soil of control plots and 1,900 g C/m² in fertilized plots (graphical
    estimates of means, bars ± 1 SE, n = 4 plots per treatment, P < 0.05). The investigators
    estimated stock per quadrat from soil mass and the plot-level carbon concentration.
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: toolik-tundra-organic-horizon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tundra organic horizon lacks direct field evidence for long-term nutrient
    effects on thickness and stored carbon
  description: The existing Abisko incubation measures how supplied compounds contribute
    carbon to extractable microbial lipids. It gives no field-scale carbon stock or
    layer-thickness comparison under long-term nutrient addition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Toolik field comparison of deep organic soil thickness and
    estimated carbon stock after long-term combined N and P addition.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the control, plot-scale treatment replication, organic layer boundary and
    distinction between measured thickness and estimated stock.
  - Preserve the original Abisko graph, habitat identity and previous history. Check
    native canary, schema and strict evidence.
  target_ids:
  - habitatmech:GOLD.9c5489a2c7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/organic_layer.yaml
    role: Authoritative study graph
limitations:
- This is a single harvest after 20 annual applications in one tundra ecosystem. The
  graph compares endpoint soil thickness and carbon stocks. The experiment provides
  no separate nitrogen-only or phosphorus-only estimate for this contrast, no paired
  initial carbon inventory and no direct decomposition or soil carbon flux measurement.
  The authors found no significant treatment difference in deep organic soil carbon
  percentage or bulk density.
- GOLD records an organic layer of tundra soil under node 7801, with zero organism,
  study and biosample assertions in the frozen inventory. The field plots near Toolik
  Lake furnish an independently documented example. The sampled material is the organic
  soil deeper than 5 cm and above the mineral soil. Surface litter, roots and mineral
  soil were separate compartments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T124552Z-organic-layer-current-applied-followup
  relationship: Independent field study adds a new outcome to the previously reviewed
    organic layer material.
```
