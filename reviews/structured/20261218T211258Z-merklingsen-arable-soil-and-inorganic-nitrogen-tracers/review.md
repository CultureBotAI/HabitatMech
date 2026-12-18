# Ammonium-derived nitrogen in soil nitrite and nitrate from Merklingsen arable soil

- Review: 20261218T211258Z-merklingsen-arable-soil-and-inorganic-nitrogen-tracers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:10:27.135556Z
- Finished UTC: 2026-12-18T21:12:58.263422Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the ammonium-labelled columns, both oxidized fractions contained enriched nitrogen. Mean nitrite enrichment in each moisture series dropped much more across the two phases than did nitrate enrichment. The nitrate-labelled treatment also yielded enriched nitrite. The measurements constrain substrate provenance while allowing several transformation routes.

## Scope And Provenance

Two existing substrate and product relationships in the agricultural soil nitrogen graph, reviewed against measurements in repacked silt loam from the upper 30 cm of one arable field.

Selection: The earlier field experiments establish end-of-season ammonium-derived nitrate stocks or transport. A separate 2018 laboratory series directly analysed both nitrite and nitrate in field-derived soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 575b87a927c00be6ea310d33875ee5656b1891e2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Source tracing in two chemically distinct oxidized nitrogen pools

evidence: supported. Targets: ENVO:00002259.

For ammonium-labelled soil, nitrite fell from 9.8 to 3.4 and from 12.2 to 6.7 atom % in the two moisture series; nitrate changed from 11.8 to 10.8 and from 12.2 to 11.2 atom %. Table S1 gives phase means. Figure S1 shows that the nitrate pool was already enriched at its first observation.

## Findings

### F1: The soil nitrogen synthesis lacks primary evidence resolving ammonium-derived nitrogen in the nitrite intermediate as well as nitrate

minor / open / confirmed; issue key: merklingsen-arable-soil-and-inorganic-nitrogen-tracers.

The field stock evidence records nitrate at harvest. A short-term soil isotope series distinguishes the two oxidized pools and allows separate evaluation of source identity and pathway uncertainty.

## Recommended Actions And Acceptance Checks

### ACT1

Add two partial primary laboratory evidence entries for labelled nitrogen in separately measured nitrite and nitrate, preserving their distinct units and sampling limits.

- Verify Table S1 phase, isotope-label and measured-pool assignments against the published original.
- Check the figure’s axis and first point, the number of soil columns per destructive visit and the interpretation of model-derived rates.
- Retain all earlier graph and edge identities, evidence and source attestations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Agricultural nitrogen nitrification loss, ammonium source and nitrate product edges | supports | Prior reviews and the Enon field study connect fertilizer ammonium to residual soil nitrate at corn harvest. |
| E2 | reviews/structured/20261218T131743Z-piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage/review.yaml; Piracicaba review of nitrogen movement past 80 cm | supports | The existing primary evidence distinguishes nitrate transport from standing harvest stocks. |
| E3 | DOI:10.1038/s41598-021-83786-w; Lewicka-Szczebak et al., Soil nitrite characteristics, pp. 2–3 and Laboratory incubations, p. 8. Merklingsen upper 30 cm of arable soil, 2018 oxic column experiment. | supports | The oxic experiments used two moisture levels and reciprocal labelled fertilizer salts in separately repacked portions of one field soil. Soil was sampled destructively. |
| E4 | DOI:10.1038/s41598-021-83786-w; Published Supplement, Figure S1A–B (time series in atom percent excess) and Table S1 (phase means and SD in atom percent). Columns L1a, L1b, L2a and L2b. | supports | The published table reports phase means and standard deviations for measured nitrogen isotope abundances in separately assayed nitrite and nitrate pools. |

## Limits And Additional Notes

- One field soil was used. Methods report one destructive column divided into three subsamples at a sampling event. Table S1 footnotes four replicates and five samplings. The table does not demonstrate four independent soil columns at each date.
- Both moisture arms received water on day six. The original lacks a contemporaneous arm held at its initial moisture throughout, and no phase-specific treatment P value accompanies these means.
- Nitrite had more than one source. Initial enrichment was already present in the nitrate pool at the first plotted observation. An initial conversion rate, a uniquely direct enzyme route and gross nitrification cannot be assigned from these pool assays.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T211258Z-merklingsen-arable-soil-and-inorganic-nitrogen-tracers
kind: record
repository: CultureBotAI/HabitatMech
title: Ammonium-derived nitrogen in soil nitrite and nitrate from Merklingsen arable
  soil
started_at: '2026-12-18T21:10:27.135556Z'
finished_at: '2026-12-18T21:12:58.263422Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers separately verified the original supplemental table
    and figure against it and checked the main soil-sampling methods, phase design
    and article-wide replication footnote.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the ammonium-labelled columns, both oxidized fractions contained enriched
  nitrogen. Mean nitrite enrichment in each moisture series dropped much more across
  the two phases than did nitrate enrichment. The nitrate-labelled treatment also
  yielded enriched nitrite. The measurements constrain substrate provenance while
  allowing several transformation routes.
