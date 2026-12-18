# Spatial differentiation of intracellular symbionts in East Pacific Rise tubeworms

- Review: 20261218T204536Z-east-pacific-rise-annelid-intracellular-symbiont-size-and-location
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T20:43:03.076931Z
- Finished UTC: 2026-12-18T20:45:36.509389Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A tissue section showed a radial gradient in symbiont size, and serial sections captured one small dividing symbiont. Fractionated symbionts differed in DNA-associated fluorescence.

## Scope And Provenance

Intracellular symbionts of Riftia pachyptila measured in trophosome tissue and tissue fractions.

Selection: The GOLD category names annelid intracellular symbionts. Figure 5 locates the studied bacteria inside tubeworm bacteriocytes.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7d68a6a275 | data/habitats/host_associated/intracellular_endosymbionts.yaml | generated | annelid intracellular endosymbiont environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7d68a6a275 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7d68a6a275 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7d68a6a275 | The native validation passed. |

## Scientific And Domain Assessments

### Spatial differentiation of intracellular symbionts in East Pacific Rise tubeworms

evidence: supported. Targets: habitatmech:GOLD.7d68a6a275.

The study documents intracellular bacteria in bacteriocytes of the vestimentiferan tubeworm Riftia pachyptila. The investigators collected Riftia for the fractionation studies at a hydrothermal vent on the East Pacific Rise at about 2,500 m depth. This is an independently studied host. A mosaic of 50 electron micrographs from one tissue section in a sulfur-depleted specimen shows the smallest symbionts near the central vessel and larger ones toward the lobule edge. The observations are spatial positions in one section. Three serial sections of a sulfur-rich specimen show the same small, dividing symbiont at the lobule center. The two daughter cells are still connected. These sections document one division event. Smaller symbionts were more frequent in upper gradient fractions and larger ones in lower fractions. Between 300 and 1,300 cells were measured per filter, averaging 590. Fractions retained a mixture of sizes. In preparations from two specimens with intermediate trophosome sulfur, the larger-cell population had a higher median fluorescence signal per particle. The authors used the signal as a proxy for DNA and estimated up to a tenfold difference between large and small cells. The experiment did not count chromosomes or follow individual cell lineages.

## Findings

### F1: Tubeworm bacteriocytes provide a directly imaged example of intracellular annelid symbiont differentiation

minor / open / confirmed; issue key: east-pacific-rise-annelid-intracellular-symbiont-size-and-location.

The study documents intracellular bacteria in bacteriocytes of the vestimentiferan tubeworm Riftia pachyptila. The investigators collected Riftia for the fractionation studies at a hydrothermal vent on the East Pacific Rise at about 2,500 m depth. This is an independently studied host. A mosaic of 50 electron micrographs from one tissue section in a sulfur-depleted specimen shows the smallest symbionts near the central vessel and larger ones toward the lobule edge. The observations are spatial positions in one section. Three serial sections of a sulfur-rich specimen show the same small, dividing symbiont at the lobule center. The two daughter cells are still connected. These sections document one division event. Smaller symbionts were more frequent in upper gradient fractions and larger ones in lower fractions. Between 300 and 1,300 cells were measured per filter, averaging 590. Fractions retained a mixture of sizes. In preparations from two specimens with intermediate trophosome sulfur, the larger-cell population had a higher median fluorescence signal per particle. The authors used the signal as a proxy for DNA and estimated up to a tenfold difference between large and small cells. The experiment did not count chromosomes or follow individual cell lineages.

## Recommended Actions And Acceptance Checks

### ACT1

Add direct observations of symbiont size, cell division and DNA-associated fluorescence in an intracellular annelid habitat.

- Preserve the distinction between a serially sectioned cell and independent division events.
- Separate intact tissue from isolated fractions and fluorescence from chromosome counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/intracellular_endosymbionts.yaml; Native identity and source attestation | supports | The GOLD category names annelid intracellular symbionts. Figure 5 locates the studied bacteria inside tubeworm bacteriocytes. |
| E2 | https://doi.org/10.7554/eLife.58371; Collection methods and Figure 5A | supports | The study documents intracellular bacteria in bacteriocytes of the vestimentiferan tubeworm Riftia pachyptila. The investigators collected Riftia for the fractionation studies at a hydrothermal vent on the East Pacific Rise at about 2,500 m depth. This is an independently studied host. |
| E3 | https://doi.org/10.7554/eLife.58371; Figure 5A and Figure 5 supplement 1 | supports | A mosaic of 50 electron micrographs from one tissue section in a sulfur-depleted specimen shows the smallest symbionts near the central vessel and larger ones toward the lobule edge. The observations are spatial positions in one section. |
| E4 | https://doi.org/10.7554/eLife.58371; Figure 5B | supports | Three serial sections of a sulfur-rich specimen show the same small, dividing symbiont at the lobule center. The two daughter cells are still connected. These sections document one division event. |
| E5 | https://doi.org/10.7554/eLife.58371; Figure 1A–C | supports | Smaller symbionts were more frequent in upper gradient fractions and larger ones in lower fractions. Between 300 and 1,300 cells were measured per filter, averaging 590. Fractions retained a mixture of sizes. |
| E6 | https://doi.org/10.7554/eLife.58371; Figure 2 and Figure 2 supplement 1 | supports | In preparations from two specimens with intermediate trophosome sulfur, the larger-cell population had a higher median fluorescence signal per particle. The authors used the signal as a proxy for DNA and estimated up to a tenfold difference between large and small cells. The experiment did not count chromosomes or follow individual cell lineages. |

