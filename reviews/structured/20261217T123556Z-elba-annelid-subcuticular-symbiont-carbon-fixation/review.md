# Carbon incorporation by subcuticular symbionts of a seagrass-sediment worm

- Review: 20261217T123556Z-elba-annelid-subcuticular-symbiont-carbon-fixation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:34:22.541078Z
- Finished UTC: 2026-12-17T12:35:56.113811Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two symbionts from the subcuticular space of a seagrass-sediment worm responded differently to carbon monoxide. With labelled inorganic carbon available, the γ3 cells contained a higher fraction of ¹³C and the δ4 cells a lower fraction than their respective controls.

## Scope And Provenance

Cell-specific carbon incorporation in symbionts from the extracellular layer beneath the cuticle of an annelid collected in seagrass sediments.

Selection: The native GOLD path denotes the extracellular space below an annelid cuticle. Both ecosystem nodes have zero counted organisms in the frozen inventory. The seagrass-sediment worms in this paper provide an independent example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.157d3ec756 | data/habitats/host_associated/subcuticular_space.yaml | generated | annelid subcuticular space |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.157d3ec756 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.157d3ec756 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.157d3ec756 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon incorporation by annelid subcuticular symbionts

evidence: supported. Targets: habitatmech:GOLD.157d3ec756.

Kleiner and colleagues studied Olavius algarvensis from seagrass sediments off Sant’Andrea, Elba. The worm houses bacterial symbionts between its outer cuticle and epidermal cells. In a laboratory experiment, intact worms received labelled inorganic carbon with or without added carbon monoxide. Single-cell isotope imaging after exposure distinguished carbon incorporation by individual symbionts recovered from the worms. With carbon monoxide, median ¹³C content of the γ3 symbiont was 1.499 atom% across 31 cells, compared with 1.123 atom% across 44 cells without added donor. Figure 5 gives P = 7.7 × 10⁻⁸ for the cell-level comparison. Three worms contributed cells per arm. In the same comparison, the δ4 symbiont showed lower cell ¹³C content with carbon monoxide. Its median was 1.027 atom% across 78 cells, compared with 1.190 atom% across 28 cells without added donor (P = 4.2 × 10⁻⁸). Three worms contributed cells per arm. In the separate bulk measurement, mean whole-worm ¹³C was 1.284 ± 0.013 atom% with carbon monoxide and 1.303 ± 0.048 without added donor (SD). Three samples of eight worms per arm provided P = 0.56.

## Findings

### F1: An experimental carbon monoxide contrast changed cellular isotope enrichment in opposite directions within the annelid symbiont layer

minor / open / confirmed; issue key: elba-annelid-subcuticular-symbiont-carbon-fixation.

Kleiner and colleagues studied Olavius algarvensis from seagrass sediments off Sant’Andrea, Elba. The worm houses bacterial symbionts between its outer cuticle and epidermal cells. In a laboratory experiment, intact worms received labelled inorganic carbon with or without added carbon monoxide. Single-cell isotope imaging after exposure distinguished carbon incorporation by individual symbionts recovered from the worms. With carbon monoxide, median ¹³C content of the γ3 symbiont was 1.499 atom% across 31 cells, compared with 1.123 atom% across 44 cells without added donor. Figure 5 gives P = 7.7 × 10⁻⁸ for the cell-level comparison. Three worms contributed cells per arm. In the same comparison, the δ4 symbiont showed lower cell ¹³C content with carbon monoxide. Its median was 1.027 atom% across 78 cells, compared with 1.190 atom% across 28 cells without added donor (P = 4.2 × 10⁻⁸). Three worms contributed cells per arm. In the separate bulk measurement, mean whole-worm ¹³C was 1.284 ± 0.013 atom% with carbon monoxide and 1.303 ± 0.048 without added donor (SD). Three samples of eight worms per arm provided P = 0.56.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Elba subcuticular symbiont comparison and retain the distinction between cellular isotope measurements and the whole-worm assay.

