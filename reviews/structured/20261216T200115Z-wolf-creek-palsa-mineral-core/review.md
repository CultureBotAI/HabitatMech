# Ice lenses and moisture in the mineral core of Wolf Creek Palsa 10

- Review: 20261216T200115Z-wolf-creek-palsa-mineral-core
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T19:59:45.516683Z
- Finished UTC: 2026-12-16T20:01:15.421611Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A core through a growing palsa at Wolf Creek showed thin ice lenses within frozen sands and silts beneath peat. Ice and moisture content increased down the mineral part of the core.

## Scope And Provenance

The organic-bearing sands and silts below the peat of Wolf Creek Palsa 10.

Selection: The native record denotes a core from the mineral soil beneath a palsa. The field team distinguished peat, mineral sediment and basal massive ice in their core. The graph concerns the mineral section at this named site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0c9fbc33cb97323ad48110b57c1c8468218f7955.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d732aac660 | data/habitats/terrestrial/mineral_soil_core.yaml | generated | palsa mineral soil core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |

## Scientific And Domain Assessments

### Freezing structures and water content in a palsa mineral core

evidence: supported. Targets: habitatmech:GOLD.d732aac660.

Coultish and Lewkowicz cored Palsa 10 at Wolf Creek in the southern Yukon. A 20 cm peat cover overlaid organic-bearing sands and silts. The frost table was at 36 cm on 5 August 2001, and unfrozen sediment lay below 146 cm. In the frozen mineral material below the frost table, estimated visible ice increased from 15% near the top to 40% above the basal ice body. Gravimetric moisture increased over the same interval from 65% to 110%. Thin, discontinuous ice lenses recurred through the sediment. The authors interpreted these structures as evidence that ice segregation operated in the growing palsa. They left open an intrusive origin for the separate 22 cm basal ice body.

## Findings

### F1: The Wolf Creek core adds direct evidence of ice segregation in mineral sediment

minor / open / confirmed; issue key: wolf-creek-palsa-mineral-core.

Coultish and Lewkowicz cored Palsa 10 at Wolf Creek in the southern Yukon. A 20 cm peat cover overlaid organic-bearing sands and silts. The frost table was at 36 cm on 5 August 2001, and unfrozen sediment lay below 146 cm. In the frozen mineral material below the frost table, estimated visible ice increased from 15% near the top to 40% above the basal ice body. Gravimetric moisture increased over the same interval from 65% to 110%. Thin, discontinuous ice lenses recurred through the sediment. The authors interpreted these structures as evidence that ice segregation operated in the growing palsa. They left open an intrusive origin for the separate 22 cm basal ice body.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Wolf Creek cryostratigraphic observations and the authors’ bounded interpretation.

- Identify the mineral section beneath the measured peat thickness.
- Keep estimated visible ice distinct from gravimetric moisture.
- Restrict the segregation interpretation to the thin lenses.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil_core.yaml; Native identity and source attestation | supports | The native record denotes a core from the mineral soil beneath a palsa. The field team distinguished peat, mineral sediment and basal massive ice in their core. The graph concerns the mineral section at this named site. |
| E2 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf; Section 4.1 and Figure 3, core from Palsa 10. | supports | A core through a growing palsa at Wolf Creek showed thin ice lenses within frozen sands and silts beneath peat. Ice and moisture content increased down the mineral part of the core. |
| E3 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf; Field methods and section 4.1, Palsa 10 core stratigraphy. | supports | Coultish and Lewkowicz cored Palsa 10 at Wolf Creek in the southern Yukon. A 20 cm peat cover overlaid organic-bearing sands and silts. The frost table was at 36 cm on 5 August 2001, and unfrozen sediment lay below 146 cm. |
| E4 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf; Section 4.1 and Figure 3, down-core moisture and visible ice. | supports | In the frozen mineral material below the frost table, estimated visible ice increased from 15% near the top to 40% above the basal ice body. Gravimetric moisture increased over the same interval from 65% to 110%. |
| E5 | https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf; Section 4.1, cryostructure and interpretation of the basal ice. | supports | Thin, discontinuous ice lenses recurred through the sediment. The authors interpreted these structures as evidence that ice segregation operated in the growing palsa. They left open an intrusive origin for the separate 22 cm basal ice body. |

## Limits And Additional Notes

- This depth profile is from one aggrading palsa. The moisture measurements describe differences between positions in the core.
- The basal massive ice could have formed by segregation or intrusion. The study did not resolve its origin.
- The paper supplies independent field evidence and does not identify the geographic origin of a GOLD specimen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T200115Z-wolf-creek-palsa-mineral-core
kind: record
repository: CultureBotAI/HabitatMech
title: Ice lenses and moisture in the mineral core of Wolf Creek Palsa 10
started_at: '2026-12-16T19:59:45.516683Z'
finished_at: '2026-12-16T20:01:15.421611Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read section 4.1 and Figure 3 against the coring and water-content
    methods, separating the mineral matrix, ice lenses and basal ice.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A core through a growing palsa at Wolf Creek showed thin ice lenses within
  frozen sands and silts beneath peat. Ice and moisture content increased down the
  mineral part of the core.
source:
  git_revision: 0c9fbc33cb97323ad48110b57c1c8468218f7955
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: 7610b9cb9f1f6de6221add7f3e28cc56f69772b6ae3ec92084c6b1100eed1491
    role: target
  - path: reviews/structured/20261215T121703Z-palsa-enrichment-culture-design/review.yaml
    sha256: 39f99aa548f062fda0d679dc7c668082bb49e0a88d59e633cc7a5f2ac55b7832
    role: context
