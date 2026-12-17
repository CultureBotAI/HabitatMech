# Methane carbon entered microbial membrane lipids in Lindenstock landfill cover soil

- Review: 20261217T103621Z-lindenstock-landfill-cover-methane-assimilation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:34:18.036650Z
- Finished UTC: 2026-12-17T10:36:21.875924Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Following an in-place carbon-13 methane tracer test at Lindenstock, several microbial membrane fatty acids in landfill cover soil became isotopically enriched. The study compared treated soil with pretreatment samples at the same depth and a contemporaneous reference.

## Scope And Provenance

Carbon assimilation by native microbial communities in field soil covering a Swiss landfill. The record already describes California temperature cycling, Florida isotope-based gas oxidation estimates and Iowa water percolation.

Selection: The frozen GOLD path identifies soil covering landfill waste and lists one organism. At Lindenstock the researchers examined cover soil in place at 45–55 cm. Its field tracer study is independent of the counted GOLD occurrence and of the three earlier studies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed0100066872f52336024b2c3c4b49874cc78b36.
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

### Transfer of labelled methane carbon into membrane lipids in field soil

evidence: supported. Targets: habitatmech:GOLD.9585ae445d.

Henneberger and colleagues sampled the 45–55 cm layer of soil covering the Lindenstock landfill at Liestal, Switzerland, in August and September 2011. They studied four tracer locations and one untreated reference location in the same cover. The researchers exposed four locations to methane containing carbon-13. They compared fatty acids in initial soil cores with those in neighboring soil collected at the same depth about 24 hours after tracer exposure. The reference location had the same two sampling occasions without tracer exposure. At location EM-1, the 16:1ω7 fatty acid had a carbon isotope composition of approximately −40 to −35‰ before the test and +160‰ after tracer exposure (Figure 3c, relative to VPDB). Fatty acids from unlabelled reference soil at C1-3 showed no detectable enrichment (Figure 2). This shift documents assimilation of methane-derived carbon into microbial membrane lipids. At EM-1, the authors calculated incorporation of 0.029 ng carbon-13 into the combined C14 and C16 fatty acids and 0.008 ng into C18 fatty acids per µg extracted fatty acids. At NM-1 the corresponding values were 0.027 and 0.001 ng/µg. These two locations received the same tracer concentration. Table 1 reports recoveries without replicate uncertainties.

## Findings

### F1: An in-place methane tracer documents microbial carbon assimilation in landfill cover soil

minor / open / confirmed; issue key: lindenstock-landfill-cover-methane-assimilation.

Henneberger and colleagues sampled the 45–55 cm layer of soil covering the Lindenstock landfill at Liestal, Switzerland, in August and September 2011. They studied four tracer locations and one untreated reference location in the same cover. The researchers exposed four locations to methane containing carbon-13. They compared fatty acids in initial soil cores with those in neighboring soil collected at the same depth about 24 hours after tracer exposure. The reference location had the same two sampling occasions without tracer exposure. At location EM-1, the 16:1ω7 fatty acid had a carbon isotope composition of approximately −40 to −35‰ before the test and +160‰ after tracer exposure (Figure 3c, relative to VPDB). Fatty acids from unlabelled reference soil at C1-3 showed no detectable enrichment (Figure 2). This shift documents assimilation of methane-derived carbon into microbial membrane lipids. At EM-1, the authors calculated incorporation of 0.029 ng carbon-13 into the combined C14 and C16 fatty acids and 0.008 ng into C18 fatty acids per µg extracted fatty acids. At NM-1 the corresponding values were 0.027 and 0.001 ng/µg. These two locations received the same tracer concentration. Table 1 reports recoveries without replicate uncertainties.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field tracer comparison and measured lipid isotope response at Lindenstock.

- Keep the three existing graphs and their curation events.
- Distinguish the measured isotope ratios from calculated label incorporation, preserve the extract denominator and identify the untreated reference.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cover_soil.yaml; Native identity and source attestation | supports | The frozen GOLD path identifies soil covering landfill waste and lists one organism. At Lindenstock the researchers examined cover soil in place at 45–55 cm. Its field tracer study is independent of the counted GOLD occurrence and of the three earlier studies. |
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
review_id: 20261217T103621Z-lindenstock-landfill-cover-methane-assimilation
kind: record
repository: CultureBotAI/HabitatMech
title: Methane carbon entered microbial membrane lipids in Lindenstock landfill cover
  soil
