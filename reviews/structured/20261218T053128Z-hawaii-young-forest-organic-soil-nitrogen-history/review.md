# Review first-time and long-term nitrogen additions to the young Hawaiian forest organic horizon

- Review: 20261218T053128Z-hawaii-young-forest-organic-soil-nitrogen-history
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:29:13.907873Z
- Finished UTC: 2026-12-18T05:31:28.649929Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the second post-application visit shown in Figure 5c, the first-time N treatment had a mean net mineralization rate of about −1.0 kg N ha⁻¹ d⁻¹; unfertilized controls were near −0.1 and the long-term N plots near +1.0 kg N ha⁻¹ d⁻¹. At the next visit the first-time mean had returned to about −0.2. These are approximate plotted means for the young-site organic horizon. The Results describe net immobilization after a first application. At the negative first-time point the printed B would, under the figure legend, indicate both fertilized means exceeded control. This conflicts with the plotted first-time value; its pairwise significance is unresolved.

## Scope And Provenance

Lohse and Matson sampled the 0–10 cm organic horizon at one approximately 300-year-old wet forest site on Hawai‘i. Unfertilized controls and long-term nitrogen plots were 20 × 20 m plots in an existing factorial field experiment, four per selected treatment. The authors separately established four previously unfertilized 10 × 10 m plots nearby for the first-time application. They do not describe random assignment of those four plots. At each visit five cores were combined per plot. The original treatments began in 1985; the selected summer 1998 application followed thirteen years of additions in the long-term plots.

Selection: The frozen GOLD tropical forest O-horizon path matches the sampled ten-centimetre organic layer at the young Hawaiian site. The older forest site and deep samples are excluded.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 38c6574ced86e9c9bb4b9adf6036a6fbb3cb2a3b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1683146938 | data/habitats/terrestrial/o_horizon_organic_layer.yaml | generated | tropical forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |

## Scientific And Domain Assessments

### Signed net nitrogen balances in young-site organic soil after contrasting field treatment histories

graph: concern. Targets: habitatmech:GOLD.1683146938.

Figure 5c and 5d show net mineralization and net nitrification rates from aerobic laboratory incubations of recovered field soil, reported on an area basis in kg N ha⁻¹ d⁻¹. The signed net mineralization balance tracks the change in extractable ammonium plus nitrate. Negative values indicate a net decline in that inorganic N pool. The net nitrification balance tracks nitrate. The authors give means ± SE across four plots per treatment in this young forest. The rates do not separately measure gross transformations, microbial biomass uptake or field nitrogen export. At the same second post-application visit the Figure 5d net nitrification means were approximately 1.9 kg N ha⁻¹ d⁻¹ in the long-term N plots, 0.3 in the first-time plots and near zero in controls. The A over this set denotes long-term N greater than control under the figure’s post-hoc criterion (P &lt; 0.01). The paper does not give an independent first-time versus control test for that visit. Separate monthly budget estimates are outside this point comparison.

## Findings

### F1: The long-term-only graph omits the lower first-time mineralization mean and types net assay balances as biological processes

minor / open / confirmed; issue key: hawaii-young-forest-organic-soil-nitrogen-history.

The same young-site assay includes a first fertilizer application with a negative net mineralization mean while the long-term treatment had a positive mean. The rates are calculated from extractable inorganic nitrogen and cannot identify separate biological gross rates. The significance legend disagrees with the first-time mean at the selected date.

## Recommended Actions And Acceptance Checks

### ACT1

Preserve the previously reported long-term comparisons, add the first-application plot context and signed net response with the conflicting test annotation explicit.

- Verify the three time-matched net mineralization means and separately read net nitrification.
- Retain units and laboratory/field distinction, five cores per plot and four plots per treatment.
- Keep the older NUMEX and Trocha Unión studies and their prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1890/03-5421; Study sites and experimental design, p. 1631–1632; soil methods p. 1636 | supports | Lohse and Matson sampled the 0–10 cm organic horizon at one approximately 300-year-old wet forest site on Hawai‘i. Unfertilized controls and long-term nitrogen plots were 20 × 20 m plots in an existing factorial field experiment, four per selected treatment. The authors separately established four previously unfertilized 10 × 10 m plots nearby for the first-time application. They do not describe random assignment of those four plots. At each visit five cores were combined per plot. The original treatments began in 1985; the selected summer 1998 application followed thirteen years of additions in the long-term plots. Figure 5c and 5d show net mineralization and net nitrification rates from aerobic laboratory incubations of recovered field soil, reported on an area basis in kg N ha⁻¹ d⁻¹. The signed net mineralization balance tracks the change in extractable ammonium plus nitrate. Negative values indicate a net decline in that inorganic N pool. The net nitrification balance tracks nitrate. The authors give means ± SE across four plots per treatment in this young forest. The rates do not separately measure gross transformations, microbial biomass uptake or field nitrogen export. |
| E2 | DOI:10.1890/03-5421; Figure 5c and caption p. 1640; Results p. 1639 | supports | At the second post-application visit shown in Figure 5c, the first-time N treatment had a mean net mineralization rate of about −1.0 kg N ha⁻¹ d⁻¹; unfertilized controls were near −0.1 and the long-term N plots near +1.0 kg N ha⁻¹ d⁻¹. At the next visit the first-time mean had returned to about −0.2. These are approximate plotted means for the young-site organic horizon. The Results describe net immobilization after a first application. At the negative first-time point the printed B would, under the figure legend, indicate both fertilized means exceeded control. This conflicts with the plotted first-time value; its pairwise significance is unresolved. |
| E3 | DOI:10.1890/03-5421; Figure 5d and caption, p. 1640, second post-application samples | supports | At the same second post-application visit the Figure 5d net nitrification means were approximately 1.9 kg N ha⁻¹ d⁻¹ in the long-term N plots, 0.3 in the first-time plots and near zero in controls. The A over this set denotes long-term N greater than control under the figure’s post-hoc criterion (P &lt; 0.01). The paper does not give an independent first-time versus control test for that visit. Separate monthly budget estimates are outside this point comparison. |