## Limits And Additional Notes

- The images compare positions and cell sizes. They do not trace a complete cell lineage.
- The fluorescence measurement estimates relative DNA content. Ploidy and chromosome copy number were not directly counted.
- The frozen GOLD category lists no specimen. The paper supplies one host example. The two citations in the existing definition notes concern unrelated subjects.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T204536Z-east-pacific-rise-annelid-intracellular-symbiont-size-and-location
kind: record
repository: CultureBotAI/HabitatMech
title: Spatial differentiation of intracellular symbionts in East Pacific Rise tubeworms
started_at: '2026-12-18T20:43:03.076931Z'
finished_at: '2026-12-18T20:45:36.509389Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the intact tissue microscopy and its specimen counts
    separately from the measurements of density-fractionated symbionts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A tissue section showed a radial gradient in symbiont size, and serial sections
  captured one small dividing symbiont. Fractionated symbionts differed in DNA-associated
  fluorescence.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/intracellular_endosymbionts.yaml
    sha256: 1813e3105ad1c3a0ff912e91297c6df4dd3c7b9e7d17887f85fe0f8c3ed1d5c6
    role: target
targets:
- target_id: habitatmech:GOLD.7d68a6a275
  label: annelid intracellular endosymbiont environment
  path: data/habitats/host_associated/intracellular_endosymbionts.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intracellular_endosymbionts.yaml
    role: Authoritative study graph