started_at: '2026-12-17T10:34:18.036650Z'
finished_at: '2026-12-17T10:36:21.875924Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the journal-layout primary source, inspected the original
    plotted isotope signals, verified treatment and reference collection sites and
    sampling dates, and checked units and analytical limitations with an independent
    reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Following an in-place carbon-13 methane tracer test at Lindenstock, several
  microbial membrane fatty acids in landfill cover soil became isotopically enriched.
  The study compared treated soil with pretreatment samples at the same depth and
  a contemporaneous reference.
source:
  git_revision: ed0100066872f52336024b2c3c4b49874cc78b36
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: ca9e23878448d9a13eb85258143c86d98b4343f764882a39a00f6047f9e770b1
    role: target
  - path: reviews/structured/20261216T141722Z-cedar-rapids-landfill-soil-cover-percolation/review.yaml
    sha256: 66c773abeeb240c8b07cd2d55c433156f590d65dc3cf86197583319b8c098c92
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
  locator: Native identity and source attestation
  summary: The frozen GOLD path identifies soil covering landfill waste and lists
    one organism. At Lindenstock the researchers examined cover soil in place at 45–55
    cm. Its field tracer study is independent of the counted GOLD occurrence and of
    the three earlier studies.
  snapshot_sha256: ca9e23878448d9a13eb85258143c86d98b4343f764882a39a00f6047f9e770b1
  accessed_at: '2026-12-17T10:36:21.875924Z'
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
  accessed_at: '2026-12-17T10:36:21.875924Z'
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
  accessed_at: '2026-12-17T10:36:21.875924Z'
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
  accessed_at: '2026-12-17T10:36:21.875924Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/lindenstock-landfill-cover-methane-assimilation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/lindenstock-landfill-cover-methane-assimilation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/lindenstock-landfill-cover-methane-assimilation/projected.tsv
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
  topic: Transfer of labelled methane carbon into membrane lipids in field soil
  outcome: supported
  summary: Henneberger and colleagues sampled the 45–55 cm layer of soil covering
    the Lindenstock landfill at Liestal, Switzerland, in August and September 2011.
    They studied four tracer locations and one untreated reference location in the
    same cover. The researchers exposed four locations to methane containing carbon-13.
    They compared fatty acids in initial soil cores with those in neighboring soil
    collected at the same depth about 24 hours after tracer exposure. The reference
    location had the same two sampling occasions without tracer exposure. At location
    EM-1, the 16:1ω7 fatty acid had a carbon isotope composition of approximately
    −40 to −35‰ before the test and +160‰ after tracer exposure (Figure 3c, relative
    to VPDB). Fatty acids from unlabelled reference soil at C1-3 showed no detectable
    enrichment (Figure 2). This shift documents assimilation of methane-derived carbon
    into microbial membrane lipids. At EM-1, the authors calculated incorporation
    of 0.029 ng carbon-13 into the combined C14 and C16 fatty acids and 0.008 ng into
    C18 fatty acids per µg extracted fatty acids. At NM-1 the corresponding values
    were 0.027 and 0.001 ng/µg. These two locations received the same tracer concentration.
    Table 1 reports recoveries without replicate uncertainties.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: lindenstock-landfill-cover-methane-assimilation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An in-place methane tracer documents microbial carbon assimilation in landfill
    cover soil
  description: Henneberger and colleagues sampled the 45–55 cm layer of soil covering
    the Lindenstock landfill at Liestal, Switzerland, in August and September 2011.
    They studied four tracer locations and one untreated reference location in the
    same cover. The researchers exposed four locations to methane containing carbon-13.
    They compared fatty acids in initial soil cores with those in neighboring soil
    collected at the same depth about 24 hours after tracer exposure. The reference
    location had the same two sampling occasions without tracer exposure. At location
    EM-1, the 16:1ω7 fatty acid had a carbon isotope composition of approximately
    −40 to −35‰ before the test and +160‰ after tracer exposure (Figure 3c, relative
    to VPDB). Fatty acids from unlabelled reference soil at C1-3 showed no detectable
    enrichment (Figure 2). This shift documents assimilation of methane-derived carbon
    into microbial membrane lipids. At EM-1, the authors calculated incorporation
    of 0.029 ng carbon-13 into the combined C14 and C16 fatty acids and 0.008 ng into
    C18 fatty acids per µg extracted fatty acids. At NM-1 the corresponding values
    were 0.027 and 0.001 ng/µg. These two locations received the same tracer concentration.
    Table 1 reports recoveries without replicate uncertainties.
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
  description: Add the field tracer comparison and measured lipid isotope response
    at Lindenstock.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the three existing graphs and their curation events.
  - Distinguish the measured isotope ratios from calculated label incorporation, preserve
    the extract denominator and identify the untreated reference.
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
  review_id: 20261216T141722Z-cedar-rapids-landfill-soil-cover-percolation
  relationship: follows_up
```
