# Partial throughfall exclusion and microbial community composition in Panamanian forest bulk soils

- Review: 20261217T141322Z-panama-forest-bulk-soil-throughfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:11:38.037628Z
- Finished UTC: 2026-12-17T14:13:22.816452Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 12–18 months of partial throughfall exclusion, bacterial and archaeal communities in three nutrient-poor forest soils diverged from paired controls. The nutrient-rich Buena Vista forest showed no comparable separation. Bulk soil water content at collection and total topsoil microbial lipid biomass showed no detectable treatment effect.

## Scope And Provenance

The PARCHED field experiment at Sherman Crane, Gigante and two Buena Vista Peninsula forests in Panama.

Selection: The authors explicitly identify the microbial samples as forest bulk soil in section 2.4.1. The independent GOLD forest bulk soil path counts 33 organisms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 66448b255035eecd788836cf6b0c3d6167da9fae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcf29a5536 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml | generated | forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |

## Scientific And Domain Assessments

### Bulk-soil response to throughfall exclusion in four lowland forests

evidence: supported. Targets: habitatmech:GOLD.bcf29a5536.

Each of four Panamanian forests had four blocks, each pairing an exclusion plot with a control. Shelters diverted about half the throughfall. Six cores per depth and plot were pooled into two composite bulk-soil samples. At the early sampling the authors found no treatment–control difference in community composition within sites. At the late sampling, prokaryotic communities in sheltered plots diverged from paired controls at the three nutrient-poor forests. Buena Vista P12 showed the clearest separation. At the late sampling, the nutrient-rich Buena Vista P13 forest showed no comparable separation of its prokaryotic community from paired controls. P12 and P13 received similar mean annual precipitation. Bulk-soil volumetric water content did not differ significantly between sheltered and control plots when sampled after prolonged exclusion. This result applies to the sampling occasion. In the upper 10 cm after prolonged exclusion, the authors detected no significant treatment effect on total microbial biomass estimated from phospholipid fatty acids and normalized to soil organic carbon. Following prolonged exclusion, Gram-positive and Gram-negative lipid biomass estimates in the upper 10 cm trended higher at Sherman Crane and Gigante and lower at both Buena Vista sites relative to their controls. The study describes these as site-specific trends.

## Findings

### F1: Paired throughfall-exclusion plots distinguish site-specific soil community responses

minor / open / confirmed; issue key: panama-forest-bulk-soil-throughfall.

Each of four Panamanian forests had four blocks, each pairing an exclusion plot with a control. Shelters diverted about half the throughfall. Six cores per depth and plot were pooled into two composite bulk-soil samples. At the early sampling the authors found no treatment–control difference in community composition within sites. At the late sampling, prokaryotic communities in sheltered plots diverged from paired controls at the three nutrient-poor forests. Buena Vista P12 showed the clearest separation. At the late sampling, the nutrient-rich Buena Vista P13 forest showed no comparable separation of its prokaryotic community from paired controls. P12 and P13 received similar mean annual precipitation. Bulk-soil volumetric water content did not differ significantly between sheltered and control plots when sampled after prolonged exclusion. This result applies to the sampling occasion. In the upper 10 cm after prolonged exclusion, the authors detected no significant treatment effect on total microbial biomass estimated from phospholipid fatty acids and normalized to soil organic carbon. Following prolonged exclusion, Gram-positive and Gram-negative lipid biomass estimates in the upper 10 cm trended higher at Sherman Crane and Gigante and lower at both Buena Vista sites relative to their controls. The study describes these as site-specific trends.

## Recommended Actions And Acceptance Checks

### ACT1

Add the four-site Panamanian throughfall exclusion study to forest bulk soil.

