# Review the Cumberland–Taskinas reciprocal transplant of intertidal zone soil

- Review: 20261217T174705Z-cumberland-taskinas-intertidal-soil-transplants
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:42:46.072869Z
- Finished UTC: 2026-12-17T17:47:05.091310Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cumberland soil transferred to the brackish Taskinas marsh produced less methane in the subsequent laboratory assay than soil returned home. Both soil origin and recipient marsh were associated with changes in bacterial community composition.

## Scope And Provenance

Assess changes in intact marsh soil after field transplantation and the recovered-material assay endpoints.

Selection: Morrissey and Franklin collected 0–10 cm soil cores from vegetated tidal marsh surfaces at Cumberland (freshwater) and Taskinas Creek (brackish), Virginia. The plots were in stands of emergent marsh plants. The native owner describes soil between high and low tide. The investigators documented the tidal setting but did not report elevations for individual cores.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cf7296676163f72c96dad1ef9cfdb74f873ca8a2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.38f7a3c934 | data/habitats/terrestrial/intertidal_zone__37facab6.yaml | generated | intertidal zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.38f7a3c934 | The native validation passed. |

## Scientific And Domain Assessments

### Tidal marsh soil gas production and bacterial composition after a reciprocal transplant

evidence: supported. Targets: habitatmech:GOLD.38f7a3c934.

Morrissey and Franklin collected 0–10 cm soil cores from vegetated tidal marsh surfaces at Cumberland (freshwater) and Taskinas Creek (brackish), Virginia. The plots were in stands of emergent marsh plants. The native owner describes soil between high and low tide. The investigators documented the tidal setting but did not report elevations for individual cores. Ten cores came from randomly sampled positions in one 10 × 10 m plot per marsh. The researchers returned five cores from each origin to its own marsh and moved five to the other marsh. Positions within the recipient plots were random. The 20 chambers remained in the marsh soils for 40 days in June–August 2013. For Cumberland-origin soils at Cumberland and Taskinas, respectively, porewater salinity was 0.09 ± 0.01 and 4.09 ± 0.38 ppt. For Taskinas-origin soils at the same recipients, the means were 0.35 ± 0.11 and 4.70 ± 0.08 ppt. Values are mean ± SE from five cores per combination. Two-way ANOVA detected a recipient-site effect at α = 0.05. After field recovery, mean anaerobic CO₂ production in Cumberland-origin soil at Cumberland and Taskinas was 1,339 ± 84 and 1,071 ± 40 ng CO₂-C per g organic matter per hour. Taskinas-origin soils at the same recipients gave 2,512 ± 266 and 2,066 ± 144. The 48-hour laboratory assay used two technical determinations per core. Two-way ANOVA detected both origin and recipient effects at α = 0.05. In the same post-recovery assays, Cumberland-origin soil returned home or moved to Taskinas produced 3.42 ± 0.48 and 0.16 ± 0.01 ng CH₄-C per g organic matter per hour. Taskinas-origin soil at Cumberland and Taskinas produced 0.52 ± 0.10 and 0.37 ± 0.06. The origin-by-recipient interaction was significant in two-way ANOVA at α = 0.05. Values are means ± SE across five cores per group. Across the recovered soils, bacterial community composition (weighted UniFrac) differed by origin (F = 32.6), recipient (F = 4.9) and their interaction (F = 5.7), all P &lt; 0.01. Each transplant remained closer to its origin-site control. Total bacterial marker abundance had no detected treatment effect in the separate analysis of log₁₀ 16S rRNA gene copies per g organic matter. One plot in each marsh supplied the cores and the receiving locations. Cores replicate within-site transfers. Recipient marshes also differed in vegetation, porewater chemistry and other properties. The gas assay measures production potential after the transplant, and does not measure flux to the atmosphere. Headspace gas and estimated dissolved gas contributed to the calculated rates.

## Findings

### F1: Cumberland and Taskinas tidal marsh cores support a distinct intertidal soil comparison

minor / open / confirmed; issue key: cumberland-taskinas-intertidal-soil-transplants.

Cumberland soil transferred to the brackish Taskinas marsh produced less methane in the subsequent laboratory assay than soil returned home. Both soil origin and recipient marsh were associated with changes in bacterial community composition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field placements, post-transplant porewater salinity, gas-production assays and community outcome.

