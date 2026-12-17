# Review clay-fraction carbon from two forested São Gabriel podzols

- Review: 20261217T233227Z-sao-gabriel-tropical-forest-e-horizon-clay-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T23:24:36.381556Z
- Finished UTC: 2026-12-17T23:32:27.352418Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a deep and a hydromorphic podzol in one forested catchment, the separated E-horizon clay contained 10.06% and 16.31% total carbon by mass. The underlying Bh clay contained 38.4% and 29.14%, respectively. Each value represents a horizon sample from one soil profile.

## Scope And Provenance

Field horizon positions and total carbon in the separated clay from two forested Campinarana podzols.

Selection: Rossin’s doctoral thesis describes four trenches in a 1-ha catchment near São Gabriel da Cachoeira, upper Rio Negro, Brazil. The map and descriptions place the deep podzol and the hydromorphic podzol under forested Campinarana. The other two trenches sampled a cryptopodzol and a gleysol. Seventeen soil samples across the four trenches were collected during low water in November 2010. The carbon comparison uses the two profiles with clearly identified E horizons.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd33c086844ecf586c42122c4ee15901a3b47083.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cd2c75c5f4 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml | generated | tropical forest soil E horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cd2c75c5f4 | The native validation passed. |

## Scientific And Domain Assessments

### Clay-fraction carbon across two forested Campinarana E horizons near São Gabriel da Cachoeira

evidence: supported. Targets: habitatmech:GOLD.cd2c75c5f4.

Rossin’s doctoral thesis describes four trenches in a 1-ha catchment near São Gabriel da Cachoeira, upper Rio Negro, Brazil. The map and descriptions place the deep podzol and the hydromorphic podzol under forested Campinarana. The other two trenches sampled a cryptopodzol and a gleysol. Seventeen soil samples across the four trenches were collected during low water in November 2010. The carbon comparison uses the two profiles with clearly identified E horizons. Chapter 2, Methods §2.3.3 and the sentence preceding Table 2.1 identify the denominator as the mass of the separated clay-size fraction (≤2 µm in Results). Dry combustion measured total carbon in the 17 separated fractions. The four trenches were selected along a mapped slope. Each of the two compared soils contributed one profile and the table gives one value for each reported horizon. In the deep podzol, E2 extended from 73 to 153 cm and met the Bh at 153 cm. In the hydromorphic podzol, Table 2.1 places E at 42–97 cm and Bh below 97 cm. The table interval spans 55 cm; the profile description calls the white E1 layer 45 cm thick. Figure 2.2 maps both profiles under the forest with their surrounding soils. The deep podzol had 48.84% total C in the separated clay fraction of AE (13–45 cm), 10.06% in E2 (73–153 cm) and 38.40% in the immediately underlying Bh (153 cm and deeper). The morphological description identifies E1 between AE and E2. Table 2.1 gives no clay carbon concentration for that E1. The hydromorphic podzol had 42.54% total C in the separated clay fraction of AE (20–42 cm), 16.31% in E (42–97 cm) and 29.14% in Bh (97 cm and deeper). The measured E fraction contained less carbon by mass than either neighboring fraction in this profile. Both profiles contained over 95% sand. The percentages refer to the fine fraction after separation. Table 2.1 gives neither whole-soil carbon stocks, uncertainty by horizon, nor independent site replication, and its chemistry cannot quantify transport between the horizons. The regional-setting coordinates in §2.2 (0°14′ S, 66°47′ W) differ from the Fig. 2.2 map graticule (near 0°13′ S, 67°00′ W). Both differ from the Lucas et al. catena at 0°06′21″ S, 66°54′22″ W, which supplied soil-water observations. Figure 2.2 and §2.4 also give different hydromorphic water-table depths for June 24, 2010. The selected contrast uses the E and Bh boundaries in the carbon table.

## Findings

### F1: The carbon-poor E clay in two forested profiles is consistent across these horizon samples

minor / open / confirmed; issue key: sao-gabriel-tropical-forest-e-horizon-clay-carbon.

In a deep and a hydromorphic podzol in one forested catchment, the separated E-horizon clay contained 10.06% and 16.31% total carbon by mass. The underlying Bh clay contained 38.4% and 29.14%, respectively. Each value represents a horizon sample from one soil profile.

## Recommended Actions And Acceptance Checks

### ACT1

Add the São Gabriel field horizon depths and clay-fraction carbon contrasts with exact sample denominators.