- Verify both frozen ecosystem rows and the outer-cuticle to epidermis location of the experimental symbionts.
- Recompute the four cell counts and medians from the original Table S1 isotope fractions, then check the tests and independent whole-worm measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/subcuticular_space.yaml; Native identity and source attestation | supports | The native GOLD path denotes the extracellular space below an annelid cuticle. Both ecosystem nodes have zero counted organisms in the frozen inventory. The seagrass-sediment worms in this paper provide an independent example. |
| E2 | https://doi.org/10.1111/1462-2920.12912; First two pages, Figure 1 and field collection | supports | Kleiner and colleagues studied Olavius algarvensis from seagrass sediments off Sant’Andrea, Elba. The worm houses bacterial symbionts between its outer cuticle and epidermal cells. |
| E3 | https://doi.org/10.1111/1462-2920.12912; Results, Figure 5 and intact-worm comparison | supports | In a laboratory experiment, intact worms received labelled inorganic carbon with or without added carbon monoxide. Single-cell isotope imaging after exposure distinguished carbon incorporation by individual symbionts recovered from the worms. |
| E4 | https://doi.org/10.1111/1462-2920.12912; Table S1, DATA, γ3-symbiont cell isotope fractions, and Figure 5 | supports | With carbon monoxide, median ¹³C content of the γ3 symbiont was 1.499 atom% across 31 cells, compared with 1.123 atom% across 44 cells without added donor. Figure 5 gives P = 7.7 × 10⁻⁸ for the cell-level comparison. Three worms contributed cells per arm. |
| E5 | https://doi.org/10.1111/1462-2920.12912; Table S1, DATA, δ4-symbiont cell isotope fractions, and Figure 5 | supports | In the same comparison, the δ4 symbiont showed lower cell ¹³C content with carbon monoxide. Its median was 1.027 atom% across 78 cells, compared with 1.190 atom% across 28 cells without added donor (P = 4.2 × 10⁻⁸). Three worms contributed cells per arm. |
| E6 | https://doi.org/10.1111/1462-2920.12912; Table 1, isotope content of pooled whole worms | supports | In the separate bulk measurement, mean whole-worm ¹³C was 1.284 ± 0.013 atom% with carbon monoxide and 1.303 ± 0.048 without added donor (SD). Three samples of eight worms per arm provided P = 0.56. |

## Limits And Additional Notes

- Figure 5 compares the distributions of cells from three worms per selected treatment. The cell counts and their Kruskal–Wallis tests provide within-sample evidence. They do not establish a population effect across independently sampled seagrass meadows.
- Intact worms experienced the treatments. The investigators recovered the symbiont cells before isotope imaging. Absolute single-cell uptake could not be determined from dead-worm controls. The isotope source was labelled inorganic carbon, and the added carbon monoxide supplied a separate experimental contrast.
- In the separate bulk measurement, mean whole-worm ¹³C was 1.284 ± 0.013 atom% with carbon monoxide and 1.303 ± 0.048 without added donor (SD). Three samples of eight worms per arm provided P = 0.56.
- Measurements of environmental carbon monoxide in sediment porewater and separate whole-worm gas consumption experiments do not give a fixation rate for the subcuticular space in the field.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T123556Z-elba-annelid-subcuticular-symbiont-carbon-fixation
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon incorporation by subcuticular symbionts of a seagrass-sediment worm
started_at: '2026-12-17T12:34:22.541078Z'
finished_at: '2026-12-17T12:35:56.113811Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigators’ journal original, Table 1, Figure 5,
    Supplementary Methods and the original Table S1 spreadsheet. A second reader independently
    recomputed both groups of cell medians from the workbook and checked the whole-worm
    comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two symbionts from the subcuticular space of a seagrass-sediment worm responded
  differently to carbon monoxide. With labelled inorganic carbon available, the γ3
  cells contained a higher fraction of ¹³C and the δ4 cells a lower fraction than
  their respective controls.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/subcuticular_space.yaml
    sha256: 083baec18ebd593e371650b25221b2d43ba4c0c073a4e38ae5982467f7f17230
    role: target