source:
  git_revision: 575b87a927c00be6ea310d33875ee5656b1891e2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: f486cc2f2b60baa91cdc92da813d5b41490e8e2716a03e7bbcebb850d1cdd3fb
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T131743Z-piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage/review.yaml
    sha256: dff99c02e1ad00bf6367ce08d0e38004f6d60f68d4a523e586ec57653fa96a17
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: Two existing substrate and product relationships in the agricultural
    soil nitrogen graph, reviewed against measurements in repacked silt loam from
    the upper 30 cm of one arable field.
  selection: The earlier field experiments establish end-of-season ammonium-derived
    nitrate stocks or transport. A separate 2018 laboratory series directly analysed
    both nitrite and nitrate in field-derived soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Agricultural nitrogen nitrification loss, ammonium source and nitrate product
    edges
  summary: Prior reviews and the Enon field study connect fertilizer ammonium to residual
    soil nitrate at corn harvest.
  snapshot_sha256: 306b5815348bc13a645e21db84ea7ae4c3a371228923b16359f044ef92bece3d
  accessed_at: '2026-12-18T21:12:58.263422Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T131743Z-piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage/review.yaml
  locator: Piracicaba review of nitrogen movement past 80 cm
  summary: The existing primary evidence distinguishes nitrate transport from standing
    harvest stocks.
  snapshot_sha256: dff99c02e1ad00bf6367ce08d0e38004f6d60f68d4a523e586ec57653fa96a17
  accessed_at: '2026-12-18T21:12:58.263422Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1038/s41598-021-83786-w
  locator: Lewicka-Szczebak et al., Soil nitrite characteristics, pp. 2–3 and Laboratory
    incubations, p. 8. Merklingsen upper 30 cm of arable soil, 2018 oxic column experiment.
  summary: The oxic experiments used two moisture levels and reciprocal labelled fertilizer
    salts in separately repacked portions of one field soil. Soil was sampled destructively.
  snapshot_sha256: 650cd10ce59af10839b678a3a11e7c193c483291dfde5aafcd7f92c8dc366ea5
  accessed_at: '2026-12-18T21:12:58.263422Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1038/s41598-021-83786-w
  locator: Published Supplement, Figure S1A–B (time series in atom percent excess)
    and Table S1 (phase means and SD in atom percent). Columns L1a, L1b, L2a and L2b.
  summary: The published table reports phase means and standard deviations for measured
    nitrogen isotope abundances in separately assayed nitrite and nitrate pools.
  snapshot_sha256: 0c91483a18bcc728a6a67439b9bc2c533600254bbc5343eb6820e7ab94476c2d
  accessed_at: '2026-12-18T21:12:58.263422Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/merklingsen-arable-soil-and-inorganic-nitrogen-tracers/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/merklingsen-arable-soil-and-inorganic-nitrogen-tracers/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-frozen-avian-c384/.temp/merklingsen-arable-soil-and-inorganic-nitrogen-tracers/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Source tracing in two chemically distinct oxidized nitrogen pools
  outcome: supported
  summary: For ammonium-labelled soil, nitrite fell from 9.8 to 3.4 and from 12.2
    to 6.7 atom % in the two moisture series; nitrate changed from 11.8 to 10.8 and
    from 12.2 to 11.2 atom %. Table S1 gives phase means. Figure S1 shows that the
    nitrate pool was already enriched at its first observation.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: merklingsen-arable-soil-and-inorganic-nitrogen-tracers
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The soil nitrogen synthesis lacks primary evidence resolving ammonium-derived
    nitrogen in the nitrite intermediate as well as nitrate
  description: The field stock evidence records nitrate at harvest. A short-term soil
    isotope series distinguishes the two oxidized pools and allows separate evaluation
    of source identity and pathway uncertainty.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add two partial primary laboratory evidence entries for labelled nitrogen
    in separately measured nitrite and nitrate, preserving their distinct units and
    sampling limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify Table S1 phase, isotope-label and measured-pool assignments against the
    published original.
  - Check the figure’s axis and first point, the number of soil columns per destructive
    visit and the interpretation of model-derived rates.
  - Retain all earlier graph and edge identities, evidence and source attestations.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- One field soil was used. Methods report one destructive column divided into three
  subsamples at a sampling event. Table S1 footnotes four replicates and five samplings.
  The table does not demonstrate four independent soil columns at each date.
- Both moisture arms received water on day six. The original lacks a contemporaneous
  arm held at its initial moisture throughout, and no phase-specific treatment P value
  accompanies these means.
- Nitrite had more than one source. Initial enrichment was already present in the
  nitrate pool at the first plotted observation. An initial conversion rate, a uniquely
  direct enzyme route and gross nitrification cannot be assigned from these pool assays.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T131743Z-piracicaba-corn-soil-ammonium-derived-nitrate-in-drainage
  relationship: The prior Piracicaba field work estimated ammonium-derived nitrate
    transport. The Merklingsen laboratory series measured isotope enrichment in nitrite
    and nitrate from a different arable soil.
```
