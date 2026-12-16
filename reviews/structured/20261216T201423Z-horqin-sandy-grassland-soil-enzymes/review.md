# Nitrogen addition and potential enzyme activity in Horqin sandy grassland soil

- Review: 20261216T201423Z-horqin-sandy-grassland-soil-enzymes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T20:11:59.419051Z
- Finished UTC: 2026-12-16T20:14:23.129609Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Table 2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively. The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD, P &lt; 0.05). Relative to the concurrent control the two intermediate additions increased activity, while the highest addition decreased it. Table 2, August sandy grassland. At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14, 1.21 ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter groups are a, a, b and b (LSD, P &lt; 0.05). Only the two higher additions increased activity relative to the control.

## Scope And Provenance

Evaluate the grassland soil and the field-to-laboratory contrasts at Naiman.

Selection: The GOLD node denotes grassland soil with sandy texture. The field study describes the sandy substrate beneath Horqin grassland and samples a vegetated sandy grassland near Naiman. It classifies the sampled soil as chestnut soil under the Chinese classification. Particle-size fractions were not assayed in Table 1. The site is an independent example of this material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2fa10ff025f9b370ae4e206d4e67d556970e85db.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.71d0a34937 | data/habitats/terrestrial/sandy_grassland_soil.yaml | generated | sandy grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |

## Scientific And Domain Assessments

### Field nitrogen additions and hydrolytic activities in whole sandy grassland soil

evidence: supported. Targets: habitatmech:GOLD.71d0a34937.

The team established 24 one-square-metre plots across the sandy grassland and a separate semi-fixed sandy site. In mid-May 2019, plots received one ammonium-nitrate application at the nominal annual rates 0, 5, 10 or 15 g N m⁻² yr⁻¹. On 15 August, five randomly located 0–20 cm soil cores were pooled for each plot. The May background samples are separate. Field Methods describe block spacing and do not explicitly enumerate enzyme-assay plots per arm or the treatment allocation procedure. Table 2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively. The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD, P &lt; 0.05). Relative to the concurrent control the two intermediate additions increased activity, while the highest addition decreased it. Table 2, August sandy grassland. At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14, 1.21 ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter groups are a, a, b and b (LSD, P &lt; 0.05). Only the two higher additions increased activity relative to the control.

## Findings

### F1: Field nitrogen effects on soil hydrolytic activity in sandy grassland remain uncovered

minor / open / confirmed; issue key: horqin-sandy-grassland-soil-enzymes.

The prior graphs address a pH-adjusted gas assay and the effect of planted species richness on soil carbon. Horqin provides a distinct controlled field comparison of carbon- and nitrogen-acquiring activities in sandy grassland soil.

## Recommended Actions And Acceptance Checks

### ACT1

Add the grassland treatment and both measured enzyme-activity responses with their specific dose dependence.

- Retain both prior studies and the frozen source rows.
- Match the sandy grassland columns of Table 2 for control and all three additions. Distinguish plot composites from assay measurements and the control from the May background.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sandy_grassland_soil.yaml; GOLD node 4223; Sand &gt; Grasslands | supports | The GOLD node denotes grassland soil with sandy texture. The field study describes the sandy substrate beneath Horqin grassland and samples a vegetated sandy grassland near Naiman. It classifies the sampled soil as chestnut soil under the Chinese classification. Particle-size fractions were not assayed in Table 1. The site is an independent example of this material. |
| E2 | https://doi.org/10.1371/journal.pone.0242643; Methods, Study site and experimental design; Soil sampling | supports | The team established 24 one-square-metre plots across the sandy grassland and a separate semi-fixed sandy site. In mid-May 2019, plots received one ammonium-nitrate application at the nominal annual rates 0, 5, 10 or 15 g N m⁻² yr⁻¹. On 15 August, five randomly located 0–20 cm soil cores were pooled for each plot. The May background samples are separate. Field Methods describe block spacing and do not explicitly enumerate enzyme-assay plots per arm or the treatment allocation procedure. |
| E3 | https://doi.org/10.1371/journal.pone.0242643; Table 2, sandy grassland columns and lowercase within-site letters | supports | Table 2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively. The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD, P &lt; 0.05). Relative to the concurrent control the two intermediate additions increased activity, while the highest addition decreased it. Table 2, August sandy grassland. At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14, 1.21 ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter groups are a, a, b and b (LSD, P &lt; 0.05). Only the two higher additions increased activity relative to the control. |
| E4 | https://doi.org/10.1371/journal.pone.0242643; Table 1 and Table 2 footnotes, Results and Conclusions | supports | These endpoints are potential enzyme activities determined colorimetrically in recovered soil. They do not quantify in-place litter decomposition, nitrogen mineralization, enzyme secretion by an organism or gas flux. Table 2 prints means and ± values without defining the error statistic. Table 1 explicitly assigns SD to its separate pre-treatment measurements. The article’s general conclusion of increased glucosidase activity omits the reversal at the highest grassland addition. The second site had different vegetation and different responses. |

