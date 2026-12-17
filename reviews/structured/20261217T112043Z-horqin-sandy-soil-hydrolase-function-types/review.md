# Classify the two catalytic activities assayed in Horqin grassland soil

- Review: 20261217T112043Z-horqin-sandy-soil-hydrolase-function-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:18:23.248013Z
- Finished UTC: 2026-12-17T11:20:43.895614Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase activities in soil collected from nitrogen-treated plots. These two assay endpoints represent molecular functions. The dose comparisons and their reported reversals stay attached to the corresponding edges.

## Scope And Provenance

Evaluate the grassland soil and the field-to-laboratory contrasts at Naiman.

Selection: The GOLD node denotes grassland soil with sandy texture. The field study describes the sandy substrate beneath Horqin grassland and samples a vegetated sandy grassland near Naiman. It classifies the sampled soil as chestnut soil under the Chinese classification. Particle-size fractions were not assayed in Table 1. The site is an independent example of this material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b7b74a60444417b20d64181ba1889559bf492bb3.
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

### Classify the two catalytic activities assayed in Horqin grassland soil

evidence: supported. Targets: habitatmech:GOLD.71d0a34937.

The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase activities in soil collected from nitrogen-treated plots. These two assay endpoints represent molecular functions. The dose comparisons and their reported reversals stay attached to the corresponding edges.

## Findings

### F1: Classify the two catalytic activities assayed in Horqin grassland soil

minor / open / confirmed; issue key: horqin-sandy-soil-hydrolase-function-types.

The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase activities in soil collected from nitrogen-treated plots. These two assay endpoints represent molecular functions. The dose comparisons and their reported reversals stay attached to the corresponding edges.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the two catalytic activities assayed in Horqin grassland soil.

- Check the endpoint classifications against the original study and the native schema.
- Compare every citation and numerical observation with the prior native graph.
- Preserve the existing graph IDs, all adjacent graphs and every previous curation event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sandy_grassland_soil.yaml; Most recent study, measured endpoints | supports | The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase activities in soil collected from nitrogen-treated plots. These two assay endpoints represent molecular functions. The dose comparisons and their reported reversals stay attached to the corresponding edges. |
| E2 | https://doi.org/10.1371/journal.pone.0242643; Methods, Study site and experimental design; Soil sampling | supports | The team established 24 one-square-metre plots across the sandy grassland and a separate semi-fixed sandy site. In mid-May 2019, plots received one ammonium-nitrate application at the nominal annual rates 0, 5, 10 or 15 g N m⁻² yr⁻¹. On 15 August, five randomly located 0–20 cm soil cores were pooled for each plot. The May background samples are separate. Field Methods describe block spacing and do not explicitly enumerate enzyme-assay plots per arm or the treatment allocation procedure. |
| E3 | https://doi.org/10.1371/journal.pone.0242643; Table 2, sandy grassland columns and lowercase within-site letters | supports | Table 2, August sandy grassland. At 0, 5, 10 and 15 g N m⁻² yr⁻¹, β-1,4-glucosidase activity was 11.98 ± 0.36, 14.26 ± 0.60, 19.49 ± 0.60 and 6.99 ± 0.43 U g⁻¹, respectively. The within-site letter groups are c, d, e and b (one-way ANOVA followed by LSD, P &lt; 0.05). Relative to the concurrent control the two intermediate additions increased activity, while the highest addition decreased it. Table 2, August sandy grassland. At the same four rates, N-acetyl-β-D-glucosaminidase activity was 1.48 ± 0.14, 1.21 ± 0.22, 2.64 ± 0.16 and 2.79 ± 0.27 U g⁻¹. The respective within-site letter groups are a, a, b and b (LSD, P &lt; 0.05). Only the two higher additions increased activity relative to the control. |
| E4 | https://doi.org/10.1371/journal.pone.0242643; Table 1 and Table 2 footnotes, Results and Conclusions | supports | These endpoints are potential enzyme activities determined colorimetrically in recovered soil. They do not quantify in-place litter decomposition, nitrogen mineralization, enzyme secretion by an organism or gas flux. Table 2 prints means and ± values without defining the error statistic. Table 1 explicitly assigns SD to its separate pre-treatment measurements. The article’s general conclusion of increased glucosidase activity omits the reversal at the highest grassland addition. The second site had different vegetation and different responses. |

