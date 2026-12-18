# Review the field fertilizer contrasts in Rödålund organic-horizon phosphorus and pH

- Review: 20261218T093254Z-rodalund-organic-horizon-extractable-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:30:29.656590Z
- Finished UTC: 2026-12-18T09:32:54.296427Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Repeated fertilization lowered bicarbonate- and oxalate-extractable phosphorus in the forest floor. Ash raised soil pH, and its main effects on both extractable fractions were nonsignificant.

## Scope And Provenance

Evaluate field effects on measured soil phosphorus extractability and water pH.

Selection: At Rödålund, both compared main-plot groups underwent whole-tree thinning. Six plots received repeated N fertilizer and six served as references. The fertilizer also contained dolomite and boron. The investigators split each plot and applied wood ash to one half in 2005. At the August 2018 sampling, ten organic-horizon cores formed one composite per subplot, giving 24 composites nested within 12 main plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c8ffbdbf71e7d40d6f406de10d1091b8d88e4dc6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d33a253af | data/habitats/terrestrial/o_horizon_organic.yaml | generated | boreal forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3d33a253af | The native validation passed. |

## Scientific And Domain Assessments

### Direct measurements of organic-horizon pH and phosphorus extractability

graph: concern. Targets: habitatmech:GOLD.3d33a253af.

Results §3.1 and Fig. 1D give Olsen-extractable phosphorus at 3.18, 3.78, 1.72 and 1.81 mmol P/kg dry organic-horizon soil in control, ash alone, repeated fertilizer alone and ash plus repeated fertilizer. The split-plot N main effect was P = 0.002. Results §3.1 and Fig. 1C give acid oxalate-extractable phosphorus at 11.2, 16.6, 5.6 and 7.8 mmol P/kg dry organic-horizon soil in the control, ash alone, repeated fertilizer alone and combined treatments. The split-plot N main effect was P = 0.016. Table 3 reports mean water pH of 4.38, 4.72, 4.40 and 4.52 for control, ash alone, repeated fertilizer alone and combined treatments. Results §3.1 reports a 0.22-unit average increase across fertilizer groups with ash (P = 0.048). Investigators measured pH of fresh organic-horizon soil in water.

## Findings

### F1: Existing forest-floor graph omits the reported split-plot effects on extractable phosphorus and water pH

minor / open / confirmed; issue key: rodalund-organic-horizon-extractable-phosphorus.

Repeated fertilization lowered bicarbonate- and oxalate-extractable phosphorus in the forest floor. Ash raised soil pH, and its main effects on both extractable fractions were nonsignificant.

## Recommended Actions And Acceptance Checks

### ACT1

Retain the existing spectral estimates and add directly measured field contrasts for both extractable phosphorus fractions and soil pH.

- Verify each concentration against its dry-soil denominator and the correct fertilizer and ash arms.
- Keep the main-effect tests distinct from pairwise comparisons and area-based stocks.
- Preserve the existing three study edges and the three other graphs on this horizon.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1016/j.foreco.2022.120432; Methods §§2.1–2.3 and the statistical models | supports | At Rödålund, both compared main-plot groups underwent whole-tree thinning. Six plots received repeated N fertilizer and six served as references. The fertilizer also contained dolomite and boron. The investigators split each plot and applied wood ash to one half in 2005. At the August 2018 sampling, ten organic-horizon cores formed one composite per subplot, giving 24 composites nested within 12 main plots. |
| E2 | https://doi.org/10.1016/j.foreco.2022.120432; Fig. 1A, C and D and Table 3 | supports | Table 3 reports mean water pH of 4.38, 4.72, 4.40 and 4.52 for control, ash alone, repeated fertilizer alone and combined treatments. Results §3.1 reports a 0.22-unit average increase across fertilizer groups with ash (P = 0.048). Investigators measured pH of fresh organic-horizon soil in water. |
| E3 | https://doi.org/10.1016/j.foreco.2022.120432; Results §3.1, Rödålund concentration contrasts | supports | Results §3.1 and Fig. 1D give Olsen-extractable phosphorus at 3.18, 3.78, 1.72 and 1.81 mmol P/kg dry organic-horizon soil in control, ash alone, repeated fertilizer alone and ash plus repeated fertilizer. The split-plot N main effect was P = 0.002. Results §3.1 and Fig. 1C give acid oxalate-extractable phosphorus at 11.2, 16.6, 5.6 and 7.8 mmol P/kg dry organic-horizon soil in the control, ash alone, repeated fertilizer alone and combined treatments. The split-plot N main effect was P = 0.016. |
| E4 | https://doi.org/10.1016/j.foreco.2022.120432; Table 5, area-based phosphorus stocks | supports | Table 5 separately expresses forest-floor P stocks per hectare. The Olsen-P values for control, ash, repeated fertilizer and both treatments were 1.97, 2.20, 0.95 and 1.17 kg P/ha. Oxalate-extractable P stocks were 6.50, 9.60, 3.20 and 4.97 kg P/ha. The significance tests in Fig. 1 concern concentrations. |