- Preserve both earlier studies, the native identity and source counts.
- Identify the two field plots and five cores per origin and recipient combination.
- Keep laboratory gas production rates distinct from field flux and attach each significance test to its actual factorial scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.38f7a3c934; Intertidal zone soil definition, frozen source and two earlier studies. | supports | Morrissey and Franklin collected 0–10 cm soil cores from vegetated tidal marsh surfaces at Cumberland (freshwater) and Taskinas Creek (brackish), Virginia. The plots were in stands of emergent marsh plants. The native owner describes soil between high and low tide. The investigators documented the tidal setting but did not report elevations for individual cores. |
| E2 | DOI:10.3389/fmicb.2015.01013; Methods, Experimental Design, intact marsh soil collection and exposure. | supports | Ten cores came from randomly sampled positions in one 10 × 10 m plot per marsh. The researchers returned five cores from each origin to its own marsh and moved five to the other marsh. Positions within the recipient plots were random. The 20 chambers remained in the marsh soils for 40 days in June–August 2013. |
| E3 | DOI:10.3389/fmicb.2015.01013; Table 1, including footnotes 1–4, Figure 2b and Results on community structure. | supports | For Cumberland-origin soils at Cumberland and Taskinas, respectively, porewater salinity was 0.09 ± 0.01 and 4.09 ± 0.38 ppt. For Taskinas-origin soils at the same recipients, the means were 0.35 ± 0.11 and 4.70 ± 0.08 ppt. Values are mean ± SE from five cores per combination. Two-way ANOVA detected a recipient-site effect at α = 0.05. After field recovery, mean anaerobic CO₂ production in Cumberland-origin soil at Cumberland and Taskinas was 1,339 ± 84 and 1,071 ± 40 ng CO₂-C per g organic matter per hour. Taskinas-origin soils at the same recipients gave 2,512 ± 266 and 2,066 ± 144. The 48-hour laboratory assay used two technical determinations per core. Two-way ANOVA detected both origin and recipient effects at α = 0.05. In the same post-recovery assays, Cumberland-origin soil returned home or moved to Taskinas produced 3.42 ± 0.48 and 0.16 ± 0.01 ng CH₄-C per g organic matter per hour. Taskinas-origin soil at Cumberland and Taskinas produced 0.52 ± 0.10 and 0.37 ± 0.06. The origin-by-recipient interaction was significant in two-way ANOVA at α = 0.05. Values are means ± SE across five cores per group. Across the recovered soils, bacterial community composition (weighted UniFrac) differed by origin (F = 32.6), recipient (F = 4.9) and their interaction (F = 5.7), all P &lt; 0.01. Each transplant remained closer to its origin-site control. Total bacterial marker abundance had no detected treatment effect in the separate analysis of log₁₀ 16S rRNA gene copies per g organic matter. One plot in each marsh supplied the cores and the receiving locations. Cores replicate within-site transfers. Recipient marshes also differed in vegetation, porewater chemistry and other properties. The gas assay measures production potential after the transplant, and does not measure flux to the atmosphere. Headspace gas and estimated dissolved gas contributed to the calculated rates. |
| E4 | 20261216T130738Z-phillips-creek-intertidal-soil-oxygen; Virginia oxygen and burrow study at other sites. | supports | The Sapelo Island tracer study measured the fate of glucose carbon. The Lower Phillips Creek and Machipongo studies measured oxygen beside burrows. The Cumberland–Taskinas study transferred intact cores between tidal wetlands and assayed their gas production and community structure. |

## Limits And Additional Notes

- One plot in each marsh supplied the cores and the receiving locations. Cores replicate within-site transfers. Recipient marshes also differed in vegetation, porewater chemistry and other properties. The gas assay measures production potential after the transplant, and does not measure flux to the atmosphere. Headspace gas and estimated dissolved gas contributed to the calculated rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T174705Z-cumberland-taskinas-intertidal-soil-transplants
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Cumberland–Taskinas reciprocal transplant of intertidal zone soil
started_at: '2026-12-17T17:42:46.072869Z'
finished_at: '2026-12-17T17:47:05.091310Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the published soil and sampling geometry, read the
    original numeric table, confirmed the mass basis and factorial effects, and verified
    the field-versus-laboratory boundary. A second reader independently recovered
    the gas values, test results and sample counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cumberland soil transferred to the brackish Taskinas marsh produced less
  methane in the subsequent laboratory assay than soil returned home. Both soil origin
  and recipient marsh were associated with changes in bacterial community composition.
source:
  git_revision: cf7296676163f72c96dad1ef9cfdb74f873ca8a2
  state: git_commit
  inputs:
  - path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    sha256: 50cc5cd801016009156e964c8ab608300875285ec4e1c4d4b157ffbd00133e93
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
    sha256: a88c6b5029ef779bf6fdcfb975b89a3a2d4cba717c4bae23b2fe33cdd952a372
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T130738Z-phillips-creek-intertidal-soil-oxygen/review.yaml
    sha256: f847b818d208108ca7bbf1bc3d6bbb5878e57f692c6a6445201a19939e7b0a88
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.38f7a3c934
  label: intertidal zone soil
  path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
