# Brackish flooding, redox potential and reduced sulfur in Aire River floodplain soil

- Review: 20261218T111122Z-aire-river-coastal-acid-sulfate-soil-flooding-and-redox
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:09:55.405340Z
- Finished UTC: 2026-12-18T11:11:22.953704Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cores flooded with brackish Aire River water had lower redox potentials than dry cores. At the common-reed site, flooding yielded higher acid-volatile sulfide and chromium-reducible sulfur than drying in the top 5 cm. The flooded and initial chromium-reducible sulfur measurements belonged to the same statistical group.

## Scope And Provenance

Intact 0–20 cm soil cores from four vegetation sites on an estuarine floodplain in Victoria, Australia.

Selection: The GOLD source specifies acid sulfate soil in a coastal area. The authors collected cores on an estuarine floodplain adjacent to the sea. Their experiment provides a specific example of water regime effects on that material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2a257b875799690216e78e4b79aa3d3392c8e1a3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d518b2c16 | data/habitats/terrestrial/acid_sulfate_soil.yaml | generated | coastal acid sulfate soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |

## Scientific And Domain Assessments

### Water regime and reduced sulfur fractions in coastal acid sulfate soil

evidence: supported. Targets: habitatmech:GOLD.6d518b2c16.

The investigators collected surface soil to 20 cm at four sites beside the intermittently open estuary of the Aire River in south-western Victoria. Four replicates per treatment were used in a 56-day trial. The treatments were drying, continuous flooding with brackish river water and four cycles of seven days flooded followed by seven days drained. Soil redox potential ranged from about +100 to +210 mV in dry cores and generally stayed below −170 mV during continuous flooding. Cycled soils fluctuated between approximately −200 and +100 mV. Mean acid-volatile sulfide was 240.6 mg/kg with flooding, 27.9 mg/kg with drying and 76.9 mg/kg with cycling. Flooded cores differed from the other two treatments by the reported Tukey test. Chromium-reducible sulfur averaged 1528.1 mg/kg with flooding, 209.3 mg/kg with drying and 588.5 mg/kg with cycling. All three treatments differed by the reported Tukey test. The initial mean of 1785.9 mg/kg shared the flooded group. At the Apium site, titratable actual acidity rose by 74–88% across depths during drying and fell by 90–100% during flooding, relative to the initial values.

## Findings

### F1: The coastal acid sulfate soil record lacks this controlled comparison of flooding and reduced sulfur fractions

minor / open / confirmed; issue key: aire-river-coastal-acid-sulfate-soil-flooding-and-redox.

The investigators collected surface soil to 20 cm at four sites beside the intermittently open estuary of the Aire River in south-western Victoria. Four replicates per treatment were used in a 56-day trial. The treatments were drying, continuous flooding with brackish river water and four cycles of seven days flooded followed by seven days drained. Soil redox potential ranged from about +100 to +210 mV in dry cores and generally stayed below −170 mV during continuous flooding. Cycled soils fluctuated between approximately −200 and +100 mV. Mean acid-volatile sulfide was 240.6 mg/kg with flooding, 27.9 mg/kg with drying and 76.9 mg/kg with cycling. Flooded cores differed from the other two treatments by the reported Tukey test. Chromium-reducible sulfur averaged 1528.1 mg/kg with flooding, 209.3 mg/kg with drying and 588.5 mg/kg with cycling. All three treatments differed by the reported Tukey test. The initial mean of 1785.9 mg/kg shared the flooded group. At the Apium site, titratable actual acidity rose by 74–88% across depths during drying and fell by 90–100% during flooding, relative to the initial values.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Aire River core experiment with treatment-specific redox potential and depth-specific sulfur fractions.