- Preserve the two previous studies and all native source material.
- Check the E2 and E carbon concentrations against the original table, including the matching AE and Bh values.
- Identify the two sampling profiles, different hydromorphic thickness values and distinct Lucas catena.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.cd2c75c5f4; Native tropical forest E horizon and two previous studies. | supports | Rossin’s doctoral thesis describes four trenches in a 1-ha catchment near São Gabriel da Cachoeira, upper Rio Negro, Brazil. The map and descriptions place the deep podzol and the hydromorphic podzol under forested Campinarana. The other two trenches sampled a cryptopodzol and a gleysol. Seventeen soil samples across the four trenches were collected during low water in November 2010. The carbon comparison uses the two profiles with clearly identified E horizons. |
| E2 | https://hdl.handle.net/11449/152503; Chapter 2 §§2.2–2.4 and Figs. 2.2–2.3; field sampling and analytical denominator. | supports | Chapter 2, Methods §2.3.3 and the sentence preceding Table 2.1 identify the denominator as the mass of the separated clay-size fraction (≤2 µm in Results). Dry combustion measured total carbon in the 17 separated fractions. The four trenches were selected along a mapped slope. Each of the two compared soils contributed one profile and the table gives one value for each reported horizon. In the deep podzol, E2 extended from 73 to 153 cm and met the Bh at 153 cm. In the hydromorphic podzol, Table 2.1 places E at 42–97 cm and Bh below 97 cm. The table interval spans 55 cm; the profile description calls the white E1 layer 45 cm thick. Figure 2.2 maps both profiles under the forest with their surrounding soils. |
| E3 | https://hdl.handle.net/11449/152503; Chapter 2, Table 2.1, printed p. 52. Deep and hydromorphic podzol rows. | supports | The deep podzol had 48.84% total C in the separated clay fraction of AE (13–45 cm), 10.06% in E2 (73–153 cm) and 38.40% in the immediately underlying Bh (153 cm and deeper). The morphological description identifies E1 between AE and E2. Table 2.1 gives no clay carbon concentration for that E1. The hydromorphic podzol had 42.54% total C in the separated clay fraction of AE (20–42 cm), 16.31% in E (42–97 cm) and 29.14% in Bh (97 cm and deeper). The measured E fraction contained less carbon by mass than either neighboring fraction in this profile. |
| E4 | https://hdl.handle.net/11449/152503; Chapter 2 §§2.2–2.4 and map graticule; existing Lucas primary §2.1. | supports | Both profiles contained over 95% sand. The percentages refer to the fine fraction after separation. Table 2.1 gives neither whole-soil carbon stocks, uncertainty by horizon, nor independent site replication, and its chemistry cannot quantify transport between the horizons. The regional-setting coordinates in §2.2 (0°14′ S, 66°47′ W) differ from the Fig. 2.2 map graticule (near 0°13′ S, 67°00′ W). Both differ from the Lucas et al. catena at 0°06′21″ S, 66°54′22″ W, which supplied soil-water observations. Figure 2.2 and §2.4 also give different hydromorphic water-table depths for June 24, 2010. The selected contrast uses the E and Bh boundaries in the carbon table. |

## Limits And Additional Notes

- Both profiles contained over 95% sand. The percentages refer to the fine fraction after separation. Table 2.1 gives neither whole-soil carbon stocks, uncertainty by horizon, nor independent site replication, and its chemistry cannot quantify transport between the horizons. The regional-setting coordinates in §2.2 (0°14′ S, 66°47′ W) differ from the Fig. 2.2 map graticule (near 0°13′ S, 67°00′ W). Both differ from the Lucas et al. catena at 0°06′21″ S, 66°54′22″ W, which supplied soil-water observations. Figure 2.2 and §2.4 also give different hydromorphic water-table depths for June 24, 2010. The selected contrast uses the E and Bh boundaries in the carbon table.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T233227Z-sao-gabriel-tropical-forest-e-horizon-clay-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Review clay-fraction carbon from two forested São Gabriel podzols
started_at: '2026-12-17T23:24:36.381556Z'
finished_at: '2026-12-17T23:32:27.352418Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked field cover, dates and both horizon profiles against
    the field map and the primary carbon table, read the companion profile descriptions
    and compared the site with the two previous studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a deep and a hydromorphic podzol in one forested catchment, the separated
  E-horizon clay contained 10.06% and 16.31% total carbon by mass. The underlying
  Bh clay contained 38.4% and 29.14%, respectively. Each value represents a horizon
  sample from one soil profile.