targets:
- target_id: habitatmech:GOLD.d732aac660
  label: palsa mineral soil core
  path: data/habitats/terrestrial/mineral_soil_core.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
scope:
  description: The organic-bearing sands and silts below the peat of Wolf Creek Palsa
    10.
  selection: The native record denotes a core from the mineral soil beneath a palsa.
    The field team distinguished peat, mineral sediment and basal massive ice in their
    core. The graph concerns the mineral section at this named site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d732aac660
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil_core.yaml
  locator: Native identity and source attestation
  summary: The native record denotes a core from the mineral soil beneath a palsa.
    The field team distinguished peat, mineral sediment and basal massive ice in their
    core. The graph concerns the mineral section at this named site.
  snapshot_sha256: 7610b9cb9f1f6de6221add7f3e28cc56f69772b6ae3ec92084c6b1100eed1491
  accessed_at: '2026-12-16T20:01:15.421611Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf
  locator: Section 4.1 and Figure 3, core from Palsa 10.
  summary: A core through a growing palsa at Wolf Creek showed thin ice lenses within
    frozen sands and silts beneath peat. Ice and moisture content increased down the
    mineral part of the core.
  snapshot_sha256: 196bcb8fecabce1a99c982bb513a874a2f96584ff4e6c4493c89716852b0e53f
  accessed_at: '2026-12-16T20:01:15.421611Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf
  locator: Field methods and section 4.1, Palsa 10 core stratigraphy.
  summary: Coultish and Lewkowicz cored Palsa 10 at Wolf Creek in the southern Yukon.
    A 20 cm peat cover overlaid organic-bearing sands and silts. The frost table was
    at 36 cm on 5 August 2001, and unfrozen sediment lay below 146 cm.
  snapshot_sha256: 196bcb8fecabce1a99c982bb513a874a2f96584ff4e6c4493c89716852b0e53f
  accessed_at: '2026-12-16T20:01:15.421611Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf
  locator: Section 4.1 and Figure 3, down-core moisture and visible ice.
  summary: In the frozen mineral material below the frost table, estimated visible
    ice increased from 15% near the top to 40% above the basal ice body. Gravimetric
    moisture increased over the same interval from 65% to 110%.
  snapshot_sha256: 196bcb8fecabce1a99c982bb513a874a2f96584ff4e6c4493c89716852b0e53f
  accessed_at: '2026-12-16T20:01:15.421611Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.arlis.org/docs/vol1/ICOP/55700698/Pdf/Chapter_030.pdf
  locator: Section 4.1, cryostructure and interpretation of the basal ice.
  summary: Thin, discontinuous ice lenses recurred through the sediment. The authors
    interpreted these structures as evidence that ice segregation operated in the
    growing palsa. They left open an intrusive origin for the separate 22 cm basal
    ice body.
  snapshot_sha256: 196bcb8fecabce1a99c982bb513a874a2f96584ff4e6c4493c89716852b0e53f
  accessed_at: '2026-12-16T20:01:15.421611Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil_core.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/wolf-creek-palsa-mineral-core/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/wolf-creek-palsa-mineral-core/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/wolf-creek-palsa-mineral-core/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Freezing structures and water content in a palsa mineral core
  outcome: supported
  summary: Coultish and Lewkowicz cored Palsa 10 at Wolf Creek in the southern Yukon.
    A 20 cm peat cover overlaid organic-bearing sands and silts. The frost table was
    at 36 cm on 5 August 2001, and unfrozen sediment lay below 146 cm. In the frozen
    mineral material below the frost table, estimated visible ice increased from 15%
    near the top to 40% above the basal ice body. Gravimetric moisture increased over
    the same interval from 65% to 110%. Thin, discontinuous ice lenses recurred through
    the sediment. The authors interpreted these structures as evidence that ice segregation
    operated in the growing palsa. They left open an intrusive origin for the separate
    22 cm basal ice body.
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: wolf-creek-palsa-mineral-core
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Wolf Creek core adds direct evidence of ice segregation in mineral sediment
  description: Coultish and Lewkowicz cored Palsa 10 at Wolf Creek in the southern
    Yukon. A 20 cm peat cover overlaid organic-bearing sands and silts. The frost
    table was at 36 cm on 5 August 2001, and unfrozen sediment lay below 146 cm. In
    the frozen mineral material below the frost table, estimated visible ice increased
    from 15% near the top to 40% above the basal ice body. Gravimetric moisture increased
    over the same interval from 65% to 110%. Thin, discontinuous ice lenses recurred
    through the sediment. The authors interpreted these structures as evidence that
    ice segregation operated in the growing palsa. They left open an intrusive origin
    for the separate 22 cm basal ice body.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Wolf Creek cryostratigraphic observations and the authors’
    bounded interpretation.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the mineral section beneath the measured peat thickness.
  - Keep estimated visible ice distinct from gravimetric moisture.
  - Restrict the segregation interpretation to the thin lenses.
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
limitations:
- This depth profile is from one aggrading palsa. The moisture measurements describe
  differences between positions in the core.
- The basal massive ice could have formed by segregation or intrusion. The study did
  not resolve its origin.
- The paper supplies independent field evidence and does not identify the geographic
  origin of a GOLD specimen.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T121703Z-palsa-enrichment-culture-design
  relationship: The prior review clarified evidence from a separate laboratory study
    of palsa mineral soil.
```
