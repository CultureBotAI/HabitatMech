# Rye residues, nitrogen and carbon in Kalamazoo loam aggregates

- Review: 20261217T152349Z-kalamazoo-agricultural-loam-rye-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:22:27.644205Z
- Finished UTC: 2026-12-17T15:23:49.839493Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Returning rye roots and shoots increased carbon and nitrogen concentrations in large soil aggregates in July 1999. Rye root nitrogen was more concentrated as a share of local nitrogen in exterior layers than in aggregate interiors at that sampling.

## Scope And Provenance

Large soil aggregates from the cultivated surface horizon of an agricultural Kalamazoo loam in Michigan.

Selection: The GOLD path denotes agricultural soil with loam texture and counts 77 organism assertions. The Michigan field soil was described as Kalamazoo loam. The field trial is an independent instance of the class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e7dd7dedead44c582e0a338b087c72ccfcccdeef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.842c30e44d | data/habitats/terrestrial/agricultural_loam_soil.yaml | generated | agricultural loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.842c30e44d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.842c30e44d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.842c30e44d | The native validation passed. |

## Scientific And Domain Assessments

### Rye residues and the distribution of nitrogen within agricultural loam aggregates

evidence: supported. Targets: habitatmech:GOLD.842c30e44d.

Kavdır and Smucker used four replicates of each of four rye residue treatments in a randomized block field experiment on Kalamazoo loam. Open-ended cylinders in the cultivated surface horizon received the assigned residue treatments. Maize followed the rye. On 7 July 1999 the whole 6.3–9.5 mm aggregates from the upper 5 cm contained 1.30 g total nitrogen per kg with roots and shoots, compared with 0.80 g/kg in controls. The two treatments have different grouping letters in Table 1. The same whole aggregates had total carbon concentrations of 18.80 g/kg with rye roots and shoots and 12.20 g/kg in controls. Table 1 assigns these treatments different statistical groups. In July 1999 about 1.6% of exterior-layer nitrogen in the large aggregates was derived from labeled rye roots. This proportion was about three times that of the interiors. The denominator is nitrogen in the sampled layer.

## Findings

### F1: A field isotope experiment measured carbon, nitrogen and the location of rye-derived nitrogen in loam aggregates

minor / open / confirmed; issue key: kalamazoo-agricultural-loam-rye-nitrogen.

Kavdır and Smucker used four replicates of each of four rye residue treatments in a randomized block field experiment on Kalamazoo loam. Open-ended cylinders in the cultivated surface horizon received the assigned residue treatments. Maize followed the rye. On 7 July 1999 the whole 6.3–9.5 mm aggregates from the upper 5 cm contained 1.30 g total nitrogen per kg with roots and shoots, compared with 0.80 g/kg in controls. The two treatments have different grouping letters in Table 1. The same whole aggregates had total carbon concentrations of 18.80 g/kg with rye roots and shoots and 12.20 g/kg in controls. Table 1 assigns these treatments different statistical groups. In July 1999 about 1.6% of exterior-layer nitrogen in the large aggregates was derived from labeled rye roots. This proportion was about three times that of the interiors. The denominator is nitrogen in the sampled layer.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured rye-residue effects and the within-aggregate isotope comparison in Kalamazoo agricultural loam.

- Verify the 7 July 1999 whole-aggregate values and row groups in Table 1.
- Verify the nitrogen-isotope denominator and time dependence in Figure 10 and preserve the prior studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_loam_soil.yaml; Native identity and source attestation | supports | The GOLD path denotes agricultural soil with loam texture and counts 77 organism assertions. The Michigan field soil was described as Kalamazoo loam. The field trial is an independent instance of the class. |
| E2 | https://doi.org/10.1007/s11104-004-5294-x; Materials and methods, pp. 264–265, field design and residue treatments | supports | Kavdır and Smucker used four replicates of each of four rye residue treatments in a randomized block field experiment on Kalamazoo loam. Open-ended cylinders in the cultivated surface horizon received the assigned residue treatments. Maize followed the rye. Both rye roots remaining in place and cut shoots placed on the surface were compared with the no-cover-crop control. |
| E3 | https://doi.org/10.1007/s11104-004-5294-x; Table 1, whole aggregates at 0–5 cm on 7 July 1999 | supports | On 7 July 1999 the whole 6.3–9.5 mm aggregates from the upper 5 cm contained 1.30 g total nitrogen per kg with roots and shoots, compared with 0.80 g/kg in controls. The two treatments have different grouping letters in Table 1. The same whole aggregates had total carbon concentrations of 18.80 g/kg with rye roots and shoots and 12.20 g/kg in controls. Table 1 assigns these treatments different statistical groups. |
| E4 | https://doi.org/10.1007/s11104-004-5294-x; Results and Figure 10, root- and shoot-derived nitrogen by aggregate layer over time | supports | In July 1999 about 1.6% of exterior-layer nitrogen in the large aggregates was derived from labeled rye roots. This proportion was about three times that of the interiors. The denominator is nitrogen in the sampled layer. One month later the authors described similar percentages of root-derived and shoot-derived nitrogen in outer and inner regions of the large aggregates. Their interpretation of the changing gradient allows both internal redistribution and uptake by maize. |

