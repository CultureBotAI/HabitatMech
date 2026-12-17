# Nitrate storage and bacterial endobionts in a Santa Barbara Basin foraminifer

- Review: 20261217T190015Z-santa-barbara-basin-rhizarian-intracellular-habitat
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:58:49.884268Z
- Finished UTC: 2026-12-17T19:00:15.420256Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Electron micrographs showed large vacuoles in the host endoplasm and small coccoid bacterial endobionts that sometimes formed short chains. Ten individuals contained measurable nitrate, averaging 570 ± 354 picomoles per individual. Seventeen individuals had no detectable nitrate. Volume-normalized values among the ten averaged 70 ± 49 millimoles per liter and reached 165 in one specimen.

## Scope And Provenance

Intracellular observations in one allogromiid foraminifer collected from Santa Barbara Basin sediments.

Selection: The curated Rhizaria owner explicitly includes foraminifera. The frozen hierarchy includes a Foraminifera child and supplies no sampled specimens of its own.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6b259c237e | data/habitats/host_associated/rhizaria.yaml | generated | rhizarian-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6b259c237e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6b259c237e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6b259c237e | The native validation passed. |

## Scientific And Domain Assessments

### Chemistry and bacterial occupancy of a rhizarian intracellular environment

evidence: supported. Targets: habitatmech:GOLD.6b259c237e.

Bernhard and colleagues sampled a single-celled, endobiont-bearing allogromiid foraminifer from marine sediments of the Santa Barbara Basin. This study directly examined an intracellular environment in a rhizarian host. Electron micrographs showed large vacuoles in the host endoplasm and small coccoid bacterial endobionts that sometimes formed short chains. Ten individuals contained measurable nitrate, averaging 570 ± 354 picomoles per individual. Seventeen individuals had no detectable nitrate. Volume-normalized values among the ten averaged 70 ± 49 millimoles per liter and reached 165 in one specimen. For the seven individuals with sufficient nitrate for an isotope measurement, the mean intracellular nitrate δ15N was 17.6 ± 0.2 per mille. In situ hybridization localized the bacterial signal inside the foraminifer. The authors also observed the nitrite-reductase gene probe signal in the endobionts. The localization supports a potential role in nitrogen cycling.

## Findings

### F1: An independently sampled foraminifer hosted internal bacteria and accumulated nitrate

minor / open / confirmed; issue key: santa-barbara-basin-rhizarian-intracellular-habitat.

Bernhard and colleagues sampled a single-celled, endobiont-bearing allogromiid foraminifer from marine sediments of the Santa Barbara Basin. This study directly examined an intracellular environment in a rhizarian host. Electron micrographs showed large vacuoles in the host endoplasm and small coccoid bacterial endobionts that sometimes formed short chains. Ten individuals contained measurable nitrate, averaging 570 ± 354 picomoles per individual. Seventeen individuals had no detectable nitrate. Volume-normalized values among the ten averaged 70 ± 49 millimoles per liter and reached 165 in one specimen. For the seven individuals with sufficient nitrate for an isotope measurement, the mean intracellular nitrate δ15N was 17.6 ± 0.2 per mille. In situ hybridization localized the bacterial signal inside the foraminifer. The authors also observed the nitrite-reductase gene probe signal in the endobionts. The localization supports a potential role in nitrogen cycling.

## Recommended Actions And Acceptance Checks

### ACT1

Add the endobiont compartment, specimen-level nitrate observations, and isotope and microscopy evidence for the sampled host.

