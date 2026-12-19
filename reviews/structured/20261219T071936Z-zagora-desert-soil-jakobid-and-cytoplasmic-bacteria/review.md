# Bacteria in the cytoplasm of a desert-soil jakobid from Morocco

- Review: 20261219T071936Z-zagora-desert-soil-jakobid-and-cytoplasmic-bacteria
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T07:17:52.867966Z
- Finished UTC: 2026-12-19T07:19:36.719074Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microscopy of Moramonas marocensis from Moroccan desert soil showed bacteria in the cytoplasm, including occasional dividing forms. The study also measured host cell size.

## Scope And Provenance

Morphology of the soil-derived jakobid and the intracellular bacteria imaged in the host.

Selection: The native definition describes environments determined by free-living heterotrophic jakobids. The cited paper supplies an independently identified host and bacterial location. The GOLD sample Gb0091711 describes dried desert sand and does not establish species identity.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e9c2acdad7 | data/habitats/host_associated/jakobids.yaml | generated | jakobid-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e9c2acdad7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e9c2acdad7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e9c2acdad7 | The native validation passed. |

## Scientific And Domain Assessments

### Bacteria in the cytoplasm of a desert-soil jakobid from Morocco

evidence: supported. Targets: habitatmech:GOLD.e9c2acdad7.

The authors examined a free-living flagellate isolated from desert soil collected near Zagora, Morocco, in March 2007. The observations were made on the isolate. The linked GOLD study also concerns jakobids near Zagora, but the reported coordinates differ and the accession does not identify this species. The 50 host cells measured 7–13 µm long and 3–5 µm wide, with mean length 9.6 µm and mean width 4.3 µm. These are dimensions of the flagellate. Transmission electron microscopy showed bacteria in the host cytoplasm. The figure distinguishes these intracellular bacteria from the separately labelled food vacuole. The paper did not identify the bacteria in this panel to species. The investigators report occasional dividing forms among the cytoplasmic bacteria. Figure 1h shows a constricted profile. The observation provides neither a division rate nor the frequency of hosts carrying bacteria.

## Findings

### F1: The jakobid habitat has a primary microscopy example of intracellular bacteria

minor / open / confirmed; issue key: zagora-desert-soil-jakobid-and-cytoplasmic-bacteria.

The authors examined a free-living flagellate isolated from desert soil collected near Zagora, Morocco, in March 2007. The observations were made on the isolate. The linked GOLD study also concerns jakobids near Zagora, but the reported coordinates differ and the accession does not identify this species. The 50 host cells measured 7–13 µm long and 3–5 µm wide, with mean length 9.6 µm and mean width 4.3 µm. These are dimensions of the flagellate. Transmission electron microscopy showed bacteria in the host cytoplasm. The figure distinguishes these intracellular bacteria from the separately labelled food vacuole. The paper did not identify the bacteria in this panel to species. The investigators report occasional dividing forms among the cytoplasmic bacteria. Figure 1h shows a constricted profile. The observation provides neither a division rate nor the frequency of hosts carrying bacteria.

## Recommended Actions And Acceptance Checks

### ACT1

Add a microscopy-based example of cytoplasmic bacteria in a desert-soil jakobid.