## Limits And Additional Notes

- The carbon and nitrogen comparisons concern concentrations per unit aggregate mass in the sampled surface layer. They do not measure field-wide stocks or permanent sequestration.
- The isotope endpoint is the share of nitrogen derived from rye in a specified layer. The changing distribution does not independently quantify diffusion or maize uptake.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T152349Z-kalamazoo-agricultural-loam-rye-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Rye residues, nitrogen and carbon in Kalamazoo loam aggregates
started_at: '2026-12-17T15:22:27.644205Z'
finished_at: '2026-12-17T15:23:49.839493Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher PDF against the experimental station record
    and reviewed the table units, residue arms, soil texture and tracer denominator.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Returning rye roots and shoots increased carbon and nitrogen concentrations
  in large soil aggregates in July 1999. Rye root nitrogen was more concentrated as
  a share of local nitrogen in exterior layers than in aggregate interiors at that
  sampling.
source:
  git_revision: e7dd7dedead44c582e0a338b087c72ccfcccdeef
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_loam_soil.yaml
    sha256: 5d5077d99cf098fb04c7df45b83bc9a13f9054e345f6bf2188f39bb07d3afa72
    role: target
  - path: reviews/structured/20261215T190542Z-reckenholz-loam-surface-infiltration/review.yaml
    sha256: 27dbd5d4cc0345cb55058d390e9948a2d1adbf6c2c1750b30a62248653208015
    role: context
targets:
- target_id: habitatmech:GOLD.842c30e44d
  label: agricultural loam soil
  path: data/habitats/terrestrial/agricultural_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative study graph
