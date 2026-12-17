# Peat carbonate profiles and soil properties in Minnesota calcareous fens

- Review: 20261217T014330Z-minnesota-calcareous-fen-peat-carbonate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:40:40.531722Z
- Finished UTC: 2026-12-17T01:43:30.445440Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Peat cores from six Minnesota River Basin calcareous fens commonly had a carbonate-poor zone between carbonate-rich surface and deeper peat. In a separate Minnesota field survey, selected calcareous fen soils averaged higher carbonate equivalent and organic matter and lower bulk density than selected non-fen wetland soils. Both comparisons describe sampled field conditions.

## Scope And Provenance

Carbonate zonation of peat at groundwater-fed calcareous fens and comparisons of selected fen and non-fen soils in Minnesota.

Selection: The 1998 sites were calcareous spring-seepage peatlands. In the later DNR survey, field descriptions and hydrology identified the calcareous fen settings. Soil samples provide component evidence for this habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000232 | data/habitats/terrestrial/fen.yaml | generated | fen |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000232 | The native validation passed. |
| overlay | passed | True | ENVO:00000232 | The native validation passed. |
| strict | passed | True | ENVO:00000232 | The native validation passed. |

## Scientific And Domain Assessments

### Field peat carbonate zones and measured soil properties of Minnesota calcareous fens

evidence: supported. Targets: ENVO:00000232.

In six Minnesota River Basin calcareous fens fed by spring seepage, most peat cores contained a carbonate-bearing surface zone, a depleted zone below it and a deeper carbonate-bearing zone. In that recurring surface, intervening and lower sequence, mean carbonate contents were 27%, 4% and 42% of dry peat mass, respectively. The authors classified zones using carbonate content: above 10% in the surface and lower zones and at most 10% in the intervening zone. The Minnesota Department of Natural Resources compared soils collected at selected calcareous fen and non-fen wetland sites. Table 4 records muck, marly peat or peat throughout the 49 fen sites assessed there. Table 5 reports laboratory measurements on 27 fen soil samples and 11 non-fen soil samples. Calcium carbonate equivalent averaged 26.98% (SD 23.16%) in 27 fen soils and 9.88% (SD 8.34%) in 11 non-fen wetland soils. Sample ranges overlapped, spanning 1.6–69.0% and 0.6–30.0%, respectively. Bulk density averaged 0.342 g/cm³ (SD 0.133) in 27 fen soil samples and 0.821 g/cm³ (SD 0.391) in 11 non-fen wetland soil samples. Organic matter measured by loss on ignition at 400 °C averaged 37.57% (SD 17.58%) in the 27 fen soil samples and 12.25% (SD 21.38%) in the 11 non-fen wetland soil samples.

## Findings

### F1: The current fen graphs omit field evidence on peat carbonate zonation and soil properties

minor / open / confirmed; issue key: minnesota-calcareous-fen-peat-carbonate.

In six Minnesota River Basin calcareous fens fed by spring seepage, most peat cores contained a carbonate-bearing surface zone, a depleted zone below it and a deeper carbonate-bearing zone. In that recurring surface, intervening and lower sequence, mean carbonate contents were 27%, 4% and 42% of dry peat mass, respectively. The authors classified zones using carbonate content: above 10% in the surface and lower zones and at most 10% in the intervening zone. The Minnesota Department of Natural Resources compared soils collected at selected calcareous fen and non-fen wetland sites. Table 4 records muck, marly peat or peat throughout the 49 fen sites assessed there. Table 5 reports laboratory measurements on 27 fen soil samples and 11 non-fen soil samples. Calcium carbonate equivalent averaged 26.98% (SD 23.16%) in 27 fen soils and 9.88% (SD 8.34%) in 11 non-fen wetland soils. Sample ranges overlapped, spanning 1.6–69.0% and 0.6–30.0%, respectively. Bulk density averaged 0.342 g/cm³ (SD 0.133) in 27 fen soil samples and 0.821 g/cm³ (SD 0.391) in 11 non-fen wetland soil samples. Organic matter measured by loss on ignition at 400 °C averaged 37.57% (SD 17.58%) in the 27 fen soil samples and 12.25% (SD 21.38%) in the 11 non-fen wetland soil samples.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Minnesota calcareous-fen peat profile and wetland soil comparisons with separate study units and field evidence.

