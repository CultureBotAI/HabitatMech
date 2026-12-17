# Organic-horizon enzyme activities after long-term nitrate addition in Michigan forests

- Review: 20261217T214938Z-michigan-forest-organic-horizon-nitrogen-and-decay-enzymes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:47:58.617816Z
- Finished UTC: 2026-12-17T21:49:38.181467Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 2013 ten forest-floor samples per plot were pooled after removal of the fresh litter. The material assayed comprised the partially and well decomposed organic horizons, Oe and Oa. Cellobiohydrolase potential activity averaged 52% lower in samples from the nitrate-addition plots than in the ambient plots (P = 0.02). This assay concerns the capacity to hydrolyze a cellulose-derived substrate. Peroxidase potential activity was 50% lower under long-term nitrate addition (P = 0.01). The activity was measured in material from the same organic horizons.

## Scope And Provenance

Pooled Oe and Oa soil from four Michigan sugar maple stands.

Selection: An organic horizon of a forest soil profile.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3183d2b90d12d06e3e0bc9e42c958a4a54e427bd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.037e9fd186 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml | generated | forest soil organic horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.037e9fd186 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.037e9fd186 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.037e9fd186 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen deposition and organic-horizon enzyme activity

evidence: supported. Targets: habitatmech:GOLD.037e9fd186.

At four sugar maple stands across Michigan the investigators compared three plots receiving ambient deposition with three receiving added nitrate per stand. Annual additions supplied 30 kg nitrogen per hectare beginning in 1994. In 2013 ten forest-floor samples per plot were pooled after removal of the fresh litter. The material assayed comprised the partially and well decomposed organic horizons, Oe and Oa. Cellobiohydrolase potential activity averaged 52% lower in samples from the nitrate-addition plots than in the ambient plots (P = 0.02). This assay concerns the capacity to hydrolyze a cellulose-derived substrate. Peroxidase potential activity was 50% lower under long-term nitrate addition (P = 0.01). The activity was measured in material from the same organic horizons. The estimated change in phenol oxidase activity was a 21% decrease (P = 0.10). The study did not detect a significant treatment effect on this enzyme at the 0.05 level. The mean potential activity of N-acetylglucosaminidase was 61% higher in treated samples. This contrast was nonsignificant (P = 0.37).

## Findings

### F1: Four organic-horizon enzyme assays distinguish responses to nitrate addition

minor / open / confirmed; issue key: michigan-forest-organic-horizon-nitrogen-and-decay-enzymes.

At four sugar maple stands across Michigan the investigators compared three plots receiving ambient deposition with three receiving added nitrate per stand. Annual additions supplied 30 kg nitrogen per hectare beginning in 1994. In 2013 ten forest-floor samples per plot were pooled after removal of the fresh litter. The material assayed comprised the partially and well decomposed organic horizons, Oe and Oa. Cellobiohydrolase potential activity averaged 52% lower in samples from the nitrate-addition plots than in the ambient plots (P = 0.02). This assay concerns the capacity to hydrolyze a cellulose-derived substrate. Peroxidase potential activity was 50% lower under long-term nitrate addition (P = 0.01). The activity was measured in material from the same organic horizons. The estimated change in phenol oxidase activity was a 21% decrease (P = 0.10). The study did not detect a significant treatment effect on this enzyme at the 0.05 level. The mean potential activity of N-acetylglucosaminidase was 61% higher in treated samples. This contrast was nonsignificant (P = 0.37).

## Recommended Actions And Acceptance Checks

### ACT1

Add the four measured organic-horizon enzyme contrasts under field nitrate addition.