- Check the illustrated intracellular location against Figure 1h and the separate food-vacuole label.
- Distinguish the 50 measured host cells from any bacterial count and preserve the specimen uncertainty.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/jakobids.yaml; Native identity and source attestation | supports | The native definition describes environments determined by free-living heterotrophic jakobids. The cited paper supplies an independently identified host and bacterial location. The GOLD sample Gb0091711 describes dried desert sand and does not establish species identity. |
| E2 | https://doi.org/10.1098/rsob.150239; Methods §2.1, Results §3.1 and type locality. | supports | The authors examined a free-living flagellate isolated from desert soil collected near Zagora, Morocco, in March 2007. The observations were made on the isolate. The linked GOLD study also concerns jakobids near Zagora, but the reported coordinates differ and the accession does not identify this species. |
| E3 | https://doi.org/10.1098/rsob.150239; Results §3.1 and Figure 1a–d. | supports | The 50 host cells measured 7–13 µm long and 3–5 µm wide, with mean length 9.6 µm and mean width 4.3 µm. These are dimensions of the flagellate. |
| E4 | https://doi.org/10.1098/rsob.150239; Results §3.1 and Figure 1h. | supports | Transmission electron microscopy showed bacteria in the host cytoplasm. The figure distinguishes these intracellular bacteria from the separately labelled food vacuole. The paper did not identify the bacteria in this panel to species. |
| E5 | https://doi.org/10.1098/rsob.150239; Results §3.1 and Figure 1h. | supports | The investigators report occasional dividing forms among the cytoplasmic bacteria. Figure 1h shows a constricted profile. The observation provides neither a division rate nor the frequency of hosts carrying bacteria. |

## Limits And Additional Notes

- The paper does not measure a bacterial growth rate, transmission route, function or benefit to the host.
- The sequenced material linked to the GOLD record and the isolate in the paper lack a common species-level accession. Natural prevalence in desert soil is unknown.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T071936Z-zagora-desert-soil-jakobid-and-cytoplasmic-bacteria
kind: record
repository: CultureBotAI/HabitatMech
title: Bacteria in the cytoplasm of a desert-soil jakobid from Morocco
started_at: '2026-12-19T07:17:52.867966Z'
finished_at: '2026-12-19T07:19:36.719074Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original Results and Figure 1, and separately checked
    the native GOLD record and its regional sample description.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microscopy of Moramonas marocensis from Moroccan desert soil showed bacteria
  in the cytoplasm, including occasional dividing forms. The study also measured host
  cell size.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/jakobids.yaml
    sha256: 996314293e239312be644e93ccaaa301e8046a1b8ad8ccdba58aac2020744645
    role: target
targets:
- target_id: habitatmech:GOLD.e9c2acdad7
  label: jakobid-associated environment
  path: data/habitats/host_associated/jakobids.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/jakobids.yaml
    role: Authoritative study graph