- Verify the three water regimes, replicate count and redox range in the methods and Figure 2.
- Check the treatment columns and Tukey groups for the reed-site 0–5 cm layer in Table 3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/acid_sulfate_soil.yaml; Native identity and source attestation | supports | The GOLD source specifies acid sulfate soil in a coastal area. The authors collected cores on an estuarine floodplain adjacent to the sea. Their experiment provides a specific example of water regime effects on that material. |
| E2 | https://doi.org/10.1111/ejss.70008; Section 2.1, site description and sampling | supports | The investigators collected surface soil to 20 cm at four sites beside the intermittently open estuary of the Aire River in south-western Victoria. |
| E3 | https://doi.org/10.1111/ejss.70008; Section 2.2, experimental design | supports | Four replicates per treatment were used in a 56-day trial. The treatments were drying, continuous flooding with brackish river water and four cycles of seven days flooded followed by seven days drained. |
| E4 | https://doi.org/10.1111/ejss.70008; Section 3.1 and Figure 2 | supports | Soil redox potential ranged from about +100 to +210 mV in dry cores and generally stayed below −170 mV during continuous flooding. Cycled soils fluctuated between approximately −200 and +100 mV. |
| E5 | https://doi.org/10.1111/ejss.70008; Table 3, Phragmites australis site, 0–5 cm, AVS | supports | Mean acid-volatile sulfide was 240.6 mg/kg with flooding, 27.9 mg/kg with drying and 76.9 mg/kg with cycling. Flooded cores differed from the other two treatments by the reported Tukey test. |
| E6 | https://doi.org/10.1111/ejss.70008; Table 3, Phragmites australis site, 0–5 cm, CRS | supports | Chromium-reducible sulfur averaged 1528.1 mg/kg with flooding, 209.3 mg/kg with drying and 588.5 mg/kg with cycling. All three treatments differed by the reported Tukey test. The initial mean of 1785.9 mg/kg shared the flooded group. |
| E7 | https://doi.org/10.1111/ejss.70008; Section 3.3 and Figure 3a | supports | At the Apium site, titratable actual acidity rose by 74–88% across depths during drying and fell by 90–100% during flooding, relative to the initial values. |

## Limits And Additional Notes

- Each vegetation type represents a separate field site, limiting inference about vegetation effects.
- The sulfur fractions are defined by the extraction methods. They identify neither an individual mineral nor a sulfate-reduction rate.
- The treatments were applied to field-collected cores in the laboratory.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T111122Z-aire-river-coastal-acid-sulfate-soil-flooding-and-redox
kind: record
repository: CultureBotAI/HabitatMech
title: Brackish flooding, redox potential and reduced sulfur in Aire River floodplain
  soil
started_at: '2026-12-18T11:09:55.405340Z'
finished_at: '2026-12-18T11:11:22.953704Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the core collection, water treatments, redox results
    and within-site treatment comparisons against the original article, including
    all four columns of Table 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cores flooded with brackish Aire River water had lower redox potentials than
  dry cores. At the common-reed site, flooding yielded higher acid-volatile sulfide
  and chromium-reducible sulfur than drying in the top 5 cm. The flooded and initial
  chromium-reducible sulfur measurements belonged to the same statistical group.
source:
  git_revision: 2a257b875799690216e78e4b79aa3d3392c8e1a3
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/acid_sulfate_soil.yaml
    sha256: ef12bf0046aa2f1c967c9252a72f5fcc9c44bcf1916521c7857a64f15501dc1a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T050739Z-risofladan-coastal-soil-slurry-iron-ph/review.yaml
    sha256: 58c49307d182e07f51bf02dc4a5afdc68f966c63949ed09e7dc546a6490e1e66
    role: context
targets:
- target_id: habitatmech:GOLD.6d518b2c16
  label: coastal acid sulfate soil
  path: data/habitats/terrestrial/acid_sulfate_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