scope:
  description: Intracellular symbionts of Riftia pachyptila measured in trophosome
    tissue and tissue fractions.
  selection: The GOLD category names annelid intracellular symbionts. Figure 5 locates
    the studied bacteria inside tubeworm bacteriocytes.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7d68a6a275
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/intracellular_endosymbionts.yaml
  locator: Native identity and source attestation
  summary: The GOLD category names annelid intracellular symbionts. Figure 5 locates
    the studied bacteria inside tubeworm bacteriocytes.
  snapshot_sha256: 1813e3105ad1c3a0ff912e91297c6df4dd3c7b9e7d17887f85fe0f8c3ed1d5c6
  accessed_at: '2026-12-18T20:45:36.509389Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.7554/eLife.58371
  locator: Collection methods and Figure 5A
  summary: The study documents intracellular bacteria in bacteriocytes of the vestimentiferan
    tubeworm Riftia pachyptila. The investigators collected Riftia for the fractionation
    studies at a hydrothermal vent on the East Pacific Rise at about 2,500 m depth.
    This is an independently studied host.
  snapshot_sha256: a4214748d404b080d6406ff91d6dec4d39d00b345ab41b24fe4d7d3cdd50e999
  accessed_at: '2026-12-18T20:45:36.509389Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7554/eLife.58371
  locator: Figure 5A and Figure 5 supplement 1
  summary: A mosaic of 50 electron micrographs from one tissue section in a sulfur-depleted
    specimen shows the smallest symbionts near the central vessel and larger ones
    toward the lobule edge. The observations are spatial positions in one section.
  snapshot_sha256: a4214748d404b080d6406ff91d6dec4d39d00b345ab41b24fe4d7d3cdd50e999
  accessed_at: '2026-12-18T20:45:36.509389Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.7554/eLife.58371
  locator: Figure 5B
  summary: Three serial sections of a sulfur-rich specimen show the same small, dividing
    symbiont at the lobule center. The two daughter cells are still connected. These
    sections document one division event.
  snapshot_sha256: a4214748d404b080d6406ff91d6dec4d39d00b345ab41b24fe4d7d3cdd50e999
  accessed_at: '2026-12-18T20:45:36.509389Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.7554/eLife.58371
  locator: Figure 1A–C
  summary: Smaller symbionts were more frequent in upper gradient fractions and larger
    ones in lower fractions. Between 300 and 1,300 cells were measured per filter,
    averaging 590. Fractions retained a mixture of sizes.
  snapshot_sha256: a4214748d404b080d6406ff91d6dec4d39d00b345ab41b24fe4d7d3cdd50e999
  accessed_at: '2026-12-18T20:45:36.509389Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.7554/eLife.58371
  locator: Figure 2 and Figure 2 supplement 1
  summary: In preparations from two specimens with intermediate trophosome sulfur,
    the larger-cell population had a higher median fluorescence signal per particle.
    The authors used the signal as a proxy for DNA and estimated up to a tenfold difference
    between large and small cells. The experiment did not count chromosomes or follow
    individual cell lineages.
  snapshot_sha256: a4214748d404b080d6406ff91d6dec4d39d00b345ab41b24fe4d7d3cdd50e999
  accessed_at: '2026-12-18T20:45:36.509389Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/intracellular_endosymbionts.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7d68a6a275
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/east-pacific-rise-annelid-intracellular-symbiont-size-and-location/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7d68a6a275
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/east-pacific-rise-annelid-intracellular-symbiont-size-and-location/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/east-pacific-rise-annelid-intracellular-symbiont-size-and-location/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7d68a6a275
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Spatial differentiation of intracellular symbionts in East Pacific Rise tubeworms
  outcome: supported
  summary: The study documents intracellular bacteria in bacteriocytes of the vestimentiferan
    tubeworm Riftia pachyptila. The investigators collected Riftia for the fractionation
    studies at a hydrothermal vent on the East Pacific Rise at about 2,500 m depth.
    This is an independently studied host. A mosaic of 50 electron micrographs from
    one tissue section in a sulfur-depleted specimen shows the smallest symbionts
    near the central vessel and larger ones toward the lobule edge. The observations
    are spatial positions in one section. Three serial sections of a sulfur-rich specimen
    show the same small, dividing symbiont at the lobule center. The two daughter
    cells are still connected. These sections document one division event. Smaller
    symbionts were more frequent in upper gradient fractions and larger ones in lower
    fractions. Between 300 and 1,300 cells were measured per filter, averaging 590.
    Fractions retained a mixture of sizes. In preparations from two specimens with
    intermediate trophosome sulfur, the larger-cell population had a higher median
    fluorescence signal per particle. The authors used the signal as a proxy for DNA
    and estimated up to a tenfold difference between large and small cells. The experiment
    did not count chromosomes or follow individual cell lineages.
  target_ids:
  - habitatmech:GOLD.7d68a6a275
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: east-pacific-rise-annelid-intracellular-symbiont-size-and-location
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tubeworm bacteriocytes provide a directly imaged example of intracellular
    annelid symbiont differentiation
  description: The study documents intracellular bacteria in bacteriocytes of the
    vestimentiferan tubeworm Riftia pachyptila. The investigators collected Riftia
    for the fractionation studies at a hydrothermal vent on the East Pacific Rise
    at about 2,500 m depth. This is an independently studied host. A mosaic of 50
    electron micrographs from one tissue section in a sulfur-depleted specimen shows
    the smallest symbionts near the central vessel and larger ones toward the lobule
    edge. The observations are spatial positions in one section. Three serial sections
    of a sulfur-rich specimen show the same small, dividing symbiont at the lobule
    center. The two daughter cells are still connected. These sections document one
    division event. Smaller symbionts were more frequent in upper gradient fractions
    and larger ones in lower fractions. Between 300 and 1,300 cells were measured
    per filter, averaging 590. Fractions retained a mixture of sizes. In preparations
    from two specimens with intermediate trophosome sulfur, the larger-cell population
    had a higher median fluorescence signal per particle. The authors used the signal
    as a proxy for DNA and estimated up to a tenfold difference between large and
    small cells. The experiment did not count chromosomes or follow individual cell
    lineages.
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
  - habitatmech:GOLD.7d68a6a275
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intracellular_endosymbionts.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add direct observations of symbiont size, cell division and DNA-associated
    fluorescence in an intracellular annelid habitat.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the distinction between a serially sectioned cell and independent division
    events.
  - Separate intact tissue from isolated fractions and fluorescence from chromosome
    counts.
  target_ids:
  - habitatmech:GOLD.7d68a6a275
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intracellular_endosymbionts.yaml
    role: Authoritative study graph
limitations:
- The images compare positions and cell sizes. They do not trace a complete cell lineage.
- The fluorescence measurement estimates relative DNA content. Ploidy and chromosome
  copy number were not directly counted.
- The frozen GOLD category lists no specimen. The paper supplies one host example.
  The two citations in the existing definition notes concern unrelated subjects.
related_reviews: []
```
