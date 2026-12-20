# Photosynthetic carbon transfer in a Chlamydomonas–Mesorhizobium coculture

- Review: 20261220T040116Z-flagellated-chlamydomonas-and-bacterial-carbon-transfer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T03:59:49.857273Z
- Finished UTC: 2026-12-20T04:01:16.077048Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A photosynthesizing flagellate supplied carbon to bacteria in coculture. Single-cell isotope measurements showed that its contribution to bacterial cell carbon varied with culture age and light regime.

## Scope And Provenance

Transfer of photosynthetically fixed carbon from one flagellated microalgal strain to its bacterial partner in suspended laboratory cocultures.

Selection: The native GOLD path identifies the environment of a photosynthetic autotrophic nanoflagellate and retains two nodes, 7729 and 7730. Neither has frozen direct organism, study or BioSample assignments. The later December workbook has no BioSample at either node. The CC-5390 collection record documents flagella. Strenkert et al. (2019) measured vegetative CC-5390 cell diameters, with medians approximately 5–12 µm across the daily growth cycle, within the parent record’s 2–20 µm class. The study is an independent laboratory example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.052d6c8006 | data/habitats/host_associated/autotrophic_anf.yaml | generated | autotrophic nanoflagellate-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.052d6c8006 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.052d6c8006 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.052d6c8006 | The native validation passed. |

## Scientific And Domain Assessments

### Did the bacterial partner acquire algal carbon under continuous and alternating light?

evidence: supported. Targets: habitatmech:GOLD.052d6c8006.

Dupuis et al. studied photosynthetically growing Chlamydomonas reinhardtii CC-5390 and Mesorhizobium japonicum in suspended laboratory cocultures. Duplicate cultures per light regime supplied the single-cell tracer measurements. The flagellate was the source of fixed organic carbon in this comparison. The carbon-13 content of individual algal cells increased above background after the authors supplied labelled carbon dioxide. Figure 3A shows algal and bacterial cells separately at culture hours 24, 36 and 48. The tracer supply began at hour 13. Mesorhizobium cells in coculture became enriched in carbon-13 over time under both light regimes. Killed controls and bacterial monocultures constrained the background signal and direct bacterial incorporation of carbon dioxide. The cell-specific signal supports assimilation of algal carbon. It does not identify the compound or release route. At culture hours 24, 36 and 48, the median estimated fractions of bacterial cell carbon derived from the alga were 0.03, 0.06 and 0.17 in continuous light and 0.02, 0.06 and 0.09 under alternating light and dark. The 36-hour light-regime comparison was nonsignificant. The reported 48-hour comparison gave P = 0.000006. Each displayed group comprised at least ten cells from duplicate cocultures. The calculation approximated the source enrichment using average algal biomass enrichment in each regime.

## Findings

### F1: Autotrophic nanoflagellate habitat lacks a directly measured microbial carbon-transfer response

minor / open / confirmed; issue key: flagellated-chlamydomonas-and-bacterial-carbon-transfer.

Dupuis et al. studied photosynthetically growing Chlamydomonas reinhardtii CC-5390 and Mesorhizobium japonicum in suspended laboratory cocultures. Duplicate cultures per light regime supplied the single-cell tracer measurements. The flagellate was the source of fixed organic carbon in this comparison. The carbon-13 content of individual algal cells increased above background after the authors supplied labelled carbon dioxide. Figure 3A shows algal and bacterial cells separately at culture hours 24, 36 and 48. The tracer supply began at hour 13. Mesorhizobium cells in coculture became enriched in carbon-13 over time under both light regimes. Killed controls and bacterial monocultures constrained the background signal and direct bacterial incorporation of carbon dioxide. The cell-specific signal supports assimilation of algal carbon. It does not identify the compound or release route. At culture hours 24, 36 and 48, the median estimated fractions of bacterial cell carbon derived from the alga were 0.03, 0.06 and 0.17 in continuous light and 0.02, 0.06 and 0.09 under alternating light and dark. The 36-hour light-regime comparison was nonsignificant. The reported 48-hour comparison gave P = 0.000006. Each displayed group comprised at least ten cells from duplicate cocultures. The calculation approximated the source enrichment using average algal biomass enrichment in each regime.

## Recommended Actions And Acceptance Checks

### ACT1

Add the single-cell tracer study of fixed algal carbon in its bacterial partner.

