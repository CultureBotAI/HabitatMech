# Fluid balance in cicada midgut filter chambers

- Review: 20261219T084817Z-cicada-filter-chamber-and-xylem-fluid
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T08:47:11.775478Z
- Finished UTC: 2026-12-19T08:48:17.289765Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Supplying xylem fluid to the cicada digestive tract raised the osmotic pressure of fluid in the filter chamber. Pressure fell in the anterior ileum and ileal flow rose. A separate study compared the ion composition of filter chambers in feeding and nonfeeding cicadas.

## Scope And Provenance

Anatomy of the filter in soil-collected periodical cicada nymphs and independent measurements of osmotic pressure, downstream flow and ion composition in cicadas.

Selection: The GOLD path names a filter chamber within the insect midgut. Its frozen classification has zero directly counted organisms, studies or biosamples. The published specimens provide an independent anatomical match. Hickernell examined the organ in periodical cicada nymphs excavated before emergence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6e59a6cbb1 | data/habitats/host_associated/filter_chamber.yaml | generated | hemipteran midgut filter chamber |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6e59a6cbb1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6e59a6cbb1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6e59a6cbb1 | The native validation passed. |

## Scientific And Domain Assessments

### Fluid balance in cicada midgut filter chambers

evidence: supported. Targets: habitatmech:GOLD.6e59a6cbb1.

Supplying xylem fluid to the cicada digestive tract raised the osmotic pressure of fluid in the filter chamber. Pressure fell in the anterior ileum and ileal flow rose. A separate study compared the ion composition of filter chambers in feeding and nonfeeding cicadas. The flow ratio belongs to the ileum, and the filter-chamber osmotic response is directional.

## Findings

### F1: Nymphal filters match the soil-linked material and cicada chambers have direct fluid-balance measurements

minor / open / confirmed; issue key: cicada-filter-chamber-and-xylem-fluid.

Supplying xylem fluid to the cicada digestive tract raised the osmotic pressure of fluid in the filter chamber. Pressure fell in the anterior ileum and ileal flow rose. A separate study compared the ion composition of filter chambers in feeding and nonfeeding cicadas. The flow ratio belongs to the ileum, and the filter-chamber osmotic response is directional.

## Recommended Actions And Acceptance Checks

### ACT1

Add the nymphal specimen observations and the compartment-specific feeding, osmotic and ion evidence.

- Confirm the native path and its zero frozen occurrence counts.
- Confirm the field-collected nymph size and filter description.
- Check the attribution of the tenfold flow change and verify the directions of the two local pressure responses.
- Identify the ion source, material state and taxon.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/filter_chamber.yaml; Native identity and source attestation | supports | The GOLD path names a filter chamber within the insect midgut. Its frozen classification has zero directly counted organisms, studies or biosamples. The published specimens provide an independent anatomical match. Hickernell examined the organ in periodical cicada nymphs excavated before emergence. |
| E2 | https://doi.org/10.2307/1536703; Hickernell (1923), pp. 213, 215–218, especially the description of the 21–24 mm nymphs. | supports | The 21–24 mm periodical cicada nymphs were dug from the ground about a month before emergence. In this group Hickernell found the filter attached dorsally to the anterior crop, with the ascending intestinal tube entering the complex and the descending tube leaving it. Length is for the whole nymph. The paper gives no count per size group. |
| E3 | https://doi.org/10.1016/0022-1910(73)90049-8; Cheung and Marshall (1973), publisher abstract, feeding experiment and osmotic-pressure results. | supports | Cheung and Marshall supplied xylem fluid to the esophagus and compared fluid in the filter chamber with fluid in the anterior ileum. These experimental animals were independent of the field-collected nymphs. |
| E4 | https://doi.org/10.1016/0022-1910(73)90049-8; Cheung and Marshall (1973), publisher abstract, responses in paired anatomical compartments. | supports | Osmotic pressure of the xylem fluid in the filter chamber rose rapidly, while pressure in the anterior ileum fell. The authors report the directions of these local responses separately. |
| E5 | https://doi.org/10.1016/0022-1910(73)90049-8; Cheung and Marshall (1973), publisher abstract, immediate ileal response. | supports | The authors reported an immediate tenfold rise in ileal flow following xylem-fluid input. The ratio describes downstream flow rate. It does not quantify a change in filter-chamber pressure or a flux across the chamber wall. |
| E6 | https://doi.org/10.1016/0022-1910(73)90049-8; Cheung and Marshall (1973), publisher abstract, internal midgut and tubule fluid comparison. | supports | Within the filter chamber, the internal midgut and Malpighian tubule fluids had higher osmotic pressures than newly arriving xylem fluid. The authors interpreted this difference as favoring passive water transfer. |
| E7 | https://doi.org/10.1007/BF00215788; Marshall (1983), primary summary and PMID 6850795. | supports | X-ray microanalysis of frozen-hydrated filter chambers of Cyclochila australasiae showed differences in potassium and chloride concentrations between feeding and nonfeeding states. The local ion measurements supported the proposed osmotic gradient. |