- Verify plot replication, sampling times, depths and habitat identity.
- Distinguish site-dependent community shifts, descriptive bacterial lipid trends and undetectable overall effects.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml; Native identity and source attestation | supports | The authors explicitly identify the microbial samples as forest bulk soil in section 2.4.1. The independent GOLD forest bulk soil path counts 33 organisms. |
| E2 | https://doi.org/10.1016/j.soilbio.2022.108924; Sections 2.2 and 2.4.1, plots and soil compartments | supports | Each of four Panamanian forests had four blocks, each pairing an exclusion plot with a control. Shelters diverted about half the throughfall. Six cores per depth and plot were pooled into two composite bulk-soil samples. |
| E3 | https://doi.org/10.1016/j.soilbio.2022.108924; Section 3.3 and Figure 3, bacterial and archaeal ordination | supports | At the early sampling the authors found no treatment–control difference in community composition within sites. At the late sampling, prokaryotic communities in sheltered plots diverged from paired controls at the three nutrient-poor forests. Buena Vista P12 showed the clearest separation. |
| E4 | https://doi.org/10.1016/j.soilbio.2022.108924; Section 3.3 and Figure 3b, nutrient-rich forest | supports | At the late sampling, the nutrient-rich Buena Vista P13 forest showed no comparable separation of its prokaryotic community from paired controls. P12 and P13 received similar mean annual precipitation. |
| E5 | https://doi.org/10.1016/j.soilbio.2022.108924; Section 3.1, volumetric water content and Table S1 reference | supports | Bulk-soil volumetric water content did not differ significantly between sheltered and control plots when sampled after prolonged exclusion. This result applies to the sampling occasion. |
| E6 | https://doi.org/10.1016/j.soilbio.2022.108924; Section 3.3 and Figure 2a, total microbial biomass | supports | In the upper 10 cm after prolonged exclusion, the authors detected no significant treatment effect on total microbial biomass estimated from phospholipid fatty acids and normalized to soil organic carbon. |
| E7 | https://doi.org/10.1016/j.soilbio.2022.108924; Section 3.3 and Figure 2d–e, bacterial lipid markers | supports | Following prolonged exclusion, Gram-positive and Gram-negative lipid biomass estimates in the upper 10 cm trended higher at Sherman Crane and Gigante and lower at both Buena Vista sites relative to their controls. The study describes these as site-specific trends. |

## Limits And Additional Notes

- The early and late collections occurred in different seasons. Gigante had 3 and 12 months of exclusion at those collections, compared with 9 and 18 months at the other three forests. The field design cannot isolate duration from season.
- Sites differ in fertility and rainfall history. Neither site attribute was manipulated. The two composites at each depth share a plot.
- Results and Discussion disagree about the direction of the Gigante fungal biomass contrast. That outcome is unresolved. Lipid biomass and sequencing-based community composition do not measure microbial activity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T141322Z-panama-forest-bulk-soil-throughfall
kind: record
repository: CultureBotAI/HabitatMech
title: Partial throughfall exclusion and microbial community composition in Panamanian
  forest bulk soils
started_at: '2026-12-17T14:11:38.037628Z'
finished_at: '2026-12-17T14:13:22.816452Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published study and checked the sampled compartment,
    pairing, dates, biomass measurements and ordination against the site-specific
    conclusions. Checked the original deposit metadata and the disagreement about
    Gigante fungal biomass within the paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 12–18 months of partial throughfall exclusion, bacterial and archaeal
  communities in three nutrient-poor forest soils diverged from paired controls. The
  nutrient-rich Buena Vista forest showed no comparable separation. Bulk soil water
  content at collection and total topsoil microbial lipid biomass showed no detectable
  treatment effect.
source:
  git_revision: 66448b255035eecd788836cf6b0c3d6167da9fae
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
    sha256: 901bfd09ddac3d93f639ad2a243799e3c893ad9e48e4752b3af428e8a5f64288
    role: target
  - path: reviews/structured/20261216T134212Z-breuil-chenue-forest-bulk-soil/review.yaml
    sha256: fe64e5244b0310811d0badfb0c76a3cfefb7131b5d19a7a81b58bc63e6077b6c
    role: context
targets:
- target_id: habitatmech:GOLD.bcf29a5536
  label: forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
