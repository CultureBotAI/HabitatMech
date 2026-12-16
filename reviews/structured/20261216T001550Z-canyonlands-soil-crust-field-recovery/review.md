# Recovery of biological soil crusts at two Canyonlands field sites

- Review: 20261216T001550Z-canyonlands-soil-crust-field-recovery
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:14:36.236636Z
- Finished UTC: 2026-12-16T00:15:50.708153Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In field plots sampled 1.5 years after scraping, soil concentrations of chlorophyll a and total extractable exopolysaccharide exceeded the immediate post-scrape values and remained below the local intact crusts. Aggregate stability was measured only at the later visit.

## Scope And Provenance

The Canyonlands biological subset of the broad soil-crust record, under a defined field removal and recovery comparison.

Selection: Two sites with actual coherent biological soil crusts and replicated experimental disturbance in sandy loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1b5044bde | data/habitats/terrestrial/soil_crust.yaml | generated | soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current owner | passed | True | habitatmech:GOLD.b1b5044bde | The original record passed closed-schema validation. |
| Combined overlay | passed | True | habitatmech:GOLD.b1b5044bde | The prior graph and the proposed field graph passed native overlay validation. |
| Projected owner | passed | True | habitatmech:GOLD.b1b5044bde | The native projection passed strict record validation. |
| Full native projection | passed | True | habitatmech:GOLD.b1b5044bde | Of 3,218 owners only this record changes. All paths agree, and the old graph and audit events are retained. |

## Scientific And Domain Assessments

### Biological subset of the broad soil-crust record

identity: supported. Targets: habitatmech:GOLD.b1b5044bde.

The GOLD material permits both abiotic physical crusts and biological crusts. This example covers the biological subset only. The paper supplies no specimen identification for the 26 GOLD organism assertions.

### Extracted soil constituents over the recovery interval

evidence: supported. Targets: habitatmech:GOLD.b1b5044bde.

Plots, sites and sampling times are distinguished from pooled cores. The reported main-text concentrations refer to dry soil. The recovered chemistry remained below nearby intact reference values.

### Endpoint-only field aggregate stability

graph: supported. Targets: habitatmech:GOLD.b1b5044bde.

The slake comparison is between two field sites at the later visit. Measured aggregate stability and the extracted compounds cannot establish an erosion rate, the initial slake class or a causal connection between these endpoints.

## Findings

### F1: Field recovery of the biological soil-crust surface lacks measured evidence

minor / open / confirmed; issue key: gold-b1b5044bde-canyonlands-field-recovery.

The existing graph includes wetting of intact crusts in a laboratory and two culture comparisons. The Canyonlands experiment adds independent surface-soil chemistry through field recovery and an aggregate-stability endpoint at the second visit.

## Recommended Actions And Acceptance Checks

### ACT1

Append the independently measured field study to the native overlay and preserve the existing graph and events.

- Confirm the field design, three comparisons, original units, plot-level replication and lack of an immediate field stability measurement.
- Use one forced owner canary and strict overlay and record checks, preserve the prior graph, the sibling owners and all other input files.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_crust.yaml; Native definition, organism attestation and prior graph | supports | GOLD 4577 and 4578 share the soil-crust path with 26 organism assertions. The parent record includes both biological and physical crusts. The current biological examples concern intact crusts under laboratory wetting and separate culture assays. |
| E2 | reviews/structured/20261212T124552Z-soil-crust-current-applied-followup/review.yaml; Findings F1 and F2 | supports | The earlier composite-mechanism and definition-citation findings were resolved for this owner. Both the soil parent and the narrower biological-crust cross-reference were retained. |
| E3 | https://doi.org/10.3389/fmicb.2023.1176760; Jech et al., sections 2.1–2.4, Table 1 and site photographs | supports | Two sandy-loam sites in the Needles District had established biological crusts. Six replicate plots per size at each site were scraped in October 2017. Four square sizes ranged from 0.01 to 1 m². Sites included intact reference crust within 1 m. Researchers sampled recovering soils in May 2019. |
| E4 | https://doi.org/10.3389/fmicb.2023.1176760; Results and Figures 1–2, p. 4 | supports | Main-text dry-soil concentrations increased from about 2.7 to 4.3 µg/g chlorophyll a and from about 560 to 1,126 µg glucose equivalents/g total extractable exopolysaccharide. The intact reference had about 12–13 and 3,000–3,700 µg/g, respectively. The measured endpoints are extracted pools. |
| E5 | https://doi.org/10.3389/fmicb.2023.1176760; Sections 2.2, 2.4, 3 and 3.1 and Figure 3 | supports | In May 2019, field soil aggregate stability had a median class of 6 at Greasewood and 5 at Sagebrush on the six-class slake scale. The site comparison gave P = 0.035. There was no significant plot-size effect. The October field slake baseline was unmeasured. |
| E6 | https://s3.amazonaws.com/pmc-oa-opendata/PMC10434622.1/Data_Sheet_1.pdf; Supplementary Figures 1–2 and Tables 1–4, especially Table 4 on p. 11 | supports | Plot diagrams show the sampling layout. The freshly scraped versus recovered Helmert contrasts gave P = 0.001 for chlorophyll a and P = 2.89 × 10⁻¹⁰ for total exopolysaccharide. The supplementary concentration tables label units per cubic centimetre. Main Figure 1, Figure 2 and Results express concentrations per gram dry soil. |