## Limits And Additional Notes

- These endpoints are potential enzyme activities determined colorimetrically in recovered soil. They do not quantify in-place litter decomposition, nitrogen mineralization, enzyme secretion by an organism or gas flux. Table 2 prints means and ± values without defining the error statistic. Table 1 explicitly assigns SD to its separate pre-treatment measurements. The article’s general conclusion of increased glucosidase activity omits the reversal at the highest grassland addition. The second site had different vegetation and different responses.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T201423Z-horqin-sandy-grassland-soil-enzymes
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen addition and potential enzyme activity in Horqin sandy grassland soil
started_at: '2026-12-16T20:11:59.419051Z'
finished_at: '2026-12-16T20:14:23.129609Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the published field design, its table image
    and the publisher XML. An independent reader reproduced all eight August means
    and their groups, the division of samples between sites, the within-plot compositing,
    and the unspecified Table 2 dispersion convention.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Table 2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase
  activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively.
  The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD,
  P < 0.05). Relative to the concurrent control the two intermediate additions increased
  activity, while the highest addition decreased it. Table 2, August sandy grassland.
  At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14, 1.21
  ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter groups
  are a, a, b and b (LSD, P < 0.05). Only the two higher additions increased activity
  relative to the control.
source:
  git_revision: 2fa10ff025f9b370ae4e206d4e67d556970e85db
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sandy_grassland_soil.yaml
    sha256: 1b4791b5205fd4b2f3a7c66e5b905273cb58196684953813968aa426e6cf8fcd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T190632Z-cedar-creek-sandy-grassland/review.yaml
    sha256: 107d18cd0e803b1cb5f4a3e52c1c3f48de6a2a7402ed3bb5b1e21ae1d5d77f05
    role: context
