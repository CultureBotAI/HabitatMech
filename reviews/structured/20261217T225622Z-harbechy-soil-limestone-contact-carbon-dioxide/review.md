# Review the Harbechy soil–limestone carbon dioxide profile

- Review: 20261217T225622Z-harbechy-soil-limestone-contact-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:51:17.344725Z
- Finished UTC: 2026-12-17T22:56:22.239559Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

CO₂ in one Harbechy soil profile rose from about 0.9 vol.% at 0.6 m to 2.9 vol.% at 1.7 m. The deepest measurement, at the soil–limestone contact at 2.5 m, was also about 2.9 vol.%.

## Scope And Provenance

Depth dependence of soil-air carbon dioxide above limestone in a field profile on the Harbechy Plateau.

Selection: Faimon and colleagues followed soil air down to the limestone surface in borehole PS17-01 on the Harbechy Plateau, Moravian Karst, Czech Republic. Figure 9 explicitly identifies the lowest gas measurement, at 2.5 m, with the boundary between basal soil and limestone. The shallower points provide depth comparisons within that profile.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 74a22d62f25fa176e1981cd997c93d408b554b23.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |

## Scientific And Domain Assessments

### Soil-air carbon dioxide above limestone on the Harbechy Plateau

evidence: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Faimon and colleagues followed soil air down to the limestone surface in borehole PS17-01 on the Harbechy Plateau, Moravian Karst, Czech Republic. Figure 9 explicitly identifies the lowest gas measurement, at 2.5 m, with the boundary between basal soil and limestone. The shallower points provide depth comparisons within that profile. The investigators drilled the agricultural soil and underlying loess through to limestone. Figure 9 shows four marked depths in a single profile. The caption gives no collection date, replicate count per depth, dispersion or statistical test. The connecting lines interpolate between measurements. The open symbols in Figure 9 indicate about 0.9 vol.% CO₂ at 0.6 m and 2.0 vol.% at 1.2 m in the overlying loess. Soil air reached about 2.9 vol.% where the basal layer began at 1.7 m. These concentrations are approximate readings of the plotted markers. The two markers at 1.7 m and 2.5 m both indicate about 2.9 vol.% CO₂. The lower one lies at the drawn limestone surface. This gives the two observed endpoints of the 0.8 m basal interval. The authors describe its baseline as 3 vol.% in §5.3. Figure 9 documents one vertical concentration profile. The transition at 1.7 m appears as a change in slope. The space between the basal measurements contains no plotted samples. The profile has no temporal repeats or independently replicated contacts in the figure. Repeated multiwell observations in Figure 6, isotopic comparisons among labeled samples in Figure 7 and the calculated drip-water value of 3.8 vol.% have separate sampling or analytical support. Local microbial CO₂ production, organic-matter transfer and flux into bedrock belong to the proposed explanation. This profile measured gas concentration.

## Findings

### F1: CO₂ increased through the loess and had similar measured values at the two ends of the basal layer

minor / open / confirmed; issue key: harbechy-soil-limestone-contact-carbon-dioxide.

CO₂ in one Harbechy soil profile rose from about 0.9 vol.% at 0.6 m to 2.9 vol.% at 1.7 m. The deepest measurement, at the soil–limestone contact at 2.5 m, was also about 2.9 vol.%.

## Recommended Actions And Acceptance Checks

### ACT1

Record the four marked concentrations and the location of the deepest point at the limestone surface.

- Preserve the GOLD source path, all three earlier studies and their event history.
- Retain the four plotted depths, approximate concentrations and location of the limestone surface.
- Distinguish the single profile from other boreholes, repeated measurements, isotope interpretations and inferred biological sources.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.1d9982b7bf; Native soil–bedrock interface definition, GOLD source and previous studies. | supports | Faimon and colleagues followed soil air down to the limestone surface in borehole PS17-01 on the Harbechy Plateau, Moravian Karst, Czech Republic. Figure 9 explicitly identifies the lowest gas measurement, at 2.5 m, with the boundary between basal soil and limestone. The shallower points provide depth comparisons within that profile. |
| E2 | DOI:10.3390/app15168907; Sections 2, 3.2, 4.2 and caption of Fig. 9. | supports | The investigators drilled the agricultural soil and underlying loess through to limestone. Figure 9 shows four marked depths in a single profile. The caption gives no collection date, replicate count per depth, dispersion or statistical test. The connecting lines interpolate between measurements. |
| E3 | DOI:10.3390/app15168907; Fig. 9, open symbols through the overlying loess. | supports | The open symbols in Figure 9 indicate about 0.9 vol.% CO₂ at 0.6 m and 2.0 vol.% at 1.2 m in the overlying loess. Soil air reached about 2.9 vol.% where the basal layer began at 1.7 m. These concentrations are approximate readings of the plotted markers. |
| E4 | DOI:10.3390/app15168907; Fig. 9, basal interval and limestone surface, and section 5.3. | supports | The two markers at 1.7 m and 2.5 m both indicate about 2.9 vol.% CO₂. The lower one lies at the drawn limestone surface. This gives the two observed endpoints of the 0.8 m basal interval. The authors describe its baseline as 3 vol.% in §5.3. Figure 9 documents one vertical concentration profile. The transition at 1.7 m appears as a change in slope. The space between the basal measurements contains no plotted samples. The profile has no temporal repeats or independently replicated contacts in the figure. Repeated multiwell observations in Figure 6, isotopic comparisons among labeled samples in Figure 7 and the calculated drip-water value of 3.8 vol.% have separate sampling or analytical support. Local microbial CO₂ production, organic-matter transfer and flux into bedrock belong to the proposed explanation. This profile measured gas concentration. |