## Limits And Additional Notes

- The two sites and 48 disturbed plots belong to one experiment. Sampling locations and separately pooled cores within a plot are subsamples.
- The article gives the main chemistry summaries and figure units on a dry-mass basis. Supplemental Tables 1 and 2 label their size-specific means per cubic centimetre. The review retains the primary article’s stated approximations and uses Table 4 only for its corresponding statistical contrasts.
- The stability result is an ordinal field test after the recovery interval. Shrub type, site difference, biological recovery mechanism, and erosion flux were not independently manipulated or isolated by this contrast.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T001550Z-canyonlands-soil-crust-field-recovery
kind: record
repository: CultureBotAI/HabitatMech
title: Recovery of biological soil crusts at two Canyonlands field sites
started_at: '2026-12-16T00:14:36.236636Z'
finished_at: '2026-12-16T00:15:50.708153Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original paper and supplement, including
    original Figures 1–3 and measured contrasts in Table S4. A second reader checked
    site design, plot replication and the timing of aggregate stability measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In field plots sampled 1.5 years after scraping, soil concentrations of chlorophyll
  a and total extractable exopolysaccharide exceeded the immediate post-scrape values
  and remained below the local intact crusts. Aggregate stability was measured only
  at the later visit.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_crust.yaml
    sha256: 541a884bb2c05ccb5a666963eaf6fa07b39abb6f1a177c619c56aea4e478f43d
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/physical.yaml
    sha256: 3e06c4bde69e3578e5e139680dbaaa9c9235c4506a1f148d0fb8a0b295ea8607
    role: context
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: ce59c35231f4c77aae6a58455bdfa7a13742a8fbbf52d8ac915918514f1ea024
    role: context
  - path: data/habitats/terrestrial/soil_crust.yaml
    sha256: 3451f391791e90170ce6c9e6c7c7f2104e8a3a9e53454a49fdd996e394e76106
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T100614Z-soil-crust-causal-audit/review.yaml
    sha256: 34807b7bdbaf77640248ebdaa1be8bba512039ec3e3e2f9150de5e7b8189e09d
    role: context
  - path: reviews/structured/20261212T124552Z-soil-crust-current-applied-followup/review.yaml
    sha256: 3016bd98462e0e8a4d08794a0150886490de9484a8e27b9f16d2fb71a895fd31
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b1b5044bde
  label: soil crust
  path: data/habitats/terrestrial/soil_crust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Soil crust causal graph overlay
scope:
  description: The Canyonlands biological subset of the broad soil-crust record, under
    a defined field removal and recovery comparison.
  selection: Two sites with actual coherent biological soil crusts and replicated
    experimental disturbance in sandy loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1b5044bde
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_crust.yaml
  locator: Native definition, organism attestation and prior graph
  accessed_at: '2026-12-16T00:15:50.708153Z'
  support: supports
  summary: GOLD 4577 and 4578 share the soil-crust path with 26 organism assertions.
    The parent record includes both biological and physical crusts. The current biological
    examples concern intact crusts under laboratory wetting and separate culture assays.
  snapshot_sha256: 3451f391791e90170ce6c9e6c7c7f2104e8a3a9e53454a49fdd996e394e76106
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T124552Z-soil-crust-current-applied-followup/review.yaml
  locator: Findings F1 and F2
  accessed_at: '2026-12-16T00:15:50.708153Z'
  support: supports
  summary: The earlier composite-mechanism and definition-citation findings were resolved
    for this owner. Both the soil parent and the narrower biological-crust cross-reference
    were retained.
  snapshot_sha256: 3016bd98462e0e8a4d08794a0150886490de9484a8e27b9f16d2fb71a895fd31
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1176760
  locator: Jech et al., sections 2.1–2.4, Table 1 and site photographs
  accessed_at: '2026-12-16T00:15:50.708153Z'
  support: supports
  summary: Two sandy-loam sites in the Needles District had established biological
    crusts. Six replicate plots per size at each site were scraped in October 2017.
    Four square sizes ranged from 0.01 to 1 m². Sites included intact reference crust
    within 1 m. Researchers sampled recovering soils in May 2019.
  snapshot_sha256: 7273bfc0f7f61edc0742d4f2b993485a0f8a06c7ca14c0a05241da521dd638ac
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1176760
  locator: Results and Figures 1–2, p. 4
  accessed_at: '2026-12-16T00:15:50.708153Z'
  support: supports
  summary: Main-text dry-soil concentrations increased from about 2.7 to 4.3 µg/g
    chlorophyll a and from about 560 to 1,126 µg glucose equivalents/g total extractable
    exopolysaccharide. The intact reference had about 12–13 and 3,000–3,700 µg/g,
    respectively. The measured endpoints are extracted pools.
  snapshot_sha256: 7273bfc0f7f61edc0742d4f2b993485a0f8a06c7ca14c0a05241da521dd638ac
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1176760
  locator: Sections 2.2, 2.4, 3 and 3.1 and Figure 3
  accessed_at: '2026-12-16T00:15:50.708153Z'
  support: supports
  summary: In May 2019, field soil aggregate stability had a median class of 6 at
    Greasewood and 5 at Sagebrush on the six-class slake scale. The site comparison
    gave P = 0.035. There was no significant plot-size effect. The October field slake
    baseline was unmeasured.
  snapshot_sha256: 7273bfc0f7f61edc0742d4f2b993485a0f8a06c7ca14c0a05241da521dd638ac
