# Isotope-traced carbon mineralization in intact Bh horizons from an Amazonian forest Podzol

- Review: 20261219T055937Z-cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:58:37.940553Z
- Finished UTC: 2026-12-19T05:59:37.763753Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a 72-day comparison of intact Bh cores from three Amazonian forest profiles, oxygen and mineral nitrogen increased soil-carbon mineralization. Isotope measurements attributed two pulses to added organic carbon, with no significant increase in mineralization of the original soil carbon relative to the oxic control.

## Scope And Provenance

Three intact Amazonian forest Bh cores per treatment in a four-arm comparison of oxygen, mineral nitrogen and tracer carbon.

Selection: The four existing tropical B-horizon graphs describe whole-soil carbon, texture, soil respiration and sorption. This study separately partitions introduced carbon from native Bh carbon and tests a priming response.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 109505ede2eb956f38218601c0e4457e71e145b3.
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

### Isotope-traced carbon mineralization in intact Bh horizons from an Amazonian forest Podzol

evidence: supported. Targets: habitatmech:GOLD.8f75400740.

Near São Gabriel da Cachoeira, Brazil, the investigators collected intact cores from the organic-enriched mineral Bh horizon of three waterlogged forest Podzol profiles approximately 100 m apart. One core per profile entered each of four treatments in the Bh-only 72-day experiment. The 12 cores supplied repeated gas measurements on 23 occasions. The separate 68-day matric-potential experiment sampled four horizons. The authors confirmed forest cover in their published response about the study area. Figure 3 shows cumulative mineralization of original Bh organic carbon, with standard errors across three cores. At day 72 the anoxic, oxic and oxic-plus-carbon groups were approximately 0.0033, 0.0069 and 0.0078 mg C per g soil C on the printed axis, including the common pretreatment period. Both oxic groups without mineral N exceeded the anoxic group (P&lt;0.01). The plotted values are visual estimates. The archive separately provides curves that exclude the pretreatment. The oxic-plus-nitrogen group reached approximately 0.0139 mg C per g soil C in Figure 3, about twice the oxic control and more than four times the anoxic value. Results give P&lt;0.01 versus oxic alone, P&lt;0.05 versus oxic plus carbon and P&lt;0.001 versus anoxic. The Figure 3 caption groups the two oxic comparisons at P&lt;0.05. Figure 4 uses fitted curves to estimate annual regional fluxes. Headspace carbon isotope measurements and mass balance separated added carbon from original Bh organic carbon. About 22% of the first carbon addition and 15% of the second were mineralized after approximately one month per addition. The second addition was on day 34. Oxic cores receiving added carbon showed no significant difference from the oxic control in original soil-carbon mineralization. The two tracer pulses therefore document mineralization of the supplied carbon, without a detected priming effect on the native pool.

## Findings

### F1: Prior tropical forest B-horizon graphs lack experimentally separated native and added carbon mineralization

minor / open / confirmed; issue key: cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon.

In a 72-day comparison of intact Bh cores from three Amazonian forest profiles, oxygen and mineral nitrogen increased soil-carbon mineralization. Isotope measurements attributed two pulses to added organic carbon, with no significant increase in mineralization of the original soil carbon relative to the oxic control.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Bh-core comparison, native-carbon contrasts and traced substrate-carbon turnover.

- Preserve the core, profile and repeated-measurement units.
- Bind the 72-day effects and the priming null to the appropriate carbon source.
- Keep the original fitted regional fluxes and the 68-day matric-potential experiment separate.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml; GOLD ecosystem 6021, tropical forest B horizon, four prior graphs | supports | Four previous graphs cover whole-soil carbon production, clay or carbon measurements, and carbon retention in separate forest samples. |
| E2 | https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3356/egusphere-2025-3356-AR1.pdf; Sections 2.1–2.3, Study site, Sampling and Incubation experiments; published response to reviewer on forest cover | supports | Near São Gabriel da Cachoeira, Brazil, the investigators collected intact cores from the organic-enriched mineral Bh horizon of three waterlogged forest Podzol profiles approximately 100 m apart. One core per profile entered each of four treatments in the Bh-only 72-day experiment. The 12 cores supplied repeated gas measurements on 23 occasions. The separate 68-day matric-potential experiment sampled four horizons. The authors confirmed forest cover in their published response about the study area. |
| E3 | https://doi.org/10.5194/bg-23-1279-2026; Figure 3, printed p. 1285, and Results, comparison of oxygen treatments; Zenodo 15824641, two Bh series | supports | Figure 3 shows cumulative mineralization of original Bh organic carbon, with standard errors across three cores. At day 72 the anoxic, oxic and oxic-plus-carbon groups were approximately 0.0033, 0.0069 and 0.0078 mg C per g soil C on the printed axis, including the common pretreatment period. Both oxic groups without mineral N exceeded the anoxic group (P&lt;0.01). The plotted values are visual estimates. The archive separately provides curves that exclude the pretreatment. |
| E4 | https://doi.org/10.5194/bg-23-1279-2026; Figure 3 and Results on pp. 1282–1283; separate Figure 4 regional extrapolations | supports | The oxic-plus-nitrogen group reached approximately 0.0139 mg C per g soil C in Figure 3, about twice the oxic control and more than four times the anoxic value. Results give P&lt;0.01 versus oxic alone, P&lt;0.05 versus oxic plus carbon and P&lt;0.001 versus anoxic. The Figure 3 caption groups the two oxic comparisons at P&lt;0.05. Figure 4 uses fitted curves to estimate annual regional fluxes. |
| E5 | https://doi.org/10.5194/bg-23-1279-2026; Sections 2.3 and 3, isotope mass balance and two additions; Figure 3, Supplement Figure S4 and discussion on p. 1285 | supports | Headspace carbon isotope measurements and mass balance separated added carbon from original Bh organic carbon. About 22% of the first carbon addition and 15% of the second were mineralized after approximately one month per addition. The second addition was on day 34. Oxic cores receiving added carbon showed no significant difference from the oxic control in original soil-carbon mineralization. The two tracer pulses therefore document mineralization of the supplied carbon, without a detected priming effect on the native pool. |

