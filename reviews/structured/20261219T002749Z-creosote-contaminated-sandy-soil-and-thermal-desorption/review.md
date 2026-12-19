# Thermal treatment and residual hydrocarbons in creosote-contaminated sandy soil

- Review: 20261219T002749Z-creosote-contaminated-sandy-soil-and-thermal-desorption
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:26:27.024655Z
- Finished UTC: 2026-12-19T00:27:49.307673Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Six time-matched feed and residue samples from one pilot trial showed lower concentrations of phenanthrene, pyrene and the combined target semivolatile compounds after heating creosote-contaminated sandy soil. Residual concentrations were below the reporting limits.

## Scope And Provenance

Temperature-dependent losses and paired solid-phase hydrocarbon concentrations before and after pilot-scale heating of creosote-contaminated sandy soil.

Selection: The ENVO owner is defined by creosote contamination. The article identifies the contaminated site soil explicitly. Two earlier field graphs examine the same Finnish treatment site, and the older nutrient study uses a different intervention.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c9ac23b28ed6cea59941b807dfbe7a9fcdab22fa.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002117 | data/habitats/terrestrial/creosote_contaminated_soil.yaml | generated | creosote contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002117 | The native validation passed. |
| overlay | passed | True | ENVO:00002117 | The native validation passed. |
| strict | passed | True | ENVO:00002117 | The native validation passed. |

## Scientific And Domain Assessments

### Thermal treatment and residual hydrocarbons in creosote-contaminated sandy soil

evidence: supported. Targets: ENVO:00002117.

Smith and colleagues examined creosote-contaminated fine sandy soil collected from one Superfund site. They reported 75% of the particles in the 0.1–0.4 mm diameter range and about 10% moisture. Their project summary gives no site name. The eight PREGO taxon assertions on the native habitat are separate from this industrial-site sample. The investigators compared thermal exposures on samples of the contaminated soil, then used one selected exposure in a pilot trial. During the pilot trial they collected six time-related pairs from the incoming soil and heated residue. The report separates the bench and pilot experiments and gives dry-soil mass concentrations for the latter. At a common ten-minute exposure in three separate laboratory tests, the authors reported 96.4%, 99.97% and 99.995% removal of the monitored semivolatile compounds from soil at 300, 425 and 550 °C, respectively. The summary identifies one run per condition and gives no error bars or inferential test. A separate pilot trial measured concentrations in feed soil and treated residue. In six time-matched pairs of feed soil and residue from the pilot, the feed contained 900, 980, 990, 1,100, 1,000 and 1,200 mg phenanthrene/kg dry soil, averaging about 1,028 mg/kg. Every treated residue contained less than the 0.034 mg/kg method detection limit. Pyrene in the six feed samples was 460, 540, 640, 620, 580 and 640 mg/kg, with every treated residue below 0.052 mg/kg. These are repeated observations during one pilot test at 550 °C. The post-treatment values are upper bounds. The mean feed concentration across the six sets was 4,629 mg/kg dry soil for the combined target semivolatile compounds in Table 1. Table 2 gives a summed upper bound of 1.58 mg/kg for each residue. The abstract calls the summed pool total PAHs. The table also lists phenols and dibenzofuran, and reports the coeluting benzo(b)- and benzo(k)-fluoranthenes together. The observed contrast is a decrease in extractable solid-phase concentrations. It does not quantify how much contaminant was destroyed.

## Findings

### F1: The concentration response of creosote-contaminated soil to heating lacks direct evidence

minor / open / confirmed; issue key: creosote-contaminated-sandy-soil-and-thermal-desorption.

Six time-matched feed and residue samples from one pilot trial showed lower concentrations of phenanthrene, pyrene and the combined target semivolatile compounds after heating creosote-contaminated sandy soil. Residual concentrations were below the reporting limits.

## Recommended Actions And Acceptance Checks

### ACT1

Add the separate bench comparison and time-related solid-soil measurements from the thermal pilot for creosote-contaminated soil.