- Verify the two existing Loeb graphs, the historical source and ontology context, and all prior event bytes.
- Check field source, dry-mass unit, zone thresholds and reported group means against the original abstract and independent DNR Table 5 rendering.
- Regenerate only the native fen owner and validate its schema, graph evidence and append-only event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fen.yaml; Native identity and source attestation | supports | The 1998 sites were calcareous spring-seepage peatlands. In the later DNR survey, field descriptions and hydrology identified the calcareous fen settings. Soil samples provide component evidence for this habitat. |
| E2 | https://doi.org/10.1023/A:1005905431071; Published primary abstract, six spring-seepage fens and stratigraphy of most cores | supports | In six Minnesota River Basin calcareous fens fed by spring seepage, most peat cores contained a carbonate-bearing surface zone, a depleted zone below it and a deeper carbonate-bearing zone. |
| E3 | https://doi.org/10.1023/A:1005905431071; Published primary abstract, carbonate zone criteria and dry-weight means | supports | In that recurring surface, intervening and lower sequence, mean carbonate contents were 27%, 4% and 42% of dry peat mass, respectively. The authors classified zones using carbonate content: above 10% in the surface and lower zones and at most 10% in the intervening zone. |
| E4 | https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf; Study Methods pp. 8–11, Tables 2–5 pp. 9–15 | supports | The Minnesota Department of Natural Resources compared soils collected at selected calcareous fen and non-fen wetland sites. Table 4 records muck, marly peat or peat throughout the 49 fen sites assessed there. Table 5 reports laboratory measurements on 27 fen soil samples and 11 non-fen soil samples. |
| E5 | https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf; Table 5 p. 15, calcium carbonate equivalent | supports | Calcium carbonate equivalent averaged 26.98% (SD 23.16%) in 27 fen soils and 9.88% (SD 8.34%) in 11 non-fen wetland soils. Sample ranges overlapped, spanning 1.6–69.0% and 0.6–30.0%, respectively. |
| E6 | https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf; Table 5 p. 15, bulk density | supports | Bulk density averaged 0.342 g/cm³ (SD 0.133) in 27 fen soil samples and 0.821 g/cm³ (SD 0.391) in 11 non-fen wetland soil samples. |
| E7 | https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf; Table 5 p. 15, organic matter measured by LOI at 400 °C | supports | Organic matter measured by loss on ignition at 400 °C averaged 37.57% (SD 17.58%) in the 27 fen soil samples and 12.25% (SD 21.38%) in the 11 non-fen wetland soil samples. |

## Limits And Additional Notes

- The 1998 primary article’s published abstract specifies three carbonate-defined zones in most cores from the six-fen study. The accessible abstract gives no zonal thickness, core count per fen, sample count per zone or uncertainty. The proposed water-table control on mineral precipitation and dissolution is an interpretation. The three zone means describe measured composition.
- The 2005 state report included observations of at least one kind from 52 fen sites and 20 comparison wetlands. Field soil descriptions cover 49 fen sites and all 20 comparison wetlands (Table 4). Table 5 comprises 38 selected laboratory soil samples. The report supplies no common sampling depth, random assignment, sample-to-site crosswalk or pairwise significance test for those 38 samples. Some wetland complexes included multiple sampling sites. Site access influenced selection.
- The six-fen profile observations and statewide soil groups are summarized separately. Sampling overlap between the investigations is unspecified. The chemical ranges overlap between wetland groups. No carbonate flux, mineral reaction rate, temporal change or intervention effect follows from these spatial comparisons.
- The sole PREGO taxon occurrence, peatland parent, broad wetland synonym and both Loeb experiments keep their prior scope. These studies add observations of a physical component of confirmed calcareous fens. They do not identify the PREGO organism’s collection site.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T014330Z-minnesota-calcareous-fen-peat-carbonate
kind: record
repository: CultureBotAI/HabitatMech
title: Peat carbonate profiles and soil properties in Minnesota calcareous fens
started_at: '2026-12-17T01:40:40.531722Z'
finished_at: '2026-12-17T01:43:30.445440Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the published six-fen abstract with the USGS-hosted
    original and companion report. Inspected the official 2005 field report, soil
    and site-selection methods, Tables 2–5 and original rendered Table 5. Independent
    readback confirmed group identities, measurements, counts and interpretive limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Peat cores from six Minnesota River Basin calcareous fens commonly had a
  carbonate-poor zone between carbonate-rich surface and deeper peat. In a separate
  Minnesota field survey, selected calcareous fen soils averaged higher carbonate
  equivalent and organic matter and lower bulk density than selected non-fen wetland
  soils. Both comparisons describe sampled field conditions.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/fen.yaml
    sha256: a73d76f85eab58c664e18f0c2926e079f888b6adb045757f33621eba66dec0fc
    role: target
  - path: reviews/structured/20261210T130814Z-fen-parent-and-causal-audit/review.yaml
    sha256: c48dd585cdb14bf321c022408d4147008d9174f29a792aef93abe5682fe9a8d9
    role: context
  - path: reviews/structured/20261212T113547Z-fen-current-graph-and-synonym-followup/review.yaml
    sha256: f115ce9605725e7ea693754b25aa44ffb890035e174133967c4c34a1618cf8f4
    role: context
