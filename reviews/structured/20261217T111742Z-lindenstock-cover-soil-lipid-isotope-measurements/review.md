# Classify measured isotope enrichment and tracer recovery in landfill cover soil

- Review: 20261217T111742Z-lindenstock-cover-soil-lipid-isotope-measurements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:13:13.520882Z
- Finished UTC: 2026-12-17T11:17:42.150227Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The tracer experiment measured the carbon isotope composition of a membrane lipid and the mass of labelled carbon recovered per unit of extracted fatty acid. These are chemical properties of soil lipid fractions. The evidence for methane-carbon assimilation and the limits of the field comparison remain attached to the original edges.

## Scope And Provenance

Carbon assimilation by native microbial communities in field soil covering a Swiss landfill. The record already describes California temperature cycling, Florida isotope-based gas oxidation estimates and Iowa water percolation.

Selection: The frozen GOLD path identifies soil covering landfill waste and lists one organism. At Lindenstock the researchers examined cover soil in place at 45–55 cm. Its field tracer study is independent of the counted GOLD occurrence and of the three earlier studies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a96e8e74143728c21aaf2da7f8ef648bc00de3a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9585ae445d | data/habitats/terrestrial/cover_soil.yaml | generated | landfill cover soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |

## Scientific And Domain Assessments

### Classify measured isotope enrichment and tracer recovery in landfill cover soil

evidence: supported. Targets: habitatmech:GOLD.9585ae445d.

The tracer experiment measured the carbon isotope composition of a membrane lipid and the mass of labelled carbon recovered per unit of extracted fatty acid. These are chemical properties of soil lipid fractions. The evidence for methane-carbon assimilation and the limits of the field comparison remain attached to the original edges.

## Findings

### F1: Classify measured isotope enrichment and tracer recovery in landfill cover soil

minor / open / confirmed; issue key: lindenstock-cover-soil-lipid-isotope-measurements.

The tracer experiment measured the carbon isotope composition of a membrane lipid and the mass of labelled carbon recovered per unit of extracted fatty acid. These are chemical properties of soil lipid fractions. The evidence for methane-carbon assimilation and the limits of the field comparison remain attached to the original edges.

## Recommended Actions And Acceptance Checks

### ACT1

Classify measured isotope enrichment and tracer recovery in landfill cover soil.

- Check the endpoint classifications against the original study and the native schema.
- Compare every citation and numerical observation with the prior native graph.
- Preserve the existing graph IDs, all adjacent graphs and every previous curation event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cover_soil.yaml; Most recent study, measured endpoints | supports | The tracer experiment measured the carbon isotope composition of a membrane lipid and the mass of labelled carbon recovered per unit of extracted fatty acid. These are chemical properties of soil lipid fractions. The evidence for methane-carbon assimilation and the limits of the field comparison remain attached to the original edges. |
| E2 | https://doi.org/10.1111/j.1574-6941.2012.01477.x; Study site, soil collection and field tracer comparisons, pp. 393–395 | supports | Henneberger and colleagues sampled the 45–55 cm layer of soil covering the Lindenstock landfill at Liestal, Switzerland, in August and September 2011. They studied four tracer locations and one untreated reference location in the same cover. The researchers exposed four locations to methane containing carbon-13. They compared fatty acids in initial soil cores with those in neighboring soil collected at the same depth about 24 hours after tracer exposure. The reference location had the same two sampling occasions without tracer exposure. |
| E3 | https://doi.org/10.1111/j.1574-6941.2012.01477.x; Figures 2 and 3c and Results, carbon-13 labeling of fatty acids, pp. 396–398 | supports | At location EM-1, the 16:1ω7 fatty acid had a carbon isotope composition of approximately −40 to −35‰ before the test and +160‰ after tracer exposure (Figure 3c, relative to VPDB). Fatty acids from unlabelled reference soil at C1-3 showed no detectable enrichment (Figure 2). This shift documents assimilation of methane-derived carbon into microbial membrane lipids. |
| E4 | https://doi.org/10.1111/j.1574-6941.2012.01477.x; Table 1 and Results, values at EM-1 and NM-1, pp. 395–397 | supports | At EM-1, the authors calculated incorporation of 0.029 ng carbon-13 into the combined C14 and C16 fatty acids and 0.008 ng into C18 fatty acids per µg extracted fatty acids. At NM-1 the corresponding values were 0.027 and 0.001 ng/µg. These two locations received the same tracer concentration. Table 1 reports recoveries without replicate uncertainties. |

