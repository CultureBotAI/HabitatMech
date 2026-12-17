# Review root exclusion and shelterwood effects on sandy forest soil respiration

- Review: 20261217T113724Z-dutch-pine-sandy-forest-soil-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:35:46.588982Z
- Finished UTC: 2026-12-17T11:37:24.022532Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Root-excluded soil released less CO₂ on average than untrenched soil in unharvested and shelterwood stands at all three Dutch sites. The shelterwood comparison in root-excluded soil varied among sites.

## Scope And Provenance

Assess a field comparison of CO₂ release from root-excluded and intact forest soil under two canopy treatments.

Selection: The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Sand &gt; Forest soil identifies forest soil of sandy texture and reports two organism assertions. The three Dutch plots with an unharvested comparison occupy documented sandy soils. Existing studies concern cellulose addition to longleaf-pine soil and soil density under machinery at Putte.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 845c561910d2ff9396d97e0e18856d5930b4e4c6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.81558d23af | data/habitats/terrestrial/forest_soil__f4b7712d.yaml | generated | sandy forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |

## Scientific And Domain Assessments

### Root exclusion and shelterwood harvest in sandy Scots pine forest soils

evidence: supported. Targets: habitatmech:GOLD.81558d23af.

Lehtonen and colleagues followed 2019 forest-management treatments in Scots pine on sandy soils at Kroondomein, National Park Hoge Veluwe and Zwolse Bos. The soil-respiration archive dates felling to February–March 2019 and identifies approximately 76–83% basal-area removal in the shelterwood plots. D4.1, an earlier project protocol, gives 2018. Nearby control stands had no harvest. These are three forest sites with one identified control and one shelterwood area per site. The field team measured surface CO₂ flux in root-exclusion and untrenched areas using a portable chamber. The 2023 records distinguish four fixed trenched and six fixed untrenched measurement points in each selected stand. Repeat visits sample the same areas. Root exclusion reduces the contribution from living tree roots, but other live roots, fungal hyphae and decomposition of severed roots can contribute to the measured flux. The archive does not identify a microorganism-specific rate, a randomized allocation or an instantaneous fraction of flux from microbes. We selected calendar 2023, the complete middle year of the measurement series, and compared survey dates with measurements from all ten points in both the control and shelterwood area at a given site. Rates were averaged over points within each root treatment and date, then over dates within each site. This yielded 6 matched dates at Kroondomein, 21 at Hoge Veluwe and 23 at Zwolse Bos. The values are means of survey measurements in g CO₂ m⁻² h⁻¹. They do not estimate annual cumulative emissions. At Kroondomein, Hoge Veluwe and Zwolse Bos, respectively, mean CO₂ flux in root-excluded points of unharvested versus shelterwood soil was 0.647 versus 0.897, 0.578 versus 0.628 and 0.616 versus 0.570 g CO₂ m⁻² h⁻¹. On those same dates, means at untrenched points in the two management areas were 1.034 versus 1.036, 0.719 versus 0.733 and 0.775 versus 0.706. The shelterwood comparison changed direction among sites. Mean CO₂ flux was lower at trenched points in each of the six stands. At the unharvested sites in the order Kroondomein, Hoge Veluwe and Zwolse Bos, untrenched and trenched means were 1.034 and 0.647, 0.719 and 0.578, and 0.775 and 0.616 g CO₂ m⁻² h⁻¹. In the shelterwood areas they were 1.036 and 0.897, 0.733 and 0.628, and 0.706 and 0.570. These within-site differences are descriptive. Points and dates are subsamples of their field treatment areas.

## Findings

### F1: The sandy forest soil record lacks the field comparison of root exclusion and canopy harvest on soil CO₂ release

minor / open / confirmed; issue key: dutch-pine-sandy-forest-soil-respiration.

Root-excluded soil released less CO₂ on average than untrenched soil in unharvested and shelterwood stands at all three Dutch sites. The shelterwood comparison in root-excluded soil varied among sites.

## Recommended Actions And Acceptance Checks

### ACT1

Add the HoliSoils Dutch field respiration study to sandy forest soil.

