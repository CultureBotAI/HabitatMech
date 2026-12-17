# Evidence for bioerosion in a Pysht Formation fossil marine bird

- Review: 20261217T071047Z-pysht-fossil-avian-bone-bioerosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:08:11.590503Z
- Finished UTC: 2026-12-17T07:10:47.661790Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The smooth surface of the scanned vertebra had 35 borings per cm². The highest reported local density on the same skeleton’s femur was 40 per cm² just below the head. The vertebral openings reached 0.3 mm in diameter. X-ray microtomography traced the openings in one vertebra into interconnected cavities beneath its surface. Remaining bone above these cavities was often only 0.1–0.2 mm thick. One bore also intersected a pre-existing trabecular cavity.

## Scope And Provenance

Kiel, Kahl and Goedert examined two partial early Oligocene plotopterid bird skeletons recovered in sedimentary concretions near Murdock Creek, Washington, from the Pysht Formation. Measurements were made on the collected bones. Their quantitative site comparisons and vertebral scan refer to Tonsala hildegardae specimen UWBM 86873.

Selection: The GOLD avian fossil-remains path contains two category nodes and zero direct organism counts. The curated record covers mineralized or permineralized bird remains in geological strata.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4af8939c1f | data/habitats/host_associated/fossilized_remains.yaml | generated | fossilized avian remains |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4af8939c1f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4af8939c1f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4af8939c1f | The native validation passed. |

## Scientific And Domain Assessments

### Surface borings and internal cavities in two bones of one fossil bird

evidence: supported. Targets: habitatmech:GOLD.4af8939c1f.

These are local opening densities and cavity dimensions in one skeleton. The holes and their connections record removal of bone. Attribution to Osedax rests on trace morphology. The study provides no measured formation rate or count of individual animals.

## Findings

### F1: The avian fossil record lacks the documented physical traces of bone bioerosion in a Pysht Formation bird

minor / open / confirmed; issue key: pysht-fossil-avian-bone-bioerosion.

Kiel, Kahl and Goedert examined two partial early Oligocene plotopterid bird skeletons recovered in sedimentary concretions near Murdock Creek, Washington, from the Pysht Formation. Measurements were made on the collected bones. Their quantitative site comparisons and vertebral scan refer to Tonsala hildegardae specimen UWBM 86873. X-ray microtomography traced the openings in one vertebra into interconnected cavities beneath its surface. Remaining bone above these cavities was often only 0.1–0.2 mm thick. One bore also intersected a pre-existing trabecular cavity.

## Recommended Actions And Acceptance Checks

### ACT1

Record the measured density of surface borings and the connected network of subsurface cavities in UWBM 86873.

- Identify the vertebra and femur as parts of one fossil bird.
- Report local opening densities on their measured area basis and the thickness of surviving bone.
- Preserve the evidence that one bore intersected a natural cavity and the qualified trace-maker attribution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Host-associated &gt; Birds &gt; Remains &gt; Fossilized remains | supports | The GOLD avian fossil-remains path contains two category nodes and zero direct organism counts. The curated record covers mineralized or permineralized bird remains in geological strata. |
| E2 | reviews/structured/20261109T181027Z-fossilized_remains-record/review.yaml; November record review | supports | The November record review accepted the frozen broad material and reported no directed study of a particular specimen. The Pysht skeletons provide independent evidence for this material class. |
| E3 | https://doi.org/10.1007/s00114-010-0740-5; Materials and methods and Figure 1a–b | supports | Kiel, Kahl and Goedert examined two partial early Oligocene plotopterid bird skeletons recovered in sedimentary concretions near Murdock Creek, Washington, from the Pysht Formation. Measurements were made on the collected bones. Their quantitative site comparisons and vertebral scan refer to Tonsala hildegardae specimen UWBM 86873. The smooth surface of the scanned vertebra had 35 borings per cm². The highest reported local density on the same skeleton’s femur was 40 per cm² just below the head. The vertebral openings reached 0.3 mm in diameter. |
| E4 | https://doi.org/10.1007/s00114-010-0740-5; Results and Figure 1c–f | supports | X-ray microtomography traced the openings in one vertebra into interconnected cavities beneath its surface. Remaining bone above these cavities was often only 0.1–0.2 mm thick. One bore also intersected a pre-existing trabecular cavity. These are local opening densities and cavity dimensions in one skeleton. The holes and their connections record removal of bone. Attribution to Osedax rests on trace morphology. The study provides no measured formation rate or count of individual animals. |

