# Review the Bugac sandy grassland soil exclusion experiment

- Review: 20261218T002227Z-bugac-sandy-grassland-soil-root-and-hyphal-exclusion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:16:32.253797Z
- Finished UTC: 2026-12-18T00:22:27.049142Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Bugac, soil in root-excluding collars with mesh windows had greater average field CO₂ efflux than soil in closed collars. At the final harvest, mesh soil released more fluorescein in an activity assay at all five depths. The two treatments also differed in the measured length of mycorrhizal hyphae at 10–20 cm.

## Scope And Provenance

Measured field soil gas efflux and terminal soil activity and hyphal length in the field collar experiment.

Selection: Giulia De Luca and colleagues studied one semi-arid sandy grassland at Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained 81% sand, 11% silt and 8% clay and was classified as sandy loam. In September 2010 the team installed ten 80-cm-deep field collars. Repacked layers contained root-removed soil. Five collars allowed hyphal entry through mesh windows and five lacked openings. Both excluded roots. Nearby undisturbed grassland served as an additional comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 343e49678c3bcf0658e9192c80845c6b2c27f634.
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

### Field carbon dioxide efflux and recovered soil activity in Bugac sandy grassland collars

evidence: supported. Targets: habitatmech:GOLD.71d0a34937.

Giulia De Luca and colleagues studied one semi-arid sandy grassland at Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained 81% sand, 11% silt and 8% clay and was classified as sandy loam. In September 2010 the team installed ten 80-cm-deep field collars. Repacked layers contained root-removed soil. Five collars allowed hyphal entry through mesh windows and five lacked openings. Both excluded roots. Nearby undisturbed grassland served as an additional comparison. Field CO₂ monitoring began in July 2011, ten months after installation, and the study ended in May 2014. Six chamber positions measured undisturbed grassland, two the mesh-window collars and two the closed collars at a time. Positions rotated within treatments every two weeks. Mean measured efflux in that order was 4.49±2.74, 3.55±2.28 and 2.84±1.76 µmol CO₂ m⁻² s⁻¹. The paper reports P&lt;0.001 across the three treatments. It does not identify the printed ± statistic for these whole-period means. Chamber readings were repeated measurements at one site. In May 2014 the team took soil from the edges and centers of the collars at five successive 10-cm depths to 50 cm. Methods describe two replicates with soil from three cores per treatment in each replicate. Fluorescein released by the soil fluorescein diacetate hydrolysis assay is a broad biochemical activity measurement. Table 1 gives mg fluorescein/kg dry soil, numerically equivalent to µg/g dry soil. At 0–10 cm the undisturbed, mesh and closed values were 1.12, 0.84 and 0.38. At 10–20 cm they were 0.89, 0.82 and 0.34. At 40–50 cm they were 0.73, 0.67 and 0.18. Results describe lower activity in the closed treatment at every depth. The table gives neither dispersion nor depth-specific P values. In the same three arms at 10–20 cm, Table 1 reports 4.70, 7.23 and 2.65 m of mycorrhizal hyphae per g dry soil, respectively. Across depths the table averages were 3.45, 3.76 and 2.34 m/g, with the minimum in the closed collars. The Results sentence about 4.70 and 7.23 calls these values FDA, although their table column and units are hyphal length. Another sentence assigns the overall minimum of 2.34 to the undisturbed treatment, whereas the table assigns it to the closed collars. The numerical contrasts here use the labeled table cells without attaching a pairwise P value to hyphal length. Both manipulated collar types were refilled with root-removed soil. Wall permeability and water supply differed, and the undisturbed soil retained its roots and vegetation. Field efflux measures CO₂ from all sources within each chamber. The authors estimated the mycorrhizal respiratory component by subtraction. The manipulation did not separately identify every contributor to the measured gas or fluorescein release.

## Findings

### F1: Sandy grassland collar treatments differed in field efflux and sampled soil activity

minor / open / confirmed; issue key: bugac-sandy-grassland-soil-root-and-hyphal-exclusion.

