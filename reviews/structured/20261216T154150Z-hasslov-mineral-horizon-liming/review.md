# Mineral soil pH and carbon stocks after 32 years of field liming at Hasslöv

- Review: 20261216T154150Z-hasslov-mineral-horizon-liming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:40:05.288554Z
- Finished UTC: 2026-12-16T15:41:50.264124Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Hasslöv, mineral soil at 10–20 cm had higher mean water pH 32 years after dolomitic liming than in the concurrent unamended plots. In that interval the mean soil carbon stock increased in the limed plots and had the same rounded starting and final values in the control plots. Four blocks supplied the field replicates.

## Scope And Provenance

The fixed 10–20 cm mineral interval in D0 and D3 plots of one Swedish spruce-stand trial.

Selection: GOLD node 5588 directly maps the Environmental &gt; Terrestrial &gt; Soil &gt; Mineral horizon path to ENVO:03600011. The Hasslöv spruce trial sampled a fixed 10–20 cm interval below the top of mineral soil, after separate removal of the organic horizons. The authors describe the Podzol profile as A/E, Bhs, Bs and BC beneath O. They composited this subsurface mineral material by depth within each plot; individual genetic horizon boundaries in the cores were not recorded.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8ecacc26dc16aed3f212b3245f15f7776d79b0ee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600011 | data/habitats/terrestrial/mineral_horizon.yaml | generated | mineral horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:03600011 | The native validation passed. |
| overlay | passed | True | ENVO:03600011 | The native validation passed. |
| strict | passed | True | ENVO:03600011 | The native validation passed. |

## Scientific And Domain Assessments

### Water pH and estimated soil C stock at 10–20 cm mineral depth after field liming

evidence: supported. Targets: ENVO:03600011.

In 1984 a Norway spruce stand at Hasslöv, southwestern Sweden, received a single field liming treatment. Each of four blocks had a separate 40 × 40 m plot per treatment. This comparison uses the unamended plots (D0) and plots treated with 8.75 Mg dolomitic lime/ha (D3). Investigators sampled mineral soil 10–20 cm below the mineral surface after removal of the organic layers and pooled locations within each plot. The nine sampling locations per plot in 2016 were subsamples. At 10–20 cm mineral depth, mean soil pH measured in water began near 4.2 in both groups in 1984. By 2016 the D3 mean was about 5.0 and the unamended mean about 4.2 (Fig. 2, lower panel). The figure shows four block replicates and standard errors. The D3 baseline and endpoint are also given in the Results. The authors provide no P value for this individual year-32 pH comparison. At the same 10–20 cm mineral depth, mean soil C stock in June 1984 and October 2016 was 1.83 and 2.11 kg C/m² in D3 and 1.84 and 1.84 kg C/m² in D0. Table 3 gives the paired 32-year changes as +0.29 ± 0.15 and 0.00 ± 0.04 kg C/m², respectively (mean ± SE, four replicate blocks). Stocks were estimated from collected soil material with a 30% deduction for stoniness.

## Findings

### F1: The Hasslöv liming experiment measured long-term changes in a defined mineral soil interval

minor / open / confirmed; issue key: hasslov-mineral-horizon-liming.

In 1984 a Norway spruce stand at Hasslöv, southwestern Sweden, received a single field liming treatment. Each of four blocks had a separate 40 × 40 m plot per treatment. This comparison uses the unamended plots (D0) and plots treated with 8.75 Mg dolomitic lime/ha (D3). Investigators sampled mineral soil 10–20 cm below the mineral surface after removal of the organic layers and pooled locations within each plot. The nine sampling locations per plot in 2016 were subsamples. At 10–20 cm mineral depth, mean soil pH measured in water began near 4.2 in both groups in 1984. By 2016 the D3 mean was about 5.0 and the unamended mean about 4.2 (Fig. 2, lower panel). The figure shows four block replicates and standard errors. The D3 baseline and endpoint are also given in the Results. The authors provide no P value for this individual year-32 pH comparison. At the same 10–20 cm mineral depth, mean soil C stock in June 1984 and October 2016 was 1.83 and 2.11 kg C/m² in D3 and 1.84 and 1.84 kg C/m² in D0. Table 3 gives the paired 32-year changes as +0.29 ± 0.15 and 0.00 ± 0.04 kg C/m², respectively (mean ± SE, four replicate blocks). Stocks were estimated from collected soil material with a 30% deduction for stoniness.