## Limits And Additional Notes

- These are local opening densities and cavity dimensions in one skeleton. The holes and their connections record removal of bone. Attribution to Osedax rests on trace morphology. The study provides no measured formation rate or count of individual animals.
- An opening nearly 1 mm across was found near the proximal end of the femur in UWBM 86873. The separately collected, unnamed specimen UWBM 86875 bore a 1.5-mm opening near the distal end of a femur. Neither exception is a vertebral opening.
- The two October source notes cite PMID 26659141, an article about neuronal projections. That citation supplies no evidence for fossilized bird remains. The scientific graph uses the independently verified Pysht material. Correction of the source notes is a separate action.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T071047Z-pysht-fossil-avian-bone-bioerosion
kind: record
repository: CultureBotAI/HabitatMech
title: Evidence for bioerosion in a Pysht Formation fossil marine bird
started_at: '2026-12-17T07:08:11.590503Z'
finished_at: '2026-12-17T07:10:47.661790Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader checked original Figure 1 and Results
    against both specimen accession numbers, the two localized densities, roof thickness
    and the communication with a pre-existing trabecular cavity.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The smooth surface of the scanned vertebra had 35 borings per cm². The highest
  reported local density on the same skeleton’s femur was 40 per cm² just below the
  head. The vertebral openings reached 0.3 mm in diameter. X-ray microtomography traced
  the openings in one vertebra into interconnected cavities beneath its surface. Remaining
  bone above these cavities was often only 0.1–0.2 mm thick. One bore also intersected
  a pre-existing trabecular cavity.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/fossilized_remains.yaml
    sha256: 61ff1ccb14021822e2770b914ff319afa8957ba6a4c708812564bcc8c9157455
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261109T181027Z-fossilized_remains-record/review.yaml
    sha256: ab91cc8a48e0afbc90838084daa8e344e6088e73e414c1d7e9006b69b237eab6
    role: context
targets:
- target_id: habitatmech:GOLD.4af8939c1f
  label: fossilized avian remains
  path: data/habitats/host_associated/fossilized_remains.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossilized_remains.yaml
    role: Authoritative study graph