## Limits And Additional Notes

- The nymphs of Tibicen septendecim supplied the field anatomical evidence. The xylem-fluid experiment and the Cyclochila australasiae ion comparison concern independent specimens. No study tested soil moisture or water uptake directly from soil.
- The 1973 publisher summary gives directions for pressure and a relative ileal flow change. It does not specify absolute chamber pressures, trial-level species or age, replication, or whether the digestive tract remained in the intact insect.
- The 1983 chamber analysis measured potassium and chloride concentrations in feeding and nonfeeding material. It supports an interpretation of osmotic water transfer, without measuring trans-epithelial flux or assigning an amount to individual ions. The primary summary does not quantify each compartment change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T084817Z-cicada-filter-chamber-and-xylem-fluid
kind: record
repository: CultureBotAI/HabitatMech
title: Fluid balance in cicada midgut filter chambers
started_at: '2026-12-19T08:47:11.775478Z'
finished_at: '2026-12-19T08:48:17.289765Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The original field anatomy paper and the two later primary study
    summaries were checked independently for compartment, animal identity, measured
    quantity and study limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Supplying xylem fluid to the cicada digestive tract raised the osmotic pressure
  of fluid in the filter chamber. Pressure fell in the anterior ileum and ileal flow
  rose. A separate study compared the ion composition of filter chambers in feeding
  and nonfeeding cicadas.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/filter_chamber.yaml
    sha256: ae353e187ed065b52f5b95d5efa59d923fa5b00f198533425cc818b99fde3f80
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
targets:
- target_id: habitatmech:GOLD.6e59a6cbb1
  label: hemipteran midgut filter chamber
  path: data/habitats/host_associated/filter_chamber.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/filter_chamber.yaml
    role: Authoritative study graph
