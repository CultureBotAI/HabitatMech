# Five-year microbial biomass carbon and nitrogen responses in Bulls pasture soil

- Review: 20261219T174343Z-bulls-pasture-soil-microbial-biomass-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:42:07.975434Z
- Finished UTC: 2026-12-19T17:43:43.214432Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ross et al. detected no overall CO₂ treatment effect on microbial biomass carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen showed a weak treatment effect under the authors’ P&lt;0.100 rule. The fifth-year means describe the final year; the tabulated treatment tests span the five years.

## Scope And Provenance

Seasonal samples of the upper 5 cm of grazed pasture soil in the original five-year New Zealand FACE trial.

Selection: Native pasture agricultural soil. The existing Bulls graph uses the exact study, field soil and treated rings.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 03f83b2ef2756f1ea88242a37ac8ab377dcbd6b5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |

## Scientific And Domain Assessments

### Did elevated field CO₂ change soil microbial biomass carbon and nitrogen?

evidence: concern. Targets: habitatmech:GOLD.b43776b642.

Three blocks of two pasture rings at Bulls, New Zealand, supplied three ambient and three daytime CO₂-enriched rings after random assignment within each pair. At each visit, 18 cores from 0–5 cm were composited within a ring. The ring was the independent treatment unit. The seasonal visits, core subsamples and duplicate assays did not increase the number of independently treated rings. Ross et al. detected no overall CO₂ treatment effect on microbial biomass carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen showed a weak treatment effect under the authors’ P&lt;0.100 rule. The fifth-year means describe the final year; the tabulated treatment tests span the five years. Table 1, soil microbial C. In year five the ambient and elevated rings averaged 1040±7 and 1160±52 mg microbial biomass C/kg dry soil, respectively (SEM, three rings per arm). Across all five years, treatment P=0.468, year P=0.004 and treatment-by-year P=0.341. The experiment detected variation among years without a detectable CO₂ treatment effect. The table gives no fifth-year-only treatment test. Table 2 gives the distinct five-year ratio of microbial C to total soil C: 1.9±0.04% in ambient and 2.1±0.06% in enriched rings (treatment P=0.202). Ross et al. accepted P&lt;0.100 because of the small field replication. The N treatment P=0.071 met that criterion and the year effect had P=0.001. On the separate total soil N basis, the five-year mean microbial N percentages in Table 2 were 3.7±0.09% and 4.1±0.18%, respectively (treatment P=0.086).

## Findings

### F1: The Bulls graph omits the dry-soil microbial biomass carbon result and the stated significance threshold

minor / open / confirmed; issue key: bulls-pasture-soil-microbial-biomass-carbon.

Ross et al. detected no overall CO₂ treatment effect on microbial biomass carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen showed a weak treatment effect under the authors’ P&lt;0.100 rule. The fifth-year means describe the final year; the tabulated treatment tests span the five years.

## Recommended Actions And Acceptance Checks

### ACT1

Add the microbial biomass carbon result and clarify the original threshold and normalization for the nitrogen comparison.

- Preserve the existing Bulls measurements, source attestations and four other pasture soil graphs.
- Check the dry-mass and total-C/N denominators, year-five means and SEs, and five-year treatment, year and interaction P values.
- Apply the authors’ P&lt;0.100 convention to biomass N and keep repeated visits and technical subsamples distinct from the ring count.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_land__3b8e1d48.yaml; bulls_pasture_field_co2_and_soil_microbiological_responses | supports | Ross et al. detected no overall CO₂ treatment effect on microbial biomass carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen showed a weak treatment effect under the authors’ P&lt;0.100 rule. The fifth-year means describe the final year; the tabulated treatment tests span the five years. |
| E2 | DOI:10.1023/B:PLSO.0000030188.77365.46; Ross et al., Methods, statistical analysis, Table 1 p. 188, microbial C and N rows, and Table 2 p. 189, microbial C/total C and N/total N | supports | Three blocks of two pasture rings at Bulls, New Zealand, supplied three ambient and three daytime CO₂-enriched rings after random assignment within each pair. At each visit, 18 cores from 0–5 cm were composited within a ring. The ring was the independent treatment unit. The seasonal visits, core subsamples and duplicate assays did not increase the number of independently treated rings. Table 1, soil microbial C. In year five the ambient and elevated rings averaged 1040±7 and 1160±52 mg microbial biomass C/kg dry soil, respectively (SEM, three rings per arm). Across all five years, treatment P=0.468, year P=0.004 and treatment-by-year P=0.341. The experiment detected variation among years without a detectable CO₂ treatment effect. The table gives no fifth-year-only treatment test. Table 2 gives the distinct five-year ratio of microbial C to total soil C: 1.9±0.04% in ambient and 2.1±0.06% in enriched rings (treatment P=0.202). Ross et al. accepted P&lt;0.100 because of the small field replication. The N treatment P=0.071 met that criterion and the year effect had P=0.001. On the separate total soil N basis, the five-year mean microbial N percentages in Table 2 were 3.7±0.09% and 4.1±0.18%, respectively (treatment P=0.086). |