## Limits And Additional Notes

- Each subplot contributed one composite. The 24 composites came from 12 main plots in a single stand.
- The fertilizer included other constituents. The extractable fractions represent operationally defined pools.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T093254Z-rodalund-organic-horizon-extractable-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Review the field fertilizer contrasts in Rödålund organic-horizon phosphorus
  and pH
started_at: '2026-12-18T09:30:29.656590Z'
finished_at: '2026-12-18T09:32:54.296427Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the site selection, plot structure,
    concentration means, main-effect tests and distinct area-based stocks.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Repeated fertilization lowered bicarbonate- and oxalate-extractable phosphorus
  in the forest floor. Ash raised soil pH, and its main effects on both extractable
  fractions were nonsignificant.
source:
  git_revision: c8ffbdbf71e7d40d6f406de10d1091b8d88e4dc6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/o_horizon_organic.yaml
    sha256: c688e000257399b230e0c25cdd08a46bf9371f33521152c68589cb13d8819f76
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/o_horizon_organic.yaml
    sha256: 4f3d00877db280a287a6c492a7e5b111ccba8df2713dd539d8709e5920def8b9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T222600Z-karkkila-forest-organic-horizon-burial-and-aluminium/review.yaml
    sha256: 51c4360d25945c8353cf55eb9711258d700c546644dab6534e9f25e0161beba9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.3d33a253af
  label: boreal forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
