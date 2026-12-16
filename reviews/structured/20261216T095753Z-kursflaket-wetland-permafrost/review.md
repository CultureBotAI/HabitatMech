# Ground temperatures and permafrost thickness beneath Kursflaket mire

- Review: 20261216T095753Z-kursflaket-wetland-permafrost
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:54:55.277895Z
- Finished UTC: 2026-12-16T09:57:53.520213Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 3 m depth in the original borehole the fitted third-week-of-September ground-temperature increase over 1980–2002 was 0.4 °C (reported R² = 0.75, p = 0.02). The authors detected no September trend at 5 or 8 m and no May trend at 3 m. At 5 m both new boreholes recorded a mean annual ground temperature of −0.16 °C, with minimum −0.17 °C and maximum −0.14 °C, from 1 May 2008 to 30 April 2009. The two observations come from the same mire site. From the temperature profiles the authors estimated permafrost thickness of approximately 15 m in 1980, 13 m in 2002 and 9 m in 2009. The first two profiles use September readings and the last uses annual means from the replacement boreholes.

## Scope And Provenance

Johansson and colleagues monitored perennially frozen mineral silt beneath a peat plateau at the edge of Kursflaket mire near Abisko in subarctic Sweden. The peat cover was 0.6–0.9 m thick. The mire’s mean active-layer thickness in 2008 was 0.69 m. At one mire site, an original borehole provided hourly readings during one week in May and one in September in sampled years from 1980 to 2002. Two new boreholes at the site recorded twice daily from April 2008. The year-round record used here runs from 1 May 2008 to 30 April 2009.

Selection: The reviewed GOLD wetland-soil permafrost has one parent, permafrost ENVO:00000134. The frozen inventory lists 20 organism assertions and zero study or BioSample assertions at gold.ecosystem:4234. These counts identify the source path and supply no link to the Swedish boreholes. An older curatorial note reports a separate 389-BioSample count; the present inventory does not attach it.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d092784ef | data/habitats/terrestrial/permafrost__b91065f7.yaml | generated | wetland permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6d092784ef | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6d092784ef | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6d092784ef | The native validation passed. |

## Scientific And Domain Assessments

### Permafrost thermal history in the frozen mineral soil below a subarctic peat mire

evidence: supported. Targets: habitatmech:GOLD.6d092784ef.

The deep material is frozen silt beneath peat. Kursflaket soil at 2.75–4.25 m was previously reported to contain over 50% ice at some depths. Contemporary saturation at the exact borehole was unmeasured. At 10 and 13 m, the 2008–2009 annual temperatures were positive and Table 3 identifies the material as outside permafrost. The time series tracks one mire edge. The study did not isolate the contribution of air warming, snow or groundwater. Estimated frozen thickness has a different datum and meaning from displacement of the ground surface. Readings below the base of permafrost fall outside the frozen soil.

## Findings

### F1: A field time series from identified frozen soil beneath a wetland is missing

minor / open / confirmed; issue key: kursflaket-wetland-permafrost.

The reviewed GOLD wetland-soil permafrost has one parent, permafrost ENVO:00000134. The frozen inventory lists 20 organism assertions and zero study or BioSample assertions at gold.ecosystem:4234. These counts identify the source path and supply no link to the Swedish boreholes. An older curatorial note reports a separate 389-BioSample count; the present inventory does not attach it. The prior Barrow low-centered polygon study assayed cumulative carbon dioxide in homogenized, incubated permafrost. Its experimental temperature comparison, citation, graph, event and the resolved hierarchy finding remain distinct from the Kursflaket field observations.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Kursflaket frozen-silt trend, annual temperature and profile-based thickness comparison.