scope:
  description: Assess changes in intact marsh soil after field transplantation and
    the recovered-material assay endpoints.
  selection: Morrissey and Franklin collected 0–10 cm soil cores from vegetated tidal
    marsh surfaces at Cumberland (freshwater) and Taskinas Creek (brackish), Virginia.
    The plots were in stands of emergent marsh plants. The native owner describes
    soil between high and low tide. The investigators documented the tidal setting
    but did not report elevations for individual cores.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.38f7a3c934
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.38f7a3c934
  locator: Intertidal zone soil definition, frozen source and two earlier studies.
  summary: Morrissey and Franklin collected 0–10 cm soil cores from vegetated tidal
    marsh surfaces at Cumberland (freshwater) and Taskinas Creek (brackish), Virginia.
    The plots were in stands of emergent marsh plants. The native owner describes
    soil between high and low tide. The investigators documented the tidal setting
    but did not report elevations for individual cores.
  snapshot_sha256: a88c6b5029ef779bf6fdcfb975b89a3a2d4cba717c4bae23b2fe33cdd952a372
  accessed_at: '2026-12-17T17:47:05.091310Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3389/fmicb.2015.01013
  locator: Methods, Experimental Design, intact marsh soil collection and exposure.
  summary: Ten cores came from randomly sampled positions in one 10 × 10 m plot per
    marsh. The researchers returned five cores from each origin to its own marsh and
    moved five to the other marsh. Positions within the recipient plots were random.
    The 20 chambers remained in the marsh soils for 40 days in June–August 2013.
  snapshot_sha256: 83cd703795d01ab757dcfd0c875ffa58e13ae8f94f9f359bb26431a26bc1f562
  accessed_at: '2026-12-17T17:47:05.091310Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3389/fmicb.2015.01013
  locator: Table 1, including footnotes 1–4, Figure 2b and Results on community structure.
  summary: For Cumberland-origin soils at Cumberland and Taskinas, respectively, porewater
    salinity was 0.09 ± 0.01 and 4.09 ± 0.38 ppt. For Taskinas-origin soils at the
    same recipients, the means were 0.35 ± 0.11 and 4.70 ± 0.08 ppt. Values are mean
    ± SE from five cores per combination. Two-way ANOVA detected a recipient-site
    effect at α = 0.05. After field recovery, mean anaerobic CO₂ production in Cumberland-origin
    soil at Cumberland and Taskinas was 1,339 ± 84 and 1,071 ± 40 ng CO₂-C per g organic
    matter per hour. Taskinas-origin soils at the same recipients gave 2,512 ± 266
    and 2,066 ± 144. The 48-hour laboratory assay used two technical determinations
    per core. Two-way ANOVA detected both origin and recipient effects at α = 0.05.
    In the same post-recovery assays, Cumberland-origin soil returned home or moved
    to Taskinas produced 3.42 ± 0.48 and 0.16 ± 0.01 ng CH₄-C per g organic matter
    per hour. Taskinas-origin soil at Cumberland and Taskinas produced 0.52 ± 0.10
    and 0.37 ± 0.06. The origin-by-recipient interaction was significant in two-way
    ANOVA at α = 0.05. Values are means ± SE across five cores per group. Across the
    recovered soils, bacterial community composition (weighted UniFrac) differed by
    origin (F = 32.6), recipient (F = 4.9) and their interaction (F = 5.7), all P
    < 0.01. Each transplant remained closer to its origin-site control. Total bacterial
    marker abundance had no detected treatment effect in the separate analysis of
    log₁₀ 16S rRNA gene copies per g organic matter. One plot in each marsh supplied
    the cores and the receiving locations. Cores replicate within-site transfers.
    Recipient marshes also differed in vegetation, porewater chemistry and other properties.
    The gas assay measures production potential after the transplant, and does not
    measure flux to the atmosphere. Headspace gas and estimated dissolved gas contributed
    to the calculated rates.
  snapshot_sha256: a55f7453638da0ee9c8f33a3353423e95ce394efdea1ad7196bfc72b5614609e
  accessed_at: '2026-12-17T17:47:05.091310Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T130738Z-phillips-creek-intertidal-soil-oxygen
  locator: Virginia oxygen and burrow study at other sites.
  summary: The Sapelo Island tracer study measured the fate of glucose carbon. The
    Lower Phillips Creek and Machipongo studies measured oxygen beside burrows. The
    Cumberland–Taskinas study transferred intact cores between tidal wetlands and
    assayed their gas production and community structure.
  snapshot_sha256: f847b818d208108ca7bbf1bc3d6bbb5878e57f692c6a6445201a19939e7b0a88
  accessed_at: '2026-12-17T17:47:05.091310Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cumberland-taskinas-intertidal-soil-transplants/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cumberland-taskinas-intertidal-soil-transplants/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cumberland-taskinas-intertidal-soil-transplants/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tidal marsh soil gas production and bacterial composition after a reciprocal
    transplant
  outcome: supported
  summary: Morrissey and Franklin collected 0–10 cm soil cores from vegetated tidal
    marsh surfaces at Cumberland (freshwater) and Taskinas Creek (brackish), Virginia.
    The plots were in stands of emergent marsh plants. The native owner describes
    soil between high and low tide. The investigators documented the tidal setting
    but did not report elevations for individual cores. Ten cores came from randomly
    sampled positions in one 10 × 10 m plot per marsh. The researchers returned five
    cores from each origin to its own marsh and moved five to the other marsh. Positions
    within the recipient plots were random. The 20 chambers remained in the marsh
    soils for 40 days in June–August 2013. For Cumberland-origin soils at Cumberland
    and Taskinas, respectively, porewater salinity was 0.09 ± 0.01 and 4.09 ± 0.38
    ppt. For Taskinas-origin soils at the same recipients, the means were 0.35 ± 0.11
    and 4.70 ± 0.08 ppt. Values are mean ± SE from five cores per combination. Two-way
    ANOVA detected a recipient-site effect at α = 0.05. After field recovery, mean
    anaerobic CO₂ production in Cumberland-origin soil at Cumberland and Taskinas
    was 1,339 ± 84 and 1,071 ± 40 ng CO₂-C per g organic matter per hour. Taskinas-origin
    soils at the same recipients gave 2,512 ± 266 and 2,066 ± 144. The 48-hour laboratory
    assay used two technical determinations per core. Two-way ANOVA detected both
    origin and recipient effects at α = 0.05. In the same post-recovery assays, Cumberland-origin
    soil returned home or moved to Taskinas produced 3.42 ± 0.48 and 0.16 ± 0.01 ng
    CH₄-C per g organic matter per hour. Taskinas-origin soil at Cumberland and Taskinas
    produced 0.52 ± 0.10 and 0.37 ± 0.06. The origin-by-recipient interaction was
    significant in two-way ANOVA at α = 0.05. Values are means ± SE across five cores
    per group. Across the recovered soils, bacterial community composition (weighted
    UniFrac) differed by origin (F = 32.6), recipient (F = 4.9) and their interaction
    (F = 5.7), all P < 0.01. Each transplant remained closer to its origin-site control.
    Total bacterial marker abundance had no detected treatment effect in the separate
    analysis of log₁₀ 16S rRNA gene copies per g organic matter. One plot in each
    marsh supplied the cores and the receiving locations. Cores replicate within-site
    transfers. Recipient marshes also differed in vegetation, porewater chemistry
    and other properties. The gas assay measures production potential after the transplant,
    and does not measure flux to the atmosphere. Headspace gas and estimated dissolved
    gas contributed to the calculated rates.
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: cumberland-taskinas-intertidal-soil-transplants
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Cumberland and Taskinas tidal marsh cores support a distinct intertidal soil
    comparison
  description: Cumberland soil transferred to the brackish Taskinas marsh produced
    less methane in the subsequent laboratory assay than soil returned home. Both
    soil origin and recipient marsh were associated with changes in bacterial community
    composition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field placements, post-transplant porewater salinity, gas-production
    assays and community outcome.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier studies, the native identity and source counts.
  - Identify the two field plots and five cores per origin and recipient combination.
  - Keep laboratory gas production rates distinct from field flux and attach each
    significance test to its actual factorial scope.
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Authoritative study graph
limitations:
- One plot in each marsh supplied the cores and the receiving locations. Cores replicate
  within-site transfers. Recipient marshes also differed in vegetation, porewater
  chemistry and other properties. The gas assay measures production potential after
  the transplant, and does not measure flux to the atmosphere. Headspace gas and estimated
  dissolved gas contributed to the calculated rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T130738Z-phillips-creek-intertidal-soil-oxygen
  relationship: The Sapelo Island tracer study measured the fate of glucose carbon.
    The Lower Phillips Creek and Machipongo studies measured oxygen beside burrows.
    The Cumberland–Taskinas study transferred intact cores between tidal wetlands
    and assayed their gas production and community structure.
```