scope:
  description: Intact 0–20 cm soil cores from four vegetation sites on an estuarine
    floodplain in Victoria, Australia.
  selection: The GOLD source specifies acid sulfate soil in a coastal area. The authors
    collected cores on an estuarine floodplain adjacent to the sea. Their experiment
    provides a specific example of water regime effects on that material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d518b2c16
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/acid_sulfate_soil.yaml
  locator: Native identity and source attestation
  summary: The GOLD source specifies acid sulfate soil in a coastal area. The authors
    collected cores on an estuarine floodplain adjacent to the sea. Their experiment
    provides a specific example of water regime effects on that material.
  snapshot_sha256: ef12bf0046aa2f1c967c9252a72f5fcc9c44bcf1916521c7857a64f15501dc1a
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/ejss.70008
  locator: Section 2.1, site description and sampling
  summary: The investigators collected surface soil to 20 cm at four sites beside
    the intermittently open estuary of the Aire River in south-western Victoria.
  snapshot_sha256: 6f374efccd4fb0368dc681b2fb1560a3e797d52b099e7515b49741fecfc0e951
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/ejss.70008
  locator: Section 2.2, experimental design
  summary: Four replicates per treatment were used in a 56-day trial. The treatments
    were drying, continuous flooding with brackish river water and four cycles of
    seven days flooded followed by seven days drained.
  snapshot_sha256: 6f374efccd4fb0368dc681b2fb1560a3e797d52b099e7515b49741fecfc0e951
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/ejss.70008
  locator: Section 3.1 and Figure 2
  summary: Soil redox potential ranged from about +100 to +210 mV in dry cores and
    generally stayed below −170 mV during continuous flooding. Cycled soils fluctuated
    between approximately −200 and +100 mV.
  snapshot_sha256: 6f374efccd4fb0368dc681b2fb1560a3e797d52b099e7515b49741fecfc0e951
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/ejss.70008
  locator: Table 3, Phragmites australis site, 0–5 cm, AVS
  summary: Mean acid-volatile sulfide was 240.6 mg/kg with flooding, 27.9 mg/kg with
    drying and 76.9 mg/kg with cycling. Flooded cores differed from the other two
    treatments by the reported Tukey test.
  snapshot_sha256: 6f374efccd4fb0368dc681b2fb1560a3e797d52b099e7515b49741fecfc0e951
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/ejss.70008
  locator: Table 3, Phragmites australis site, 0–5 cm, CRS
  summary: Chromium-reducible sulfur averaged 1528.1 mg/kg with flooding, 209.3 mg/kg
    with drying and 588.5 mg/kg with cycling. All three treatments differed by the
    reported Tukey test. The initial mean of 1785.9 mg/kg shared the flooded group.
  snapshot_sha256: 6f374efccd4fb0368dc681b2fb1560a3e797d52b099e7515b49741fecfc0e951
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/ejss.70008
  locator: Section 3.3 and Figure 3a
  summary: At the Apium site, titratable actual acidity rose by 74–88% across depths
    during drying and fell by 90–100% during flooding, relative to the initial values.
  snapshot_sha256: 6f374efccd4fb0368dc681b2fb1560a3e797d52b099e7515b49741fecfc0e951
  accessed_at: '2026-12-18T11:11:22.953704Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/acid_sulfate_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/aire-river-coastal-acid-sulfate-soil-flooding-and-redox/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/aire-river-coastal-acid-sulfate-soil-flooding-and-redox/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/aire-river-coastal-acid-sulfate-soil-flooding-and-redox/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water regime and reduced sulfur fractions in coastal acid sulfate soil
  outcome: supported
  summary: The investigators collected surface soil to 20 cm at four sites beside
    the intermittently open estuary of the Aire River in south-western Victoria. Four
    replicates per treatment were used in a 56-day trial. The treatments were drying,
    continuous flooding with brackish river water and four cycles of seven days flooded
    followed by seven days drained. Soil redox potential ranged from about +100 to
    +210 mV in dry cores and generally stayed below −170 mV during continuous flooding.
    Cycled soils fluctuated between approximately −200 and +100 mV. Mean acid-volatile
    sulfide was 240.6 mg/kg with flooding, 27.9 mg/kg with drying and 76.9 mg/kg with
    cycling. Flooded cores differed from the other two treatments by the reported
    Tukey test. Chromium-reducible sulfur averaged 1528.1 mg/kg with flooding, 209.3
    mg/kg with drying and 588.5 mg/kg with cycling. All three treatments differed
    by the reported Tukey test. The initial mean of 1785.9 mg/kg shared the flooded
    group. At the Apium site, titratable actual acidity rose by 74–88% across depths
    during drying and fell by 90–100% during flooding, relative to the initial values.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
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
  issue_key: aire-river-coastal-acid-sulfate-soil-flooding-and-redox
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The coastal acid sulfate soil record lacks this controlled comparison of
    flooding and reduced sulfur fractions
  description: The investigators collected surface soil to 20 cm at four sites beside
    the intermittently open estuary of the Aire River in south-western Victoria. Four
    replicates per treatment were used in a 56-day trial. The treatments were drying,
    continuous flooding with brackish river water and four cycles of seven days flooded
    followed by seven days drained. Soil redox potential ranged from about +100 to
    +210 mV in dry cores and generally stayed below −170 mV during continuous flooding.
    Cycled soils fluctuated between approximately −200 and +100 mV. Mean acid-volatile
    sulfide was 240.6 mg/kg with flooding, 27.9 mg/kg with drying and 76.9 mg/kg with
    cycling. Flooded cores differed from the other two treatments by the reported
    Tukey test. Chromium-reducible sulfur averaged 1528.1 mg/kg with flooding, 209.3
    mg/kg with drying and 588.5 mg/kg with cycling. All three treatments differed
    by the reported Tukey test. The initial mean of 1785.9 mg/kg shared the flooded
    group. At the Apium site, titratable actual acidity rose by 74–88% across depths
    during drying and fell by 90–100% during flooding, relative to the initial values.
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
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Aire River core experiment with treatment-specific redox potential
    and depth-specific sulfur fractions.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the three water regimes, replicate count and redox range in the methods
    and Figure 2.
  - Check the treatment columns and Tukey groups for the reed-site 0–5 cm layer in
    Table 3.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
limitations:
- Each vegetation type represents a separate field site, limiting inference about
  vegetation effects.
- The sulfur fractions are defined by the extraction methods. They identify neither
  an individual mineral nor a sulfate-reduction rate.
- The treatments were applied to field-collected cores in the laboratory.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T050739Z-risofladan-coastal-soil-slurry-iron-ph
  relationship: follows_up
```
