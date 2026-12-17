# Burial of surface organic soil and redistribution of phosphorus in the Lake Okeechobee littoral marsh

- Review: 20261217T004315Z-okeechobee-lakeshore-wetland-soil-tillage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:41:49.395494Z
- Finished UTC: 2026-12-17T00:43:15.099493Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At a Lake Okeechobee littoral marsh exposed by drought, plowing buried most of the organic layer 15–30 cm deep and lowered surface concentrations of total and extractable phosphorus. Intact cores collected after tillage released less dissolved reactive phosphorus when flooded.

## Scope And Provenance

The vegetated northwest littoral marsh by Indian Prairie Canal, exposed during low water in May 2008, and intact cores taken from those treatment plots.

Selection: The study examined organic soil over sand in a lakeshore wetland exposed during drought and normally subject to reflooding. The field sampling depths and the later core assays identify which compartment supplied each result.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e28c0a612258b07bd61eb0d08943d18266e60b7d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |

## Scientific And Domain Assessments

### Surface organic matter burial, depth-specific soil phosphorus and subsequent core flux

evidence: supported. Targets: habitatmech:GOLD.b449dc6329.

Drought exposed the vegetated northwest littoral wetland of Lake Okeechobee. At a 40-acre site by Indian Prairie Canal, investigators compared soil from before and after two plow treatments and sampled a neighboring untreated site. Plowing redistributed organic material from the surface into the sandy subsoil. The depth profiles indicated that most of the buried organic layer was in the 15–30 cm interval. In the surface layer, total phosphorus fell by about 80% and Mehlich-I extractable phosphorus by about 70% after either plowing technique. Total phosphorus at the untreated site resembled the pretreatment values. Investigators measured potential dissolved reactive phosphorus flux from intact cores flooded after collection. Pretreatment cores averaged above 3.5 mg m⁻² d⁻¹. In the first flooding cycle, cores from the two plowed treatments averaged 0.081 mg m⁻² d⁻¹.

## Findings

### F1: Tillage buried organic material and reduced surface phosphorus concentrations in an exposed littoral marsh

minor / open / confirmed; issue key: okeechobee-lakeshore-wetland-soil-tillage.

Drought exposed the vegetated northwest littoral wetland of Lake Okeechobee. At a 40-acre site by Indian Prairie Canal, investigators compared soil from before and after two plow treatments and sampled a neighboring untreated site. Plowing redistributed organic material from the surface into the sandy subsoil. The depth profiles indicated that most of the buried organic layer was in the 15–30 cm interval. In the surface layer, total phosphorus fell by about 80% and Mehlich-I extractable phosphorus by about 70% after either plowing technique. Total phosphorus at the untreated site resembled the pretreatment values. Investigators measured potential dissolved reactive phosphorus flux from intact cores flooded after collection. Pretreatment cores averaged above 3.5 mg m⁻² d⁻¹. In the first flooding cycle, cores from the two plowed treatments averaged 0.081 mg m⁻² d⁻¹.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field effects of plowing on burial and surface phosphorus, with separate evidence for potential flux measured after core collection.

- Confirm the sites were within the seasonally exposed lakeshore wetland.
- Retain distinct depths and distinguish total and extractable phosphorus.
- Represent the post-collection flooding study as an intact-core assay.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_zone.yaml; Native identity and source attestation | supports | The study examined organic soil over sand in a lakeshore wetland exposed during drought and normally subject to reflooding. The field sampling depths and the later core assays identify which compartment supplied each result. |
| E2 | https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf; Project overview and test site, pages 1–2. | supports | Drought exposed the vegetated northwest littoral wetland of Lake Okeechobee. At a 40-acre site by Indian Prairie Canal, investigators compared soil from before and after two plow treatments and sampled a neighboring untreated site. |
| E3 | https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf; Project status, page 2. Composite soil samples in three depth intervals. | supports | Plowing redistributed organic material from the surface into the sandy subsoil. The depth profiles indicated that most of the buried organic layer was in the 15–30 cm interval. |
| E4 | https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf; Project status, page 2. Total and Mehlich-I extractable phosphorus after tillage. | supports | In the surface layer, total phosphorus fell by about 80% and Mehlich-I extractable phosphorus by about 70% after either plowing technique. Total phosphorus at the untreated site resembled the pretreatment values. |
| E5 | https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf; Phosphorus flux study, page 3. Intact-core flooding assays. | supports | Investigators measured potential dissolved reactive phosphorus flux from intact cores flooded after collection. Pretreatment cores averaged above 3.5 mg m⁻² d⁻¹. In the first flooding cycle, cores from the two plowed treatments averaged 0.081 mg m⁻² d⁻¹. |