scope:
  description: Anatomy of the filter in soil-collected periodical cicada nymphs and
    independent measurements of osmotic pressure, downstream flow and ion composition
    in cicadas.
  selection: The GOLD path names a filter chamber within the insect midgut. Its frozen
    classification has zero directly counted organisms, studies or biosamples. The
    published specimens provide an independent anatomical match. Hickernell examined
    the organ in periodical cicada nymphs excavated before emergence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6e59a6cbb1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/filter_chamber.yaml
  locator: Native identity and source attestation
  summary: The GOLD path names a filter chamber within the insect midgut. Its frozen
    classification has zero directly counted organisms, studies or biosamples. The
    published specimens provide an independent anatomical match. Hickernell examined
    the organ in periodical cicada nymphs excavated before emergence.
  snapshot_sha256: ae353e187ed065b52f5b95d5efa59d923fa5b00f198533425cc818b99fde3f80
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2307/1536703
  locator: Hickernell (1923), pp. 213, 215–218, especially the description of the
    21–24 mm nymphs.
  summary: The 21–24 mm periodical cicada nymphs were dug from the ground about a
    month before emergence. In this group Hickernell found the filter attached dorsally
    to the anterior crop, with the ascending intestinal tube entering the complex
    and the descending tube leaving it. Length is for the whole nymph. The paper gives
    no count per size group.
  snapshot_sha256: 31e259186a6d157be50d8b0712c9a6294f178b6d8478342be5ea6563dbe16df4
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/0022-1910(73)90049-8
  locator: Cheung and Marshall (1973), publisher abstract, feeding experiment and
    osmotic-pressure results.
  summary: Cheung and Marshall supplied xylem fluid to the esophagus and compared
    fluid in the filter chamber with fluid in the anterior ileum. These experimental
    animals were independent of the field-collected nymphs.
  snapshot_sha256: e4d0377dd7f9f77c4a41f56205432cef69475b5c19450ea4906d5390d7badeb1
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/0022-1910(73)90049-8
  locator: Cheung and Marshall (1973), publisher abstract, responses in paired anatomical
    compartments.
  summary: Osmotic pressure of the xylem fluid in the filter chamber rose rapidly,
    while pressure in the anterior ileum fell. The authors report the directions of
    these local responses separately.
  snapshot_sha256: e4d0377dd7f9f77c4a41f56205432cef69475b5c19450ea4906d5390d7badeb1
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/0022-1910(73)90049-8
  locator: Cheung and Marshall (1973), publisher abstract, immediate ileal response.
  summary: The authors reported an immediate tenfold rise in ileal flow following
    xylem-fluid input. The ratio describes downstream flow rate. It does not quantify
    a change in filter-chamber pressure or a flux across the chamber wall.
  snapshot_sha256: e4d0377dd7f9f77c4a41f56205432cef69475b5c19450ea4906d5390d7badeb1
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/0022-1910(73)90049-8
  locator: Cheung and Marshall (1973), publisher abstract, internal midgut and tubule
    fluid comparison.
  summary: Within the filter chamber, the internal midgut and Malpighian tubule fluids
    had higher osmotic pressures than newly arriving xylem fluid. The authors interpreted
    this difference as favoring passive water transfer.
  snapshot_sha256: e4d0377dd7f9f77c4a41f56205432cef69475b5c19450ea4906d5390d7badeb1
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/BF00215788
  locator: Marshall (1983), primary summary and PMID 6850795.
  summary: X-ray microanalysis of frozen-hydrated filter chambers of Cyclochila australasiae
    showed differences in potassium and chloride concentrations between feeding and
    nonfeeding states. The local ion measurements supported the proposed osmotic gradient.
  snapshot_sha256: 600065c9a3419dc7d04c403ccd7adc7cd9e2a44652f5810f914a51a8b7593c22
  accessed_at: '2026-12-19T08:48:17.289765Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/filter_chamber.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6e59a6cbb1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/cicada-filter-chamber-and-xylem-fluid/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6e59a6cbb1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/cicada-filter-chamber-and-xylem-fluid/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/cicada-filter-chamber-and-xylem-fluid/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6e59a6cbb1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Fluid balance in cicada midgut filter chambers
  outcome: supported
  summary: Supplying xylem fluid to the cicada digestive tract raised the osmotic
    pressure of fluid in the filter chamber. Pressure fell in the anterior ileum and
    ileal flow rose. A separate study compared the ion composition of filter chambers
    in feeding and nonfeeding cicadas. The flow ratio belongs to the ileum, and the
    filter-chamber osmotic response is directional.
  target_ids:
  - habitatmech:GOLD.6e59a6cbb1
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
  issue_key: cicada-filter-chamber-and-xylem-fluid
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Nymphal filters match the soil-linked material and cicada chambers have direct
    fluid-balance measurements
  description: Supplying xylem fluid to the cicada digestive tract raised the osmotic
    pressure of fluid in the filter chamber. Pressure fell in the anterior ileum and
    ileal flow rose. A separate study compared the ion composition of filter chambers
    in feeding and nonfeeding cicadas. The flow ratio belongs to the ileum, and the
    filter-chamber osmotic response is directional.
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
  - habitatmech:GOLD.6e59a6cbb1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/filter_chamber.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the nymphal specimen observations and the compartment-specific
    feeding, osmotic and ion evidence.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the native path and its zero frozen occurrence counts.
  - Confirm the field-collected nymph size and filter description.
  - Check the attribution of the tenfold flow change and verify the directions of
    the two local pressure responses.
  - Identify the ion source, material state and taxon.
  target_ids:
  - habitatmech:GOLD.6e59a6cbb1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/filter_chamber.yaml
    role: Authoritative study graph
limitations:
- The nymphs of Tibicen septendecim supplied the field anatomical evidence. The xylem-fluid
  experiment and the Cyclochila australasiae ion comparison concern independent specimens.
  No study tested soil moisture or water uptake directly from soil.
- The 1973 publisher summary gives directions for pressure and a relative ileal flow
  change. It does not specify absolute chamber pressures, trial-level species or age,
  replication, or whether the digestive tract remained in the intact insect.
- The 1983 chamber analysis measured potassium and chloride concentrations in feeding
  and nonfeeding material. It supports an interpretation of osmotic water transfer,
  without measuring trans-epithelial flux or assigning an amount to individual ions.
  The primary summary does not quantify each compartment change.
related_reviews: []
```