## Limits And Additional Notes

- Figure 9 documents one vertical concentration profile. The transition at 1.7 m appears as a change in slope. The space between the basal measurements contains no plotted samples. The profile has no temporal repeats or independently replicated contacts in the figure. Repeated multiwell observations in Figure 6, isotopic comparisons among labeled samples in Figure 7 and the calculated drip-water value of 3.8 vol.% have separate sampling or analytical support. Local microbial CO₂ production, organic-matter transfer and flux into bedrock belong to the proposed explanation. This profile measured gas concentration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T225622Z-harbechy-soil-limestone-contact-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Harbechy soil–limestone carbon dioxide profile
started_at: '2026-12-17T22:51:17.344725Z'
finished_at: '2026-12-17T22:56:22.239559Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the primary article, matched the four plotted gas concentrations
    to their depths and stratigraphy, checked the well identifiers with a second reader
    and verified the frozen GOLD identity against the three native studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: CO₂ in one Harbechy soil profile rose from about 0.9 vol.% at 0.6 m to 2.9
  vol.% at 1.7 m. The deepest measurement, at the soil–limestone contact at 2.5 m,
  was also about 2.9 vol.%.
source:
  git_revision: 74a22d62f25fa176e1981cd997c93d408b554b23
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_bedrock_interface.yaml
    sha256: fb40c67f9d08cb5626f2cb96cb0791fa72dca1ab5ba193f711885d19852670f2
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
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: 03fc06493d78d4b8c7726b6ef03e63af627be1e6e9e338933a9a551e0c6f5add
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
  - path: reviews/structured/20261217T032624Z-coos-bay-soil-bedrock-stormflow/review.yaml
    sha256: bf324ad15d34305541dbdc7d143939aa163c659365d9c503877a6acb5c637240
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  label: soil-bedrock interface
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
scope:
  description: Depth dependence of soil-air carbon dioxide above limestone in a field
    profile on the Harbechy Plateau.
  selection: Faimon and colleagues followed soil air down to the limestone surface
    in borehole PS17-01 on the Harbechy Plateau, Moravian Karst, Czech Republic. Figure
    9 explicitly identifies the lowest gas measurement, at 2.5 m, with the boundary
    between basal soil and limestone. The shallower points provide depth comparisons
    within that profile.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.1d9982b7bf
  locator: Native soil–bedrock interface definition, GOLD source and previous studies.
  summary: Faimon and colleagues followed soil air down to the limestone surface in
    borehole PS17-01 on the Harbechy Plateau, Moravian Karst, Czech Republic. Figure
    9 explicitly identifies the lowest gas measurement, at 2.5 m, with the boundary
    between basal soil and limestone. The shallower points provide depth comparisons
    within that profile.
  snapshot_sha256: 03fc06493d78d4b8c7726b6ef03e63af627be1e6e9e338933a9a551e0c6f5add
  accessed_at: '2026-12-17T22:56:22.239559Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/app15168907
  locator: Sections 2, 3.2, 4.2 and caption of Fig. 9.
  summary: The investigators drilled the agricultural soil and underlying loess through
    to limestone. Figure 9 shows four marked depths in a single profile. The caption
    gives no collection date, replicate count per depth, dispersion or statistical
    test. The connecting lines interpolate between measurements.
  snapshot_sha256: 45d2bd5b1e83e72ddf906cb31734a3b27e321a87b32f4e005a2e06fee64e3f96
  accessed_at: '2026-12-17T22:56:22.239559Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/app15168907
  locator: Fig. 9, open symbols through the overlying loess.
  summary: The open symbols in Figure 9 indicate about 0.9 vol.% CO₂ at 0.6 m and
    2.0 vol.% at 1.2 m in the overlying loess. Soil air reached about 2.9 vol.% where
    the basal layer began at 1.7 m. These concentrations are approximate readings
    of the plotted markers.
  snapshot_sha256: b525e6d3acdfe4405eb1e791acf624337ff1876c8f0e505167d2c9eb0112880a
  accessed_at: '2026-12-17T22:56:22.239559Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3390/app15168907
  locator: Fig. 9, basal interval and limestone surface, and section 5.3.
  summary: The two markers at 1.7 m and 2.5 m both indicate about 2.9 vol.% CO₂. The
    lower one lies at the drawn limestone surface. This gives the two observed endpoints
    of the 0.8 m basal interval. The authors describe its baseline as 3 vol.% in §5.3.
    Figure 9 documents one vertical concentration profile. The transition at 1.7 m
    appears as a change in slope. The space between the basal measurements contains
    no plotted samples. The profile has no temporal repeats or independently replicated
    contacts in the figure. Repeated multiwell observations in Figure 6, isotopic
    comparisons among labeled samples in Figure 7 and the calculated drip-water value
    of 3.8 vol.% have separate sampling or analytical support. Local microbial CO₂
    production, organic-matter transfer and flux into bedrock belong to the proposed
    explanation. This profile measured gas concentration.
  snapshot_sha256: 21d41eafe2164b1fee152d05792a5bcf4ab1b7c001883b03f13b2abba45d17ea
  accessed_at: '2026-12-17T22:56:22.239559Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/harbechy-soil-limestone-contact-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/harbechy-soil-limestone-contact-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/harbechy-soil-limestone-contact-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil-air carbon dioxide above limestone on the Harbechy Plateau
  outcome: supported
  summary: Faimon and colleagues followed soil air down to the limestone surface in
    borehole PS17-01 on the Harbechy Plateau, Moravian Karst, Czech Republic. Figure
    9 explicitly identifies the lowest gas measurement, at 2.5 m, with the boundary
    between basal soil and limestone. The shallower points provide depth comparisons
    within that profile. The investigators drilled the agricultural soil and underlying
    loess through to limestone. Figure 9 shows four marked depths in a single profile.
    The caption gives no collection date, replicate count per depth, dispersion or
    statistical test. The connecting lines interpolate between measurements. The open
    symbols in Figure 9 indicate about 0.9 vol.% CO₂ at 0.6 m and 2.0 vol.% at 1.2
    m in the overlying loess. Soil air reached about 2.9 vol.% where the basal layer
    began at 1.7 m. These concentrations are approximate readings of the plotted markers.
    The two markers at 1.7 m and 2.5 m both indicate about 2.9 vol.% CO₂. The lower
    one lies at the drawn limestone surface. This gives the two observed endpoints
    of the 0.8 m basal interval. The authors describe its baseline as 3 vol.% in §5.3.
    Figure 9 documents one vertical concentration profile. The transition at 1.7 m
    appears as a change in slope. The space between the basal measurements contains
    no plotted samples. The profile has no temporal repeats or independently replicated
    contacts in the figure. Repeated multiwell observations in Figure 6, isotopic
    comparisons among labeled samples in Figure 7 and the calculated drip-water value
    of 3.8 vol.% have separate sampling or analytical support. Local microbial CO₂
    production, organic-matter transfer and flux into bedrock belong to the proposed
    explanation. This profile measured gas concentration.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: harbechy-soil-limestone-contact-carbon-dioxide
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: CO₂ increased through the loess and had similar measured values at the two
    ends of the basal layer
  description: CO₂ in one Harbechy soil profile rose from about 0.9 vol.% at 0.6 m
    to 2.9 vol.% at 1.7 m. The deepest measurement, at the soil–limestone contact
    at 2.5 m, was also about 2.9 vol.%.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the four marked concentrations and the location of the deepest
    point at the limestone surface.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the GOLD source path, all three earlier studies and their event history.
  - Retain the four plotted depths, approximate concentrations and location of the
    limestone surface.
  - Distinguish the single profile from other boreholes, repeated measurements, isotope
    interpretations and inferred biological sources.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
limitations:
- Figure 9 documents one vertical concentration profile. The transition at 1.7 m appears
  as a change in slope. The space between the basal measurements contains no plotted
  samples. The profile has no temporal repeats or independently replicated contacts
  in the figure. Repeated multiwell observations in Figure 6, isotopic comparisons
  among labeled samples in Figure 7 and the calculated drip-water value of 3.8 vol.%
  have separate sampling or analytical support. Local microbial CO₂ production, organic-matter
  transfer and flux into bedrock belong to the proposed explanation. This profile
  measured gas concentration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T032624Z-coos-bay-soil-bedrock-stormflow
  relationship: follows_up
```