## Limits And Additional Notes

- Five locations were studied in one landfill. The locations were selected for differences in previously observed methane oxidation. The lipid samples at the two visits came from neighboring positions in the same depth interval.
- The reported fatty-acid isotope precision was ±1‰. The absolute isotope estimates at the separate C1-1 location were affected by instrument baseline drift. C1-2 received a lower tracer concentration than EM-1 and NM-1. The plotted EM-1 values are approximate.
- The recovered label is normalized to the mass of fatty acids in the soil extract. The experiment did not quantify carbon incorporated per mass of soil or total carbon uptake by an individual species. Separate potential oxidation rates use a soil-air-volume denominator.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111742Z-lindenstock-cover-soil-lipid-isotope-measurements
kind: record
repository: CultureBotAI/HabitatMech
title: Classify measured isotope enrichment and tracer recovery in landfill cover
  soil
started_at: '2026-12-17T11:13:13.520882Z'
finished_at: '2026-12-17T11:17:42.150227Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the reported measurements, their field design and
    the definitions of the native graph node types.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The tracer experiment measured the carbon isotope composition of a membrane
  lipid and the mass of labelled carbon recovered per unit of extracted fatty acid.
  These are chemical properties of soil lipid fractions. The evidence for methane-carbon
  assimilation and the limits of the field comparison remain attached to the original
  edges.
source:
  git_revision: a96e8e74143728c21aaf2da7f8ef648bc00de3a6
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: 7e85077ee7872a42c16e5f02a41833eef858638bec89d798d7b042219d04ef66
    role: target
  - path: reviews/structured/20261217T103621Z-lindenstock-landfill-cover-methane-assimilation/review.yaml
    sha256: e60b9893effd0df594aff827006df9de4233b78a3ea77f4480541d287740e51b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.9585ae445d
  label: landfill cover soil
  path: data/habitats/terrestrial/cover_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