scope:
  description: Evaluate field effects on measured soil phosphorus extractability and
    water pH.
  selection: At Rödålund, both compared main-plot groups underwent whole-tree thinning.
    Six plots received repeated N fertilizer and six served as references. The fertilizer
    also contained dolomite and boron. The investigators split each plot and applied
    wood ash to one half in 2005. At the August 2018 sampling, ten organic-horizon
    cores formed one composite per subplot, giving 24 composites nested within 12
    main plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d33a253af
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2022.120432
  locator: Methods §§2.1–2.3 and the statistical models
  summary: At Rödålund, both compared main-plot groups underwent whole-tree thinning.
    Six plots received repeated N fertilizer and six served as references. The fertilizer
    also contained dolomite and boron. The investigators split each plot and applied
    wood ash to one half in 2005. At the August 2018 sampling, ten organic-horizon
    cores formed one composite per subplot, giving 24 composites nested within 12
    main plots.
  snapshot_sha256: 96180e059f7574e98deeb4771614341e7ef757263cbf8b61811eb2daa3d3dec8
  accessed_at: '2026-12-18T09:32:54.296427Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2022.120432
  locator: Fig. 1A, C and D and Table 3
  summary: Table 3 reports mean water pH of 4.38, 4.72, 4.40 and 4.52 for control,
    ash alone, repeated fertilizer alone and combined treatments. Results §3.1 reports
    a 0.22-unit average increase across fertilizer groups with ash (P = 0.048). Investigators
    measured pH of fresh organic-horizon soil in water.
  snapshot_sha256: 6a61b4be93002d2dafe792b952dabe5dcf8415ee5566b8af76c0b6cd4c4057ba
  accessed_at: '2026-12-18T09:32:54.296427Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2022.120432
  locator: Results §3.1, Rödålund concentration contrasts
  summary: Results §3.1 and Fig. 1D give Olsen-extractable phosphorus at 3.18, 3.78,
    1.72 and 1.81 mmol P/kg dry organic-horizon soil in control, ash alone, repeated
    fertilizer alone and ash plus repeated fertilizer. The split-plot N main effect
    was P = 0.002. Results §3.1 and Fig. 1C give acid oxalate-extractable phosphorus
    at 11.2, 16.6, 5.6 and 7.8 mmol P/kg dry organic-horizon soil in the control,
    ash alone, repeated fertilizer alone and combined treatments. The split-plot N
    main effect was P = 0.016.
  snapshot_sha256: 5ba5e4b2b4955bb10c162087df7c467ff6fac067ada9e26fc2970bc6a4b44968
  accessed_at: '2026-12-18T09:32:54.296427Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2022.120432
  locator: Table 5, area-based phosphorus stocks
  summary: Table 5 separately expresses forest-floor P stocks per hectare. The Olsen-P
    values for control, ash, repeated fertilizer and both treatments were 1.97, 2.20,
    0.95 and 1.17 kg P/ha. Oxalate-extractable P stocks were 6.50, 9.60, 3.20 and
    4.97 kg P/ha. The significance tests in Fig. 1 concern concentrations.
  snapshot_sha256: 32ebaab84adcce2bb7757706f82da316db10e14470b73a75d57387cdc3630992
  accessed_at: '2026-12-18T09:32:54.296427Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/rodalund-organic-horizon-extractable-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/rodalund-organic-horizon-extractable-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/rodalund-organic-horizon-extractable-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d33a253af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Direct measurements of organic-horizon pH and phosphorus extractability
  outcome: concern
  summary: Results §3.1 and Fig. 1D give Olsen-extractable phosphorus at 3.18, 3.78,
    1.72 and 1.81 mmol P/kg dry organic-horizon soil in control, ash alone, repeated
    fertilizer alone and ash plus repeated fertilizer. The split-plot N main effect
    was P = 0.002. Results §3.1 and Fig. 1C give acid oxalate-extractable phosphorus
    at 11.2, 16.6, 5.6 and 7.8 mmol P/kg dry organic-horizon soil in the control,
    ash alone, repeated fertilizer alone and combined treatments. The split-plot N
    main effect was P = 0.016. Table 3 reports mean water pH of 4.38, 4.72, 4.40 and
    4.52 for control, ash alone, repeated fertilizer alone and combined treatments.
    Results §3.1 reports a 0.22-unit average increase across fertilizer groups with
    ash (P = 0.048). Investigators measured pH of fresh organic-horizon soil in water.
  target_ids:
  - habitatmech:GOLD.3d33a253af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: rodalund-organic-horizon-extractable-phosphorus
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Existing forest-floor graph omits the reported split-plot effects on extractable
    phosphorus and water pH
  description: Repeated fertilization lowered bicarbonate- and oxalate-extractable
    phosphorus in the forest floor. Ash raised soil pH, and its main effects on both
    extractable fractions were nonsignificant.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.3d33a253af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Retain the existing spectral estimates and add directly measured field
    contrasts for both extractable phosphorus fractions and soil pH.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify each concentration against its dry-soil denominator and the correct fertilizer
    and ash arms.
  - Keep the main-effect tests distinct from pairwise comparisons and area-based stocks.
  - Preserve the existing three study edges and the three other graphs on this horizon.
  target_ids:
  - habitatmech:GOLD.3d33a253af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic.yaml
    role: Authoritative study graph
limitations:
- Each subplot contributed one composite. The 24 composites came from 12 main plots
  in a single stand.
- The fertilizer included other constituents. The extractable fractions represent
  operationally defined pools.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T222600Z-karkkila-forest-organic-horizon-burial-and-aluminium
  relationship: Retains the reviewed Finnish horizon evidence and expands the earlier
    Rödålund graph using additional field measurements in the same paper.
```