## Limits And Additional Notes

- There were three independent rings per treatment at one pasture. The five-year treatment P values do not test the year-five pair of means.
- Microbial biomass measurements are operational pools. The treatment test does not establish equivalence or a taxon-specific response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T174343Z-bulls-pasture-soil-microbial-biomass-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Five-year microbial biomass carbon and nitrogen responses in Bulls pasture
  soil
started_at: '2026-12-19T17:42:07.975434Z'
finished_at: '2026-12-19T17:43:43.214432Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the tabulated annual means, SEMs and five-year tests
    with the sampling scheme and statistical threshold in the original paper. Rechecked
    the distinct Table 2 ratios, time basis and denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ross et al. detected no overall CO₂ treatment effect on microbial biomass
  carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen
  showed a weak treatment effect under the authors’ P<0.100 rule. The fifth-year means
  describe the final year; the tabulated treatment tests span the five years.
source:
  git_revision: 03f83b2ef2756f1ea88242a37ac8ab377dcbd6b5
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: e5569f9b04fce778c7b41eb1de1c454e106867a8cfbe3e57b3a4125b81bdb632
    role: target
  - path: reviews/structured/20261217T120904Z-bulls-pasture-soil-co2-and-microbial-biomass/review.yaml
    sha256: 830da197b1b8e5cf70d22752bdde208620d131661d01bb171648e9c4651cdb20
    role: context
  - path: reviews/structured/20261219T011935Z-kosiorow-pasture-soil-flooding-and-dissolved-phosphorus/review.yaml
    sha256: 10f49e1172d83fef9ae527ee065c733571351051066f335ba496b95213ecf059
    role: context