scope:
  description: Carbon assimilation by native microbial communities in field soil covering
    a Swiss landfill. The record already describes California temperature cycling,
    Florida isotope-based gas oxidation estimates and Iowa water percolation.
  selection: The frozen GOLD path identifies soil covering landfill waste and lists
    one organism. At Lindenstock the researchers examined cover soil in place at 45–55
    cm. Its field tracer study is independent of the counted GOLD occurrence and of
    the three earlier studies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9585ae445d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cover_soil.yaml
  locator: Most recent study, measured endpoints
  summary: The tracer experiment measured the carbon isotope composition of a membrane
    lipid and the mass of labelled carbon recovered per unit of extracted fatty acid.
    These are chemical properties of soil lipid fractions. The evidence for methane-carbon
    assimilation and the limits of the field comparison remain attached to the original
    edges.
  snapshot_sha256: 7e85077ee7872a42c16e5f02a41833eef858638bec89d798d7b042219d04ef66
  accessed_at: '2026-12-17T11:17:42.150227Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01477.x
  locator: Study site, soil collection and field tracer comparisons, pp. 393–395
  summary: Henneberger and colleagues sampled the 45–55 cm layer of soil covering
    the Lindenstock landfill at Liestal, Switzerland, in August and September 2011.
    They studied four tracer locations and one untreated reference location in the
    same cover. The researchers exposed four locations to methane containing carbon-13.
    They compared fatty acids in initial soil cores with those in neighboring soil
    collected at the same depth about 24 hours after tracer exposure. The reference
    location had the same two sampling occasions without tracer exposure.
  snapshot_sha256: 6e2f3b4f247d9b7cb52c62e6da5e3827ed1daa9a4e9b8a564c8672db8c7508a1
  accessed_at: '2026-12-17T11:17:42.150227Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01477.x
  locator: Figures 2 and 3c and Results, carbon-13 labeling of fatty acids, pp. 396–398
  summary: At location EM-1, the 16:1ω7 fatty acid had a carbon isotope composition
    of approximately −40 to −35‰ before the test and +160‰ after tracer exposure (Figure
    3c, relative to VPDB). Fatty acids from unlabelled reference soil at C1-3 showed
    no detectable enrichment (Figure 2). This shift documents assimilation of methane-derived
    carbon into microbial membrane lipids.
  snapshot_sha256: 6e2f3b4f247d9b7cb52c62e6da5e3827ed1daa9a4e9b8a564c8672db8c7508a1
  accessed_at: '2026-12-17T11:17:42.150227Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01477.x
  locator: Table 1 and Results, values at EM-1 and NM-1, pp. 395–397
  summary: At EM-1, the authors calculated incorporation of 0.029 ng carbon-13 into
    the combined C14 and C16 fatty acids and 0.008 ng into C18 fatty acids per µg
    extracted fatty acids. At NM-1 the corresponding values were 0.027 and 0.001 ng/µg.
    These two locations received the same tracer concentration. Table 1 reports recoveries
    without replicate uncertainties.
  snapshot_sha256: 6e2f3b4f247d9b7cb52c62e6da5e3827ed1daa9a4e9b8a564c8672db8c7508a1
  accessed_at: '2026-12-17T11:17:42.150227Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/cover_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-lake-brown-salt-crust-c384/.temp/lindenstock-cover-soil-lipid-isotope-measurements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-lake-brown-salt-crust-c384/.temp/lindenstock-cover-soil-lipid-isotope-measurements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-lake-brown-salt-crust-c384/.temp/lindenstock-cover-soil-lipid-isotope-measurements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Classify measured isotope enrichment and tracer recovery in landfill cover
    soil
  outcome: supported
  summary: The tracer experiment measured the carbon isotope composition of a membrane
    lipid and the mass of labelled carbon recovered per unit of extracted fatty acid.
    These are chemical properties of soil lipid fractions. The evidence for methane-carbon
    assimilation and the limits of the field comparison remain attached to the original
    edges.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: lindenstock-cover-soil-lipid-isotope-measurements
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Classify measured isotope enrichment and tracer recovery in landfill cover
    soil
  description: The tracer experiment measured the carbon isotope composition of a
    membrane lipid and the mass of labelled carbon recovered per unit of extracted
    fatty acid. These are chemical properties of soil lipid fractions. The evidence
    for methane-carbon assimilation and the limits of the field comparison remain
    attached to the original edges.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify measured isotope enrichment and tracer recovery in landfill
    cover soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the endpoint classifications against the original study and the native schema.
  - Compare every citation and numerical observation with the prior native graph.
  - Preserve the existing graph IDs, all adjacent graphs and every previous curation
    event.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
limitations:
- Five locations were studied in one landfill. The locations were selected for differences
  in previously observed methane oxidation. The lipid samples at the two visits came
  from neighboring positions in the same depth interval.
- The reported fatty-acid isotope precision was ±1‰. The absolute isotope estimates
  at the separate C1-1 location were affected by instrument baseline drift. C1-2 received
  a lower tracer concentration than EM-1 and NM-1. The plotted EM-1 values are approximate.
- The recovered label is normalized to the mass of fatty acids in the soil extract.
  The experiment did not quantify carbon incorporated per mass of soil or total carbon
  uptake by an individual species. Separate potential oxidation rates use a soil-air-volume
  denominator.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T103621Z-lindenstock-landfill-cover-methane-assimilation
  relationship: follows_up
```