## Limits And Additional Notes

- These endpoints are potential enzyme activities determined colorimetrically in recovered soil. They do not quantify in-place litter decomposition, nitrogen mineralization, enzyme secretion by an organism or gas flux. Table 2 prints means and ± values without defining the error statistic. Table 1 explicitly assigns SD to its separate pre-treatment measurements. The article’s general conclusion of increased glucosidase activity omits the reversal at the highest grassland addition. The second site had different vegetation and different responses.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T112043Z-horqin-sandy-soil-hydrolase-function-types
kind: record
repository: CultureBotAI/HabitatMech
title: Classify the two catalytic activities assayed in Horqin grassland soil
started_at: '2026-12-17T11:18:23.248013Z'
finished_at: '2026-12-17T11:20:43.895614Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the reported measurements, their field design and
    the definitions of the native graph node types.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase
  activities in soil collected from nitrogen-treated plots. These two assay endpoints
  represent molecular functions. The dose comparisons and their reported reversals
  stay attached to the corresponding edges.
source:
  git_revision: b7b74a60444417b20d64181ba1889559bf492bb3
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sandy_grassland_soil.yaml
    sha256: 67f985f1c36d4de08a32f8dec1dca6c1a591734a1752c2cddad3ea4f641d7330
    role: target
  - path: reviews/structured/20261216T201423Z-horqin-sandy-grassland-soil-enzymes/review.yaml
    sha256: ab72df9c42d103314d9aca0a48dd5a83bd97201da4ef25fa25a6cf4638760d84
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  locator: Most recent study, measured endpoints
  summary: The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase
    activities in soil collected from nitrogen-treated plots. These two assay endpoints
    represent molecular functions. The dose comparisons and their reported reversals
    stay attached to the corresponding edges.
  snapshot_sha256: 67f985f1c36d4de08a32f8dec1dca6c1a591734a1752c2cddad3ea4f641d7330
  accessed_at: '2026-12-17T11:20:43.895614Z'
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
  accessed_at: '2026-12-17T11:20:43.895614Z'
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
  accessed_at: '2026-12-17T11:20:43.895614Z'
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
  accessed_at: '2026-12-17T11:20:43.895614Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/horqin-sandy-soil-hydrolase-function-types/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/horqin-sandy-soil-hydrolase-function-types/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/horqin-sandy-soil-hydrolase-function-types/projected.tsv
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
  topic: Classify the two catalytic activities assayed in Horqin grassland soil
  outcome: supported
  summary: The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase
    activities in soil collected from nitrogen-treated plots. These two assay endpoints
    represent molecular functions. The dose comparisons and their reported reversals
    stay attached to the corresponding edges.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: horqin-sandy-soil-hydrolase-function-types
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Classify the two catalytic activities assayed in Horqin grassland soil
  description: The study measured potential β-1,4-glucosidase and N-acetyl-β-D-glucosaminidase
    activities in soil collected from nitrogen-treated plots. These two assay endpoints
    represent molecular functions. The dose comparisons and their reported reversals
    stay attached to the corresponding edges.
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
  description: Classify the two catalytic activities assayed in Horqin grassland soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the endpoint classifications against the original study and the native schema.
  - Compare every citation and numerical observation with the prior native graph.
  - Preserve the existing graph IDs, all adjacent graphs and every previous curation
    event.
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
  review_id: 20261216T201423Z-horqin-sandy-grassland-soil-enzymes
  relationship: follows_up
```