## Recommended Actions And Acceptance Checks

### ACT1

Append the replicated Hasslöv mineral soil pH and carbon stock comparisons.

- Verify the depth datum, formation of plot composites and matched block comparison in the original Methods.
- Read the lower panel of Figure 2 against Table 2 treatment codes and the original Results.
- Check the dated mean stocks and paired changes in Table 3 and preserve the entire Klosterhede study and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_horizon.yaml; Native identity and source attestation | supports | GOLD node 5588 directly maps the Environmental &gt; Terrestrial &gt; Soil &gt; Mineral horizon path to ENVO:03600011. The Hasslöv spruce trial sampled a fixed 10–20 cm interval below the top of mineral soil, after separate removal of the organic horizons. The authors describe the Podzol profile as A/E, Bhs, Bs and BC beneath O. They composited this subsurface mineral material by depth within each plot; individual genetic horizon boundaries in the cores were not recorded. |
| E2 | https://doi.org/10.1007/s10021-020-00563-y; Methods, pp. 970–973, and Figure 1 and Tables 1–2. Profile description, field design, treatment codes, sampling and analysis. | supports | In 1984 a Norway spruce stand at Hasslöv, southwestern Sweden, received a single field liming treatment. Each of four blocks had a separate 40 × 40 m plot per treatment. This comparison uses the unamended plots (D0) and plots treated with 8.75 Mg dolomitic lime/ha (D3). Investigators sampled mineral soil 10–20 cm below the mineral surface after removal of the organic layers and pooled locations within each plot. The nine sampling locations per plot in 2016 were subsamples. |
| E3 | https://doi.org/10.1007/s10021-020-00563-y; Figure 2 lower panel on p. 973 and Results, Soil pH. Dark circles D0 and open squares D3, means ± SE. | supports | At 10–20 cm mineral depth, mean soil pH measured in water began near 4.2 in both groups in 1984. By 2016 the D3 mean was about 5.0 and the unamended mean about 4.2 (Fig. 2, lower panel). The figure shows four block replicates and standard errors. The D3 baseline and endpoint are also given in the Results. The authors provide no P value for this individual year-32 pH comparison. |
| E4 | https://doi.org/10.1007/s10021-020-00563-y; Table 3, p. 974. D0 and D3 at mineral depth 10–20 cm, years 0 and 32 and column headed mean increase ± SE. Soil sampling, p. 971. | supports | At the same 10–20 cm mineral depth, mean soil C stock in June 1984 and October 2016 was 1.83 and 2.11 kg C/m² in D3 and 1.84 and 1.84 kg C/m² in D0. Table 3 gives the paired 32-year changes as +0.29 ± 0.15 and 0.00 ± 0.04 kg C/m², respectively (mean ± SE, four replicate blocks). Stocks were estimated from collected soil material with a 30% deduction for stoniness. |

## Limits And Additional Notes