- Preserve the observed nitrate heterogeneity across individual hosts.
- Keep whole-cell observations and spatial localization distinct from inferred vacuole chemistry or metabolic flux.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizaria.yaml; Native identity and source attestation | supports | The curated Rhizaria owner explicitly includes foraminifera. The frozen hierarchy includes a Foraminifera child and supplies no sampled specimens of its own. |
| E2 | https://doi.org/10.1038/ismej.2011.171; Field setting and Figure 1, Santa Barbara Basin material | supports | Bernhard and colleagues sampled a single-celled, endobiont-bearing allogromiid foraminifer from marine sediments of the Santa Barbara Basin. This study directly examined an intracellular environment in a rhizarian host. Electron micrographs showed large vacuoles in the host endoplasm and small coccoid bacterial endobionts that sometimes formed short chains. |
| E3 | https://doi.org/10.1038/ismej.2011.171; Results, intracellular nitrate and isotope measurements | supports | Ten individuals contained measurable nitrate, averaging 570 ± 354 picomoles per individual. Seventeen individuals had no detectable nitrate. Volume-normalized values among the ten averaged 70 ± 49 millimoles per liter and reached 165 in one specimen. For the seven individuals with sufficient nitrate for an isotope measurement, the mean intracellular nitrate δ15N was 17.6 ± 0.2 per mille. |
| E4 | https://doi.org/10.1038/ismej.2011.171; Results and gene localization figures, discussion of endobiont activity | supports | In situ hybridization localized the bacterial signal inside the foraminifer. The authors also observed the nitrite-reductase gene probe signal in the endobionts. The localization supports a potential role in nitrogen cycling. |

## Limits And Additional Notes

- The intracellular nitrate assay measured whole hosts. The authors inferred storage in vacuoles from microscopy and chemistry. Individual vacuole contents were not directly assayed.
- Gene localization supports functional potential. The assays did not isolate the endobiont contribution to whole-host nitrogen flux.
- The historical GOLD terms supply category and child context. The field specimens were independently collected.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T190015Z-santa-barbara-basin-rhizarian-intracellular-habitat
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrate storage and bacterial endobionts in a Santa Barbara Basin foraminifer
started_at: '2026-12-17T18:58:49.884268Z'
finished_at: '2026-12-17T19:00:15.420256Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original figures and quantitative results, checked
    the denominators for nitrate content and isotope measurements, and verified the
    two frozen GOLD paths.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Electron micrographs showed large vacuoles in the host endoplasm and small
  coccoid bacterial endobionts that sometimes formed short chains. Ten individuals
  contained measurable nitrate, averaging 570 ± 354 picomoles per individual. Seventeen
  individuals had no detectable nitrate. Volume-normalized values among the ten averaged
  70 ± 49 millimoles per liter and reached 165 in one specimen.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizaria.yaml
    sha256: 2d7f2f70423e11a7ef655fac6222c3751c70f39e02c8d513c992105a239ef199
    role: target
targets:
- target_id: habitatmech:GOLD.6b259c237e
  label: rhizarian-associated environment
  path: data/habitats/host_associated/rhizaria.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizaria.yaml
    role: Authoritative study graph