- evidence_id: E6
  kind: primary_source
  reference: https://s3.amazonaws.com/pmc-oa-opendata/PMC10434622.1/Data_Sheet_1.pdf
  locator: Supplementary Figures 1–2 and Tables 1–4, especially Table 4 on p. 11
  accessed_at: '2026-12-16T00:15:50.708153Z'
  support: supports
  summary: Plot diagrams show the sampling layout. The freshly scraped versus recovered
    Helmert contrasts gave P = 0.001 for chlorophyll a and P = 2.89 × 10⁻¹⁰ for total
    exopolysaccharide. The supplementary concentration tables label units per cubic
    centimetre. Main Figure 1, Figure 2 and Results express concentrations per gram
    dry soil.
  snapshot_sha256: a29a56e30b5400182c98545b368b8d89cadd40fc12710f75d62b75e859fdf470
checks:
- check_id: C1
  name: Current owner
  command: just validate data/habitats/terrestrial/soil_crust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The original record passed closed-schema validation.
- check_id: C2
  name: Combined overlay
  command: just validate-causal .temp/canyonlands/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The prior graph and the proposed field graph passed native overlay validation.
- check_id: C3
  name: Projected owner
  command: just validate-strict .temp/canyonlands/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The native projection passed strict record validation.
- check_id: C4
  name: Full native projection
  command: python .temp/canyonlands/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: Of 3,218 owners only this record changes. All paths agree, and the old
    graph and audit events are retained.
assessments:
- assessment_id: A1
  area: identity
  topic: Biological subset of the broad soil-crust record
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The GOLD material permits both abiotic physical crusts and biological crusts.
    This example covers the biological subset only. The paper supplies no specimen
    identification for the 26 GOLD organism assertions.
- assessment_id: A2
  area: evidence
  topic: Extracted soil constituents over the recovery interval
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E3
  - E4
  - E6
  summary: Plots, sites and sampling times are distinguished from pooled cores. The
    reported main-text concentrations refer to dry soil. The recovered chemistry remained
    below nearby intact reference values.
- assessment_id: A3
  area: graph
  topic: Endpoint-only field aggregate stability
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E3
  - E5
  summary: The slake comparison is between two field sites at the later visit. Measured
    aggregate stability and the extracted compounds cannot establish an erosion rate,
    the initial slake class or a causal connection between these endpoints.
findings:
- finding_id: F1
  issue_key: gold-b1b5044bde-canyonlands-field-recovery
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field recovery of the biological soil-crust surface lacks measured evidence
  description: The existing graph includes wetting of intact crusts in a laboratory
    and two culture comparisons. The Canyonlands experiment adds independent surface-soil
    chemistry through field recovery and an aggregate-stability endpoint at the second
    visit.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Soil crust causal graph overlay
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
actions:
- action_id: ACT1
  description: Append the independently measured field study to the native overlay
    and preserve the existing graph and events.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: Soil crust causal graph overlay
  acceptance_checks:
  - Confirm the field design, three comparisons, original units, plot-level replication
    and lack of an immediate field stability measurement.
  - Use one forced owner canary and strict overlay and record checks, preserve the
    prior graph, the sibling owners and all other input files.
limitations:
- The two sites and 48 disturbed plots belong to one experiment. Sampling locations
  and separately pooled cores within a plot are subsamples.
- The article gives the main chemistry summaries and figure units on a dry-mass basis.
  Supplemental Tables 1 and 2 label their size-specific means per cubic centimetre.
  The review retains the primary article’s stated approximations and uses Table 4
  only for its corresponding statistical contrasts.
- The stability result is an ordinal field test after the recovery interval. Shrub
  type, site difference, biological recovery mechanism, and erosion flux were not
  independently manipulated or isolated by this contrast.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T100614Z-soil-crust-causal-audit
  relationship: Initial assessment of the combined laboratory claims and definition
    references.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T124552Z-soil-crust-current-applied-followup
  relationship: Subsequent assessment resolving the two previous families for this
    material.
```