- Retain the eight PREGO taxon assertions and all three previous graphs.
- Keep bench temperature comparisons distinct from the six time-related feed and residue pairs from the pilot.
- Use named solid-phase compounds and explicit nondetection limits, and identify the broader composition of the combined target analytes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creosote_contaminated_soil.yaml; Native definition, PREGO attestation and three prior graphs | supports | The native ENVO term denotes soil with elevated creosote concentrations. Its eight PREGO taxon assertions come from a different data source. |
| E2 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT; Project Summary pp. 1–2, Superfund soil and grain-size characterisation | supports | Smith and colleagues examined creosote-contaminated fine sandy soil collected from one Superfund site. They reported 75% of the particles in the 0.1–0.4 mm diameter range and about 10% moisture. Their project summary gives no site name. The eight PREGO taxon assertions on the native habitat are separate from this industrial-site sample. |
| E3 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT; Project Summary p. 2, bench and pilot test design and temporally linked soil feed/residual samples | supports | The investigators compared thermal exposures on samples of the contaminated soil, then used one selected exposure in a pilot trial. During the pilot trial they collected six time-related pairs from the incoming soil and heated residue. The report separates the bench and pilot experiments and gives dry-soil mass concentrations for the latter. |
| E4 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT; Project Summary p. 2, bench-scale runs 1–3 at a common exposure duration | supports | At a common ten-minute exposure in three separate laboratory tests, the authors reported 96.4%, 99.97% and 99.995% removal of the monitored semivolatile compounds from soil at 300, 425 and 550 °C, respectively. The summary identifies one run per condition and gives no error bars or inferential test. A separate pilot trial measured concentrations in feed soil and treated residue. |
| E5 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT; Project Summary pp. 2–3, six temporally related pairs, Tables 1–2 (phenanthrene and pyrene) and Conclusions | supports | In six time-matched pairs of feed soil and residue from the pilot, the feed contained 900, 980, 990, 1,100, 1,000 and 1,200 mg phenanthrene/kg dry soil, averaging about 1,028 mg/kg. Every treated residue contained less than the 0.034 mg/kg method detection limit. Pyrene in the six feed samples was 460, 540, 640, 620, 580 and 640 mg/kg, with every treated residue below 0.052 mg/kg. These are repeated observations during one pilot test at 550 °C. The post-treatment values are upper bounds. |
| E6 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT; Project Summary Tables 1–2, total critical contaminants and co-elution footnote, Results and Conclusions, with the abstract denominator compared to the table | supports | The mean feed concentration across the six sets was 4,629 mg/kg dry soil for the combined target semivolatile compounds in Table 1. Table 2 gives a summed upper bound of 1.58 mg/kg for each residue. The abstract calls the summed pool total PAHs. The table also lists phenols and dibenzofuran, and reports the coeluting benzo(b)- and benzo(k)-fluoranthenes together. The observed contrast is a decrease in extractable solid-phase concentrations. It does not quantify how much contaminant was destroyed. |

## Limits And Additional Notes

- The six feed/residue sets belong to one pilot series using soil from one unnamed Superfund site. The three bench runs at fixed duration are a separate comparison, with one reported run per temperature.
- A post-treatment nondetect supplies a concentration bound. The decrease in the sampled soil does not provide a destruction or emission mass balance.
- The abstract names total PAHs, whereas the tables sum an analytical list including non-PAH compounds. The practical quantitation limit differs from each compound’s method detection limit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T002749Z-creosote-contaminated-sandy-soil-and-thermal-desorption
kind: record
repository: CultureBotAI/HabitatMech
title: Thermal treatment and residual hydrocarbons in creosote-contaminated sandy
  soil
started_at: '2026-12-19T00:26:27.024655Z'
finished_at: '2026-12-19T00:27:49.307673Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Reviewed the original EPA project summary, its two concentration
    tables and the discordant abstract label. A second reader independently checked
    the repeated samples, phenanthrene values and summed residual reporting limit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Six time-matched feed and residue samples from one pilot trial showed lower
  concentrations of phenanthrene, pyrene and the combined target semivolatile compounds
  after heating creosote-contaminated sandy soil. Residual concentrations were below
  the reporting limits.
source:
  git_revision: c9ac23b28ed6cea59941b807dfbe7a9fcdab22fa
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
    sha256: 4cf8d84949059861bf74d708395fdd73e0b3300d068eaf3453aa330cbf12f50a
    role: target
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261217T111336Z-luumaki-creosote-soil-microbial-activity/review.yaml
    sha256: 373bc0fe9607e5f71570863bbad4b36893df48980052e8fed605e3843ee6c75f
    role: context
