# Surface sediment chemistry after bed scraping at a fallowed salmon farm in Forsyth Bay

- Review: 20261216T073036Z-forsyth-marine-fish-farm
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:28:57.391460Z
- Finished UTC: 2026-12-16T07:30:36.377379Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At one fallowed marine salmon farm in Forsyth Bay, New Zealand, the investigators scraped the enriched seabed once in two plots. On day 124 they compared surface sediment inside each plot with sediment immediately outside it. In removal plot RE2, mean zinc concentration was 160 mg/kg inside the plot and 400 mg/kg immediately outside it.

## Scope And Provenance

At one fallowed marine salmon farm in Forsyth Bay, New Zealand, the investigators scraped the enriched seabed once in two plots. On day 124 they compared surface sediment inside each plot with sediment immediately outside it.

Selection: The frozen farm path has one organism assertion, Go0675592 (AI_62), on its Unclassified child 8041. The original occurrence identifies seawater at a Uwa Sea aquaculture pen in Japan. The sediment child has its own native record. Its independent Bay of Fundy sulfide comparison uses two seasons in Canada. The New Zealand trial is an independent example of a farm intervention with measurements confined to its seabed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3e0abbfef7 | data/habitats/engineered/marine_fish_farm.yaml | generated | marine fish farm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3e0abbfef7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3e0abbfef7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3e0abbfef7 | The native validation passed. |

## Scientific And Domain Assessments

### Field treatment of enriched seabed within a marine salmon farm

evidence: supported. Targets: habitatmech:GOLD.3e0abbfef7.

In removal plot RE2, mean zinc concentration was 160 mg/kg inside the plot and 400 mg/kg immediately outside it. On day 124, surface sediment inside each removal plot had lower total organic matter than its adjacent outside sediment (P &lt; 0.01 in each comparison). On day 124, total free sulfide concentration in the upper 0–4.5 cm of sediment was lower inside each removal plot than immediately outside it (P &lt; 0.01 in each comparison). Across the two removal plots, mean sediment zinc on day 124 was 193 mg/kg inside and 395 mg/kg alongside them. The mean before treatment was 453 mg/kg.

## Findings

### F1: The farm record lacks the observed response of the Forsyth Bay seabed to experimental scraping

minor / open / confirmed; issue key: forsyth-marine-fish-farm.

At one fallowed marine salmon farm in Forsyth Bay, New Zealand, the investigators scraped the enriched seabed once in two plots. On day 124 they compared surface sediment inside each plot with sediment immediately outside it. The farm had been stocked for 13 months and fallowed for four months when treatment began. Two removal plots of about 15 m² were placed haphazardly. At the final survey three cores were sampled inside and three immediately outside each plot. Untreated farm plots and reference sites away from the farm were separate comparisons.

## Recommended Actions And Acceptance Checks

### ACT1

Add a four-edge field graph comparing removal plots with the immediately adjacent seabed.

- Check the final day, actual treatment and immediately adjacent comparator against the source report. Retain the quantitative RE2 zinc contrast and the two separately tested chemical endpoints.
- Verify the exact canary, native graph, unchanged historical events and single appended event.
- Preserve the frozen Japanese occurrence, fish-farm hierarchy, separate sediment owner and all existing curation notes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/marine_fish_farm.yaml; Qualified farm path, source attestation and parent | supports | The frozen farm path has one organism assertion, Go0675592 (AI_62), on its Unclassified child 8041. The original occurrence identifies seawater at a Uwa Sea aquaculture pen in Japan. The sediment child has its own native record. Its independent Bay of Fundy sulfide comparison uses two seasons in Canada. The New Zealand trial is an independent example of a farm intervention with measurements confined to its seabed. |
| E2 | https://www.marlborough.govt.nz/repository/libraries/id%3A2ifzri1o01cxbymxkvwz/hierarchy/documents/environment/coastal/marine-farming-list/Seabed_remediation_study_Forsyth_Bay_Pelorus_Sound-Cawthron.pdf; Keeley and Taylor 2015, Cawthron 2696, §§3.1–3.2.1, 4.2.2 and 5; Figures 8 and 10 | supports | In removal plot RE2, mean zinc concentration was 160 mg/kg inside the plot and 400 mg/kg immediately outside it. On day 124, surface sediment inside each removal plot had lower total organic matter than its adjacent outside sediment (P &lt; 0.01 in each comparison). On day 124, total free sulfide concentration in the upper 0–4.5 cm of sediment was lower inside each removal plot than immediately outside it (P &lt; 0.01 in each comparison). |
| E3 | DOI:10.1016/j.aquaculture.2017.07.006; Keeley et al. 2017, original Methods §2.2 and Discussion of metal concentrations | supports | Eight plots were placed haphazardly and randomly assigned, two per treatment. On day 124, triplicate cores from each removal plot were compared with three cores at least 2 m outside its boundary. Across the two removal plots, mean sediment zinc on day 124 was 193 mg/kg inside and 395 mg/kg alongside them. The mean before treatment was 453 mg/kg. |
| E4 | PMID:38658407; Original publication, strain AI_62 source | supports | The isolate came from seawater at a marine aquaculture pen in Japan. Its occurrence has no documented connection to the New Zealand samples. |
| E5 | data/raw/MANIFEST.yaml; Complete GOLD edge scan, row 617484, organism node row 725846 | supports | The sole frozen member maps to child 8041, collapsed to the named farm. Sediment is a separate child source. |