- Verify the mire edge, peat cover and frozen silt at the selected depths, using the original borehole history and the Table 3 deposit.
- Retain all historical graph and history entries. Keep separate the fitted original September trend, later annual temperatures and inferred thickness across differently timed profiles.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/permafrost__b91065f7.yaml; Reviewed GOLD wetland-soil source, identity, original graph and existing events | supports | The reviewed GOLD wetland-soil permafrost has one parent, permafrost ENVO:00000134. The frozen inventory lists 20 organism assertions and zero study or BioSample assertions at gold.ecosystem:4234. These counts identify the source path and supply no link to the Swedish boreholes. An older curatorial note reports a separate 389-BioSample count; the present inventory does not attach it. The prior Barrow low-centered polygon study assayed cumulative carbon dioxide in homogenized, incubated permafrost. Its experimental temperature comparison, citation, graph, event and the resolved hierarchy finding remain distinct from the Kursflaket field observations. |
| E2 | reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml; F3 resolves the variant hierarchy in the retained permafrost source | supports | The prior Barrow low-centered polygon study assayed cumulative carbon dioxide in homogenized, incubated permafrost. Its experimental temperature comparison, citation, graph, event and the resolved hierarchy finding remain distinct from the Kursflaket field observations. |
| E3 | https://doi.org/10.1007/s13280-011-0163-3; Johansson et al. 2011, site description and Methods pp. 559–561, Fig. 4 and Results p. 562, Table 3 and Fig. 5 p. 563 | supports | Johansson and colleagues monitored perennially frozen mineral silt beneath a peat plateau at the edge of Kursflaket mire near Abisko in subarctic Sweden. The peat cover was 0.6–0.9 m thick. The mire’s mean active-layer thickness in 2008 was 0.69 m. At one mire site, an original borehole provided hourly readings during one week in May and one in September in sampled years from 1980 to 2002. Two new boreholes at the site recorded twice daily from April 2008. The year-round record used here runs from 1 May 2008 to 30 April 2009. At 3 m depth in the original borehole the fitted third-week-of-September ground-temperature increase over 1980–2002 was 0.4 °C (reported R² = 0.75, p = 0.02). The authors detected no September trend at 5 or 8 m and no May trend at 3 m. From the temperature profiles the authors estimated permafrost thickness of approximately 15 m in 1980, 13 m in 2002 and 9 m in 2009. The first two profiles use September readings and the last uses annual means from the replacement boreholes. |
| E4 | https://doi.org/10.1594/PANGAEA.811721; PANGAEA Table 3, Kursflaket/KF-1 and Kursflaket/KF-2 at five metres, with below-base comparison in KF-2 | supports | At 5 m both new boreholes recorded a mean annual ground temperature of −0.16 °C, with minimum −0.17 °C and maximum −0.14 °C, from 1 May 2008 to 30 April 2009. The two observations come from the same mire site. The deep material is frozen silt beneath peat. Kursflaket soil at 2.75–4.25 m was previously reported to contain over 50% ice at some depths. Contemporary saturation at the exact borehole was unmeasured. At 10 and 13 m, the 2008–2009 annual temperatures were positive and Table 3 identifies the material as outside permafrost. |

## Limits And Additional Notes

- At one mire site, an original borehole provided hourly readings during one week in May and one in September in sampled years from 1980 to 2002. Two new boreholes at the site recorded twice daily from April 2008. The year-round record used here runs from 1 May 2008 to 30 April 2009.
- The time series tracks one mire edge. The study did not isolate the contribution of air warming, snow or groundwater. Estimated frozen thickness has a different datum and meaning from displacement of the ground surface. Readings below the base of permafrost fall outside the frozen soil.
- The deep material is frozen silt beneath peat. Kursflaket soil at 2.75–4.25 m was previously reported to contain over 50% ice at some depths. Contemporary saturation at the exact borehole was unmeasured. At 10 and 13 m, the 2008–2009 annual temperatures were positive and Table 3 identifies the material as outside permafrost.
- The reviewed GOLD wetland-soil permafrost has one parent, permafrost ENVO:00000134. The frozen inventory lists 20 organism assertions and zero study or BioSample assertions at gold.ecosystem:4234. These counts identify the source path and supply no link to the Swedish boreholes. An older curatorial note reports a separate 389-BioSample count; the present inventory does not attach it.
- The prior Barrow low-centered polygon study assayed cumulative carbon dioxide in homogenized, incubated permafrost. Its experimental temperature comparison, citation, graph, event and the resolved hierarchy finding remain distinct from the Kursflaket field observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T095753Z-kursflaket-wetland-permafrost
kind: record
repository: CultureBotAI/HabitatMech
title: Ground temperatures and permafrost thickness beneath Kursflaket mire
started_at: '2026-12-16T09:54:55.277895Z'
finished_at: '2026-12-16T09:57:53.520213Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Curator read the original site descriptions, Methods, Figures
    4–5 and Table 3, and independently matched both boreholes to the original published
    Table 3 archive. A second reader checked the three measurements, sampling periods
    and material scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 3 m depth in the original borehole the fitted third-week-of-September
  ground-temperature increase over 1980–2002 was 0.4 °C (reported R² = 0.75, p = 0.02).
  The authors detected no September trend at 5 or 8 m and no May trend at 3 m. At
  5 m both new boreholes recorded a mean annual ground temperature of −0.16 °C, with
  minimum −0.17 °C and maximum −0.14 °C, from 1 May 2008 to 30 April 2009. The two
  observations come from the same mire site. From the temperature profiles the authors
  estimated permafrost thickness of approximately 15 m in 1980, 13 m in 2002 and 9
  m in 2009. The first two profiles use September readings and the last uses annual
  means from the replacement boreholes.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__b91065f7.yaml
    sha256: 76853282feec61b90e217043d93fb155c43072e3604448445c4091e0ac82853a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T114424Z-permafrost-variant-citation-hierarchy-audit/review.yaml
    sha256: 8e0c6f9109e48bcd166bca16d42b2de83130d86c23125e2fb791b7a36f9858f0
    role: context
  - path: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
    sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
    role: context