targets:
- target_id: ENVO:00002117
  label: creosote contaminated soil
  path: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: Temperature-dependent losses and paired solid-phase hydrocarbon concentrations
    before and after pilot-scale heating of creosote-contaminated sandy soil.
  selection: The ENVO owner is defined by creosote contamination. The article identifies
    the contaminated site soil explicitly. Two earlier field graphs examine the same
    Finnish treatment site, and the older nutrient study uses a different intervention.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002117
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creosote_contaminated_soil.yaml
  locator: Native definition, PREGO attestation and three prior graphs
  summary: The native ENVO term denotes soil with elevated creosote concentrations.
    Its eight PREGO taxon assertions come from a different data source.
  snapshot_sha256: 4cf8d84949059861bf74d708395fdd73e0b3300d068eaf3453aa330cbf12f50a
  accessed_at: '2026-12-19T00:27:49.307673Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT
  locator: Project Summary pp. 1–2, Superfund soil and grain-size characterisation
  summary: Smith and colleagues examined creosote-contaminated fine sandy soil collected
    from one Superfund site. They reported 75% of the particles in the 0.1–0.4 mm
    diameter range and about 10% moisture. Their project summary gives no site name.
    The eight PREGO taxon assertions on the native habitat are separate from this
    industrial-site sample.
  snapshot_sha256: cc8fdfefc27992ec58a7bbeee3d40b3542a93873650091d265d681121c555d50
  accessed_at: '2026-12-19T00:27:49.307673Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT
  locator: Project Summary p. 2, bench and pilot test design and temporally linked
    soil feed/residual samples
  summary: The investigators compared thermal exposures on samples of the contaminated
    soil, then used one selected exposure in a pilot trial. During the pilot trial
    they collected six time-related pairs from the incoming soil and heated residue.
    The report separates the bench and pilot experiments and gives dry-soil mass concentrations
    for the latter.
  snapshot_sha256: cc8fdfefc27992ec58a7bbeee3d40b3542a93873650091d265d681121c555d50
  accessed_at: '2026-12-19T00:27:49.307673Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT
  locator: Project Summary p. 2, bench-scale runs 1–3 at a common exposure duration
  summary: At a common ten-minute exposure in three separate laboratory tests, the
    authors reported 96.4%, 99.97% and 99.995% removal of the monitored semivolatile
    compounds from soil at 300, 425 and 550 °C, respectively. The summary identifies
    one run per condition and gives no error bars or inferential test. A separate
    pilot trial measured concentrations in feed soil and treated residue.
  snapshot_sha256: cc8fdfefc27992ec58a7bbeee3d40b3542a93873650091d265d681121c555d50
  accessed_at: '2026-12-19T00:27:49.307673Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT
  locator: Project Summary pp. 2–3, six temporally related pairs, Tables 1–2 (phenanthrene
    and pyrene) and Conclusions
  summary: In six time-matched pairs of feed soil and residue from the pilot, the
    feed contained 900, 980, 990, 1,100, 1,000 and 1,200 mg phenanthrene/kg dry soil,
    averaging about 1,028 mg/kg. Every treated residue contained less than the 0.034
    mg/kg method detection limit. Pyrene in the six feed samples was 460, 540, 640,
    620, 580 and 640 mg/kg, with every treated residue below 0.052 mg/kg. These are
    repeated observations during one pilot test at 550 °C. The post-treatment values
    are upper bounds.
  snapshot_sha256: cc8fdfefc27992ec58a7bbeee3d40b3542a93873650091d265d681121c555d50
  accessed_at: '2026-12-19T00:27:49.307673Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30003W4O.TXT
  locator: Project Summary Tables 1–2, total critical contaminants and co-elution
    footnote, Results and Conclusions, with the abstract denominator compared to the
    table
  summary: The mean feed concentration across the six sets was 4,629 mg/kg dry soil
    for the combined target semivolatile compounds in Table 1. Table 2 gives a summed
    upper bound of 1.58 mg/kg for each residue. The abstract calls the summed pool
    total PAHs. The table also lists phenols and dibenzofuran, and reports the coeluting
    benzo(b)- and benzo(k)-fluoranthenes together. The observed contrast is a decrease
    in extractable solid-phase concentrations. It does not quantify how much contaminant
    was destroyed.
  snapshot_sha256: cc8fdfefc27992ec58a7bbeee3d40b3542a93873650091d265d681121c555d50
  accessed_at: '2026-12-19T00:27:49.307673Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creosote_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/creosote-contaminated-sandy-soil-and-thermal-desorption/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/creosote-contaminated-sandy-soil-and-thermal-desorption/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/creosote-contaminated-sandy-soil-and-thermal-desorption/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002117
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Thermal treatment and residual hydrocarbons in creosote-contaminated sandy
    soil
  outcome: supported
  summary: Smith and colleagues examined creosote-contaminated fine sandy soil collected
    from one Superfund site. They reported 75% of the particles in the 0.1–0.4 mm
    diameter range and about 10% moisture. Their project summary gives no site name.
    The eight PREGO taxon assertions on the native habitat are separate from this
    industrial-site sample. The investigators compared thermal exposures on samples
    of the contaminated soil, then used one selected exposure in a pilot trial. During
    the pilot trial they collected six time-related pairs from the incoming soil and
    heated residue. The report separates the bench and pilot experiments and gives
    dry-soil mass concentrations for the latter. At a common ten-minute exposure in
    three separate laboratory tests, the authors reported 96.4%, 99.97% and 99.995%
    removal of the monitored semivolatile compounds from soil at 300, 425 and 550
    °C, respectively. The summary identifies one run per condition and gives no error
    bars or inferential test. A separate pilot trial measured concentrations in feed
    soil and treated residue. In six time-matched pairs of feed soil and residue from
    the pilot, the feed contained 900, 980, 990, 1,100, 1,000 and 1,200 mg phenanthrene/kg
    dry soil, averaging about 1,028 mg/kg. Every treated residue contained less than
    the 0.034 mg/kg method detection limit. Pyrene in the six feed samples was 460,
    540, 640, 620, 580 and 640 mg/kg, with every treated residue below 0.052 mg/kg.
    These are repeated observations during one pilot test at 550 °C. The post-treatment
    values are upper bounds. The mean feed concentration across the six sets was 4,629
    mg/kg dry soil for the combined target semivolatile compounds in Table 1. Table
    2 gives a summed upper bound of 1.58 mg/kg for each residue. The abstract calls
    the summed pool total PAHs. The table also lists phenols and dibenzofuran, and
    reports the coeluting benzo(b)- and benzo(k)-fluoranthenes together. The observed
    contrast is a decrease in extractable solid-phase concentrations. It does not
    quantify how much contaminant was destroyed.
  target_ids:
  - ENVO:00002117
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: creosote-contaminated-sandy-soil-and-thermal-desorption
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The concentration response of creosote-contaminated soil to heating lacks
    direct evidence
  description: Six time-matched feed and residue samples from one pilot trial showed
    lower concentrations of phenanthrene, pyrene and the combined target semivolatile
    compounds after heating creosote-contaminated sandy soil. Residual concentrations
    were below the reporting limits.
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
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the separate bench comparison and time-related solid-soil measurements
    from the thermal pilot for creosote-contaminated soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the eight PREGO taxon assertions and all three previous graphs.
  - Keep bench temperature comparisons distinct from the six time-related feed and
    residue pairs from the pilot.
  - Use named solid-phase compounds and explicit nondetection limits, and identify
    the broader composition of the combined target analytes.
  target_ids:
  - ENVO:00002117
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creosote_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- The six feed/residue sets belong to one pilot series using soil from one unnamed
  Superfund site. The three bench runs at fixed duration are a separate comparison,
  with one reported run per temperature.
- A post-treatment nondetect supplies a concentration bound. The decrease in the sampled
  soil does not provide a destruction or emission mass balance.
- The abstract names total PAHs, whereas the tables sum an analytical list including
  non-PAH compounds. The practical quantitation limit differs from each compound’s
  method detection limit.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T111336Z-luumaki-creosote-soil-microbial-activity
  relationship: follows_up
```
