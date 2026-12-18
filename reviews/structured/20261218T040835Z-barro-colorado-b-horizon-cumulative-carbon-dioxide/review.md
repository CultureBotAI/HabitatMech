# Review gas measurements and cumulative carbon production in Barro Colorado forest B-horizon soil

- Review: 20261218T040835Z-barro-colorado-b-horizon-cumulative-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:06:46.815801Z
- Finished UTC: 2026-12-18T04:08:35.281209Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors interpolated rates between gas measurements and summed daily amounts. Table 1 reports 84 ± 20 µg CO₂-C per g oven-dry forest B-horizon soil over 180 days, 10.2 ± 2.4 mg C per g initial soil C, and 0.9 ± 0.4% of initial total C. The measured initial carbon concentration was 8.9 ± 1.6 g C per kg forest soil. The adjacent grassland at 30–40 cm yielded 80 ± 20 µg C per g dry soil, 16.0 ± 4.1 mg C per g initial C and 1.5 ± 0.2% of total C. The forest and grassland share the same comparison letter in the dry-soil and per-carbon-mass columns (A/A). Their percentage-of-total-C letters differ (A/B, P &lt; 0.05). These field sites supply an observational comparison. The two carbon-normalized columns have different published tests despite their related units.

## Scope And Provenance

Schwendenmann and Pendall sampled forest soil in January 2004 on Barro Colorado Island, Panama. One profile at each of three slope positions supplied B-horizon soil from 30–40 cm. Two aliquots per profile were incubated after root removal. Reported variation is one standard deviation across the three profiles.

Selection: The first of four graphs on the tropical forest B horizon covers root-removed B-horizon soil from three slope positions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base adf8d147ce40452add2adaf0b0c323f44feeb7c6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8f75400740 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml | generated | tropical forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |

## Scientific And Domain Assessments

### Measured carbon production rates and three denominators for integrated subsoil carbon

graph: concern. Targets: habitatmech:GOLD.8f75400740.