targets:
- target_id: habitatmech:GOLD.157d3ec756
  label: annelid subcuticular space
  path: data/habitats/host_associated/subcuticular_space.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subcuticular_space.yaml
    role: Authoritative study graph
scope:
  description: Cell-specific carbon incorporation in symbionts from the extracellular
    layer beneath the cuticle of an annelid collected in seagrass sediments.
  selection: The native GOLD path denotes the extracellular space below an annelid
    cuticle. Both ecosystem nodes have zero counted organisms in the frozen inventory.
    The seagrass-sediment worms in this paper provide an independent example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.157d3ec756
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/subcuticular_space.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path denotes the extracellular space below an annelid cuticle.
    Both ecosystem nodes have zero counted organisms in the frozen inventory. The
    seagrass-sediment worms in this paper provide an independent example.
  snapshot_sha256: 083baec18ebd593e371650b25221b2d43ba4c0c073a4e38ae5982467f7f17230
  accessed_at: '2026-12-17T12:35:56.113811Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.12912
  locator: First two pages, Figure 1 and field collection
  summary: Kleiner and colleagues studied Olavius algarvensis from seagrass sediments
    off Sant’Andrea, Elba. The worm houses bacterial symbionts between its outer cuticle
    and epidermal cells.
  snapshot_sha256: 077fcd868c71cc05e3f30bbafe25c6d2c18be5b420fc6ff83c62aadd4822c28b
  accessed_at: '2026-12-17T12:35:56.113811Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.12912
  locator: Results, Figure 5 and intact-worm comparison
  summary: In a laboratory experiment, intact worms received labelled inorganic carbon
    with or without added carbon monoxide. Single-cell isotope imaging after exposure
    distinguished carbon incorporation by individual symbionts recovered from the
    worms.
  snapshot_sha256: 077fcd868c71cc05e3f30bbafe25c6d2c18be5b420fc6ff83c62aadd4822c28b
  accessed_at: '2026-12-17T12:35:56.113811Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.12912
  locator: Table S1, DATA, γ3-symbiont cell isotope fractions, and Figure 5
  summary: With carbon monoxide, median ¹³C content of the γ3 symbiont was 1.499 atom%
    across 31 cells, compared with 1.123 atom% across 44 cells without added donor.
    Figure 5 gives P = 7.7 × 10⁻⁸ for the cell-level comparison. Three worms contributed
    cells per arm.
  snapshot_sha256: d7f8c8a76305712159fc07808b35528d63312f5d4dc6d07f454c6b6586255815
  accessed_at: '2026-12-17T12:35:56.113811Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.12912
  locator: Table S1, DATA, δ4-symbiont cell isotope fractions, and Figure 5
  summary: In the same comparison, the δ4 symbiont showed lower cell ¹³C content with
    carbon monoxide. Its median was 1.027 atom% across 78 cells, compared with 1.190
    atom% across 28 cells without added donor (P = 4.2 × 10⁻⁸). Three worms contributed
    cells per arm.
  snapshot_sha256: d7f8c8a76305712159fc07808b35528d63312f5d4dc6d07f454c6b6586255815
  accessed_at: '2026-12-17T12:35:56.113811Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.12912
  locator: Table 1, isotope content of pooled whole worms
  summary: In the separate bulk measurement, mean whole-worm ¹³C was 1.284 ± 0.013
    atom% with carbon monoxide and 1.303 ± 0.048 without added donor (SD). Three samples
    of eight worms per arm provided P = 0.56.
  snapshot_sha256: 077fcd868c71cc05e3f30bbafe25c6d2c18be5b420fc6ff83c62aadd4822c28b
  accessed_at: '2026-12-17T12:35:56.113811Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/subcuticular_space.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.157d3ec756
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/elba-annelid-subcuticular-symbiont-carbon-fixation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.157d3ec756
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/elba-annelid-subcuticular-symbiont-carbon-fixation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/elba-annelid-subcuticular-symbiont-carbon-fixation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.157d3ec756
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon incorporation by annelid subcuticular symbionts
  outcome: supported
  summary: Kleiner and colleagues studied Olavius algarvensis from seagrass sediments
    off Sant’Andrea, Elba. The worm houses bacterial symbionts between its outer cuticle
    and epidermal cells. In a laboratory experiment, intact worms received labelled
    inorganic carbon with or without added carbon monoxide. Single-cell isotope imaging
    after exposure distinguished carbon incorporation by individual symbionts recovered
    from the worms. With carbon monoxide, median ¹³C content of the γ3 symbiont was
    1.499 atom% across 31 cells, compared with 1.123 atom% across 44 cells without
    added donor. Figure 5 gives P = 7.7 × 10⁻⁸ for the cell-level comparison. Three
    worms contributed cells per arm. In the same comparison, the δ4 symbiont showed
    lower cell ¹³C content with carbon monoxide. Its median was 1.027 atom% across
    78 cells, compared with 1.190 atom% across 28 cells without added donor (P = 4.2
    × 10⁻⁸). Three worms contributed cells per arm. In the separate bulk measurement,
    mean whole-worm ¹³C was 1.284 ± 0.013 atom% with carbon monoxide and 1.303 ± 0.048
    without added donor (SD). Three samples of eight worms per arm provided P = 0.56.
  target_ids:
  - habitatmech:GOLD.157d3ec756
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: elba-annelid-subcuticular-symbiont-carbon-fixation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An experimental carbon monoxide contrast changed cellular isotope enrichment
    in opposite directions within the annelid symbiont layer
  description: Kleiner and colleagues studied Olavius algarvensis from seagrass sediments
    off Sant’Andrea, Elba. The worm houses bacterial symbionts between its outer cuticle
    and epidermal cells. In a laboratory experiment, intact worms received labelled
    inorganic carbon with or without added carbon monoxide. Single-cell isotope imaging
    after exposure distinguished carbon incorporation by individual symbionts recovered
    from the worms. With carbon monoxide, median ¹³C content of the γ3 symbiont was
    1.499 atom% across 31 cells, compared with 1.123 atom% across 44 cells without
    added donor. Figure 5 gives P = 7.7 × 10⁻⁸ for the cell-level comparison. Three
    worms contributed cells per arm. In the same comparison, the δ4 symbiont showed
    lower cell ¹³C content with carbon monoxide. Its median was 1.027 atom% across
    78 cells, compared with 1.190 atom% across 28 cells without added donor (P = 4.2
    × 10⁻⁸). Three worms contributed cells per arm. In the separate bulk measurement,
    mean whole-worm ¹³C was 1.284 ± 0.013 atom% with carbon monoxide and 1.303 ± 0.048
    without added donor (SD). Three samples of eight worms per arm provided P = 0.56.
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
  - habitatmech:GOLD.157d3ec756
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subcuticular_space.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Elba subcuticular symbiont comparison and retain the distinction
    between cellular isotope measurements and the whole-worm assay.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify both frozen ecosystem rows and the outer-cuticle to epidermis location
    of the experimental symbionts.
  - Recompute the four cell counts and medians from the original Table S1 isotope
    fractions, then check the tests and independent whole-worm measurements.
  target_ids:
  - habitatmech:GOLD.157d3ec756
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subcuticular_space.yaml
    role: Authoritative study graph
limitations:
- Figure 5 compares the distributions of cells from three worms per selected treatment.
  The cell counts and their Kruskal–Wallis tests provide within-sample evidence. They
  do not establish a population effect across independently sampled seagrass meadows.
- Intact worms experienced the treatments. The investigators recovered the symbiont
  cells before isotope imaging. Absolute single-cell uptake could not be determined
  from dead-worm controls. The isotope source was labelled inorganic carbon, and the
  added carbon monoxide supplied a separate experimental contrast.
- In the separate bulk measurement, mean whole-worm ¹³C was 1.284 ± 0.013 atom% with
  carbon monoxide and 1.303 ± 0.048 without added donor (SD). Three samples of eight
  worms per arm provided P = 0.56.
- Measurements of environmental carbon monoxide in sediment porewater and separate
  whole-worm gas consumption experiments do not give a fixation rate for the subcuticular
  space in the field.
related_reviews: []
```