- Check the exact algal strain and distinguish the plankton size class from the measurement in a particular culture.
- Verify the two lighting treatments, harvest times, single-cell medians and null.
- Separate measured cellular enrichment, the calculated source fraction, and the unknown transfer route.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/autotrophic_anf.yaml; Native identity and source attestation | supports | The native GOLD path identifies the environment of a photosynthetic autotrophic nanoflagellate and retains two nodes, 7729 and 7730. Neither has frozen direct organism, study or BioSample assignments. The later December workbook has no BioSample at either node. The CC-5390 collection record documents flagella. Strenkert et al. (2019) measured vegetative CC-5390 cell diameters, with medians approximately 5–12 µm across the daily growth cycle, within the parent record’s 2–20 µm class. The study is an independent laboratory example. |
| E2 | https://doi.org/10.1093/ismejo/wrae140; Methods and Figs. 2 and 3 captions, CC-5390 coculture and tracer-design comparison. | supports | Dupuis et al. studied photosynthetically growing Chlamydomonas reinhardtii CC-5390 and Mesorhizobium japonicum in suspended laboratory cocultures. Duplicate cultures per light regime supplied the single-cell tracer measurements. The flagellate was the source of fixed organic carbon in this comparison. |
| E3 | https://doi.org/10.1093/ismejo/wrae140; Fig. 3A and Methods, Stable isotope labeling and nanoSIMS, time of initial carbon tracer supply. | supports | The carbon-13 content of individual algal cells increased above background after the authors supplied labelled carbon dioxide. Figure 3A shows algal and bacterial cells separately at culture hours 24, 36 and 48. The tracer supply began at hour 13. |
| E4 | https://doi.org/10.1093/ismejo/wrae140; Fig. 3A and Results, Stable isotope probing; Supplementary Figs. 5–7 show the two cell types and controls. | supports | Mesorhizobium cells in coculture became enriched in carbon-13 over time under both light regimes. Killed controls and bacterial monocultures constrained the background signal and direct bacterial incorporation of carbon dioxide. The cell-specific signal supports assimilation of algal carbon. It does not identify the compound or release route. |
| E5 | https://doi.org/10.1093/ismejo/wrae140; Fig. 3B, printed cell-level medians and time-specific comparisons; corresponding Results and Cnet equation in Methods. | supports | At culture hours 24, 36 and 48, the median estimated fractions of bacterial cell carbon derived from the alga were 0.03, 0.06 and 0.17 in continuous light and 0.02, 0.06 and 0.09 under alternating light and dark. The 36-hour light-regime comparison was nonsignificant. The reported 48-hour comparison gave P = 0.000006. Each displayed group comprised at least ten cells from duplicate cocultures. The calculation approximated the source enrichment using average algal biomass enrichment in each regime. |
| E6 | https://doi.org/10.1073/pnas.1815238116; Strenkert et al., Fig. 1E and Methods, sampled strain and vegetative cell-diameter distribution. | supports | The median diameter of this strain remained within the 2–20 µm nanoplankton interval throughout its daily growth cycle. |
| E7 | https://www.chlamycollection.org/product/cc-5390-cw15-arg7-8arg7-rescue-mt-matagne-325-background/; Chlamydomonas Resource Center depositor description for CC-5390. | supports | The exact strain deposited as CC-5390 is flagellated. |

## Limits And Additional Notes

- Microscopy resolves isotope enrichment in individual cells. The two cultures per condition are the biological replicates. Cell-level tests do not establish a light effect across independent field populations.
- The estimated fraction uses algal biomass enrichment as an approximation to the isotopic composition of available carbon. Transfer through the extracellular pool can occur without physical contact. The tracer did not distinguish secretion from release by cell lysis.
- The diameter measurements come from a separate study of the same strain. The strain was photosynthesizing and dividing in the tracer experiment. It supplied no field specimen or deposited GOLD membership.
- The older decision and definition notes pair unrelated bibliographic identifiers. Only the source path and reviewed definition establish native scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T040116Z-flagellated-chlamydomonas-and-bacterial-carbon-transfer
kind: record
repository: CultureBotAI/HabitatMech
title: Photosynthetic carbon transfer in a Chlamydomonas–Mesorhizobium coculture
started_at: '2026-12-20T03:59:49.857273Z'
finished_at: '2026-12-20T04:01:16.077048Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent source readings verified the life-stage and size
    match, the tracer controls and the denominator for isotope-based carbon transfer.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A photosynthesizing flagellate supplied carbon to bacteria in coculture.
  Single-cell isotope measurements showed that its contribution to bacterial cell
  carbon varied with culture age and light regime.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/autotrophic_anf.yaml
    sha256: 6b77ea90cac5f73108c5dc608b8325c385ea9bb7e9f9bab8b91a8b79a5c38e32
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: reviews/structured/20261015T093736Z-autotrophic_anf-record/review.yaml
    sha256: 37f76993043416fbab8f7b67c87add969e4736a5d376f01a3a70be73f8b1035b
    role: context