targets:
- target_id: habitatmech:GOLD.71d0a34937
  label: sandy grassland soil
  path: data/habitats/terrestrial/sandy_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Evaluate the grassland soil and the field-to-laboratory contrasts at
    Naiman.
  selection: The GOLD node denotes grassland soil with sandy texture. The field study
    describes the sandy substrate beneath Horqin grassland and samples a vegetated
    sandy grassland near Naiman. It classifies the sampled soil as chestnut soil under
    the Chinese classification. Particle-size fractions were not assayed in Table
    1. The site is an independent example of this material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.71d0a34937
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sandy_grassland_soil.yaml
  locator: GOLD node 4223; Sand > Grasslands
  summary: The GOLD node denotes grassland soil with sandy texture. The field study
    describes the sandy substrate beneath Horqin grassland and samples a vegetated
    sandy grassland near Naiman. It classifies the sampled soil as chestnut soil under
    the Chinese classification. Particle-size fractions were not assayed in Table
    1. The site is an independent example of this material.
  snapshot_sha256: 1b4791b5205fd4b2f3a7c66e5b905273cb58196684953813968aa426e6cf8fcd
  accessed_at: '2026-12-16T20:14:23.129609Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0242643
  locator: Methods, Study site and experimental design; Soil sampling
  summary: The team established 24 one-square-metre plots across the sandy grassland
    and a separate semi-fixed sandy site. In mid-May 2019, plots received one ammonium-nitrate
    application at the nominal annual rates 0, 5, 10 or 15 g N m⁻² yr⁻¹. On 15 August,
    five randomly located 0–20 cm soil cores were pooled for each plot. The May background
    samples are separate. Field Methods describe block spacing and do not explicitly
    enumerate enzyme-assay plots per arm or the treatment allocation procedure.
  snapshot_sha256: ce63bdf51b7ee0ea7b5b880d21afabd166fba3cd87f28632701f4c61cf5b7abb
  accessed_at: '2026-12-16T20:14:23.129609Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0242643
  locator: Table 2, sandy grassland columns and lowercase within-site letters
  summary: Table 2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase
    activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively.
    The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD,
    P < 0.05). Relative to the concurrent control the two intermediate additions increased
    activity, while the highest addition decreased it. Table 2, August sandy grassland.
    At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14,
    1.21 ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter
    groups are a, a, b and b (LSD, P < 0.05). Only the two higher additions increased
    activity relative to the control.
  snapshot_sha256: d39a1731de4d33da701e96d72edcda644bec187524383cd6d0ae97a3e370d1bc
  accessed_at: '2026-12-16T20:14:23.129609Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0242643
  locator: Table 1 and Table 2 footnotes, Results and Conclusions
  summary: These endpoints are potential enzyme activities determined colorimetrically
    in recovered soil. They do not quantify in-place litter decomposition, nitrogen
    mineralization, enzyme secretion by an organism or gas flux. Table 2 prints means
    and ± values without defining the error statistic. Table 1 explicitly assigns
    SD to its separate pre-treatment measurements. The article’s general conclusion
    of increased glucosidase activity omits the reversal at the highest grassland
    addition. The second site had different vegetation and different responses.
  snapshot_sha256: 851ed95f5b8e9d867beb02434f76760ff918dc4fbdacbb723e0fbad480eae5fc
  accessed_at: '2026-12-16T20:14:23.129609Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sandy_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/horqin-sandy-grassland-soil-enzymes/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/horqin-sandy-grassland-soil-enzymes/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/horqin-sandy-grassland-soil-enzymes/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field nitrogen additions and hydrolytic activities in whole sandy grassland
    soil
  outcome: supported
  summary: The team established 24 one-square-metre plots across the sandy grassland
    and a separate semi-fixed sandy site. In mid-May 2019, plots received one ammonium-nitrate
    application at the nominal annual rates 0, 5, 10 or 15 g N m⁻² yr⁻¹. On 15 August,
    five randomly located 0–20 cm soil cores were pooled for each plot. The May background
    samples are separate. Field Methods describe block spacing and do not explicitly
    enumerate enzyme-assay plots per arm or the treatment allocation procedure. Table
    2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase
    activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively.
    The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD,
    P < 0.05). Relative to the concurrent control the two intermediate additions increased
    activity, while the highest addition decreased it. Table 2, August sandy grassland.
    At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14,
    1.21 ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter
    groups are a, a, b and b (LSD, P < 0.05). Only the two higher additions increased
    activity relative to the control.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: horqin-sandy-grassland-soil-enzymes
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field nitrogen effects on soil hydrolytic activity in sandy grassland remain
    uncovered
  description: The prior graphs address a pH-adjusted gas assay and the effect of
    planted species richness on soil carbon. Horqin provides a distinct controlled
    field comparison of carbon- and nitrogen-acquiring activities in sandy grassland
    soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the grassland treatment and both measured enzyme-activity responses
    with their specific dose dependence.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both prior studies and the frozen source rows.
  - Match the sandy grassland columns of Table 2 for control and all three additions.
    Distinguish plot composites from assay measurements and the control from the May
    background.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- These endpoints are potential enzyme activities determined colorimetrically in recovered
  soil. They do not quantify in-place litter decomposition, nitrogen mineralization,
  enzyme secretion by an organism or gas flux. Table 2 prints means and ± values without
  defining the error statistic. Table 1 explicitly assigns SD to its separate pre-treatment
  measurements. The article’s general conclusion of increased glucosidase activity
  omits the reversal at the highest grassland addition. The second site had different
  vegetation and different responses.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T190632Z-cedar-creek-sandy-grassland
  relationship: Adds the Horqin soil nitrogen experiment to the prior sandy grassland
    soil study.
```