- Each treatment had one plot in each of four blocks at one site. Four to nine sampling positions per plot were normally pooled within each mineral depth. The authors do not specify a method of randomized assignment in this paper.
- The 10–20 cm interval was measured from the mineral soil surface. The profile was described as a Podzol with several mineral horizons. The fixed-depth samples support this general mineral-horizon owner without establishing that they contained a single pedogenic subtype.
- The pH endpoint in the unamended plots is approximate from the lower panel of Figure 2. Error bars there represent SE. June 1984 was the baseline for soil C. The 1984–2016 differences in Table 3 were calculated before the displayed annual means were rounded.
- The authors report P&lt;0.05 for an increase of 0.6 kg C/m² in D3 across 10–30 cm. That result covers both 10-cm intervals and cannot supply significance for 10–20 cm alone or for a treatment-by-time comparison at that depth. The soil C data do not measure carbon transport, an earthworm contribution or sequestration flux.
- GOLD node 5588 directly maps the Environmental &gt; Terrestrial &gt; Soil &gt; Mineral horizon path to ENVO:03600011. The Hasslöv spruce trial sampled a fixed 10–20 cm interval below the top of mineral soil, after separate removal of the organic horizons. The authors describe the Podzol profile as A/E, Bhs, Bs and BC beneath O. They composited this subsurface mineral material by depth within each plot; individual genetic horizon boundaries in the cores were not recorded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T154150Z-hasslov-mineral-horizon-liming
kind: record
repository: CultureBotAI/HabitatMech
title: Mineral soil pH and carbon stocks after 32 years of field liming at Hasslöv
started_at: '2026-12-16T15:40:05.288554Z'
finished_at: '2026-12-16T15:41:50.264124Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the article’s plot design, sampling methods, Figure
    2 and Table 3 with an independent numerical readback and the current native source.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Hasslöv, mineral soil at 10–20 cm had higher mean water pH 32 years after
  dolomitic liming than in the concurrent unamended plots. In that interval the mean
  soil carbon stock increased in the limed plots and had the same rounded starting
  and final values in the control plots. Four blocks supplied the field replicates.
source:
  git_revision: 8ecacc26dc16aed3f212b3245f15f7776d79b0ee
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_horizon.yaml
    sha256: d1872284c84cdfd12782eae9607cedbb7267fc99100d249f5aadcbd99e6b3e1b
    role: target
  - path: reviews/structured/20261211T044006Z-generic-horizons-mechanisms-audit/review.yaml
    sha256: c8e9b1493e1054df70d700740016a83c3c92e6dbed90dd334957c90627676318
    role: context
  - path: reviews/structured/20261211T045839Z-generic-horizons-applied-experiments/review.yaml
    sha256: 7647e02763d451a7dbe778caf8997fe3f04d6df6d896ee5c1bebaffcb3234060
    role: context
  - path: reviews/structured/20261215T121718Z-klosterhede-e-horizon-area-contrasts/review.yaml
    sha256: d9716d2361c8fd5f83ff7cda1a9039b48b44c2d4d2aba81de401cb1a90bc6bba
    role: context
targets:
- target_id: ENVO:03600011
  label: mineral horizon
  path: data/habitats/terrestrial/mineral_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Authoritative study graph