## Limits And Additional Notes

- Each arm contained one core from each of three profiles in a single forest area. Repeated observations do not replicate profiles.
- The 72-day comparison of substrate, nitrogen and oxygen was separate from the earlier C- and E-horizon records on the 68-day moisture experiment.
- Figure 3 displays the measured cumulative series with SEM. Its terminal means are approximate readings on its printed scale. Figure 4 depicts spatial and temporal extrapolations.
- Isotope partition identifies the carbon source. This measures bulk community turnover without resolving cell counts, taxonomic composition or taxa-specific rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T055937Z-cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Isotope-traced carbon mineralization in intact Bh horizons from an Amazonian
  forest Podzol
started_at: '2026-12-19T05:58:37.940553Z'
finished_at: '2026-12-19T05:59:37.763753Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the published article and Figure 3, the
    treatment design, and the separation between measured values and estimated annual
    fluxes. The archive was checked against its original tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a 72-day comparison of intact Bh cores from three Amazonian forest profiles,
  oxygen and mineral nitrogen increased soil-carbon mineralization. Isotope measurements
  attributed two pulses to added organic carbon, with no significant increase in mineralization
  of the original soil carbon relative to the oxic control.
source:
  git_revision: 109505ede2eb956f38218601c0e4457e71e145b3
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
    sha256: e59ddd39d6172b851aca4032a1f3061564554c75ab918ccb9ccba5d5ccc82949
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T040835Z-barro-colorado-b-horizon-cumulative-carbon-dioxide/review.yaml
    sha256: d4c653e64a82d08c41bf644e7fc6c94f551ae104b96f1abded5b5ebb7bfa93e1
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
  description: Three intact Amazonian forest Bh cores per treatment in a four-arm
    comparison of oxygen, mineral nitrogen and tracer carbon.
  selection: The four existing tropical B-horizon graphs describe whole-soil carbon,
    texture, soil respiration and sorption. This study separately partitions introduced
    carbon from native Bh carbon and tests a priming response.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8f75400740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  locator: GOLD ecosystem 6021, tropical forest B horizon, four prior graphs
  summary: Four previous graphs cover whole-soil carbon production, clay or carbon
    measurements, and carbon retention in separate forest samples.
  snapshot_sha256: e59ddd39d6172b851aca4032a1f3061564554c75ab918ccb9ccba5d5ccc82949
  accessed_at: '2026-12-19T05:59:37.763753Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://egusphere.copernicus.org/preprints/2025/egusphere-2025-3356/egusphere-2025-3356-AR1.pdf
  locator: Sections 2.1–2.3, Study site, Sampling and Incubation experiments; published
    response to reviewer on forest cover
  summary: Near São Gabriel da Cachoeira, Brazil, the investigators collected intact
    cores from the organic-enriched mineral Bh horizon of three waterlogged forest
    Podzol profiles approximately 100 m apart. One core per profile entered each of
    four treatments in the Bh-only 72-day experiment. The 12 cores supplied repeated
    gas measurements on 23 occasions. The separate 68-day matric-potential experiment
    sampled four horizons. The authors confirmed forest cover in their published response
    about the study area.
  snapshot_sha256: be94918405bbb1f50f26b04775a49db21a0d23c369c7396a83330b701730308a
  accessed_at: '2026-12-19T05:59:37.763753Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-23-1279-2026
  locator: Figure 3, printed p. 1285, and Results, comparison of oxygen treatments;
    Zenodo 15824641, two Bh series
  summary: Figure 3 shows cumulative mineralization of original Bh organic carbon,
    with standard errors across three cores. At day 72 the anoxic, oxic and oxic-plus-carbon
    groups were approximately 0.0033, 0.0069 and 0.0078 mg C per g soil C on the printed
    axis, including the common pretreatment period. Both oxic groups without mineral
    N exceeded the anoxic group (P<0.01). The plotted values are visual estimates.
    The archive separately provides curves that exclude the pretreatment.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T05:59:37.763753Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-23-1279-2026
  locator: Figure 3 and Results on pp. 1282–1283; separate Figure 4 regional extrapolations
  summary: The oxic-plus-nitrogen group reached approximately 0.0139 mg C per g soil
    C in Figure 3, about twice the oxic control and more than four times the anoxic
    value. Results give P<0.01 versus oxic alone, P<0.05 versus oxic plus carbon and
    P<0.001 versus anoxic. The Figure 3 caption groups the two oxic comparisons at
    P<0.05. Figure 4 uses fitted curves to estimate annual regional fluxes.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T05:59:37.763753Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/bg-23-1279-2026
  locator: Sections 2.3 and 3, isotope mass balance and two additions; Figure 3, Supplement
    Figure S4 and discussion on p. 1285
  summary: Headspace carbon isotope measurements and mass balance separated added
    carbon from original Bh organic carbon. About 22% of the first carbon addition
    and 15% of the second were mineralized after approximately one month per addition.
    The second addition was on day 34. Oxic cores receiving added carbon showed no
    significant difference from the oxic control in original soil-carbon mineralization.
    The two tracer pulses therefore document mineralization of the supplied carbon,
    without a detected priming effect on the native pool.
  snapshot_sha256: fe84fd1ec0f36e146ab574de003ab0c9687de8f43377fa6aac693588ea7e496e
  accessed_at: '2026-12-19T05:59:37.763753Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Isotope-traced carbon mineralization in intact Bh horizons from an Amazonian
    forest Podzol
  outcome: supported
  summary: Near São Gabriel da Cachoeira, Brazil, the investigators collected intact
    cores from the organic-enriched mineral Bh horizon of three waterlogged forest
    Podzol profiles approximately 100 m apart. One core per profile entered each of
    four treatments in the Bh-only 72-day experiment. The 12 cores supplied repeated
    gas measurements on 23 occasions. The separate 68-day matric-potential experiment
    sampled four horizons. The authors confirmed forest cover in their published response
    about the study area. Figure 3 shows cumulative mineralization of original Bh
    organic carbon, with standard errors across three cores. At day 72 the anoxic,
    oxic and oxic-plus-carbon groups were approximately 0.0033, 0.0069 and 0.0078
    mg C per g soil C on the printed axis, including the common pretreatment period.
    Both oxic groups without mineral N exceeded the anoxic group (P<0.01). The plotted
    values are visual estimates. The archive separately provides curves that exclude
    the pretreatment. The oxic-plus-nitrogen group reached approximately 0.0139 mg
    C per g soil C in Figure 3, about twice the oxic control and more than four times
    the anoxic value. Results give P<0.01 versus oxic alone, P<0.05 versus oxic plus
    carbon and P<0.001 versus anoxic. The Figure 3 caption groups the two oxic comparisons
    at P<0.05. Figure 4 uses fitted curves to estimate annual regional fluxes. Headspace
    carbon isotope measurements and mass balance separated added carbon from original
    Bh organic carbon. About 22% of the first carbon addition and 15% of the second
    were mineralized after approximately one month per addition. The second addition
    was on day 34. Oxic cores receiving added carbon showed no significant difference
    from the oxic control in original soil-carbon mineralization. The two tracer pulses
    therefore document mineralization of the supplied carbon, without a detected priming
    effect on the native pool.
  target_ids:
  - habitatmech:GOLD.8f75400740
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: cabeca-do-cachorro-bh-horizon-and-isotope-traced-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Prior tropical forest B-horizon graphs lack experimentally separated native
    and added carbon mineralization
  description: In a 72-day comparison of intact Bh cores from three Amazonian forest
    profiles, oxygen and mineral nitrogen increased soil-carbon mineralization. Isotope
    measurements attributed two pulses to added organic carbon, with no significant
    increase in mineralization of the original soil carbon relative to the oxic control.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Bh-core comparison, native-carbon contrasts and traced substrate-carbon
    turnover.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the core, profile and repeated-measurement units.
  - Bind the 72-day effects and the priming null to the appropriate carbon source.
  - Keep the original fitted regional fluxes and the 68-day matric-potential experiment
    separate.
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
limitations:
- Each arm contained one core from each of three profiles in a single forest area.
  Repeated observations do not replicate profiles.
- The 72-day comparison of substrate, nitrogen and oxygen was separate from the earlier
  C- and E-horizon records on the 68-day moisture experiment.
- Figure 3 displays the measured cumulative series with SEM. Its terminal means are
  approximate readings on its printed scale. Figure 4 depicts spatial and temporal
  extrapolations.
- Isotope partition identifies the carbon source. This measures bulk community turnover
  without resolving cell counts, taxonomic composition or taxa-specific rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T040835Z-barro-colorado-b-horizon-cumulative-carbon-dioxide
  relationship: follows_up
```