targets:
- target_id: habitatmech:GOLD.6d092784ef
  label: wetland permafrost
  path: data/habitats/terrestrial/permafrost__b91065f7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: Authoritative study graph
scope:
  description: Johansson and colleagues monitored perennially frozen mineral silt
    beneath a peat plateau at the edge of Kursflaket mire near Abisko in subarctic
    Sweden. The peat cover was 0.6–0.9 m thick. The mire’s mean active-layer thickness
    in 2008 was 0.69 m. At one mire site, an original borehole provided hourly readings
    during one week in May and one in September in sampled years from 1980 to 2002.
    Two new boreholes at the site recorded twice daily from April 2008. The year-round
    record used here runs from 1 May 2008 to 30 April 2009.
  selection: The reviewed GOLD wetland-soil permafrost has one parent, permafrost
    ENVO:00000134. The frozen inventory lists 20 organism assertions and zero study
    or BioSample assertions at gold.ecosystem:4234. These counts identify the source
    path and supply no link to the Swedish boreholes. An older curatorial note reports
    a separate 389-BioSample count; the present inventory does not attach it.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d092784ef
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/permafrost__b91065f7.yaml
  locator: Reviewed GOLD wetland-soil source, identity, original graph and existing
    events
  summary: The reviewed GOLD wetland-soil permafrost has one parent, permafrost ENVO:00000134.
    The frozen inventory lists 20 organism assertions and zero study or BioSample
    assertions at gold.ecosystem:4234. These counts identify the source path and supply
    no link to the Swedish boreholes. An older curatorial note reports a separate
    389-BioSample count; the present inventory does not attach it. The prior Barrow
    low-centered polygon study assayed cumulative carbon dioxide in homogenized, incubated
    permafrost. Its experimental temperature comparison, citation, graph, event and
    the resolved hierarchy finding remain distinct from the Kursflaket field observations.
  snapshot_sha256: 76853282feec61b90e217043d93fb155c43072e3604448445c4091e0ac82853a
  accessed_at: '2026-12-16T09:57:53.520213Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T115342Z-permafrost-variants-current-applied-followup/review.yaml
  locator: F3 resolves the variant hierarchy in the retained permafrost source
  summary: The prior Barrow low-centered polygon study assayed cumulative carbon dioxide
    in homogenized, incubated permafrost. Its experimental temperature comparison,
    citation, graph, event and the resolved hierarchy finding remain distinct from
    the Kursflaket field observations.
  snapshot_sha256: 6f217e0d84d2f6df37369d9ae924b685010056dd5651a833def2be23ef560f07
  accessed_at: '2026-12-16T09:57:53.520213Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s13280-011-0163-3
  locator: Johansson et al. 2011, site description and Methods pp. 559–561, Fig. 4
    and Results p. 562, Table 3 and Fig. 5 p. 563
  summary: Johansson and colleagues monitored perennially frozen mineral silt beneath
    a peat plateau at the edge of Kursflaket mire near Abisko in subarctic Sweden.
    The peat cover was 0.6–0.9 m thick. The mire’s mean active-layer thickness in
    2008 was 0.69 m. At one mire site, an original borehole provided hourly readings
    during one week in May and one in September in sampled years from 1980 to 2002.
    Two new boreholes at the site recorded twice daily from April 2008. The year-round
    record used here runs from 1 May 2008 to 30 April 2009. At 3 m depth in the original
    borehole the fitted third-week-of-September ground-temperature increase over 1980–2002
    was 0.4 °C (reported R² = 0.75, p = 0.02). The authors detected no September trend
    at 5 or 8 m and no May trend at 3 m. From the temperature profiles the authors
    estimated permafrost thickness of approximately 15 m in 1980, 13 m in 2002 and
    9 m in 2009. The first two profiles use September readings and the last uses annual
    means from the replacement boreholes.
  snapshot_sha256: 121ad4647f3dc3ae87be085ec5c0f0cb11cd7bf278e8495baaa08fa943c3b921
  accessed_at: '2026-12-16T09:57:53.520213Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.811721
  locator: PANGAEA Table 3, Kursflaket/KF-1 and Kursflaket/KF-2 at five metres, with
    below-base comparison in KF-2
  summary: At 5 m both new boreholes recorded a mean annual ground temperature of
    −0.16 °C, with minimum −0.17 °C and maximum −0.14 °C, from 1 May 2008 to 30 April
    2009. The two observations come from the same mire site. The deep material is
    frozen silt beneath peat. Kursflaket soil at 2.75–4.25 m was previously reported
    to contain over 50% ice at some depths. Contemporary saturation at the exact borehole
    was unmeasured. At 10 and 13 m, the 2008–2009 annual temperatures were positive
    and Table 3 identifies the material as outside permafrost.
  snapshot_sha256: 866200e0bd18a5f1f9d76465841d6a9abc4d44db1f09ce9c31b06e4c6f8b09b9
  accessed_at: '2026-12-16T09:57:53.520213Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__b91065f7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d092784ef
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kursflaket-wetland-permafrost/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d092784ef
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kursflaket-wetland-permafrost/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kursflaket-wetland-permafrost/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d092784ef
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Permafrost thermal history in the frozen mineral soil below a subarctic peat
    mire
  outcome: supported
  summary: The deep material is frozen silt beneath peat. Kursflaket soil at 2.75–4.25
    m was previously reported to contain over 50% ice at some depths. Contemporary
    saturation at the exact borehole was unmeasured. At 10 and 13 m, the 2008–2009
    annual temperatures were positive and Table 3 identifies the material as outside
    permafrost. The time series tracks one mire edge. The study did not isolate the
    contribution of air warming, snow or groundwater. Estimated frozen thickness has
    a different datum and meaning from displacement of the ground surface. Readings
    below the base of permafrost fall outside the frozen soil.
  target_ids:
  - habitatmech:GOLD.6d092784ef
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kursflaket-wetland-permafrost
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field time series from identified frozen soil beneath a wetland is missing
  description: The reviewed GOLD wetland-soil permafrost has one parent, permafrost
    ENVO:00000134. The frozen inventory lists 20 organism assertions and zero study
    or BioSample assertions at gold.ecosystem:4234. These counts identify the source
    path and supply no link to the Swedish boreholes. An older curatorial note reports
    a separate 389-BioSample count; the present inventory does not attach it. The
    prior Barrow low-centered polygon study assayed cumulative carbon dioxide in homogenized,
    incubated permafrost. Its experimental temperature comparison, citation, graph,
    event and the resolved hierarchy finding remain distinct from the Kursflaket field
    observations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.6d092784ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Kursflaket frozen-silt trend, annual temperature and profile-based
    thickness comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the mire edge, peat cover and frozen silt at the selected depths, using
    the original borehole history and the Table 3 deposit.
  - Retain all historical graph and history entries. Keep separate the fitted original
    September trend, later annual temperatures and inferred thickness across differently
    timed profiles.
  target_ids:
  - habitatmech:GOLD.6d092784ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: Authoritative study graph