## Limits And Additional Notes

- Natural recovery was already under way at the site. The two plots and their core subsamples belong to one farm. The reported concentrations do not measure sediment export or the total mass of zinc removed. Water-column and fish-tissue effects were outside the sampled comparison.
- The frozen farm path has one organism assertion, Go0675592 (AI_62), on its Unclassified child 8041. The original occurrence identifies seawater at a Uwa Sea aquaculture pen in Japan. The sediment child has its own native record. Its independent Bay of Fundy sulfide comparison uses two seasons in Canada. The New Zealand trial is an independent example of a farm intervention with measurements confined to its seabed.
- The 2015 report and 2017 journal paper describe the same trial. Macrofaunal counts were measured separately from sediment chemistry. Two citations in the historical definition and decision notes require a separately reviewed correction. PMID 28620364 concerns raw milk; DOI 10.3389/fmicb.2017.01087 concerns retail fish.
- Eight plots were placed haphazardly and randomly assigned, two per treatment. On day 124, triplicate cores from each removal plot were compared with three cores at least 2 m outside its boundary.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T073036Z-forsyth-marine-fish-farm
kind: record
repository: CultureBotAI/HabitatMech
title: Surface sediment chemistry after bed scraping at a fallowed salmon farm in
  Forsyth Bay
started_at: '2026-12-16T07:28:57.391460Z'
finished_at: '2026-12-16T07:30:36.377379Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original report and the author-posted
    typeset journal article, reconstructed the frozen occurrence and obtained a second
    reading of the field comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At one fallowed marine salmon farm in Forsyth Bay, New Zealand, the investigators
  scraped the enriched seabed once in two plots. On day 124 they compared surface
  sediment inside each plot with sediment immediately outside it. In removal plot
  RE2, mean zinc concentration was 160 mg/kg inside the plot and 400 mg/kg immediately
  outside it.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/marine_fish_farm.yaml
    sha256: 32d6d5301214799f592b2d004c7a31d6d011acb8e178d73608ca4d64fa709f9e
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261011T155035Z-marine_fish_farm/review.yaml
    sha256: 07af79e50e74a55aa5b6097cb7b3112bd19ab85c3c9d8a60ded89dcb68fe40f2
    role: context
targets:
- target_id: habitatmech:GOLD.3e0abbfef7
  label: marine fish farm
  path: data/habitats/engineered/marine_fish_farm.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_fish_farm.yaml
    role: Authoritative study graph