## Limits And Additional Notes

- Figure 5c and 5d show net mineralization and net nitrification rates from aerobic laboratory incubations of recovered field soil, reported on an area basis in kg N ha⁻¹ d⁻¹. The signed net mineralization balance tracks the change in extractable ammonium plus nitrate. Negative values indicate a net decline in that inorganic N pool. The net nitrification balance tracks nitrate. The authors give means ± SE across four plots per treatment in this young forest. The rates do not separately measure gross transformations, microbial biomass uptake or field nitrogen export.
- The Results describe net immobilization after a first application. At the negative first-time point the printed B would, under the figure legend, indicate both fertilized means exceeded control. This conflicts with the plotted first-time value; its pairwise significance is unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T053128Z-hawaii-young-forest-organic-soil-nitrogen-history
kind: record
repository: CultureBotAI/HabitatMech
title: Review first-time and long-term nitrogen additions to the young Hawaiian forest
  organic horizon
started_at: '2026-12-18T05:29:13.907873Z'
finished_at: '2026-12-18T05:31:28.649929Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field design, core pooling, laboratory net
    rates and Figure 5c/d on a common sampling occasion. Compared the plotted treatment
    means with the significance legend and the narrative.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the second post-application visit shown in Figure 5c, the first-time N
  treatment had a mean net mineralization rate of about −1.0 kg N ha⁻¹ d⁻¹; unfertilized
  controls were near −0.1 and the long-term N plots near +1.0 kg N ha⁻¹ d⁻¹. At the
  next visit the first-time mean had returned to about −0.2. These are approximate
  plotted means for the young-site organic horizon. The Results describe net immobilization
  after a first application. At the negative first-time point the printed B would,
  under the figure legend, indicate both fertilized means exceeded control. This conflicts
  with the plotted first-time value; its pairwise significance is unresolved.
source:
  git_revision: 38c6574ced86e9c9bb4b9adf6036a6fbb3cb2a3b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/o_horizon_organic_layer.yaml
    sha256: 85df351901e5fef30133321cdbc84e7ea3ddfc52a5c837e0ae78352e3ddb1421
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
    sha256: da63bc4ebac066b34530686e520afdc2129ccdbb7f1635f66908f1ab0986a59f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T154833Z-kosnipata-tropical-forest-organic-soil-priming/review.yaml
    sha256: 7983447b8fcbfff86929df2a6e62c6370c4c60832333baf8eb7a41ee4e5be43b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1683146938
  label: tropical forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