scope:
  description: The fixed 10–20 cm mineral interval in D0 and D3 plots of one Swedish
    spruce-stand trial.
  selection: GOLD node 5588 directly maps the Environmental > Terrestrial > Soil >
    Mineral horizon path to ENVO:03600011. The Hasslöv spruce trial sampled a fixed
    10–20 cm interval below the top of mineral soil, after separate removal of the
    organic horizons. The authors describe the Podzol profile as A/E, Bhs, Bs and
    BC beneath O. They composited this subsurface mineral material by depth within
    each plot; individual genetic horizon boundaries in the cores were not recorded.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03600011
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_horizon.yaml
  locator: Native identity and source attestation
  summary: GOLD node 5588 directly maps the Environmental > Terrestrial > Soil > Mineral
    horizon path to ENVO:03600011. The Hasslöv spruce trial sampled a fixed 10–20
    cm interval below the top of mineral soil, after separate removal of the organic
    horizons. The authors describe the Podzol profile as A/E, Bhs, Bs and BC beneath
    O. They composited this subsurface mineral material by depth within each plot;
    individual genetic horizon boundaries in the cores were not recorded.
  snapshot_sha256: d1872284c84cdfd12782eae9607cedbb7267fc99100d249f5aadcbd99e6b3e1b
  accessed_at: '2026-12-16T15:41:50.264124Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-020-00563-y
  locator: Methods, pp. 970–973, and Figure 1 and Tables 1–2. Profile description,
    field design, treatment codes, sampling and analysis.
  summary: In 1984 a Norway spruce stand at Hasslöv, southwestern Sweden, received
    a single field liming treatment. Each of four blocks had a separate 40 × 40 m
    plot per treatment. This comparison uses the unamended plots (D0) and plots treated
    with 8.75 Mg dolomitic lime/ha (D3). Investigators sampled mineral soil 10–20
    cm below the mineral surface after removal of the organic layers and pooled locations
    within each plot. The nine sampling locations per plot in 2016 were subsamples.
  snapshot_sha256: 2a3dabad084c226c8c2e1f78f1e9316d16ff369ab01acf42ee20ff3d82a40b39
  accessed_at: '2026-12-16T15:41:50.264124Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-020-00563-y
  locator: Figure 2 lower panel on p. 973 and Results, Soil pH. Dark circles D0 and
    open squares D3, means ± SE.
  summary: At 10–20 cm mineral depth, mean soil pH measured in water began near 4.2
    in both groups in 1984. By 2016 the D3 mean was about 5.0 and the unamended mean
    about 4.2 (Fig. 2, lower panel). The figure shows four block replicates and standard
    errors. The D3 baseline and endpoint are also given in the Results. The authors
    provide no P value for this individual year-32 pH comparison.
  snapshot_sha256: 067c9561dce53d86af92845ab6258fb9c5b6120b153a161b738c67d9c6b3c6fd
  accessed_at: '2026-12-16T15:41:50.264124Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-020-00563-y
  locator: Table 3, p. 974. D0 and D3 at mineral depth 10–20 cm, years 0 and 32 and
    column headed mean increase ± SE. Soil sampling, p. 971.
  summary: At the same 10–20 cm mineral depth, mean soil C stock in June 1984 and
    October 2016 was 1.83 and 2.11 kg C/m² in D3 and 1.84 and 1.84 kg C/m² in D0.
    Table 3 gives the paired 32-year changes as +0.29 ± 0.15 and 0.00 ± 0.04 kg C/m²,
    respectively (mean ± SE, four replicate blocks). Stocks were estimated from collected
    soil material with a 30% deduction for stoniness.
  snapshot_sha256: 0ec351b5597b635119c2832e47e42421411d387cd961db56d78cc06582e6ecdc
  accessed_at: '2026-12-16T15:41:50.264124Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hasslov-mineral-horizon-liming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hasslov-mineral-horizon-liming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hasslov-mineral-horizon-liming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water pH and estimated soil C stock at 10–20 cm mineral depth after field
    liming
  outcome: supported
  summary: In 1984 a Norway spruce stand at Hasslöv, southwestern Sweden, received
    a single field liming treatment. Each of four blocks had a separate 40 × 40 m
    plot per treatment. This comparison uses the unamended plots (D0) and plots treated
    with 8.75 Mg dolomitic lime/ha (D3). Investigators sampled mineral soil 10–20
    cm below the mineral surface after removal of the organic layers and pooled locations
    within each plot. The nine sampling locations per plot in 2016 were subsamples.
    At 10–20 cm mineral depth, mean soil pH measured in water began near 4.2 in both
    groups in 1984. By 2016 the D3 mean was about 5.0 and the unamended mean about
    4.2 (Fig. 2, lower panel). The figure shows four block replicates and standard
    errors. The D3 baseline and endpoint are also given in the Results. The authors
    provide no P value for this individual year-32 pH comparison. At the same 10–20
    cm mineral depth, mean soil C stock in June 1984 and October 2016 was 1.83 and
    2.11 kg C/m² in D3 and 1.84 and 1.84 kg C/m² in D0. Table 3 gives the paired 32-year
    changes as +0.29 ± 0.15 and 0.00 ± 0.04 kg C/m², respectively (mean ± SE, four
    replicate blocks). Stocks were estimated from collected soil material with a 30%
    deduction for stoniness.
  target_ids:
  - ENVO:03600011
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hasslov-mineral-horizon-liming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Hasslöv liming experiment measured long-term changes in a defined mineral
    soil interval
  description: In 1984 a Norway spruce stand at Hasslöv, southwestern Sweden, received
    a single field liming treatment. Each of four blocks had a separate 40 × 40 m
    plot per treatment. This comparison uses the unamended plots (D0) and plots treated
    with 8.75 Mg dolomitic lime/ha (D3). Investigators sampled mineral soil 10–20
    cm below the mineral surface after removal of the organic layers and pooled locations
    within each plot. The nine sampling locations per plot in 2016 were subsamples.
    At 10–20 cm mineral depth, mean soil pH measured in water began near 4.2 in both
    groups in 1984. By 2016 the D3 mean was about 5.0 and the unamended mean about
    4.2 (Fig. 2, lower panel). The figure shows four block replicates and standard
    errors. The D3 baseline and endpoint are also given in the Results. The authors
    provide no P value for this individual year-32 pH comparison. At the same 10–20
    cm mineral depth, mean soil C stock in June 1984 and October 2016 was 1.83 and
    2.11 kg C/m² in D3 and 1.84 and 1.84 kg C/m² in D0. Table 3 gives the paired 32-year
    changes as +0.29 ± 0.15 and 0.00 ± 0.04 kg C/m², respectively (mean ± SE, four
    replicate blocks). Stocks were estimated from collected soil material with a 30%
    deduction for stoniness.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:03600011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the replicated Hasslöv mineral soil pH and carbon stock comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the depth datum, formation of plot composites and matched block comparison
    in the original Methods.
  - Read the lower panel of Figure 2 against Table 2 treatment codes and the original
    Results.
  - Check the dated mean stocks and paired changes in Table 3 and preserve the entire
    Klosterhede study and history.
  target_ids:
  - ENVO:03600011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Authoritative study graph