targets:
- target_id: ENVO:00000232
  label: fen
  path: data/habitats/terrestrial/fen.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Authoritative study graph
scope:
  description: Carbonate zonation of peat at groundwater-fed calcareous fens and comparisons
    of selected fen and non-fen soils in Minnesota.
  selection: The 1998 sites were calcareous spring-seepage peatlands. In the later
    DNR survey, field descriptions and hydrology identified the calcareous fen settings.
    Soil samples provide component evidence for this habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000232
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fen.yaml
  locator: Native identity and source attestation
  summary: The 1998 sites were calcareous spring-seepage peatlands. In the later DNR
    survey, field descriptions and hydrology identified the calcareous fen settings.
    Soil samples provide component evidence for this habitat.
  snapshot_sha256: a73d76f85eab58c664e18f0c2926e079f888b6adb045757f33621eba66dec0fc
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1023/A:1005905431071
  locator: Published primary abstract, six spring-seepage fens and stratigraphy of
    most cores
  summary: In six Minnesota River Basin calcareous fens fed by spring seepage, most
    peat cores contained a carbonate-bearing surface zone, a depleted zone below it
    and a deeper carbonate-bearing zone.
  snapshot_sha256: 780413665664d86c18d78ec510688ff3ff412a25846898b2e19a866364e43111
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1023/A:1005905431071
  locator: Published primary abstract, carbonate zone criteria and dry-weight means
  summary: 'In that recurring surface, intervening and lower sequence, mean carbonate
    contents were 27%, 4% and 42% of dry peat mass, respectively. The authors classified
    zones using carbonate content: above 10% in the surface and lower zones and at
    most 10% in the intervening zone.'
  snapshot_sha256: 780413665664d86c18d78ec510688ff3ff412a25846898b2e19a866364e43111
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf
  locator: Study Methods pp. 8–11, Tables 2–5 pp. 9–15
  summary: The Minnesota Department of Natural Resources compared soils collected
    at selected calcareous fen and non-fen wetland sites. Table 4 records muck, marly
    peat or peat throughout the 49 fen sites assessed there. Table 5 reports laboratory
    measurements on 27 fen soil samples and 11 non-fen soil samples.
  snapshot_sha256: eb7e55688d541bfb9c8c0e4fadee52d7a70656b4896d4f61e004692247debff4
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf
  locator: Table 5 p. 15, calcium carbonate equivalent
  summary: Calcium carbonate equivalent averaged 26.98% (SD 23.16%) in 27 fen soils
    and 9.88% (SD 8.34%) in 11 non-fen wetland soils. Sample ranges overlapped, spanning
    1.6–69.0% and 0.6–30.0%, respectively.
  snapshot_sha256: eb7e55688d541bfb9c8c0e4fadee52d7a70656b4896d4f61e004692247debff4
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf
  locator: Table 5 p. 15, bulk density
  summary: Bulk density averaged 0.342 g/cm³ (SD 0.133) in 27 fen soil samples and
    0.821 g/cm³ (SD 0.391) in 11 non-fen wetland soil samples.
  snapshot_sha256: eb7e55688d541bfb9c8c0e4fadee52d7a70656b4896d4f61e004692247debff4
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://files.dnr.state.mn.us/eco/wetlands/calfen_criteria.pdf
  locator: Table 5 p. 15, organic matter measured by LOI at 400 °C
  summary: Organic matter measured by loss on ignition at 400 °C averaged 37.57% (SD
    17.58%) in the 27 fen soil samples and 12.25% (SD 21.38%) in the 11 non-fen wetland
    soil samples.
  snapshot_sha256: eb7e55688d541bfb9c8c0e4fadee52d7a70656b4896d4f61e004692247debff4
  accessed_at: '2026-12-17T01:43:30.445440Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/fen.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/minnesota-calcareous-fen-peat-carbonate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/minnesota-calcareous-fen-peat-carbonate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/minnesota-calcareous-fen-peat-carbonate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field peat carbonate zones and measured soil properties of Minnesota calcareous
    fens
  outcome: supported
  summary: 'In six Minnesota River Basin calcareous fens fed by spring seepage, most
    peat cores contained a carbonate-bearing surface zone, a depleted zone below it
    and a deeper carbonate-bearing zone. In that recurring surface, intervening and
    lower sequence, mean carbonate contents were 27%, 4% and 42% of dry peat mass,
    respectively. The authors classified zones using carbonate content: above 10%
    in the surface and lower zones and at most 10% in the intervening zone. The Minnesota
    Department of Natural Resources compared soils collected at selected calcareous
    fen and non-fen wetland sites. Table 4 records muck, marly peat or peat throughout
    the 49 fen sites assessed there. Table 5 reports laboratory measurements on 27
    fen soil samples and 11 non-fen soil samples. Calcium carbonate equivalent averaged
    26.98% (SD 23.16%) in 27 fen soils and 9.88% (SD 8.34%) in 11 non-fen wetland
    soils. Sample ranges overlapped, spanning 1.6–69.0% and 0.6–30.0%, respectively.
    Bulk density averaged 0.342 g/cm³ (SD 0.133) in 27 fen soil samples and 0.821
    g/cm³ (SD 0.391) in 11 non-fen wetland soil samples. Organic matter measured by
    loss on ignition at 400 °C averaged 37.57% (SD 17.58%) in the 27 fen soil samples
    and 12.25% (SD 21.38%) in the 11 non-fen wetland soil samples.'
  target_ids:
  - ENVO:00000232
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
  issue_key: minnesota-calcareous-fen-peat-carbonate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The current fen graphs omit field evidence on peat carbonate zonation and
    soil properties
  description: 'In six Minnesota River Basin calcareous fens fed by spring seepage,
    most peat cores contained a carbonate-bearing surface zone, a depleted zone below
    it and a deeper carbonate-bearing zone. In that recurring surface, intervening
    and lower sequence, mean carbonate contents were 27%, 4% and 42% of dry peat mass,
    respectively. The authors classified zones using carbonate content: above 10%
    in the surface and lower zones and at most 10% in the intervening zone. The Minnesota
    Department of Natural Resources compared soils collected at selected calcareous
    fen and non-fen wetland sites. Table 4 records muck, marly peat or peat throughout
    the 49 fen sites assessed there. Table 5 reports laboratory measurements on 27
    fen soil samples and 11 non-fen soil samples. Calcium carbonate equivalent averaged
    26.98% (SD 23.16%) in 27 fen soils and 9.88% (SD 8.34%) in 11 non-fen wetland
    soils. Sample ranges overlapped, spanning 1.6–69.0% and 0.6–30.0%, respectively.
    Bulk density averaged 0.342 g/cm³ (SD 0.133) in 27 fen soil samples and 0.821
    g/cm³ (SD 0.391) in 11 non-fen wetland soil samples. Organic matter measured by
    loss on ignition at 400 °C averaged 37.57% (SD 17.58%) in the 27 fen soil samples
    and 12.25% (SD 21.38%) in the 11 non-fen wetland soil samples.'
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
  - ENVO:00000232
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Minnesota calcareous-fen peat profile and wetland soil comparisons
    with separate study units and field evidence.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the two existing Loeb graphs, the historical source and ontology context,
    and all prior event bytes.
  - Check field source, dry-mass unit, zone thresholds and reported group means against
    the original abstract and independent DNR Table 5 rendering.
  - Regenerate only the native fen owner and validate its schema, graph evidence and
    append-only event.
  target_ids:
  - ENVO:00000232
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Authoritative study graph
limitations:
- The 1998 primary article’s published abstract specifies three carbonate-defined
  zones in most cores from the six-fen study. The accessible abstract gives no zonal
  thickness, core count per fen, sample count per zone or uncertainty. The proposed
  water-table control on mineral precipitation and dissolution is an interpretation.
  The three zone means describe measured composition.
- The 2005 state report included observations of at least one kind from 52 fen sites
  and 20 comparison wetlands. Field soil descriptions cover 49 fen sites and all 20
  comparison wetlands (Table 4). Table 5 comprises 38 selected laboratory soil samples.
  The report supplies no common sampling depth, random assignment, sample-to-site
  crosswalk or pairwise significance test for those 38 samples. Some wetland complexes
  included multiple sampling sites. Site access influenced selection.
- The six-fen profile observations and statewide soil groups are summarized separately.
  Sampling overlap between the investigations is unspecified. The chemical ranges
  overlap between wetland groups. No carbonate flux, mineral reaction rate, temporal
  change or intervention effect follows from these spatial comparisons.
- The sole PREGO taxon occurrence, peatland parent, broad wetland synonym and both
  Loeb experiments keep their prior scope. These studies add observations of a physical
  component of confirmed calcareous fens. They do not identify the PREGO organism’s
  collection site.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T113547Z-fen-current-graph-and-synonym-followup
  relationship: The prior review audits fen identity, historical parent and synonym
    decisions, and two sulfate experiments on floating-fen material. The Minnesota
    field comparisons investigate peat carbonate and physical soil properties.
```