targets:
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
scope:
  description: Seasonal samples of the upper 5 cm of grazed pasture soil in the original
    five-year New Zealand FACE trial.
  selection: Native pasture agricultural soil. The existing Bulls graph uses the exact
    study, field soil and treated rings.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b43776b642
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
  locator: bulls_pasture_field_co2_and_soil_microbiological_responses
  summary: Ross et al. detected no overall CO₂ treatment effect on microbial biomass
    carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen
    showed a weak treatment effect under the authors’ P<0.100 rule. The fifth-year
    means describe the final year; the tabulated treatment tests span the five years.
  snapshot_sha256: a0efa1162c419b5a925deefc6778a92dc48b58a1d2bc5800c3d014634d4d87dc
  accessed_at: '2026-12-19T17:43:43.214432Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1023/B:PLSO.0000030188.77365.46
  locator: Ross et al., Methods, statistical analysis, Table 1 p. 188, microbial C
    and N rows, and Table 2 p. 189, microbial C/total C and N/total N
  summary: 'Three blocks of two pasture rings at Bulls, New Zealand, supplied three
    ambient and three daytime CO₂-enriched rings after random assignment within each
    pair. At each visit, 18 cores from 0–5 cm were composited within a ring. The ring
    was the independent treatment unit. The seasonal visits, core subsamples and duplicate
    assays did not increase the number of independently treated rings. Table 1, soil
    microbial C. In year five the ambient and elevated rings averaged 1040±7 and 1160±52
    mg microbial biomass C/kg dry soil, respectively (SEM, three rings per arm). Across
    all five years, treatment P=0.468, year P=0.004 and treatment-by-year P=0.341.
    The experiment detected variation among years without a detectable CO₂ treatment
    effect. The table gives no fifth-year-only treatment test. Table 2 gives the distinct
    five-year ratio of microbial C to total soil C: 1.9±0.04% in ambient and 2.1±0.06%
    in enriched rings (treatment P=0.202). Ross et al. accepted P<0.100 because of
    the small field replication. The N treatment P=0.071 met that criterion and the
    year effect had P=0.001. On the separate total soil N basis, the five-year mean
    microbial N percentages in Table 2 were 3.7±0.09% and 4.1±0.18%, respectively
    (treatment P=0.086).'
  snapshot_sha256: 03a994be00d45d0f6a889e6002a600a83ae5d35f9d50f7e06176580e0ca47ffd
  accessed_at: '2026-12-19T17:43:43.214432Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/bulls-pasture-soil-microbial-biomass-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/bulls-pasture-soil-microbial-biomass-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/bulls-pasture-soil-microbial-biomass-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Did elevated field CO₂ change soil microbial biomass carbon and nitrogen?
  outcome: concern
  summary: 'Three blocks of two pasture rings at Bulls, New Zealand, supplied three
    ambient and three daytime CO₂-enriched rings after random assignment within each
    pair. At each visit, 18 cores from 0–5 cm were composited within a ring. The ring
    was the independent treatment unit. The seasonal visits, core subsamples and duplicate
    assays did not increase the number of independently treated rings. Ross et al.
    detected no overall CO₂ treatment effect on microbial biomass carbon per kilogram
    of dry soil in the five-year trial. Microbial biomass nitrogen showed a weak treatment
    effect under the authors’ P<0.100 rule. The fifth-year means describe the final
    year; the tabulated treatment tests span the five years. Table 1, soil microbial
    C. In year five the ambient and elevated rings averaged 1040±7 and 1160±52 mg
    microbial biomass C/kg dry soil, respectively (SEM, three rings per arm). Across
    all five years, treatment P=0.468, year P=0.004 and treatment-by-year P=0.341.
    The experiment detected variation among years without a detectable CO₂ treatment
    effect. The table gives no fifth-year-only treatment test. Table 2 gives the distinct
    five-year ratio of microbial C to total soil C: 1.9±0.04% in ambient and 2.1±0.06%
    in enriched rings (treatment P=0.202). Ross et al. accepted P<0.100 because of
    the small field replication. The N treatment P=0.071 met that criterion and the
    year effect had P=0.001. On the separate total soil N basis, the five-year mean
    microbial N percentages in Table 2 were 3.7±0.09% and 4.1±0.18%, respectively
    (treatment P=0.086).'
  target_ids:
  - habitatmech:GOLD.b43776b642
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: bulls-pasture-soil-microbial-biomass-carbon
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The Bulls graph omits the dry-soil microbial biomass carbon result and the
    stated significance threshold
  description: Ross et al. detected no overall CO₂ treatment effect on microbial biomass
    carbon per kilogram of dry soil in the five-year trial. Microbial biomass nitrogen
    showed a weak treatment effect under the authors’ P<0.100 rule. The fifth-year
    means describe the final year; the tabulated treatment tests span the five years.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the microbial biomass carbon result and clarify the original threshold
    and normalization for the nitrogen comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing Bulls measurements, source attestations and four other pasture
    soil graphs.
  - Check the dry-mass and total-C/N denominators, year-five means and SEs, and five-year
    treatment, year and interaction P values.
  - Apply the authors’ P<0.100 convention to biomass N and keep repeated visits and
    technical subsamples distinct from the ring count.
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
limitations:
- There were three independent rings per treatment at one pasture. The five-year treatment
  P values do not test the year-five pair of means.
- Microbial biomass measurements are operational pools. The treatment test does not
  establish equivalence or a taxon-specific response.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T120904Z-bulls-pasture-soil-co2-and-microbial-biomass
  relationship: follows_up
```