scope:
  description: Kiel, Kahl and Goedert examined two partial early Oligocene plotopterid
    bird skeletons recovered in sedimentary concretions near Murdock Creek, Washington,
    from the Pysht Formation. Measurements were made on the collected bones. Their
    quantitative site comparisons and vertebral scan refer to Tonsala hildegardae
    specimen UWBM 86873.
  selection: The GOLD avian fossil-remains path contains two category nodes and zero
    direct organism counts. The curated record covers mineralized or permineralized
    bird remains in geological strata.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4af8939c1f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Host-associated > Birds > Remains > Fossilized remains
  summary: The GOLD avian fossil-remains path contains two category nodes and zero
    direct organism counts. The curated record covers mineralized or permineralized
    bird remains in geological strata.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T07:10:47.661790Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261109T181027Z-fossilized_remains-record/review.yaml
  locator: November record review
  summary: The November record review accepted the frozen broad material and reported
    no directed study of a particular specimen. The Pysht skeletons provide independent
    evidence for this material class.
  snapshot_sha256: ab91cc8a48e0afbc90838084daa8e344e6088e73e414c1d7e9006b69b237eab6
  accessed_at: '2026-12-17T07:10:47.661790Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s00114-010-0740-5
  locator: Materials and methods and Figure 1a–b
  summary: Kiel, Kahl and Goedert examined two partial early Oligocene plotopterid
    bird skeletons recovered in sedimentary concretions near Murdock Creek, Washington,
    from the Pysht Formation. Measurements were made on the collected bones. Their
    quantitative site comparisons and vertebral scan refer to Tonsala hildegardae
    specimen UWBM 86873. The smooth surface of the scanned vertebra had 35 borings
    per cm². The highest reported local density on the same skeleton’s femur was 40
    per cm² just below the head. The vertebral openings reached 0.3 mm in diameter.
  snapshot_sha256: 1ce573ebd775b80045a87997b8db4cd79846dd91bf9e1054332bdefd30943857
  accessed_at: '2026-12-17T07:10:47.661790Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s00114-010-0740-5
  locator: Results and Figure 1c–f
  summary: X-ray microtomography traced the openings in one vertebra into interconnected
    cavities beneath its surface. Remaining bone above these cavities was often only
    0.1–0.2 mm thick. One bore also intersected a pre-existing trabecular cavity.
    These are local opening densities and cavity dimensions in one skeleton. The holes
    and their connections record removal of bone. Attribution to Osedax rests on trace
    morphology. The study provides no measured formation rate or count of individual
    animals.
  snapshot_sha256: 1ce573ebd775b80045a87997b8db4cd79846dd91bf9e1054332bdefd30943857
  accessed_at: '2026-12-17T07:10:47.661790Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/fossilized_remains.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4af8939c1f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/pysht-fossil-avian-bone-bioerosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4af8939c1f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/pysht-fossil-avian-bone-bioerosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/pysht-fossil-avian-bone-bioerosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4af8939c1f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Surface borings and internal cavities in two bones of one fossil bird
  outcome: supported
  summary: These are local opening densities and cavity dimensions in one skeleton.
    The holes and their connections record removal of bone. Attribution to Osedax
    rests on trace morphology. The study provides no measured formation rate or count
    of individual animals.
  target_ids:
  - habitatmech:GOLD.4af8939c1f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: pysht-fossil-avian-bone-bioerosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The avian fossil record lacks the documented physical traces of bone bioerosion
    in a Pysht Formation bird
  description: Kiel, Kahl and Goedert examined two partial early Oligocene plotopterid
    bird skeletons recovered in sedimentary concretions near Murdock Creek, Washington,
    from the Pysht Formation. Measurements were made on the collected bones. Their
    quantitative site comparisons and vertebral scan refer to Tonsala hildegardae
    specimen UWBM 86873. X-ray microtomography traced the openings in one vertebra
    into interconnected cavities beneath its surface. Remaining bone above these cavities
    was often only 0.1–0.2 mm thick. One bore also intersected a pre-existing trabecular
    cavity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.4af8939c1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossilized_remains.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the measured density of surface borings and the connected network
    of subsurface cavities in UWBM 86873.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the vertebra and femur as parts of one fossil bird.
  - Report local opening densities on their measured area basis and the thickness
    of surviving bone.
  - Preserve the evidence that one bore intersected a natural cavity and the qualified
    trace-maker attribution.
  target_ids:
  - habitatmech:GOLD.4af8939c1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossilized_remains.yaml
    role: Authoritative study graph
limitations:
- These are local opening densities and cavity dimensions in one skeleton. The holes
  and their connections record removal of bone. Attribution to Osedax rests on trace
  morphology. The study provides no measured formation rate or count of individual
  animals.
- An opening nearly 1 mm across was found near the proximal end of the femur in UWBM
  86873. The separately collected, unnamed specimen UWBM 86875 bore a 1.5-mm opening
  near the distal end of a femur. Neither exception is a vertebral opening.
- The two October source notes cite PMID 26659141, an article about neuronal projections.
  That citation supplies no evidence for fossilized bird remains. The scientific graph
  uses the independently verified Pysht material. Correction of the source notes is
  a separate action.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261109T181027Z-fossilized_remains-record
  relationship: follows_up
```
