# Elemental contrast in Santana fossil fish preserved in sedimentary concretions

- Review: 20261217T054242Z-santana-fossil-fish-element-maps
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T05:41:01.612034Z
- Finished UTC: 2026-12-17T05:42:42.811037Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the fin-ray cross section, bone produced a brighter phosphorus signal than the enveloping mineralized muscle fibres in the same field. The calcium map of the same cross section resolved the fin ray and surrounding muscle. The authors reported no visible calcium brightness contrast between the two tissue types.

## Scope And Provenance

Martill, Wilby and Williams examined sections from several fossil fishes of the genera Notelops and Rhacolepis preserved in Cretaceous Santana Formation concretions in Brazil.

Selection: The two GOLD nodes on the fish-remains path identify fossilized fish remains. The frozen row has zero direct counts. HabitatMech defines this material as mineralized fish remains preserved in sedimentary rock and retains fossil material as its broader class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.76df031f74 | data/habitats/host_associated/fossilized_remains__19772eb4.yaml | generated | fossilized fish remains |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.76df031f74 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.76df031f74 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.76df031f74 | The native validation passed. |

## Scientific And Domain Assessments

### Matched elemental maps of fin rays and muscle fibres

evidence: supported. Targets: habitatmech:GOLD.76df031f74.

Each row of Text-figure 2 compares an electron image, a phosphorus map and a calcium map of the same microscopic field. Differences in brightness within an element map are qualitative. The authors do not supply calibrated concentrations, specimen identifiers for individual panels or the number of independent fish contributing to each contrast. The maps describe spatial variation in already-fossilized tissue. They provide no before-and-after mineralization record or rate of phosphorus uptake. Map intensities cannot be compared quantitatively between the phosphorus and calcium channels.

## Findings

### F1: The fossilized fish remains record lacks the measured tissue-specific elemental contrasts from the Santana Formation

minor / open / confirmed; issue key: santana-fossil-fish-element-maps.

The two GOLD nodes on the fish-remains path identify fossilized fish remains. The frozen row has zero direct counts. HabitatMech defines this material as mineralized fish remains preserved in sedimentary rock and retains fossil material as its broader class. In the fin-ray cross section, bone produced a brighter phosphorus signal than the enveloping mineralized muscle fibres in the same field.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed contrasts in elemental-map intensity in Santana Formation fossil fish sections.

- Preserve the fish-fossil identity, source nodes, zero counts and native parent.
- Retain the visual calcium comparison alongside the positive phosphorus contrast in the same fin-ray field.
- Distinguish the muscle-block comparison and avoid concentration or rate estimates from qualitative maps.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Fish &gt; Remains &gt; Fossilized remains, GOLD 7586 and 7587 | supports | The two GOLD nodes on the fish-remains path identify fossilized fish remains. The frozen row has zero direct counts. HabitatMech defines this material as mineralized fish remains preserved in sedimentary rock and retains fossil material as its broader class. |
| E2 | reviews/structured/20261109T181028Z-fossilized_remains__19772eb4-record/review.yaml; November native identity and source review | supports | The two GOLD nodes on the fish-remains path identify fossilized fish remains. The frozen row has zero direct counts. HabitatMech defines this material as mineralized fish remains preserved in sedimentary rock and retains fossil material as its broader class. |
| E3 | curation/decisions.tsv; Exact decision and definition rows | supports | The native decision and definition notes cite PMID 26659141. Europe PMC identifies that paper as a study of thalamocortical projections (DOI 10.1038/ncomms10232). It supplies no evidence about fish fossils. The proposed graph cites the original Santana observations. The note repair requires its own review. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/26659141/; Title and DOI of PMID 26659141 | supports | The native decision and definition notes cite PMID 26659141. Europe PMC identifies that paper as a study of thalamocortical projections (DOI 10.1038/ncomms10232). It supplies no evidence about fish fossils. The proposed graph cites the original Santana observations. The note repair requires its own review. |
| E5 | https://palass.org/sites/default/files/media/publications/palaeontology/volume_35/vol35_part4_pp869-874.pdf; pp. 869–873, Materials, Methods and Text-figure 2 | supports | Martill, Wilby and Williams examined sections from several fossil fishes of the genera Notelops and Rhacolepis preserved in Cretaceous Santana Formation concretions in Brazil. Each row of Text-figure 2 compares an electron image, a phosphorus map and a calcium map of the same microscopic field. Differences in brightness within an element map are qualitative. The authors do not supply calibrated concentrations, specimen identifiers for individual panels or the number of independent fish contributing to each contrast. |
| E6 | https://palass.org/sites/default/files/media/publications/palaeontology/volume_35/vol35_part4_pp869-874.pdf; Text-figure 2D–F and caption on pp. 872–873 | supports | In the fin-ray cross section, bone produced a brighter phosphorus signal than the enveloping mineralized muscle fibres in the same field. The calcium map of the same cross section resolved the fin ray and surrounding muscle. The authors reported no visible calcium brightness contrast between the two tissue types. |
| E7 | https://palass.org/sites/default/files/media/publications/palaeontology/volume_35/vol35_part4_pp869-874.pdf; Text-figure 2A–C and text on p. 873 | supports | In another section, both layers of muscle fibres could be traced in the phosphorus map. The lower fibres gave a weaker phosphorus signal than the upper fibres and were much less evident in the corresponding electron image. The maps describe spatial variation in already-fossilized tissue. They provide no before-and-after mineralization record or rate of phosphorus uptake. Map intensities cannot be compared quantitatively between the phosphorus and calcium channels. |

