# Carbon isotope partitioning in continuous-flow chemostats

- Review: 20261217T141909Z-continuous-culture-carbon-isotope-discrimination
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:17:52.266294Z
- Finished UTC: 2026-12-17T14:19:09.904807Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Biomass was depleted in ¹³C relative to the cellobiose feed, and respiratory carbon dioxide was further depleted relative to biomass. Both measured product pools had higher δ¹³C at higher reactor temperatures and lower δ¹³C at lower carbon supply.

## Scope And Provenance

One strain in continuous-flow laboratory reactors, with carbon isotope measurements at steady state.

Selection: The source experiment used continuous medium supply and withdrawal. The GOLD path has one independent organism accession for a stirred agricultural biogas reactor. Its historical feeding schedule is unspecified.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.deb06c4e48 | data/habitats/engineered/continuous_culture.yaml | generated | continuous culture bioreactor |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.deb06c4e48 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.deb06c4e48 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.deb06c4e48 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon isotope composition across feed, biomass and respiratory carbon dioxide

evidence: supported. Targets: habitatmech:GOLD.deb06c4e48.

Min and colleagues measured the carbon isotope composition of supplied cellobiose, microbial biomass and respired carbon dioxide in continuous-flow chemostats containing a single Pseudomonas fluorescens strain. Carbon availability and reactor temperature varied across runs. At both carbon supplies, biomass had a more negative carbon isotope composition (δ¹³C) than the supplied cellobiose. Respired carbon dioxide had a more negative δ¹³C than biomass. These are measured differences among carbon pools. Across the two carbon supplies, δ¹³C of both biomass and respired carbon dioxide increased with reactor temperature. The fitted common slope was 0.23‰ per °C (p = 0.007). The lower cellobiose supply yielded more negative δ¹³C in biomass and respired carbon dioxide than the higher supply. The model reported a carbon-availability effect (p &lt; 0.001).

## Findings

### F1: Continuous-flow reactor measurements distinguish input, biomass and respiratory carbon pools

minor / open / confirmed; issue key: continuous-culture-carbon-isotope-discrimination.

Min and colleagues measured the carbon isotope composition of supplied cellobiose, microbial biomass and respired carbon dioxide in continuous-flow chemostats containing a single Pseudomonas fluorescens strain. Carbon availability and reactor temperature varied across runs. At both carbon supplies, biomass had a more negative carbon isotope composition (δ¹³C) than the supplied cellobiose. Respired carbon dioxide had a more negative δ¹³C than biomass. These are measured differences among carbon pools. Across the two carbon supplies, δ¹³C of both biomass and respired carbon dioxide increased with reactor temperature. The fitted common slope was 0.23‰ per °C (p = 0.007). The lower cellobiose supply yielded more negative δ¹³C in biomass and respired carbon dioxide than the higher supply. The model reported a carbon-availability effect (p &lt; 0.001).

## Recommended Actions And Acceptance Checks

### ACT1

Add the continuous-flow chemostat carbon isotope measurements.

- Verify the relative ordering of substrate, biomass and respiratory carbon dioxide δ¹³C.
- Check the common slope and model p-values, the replication limit and the independent historical provenance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/continuous_culture.yaml; Native identity and source attestation | supports | The source experiment used continuous medium supply and withdrawal. The GOLD path has one independent organism accession for a stirred agricultural biogas reactor. Its historical feeding schedule is unspecified. |
| E2 | https://doi.org/10.3389/fmicb.2016.02083; Methods, continuous-flow chemostat and isotope analysis | supports | Min and colleagues measured the carbon isotope composition of supplied cellobiose, microbial biomass and respired carbon dioxide in continuous-flow chemostats containing a single Pseudomonas fluorescens strain. Carbon availability and reactor temperature varied across runs. |
| E3 | https://doi.org/10.3389/fmicb.2016.02083; Results, Figure 4 and Table 1, carbon pools | supports | At both carbon supplies, biomass had a more negative carbon isotope composition (δ¹³C) than the supplied cellobiose. Respired carbon dioxide had a more negative δ¹³C than biomass. These are measured differences among carbon pools. |
| E4 | https://doi.org/10.3389/fmicb.2016.02083; Results, Table 1 and Figure 4, temperature comparison | supports | Across the two carbon supplies, δ¹³C of both biomass and respired carbon dioxide increased with reactor temperature. The fitted common slope was 0.23‰ per °C (p = 0.007). |
| E5 | https://doi.org/10.3389/fmicb.2016.02083; Results, Table 1 and Figure 4, carbon availability | supports | The lower cellobiose supply yielded more negative δ¹³C in biomass and respired carbon dioxide than the higher supply. The model reported a carbon-availability effect (p &lt; 0.001). |
| E6 | https://gold.jgi.doe.gov/download; Frozen GOLD occurrence Go0402748, gold.ecosystem:4283, joined to the later organism workbook by accession | supports | The sole frozen organism accession has a later collection description of a stirred agricultural biogas reactor. This provenance is independent of the Min isotope experiment. |