limitations:
- Each treatment had one plot in each of four blocks at one site. Four to nine sampling
  positions per plot were normally pooled within each mineral depth. The authors do
  not specify a method of randomized assignment in this paper.
- The 10–20 cm interval was measured from the mineral soil surface. The profile was
  described as a Podzol with several mineral horizons. The fixed-depth samples support
  this general mineral-horizon owner without establishing that they contained a single
  pedogenic subtype.
- The pH endpoint in the unamended plots is approximate from the lower panel of Figure
  2. Error bars there represent SE. June 1984 was the baseline for soil C. The 1984–2016
  differences in Table 3 were calculated before the displayed annual means were rounded.
- The authors report P<0.05 for an increase of 0.6 kg C/m² in D3 across 10–30 cm.
  That result covers both 10-cm intervals and cannot supply significance for 10–20
  cm alone or for a treatment-by-time comparison at that depth. The soil C data do
  not measure carbon transport, an earthworm contribution or sequestration flux.
- GOLD node 5588 directly maps the Environmental > Terrestrial > Soil > Mineral horizon
  path to ENVO:03600011. The Hasslöv spruce trial sampled a fixed 10–20 cm interval
  below the top of mineral soil, after separate removal of the organic horizons. The
  authors describe the Podzol profile as A/E, Bhs, Bs and BC beneath O. They composited
  this subsurface mineral material by depth within each plot; individual genetic horizon
  boundaries in the cores were not recorded.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T121718Z-klosterhede-e-horizon-area-contrasts
  relationship: The previous graph and the Klosterhede area-attribution review concern
    a Danish E-horizon nitrogen study. Both remain intact. The Hasslöv field trial
    reports independently measured Swedish mineral soil pH and carbon stocks by sampling
    depth.
```