source:
  git_revision: dd33c086844ecf586c42122c4ee15901a3b47083
  state: git_commit
  inputs:
  - path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    sha256: a11e73cc5042a8f463b22ae1d7aea1f3f09b77974e3007cea2ebab3b74930ea0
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
  - path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
    sha256: 75b3748ecdee1972eaed5aee8b586a5307230cda558ae2d4614bf50946ce15cc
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
  - path: reviews/structured/20261215T215041Z-alto-rio-negro-tropical-e-horizon/review.yaml
    sha256: e37661558669aeac052904bf751578e10641f5c6ca7690719a39a93dde43dd9d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.cd2c75c5f4
  label: tropical forest soil E horizon
  path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
scope:
  description: Field horizon positions and total carbon in the separated clay from
    two forested Campinarana podzols.
  selection: Rossin’s doctoral thesis describes four trenches in a 1-ha catchment
    near São Gabriel da Cachoeira, upper Rio Negro, Brazil. The map and descriptions
    place the deep podzol and the hydromorphic podzol under forested Campinarana.
    The other two trenches sampled a cryptopodzol and a gleysol. Seventeen soil samples
    across the four trenches were collected during low water in November 2010. The
    carbon comparison uses the two profiles with clearly identified E horizons.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cd2c75c5f4
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.cd2c75c5f4
  locator: Native tropical forest E horizon and two previous studies.
  summary: Rossin’s doctoral thesis describes four trenches in a 1-ha catchment near
    São Gabriel da Cachoeira, upper Rio Negro, Brazil. The map and descriptions place
    the deep podzol and the hydromorphic podzol under forested Campinarana. The other
    two trenches sampled a cryptopodzol and a gleysol. Seventeen soil samples across
    the four trenches were collected during low water in November 2010. The carbon
    comparison uses the two profiles with clearly identified E horizons.
  snapshot_sha256: 75b3748ecdee1972eaed5aee8b586a5307230cda558ae2d4614bf50946ce15cc
  accessed_at: '2026-12-17T23:32:27.352418Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://hdl.handle.net/11449/152503
  locator: Chapter 2 §§2.2–2.4 and Figs. 2.2–2.3; field sampling and analytical denominator.
  summary: Chapter 2, Methods §2.3.3 and the sentence preceding Table 2.1 identify
    the denominator as the mass of the separated clay-size fraction (≤2 µm in Results).
    Dry combustion measured total carbon in the 17 separated fractions. The four trenches
    were selected along a mapped slope. Each of the two compared soils contributed
    one profile and the table gives one value for each reported horizon. In the deep
    podzol, E2 extended from 73 to 153 cm and met the Bh at 153 cm. In the hydromorphic
    podzol, Table 2.1 places E at 42–97 cm and Bh below 97 cm. The table interval
    spans 55 cm; the profile description calls the white E1 layer 45 cm thick. Figure
    2.2 maps both profiles under the forest with their surrounding soils.
  snapshot_sha256: 469b178abf2becee898fb319278a9324b92426fb5e13eaf7f800490a6df3d661
  accessed_at: '2026-12-17T23:32:27.352418Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://hdl.handle.net/11449/152503
  locator: Chapter 2, Table 2.1, printed p. 52. Deep and hydromorphic podzol rows.
  summary: The deep podzol had 48.84% total C in the separated clay fraction of AE
    (13–45 cm), 10.06% in E2 (73–153 cm) and 38.40% in the immediately underlying
    Bh (153 cm and deeper). The morphological description identifies E1 between AE
    and E2. Table 2.1 gives no clay carbon concentration for that E1. The hydromorphic
    podzol had 42.54% total C in the separated clay fraction of AE (20–42 cm), 16.31%
    in E (42–97 cm) and 29.14% in Bh (97 cm and deeper). The measured E fraction contained
    less carbon by mass than either neighboring fraction in this profile.
  snapshot_sha256: 68d67fed39600eeb30f302d5ab37128fe818681fb8740ff7149d43f068a0fbf5
  accessed_at: '2026-12-17T23:32:27.352418Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://hdl.handle.net/11449/152503
  locator: Chapter 2 §§2.2–2.4 and map graticule; existing Lucas primary §2.1.
  summary: Both profiles contained over 95% sand. The percentages refer to the fine
    fraction after separation. Table 2.1 gives neither whole-soil carbon stocks, uncertainty
    by horizon, nor independent site replication, and its chemistry cannot quantify
    transport between the horizons. The regional-setting coordinates in §2.2 (0°14′
    S, 66°47′ W) differ from the Fig. 2.2 map graticule (near 0°13′ S, 67°00′ W).
    Both differ from the Lucas et al. catena at 0°06′21″ S, 66°54′22″ W, which supplied
    soil-water observations. Figure 2.2 and §2.4 also give different hydromorphic
    water-table depths for June 24, 2010. The selected contrast uses the E and Bh
    boundaries in the carbon table.
  snapshot_sha256: 1544527f07553a6c7be008940b67e7aadf6e7549dc81668a6a42275e7e33902e
  accessed_at: '2026-12-17T23:32:27.352418Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sao-gabriel-tropical-forest-e-horizon-clay-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sao-gabriel-tropical-forest-e-horizon-clay-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sao-gabriel-tropical-forest-e-horizon-clay-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Clay-fraction carbon across two forested Campinarana E horizons near São
    Gabriel da Cachoeira
  outcome: supported
  summary: Rossin’s doctoral thesis describes four trenches in a 1-ha catchment near
    São Gabriel da Cachoeira, upper Rio Negro, Brazil. The map and descriptions place
    the deep podzol and the hydromorphic podzol under forested Campinarana. The other
    two trenches sampled a cryptopodzol and a gleysol. Seventeen soil samples across
    the four trenches were collected during low water in November 2010. The carbon
    comparison uses the two profiles with clearly identified E horizons. Chapter 2,
    Methods §2.3.3 and the sentence preceding Table 2.1 identify the denominator as
    the mass of the separated clay-size fraction (≤2 µm in Results). Dry combustion
    measured total carbon in the 17 separated fractions. The four trenches were selected
    along a mapped slope. Each of the two compared soils contributed one profile and
    the table gives one value for each reported horizon. In the deep podzol, E2 extended
    from 73 to 153 cm and met the Bh at 153 cm. In the hydromorphic podzol, Table
    2.1 places E at 42–97 cm and Bh below 97 cm. The table interval spans 55 cm; the
    profile description calls the white E1 layer 45 cm thick. Figure 2.2 maps both
    profiles under the forest with their surrounding soils. The deep podzol had 48.84%
    total C in the separated clay fraction of AE (13–45 cm), 10.06% in E2 (73–153
    cm) and 38.40% in the immediately underlying Bh (153 cm and deeper). The morphological
    description identifies E1 between AE and E2. Table 2.1 gives no clay carbon concentration
    for that E1. The hydromorphic podzol had 42.54% total C in the separated clay
    fraction of AE (20–42 cm), 16.31% in E (42–97 cm) and 29.14% in Bh (97 cm and
    deeper). The measured E fraction contained less carbon by mass than either neighboring
    fraction in this profile. Both profiles contained over 95% sand. The percentages
    refer to the fine fraction after separation. Table 2.1 gives neither whole-soil
    carbon stocks, uncertainty by horizon, nor independent site replication, and its
    chemistry cannot quantify transport between the horizons. The regional-setting
    coordinates in §2.2 (0°14′ S, 66°47′ W) differ from the Fig. 2.2 map graticule
    (near 0°13′ S, 67°00′ W). Both differ from the Lucas et al. catena at 0°06′21″
    S, 66°54′22″ W, which supplied soil-water observations. Figure 2.2 and §2.4 also
    give different hydromorphic water-table depths for June 24, 2010. The selected
    contrast uses the E and Bh boundaries in the carbon table.
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: sao-gabriel-tropical-forest-e-horizon-clay-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The carbon-poor E clay in two forested profiles is consistent across these
    horizon samples
  description: In a deep and a hydromorphic podzol in one forested catchment, the
    separated E-horizon clay contained 10.06% and 16.31% total carbon by mass. The
    underlying Bh clay contained 38.4% and 29.14%, respectively. Each value represents
    a horizon sample from one soil profile.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the São Gabriel field horizon depths and clay-fraction carbon contrasts
    with exact sample denominators.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two previous studies and all native source material.
  - Check the E2 and E carbon concentrations against the original table, including
    the matching AE and Bh values.
  - Identify the two sampling profiles, different hydromorphic thickness values and
    distinct Lucas catena.
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Authoritative study graph
limitations:
- Both profiles contained over 95% sand. The percentages refer to the fine fraction
  after separation. Table 2.1 gives neither whole-soil carbon stocks, uncertainty
  by horizon, nor independent site replication, and its chemistry cannot quantify
  transport between the horizons. The regional-setting coordinates in §2.2 (0°14′
  S, 66°47′ W) differ from the Fig. 2.2 map graticule (near 0°13′ S, 67°00′ W). Both
  differ from the Lucas et al. catena at 0°06′21″ S, 66°54′22″ W, which supplied soil-water
  observations. Figure 2.2 and §2.4 also give different hydromorphic water-table depths
  for June 24, 2010. The selected contrast uses the E and Bh boundaries in the carbon
  table.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T215041Z-alto-rio-negro-tropical-e-horizon
  relationship: follows_up
```