At Bugac, soil in root-excluding collars with mesh windows had greater average field CO₂ efflux than soil in closed collars. At the final harvest, mesh soil released more fluorescein in an activity assay at all five depths. The two treatments also differed in the measured length of mycorrhizal hyphae at 10–20 cm.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured Bugac collar comparisons, with separate field and postcollection evidence and the published sampling limits.

- Preserve all three earlier graphs and the recent Horqin measurement-type correction.
- Verify the field collar allocations, six/two/two chamber positions and repeated sampling.
- Use the published soil assay units and labeled Table 1 columns and preserve depth-specific exceptions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.71d0a34937; Native GOLD Sand &gt; Grasslands path and three earlier studies. | supports | Giulia De Luca and colleagues studied one semi-arid sandy grassland at Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained 81% sand, 11% silt and 8% clay and was classified as sandy loam. In September 2010 the team installed ten 80-cm-deep field collars. Repacked layers contained root-removed soil. Five collars allowed hyphal entry through mesh windows and five lacked openings. Both excluded roots. Nearby undisturbed grassland served as an additional comparison. |
| E2 | DOI:10.1007/s11104-024-06557-2; Site description, collar design and soil sampling, pp. 452–453. | supports | Giulia De Luca and colleagues studied one semi-arid sandy grassland at Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained 81% sand, 11% silt and 8% clay and was classified as sandy loam. In September 2010 the team installed ten 80-cm-deep field collars. Repacked layers contained root-removed soil. Five collars allowed hyphal entry through mesh windows and five lacked openings. Both excluded roots. Nearby undisturbed grassland served as an additional comparison. |
| E3 | DOI:10.1007/s11104-024-06557-2; Field monitoring pp. 454–455, Fig. 2c, Results pp. 455–457, Discussion p. 459. | supports | Field CO₂ monitoring began in July 2011, ten months after installation, and the study ended in May 2014. Six chamber positions measured undisturbed grassland, two the mesh-window collars and two the closed collars at a time. Positions rotated within treatments every two weeks. Mean measured efflux in that order was 4.49±2.74, 3.55±2.28 and 2.84±1.76 µmol CO₂ m⁻² s⁻¹. The paper reports P&lt;0.001 across the three treatments. It does not identify the printed ± statistic for these whole-period means. Chamber readings were repeated measurements at one site. Both manipulated collar types were refilled with root-removed soil. Wall permeability and water supply differed, and the undisturbed soil retained its roots and vegetation. Field efflux measures CO₂ from all sources within each chamber. The authors estimated the mycorrhizal respiratory component by subtraction. The manipulation did not separately identify every contributor to the measured gas or fluorescein release. |
| E4 | DOI:10.1007/s11104-024-06557-2; Terminal collection and assays p. 452, Table 1 and adjoining Results p. 457. | supports | In May 2014 the team took soil from the edges and centers of the collars at five successive 10-cm depths to 50 cm. Methods describe two replicates with soil from three cores per treatment in each replicate. Fluorescein released by the soil fluorescein diacetate hydrolysis assay is a broad biochemical activity measurement. Table 1 gives mg fluorescein/kg dry soil, numerically equivalent to µg/g dry soil. At 0–10 cm the undisturbed, mesh and closed values were 1.12, 0.84 and 0.38. At 10–20 cm they were 0.89, 0.82 and 0.34. At 40–50 cm they were 0.73, 0.67 and 0.18. Results describe lower activity in the closed treatment at every depth. The table gives neither dispersion nor depth-specific P values. In the same three arms at 10–20 cm, Table 1 reports 4.70, 7.23 and 2.65 m of mycorrhizal hyphae per g dry soil, respectively. Across depths the table averages were 3.45, 3.76 and 2.34 m/g, with the minimum in the closed collars. The Results sentence about 4.70 and 7.23 calls these values FDA, although their table column and units are hyphal length. Another sentence assigns the overall minimum of 2.34 to the undisturbed treatment, whereas the table assigns it to the closed collars. The numerical contrasts here use the labeled table cells without attaching a pairwise P value to hyphal length. |

## Limits And Additional Notes