Figure 1 shows CO₂-C production per gram of initial soil carbon per day. The forest B-horizon filled circles decline from about 0.95 mg C g⁻¹ C d⁻¹ at the first plotted visit to about 0.02 at day 180. The authors measured CO₂ in bottle headspace at intervals of 1–20 days. These approximate plot readings describe the time series. The authors interpolated rates between gas measurements and summed daily amounts. Table 1 reports 84 ± 20 µg CO₂-C per g oven-dry forest B-horizon soil over 180 days, 10.2 ± 2.4 mg C per g initial soil C, and 0.9 ± 0.4% of initial total C. The measured initial carbon concentration was 8.9 ± 1.6 g C per kg forest soil. The gas measurements do not partition microbial and abiotic sources. Respired-carbon isotope measurements covered only the 0–5 cm samples. The authors’ erratum (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools. The plotted rates and Table 1 cumulative measurements are separate from that fit.

## Findings

### F1: The graph treats an integrated bulk gas measurement as chemical production by an identified community process

minor / open / confirmed; issue key: barro-colorado-b-horizon-cumulative-carbon-dioxide.

The original measured gas concentration, derived production rates and integrated them across the incubation. The graph instead assigns the gas to community mineralization and represents the cumulative carbon measurement as a chemical entity.

## Recommended Actions And Acceptance Checks

### ACT1

Connect the measured CO₂-C production rate to its 180-day cumulative estimate, retaining all three reported denominators and their same-depth comparison letters.

- Preserve the forest-soil and grassland sampling scopes, triplicate field profiles and duplicate aliquots.
- Distinguish the time-series rates and their integrated amount from the fitted carbon pools.
- Preserve the other three studies and earlier native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1007/s00374-008-0294-2; Materials and methods, Incubation experiment | supports | Schwendenmann and Pendall sampled forest soil in January 2004 on Barro Colorado Island, Panama. One profile at each of three slope positions supplied B-horizon soil from 30–40 cm. Two aliquots per profile were incubated after root removal. Reported variation is one standard deviation across the three profiles. |
| E2 | DOI:10.1007/s00374-008-0294-2; Original page 1057, Figure 1, filled circles at 30–40 cm and Table 1, 30–40 cm forest and grassland | supports | Figure 1 shows CO₂-C production per gram of initial soil carbon per day. The forest B-horizon filled circles decline from about 0.95 mg C g⁻¹ C d⁻¹ at the first plotted visit to about 0.02 at day 180. The authors measured CO₂ in bottle headspace at intervals of 1–20 days. These approximate plot readings describe the time series. The authors interpolated rates between gas measurements and summed daily amounts. Table 1 reports 84 ± 20 µg CO₂-C per g oven-dry forest B-horizon soil over 180 days, 10.2 ± 2.4 mg C per g initial soil C, and 0.9 ± 0.4% of initial total C. The measured initial carbon concentration was 8.9 ± 1.6 g C per kg forest soil. The adjacent grassland at 30–40 cm yielded 80 ± 20 µg C per g dry soil, 16.0 ± 4.1 mg C per g initial C and 1.5 ± 0.2% of total C. The forest and grassland share the same comparison letter in the dry-soil and per-carbon-mass columns (A/A). Their percentage-of-total-C letters differ (A/B, P &lt; 0.05). These field sites supply an observational comparison. The two carbon-normalized columns have different published tests despite their related units. |
| E3 | DOI:10.1007/s00374-008-0343-x; Published erratum concerning Equation 2, Soil carbon pool model | supports | The gas measurements do not partition microbial and abiotic sources. Respired-carbon isotope measurements covered only the 0–5 cm samples. The authors’ erratum (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools. The plotted rates and Table 1 cumulative measurements are separate from that fit. |

## Limits And Additional Notes

- The gas measurements do not partition microbial and abiotic sources. Respired-carbon isotope measurements covered only the 0–5 cm samples. The authors’ erratum (DOI:10.1007/s00374-008-0343-x) corrected Equation 2 for the fitted carbon pools. The plotted rates and Table 1 cumulative measurements are separate from that fit.
- The adjacent grassland at 30–40 cm yielded 80 ± 20 µg C per g dry soil, 16.0 ± 4.1 mg C per g initial C and 1.5 ± 0.2% of total C. The forest and grassland share the same comparison letter in the dry-soil and per-carbon-mass columns (A/A). Their percentage-of-total-C letters differ (A/B, P &lt; 0.05). These field sites supply an observational comparison. The two carbon-normalized columns have different published tests despite their related units.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T040835Z-barro-colorado-b-horizon-cumulative-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review gas measurements and cumulative carbon production in Barro Colorado
  forest B-horizon soil
started_at: '2026-12-18T04:06:46.815801Z'
finished_at: '2026-12-18T04:08:35.281209Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the measured soil horizons and sampling units to the
    original Methods, Figure 1 and Table 1. Independently checked the published erratum
    and the reference column letters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The authors interpolated rates between gas measurements and summed daily
  amounts. Table 1 reports 84 ± 20 µg CO₂-C per g oven-dry forest B-horizon soil over
  180 days, 10.2 ± 2.4 mg C per g initial soil C, and 0.9 ± 0.4% of initial total
  C. The measured initial carbon concentration was 8.9 ± 1.6 g C per kg forest soil.
  The adjacent grassland at 30–40 cm yielded 80 ± 20 µg C per g dry soil, 16.0 ± 4.1
  mg C per g initial C and 1.5 ± 0.2% of total C. The forest and grassland share the
  same comparison letter in the dry-soil and per-carbon-mass columns (A/A). Their
  percentage-of-total-C letters differ (A/B, P < 0.05). These field sites supply an
  observational comparison. The two carbon-normalized columns have different published
  tests despite their related units.
source:
  git_revision: adf8d147ce40452add2adaf0b0c323f44feeb7c6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: e2aa1ac2e801ac6a4cb8624b8f3a99cc1dab53603da9a0be2688bf3513d1dd62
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
  - path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
    sha256: 5954337902db1a4a9289d848f5cbadddaa49692178795941ef60c878dbfe4cff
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
  - path: reviews/structured/20261217T175216Z-alto-rio-negro-forest-bh-horizon-carbon-retention/review.yaml
    sha256: 2cb6387afba8c8d4019d098aec45333e463261412998505d4e479b36cb3a705b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.8f75400740
  label: tropical forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
scope:
  description: Schwendenmann and Pendall sampled forest soil in January 2004 on Barro
    Colorado Island, Panama. One profile at each of three slope positions supplied
    B-horizon soil from 30–40 cm. Two aliquots per profile were incubated after root
    removal. Reported variation is one standard deviation across the three profiles.
  selection: The first of four graphs on the tropical forest B horizon covers root-removed
    B-horizon soil from three slope positions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8f75400740
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1007/s00374-008-0294-2
  locator: Materials and methods, Incubation experiment
  summary: Schwendenmann and Pendall sampled forest soil in January 2004 on Barro
    Colorado Island, Panama. One profile at each of three slope positions supplied
    B-horizon soil from 30–40 cm. Two aliquots per profile were incubated after root
    removal. Reported variation is one standard deviation across the three profiles.
  snapshot_sha256: 39cf9e10ca36d175c4ef78fd4845b0a0de1777bdc95c4fbdd5b6528896192151
  accessed_at: '2026-12-18T04:08:35.281209Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s00374-008-0294-2
  locator: Original page 1057, Figure 1, filled circles at 30–40 cm and Table 1, 30–40
    cm forest and grassland
  summary: Figure 1 shows CO₂-C production per gram of initial soil carbon per day.
    The forest B-horizon filled circles decline from about 0.95 mg C g⁻¹ C d⁻¹ at
    the first plotted visit to about 0.02 at day 180. The authors measured CO₂ in
    bottle headspace at intervals of 1–20 days. These approximate plot readings describe
    the time series. The authors interpolated rates between gas measurements and summed
    daily amounts. Table 1 reports 84 ± 20 µg CO₂-C per g oven-dry forest B-horizon
    soil over 180 days, 10.2 ± 2.4 mg C per g initial soil C, and 0.9 ± 0.4% of initial
    total C. The measured initial carbon concentration was 8.9 ± 1.6 g C per kg forest
    soil. The adjacent grassland at 30–40 cm yielded 80 ± 20 µg C per g dry soil,
    16.0 ± 4.1 mg C per g initial C and 1.5 ± 0.2% of total C. The forest and grassland
    share the same comparison letter in the dry-soil and per-carbon-mass columns (A/A).
    Their percentage-of-total-C letters differ (A/B, P < 0.05). These field sites
    supply an observational comparison. The two carbon-normalized columns have different
    published tests despite their related units.
  snapshot_sha256: f1855d0ec82e51a2bb0fd2fe5c963a42ff3ec2e59610b2fc0caac110db7b83c5
  accessed_at: '2026-12-18T04:08:35.281209Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s00374-008-0343-x
  locator: Published erratum concerning Equation 2, Soil carbon pool model
  summary: The gas measurements do not partition microbial and abiotic sources. Respired-carbon
    isotope measurements covered only the 0–5 cm samples. The authors’ erratum (DOI:10.1007/s00374-008-0343-x)
    corrected Equation 2 for the fitted carbon pools. The plotted rates and Table
    1 cumulative measurements are separate from that fit.
  snapshot_sha256: 69292daeb64a176dc601681806aa2266acfbf9851c6cd1fd3dfc9c51b7db8bb3
  accessed_at: '2026-12-18T04:08:35.281209Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/barro-colorado-b-horizon-cumulative-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/barro-colorado-b-horizon-cumulative-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/barro-colorado-b-horizon-cumulative-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Measured carbon production rates and three denominators for integrated subsoil
    carbon
  outcome: concern
  summary: Figure 1 shows CO₂-C production per gram of initial soil carbon per day.
    The forest B-horizon filled circles decline from about 0.95 mg C g⁻¹ C d⁻¹ at
    the first plotted visit to about 0.02 at day 180. The authors measured CO₂ in
    bottle headspace at intervals of 1–20 days. These approximate plot readings describe
    the time series. The authors interpolated rates between gas measurements and summed
    daily amounts. Table 1 reports 84 ± 20 µg CO₂-C per g oven-dry forest B-horizon
    soil over 180 days, 10.2 ± 2.4 mg C per g initial soil C, and 0.9 ± 0.4% of initial
    total C. The measured initial carbon concentration was 8.9 ± 1.6 g C per kg forest
    soil. The gas measurements do not partition microbial and abiotic sources. Respired-carbon
    isotope measurements covered only the 0–5 cm samples. The authors’ erratum (DOI:10.1007/s00374-008-0343-x)
    corrected Equation 2 for the fitted carbon pools. The plotted rates and Table
    1 cumulative measurements are separate from that fit.
  target_ids:
  - habitatmech:GOLD.8f75400740
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: barro-colorado-b-horizon-cumulative-carbon-dioxide
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The graph treats an integrated bulk gas measurement as chemical production
    by an identified community process
  description: The original measured gas concentration, derived production rates and
    integrated them across the incubation. The graph instead assigns the gas to community
    mineralization and represents the cumulative carbon measurement as a chemical
    entity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Connect the measured CO₂-C production rate to its 180-day cumulative
    estimate, retaining all three reported denominators and their same-depth comparison
    letters.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the forest-soil and grassland sampling scopes, triplicate field profiles
    and duplicate aliquots.
  - Distinguish the time-series rates and their integrated amount from the fitted
    carbon pools.
  - Preserve the other three studies and earlier native history.
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
limitations:
- The gas measurements do not partition microbial and abiotic sources. Respired-carbon
  isotope measurements covered only the 0–5 cm samples. The authors’ erratum (DOI:10.1007/s00374-008-0343-x)
  corrected Equation 2 for the fitted carbon pools. The plotted rates and Table 1
  cumulative measurements are separate from that fit.
- The adjacent grassland at 30–40 cm yielded 80 ± 20 µg C per g dry soil, 16.0 ± 4.1
  mg C per g initial C and 1.5 ± 0.2% of total C. The forest and grassland share the
  same comparison letter in the dry-soil and per-carbon-mass columns (A/A). Their
  percentage-of-total-C letters differ (A/B, P < 0.05). These field sites supply an
  observational comparison. The two carbon-normalized columns have different published
  tests despite their related units.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T175216Z-alto-rio-negro-forest-bh-horizon-carbon-retention
  relationship: Preserves the independently measured Alto Rio Negro Bh column and
    other previous B-horizon studies.
```