targets:
- target_id: habitatmech:GOLD.052d6c8006
  label: autotrophic nanoflagellate-associated environment
  path: data/habitats/host_associated/autotrophic_anf.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/autotrophic_anf.yaml
    role: Authoritative study graph
scope:
  description: Transfer of photosynthetically fixed carbon from one flagellated microalgal
    strain to its bacterial partner in suspended laboratory cocultures.
  selection: The native GOLD path identifies the environment of a photosynthetic autotrophic
    nanoflagellate and retains two nodes, 7729 and 7730. Neither has frozen direct
    organism, study or BioSample assignments. The later December workbook has no BioSample
    at either node. The CC-5390 collection record documents flagella. Strenkert et
    al. (2019) measured vegetative CC-5390 cell diameters, with medians approximately
    5–12 µm across the daily growth cycle, within the parent record’s 2–20 µm class.
    The study is an independent laboratory example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.052d6c8006
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/autotrophic_anf.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path identifies the environment of a photosynthetic autotrophic
    nanoflagellate and retains two nodes, 7729 and 7730. Neither has frozen direct
    organism, study or BioSample assignments. The later December workbook has no BioSample
    at either node. The CC-5390 collection record documents flagella. Strenkert et
    al. (2019) measured vegetative CC-5390 cell diameters, with medians approximately
    5–12 µm across the daily growth cycle, within the parent record’s 2–20 µm class.
    The study is an independent laboratory example.
  snapshot_sha256: 6b77ea90cac5f73108c5dc608b8325c385ea9bb7e9f9bab8b91a8b79a5c38e32
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae140
  locator: Methods and Figs. 2 and 3 captions, CC-5390 coculture and tracer-design
    comparison.
  summary: Dupuis et al. studied photosynthetically growing Chlamydomonas reinhardtii
    CC-5390 and Mesorhizobium japonicum in suspended laboratory cocultures. Duplicate
    cultures per light regime supplied the single-cell tracer measurements. The flagellate
    was the source of fixed organic carbon in this comparison.
  snapshot_sha256: 0b4bf3d6a0ca837b1564828eacaf5081e38fb14aaea1b8451a2fe253d2cf340c
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae140
  locator: Fig. 3A and Methods, Stable isotope labeling and nanoSIMS, time of initial
    carbon tracer supply.
  summary: The carbon-13 content of individual algal cells increased above background
    after the authors supplied labelled carbon dioxide. Figure 3A shows algal and
    bacterial cells separately at culture hours 24, 36 and 48. The tracer supply began
    at hour 13.
  snapshot_sha256: 0b4bf3d6a0ca837b1564828eacaf5081e38fb14aaea1b8451a2fe253d2cf340c
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae140
  locator: Fig. 3A and Results, Stable isotope probing; Supplementary Figs. 5–7 show
    the two cell types and controls.
  summary: Mesorhizobium cells in coculture became enriched in carbon-13 over time
    under both light regimes. Killed controls and bacterial monocultures constrained
    the background signal and direct bacterial incorporation of carbon dioxide. The
    cell-specific signal supports assimilation of algal carbon. It does not identify
    the compound or release route.
  snapshot_sha256: ad67c2022e16463c20b06db29a93b405211e8965c05efca3b426895db08c69db
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae140
  locator: Fig. 3B, printed cell-level medians and time-specific comparisons; corresponding
    Results and Cnet equation in Methods.
  summary: At culture hours 24, 36 and 48, the median estimated fractions of bacterial
    cell carbon derived from the alga were 0.03, 0.06 and 0.17 in continuous light
    and 0.02, 0.06 and 0.09 under alternating light and dark. The 36-hour light-regime
    comparison was nonsignificant. The reported 48-hour comparison gave P = 0.000006.
    Each displayed group comprised at least ten cells from duplicate cocultures. The
    calculation approximated the source enrichment using average algal biomass enrichment
    in each regime.
  snapshot_sha256: fe9863098e3deac5eddf1f9c7d4f628d0a60de522ba6c5d6f90fa27de5a380e7
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1815238116
  locator: Strenkert et al., Fig. 1E and Methods, sampled strain and vegetative cell-diameter
    distribution.
  summary: The median diameter of this strain remained within the 2–20 µm nanoplankton
    interval throughout its daily growth cycle.
  snapshot_sha256: fa28db8129ba21ff183951756d02d1671758c4feffb40a68e0a5169c68925482
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
- evidence_id: E7
  kind: database
  reference: https://www.chlamycollection.org/product/cc-5390-cw15-arg7-8arg7-rescue-mt-matagne-325-background/
  locator: Chlamydomonas Resource Center depositor description for CC-5390.
  summary: The exact strain deposited as CC-5390 is flagellated.
  snapshot_sha256: b60ee9382bbe0346e434a46cc4fa4dfe16917aae4644dce43289c7b3f080e509
  accessed_at: '2026-12-20T04:01:16.077048Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/autotrophic_anf.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.052d6c8006
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/flagellated-chlamydomonas-and-bacterial-carbon-transfer/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.052d6c8006
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/flagellated-chlamydomonas-and-bacterial-carbon-transfer/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/flagellated-chlamydomonas-and-bacterial-carbon-transfer/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.052d6c8006
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Did the bacterial partner acquire algal carbon under continuous and alternating
    light?
  outcome: supported
  summary: Dupuis et al. studied photosynthetically growing Chlamydomonas reinhardtii
    CC-5390 and Mesorhizobium japonicum in suspended laboratory cocultures. Duplicate
    cultures per light regime supplied the single-cell tracer measurements. The flagellate
    was the source of fixed organic carbon in this comparison. The carbon-13 content
    of individual algal cells increased above background after the authors supplied
    labelled carbon dioxide. Figure 3A shows algal and bacterial cells separately
    at culture hours 24, 36 and 48. The tracer supply began at hour 13. Mesorhizobium
    cells in coculture became enriched in carbon-13 over time under both light regimes.
    Killed controls and bacterial monocultures constrained the background signal and
    direct bacterial incorporation of carbon dioxide. The cell-specific signal supports
    assimilation of algal carbon. It does not identify the compound or release route.
    At culture hours 24, 36 and 48, the median estimated fractions of bacterial cell
    carbon derived from the alga were 0.03, 0.06 and 0.17 in continuous light and
    0.02, 0.06 and 0.09 under alternating light and dark. The 36-hour light-regime
    comparison was nonsignificant. The reported 48-hour comparison gave P = 0.000006.
    Each displayed group comprised at least ten cells from duplicate cocultures. The
    calculation approximated the source enrichment using average algal biomass enrichment
    in each regime.
  target_ids:
  - habitatmech:GOLD.052d6c8006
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
  issue_key: flagellated-chlamydomonas-and-bacterial-carbon-transfer
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Autotrophic nanoflagellate habitat lacks a directly measured microbial carbon-transfer
    response
  description: Dupuis et al. studied photosynthetically growing Chlamydomonas reinhardtii
    CC-5390 and Mesorhizobium japonicum in suspended laboratory cocultures. Duplicate
    cultures per light regime supplied the single-cell tracer measurements. The flagellate
    was the source of fixed organic carbon in this comparison. The carbon-13 content
    of individual algal cells increased above background after the authors supplied
    labelled carbon dioxide. Figure 3A shows algal and bacterial cells separately
    at culture hours 24, 36 and 48. The tracer supply began at hour 13. Mesorhizobium
    cells in coculture became enriched in carbon-13 over time under both light regimes.
    Killed controls and bacterial monocultures constrained the background signal and
    direct bacterial incorporation of carbon dioxide. The cell-specific signal supports
    assimilation of algal carbon. It does not identify the compound or release route.
    At culture hours 24, 36 and 48, the median estimated fractions of bacterial cell
    carbon derived from the alga were 0.03, 0.06 and 0.17 in continuous light and
    0.02, 0.06 and 0.09 under alternating light and dark. The 36-hour light-regime
    comparison was nonsignificant. The reported 48-hour comparison gave P = 0.000006.
    Each displayed group comprised at least ten cells from duplicate cocultures. The
    calculation approximated the source enrichment using average algal biomass enrichment
    in each regime.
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
  - habitatmech:GOLD.052d6c8006
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/autotrophic_anf.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the single-cell tracer study of fixed algal carbon in its bacterial
    partner.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the exact algal strain and distinguish the plankton size class from the
    measurement in a particular culture.
  - Verify the two lighting treatments, harvest times, single-cell medians and null.
  - Separate measured cellular enrichment, the calculated source fraction, and the
    unknown transfer route.
  target_ids:
  - habitatmech:GOLD.052d6c8006
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/autotrophic_anf.yaml
    role: Authoritative study graph
limitations:
- Microscopy resolves isotope enrichment in individual cells. The two cultures per
  condition are the biological replicates. Cell-level tests do not establish a light
  effect across independent field populations.
- The estimated fraction uses algal biomass enrichment as an approximation to the
  isotopic composition of available carbon. Transfer through the extracellular pool
  can occur without physical contact. The tracer did not distinguish secretion from
  release by cell lysis.
- The diameter measurements come from a separate study of the same strain. The strain
  was photosynthesizing and dividing in the tracer experiment. It supplied no field
  specimen or deposited GOLD membership.
- The older decision and definition notes pair unrelated bibliographic identifiers.
  Only the source path and reviewed definition establish native scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261015T093736Z-autotrophic_anf-record
  relationship: follows_up
```