- Preserve both prior studies, the reviewed GOLD identity, and its two organism assertions.
- Keep fluxes at root-excluded and untrenched locations separate, and compare canopy treatments on the same dates.
- Report the different direction at Zwolse Bos and distinguish point repeats from site replication.
- Record the compartment as soil surface efflux and preserve limits on source attribution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.81558d23af; Native habitat, exact soil texture, source definition, and earlier graphs. | supports | The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Sand &gt; Forest soil identifies forest soil of sandy texture and reports two organism assertions. The three Dutch plots with an unharvested comparison occupy documented sandy soils. Existing studies concern cellulose addition to longleaf-pine soil and soil density under machinery at Putte. |
| E2 | https://doi.org/10.5281/zenodo.17519671; Dataset Netherlands description, data-structure table, dated field measurements for 2023. | supports | Lehtonen and colleagues followed 2019 forest-management treatments in Scots pine on sandy soils at Kroondomein, National Park Hoge Veluwe and Zwolse Bos. The soil-respiration archive dates felling to February–March 2019 and identifies approximately 76–83% basal-area removal in the shelterwood plots. D4.1, an earlier project protocol, gives 2018. Nearby control stands had no harvest. These are three forest sites with one identified control and one shelterwood area per site. At Kroondomein, Hoge Veluwe and Zwolse Bos, respectively, mean CO₂ flux in root-excluded points of unharvested versus shelterwood soil was 0.647 versus 0.897, 0.578 versus 0.628 and 0.616 versus 0.570 g CO₂ m⁻² h⁻¹. On those same dates, means at untrenched points in the two management areas were 1.034 versus 1.036, 0.719 versus 0.733 and 0.775 versus 0.706. The shelterwood comparison changed direction among sites. |
| E3 | https://doi.org/10.5281/zenodo.17519671; Soil respiration CSV, site, treatment, date, point, trenched and flux fields. | supports | Mean CO₂ flux was lower at trenched points in each of the six stands. At the unharvested sites in the order Kroondomein, Hoge Veluwe and Zwolse Bos, untrenched and trenched means were 1.034 and 0.647, 0.719 and 0.578, and 0.775 and 0.616 g CO₂ m⁻² h⁻¹. In the shelterwood areas they were 1.036 and 0.897, 0.733 and 0.628, and 0.706 and 0.570. These within-site differences are descriptive. Points and dates are subsamples of their field treatment areas. We selected calendar 2023, the complete middle year of the measurement series, and compared survey dates with measurements from all ten points in both the control and shelterwood area at a given site. Rates were averaged over points within each root treatment and date, then over dates within each site. This yielded 6 matched dates at Kroondomein, 21 at Hoge Veluwe and 23 at Zwolse Bos. The values are means of survey measurements in g CO₂ m⁻² h⁻¹. They do not estimate annual cumulative emissions. |
| E4 | 20261216T023824Z-putte-sandy-forest-soil; Putte sandy-forest wheel-traffic field study. | supports | The earlier Putte study measured traffic effects on soil density. The Dutch archive adds separately measured root-excluded and untrenched field fluxes across two stand treatments. |

## Limits And Additional Notes

- The field team measured surface CO₂ flux in root-exclusion and untrenched areas using a portable chamber. The 2023 records distinguish four fixed trenched and six fixed untrenched measurement points in each selected stand. Repeat visits sample the same areas. Root exclusion reduces the contribution from living tree roots, but other live roots, fungal hyphae and decomposition of severed roots can contribute to the measured flux. The archive does not identify a microorganism-specific rate, a randomized allocation or an instantaneous fraction of flux from microbes.
- We selected calendar 2023, the complete middle year of the measurement series, and compared survey dates with measurements from all ten points in both the control and shelterwood area at a given site. Rates were averaged over points within each root treatment and date, then over dates within each site. This yielded 6 matched dates at Kroondomein, 21 at Hoge Veluwe and 23 at Zwolse Bos. The values are means of survey measurements in g CO₂ m⁻² h⁻¹. They do not estimate annual cumulative emissions.
- The earlier Putte study measured traffic effects on soil density. The Dutch archive adds separately measured root-excluded and untrenched field fluxes across two stand treatments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T113724Z-dutch-pine-sandy-forest-soil-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review root exclusion and shelterwood effects on sandy forest soil respiration
started_at: '2026-12-17T11:35:46.588982Z'
finished_at: '2026-12-17T11:37:24.022532Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the dated original flux measurements with the metadata
    and sampling-point roster, checked both deposited file checksums and recomputed
    all site summaries from matched dates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Root-excluded soil released less CO₂ on average than untrenched soil in unharvested
  and shelterwood stands at all three Dutch sites. The shelterwood comparison in root-excluded
  soil varied among sites.
source:
  git_revision: 845c561910d2ff9396d97e0e18856d5930b4e4c6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    sha256: 8dce346fd54cdb2d4cac9b2bf56780d28252dbfff6286bf992d09541895a6c3b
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
  - path: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
    sha256: 0f145b5381dc3c728e863ba7064d656d4434c7abd7845eec259a2c868e26d4ba
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T023824Z-putte-sandy-forest-soil/review.yaml
    sha256: 570851c9214ec49255b4806429e43cdb053a5298c4f34d8b2114280be8980f9f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.81558d23af
  label: sandy forest soil
  path: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