- Both manipulated collar types were refilled with root-removed soil. Wall permeability and water supply differed, and the undisturbed soil retained its roots and vegetation. Field efflux measures CO₂ from all sources within each chamber. The authors estimated the mycorrhizal respiratory component by subtraction. The manipulation did not separately identify every contributor to the measured gas or fluorescein release.
- In the same three arms at 10–20 cm, Table 1 reports 4.70, 7.23 and 2.65 m of mycorrhizal hyphae per g dry soil, respectively. Across depths the table averages were 3.45, 3.76 and 2.34 m/g, with the minimum in the closed collars. The Results sentence about 4.70 and 7.23 calls these values FDA, although their table column and units are hyphal length. Another sentence assigns the overall minimum of 2.34 to the undisturbed treatment, whereas the table assigns it to the closed collars. The numerical contrasts here use the labeled table cells without attaching a pairwise P value to hyphal length.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T002227Z-bugac-sandy-grassland-soil-root-and-hyphal-exclusion
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Bugac sandy grassland soil exclusion experiment
started_at: '2026-12-18T00:16:32.253797Z'
finished_at: '2026-12-18T00:22:27.049142Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the native source and earlier studies, the soil texture
    and collar allocation, the gas measurement schedule, the assigned columns of Table
    1, and the distinction between observed treatment flux and the component estimated
    by subtraction.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Bugac, soil in root-excluding collars with mesh windows had greater average
  field CO₂ efflux than soil in closed collars. At the final harvest, mesh soil released
  more fluorescein in an activity assay at all five depths. The two treatments also
  differed in the measured length of mycorrhizal hyphae at 10–20 cm.