## Limits And Additional Notes

- The project compared two plow techniques and an adjacent untreated area at one site.
- The first flooding cycle gives a potential flux for the collected cores. The project did not measure a lake-wide flux or establish how long phosphorus would remain buried.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T004315Z-okeechobee-lakeshore-wetland-soil-tillage
kind: record
repository: CultureBotAI/HabitatMech
title: Burial of surface organic soil and redistribution of phosphorus in the Lake
  Okeechobee littoral marsh
started_at: '2026-12-17T00:41:49.395494Z'
finished_at: '2026-12-17T00:43:15.099493Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the South Florida Water Management District's original
    field project report and the 2010 environmental report against the site, plot
    treatments, sampling depths and separate phosphorus flux assays.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At a Lake Okeechobee littoral marsh exposed by drought, plowing buried most
  of the organic layer 15–30 cm deep and lowered surface concentrations of total and
  extractable phosphorus. Intact cores collected after tillage released less dissolved
  reactive phosphorus when flooded.
source:
  git_revision: e28c0a612258b07bd61eb0d08943d18266e60b7d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: 7b688af18eff3eb5c31078853e2212da9c56acc89c2fcab8575231da69508959
    role: target
  - path: reviews/structured/20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus/review.yaml
    sha256: 9c5f11b9a6043beddf72afcb3dc14417af17a6bc84e82873916dd07bb7441da5
    role: context
targets:
- target_id: habitatmech:GOLD.b449dc6329
  label: lakeshore wetland zone soil
  path: data/habitats/terrestrial/wetland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