- Check the distinct significance results for all four assays.
- Keep plot, pooled sample and analytical replicate distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml; Native identity and source attestation | supports | An organic horizon of a forest soil profile. |
| E2 | https://doi.org/10.3389/fmicb.2016.00259; Site description and Table 1 | supports | At four sugar maple stands across Michigan the investigators compared three plots receiving ambient deposition with three receiving added nitrate per stand. Annual additions supplied 30 kg nitrogen per hectare beginning in 1994. |
| E3 | https://doi.org/10.3389/fmicb.2016.00259; Forest floor sampling, late May to early June 2013 | supports | In 2013 ten forest-floor samples per plot were pooled after removal of the fresh litter. The material assayed comprised the partially and well decomposed organic horizons, Oe and Oa. |
| E4 | https://doi.org/10.3389/fmicb.2016.00259; Figure 1 and opening Results and discussion paragraph, cellobiohydrolase | supports | Cellobiohydrolase potential activity averaged 52% lower in samples from the nitrate-addition plots than in the ambient plots (P = 0.02). This assay concerns the capacity to hydrolyze a cellulose-derived substrate. |
| E5 | https://doi.org/10.3389/fmicb.2016.00259; Figure 1 and opening Results and discussion paragraph, peroxidase | supports | Peroxidase potential activity was 50% lower under long-term nitrate addition (P = 0.01). The activity was measured in material from the same organic horizons. |
| E6 | https://doi.org/10.3389/fmicb.2016.00259; Figure 1 and opening Results and discussion paragraph, phenol oxidase | supports | The estimated change in phenol oxidase activity was a 21% decrease (P = 0.10). The study did not detect a significant treatment effect on this enzyme at the 0.05 level. |
| E7 | https://doi.org/10.3389/fmicb.2016.00259; Figure 1 and opening Results and discussion paragraph, N-acetylglucosaminidase | supports | The mean potential activity of N-acetylglucosaminidase was 61% higher in treated samples. This contrast was nonsignificant (P = 0.37). |

## Limits And Additional Notes

- The treatment was applied to forest plots. The enzyme endpoints were measured in laboratory assays of their composite organic horizons.
- Potential activities do not establish field decomposition rates or identify the organisms responsible. The two organic horizons were pooled.
- The paper cites earlier measurements of carbon accumulation and decay at the sites. Those measurements are outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T214938Z-michigan-forest-organic-horizon-nitrogen-and-decay-enzymes
kind: record
repository: CultureBotAI/HabitatMech
title: Organic-horizon enzyme activities after long-term nitrate addition in Michigan
  forests
started_at: '2026-12-17T21:47:58.617816Z'
finished_at: '2026-12-17T21:49:38.181467Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original treatment design, Figure 1 and Results and
    verified all effect sizes and P values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 2013 ten forest-floor samples per plot were pooled after removal of the
  fresh litter. The material assayed comprised the partially and well decomposed organic
  horizons, Oe and Oa. Cellobiohydrolase potential activity averaged 52% lower in
  samples from the nitrate-addition plots than in the ambient plots (P = 0.02). This
  assay concerns the capacity to hydrolyze a cellulose-derived substrate. Peroxidase
  potential activity was 50% lower under long-term nitrate addition (P = 0.01). The
  activity was measured in material from the same organic horizons.
source:
  git_revision: 3183d2b90d12d06e3e0bc9e42c958a4a54e427bd
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
    sha256: 7fdb7805e9ad446252972a74790ab5975f702c6c9a903d8eaa88bc6ce911bf32
    role: target
  - path: reviews/structured/20261216T150509Z-southern-appalachian-forest-organic-horizon/review.yaml
    sha256: 87d0a3244eb62ac1a4582348879ea597c482d150f88a6878b8c52f36c1413207
    role: context
targets:
- target_id: habitatmech:GOLD.037e9fd186
  label: forest soil organic horizon
  path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    role: Authoritative study graph