scope:
  description: Intracellular observations in one allogromiid foraminifer collected
    from Santa Barbara Basin sediments.
  selection: The curated Rhizaria owner explicitly includes foraminifera. The frozen
    hierarchy includes a Foraminifera child and supplies no sampled specimens of its
    own.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6b259c237e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizaria.yaml
  locator: Native identity and source attestation
  summary: The curated Rhizaria owner explicitly includes foraminifera. The frozen
    hierarchy includes a Foraminifera child and supplies no sampled specimens of its
    own.
  snapshot_sha256: 2d7f2f70423e11a7ef655fac6222c3751c70f39e02c8d513c992105a239ef199
  accessed_at: '2026-12-17T19:00:15.420256Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.171
  locator: Field setting and Figure 1, Santa Barbara Basin material
  summary: Bernhard and colleagues sampled a single-celled, endobiont-bearing allogromiid
    foraminifer from marine sediments of the Santa Barbara Basin. This study directly
    examined an intracellular environment in a rhizarian host. Electron micrographs
    showed large vacuoles in the host endoplasm and small coccoid bacterial endobionts
    that sometimes formed short chains.
  snapshot_sha256: ffa92e59981f2498be8ecc714b2170a4c77332ecb711c84d591ee74914960ac1
  accessed_at: '2026-12-17T19:00:15.420256Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.171
  locator: Results, intracellular nitrate and isotope measurements
  summary: Ten individuals contained measurable nitrate, averaging 570 ± 354 picomoles
    per individual. Seventeen individuals had no detectable nitrate. Volume-normalized
    values among the ten averaged 70 ± 49 millimoles per liter and reached 165 in
    one specimen. For the seven individuals with sufficient nitrate for an isotope
    measurement, the mean intracellular nitrate δ15N was 17.6 ± 0.2 per mille.
  snapshot_sha256: ffa92e59981f2498be8ecc714b2170a4c77332ecb711c84d591ee74914960ac1
  accessed_at: '2026-12-17T19:00:15.420256Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.171
  locator: Results and gene localization figures, discussion of endobiont activity
  summary: In situ hybridization localized the bacterial signal inside the foraminifer.
    The authors also observed the nitrite-reductase gene probe signal in the endobionts.
    The localization supports a potential role in nitrogen cycling.
  snapshot_sha256: ffa92e59981f2498be8ecc714b2170a4c77332ecb711c84d591ee74914960ac1
  accessed_at: '2026-12-17T19:00:15.420256Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizaria.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b259c237e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/santa-barbara-basin-rhizarian-intracellular-habitat/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b259c237e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/santa-barbara-basin-rhizarian-intracellular-habitat/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/santa-barbara-basin-rhizarian-intracellular-habitat/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b259c237e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Chemistry and bacterial occupancy of a rhizarian intracellular environment
  outcome: supported
  summary: Bernhard and colleagues sampled a single-celled, endobiont-bearing allogromiid
    foraminifer from marine sediments of the Santa Barbara Basin. This study directly
    examined an intracellular environment in a rhizarian host. Electron micrographs
    showed large vacuoles in the host endoplasm and small coccoid bacterial endobionts
    that sometimes formed short chains. Ten individuals contained measurable nitrate,
    averaging 570 ± 354 picomoles per individual. Seventeen individuals had no detectable
    nitrate. Volume-normalized values among the ten averaged 70 ± 49 millimoles per
    liter and reached 165 in one specimen. For the seven individuals with sufficient
    nitrate for an isotope measurement, the mean intracellular nitrate δ15N was 17.6
    ± 0.2 per mille. In situ hybridization localized the bacterial signal inside the
    foraminifer. The authors also observed the nitrite-reductase gene probe signal
    in the endobionts. The localization supports a potential role in nitrogen cycling.
  target_ids:
  - habitatmech:GOLD.6b259c237e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: santa-barbara-basin-rhizarian-intracellular-habitat
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An independently sampled foraminifer hosted internal bacteria and accumulated
    nitrate
  description: Bernhard and colleagues sampled a single-celled, endobiont-bearing
    allogromiid foraminifer from marine sediments of the Santa Barbara Basin. This
    study directly examined an intracellular environment in a rhizarian host. Electron
    micrographs showed large vacuoles in the host endoplasm and small coccoid bacterial
    endobionts that sometimes formed short chains. Ten individuals contained measurable
    nitrate, averaging 570 ± 354 picomoles per individual. Seventeen individuals had
    no detectable nitrate. Volume-normalized values among the ten averaged 70 ± 49
    millimoles per liter and reached 165 in one specimen. For the seven individuals
    with sufficient nitrate for an isotope measurement, the mean intracellular nitrate
    δ15N was 17.6 ± 0.2 per mille. In situ hybridization localized the bacterial signal
    inside the foraminifer. The authors also observed the nitrite-reductase gene probe
    signal in the endobionts. The localization supports a potential role in nitrogen
    cycling.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.6b259c237e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizaria.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the endobiont compartment, specimen-level nitrate observations,
    and isotope and microscopy evidence for the sampled host.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the observed nitrate heterogeneity across individual hosts.
  - Keep whole-cell observations and spatial localization distinct from inferred vacuole
    chemistry or metabolic flux.
  target_ids:
  - habitatmech:GOLD.6b259c237e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizaria.yaml
    role: Authoritative study graph
limitations:
- The intracellular nitrate assay measured whole hosts. The authors inferred storage
  in vacuoles from microscopy and chemistry. Individual vacuole contents were not
  directly assayed.
- Gene localization supports functional potential. The assays did not isolate the
  endobiont contribution to whole-host nitrogen flux.
- The historical GOLD terms supply category and child context. The field specimens
  were independently collected.
related_reviews: []
```