scope:
  description: Lohse and Matson sampled the 0–10 cm organic horizon at one approximately
    300-year-old wet forest site on Hawai‘i. Unfertilized controls and long-term nitrogen
    plots were 20 × 20 m plots in an existing factorial field experiment, four per
    selected treatment. The authors separately established four previously unfertilized
    10 × 10 m plots nearby for the first-time application. They do not describe random
    assignment of those four plots. At each visit five cores were combined per plot.
    The original treatments began in 1985; the selected summer 1998 application followed
    thirteen years of additions in the long-term plots.
  selection: The frozen GOLD tropical forest O-horizon path matches the sampled ten-centimetre
    organic layer at the young Hawaiian site. The older forest site and deep samples
    are excluded.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1683146938
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1890/03-5421
  locator: Study sites and experimental design, p. 1631–1632; soil methods p. 1636
  summary: Lohse and Matson sampled the 0–10 cm organic horizon at one approximately
    300-year-old wet forest site on Hawai‘i. Unfertilized controls and long-term nitrogen
    plots were 20 × 20 m plots in an existing factorial field experiment, four per
    selected treatment. The authors separately established four previously unfertilized
    10 × 10 m plots nearby for the first-time application. They do not describe random
    assignment of those four plots. At each visit five cores were combined per plot.
    The original treatments began in 1985; the selected summer 1998 application followed
    thirteen years of additions in the long-term plots. Figure 5c and 5d show net
    mineralization and net nitrification rates from aerobic laboratory incubations
    of recovered field soil, reported on an area basis in kg N ha⁻¹ d⁻¹. The signed
    net mineralization balance tracks the change in extractable ammonium plus nitrate.
    Negative values indicate a net decline in that inorganic N pool. The net nitrification
    balance tracks nitrate. The authors give means ± SE across four plots per treatment
    in this young forest. The rates do not separately measure gross transformations,
    microbial biomass uptake or field nitrogen export.
  snapshot_sha256: 126651f6be15e97387b93f28496b2b3ba2a93eed9c1c6f4e622f6e75eae7a608
  accessed_at: '2026-12-18T05:31:28.649929Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1890/03-5421
  locator: Figure 5c and caption p. 1640; Results p. 1639
  summary: At the second post-application visit shown in Figure 5c, the first-time
    N treatment had a mean net mineralization rate of about −1.0 kg N ha⁻¹ d⁻¹; unfertilized
    controls were near −0.1 and the long-term N plots near +1.0 kg N ha⁻¹ d⁻¹. At
    the next visit the first-time mean had returned to about −0.2. These are approximate
    plotted means for the young-site organic horizon. The Results describe net immobilization
    after a first application. At the negative first-time point the printed B would,
    under the figure legend, indicate both fertilized means exceeded control. This
    conflicts with the plotted first-time value; its pairwise significance is unresolved.
  snapshot_sha256: 4dbc9e9f6f7a717436011a38f5775d51a4006a62958ddd3542086ffaee2f858a
  accessed_at: '2026-12-18T05:31:28.649929Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1890/03-5421
  locator: Figure 5d and caption, p. 1640, second post-application samples
  summary: At the same second post-application visit the Figure 5d net nitrification
    means were approximately 1.9 kg N ha⁻¹ d⁻¹ in the long-term N plots, 0.3 in the
    first-time plots and near zero in controls. The A over this set denotes long-term
    N greater than control under the figure’s post-hoc criterion (P < 0.01). The paper
    does not give an independent first-time versus control test for that visit. Separate
    monthly budget estimates are outside this point comparison.
  snapshot_sha256: 4dbc9e9f6f7a717436011a38f5775d51a4006a62958ddd3542086ffaee2f858a
  accessed_at: '2026-12-18T05:31:28.649929Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/hawaii-young-forest-organic-soil-nitrogen-history/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/hawaii-young-forest-organic-soil-nitrogen-history/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/hawaii-young-forest-organic-soil-nitrogen-history/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Signed net nitrogen balances in young-site organic soil after contrasting
    field treatment histories
  outcome: concern
  summary: Figure 5c and 5d show net mineralization and net nitrification rates from
    aerobic laboratory incubations of recovered field soil, reported on an area basis
    in kg N ha⁻¹ d⁻¹. The signed net mineralization balance tracks the change in extractable
    ammonium plus nitrate. Negative values indicate a net decline in that inorganic
    N pool. The net nitrification balance tracks nitrate. The authors give means ±
    SE across four plots per treatment in this young forest. The rates do not separately
    measure gross transformations, microbial biomass uptake or field nitrogen export.
    At the same second post-application visit the Figure 5d net nitrification means
    were approximately 1.9 kg N ha⁻¹ d⁻¹ in the long-term N plots, 0.3 in the first-time
    plots and near zero in controls. The A over this set denotes long-term N greater
    than control under the figure’s post-hoc criterion (P < 0.01). The paper does
    not give an independent first-time versus control test for that visit. Separate
    monthly budget estimates are outside this point comparison.
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hawaii-young-forest-organic-soil-nitrogen-history
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The long-term-only graph omits the lower first-time mineralization mean and
    types net assay balances as biological processes
  description: The same young-site assay includes a first fertilizer application with
    a negative net mineralization mean while the long-term treatment had a positive
    mean. The rates are calculated from extractable inorganic nitrogen and cannot
    identify separate biological gross rates. The significance legend disagrees with
    the first-time mean at the selected date.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Preserve the previously reported long-term comparisons, add the first-application
    plot context and signed net response with the conflicting test annotation explicit.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three time-matched net mineralization means and separately read net
    nitrification.
  - Retain units and laboratory/field distinction, five cores per plot and four plots
    per treatment.
  - Keep the older NUMEX and Trocha Unión studies and their prior history.
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
limitations:
- Figure 5c and 5d show net mineralization and net nitrification rates from aerobic
  laboratory incubations of recovered field soil, reported on an area basis in kg
  N ha⁻¹ d⁻¹. The signed net mineralization balance tracks the change in extractable
  ammonium plus nitrate. Negative values indicate a net decline in that inorganic
  N pool. The net nitrification balance tracks nitrate. The authors give means ± SE
  across four plots per treatment in this young forest. The rates do not separately
  measure gross transformations, microbial biomass uptake or field nitrogen export.
- The Results describe net immobilization after a first application. At the negative
  first-time point the printed B would, under the figure legend, indicate both fertilized
  means exceeded control. This conflicts with the plotted first-time value; its pairwise
  significance is unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T154833Z-kosnipata-tropical-forest-organic-soil-priming
  relationship: Preserves the Kosñipata tracer experiment, NUMEX forest-floor P stocks
    and the principal NUMEX review resolution.
```