scope:
  description: The vegetated northwest littoral marsh by Indian Prairie Canal, exposed
    during low water in May 2008, and intact cores taken from those treatment plots.
  selection: The study examined organic soil over sand in a lakeshore wetland exposed
    during drought and normally subject to reflooding. The field sampling depths and
    the later core assays identify which compartment supplied each result.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_zone.yaml
  locator: Native identity and source attestation
  summary: The study examined organic soil over sand in a lakeshore wetland exposed
    during drought and normally subject to reflooding. The field sampling depths and
    the later core assays identify which compartment supplied each result.
  snapshot_sha256: 7b688af18eff3eb5c31078853e2212da9c56acc89c2fcab8575231da69508959
  accessed_at: '2026-12-17T00:43:15.099493Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf
  locator: Project overview and test site, pages 1–2.
  summary: Drought exposed the vegetated northwest littoral wetland of Lake Okeechobee.
    At a 40-acre site by Indian Prairie Canal, investigators compared soil from before
    and after two plow treatments and sampled a neighboring untreated site.
  snapshot_sha256: c2ab25d06bf83f61a3c80cad26eb65eff810a1f824de435ff35a43f73584a20a
  accessed_at: '2026-12-17T00:43:15.099493Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf
  locator: Project status, page 2. Composite soil samples in three depth intervals.
  summary: Plowing redistributed organic material from the surface into the sandy
    subsoil. The depth profiles indicated that most of the buried organic layer was
    in the 15–30 cm interval.
  snapshot_sha256: c2ab25d06bf83f61a3c80cad26eb65eff810a1f824de435ff35a43f73584a20a
  accessed_at: '2026-12-17T00:43:15.099493Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf
  locator: Project status, page 2. Total and Mehlich-I extractable phosphorus after
    tillage.
  summary: In the surface layer, total phosphorus fell by about 80% and Mehlich-I
    extractable phosphorus by about 70% after either plowing technique. Total phosphorus
    at the untreated site resembled the pretreatment values.
  snapshot_sha256: c2ab25d06bf83f61a3c80cad26eb65eff810a1f824de435ff35a43f73584a20a
  accessed_at: '2026-12-17T00:43:15.099493Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.sfwmd.gov/sites/default/files/documents/tillingdiskingprojoverview.pdf
  locator: Phosphorus flux study, page 3. Intact-core flooding assays.
  summary: Investigators measured potential dissolved reactive phosphorus flux from
    intact cores flooded after collection. Pretreatment cores averaged above 3.5 mg
    m⁻² d⁻¹. In the first flooding cycle, cores from the two plowed treatments averaged
    0.081 mg m⁻² d⁻¹.
  snapshot_sha256: c2ab25d06bf83f61a3c80cad26eb65eff810a1f824de435ff35a43f73584a20a
  accessed_at: '2026-12-17T00:43:15.099493Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/okeechobee-lakeshore-wetland-soil-tillage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/okeechobee-lakeshore-wetland-soil-tillage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/okeechobee-lakeshore-wetland-soil-tillage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Surface organic matter burial, depth-specific soil phosphorus and subsequent
    core flux
  outcome: supported
  summary: Drought exposed the vegetated northwest littoral wetland of Lake Okeechobee.
    At a 40-acre site by Indian Prairie Canal, investigators compared soil from before
    and after two plow treatments and sampled a neighboring untreated site. Plowing
    redistributed organic material from the surface into the sandy subsoil. The depth
    profiles indicated that most of the buried organic layer was in the 15–30 cm interval.
    In the surface layer, total phosphorus fell by about 80% and Mehlich-I extractable
    phosphorus by about 70% after either plowing technique. Total phosphorus at the
    untreated site resembled the pretreatment values. Investigators measured potential
    dissolved reactive phosphorus flux from intact cores flooded after collection.
    Pretreatment cores averaged above 3.5 mg m⁻² d⁻¹. In the first flooding cycle,
    cores from the two plowed treatments averaged 0.081 mg m⁻² d⁻¹.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: okeechobee-lakeshore-wetland-soil-tillage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tillage buried organic material and reduced surface phosphorus concentrations
    in an exposed littoral marsh
  description: Drought exposed the vegetated northwest littoral wetland of Lake Okeechobee.
    At a 40-acre site by Indian Prairie Canal, investigators compared soil from before
    and after two plow treatments and sampled a neighboring untreated site. Plowing
    redistributed organic material from the surface into the sandy subsoil. The depth
    profiles indicated that most of the buried organic layer was in the 15–30 cm interval.
    In the surface layer, total phosphorus fell by about 80% and Mehlich-I extractable
    phosphorus by about 70% after either plowing technique. Total phosphorus at the
    untreated site resembled the pretreatment values. Investigators measured potential
    dissolved reactive phosphorus flux from intact cores flooded after collection.
    Pretreatment cores averaged above 3.5 mg m⁻² d⁻¹. In the first flooding cycle,
    cores from the two plowed treatments averaged 0.081 mg m⁻² d⁻¹.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field effects of plowing on burial and surface phosphorus,
    with separate evidence for potential flux measured after core collection.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the sites were within the seasonally exposed lakeshore wetland.
  - Retain distinct depths and distinguish total and extractable phosphorus.
  - Represent the post-collection flooding study as an intact-core assay.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- The project compared two plow techniques and an adjacent untreated area at one site.
- The first flooding cycle gives a potential flux for the collected cores. The project
  did not measure a lake-wide flux or establish how long phosphorus would remain buried.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T092427Z-upper-klamath-lakeshore-soil-phosphorus
  relationship: The Upper Klamath study compared drying and reflooding of marsh soil
    in cores. The Okeechobee project adds direct before-and-after measurements from
    an intervention on exposed wetland soil in the field.
```