## Limits And Additional Notes

- Only one temperature–carbon combination had a repeat run. The published common slope pools observations and does not provide independently replicated treatment means at every setting.
- The graph describes the laboratory study. Isotope discrimination in field soil and in the separate agricultural biogas record was not measured here. The historical feeding mode and the scope of GOLD’s continuous-culture bin remain unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T141909Z-continuous-culture-carbon-isotope-discrimination
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon isotope partitioning in continuous-flow chemostats
started_at: '2026-12-17T14:17:52.266294Z'
finished_at: '2026-12-17T14:19:09.904807Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary isotope measurements, Figure 4 and Table 1,
    and checked the separate GOLD accession against the frozen occurrence file, later
    workbook and original isolation article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Biomass was depleted in ¹³C relative to the cellobiose feed, and respiratory
  carbon dioxide was further depleted relative to biomass. Both measured product pools
  had higher δ¹³C at higher reactor temperatures and lower δ¹³C at lower carbon supply.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/continuous_culture.yaml
    sha256: 9043ac9a5ee3d1051eb271943c191a27128dafc20d8519c5accfbb2d4b64c668
    role: target
  - path: reviews/structured/20261011T082504Z-continuous_culture/review.yaml
    sha256: fcf710e1d7d2bf40e4a2f81d49ab500b460b52e1f9cfc3054a82f1251d0cb65c
    role: context
targets:
- target_id: habitatmech:GOLD.deb06c4e48
  label: continuous culture bioreactor
  path: data/habitats/engineered/continuous_culture.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/continuous_culture.yaml
    role: Authoritative study graph
scope:
  description: One strain in continuous-flow laboratory reactors, with carbon isotope
    measurements at steady state.
  selection: The source experiment used continuous medium supply and withdrawal. The
    GOLD path has one independent organism accession for a stirred agricultural biogas
    reactor. Its historical feeding schedule is unspecified.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.deb06c4e48
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/continuous_culture.yaml
  locator: Native identity and source attestation
  summary: The source experiment used continuous medium supply and withdrawal. The
    GOLD path has one independent organism accession for a stirred agricultural biogas
    reactor. Its historical feeding schedule is unspecified.
  snapshot_sha256: 9043ac9a5ee3d1051eb271943c191a27128dafc20d8519c5accfbb2d4b64c668
  accessed_at: '2026-12-17T14:19:09.904807Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.02083
  locator: Methods, continuous-flow chemostat and isotope analysis
  summary: Min and colleagues measured the carbon isotope composition of supplied
    cellobiose, microbial biomass and respired carbon dioxide in continuous-flow chemostats
    containing a single Pseudomonas fluorescens strain. Carbon availability and reactor
    temperature varied across runs.
  snapshot_sha256: a7bc002b02c7453056a5fe3bdd95cd77963d2b330f18418582166fcc6fff00c8
  accessed_at: '2026-12-17T14:19:09.904807Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.02083
  locator: Results, Figure 4 and Table 1, carbon pools
  summary: At both carbon supplies, biomass had a more negative carbon isotope composition
    (δ¹³C) than the supplied cellobiose. Respired carbon dioxide had a more negative
    δ¹³C than biomass. These are measured differences among carbon pools.
  snapshot_sha256: a7bc002b02c7453056a5fe3bdd95cd77963d2b330f18418582166fcc6fff00c8
  accessed_at: '2026-12-17T14:19:09.904807Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.02083
  locator: Results, Table 1 and Figure 4, temperature comparison
  summary: Across the two carbon supplies, δ¹³C of both biomass and respired carbon
    dioxide increased with reactor temperature. The fitted common slope was 0.23‰
    per °C (p = 0.007).
  snapshot_sha256: a7bc002b02c7453056a5fe3bdd95cd77963d2b330f18418582166fcc6fff00c8
  accessed_at: '2026-12-17T14:19:09.904807Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.02083
  locator: Results, Table 1 and Figure 4, carbon availability
  summary: The lower cellobiose supply yielded more negative δ¹³C in biomass and respired
    carbon dioxide than the higher supply. The model reported a carbon-availability
    effect (p < 0.001).
  snapshot_sha256: a7bc002b02c7453056a5fe3bdd95cd77963d2b330f18418582166fcc6fff00c8
  accessed_at: '2026-12-17T14:19:09.904807Z'
  support: supports