## Limits And Additional Notes

- The maps describe spatial variation in already-fossilized tissue. They provide no before-and-after mineralization record or rate of phosphorus uptake. Map intensities cannot be compared quantitatively between the phosphorus and calcium channels.
- Each row of Text-figure 2 compares an electron image, a phosphorus map and a calcium map of the same microscopic field. Differences in brightness within an element map are qualitative. The authors do not supply calibrated concentrations, specimen identifiers for individual panels or the number of independent fish contributing to each contrast.
- The native decision and definition notes cite PMID 26659141. Europe PMC identifies that paper as a study of thalamocortical projections (DOI 10.1038/ncomms10232). It supplies no evidence about fish fossils. The proposed graph cites the original Santana observations. The note repair requires its own review.
- Banks Island fossil shark teeth were recovered as loose finds on unconsolidated sands. They do not establish a rock enclosure for the individual specimens.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T054242Z-santana-fossil-fish-element-maps
kind: record
repository: CultureBotAI/HabitatMech
title: Elemental contrast in Santana fossil fish preserved in sedimentary concretions
started_at: '2026-12-17T05:41:01.612034Z'
finished_at: '2026-12-17T05:42:42.811037Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader checked Text-figure 2A–F. Sections of
    several Notelops and Rhacolepis fish from Santana Formation concretions were studied.
    In one field the fin-ray bone has a visibly stronger phosphorus signal than its
    surrounding muscle, while its calcium map yields no stated tissue contrast. Another
    field shows stronger phosphorus in upper than lower muscle fibres. The intensities
    are relative, with no panel-specific specimen count, concentration or rate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the fin-ray cross section, bone produced a brighter phosphorus signal
  than the enveloping mineralized muscle fibres in the same field. The calcium map
  of the same cross section resolved the fin ray and surrounding muscle. The authors
  reported no visible calcium brightness contrast between the two tissue types.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/fossilized_remains__19772eb4.yaml
    sha256: 08cd1d3d38ca358878017c13f22b61833c7fab2a6f397f98f603f1b31c6ffcf7
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261109T181028Z-fossilized_remains__19772eb4-record/review.yaml
    sha256: 05c9e33893201067fadbcc7414cc402a91966c51412d81ef1bd6ee342a43bd63
    role: context
targets:
- target_id: habitatmech:GOLD.76df031f74
  label: fossilized fish remains
  path: data/habitats/host_associated/fossilized_remains__19772eb4.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossilized_remains__19772eb4.yaml
    role: Authoritative study graph