scope:
  description: Assess a field comparison of CO₂ release from root-excluded and intact
    forest soil under two canopy treatments.
  selection: The native GOLD path Environmental > Terrestrial > Soil > Sand > Forest
    soil identifies forest soil of sandy texture and reports two organism assertions.
    The three Dutch plots with an unharvested comparison occupy documented sandy soils.
    Existing studies concern cellulose addition to longleaf-pine soil and soil density
    under machinery at Putte.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.81558d23af
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.81558d23af
  locator: Native habitat, exact soil texture, source definition, and earlier graphs.
  summary: The native GOLD path Environmental > Terrestrial > Soil > Sand > Forest
    soil identifies forest soil of sandy texture and reports two organism assertions.
    The three Dutch plots with an unharvested comparison occupy documented sandy soils.
    Existing studies concern cellulose addition to longleaf-pine soil and soil density
    under machinery at Putte.
  snapshot_sha256: 0f145b5381dc3c728e863ba7064d656d4434c7abd7845eec259a2c868e26d4ba
  accessed_at: '2026-12-17T11:37:24.022532Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.17519671
  locator: Dataset Netherlands description, data-structure table, dated field measurements
    for 2023.
  summary: Lehtonen and colleagues followed 2019 forest-management treatments in Scots
    pine on sandy soils at Kroondomein, National Park Hoge Veluwe and Zwolse Bos.
    The soil-respiration archive dates felling to February–March 2019 and identifies
    approximately 76–83% basal-area removal in the shelterwood plots. D4.1, an earlier
    project protocol, gives 2018. Nearby control stands had no harvest. These are
    three forest sites with one identified control and one shelterwood area per site.
    At Kroondomein, Hoge Veluwe and Zwolse Bos, respectively, mean CO₂ flux in root-excluded
    points of unharvested versus shelterwood soil was 0.647 versus 0.897, 0.578 versus
    0.628 and 0.616 versus 0.570 g CO₂ m⁻² h⁻¹. On those same dates, means at untrenched
    points in the two management areas were 1.034 versus 1.036, 0.719 versus 0.733
    and 0.775 versus 0.706. The shelterwood comparison changed direction among sites.
  snapshot_sha256: 4eb20d038b44d71eadc2a269b3c5ce09c3bfd428871b15e464ac6caab4c4a76e
  accessed_at: '2026-12-17T11:37:24.022532Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.17519671
  locator: Soil respiration CSV, site, treatment, date, point, trenched and flux fields.
  summary: Mean CO₂ flux was lower at trenched points in each of the six stands. At
    the unharvested sites in the order Kroondomein, Hoge Veluwe and Zwolse Bos, untrenched
    and trenched means were 1.034 and 0.647, 0.719 and 0.578, and 0.775 and 0.616
    g CO₂ m⁻² h⁻¹. In the shelterwood areas they were 1.036 and 0.897, 0.733 and 0.628,
    and 0.706 and 0.570. These within-site differences are descriptive. Points and
    dates are subsamples of their field treatment areas. We selected calendar 2023,
    the complete middle year of the measurement series, and compared survey dates
    with measurements from all ten points in both the control and shelterwood area
    at a given site. Rates were averaged over points within each root treatment and
    date, then over dates within each site. This yielded 6 matched dates at Kroondomein,
    21 at Hoge Veluwe and 23 at Zwolse Bos. The values are means of survey measurements
    in g CO₂ m⁻² h⁻¹. They do not estimate annual cumulative emissions.
  snapshot_sha256: 688217335ba0cc18329bd513dd7cf199bf6fb219db6e22fa6495566d2b66ecc0
  accessed_at: '2026-12-17T11:37:24.022532Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T023824Z-putte-sandy-forest-soil
  locator: Putte sandy-forest wheel-traffic field study.
  summary: The earlier Putte study measured traffic effects on soil density. The Dutch
    archive adds separately measured root-excluded and untrenched field fluxes across
    two stand treatments.
  snapshot_sha256: 570851c9214ec49255b4806429e43cdb053a5298c4f34d8b2114280be8980f9f
  accessed_at: '2026-12-17T11:37:24.022532Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dutch-pine-sandy-forest-soil-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dutch-pine-sandy-forest-soil-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/dutch-pine-sandy-forest-soil-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Root exclusion and shelterwood harvest in sandy Scots pine forest soils
  outcome: supported
  summary: Lehtonen and colleagues followed 2019 forest-management treatments in Scots
    pine on sandy soils at Kroondomein, National Park Hoge Veluwe and Zwolse Bos.
    The soil-respiration archive dates felling to February–March 2019 and identifies
    approximately 76–83% basal-area removal in the shelterwood plots. D4.1, an earlier
    project protocol, gives 2018. Nearby control stands had no harvest. These are
    three forest sites with one identified control and one shelterwood area per site.
    The field team measured surface CO₂ flux in root-exclusion and untrenched areas
    using a portable chamber. The 2023 records distinguish four fixed trenched and
    six fixed untrenched measurement points in each selected stand. Repeat visits
    sample the same areas. Root exclusion reduces the contribution from living tree
    roots, but other live roots, fungal hyphae and decomposition of severed roots
    can contribute to the measured flux. The archive does not identify a microorganism-specific
    rate, a randomized allocation or an instantaneous fraction of flux from microbes.
    We selected calendar 2023, the complete middle year of the measurement series,
    and compared survey dates with measurements from all ten points in both the control
    and shelterwood area at a given site. Rates were averaged over points within each
    root treatment and date, then over dates within each site. This yielded 6 matched
    dates at Kroondomein, 21 at Hoge Veluwe and 23 at Zwolse Bos. The values are means
    of survey measurements in g CO₂ m⁻² h⁻¹. They do not estimate annual cumulative
    emissions. At Kroondomein, Hoge Veluwe and Zwolse Bos, respectively, mean CO₂
    flux in root-excluded points of unharvested versus shelterwood soil was 0.647
    versus 0.897, 0.578 versus 0.628 and 0.616 versus 0.570 g CO₂ m⁻² h⁻¹. On those
    same dates, means at untrenched points in the two management areas were 1.034
    versus 1.036, 0.719 versus 0.733 and 0.775 versus 0.706. The shelterwood comparison
    changed direction among sites. Mean CO₂ flux was lower at trenched points in each
    of the six stands. At the unharvested sites in the order Kroondomein, Hoge Veluwe
    and Zwolse Bos, untrenched and trenched means were 1.034 and 0.647, 0.719 and
    0.578, and 0.775 and 0.616 g CO₂ m⁻² h⁻¹. In the shelterwood areas they were 1.036
    and 0.897, 0.733 and 0.628, and 0.706 and 0.570. These within-site differences
    are descriptive. Points and dates are subsamples of their field treatment areas.
  target_ids:
  - habitatmech:GOLD.81558d23af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: dutch-pine-sandy-forest-soil-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sandy forest soil record lacks the field comparison of root exclusion
    and canopy harvest on soil CO₂ release
  description: Root-excluded soil released less CO₂ on average than untrenched soil
    in unharvested and shelterwood stands at all three Dutch sites. The shelterwood
    comparison in root-excluded soil varied among sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.81558d23af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the HoliSoils Dutch field respiration study to sandy forest soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both prior studies, the reviewed GOLD identity, and its two organism
    assertions.
  - Keep fluxes at root-excluded and untrenched locations separate, and compare canopy
    treatments on the same dates.
  - Report the different direction at Zwolse Bos and distinguish point repeats from
    site replication.
  - Record the compartment as soil surface efflux and preserve limits on source attribution.
  target_ids:
  - habitatmech:GOLD.81558d23af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