scope:
  description: The PARCHED field experiment at Sherman Crane, Gigante and two Buena
    Vista Peninsula forests in Panama.
  selection: The authors explicitly identify the microbial samples as forest bulk
    soil in section 2.4.1. The independent GOLD forest bulk soil path counts 33 organisms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcf29a5536
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  locator: Native identity and source attestation
  summary: The authors explicitly identify the microbial samples as forest bulk soil
    in section 2.4.1. The independent GOLD forest bulk soil path counts 33 organisms.
  snapshot_sha256: 901bfd09ddac3d93f639ad2a243799e3c893ad9e48e4752b3af428e8a5f64288
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Sections 2.2 and 2.4.1, plots and soil compartments
  summary: Each of four Panamanian forests had four blocks, each pairing an exclusion
    plot with a control. Shelters diverted about half the throughfall. Six cores per
    depth and plot were pooled into two composite bulk-soil samples.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Section 3.3 and Figure 3, bacterial and archaeal ordination
  summary: At the early sampling the authors found no treatment–control difference
    in community composition within sites. At the late sampling, prokaryotic communities
    in sheltered plots diverged from paired controls at the three nutrient-poor forests.
    Buena Vista P12 showed the clearest separation.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Section 3.3 and Figure 3b, nutrient-rich forest
  summary: At the late sampling, the nutrient-rich Buena Vista P13 forest showed no
    comparable separation of its prokaryotic community from paired controls. P12 and
    P13 received similar mean annual precipitation.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Section 3.1, volumetric water content and Table S1 reference
  summary: Bulk-soil volumetric water content did not differ significantly between
    sheltered and control plots when sampled after prolonged exclusion. This result
    applies to the sampling occasion.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Section 3.3 and Figure 2a, total microbial biomass
  summary: In the upper 10 cm after prolonged exclusion, the authors detected no significant
    treatment effect on total microbial biomass estimated from phospholipid fatty
    acids and normalized to soil organic carbon.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108924
  locator: Section 3.3 and Figure 2d–e, bacterial lipid markers
  summary: Following prolonged exclusion, Gram-positive and Gram-negative lipid biomass
    estimates in the upper 10 cm trended higher at Sherman Crane and Gigante and lower
    at both Buena Vista sites relative to their controls. The study describes these
    as site-specific trends.
  snapshot_sha256: aa727ababe38d5961fbdbab7e65f27e37eefa7024d61888930c43a131c44852d
  accessed_at: '2026-12-17T14:13:22.816452Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/panama-forest-bulk-soil-throughfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/panama-forest-bulk-soil-throughfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/panama-forest-bulk-soil-throughfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bulk-soil response to throughfall exclusion in four lowland forests
  outcome: supported
  summary: Each of four Panamanian forests had four blocks, each pairing an exclusion
    plot with a control. Shelters diverted about half the throughfall. Six cores per
    depth and plot were pooled into two composite bulk-soil samples. At the early
    sampling the authors found no treatment–control difference in community composition
    within sites. At the late sampling, prokaryotic communities in sheltered plots
    diverged from paired controls at the three nutrient-poor forests. Buena Vista
    P12 showed the clearest separation. At the late sampling, the nutrient-rich Buena
    Vista P13 forest showed no comparable separation of its prokaryotic community
    from paired controls. P12 and P13 received similar mean annual precipitation.
    Bulk-soil volumetric water content did not differ significantly between sheltered
    and control plots when sampled after prolonged exclusion. This result applies
    to the sampling occasion. In the upper 10 cm after prolonged exclusion, the authors
    detected no significant treatment effect on total microbial biomass estimated
    from phospholipid fatty acids and normalized to soil organic carbon. Following
    prolonged exclusion, Gram-positive and Gram-negative lipid biomass estimates in
    the upper 10 cm trended higher at Sherman Crane and Gigante and lower at both
    Buena Vista sites relative to their controls. The study describes these as site-specific
    trends.
  target_ids:
  - habitatmech:GOLD.bcf29a5536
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
  issue_key: panama-forest-bulk-soil-throughfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paired throughfall-exclusion plots distinguish site-specific soil community
    responses
  description: Each of four Panamanian forests had four blocks, each pairing an exclusion
    plot with a control. Shelters diverted about half the throughfall. Six cores per
    depth and plot were pooled into two composite bulk-soil samples. At the early
    sampling the authors found no treatment–control difference in community composition
    within sites. At the late sampling, prokaryotic communities in sheltered plots
    diverged from paired controls at the three nutrient-poor forests. Buena Vista
    P12 showed the clearest separation. At the late sampling, the nutrient-rich Buena
    Vista P13 forest showed no comparable separation of its prokaryotic community
    from paired controls. P12 and P13 received similar mean annual precipitation.
    Bulk-soil volumetric water content did not differ significantly between sheltered
    and control plots when sampled after prolonged exclusion. This result applies
    to the sampling occasion. In the upper 10 cm after prolonged exclusion, the authors
    detected no significant treatment effect on total microbial biomass estimated
    from phospholipid fatty acids and normalized to soil organic carbon. Following
    prolonged exclusion, Gram-positive and Gram-negative lipid biomass estimates in
    the upper 10 cm trended higher at Sherman Crane and Gigante and lower at both
    Buena Vista sites relative to their controls. The study describes these as site-specific
    trends.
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
  - habitatmech:GOLD.bcf29a5536
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the four-site Panamanian throughfall exclusion study to forest
    bulk soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify plot replication, sampling times, depths and habitat identity.
  - Distinguish site-dependent community shifts, descriptive bacterial lipid trends
    and undetectable overall effects.
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
limitations:
- The early and late collections occurred in different seasons. Gigante had 3 and
  12 months of exclusion at those collections, compared with 9 and 18 months at the
  other three forests. The field design cannot isolate duration from season.
- Sites differ in fertility and rainfall history. Neither site attribute was manipulated.
  The two composites at each depth share a plot.
- Results and Discussion disagree about the direction of the Gigante fungal biomass
  contrast. That outcome is unresolved. Lipid biomass and sequencing-based community
  composition do not measure microbial activity.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T134212Z-breuil-chenue-forest-bulk-soil
  relationship: The Breuil-Chenue study concerns root-free soil in French Douglas-fir
    stands. The Panama experiment provides a separate comparison of partial throughfall
    exclusion in lowland forests.
```