- evidence_id: E6
  kind: database
  reference: https://gold.jgi.doe.gov/download
  locator: Frozen GOLD occurrence Go0402748, gold.ecosystem:4283, joined to the later
    organism workbook by accession
  summary: The sole frozen organism accession has a later collection description of
    a stirred agricultural biogas reactor. This provenance is independent of the Min
    isotope experiment.
  snapshot_sha256: ab1035c55d192fe54e43c21c8002b221c0347dd60e3260666018f52738449a6d
  accessed_at: '2026-12-17T14:19:09.904807Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/continuous_culture.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.deb06c4e48
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/continuous-culture-carbon-isotope-discrimination/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.deb06c4e48
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/continuous-culture-carbon-isotope-discrimination/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/continuous-culture-carbon-isotope-discrimination/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.deb06c4e48
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon isotope composition across feed, biomass and respiratory carbon dioxide
  outcome: supported
  summary: Min and colleagues measured the carbon isotope composition of supplied
    cellobiose, microbial biomass and respired carbon dioxide in continuous-flow chemostats
    containing a single Pseudomonas fluorescens strain. Carbon availability and reactor
    temperature varied across runs. At both carbon supplies, biomass had a more negative
    carbon isotope composition (δ¹³C) than the supplied cellobiose. Respired carbon
    dioxide had a more negative δ¹³C than biomass. These are measured differences
    among carbon pools. Across the two carbon supplies, δ¹³C of both biomass and respired
    carbon dioxide increased with reactor temperature. The fitted common slope was
    0.23‰ per °C (p = 0.007). The lower cellobiose supply yielded more negative δ¹³C
    in biomass and respired carbon dioxide than the higher supply. The model reported
    a carbon-availability effect (p < 0.001).
  target_ids:
  - habitatmech:GOLD.deb06c4e48
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: continuous-culture-carbon-isotope-discrimination
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Continuous-flow reactor measurements distinguish input, biomass and respiratory
    carbon pools
  description: Min and colleagues measured the carbon isotope composition of supplied
    cellobiose, microbial biomass and respired carbon dioxide in continuous-flow chemostats
    containing a single Pseudomonas fluorescens strain. Carbon availability and reactor
    temperature varied across runs. At both carbon supplies, biomass had a more negative
    carbon isotope composition (δ¹³C) than the supplied cellobiose. Respired carbon
    dioxide had a more negative δ¹³C than biomass. These are measured differences
    among carbon pools. Across the two carbon supplies, δ¹³C of both biomass and respired
    carbon dioxide increased with reactor temperature. The fitted common slope was
    0.23‰ per °C (p = 0.007). The lower cellobiose supply yielded more negative δ¹³C
    in biomass and respired carbon dioxide than the higher supply. The model reported
    a carbon-availability effect (p < 0.001).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.deb06c4e48
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/continuous_culture.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the continuous-flow chemostat carbon isotope measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the relative ordering of substrate, biomass and respiratory carbon dioxide
    δ¹³C.
  - Check the common slope and model p-values, the replication limit and the independent
    historical provenance.
  target_ids:
  - habitatmech:GOLD.deb06c4e48
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/continuous_culture.yaml
    role: Authoritative study graph
limitations:
- Only one temperature–carbon combination had a repeat run. The published common slope
  pools observations and does not provide independently replicated treatment means
  at every setting.
- The graph describes the laboratory study. Isotope discrimination in field soil and
  in the separate agricultural biogas record was not measured here. The historical
  feeding mode and the scope of GOLD’s continuous-culture bin remain unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T082504Z-continuous_culture
  relationship: The earlier review distinguishes the apparatus, culture and operating
    mode. The isotope measurements apply to a published continuous-flow apparatus,
    and the agricultural GOLD occurrence remains a separate source.
```