source:
  git_revision: 343e49678c3bcf0658e9192c80845c6b2c27f634
  state: git_commit
  inputs:
  - path: curation/causal_graphs/sandy_grassland_soil.yaml
    sha256: 3c657c00d49c9be0e4c687d49f79a2a1e0a956d0ee80a069c04e33764042a097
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
  - path: data/habitats/terrestrial/sandy_grassland_soil.yaml
    sha256: 35d824eca558ae5f4fa437105334548d85f3a657c7f218588adbed9632d1e683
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
  - path: reviews/structured/20261217T112043Z-horqin-sandy-soil-hydrolase-function-types/review.yaml
    sha256: c28411c013a0db854c9552832b9480005312d7ec7a883a9a4818dd504573484b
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
  description: Measured field soil gas efflux and terminal soil activity and hyphal
    length in the field collar experiment.
  selection: Giulia De Luca and colleagues studied one semi-arid sandy grassland at
    Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained
    81% sand, 11% silt and 8% clay and was classified as sandy loam. In September
    2010 the team installed ten 80-cm-deep field collars. Repacked layers contained
    root-removed soil. Five collars allowed hyphal entry through mesh windows and
    five lacked openings. Both excluded roots. Nearby undisturbed grassland served
    as an additional comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.71d0a34937
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.71d0a34937
  locator: Native GOLD Sand > Grasslands path and three earlier studies.
  summary: Giulia De Luca and colleagues studied one semi-arid sandy grassland at
    Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained
    81% sand, 11% silt and 8% clay and was classified as sandy loam. In September
    2010 the team installed ten 80-cm-deep field collars. Repacked layers contained
    root-removed soil. Five collars allowed hyphal entry through mesh windows and
    five lacked openings. Both excluded roots. Nearby undisturbed grassland served
    as an additional comparison.
  snapshot_sha256: 35d824eca558ae5f4fa437105334548d85f3a657c7f218588adbed9632d1e683
  accessed_at: '2026-12-18T00:22:27.049142Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s11104-024-06557-2
  locator: Site description, collar design and soil sampling, pp. 452–453.
  summary: Giulia De Luca and colleagues studied one semi-arid sandy grassland at
    Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained
    81% sand, 11% silt and 8% clay and was classified as sandy loam. In September
    2010 the team installed ten 80-cm-deep field collars. Repacked layers contained
    root-removed soil. Five collars allowed hyphal entry through mesh windows and
    five lacked openings. Both excluded roots. Nearby undisturbed grassland served
    as an additional comparison.
  snapshot_sha256: 9b750fcee7fb4b185876de9eb7feb6a8236b63b509cd4a0dd23dfb91ccf2fb0c
  accessed_at: '2026-12-18T00:22:27.049142Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s11104-024-06557-2
  locator: Field monitoring pp. 454–455, Fig. 2c, Results pp. 455–457, Discussion
    p. 459.
  summary: Field CO₂ monitoring began in July 2011, ten months after installation,
    and the study ended in May 2014. Six chamber positions measured undisturbed grassland,
    two the mesh-window collars and two the closed collars at a time. Positions rotated
    within treatments every two weeks. Mean measured efflux in that order was 4.49±2.74,
    3.55±2.28 and 2.84±1.76 µmol CO₂ m⁻² s⁻¹. The paper reports P<0.001 across the
    three treatments. It does not identify the printed ± statistic for these whole-period
    means. Chamber readings were repeated measurements at one site. Both manipulated
    collar types were refilled with root-removed soil. Wall permeability and water
    supply differed, and the undisturbed soil retained its roots and vegetation. Field
    efflux measures CO₂ from all sources within each chamber. The authors estimated
    the mycorrhizal respiratory component by subtraction. The manipulation did not
    separately identify every contributor to the measured gas or fluorescein release.
  snapshot_sha256: b57b180ae23c0070f1a3e508c1ea1e848ac0df18c6a1379de60ed13da13c4d3c
  accessed_at: '2026-12-18T00:22:27.049142Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s11104-024-06557-2
  locator: Terminal collection and assays p. 452, Table 1 and adjoining Results p.
    457.
  summary: In May 2014 the team took soil from the edges and centers of the collars
    at five successive 10-cm depths to 50 cm. Methods describe two replicates with
    soil from three cores per treatment in each replicate. Fluorescein released by
    the soil fluorescein diacetate hydrolysis assay is a broad biochemical activity
    measurement. Table 1 gives mg fluorescein/kg dry soil, numerically equivalent
    to µg/g dry soil. At 0–10 cm the undisturbed, mesh and closed values were 1.12,
    0.84 and 0.38. At 10–20 cm they were 0.89, 0.82 and 0.34. At 40–50 cm they were
    0.73, 0.67 and 0.18. Results describe lower activity in the closed treatment at
    every depth. The table gives neither dispersion nor depth-specific P values. In
    the same three arms at 10–20 cm, Table 1 reports 4.70, 7.23 and 2.65 m of mycorrhizal
    hyphae per g dry soil, respectively. Across depths the table averages were 3.45,
    3.76 and 2.34 m/g, with the minimum in the closed collars. The Results sentence
    about 4.70 and 7.23 calls these values FDA, although their table column and units
    are hyphal length. Another sentence assigns the overall minimum of 2.34 to the
    undisturbed treatment, whereas the table assigns it to the closed collars. The
    numerical contrasts here use the labeled table cells without attaching a pairwise
    P value to hyphal length.
  snapshot_sha256: 00e0f3f3421e862b10bc482f18b3ffab73757757b05e2a7f7299503264344275
  accessed_at: '2026-12-18T00:22:27.049142Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bugac-sandy-grassland-soil-root-and-hyphal-exclusion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bugac-sandy-grassland-soil-root-and-hyphal-exclusion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bugac-sandy-grassland-soil-root-and-hyphal-exclusion/projected.tsv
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
  topic: Field carbon dioxide efflux and recovered soil activity in Bugac sandy grassland
    collars
  outcome: supported
  summary: Giulia De Luca and colleagues studied one semi-arid sandy grassland at
    Bugac in Kiskunság National Park, Hungary. Its grazed Chernozem topsoil contained
    81% sand, 11% silt and 8% clay and was classified as sandy loam. In September
    2010 the team installed ten 80-cm-deep field collars. Repacked layers contained
    root-removed soil. Five collars allowed hyphal entry through mesh windows and
    five lacked openings. Both excluded roots. Nearby undisturbed grassland served
    as an additional comparison. Field CO₂ monitoring began in July 2011, ten months
    after installation, and the study ended in May 2014. Six chamber positions measured
    undisturbed grassland, two the mesh-window collars and two the closed collars
    at a time. Positions rotated within treatments every two weeks. Mean measured
    efflux in that order was 4.49±2.74, 3.55±2.28 and 2.84±1.76 µmol CO₂ m⁻² s⁻¹.
    The paper reports P<0.001 across the three treatments. It does not identify the
    printed ± statistic for these whole-period means. Chamber readings were repeated
    measurements at one site. In May 2014 the team took soil from the edges and centers
    of the collars at five successive 10-cm depths to 50 cm. Methods describe two
    replicates with soil from three cores per treatment in each replicate. Fluorescein
    released by the soil fluorescein diacetate hydrolysis assay is a broad biochemical
    activity measurement. Table 1 gives mg fluorescein/kg dry soil, numerically equivalent
    to µg/g dry soil. At 0–10 cm the undisturbed, mesh and closed values were 1.12,
    0.84 and 0.38. At 10–20 cm they were 0.89, 0.82 and 0.34. At 40–50 cm they were
    0.73, 0.67 and 0.18. Results describe lower activity in the closed treatment at
    every depth. The table gives neither dispersion nor depth-specific P values. In
    the same three arms at 10–20 cm, Table 1 reports 4.70, 7.23 and 2.65 m of mycorrhizal
    hyphae per g dry soil, respectively. Across depths the table averages were 3.45,
    3.76 and 2.34 m/g, with the minimum in the closed collars. The Results sentence
    about 4.70 and 7.23 calls these values FDA, although their table column and units
    are hyphal length. Another sentence assigns the overall minimum of 2.34 to the
    undisturbed treatment, whereas the table assigns it to the closed collars. The
    numerical contrasts here use the labeled table cells without attaching a pairwise
    P value to hyphal length. Both manipulated collar types were refilled with root-removed
    soil. Wall permeability and water supply differed, and the undisturbed soil retained
    its roots and vegetation. Field efflux measures CO₂ from all sources within each
    chamber. The authors estimated the mycorrhizal respiratory component by subtraction.
    The manipulation did not separately identify every contributor to the measured
    gas or fluorescein release.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bugac-sandy-grassland-soil-root-and-hyphal-exclusion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Sandy grassland collar treatments differed in field efflux and sampled soil
    activity
  description: At Bugac, soil in root-excluding collars with mesh windows had greater
    average field CO₂ efflux than soil in closed collars. At the final harvest, mesh
    soil released more fluorescein in an activity assay at all five depths. The two
    treatments also differed in the measured length of mycorrhizal hyphae at 10–20
    cm.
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
  description: Add measured Bugac collar comparisons, with separate field and postcollection
    evidence and the published sampling limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three earlier graphs and the recent Horqin measurement-type correction.
  - Verify the field collar allocations, six/two/two chamber positions and repeated
    sampling.
  - Use the published soil assay units and labeled Table 1 columns and preserve depth-specific
    exceptions.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- Both manipulated collar types were refilled with root-removed soil. Wall permeability
  and water supply differed, and the undisturbed soil retained its roots and vegetation.
  Field efflux measures CO₂ from all sources within each chamber. The authors estimated
  the mycorrhizal respiratory component by subtraction. The manipulation did not separately
  identify every contributor to the measured gas or fluorescein release.
- In the same three arms at 10–20 cm, Table 1 reports 4.70, 7.23 and 2.65 m of mycorrhizal
  hyphae per g dry soil, respectively. Across depths the table averages were 3.45,
  3.76 and 2.34 m/g, with the minimum in the closed collars. The Results sentence
  about 4.70 and 7.23 calls these values FDA, although their table column and units
  are hyphal length. Another sentence assigns the overall minimum of 2.34 to the undisturbed
  treatment, whereas the table assigns it to the closed collars. The numerical contrasts
  here use the labeled table cells without attaching a pairwise P value to hyphal
  length.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T112043Z-horqin-sandy-soil-hydrolase-function-types
  relationship: follows_up
```