limitations:
- The field team measured surface CO₂ flux in root-exclusion and untrenched areas
  using a portable chamber. The 2023 records distinguish four fixed trenched and six
  fixed untrenched measurement points in each selected stand. Repeat visits sample
  the same areas. Root exclusion reduces the contribution from living tree roots,
  but other live roots, fungal hyphae and decomposition of severed roots can contribute
  to the measured flux. The archive does not identify a microorganism-specific rate,
  a randomized allocation or an instantaneous fraction of flux from microbes.
- We selected calendar 2023, the complete middle year of the measurement series, and
  compared survey dates with measurements from all ten points in both the control
  and shelterwood area at a given site. Rates were averaged over points within each
  root treatment and date, then over dates within each site. This yielded 6 matched
  dates at Kroondomein, 21 at Hoge Veluwe and 23 at Zwolse Bos. The values are means
  of survey measurements in g CO₂ m⁻² h⁻¹. They do not estimate annual cumulative
  emissions.
- The earlier Putte study measured traffic effects on soil density. The Dutch archive
  adds separately measured root-excluded and untrenched field fluxes across two stand
  treatments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T023824Z-putte-sandy-forest-soil
  relationship: The earlier Putte study measured traffic effects on soil density.
    The Dutch archive adds separately measured root-excluded and untrenched field
    fluxes across two stand treatments.
```