scope:
  description: Pooled Oe and Oa soil from four Michigan sugar maple stands.
  selection: An organic horizon of a forest soil profile.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.037e9fd186
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  locator: Native identity and source attestation
  summary: An organic horizon of a forest soil profile.
  snapshot_sha256: 7fdb7805e9ad446252972a74790ab5975f702c6c9a903d8eaa88bc6ce911bf32
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00259
  locator: Site description and Table 1
  summary: At four sugar maple stands across Michigan the investigators compared three
    plots receiving ambient deposition with three receiving added nitrate per stand.
    Annual additions supplied 30 kg nitrogen per hectare beginning in 1994.
  snapshot_sha256: 8c48274a1be984518112a9e35d92aca29c856b5800443ba519e81eb26aa5e840
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00259
  locator: Forest floor sampling, late May to early June 2013
  summary: In 2013 ten forest-floor samples per plot were pooled after removal of
    the fresh litter. The material assayed comprised the partially and well decomposed
    organic horizons, Oe and Oa.
  snapshot_sha256: 8c48274a1be984518112a9e35d92aca29c856b5800443ba519e81eb26aa5e840
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00259
  locator: Figure 1 and opening Results and discussion paragraph, cellobiohydrolase
  summary: Cellobiohydrolase potential activity averaged 52% lower in samples from
    the nitrate-addition plots than in the ambient plots (P = 0.02). This assay concerns
    the capacity to hydrolyze a cellulose-derived substrate.
  snapshot_sha256: 8c48274a1be984518112a9e35d92aca29c856b5800443ba519e81eb26aa5e840
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00259
  locator: Figure 1 and opening Results and discussion paragraph, peroxidase
  summary: Peroxidase potential activity was 50% lower under long-term nitrate addition
    (P = 0.01). The activity was measured in material from the same organic horizons.
  snapshot_sha256: 8c48274a1be984518112a9e35d92aca29c856b5800443ba519e81eb26aa5e840
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00259
  locator: Figure 1 and opening Results and discussion paragraph, phenol oxidase
  summary: The estimated change in phenol oxidase activity was a 21% decrease (P =
    0.10). The study did not detect a significant treatment effect on this enzyme
    at the 0.05 level.
  snapshot_sha256: 8c48274a1be984518112a9e35d92aca29c856b5800443ba519e81eb26aa5e840
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00259
  locator: Figure 1 and opening Results and discussion paragraph, N-acetylglucosaminidase
  summary: The mean potential activity of N-acetylglucosaminidase was 61% higher in
    treated samples. This contrast was nonsignificant (P = 0.37).
  snapshot_sha256: 8c48274a1be984518112a9e35d92aca29c856b5800443ba519e81eb26aa5e840
  accessed_at: '2026-12-17T21:49:38.181467Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/michigan-forest-organic-horizon-nitrogen-and-decay-enzymes/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/michigan-forest-organic-horizon-nitrogen-and-decay-enzymes/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/michigan-forest-organic-horizon-nitrogen-and-decay-enzymes/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen deposition and organic-horizon enzyme activity
  outcome: supported
  summary: At four sugar maple stands across Michigan the investigators compared three
    plots receiving ambient deposition with three receiving added nitrate per stand.
    Annual additions supplied 30 kg nitrogen per hectare beginning in 1994. In 2013
    ten forest-floor samples per plot were pooled after removal of the fresh litter.
    The material assayed comprised the partially and well decomposed organic horizons,
    Oe and Oa. Cellobiohydrolase potential activity averaged 52% lower in samples
    from the nitrate-addition plots than in the ambient plots (P = 0.02). This assay
    concerns the capacity to hydrolyze a cellulose-derived substrate. Peroxidase potential
    activity was 50% lower under long-term nitrate addition (P = 0.01). The activity
    was measured in material from the same organic horizons. The estimated change
    in phenol oxidase activity was a 21% decrease (P = 0.10). The study did not detect
    a significant treatment effect on this enzyme at the 0.05 level. The mean potential
    activity of N-acetylglucosaminidase was 61% higher in treated samples. This contrast
    was nonsignificant (P = 0.37).
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: michigan-forest-organic-horizon-nitrogen-and-decay-enzymes
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Four organic-horizon enzyme assays distinguish responses to nitrate addition
  description: At four sugar maple stands across Michigan the investigators compared
    three plots receiving ambient deposition with three receiving added nitrate per
    stand. Annual additions supplied 30 kg nitrogen per hectare beginning in 1994.
    In 2013 ten forest-floor samples per plot were pooled after removal of the fresh
    litter. The material assayed comprised the partially and well decomposed organic
    horizons, Oe and Oa. Cellobiohydrolase potential activity averaged 52% lower in
    samples from the nitrate-addition plots than in the ambient plots (P = 0.02).
    This assay concerns the capacity to hydrolyze a cellulose-derived substrate. Peroxidase
    potential activity was 50% lower under long-term nitrate addition (P = 0.01).
    The activity was measured in material from the same organic horizons. The estimated
    change in phenol oxidase activity was a 21% decrease (P = 0.10). The study did
    not detect a significant treatment effect on this enzyme at the 0.05 level. The
    mean potential activity of N-acetylglucosaminidase was 61% higher in treated samples.
    This contrast was nonsignificant (P = 0.37).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.037e9fd186
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the four measured organic-horizon enzyme contrasts under field
    nitrate addition.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the distinct significance results for all four assays.
  - Keep plot, pooled sample and analytical replicate distinct.
  target_ids:
  - habitatmech:GOLD.037e9fd186
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    role: Authoritative study graph
limitations:
- The treatment was applied to forest plots. The enzyme endpoints were measured in
  laboratory assays of their composite organic horizons.
- Potential activities do not establish field decomposition rates or identify the
  organisms responsible. The two organic horizons were pooled.
- The paper cites earlier measurements of carbon accumulation and decay at the sites.
  Those measurements are outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T150509Z-southern-appalachian-forest-organic-horizon
  relationship: The earlier Conasauga study measured stocks after fire. This experiment
    manipulates nitrate and assays extracellular enzymes in Oe/Oa material.
```