scope:
  description: At one fallowed marine salmon farm in Forsyth Bay, New Zealand, the
    investigators scraped the enriched seabed once in two plots. On day 124 they compared
    surface sediment inside each plot with sediment immediately outside it.
  selection: The frozen farm path has one organism assertion, Go0675592 (AI_62), on
    its Unclassified child 8041. The original occurrence identifies seawater at a
    Uwa Sea aquaculture pen in Japan. The sediment child has its own native record.
    Its independent Bay of Fundy sulfide comparison uses two seasons in Canada. The
    New Zealand trial is an independent example of a farm intervention with measurements
    confined to its seabed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3e0abbfef7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/marine_fish_farm.yaml
  locator: Qualified farm path, source attestation and parent
  summary: The frozen farm path has one organism assertion, Go0675592 (AI_62), on
    its Unclassified child 8041. The original occurrence identifies seawater at a
    Uwa Sea aquaculture pen in Japan. The sediment child has its own native record.
    Its independent Bay of Fundy sulfide comparison uses two seasons in Canada. The
    New Zealand trial is an independent example of a farm intervention with measurements
    confined to its seabed.
  snapshot_sha256: 32d6d5301214799f592b2d004c7a31d6d011acb8e178d73608ca4d64fa709f9e
  accessed_at: '2026-12-16T07:30:36.377379Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.marlborough.govt.nz/repository/libraries/id%3A2ifzri1o01cxbymxkvwz/hierarchy/documents/environment/coastal/marine-farming-list/Seabed_remediation_study_Forsyth_Bay_Pelorus_Sound-Cawthron.pdf
  locator: Keeley and Taylor 2015, Cawthron 2696, §§3.1–3.2.1, 4.2.2 and 5; Figures
    8 and 10
  summary: In removal plot RE2, mean zinc concentration was 160 mg/kg inside the plot
    and 400 mg/kg immediately outside it. On day 124, surface sediment inside each
    removal plot had lower total organic matter than its adjacent outside sediment
    (P < 0.01 in each comparison). On day 124, total free sulfide concentration in
    the upper 0–4.5 cm of sediment was lower inside each removal plot than immediately
    outside it (P < 0.01 in each comparison).
  snapshot_sha256: 681d499dfb562f88607bca88919cfea20411a82d333611efbc0310e16b3fa546
  accessed_at: '2026-12-16T07:30:36.377379Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.aquaculture.2017.07.006
  locator: Keeley et al. 2017, original Methods §2.2 and Discussion of metal concentrations
  summary: Eight plots were placed haphazardly and randomly assigned, two per treatment.
    On day 124, triplicate cores from each removal plot were compared with three cores
    at least 2 m outside its boundary. Across the two removal plots, mean sediment
    zinc on day 124 was 193 mg/kg inside and 395 mg/kg alongside them. The mean before
    treatment was 453 mg/kg.
  snapshot_sha256: bb050714a437ab3335c6a4c63ca6f4b56b9c8736736a7e866e7cd852b5e54b68
  accessed_at: '2026-12-16T07:30:36.377379Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:38658407
  locator: Original publication, strain AI_62 source
  summary: The isolate came from seawater at a marine aquaculture pen in Japan. Its
    occurrence has no documented connection to the New Zealand samples.
  snapshot_sha256: 68f24409f5a44f28a911910da3f8be93136cc784dc2d345ed0d19be512044bea
  accessed_at: '2026-12-16T07:30:36.377379Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: data/raw/MANIFEST.yaml
  locator: Complete GOLD edge scan, row 617484, organism node row 725846
  summary: The sole frozen member maps to child 8041, collapsed to the named farm.
    Sediment is a separate child source.
  snapshot_sha256: b32b31dd63e9ca6bb194588d89e9cbbf166dd3ca13d7c8f75b95aa69d956d6d8
  accessed_at: '2026-12-16T07:30:36.377379Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/marine_fish_farm.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e0abbfef7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/forsyth-marine-fish-farm/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e0abbfef7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/forsyth-marine-fish-farm/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/forsyth-marine-fish-farm/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e0abbfef7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field treatment of enriched seabed within a marine salmon farm
  outcome: supported
  summary: In removal plot RE2, mean zinc concentration was 160 mg/kg inside the plot
    and 400 mg/kg immediately outside it. On day 124, surface sediment inside each
    removal plot had lower total organic matter than its adjacent outside sediment
    (P < 0.01 in each comparison). On day 124, total free sulfide concentration in
    the upper 0–4.5 cm of sediment was lower inside each removal plot than immediately
    outside it (P < 0.01 in each comparison). Across the two removal plots, mean sediment
    zinc on day 124 was 193 mg/kg inside and 395 mg/kg alongside them. The mean before
    treatment was 453 mg/kg.
  target_ids:
  - habitatmech:GOLD.3e0abbfef7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: forsyth-marine-fish-farm
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The farm record lacks the observed response of the Forsyth Bay seabed to
    experimental scraping
  description: At one fallowed marine salmon farm in Forsyth Bay, New Zealand, the
    investigators scraped the enriched seabed once in two plots. On day 124 they compared
    surface sediment inside each plot with sediment immediately outside it. The farm
    had been stocked for 13 months and fallowed for four months when treatment began.
    Two removal plots of about 15 m² were placed haphazardly. At the final survey
    three cores were sampled inside and three immediately outside each plot. Untreated
    farm plots and reference sites away from the farm were separate comparisons.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3e0abbfef7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_fish_farm.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add a four-edge field graph comparing removal plots with the immediately
    adjacent seabed.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the final day, actual treatment and immediately adjacent comparator against
    the source report. Retain the quantitative RE2 zinc contrast and the two separately
    tested chemical endpoints.
  - Verify the exact canary, native graph, unchanged historical events and single
    appended event.
  - Preserve the frozen Japanese occurrence, fish-farm hierarchy, separate sediment
    owner and all existing curation notes.
  target_ids:
  - habitatmech:GOLD.3e0abbfef7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_fish_farm.yaml
    role: Authoritative study graph
limitations:
- Natural recovery was already under way at the site. The two plots and their core
  subsamples belong to one farm. The reported concentrations do not measure sediment
  export or the total mass of zinc removed. Water-column and fish-tissue effects were
  outside the sampled comparison.
- The frozen farm path has one organism assertion, Go0675592 (AI_62), on its Unclassified
  child 8041. The original occurrence identifies seawater at a Uwa Sea aquaculture
  pen in Japan. The sediment child has its own native record. Its independent Bay
  of Fundy sulfide comparison uses two seasons in Canada. The New Zealand trial is
  an independent example of a farm intervention with measurements confined to its
  seabed.
- The 2015 report and 2017 journal paper describe the same trial. Macrofaunal counts
  were measured separately from sediment chemistry. Two citations in the historical
  definition and decision notes require a separately reviewed correction. PMID 28620364
  concerns raw milk; DOI 10.3389/fmicb.2017.01087 concerns retail fish.
- Eight plots were placed haphazardly and randomly assigned, two per treatment. On
  day 124, triplicate cores from each removal plot were compared with three cores
  at least 2 m outside its boundary.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T155035Z-marine_fish_farm
  relationship: Earlier individual review assessed the qualified fish-farm identity.
    This review adds the measured farm-footprint experiment.
```