scope:
  description: Large soil aggregates from the cultivated surface horizon of an agricultural
    Kalamazoo loam in Michigan.
  selection: The GOLD path denotes agricultural soil with loam texture and counts
    77 organism assertions. The Michigan field soil was described as Kalamazoo loam.
    The field trial is an independent instance of the class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.842c30e44d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_loam_soil.yaml
  locator: Native identity and source attestation
  summary: The GOLD path denotes agricultural soil with loam texture and counts 77
    organism assertions. The Michigan field soil was described as Kalamazoo loam.
    The field trial is an independent instance of the class.
  snapshot_sha256: 5d5077d99cf098fb04c7df45b83bc9a13f9054e345f6bf2188f39bb07d3afa72
  accessed_at: '2026-12-17T15:23:49.839493Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-004-5294-x
  locator: Materials and methods, pp. 264–265, field design and residue treatments
  summary: Kavdır and Smucker used four replicates of each of four rye residue treatments
    in a randomized block field experiment on Kalamazoo loam. Open-ended cylinders
    in the cultivated surface horizon received the assigned residue treatments. Maize
    followed the rye. Both rye roots remaining in place and cut shoots placed on the
    surface were compared with the no-cover-crop control.
  snapshot_sha256: e42bdce0fdf775cabe8a5269a60460284f12f18b210a4bd866ab96a691a91772
  accessed_at: '2026-12-17T15:23:49.839493Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-004-5294-x
  locator: Table 1, whole aggregates at 0–5 cm on 7 July 1999
  summary: On 7 July 1999 the whole 6.3–9.5 mm aggregates from the upper 5 cm contained
    1.30 g total nitrogen per kg with roots and shoots, compared with 0.80 g/kg in
    controls. The two treatments have different grouping letters in Table 1. The same
    whole aggregates had total carbon concentrations of 18.80 g/kg with rye roots
    and shoots and 12.20 g/kg in controls. Table 1 assigns these treatments different
    statistical groups.
  snapshot_sha256: e42bdce0fdf775cabe8a5269a60460284f12f18b210a4bd866ab96a691a91772
  accessed_at: '2026-12-17T15:23:49.839493Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-004-5294-x
  locator: Results and Figure 10, root- and shoot-derived nitrogen by aggregate layer
    over time
  summary: In July 1999 about 1.6% of exterior-layer nitrogen in the large aggregates
    was derived from labeled rye roots. This proportion was about three times that
    of the interiors. The denominator is nitrogen in the sampled layer. One month
    later the authors described similar percentages of root-derived and shoot-derived
    nitrogen in outer and inner regions of the large aggregates. Their interpretation
    of the changing gradient allows both internal redistribution and uptake by maize.
  snapshot_sha256: e42bdce0fdf775cabe8a5269a60460284f12f18b210a4bd866ab96a691a91772
  accessed_at: '2026-12-17T15:23:49.839493Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kalamazoo-agricultural-loam-rye-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kalamazoo-agricultural-loam-rye-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kalamazoo-agricultural-loam-rye-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rye residues and the distribution of nitrogen within agricultural loam aggregates
  outcome: supported
  summary: Kavdır and Smucker used four replicates of each of four rye residue treatments
    in a randomized block field experiment on Kalamazoo loam. Open-ended cylinders
    in the cultivated surface horizon received the assigned residue treatments. Maize
    followed the rye. On 7 July 1999 the whole 6.3–9.5 mm aggregates from the upper
    5 cm contained 1.30 g total nitrogen per kg with roots and shoots, compared with
    0.80 g/kg in controls. The two treatments have different grouping letters in Table
    1. The same whole aggregates had total carbon concentrations of 18.80 g/kg with
    rye roots and shoots and 12.20 g/kg in controls. Table 1 assigns these treatments
    different statistical groups. In July 1999 about 1.6% of exterior-layer nitrogen
    in the large aggregates was derived from labeled rye roots. This proportion was
    about three times that of the interiors. The denominator is nitrogen in the sampled
    layer.
  target_ids:
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kalamazoo-agricultural-loam-rye-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field isotope experiment measured carbon, nitrogen and the location of
    rye-derived nitrogen in loam aggregates
  description: Kavdır and Smucker used four replicates of each of four rye residue
    treatments in a randomized block field experiment on Kalamazoo loam. Open-ended
    cylinders in the cultivated surface horizon received the assigned residue treatments.
    Maize followed the rye. On 7 July 1999 the whole 6.3–9.5 mm aggregates from the
    upper 5 cm contained 1.30 g total nitrogen per kg with roots and shoots, compared
    with 0.80 g/kg in controls. The two treatments have different grouping letters
    in Table 1. The same whole aggregates had total carbon concentrations of 18.80
    g/kg with rye roots and shoots and 12.20 g/kg in controls. Table 1 assigns these
    treatments different statistical groups. In July 1999 about 1.6% of exterior-layer
    nitrogen in the large aggregates was derived from labeled rye roots. This proportion
    was about three times that of the interiors. The denominator is nitrogen in the
    sampled layer.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.842c30e44d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured rye-residue effects and the within-aggregate isotope
    comparison in Kalamazoo agricultural loam.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the 7 July 1999 whole-aggregate values and row groups in Table 1.
  - Verify the nitrogen-isotope denominator and time dependence in Figure 10 and preserve
    the prior studies.
  target_ids:
  - habitatmech:GOLD.842c30e44d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative study graph
limitations:
- The carbon and nitrogen comparisons concern concentrations per unit aggregate mass
  in the sampled surface layer. They do not measure field-wide stocks or permanent
  sequestration.
- The isotope endpoint is the share of nitrogen derived from rye in a specified layer.
  The changing distribution does not independently quantify diffusion or maize uptake.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T190542Z-reckenholz-loam-surface-infiltration
  relationship: The earlier assessment documents a distinct wheel-compaction comparison
    on agricultural loam.
```