limitations:
- At one mire site, an original borehole provided hourly readings during one week
  in May and one in September in sampled years from 1980 to 2002. Two new boreholes
  at the site recorded twice daily from April 2008. The year-round record used here
  runs from 1 May 2008 to 30 April 2009.
- The time series tracks one mire edge. The study did not isolate the contribution
  of air warming, snow or groundwater. Estimated frozen thickness has a different
  datum and meaning from displacement of the ground surface. Readings below the base
  of permafrost fall outside the frozen soil.
- The deep material is frozen silt beneath peat. Kursflaket soil at 2.75–4.25 m was
  previously reported to contain over 50% ice at some depths. Contemporary saturation
  at the exact borehole was unmeasured. At 10 and 13 m, the 2008–2009 annual temperatures
  were positive and Table 3 identifies the material as outside permafrost.
- The reviewed GOLD wetland-soil permafrost has one parent, permafrost ENVO:00000134.
  The frozen inventory lists 20 organism assertions and zero study or BioSample assertions
  at gold.ecosystem:4234. These counts identify the source path and supply no link
  to the Swedish boreholes. An older curatorial note reports a separate 389-BioSample
  count; the present inventory does not attach it.
- The prior Barrow low-centered polygon study assayed cumulative carbon dioxide in
  homogenized, incubated permafrost. Its experimental temperature comparison, citation,
  graph, event and the resolved hierarchy finding remain distinct from the Kursflaket
  field observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T115342Z-permafrost-variants-current-applied-followup
  relationship: The prior Barrow low-centered polygon study assayed cumulative carbon
    dioxide in homogenized, incubated permafrost. Its experimental temperature comparison,
    citation, graph, event and the resolved hierarchy finding remain distinct from
    the Kursflaket field observations.
```