scope:
  description: Martill, Wilby and Williams examined sections from several fossil fishes
    of the genera Notelops and Rhacolepis preserved in Cretaceous Santana Formation
    concretions in Brazil.
  selection: The two GOLD nodes on the fish-remains path identify fossilized fish
    remains. The frozen row has zero direct counts. HabitatMech defines this material
    as mineralized fish remains preserved in sedimentary rock and retains fossil material
    as its broader class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.76df031f74
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Fish > Remains > Fossilized remains, GOLD 7586 and 7587
  summary: The two GOLD nodes on the fish-remains path identify fossilized fish remains.
    The frozen row has zero direct counts. HabitatMech defines this material as mineralized
    fish remains preserved in sedimentary rock and retains fossil material as its
    broader class.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261109T181028Z-fossilized_remains__19772eb4-record/review.yaml
  locator: November native identity and source review
  summary: The two GOLD nodes on the fish-remains path identify fossilized fish remains.
    The frozen row has zero direct counts. HabitatMech defines this material as mineralized
    fish remains preserved in sedimentary rock and retains fossil material as its
    broader class.
  snapshot_sha256: 05c9e33893201067fadbcc7414cc402a91966c51412d81ef1bd6ee342a43bd63
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact decision and definition rows
  summary: The native decision and definition notes cite PMID 26659141. Europe PMC
    identifies that paper as a study of thalamocortical projections (DOI 10.1038/ncomms10232).
    It supplies no evidence about fish fossils. The proposed graph cites the original
    Santana observations. The note repair requires its own review.
  snapshot_sha256: b81f28f25f6f35c79b4423824f532c71537edaad0d7fc81fa9aac29005e7d70c
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26659141/
  locator: Title and DOI of PMID 26659141
  summary: The native decision and definition notes cite PMID 26659141. Europe PMC
    identifies that paper as a study of thalamocortical projections (DOI 10.1038/ncomms10232).
    It supplies no evidence about fish fossils. The proposed graph cites the original
    Santana observations. The note repair requires its own review.
  snapshot_sha256: ed2cc824f886ea12be5cb969697fbc96e2a7e3e538b6c3ac13800ae6dac683b6
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://palass.org/sites/default/files/media/publications/palaeontology/volume_35/vol35_part4_pp869-874.pdf
  locator: pp. 869–873, Materials, Methods and Text-figure 2
  summary: Martill, Wilby and Williams examined sections from several fossil fishes
    of the genera Notelops and Rhacolepis preserved in Cretaceous Santana Formation
    concretions in Brazil. Each row of Text-figure 2 compares an electron image, a
    phosphorus map and a calcium map of the same microscopic field. Differences in
    brightness within an element map are qualitative. The authors do not supply calibrated
    concentrations, specimen identifiers for individual panels or the number of independent
    fish contributing to each contrast.
  snapshot_sha256: 54a02331acfefa313a0d21412f8261ab1e7aa0de01636979c8aacf53508b642b
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://palass.org/sites/default/files/media/publications/palaeontology/volume_35/vol35_part4_pp869-874.pdf
  locator: Text-figure 2D–F and caption on pp. 872–873
  summary: In the fin-ray cross section, bone produced a brighter phosphorus signal
    than the enveloping mineralized muscle fibres in the same field. The calcium map
    of the same cross section resolved the fin ray and surrounding muscle. The authors
    reported no visible calcium brightness contrast between the two tissue types.
  snapshot_sha256: 54a02331acfefa313a0d21412f8261ab1e7aa0de01636979c8aacf53508b642b
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://palass.org/sites/default/files/media/publications/palaeontology/volume_35/vol35_part4_pp869-874.pdf
  locator: Text-figure 2A–C and text on p. 873
  summary: In another section, both layers of muscle fibres could be traced in the
    phosphorus map. The lower fibres gave a weaker phosphorus signal than the upper
    fibres and were much less evident in the corresponding electron image. The maps
    describe spatial variation in already-fossilized tissue. They provide no before-and-after
    mineralization record or rate of phosphorus uptake. Map intensities cannot be
    compared quantitatively between the phosphorus and calcium channels.
  snapshot_sha256: 54a02331acfefa313a0d21412f8261ab1e7aa0de01636979c8aacf53508b642b
  accessed_at: '2026-12-17T05:42:42.811037Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/fossilized_remains__19772eb4.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.76df031f74
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/santana-fossil-fish-element-maps/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.76df031f74
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/santana-fossil-fish-element-maps/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/santana-fossil-fish-element-maps/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.76df031f74
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Matched elemental maps of fin rays and muscle fibres
  outcome: supported
  summary: Each row of Text-figure 2 compares an electron image, a phosphorus map
    and a calcium map of the same microscopic field. Differences in brightness within
    an element map are qualitative. The authors do not supply calibrated concentrations,
    specimen identifiers for individual panels or the number of independent fish contributing
    to each contrast. The maps describe spatial variation in already-fossilized tissue.
    They provide no before-and-after mineralization record or rate of phosphorus uptake.
    Map intensities cannot be compared quantitatively between the phosphorus and calcium
    channels.
  target_ids:
  - habitatmech:GOLD.76df031f74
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
  issue_key: santana-fossil-fish-element-maps
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The fossilized fish remains record lacks the measured tissue-specific elemental
    contrasts from the Santana Formation
  description: The two GOLD nodes on the fish-remains path identify fossilized fish
    remains. The frozen row has zero direct counts. HabitatMech defines this material
    as mineralized fish remains preserved in sedimentary rock and retains fossil material
    as its broader class. In the fin-ray cross section, bone produced a brighter phosphorus
    signal than the enveloping mineralized muscle fibres in the same field.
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
  - habitatmech:GOLD.76df031f74
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossilized_remains__19772eb4.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed contrasts in elemental-map intensity in Santana Formation
    fossil fish sections.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the fish-fossil identity, source nodes, zero counts and native parent.
  - Retain the visual calcium comparison alongside the positive phosphorus contrast
    in the same fin-ray field.
  - Distinguish the muscle-block comparison and avoid concentration or rate estimates
    from qualitative maps.
  target_ids:
  - habitatmech:GOLD.76df031f74
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossilized_remains__19772eb4.yaml
    role: Authoritative study graph
limitations:
- The maps describe spatial variation in already-fossilized tissue. They provide no
  before-and-after mineralization record or rate of phosphorus uptake. Map intensities
  cannot be compared quantitatively between the phosphorus and calcium channels.
- Each row of Text-figure 2 compares an electron image, a phosphorus map and a calcium
  map of the same microscopic field. Differences in brightness within an element map
  are qualitative. The authors do not supply calibrated concentrations, specimen identifiers
  for individual panels or the number of independent fish contributing to each contrast.
- The native decision and definition notes cite PMID 26659141. Europe PMC identifies
  that paper as a study of thalamocortical projections (DOI 10.1038/ncomms10232).
  It supplies no evidence about fish fossils. The proposed graph cites the original
  Santana observations. The note repair requires its own review.
- Banks Island fossil shark teeth were recovered as loose finds on unconsolidated
  sands. They do not establish a rock enclosure for the individual specimens.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261109T181028Z-fossilized_remains__19772eb4-record
  relationship: follows_up
```