scope:
  description: Morphology of the soil-derived jakobid and the intracellular bacteria
    imaged in the host.
  selection: The native definition describes environments determined by free-living
    heterotrophic jakobids. The cited paper supplies an independently identified host
    and bacterial location. The GOLD sample Gb0091711 describes dried desert sand
    and does not establish species identity.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e9c2acdad7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/jakobids.yaml
  locator: Native identity and source attestation
  summary: The native definition describes environments determined by free-living
    heterotrophic jakobids. The cited paper supplies an independently identified host
    and bacterial location. The GOLD sample Gb0091711 describes dried desert sand
    and does not establish species identity.
  snapshot_sha256: 996314293e239312be644e93ccaaa301e8046a1b8ad8ccdba58aac2020744645
  accessed_at: '2026-12-19T07:19:36.719074Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1098/rsob.150239
  locator: Methods §2.1, Results §3.1 and type locality.
  summary: The authors examined a free-living flagellate isolated from desert soil
    collected near Zagora, Morocco, in March 2007. The observations were made on the
    isolate. The linked GOLD study also concerns jakobids near Zagora, but the reported
    coordinates differ and the accession does not identify this species.
  snapshot_sha256: 3d2d456b048284cde60f40f48c678a7d166f4bcaf69162bd4fd6788b58d810b3
  accessed_at: '2026-12-19T07:19:36.719074Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1098/rsob.150239
  locator: Results §3.1 and Figure 1a–d.
  summary: The 50 host cells measured 7–13 µm long and 3–5 µm wide, with mean length
    9.6 µm and mean width 4.3 µm. These are dimensions of the flagellate.
  snapshot_sha256: 3d2d456b048284cde60f40f48c678a7d166f4bcaf69162bd4fd6788b58d810b3
  accessed_at: '2026-12-19T07:19:36.719074Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1098/rsob.150239
  locator: Results §3.1 and Figure 1h.
  summary: Transmission electron microscopy showed bacteria in the host cytoplasm.
    The figure distinguishes these intracellular bacteria from the separately labelled
    food vacuole. The paper did not identify the bacteria in this panel to species.
  snapshot_sha256: 3d2d456b048284cde60f40f48c678a7d166f4bcaf69162bd4fd6788b58d810b3
  accessed_at: '2026-12-19T07:19:36.719074Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1098/rsob.150239
  locator: Results §3.1 and Figure 1h.
  summary: The investigators report occasional dividing forms among the cytoplasmic
    bacteria. Figure 1h shows a constricted profile. The observation provides neither
    a division rate nor the frequency of hosts carrying bacteria.
  snapshot_sha256: 3d2d456b048284cde60f40f48c678a7d166f4bcaf69162bd4fd6788b58d810b3
  accessed_at: '2026-12-19T07:19:36.719074Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/jakobids.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9c2acdad7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-zagora-jakobid/.temp/zagora-desert-soil-jakobid-and-cytoplasmic-bacteria/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9c2acdad7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-zagora-jakobid/.temp/zagora-desert-soil-jakobid-and-cytoplasmic-bacteria/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-zagora-jakobid/.temp/zagora-desert-soil-jakobid-and-cytoplasmic-bacteria/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9c2acdad7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacteria in the cytoplasm of a desert-soil jakobid from Morocco
  outcome: supported
  summary: The authors examined a free-living flagellate isolated from desert soil
    collected near Zagora, Morocco, in March 2007. The observations were made on the
    isolate. The linked GOLD study also concerns jakobids near Zagora, but the reported
    coordinates differ and the accession does not identify this species. The 50 host
    cells measured 7–13 µm long and 3–5 µm wide, with mean length 9.6 µm and mean
    width 4.3 µm. These are dimensions of the flagellate. Transmission electron microscopy
    showed bacteria in the host cytoplasm. The figure distinguishes these intracellular
    bacteria from the separately labelled food vacuole. The paper did not identify
    the bacteria in this panel to species. The investigators report occasional dividing
    forms among the cytoplasmic bacteria. Figure 1h shows a constricted profile. The
    observation provides neither a division rate nor the frequency of hosts carrying
    bacteria.
  target_ids:
  - habitatmech:GOLD.e9c2acdad7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: zagora-desert-soil-jakobid-and-cytoplasmic-bacteria
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The jakobid habitat has a primary microscopy example of intracellular bacteria
  description: The authors examined a free-living flagellate isolated from desert
    soil collected near Zagora, Morocco, in March 2007. The observations were made
    on the isolate. The linked GOLD study also concerns jakobids near Zagora, but
    the reported coordinates differ and the accession does not identify this species.
    The 50 host cells measured 7–13 µm long and 3–5 µm wide, with mean length 9.6
    µm and mean width 4.3 µm. These are dimensions of the flagellate. Transmission
    electron microscopy showed bacteria in the host cytoplasm. The figure distinguishes
    these intracellular bacteria from the separately labelled food vacuole. The paper
    did not identify the bacteria in this panel to species. The investigators report
    occasional dividing forms among the cytoplasmic bacteria. Figure 1h shows a constricted
    profile. The observation provides neither a division rate nor the frequency of
    hosts carrying bacteria.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e9c2acdad7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/jakobids.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add a microscopy-based example of cytoplasmic bacteria in a desert-soil
    jakobid.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the illustrated intracellular location against Figure 1h and the separate
    food-vacuole label.
  - Distinguish the 50 measured host cells from any bacterial count and preserve the
    specimen uncertainty.
  target_ids:
  - habitatmech:GOLD.e9c2acdad7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/jakobids.yaml
    role: Authoritative study graph
limitations:
- The paper does not measure a bacterial growth rate, transmission route, function
  or benefit to the host.
- The sequenced material linked to the GOLD record and the isolate in the paper lack
  a common species-level accession. Natural prevalence in desert soil is unknown.
related_reviews: []
```
