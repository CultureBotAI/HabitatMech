# Field isotope evidence for changing nitrous oxide sources in irrigated Yaqui Valley wheat soil

- Review: 20261218T130609Z-yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:05:05.560709Z
- Finished UTC: 2026-12-18T13:06:09.611899Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nitrous oxide emitted by ammonium-labelled soil was enriched in nitrogen-15 during drainage. From measured gas and soil isotopes the authors estimated a shift from denitrification to nitrification after irrigation and similar shares of four-week N₂O loss.

## Scope And Provenance

One existing process-to-gas edge in the agricultural soil synthesis. The field comparison used raised beds in one irrigated Mexican wheat field before planting.

Selection: The existing edge cites a review. Soil nitrogen-15 tracers and directly measured field gas provided an independent source comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7f192741ecce9fe412ef690dae76086a1708c527.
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

### Measured nitrogen isotope enrichment and the estimated contribution of nitrification to field N₂O loss

evidence: supported. Targets: ENVO:00002259.

Panek et al., Yaqui Valley wheat-field beds, November 1995, Figs. 2–4. In three fertilized plots, the authors measured the nitrogen isotope enrichment of emitted N₂O with paired ammonium or nitrate tracers. The 17 November means were approximately 2.9% versus 0.6% atom excess, respectively (Fig. 3a, ±1 SE). They estimated source fractions from gas and soil isotope enrichments and applied them to chamber fluxes in the neighboring unlabelled rings. Denitrification predominated two days after irrigation. The two processes contributed about equally on day four, and nitrification predominated by day six. Each accounted for approximately half the integrated four-week preplant N₂O loss. Those shares are isotope-based estimates and depend in part on assumed early soil-pool enrichment.

## Findings

### F1: Source-specific field evidence is absent from the nitrification-to-nitrous-oxide edge

minor / open / confirmed; issue key: yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide.

A generic process relationship gives no field isotope observation and no indication that the contributing process can change within one irrigation interval.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured gas isotope contrast and the separately estimated temporal contributions to the existing nitrification-to-nitrous-oxide edge.

- Check the November date, tracer assignments, isotope units, sampling period and measured versus estimated endpoints.
- Keep the three tracer plots separate from the four routine flux plots and the additional dinitrogen experiment.
- Verify all earlier study graphs, edge and node identities, source attestations and existing evidence items survive regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Agricultural nitrogen nitrification loss; nitrification generates nitrous oxide | supports | The existing edge describes process-specific N₂O formation using a synthesis citation. |
| E2 | reviews/structured/20261218T125837Z-yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement/review.yaml; Yangtze field trial of fertilizer management and extractable ammonium | supports | The earlier field study measured an ammonium pool under two fertilizer treatments. It did not measure N₂O source contributions. |
| E3 | DOI:10.2307/2641110; Panek et al., pp. 507–510, study design, isotope measurements and source partitioning; Figs. 2b, 3a–b and 4; Appendix. | supports | Panek et al., Yaqui Valley wheat-field beds, November 1995, Figs. 2–4. In three fertilized plots, the authors measured the nitrogen isotope enrichment of emitted N₂O with paired ammonium or nitrate tracers. The 17 November means were approximately 2.9% versus 0.6% atom excess, respectively (Fig. 3a, ±1 SE). They estimated source fractions from gas and soil isotope enrichments and applied them to chamber fluxes in the neighboring unlabelled rings. Denitrification predominated two days after irrigation. The two processes contributed about equally on day four, and nitrification predominated by day six. Each accounted for approximately half the integrated four-week preplant N₂O loss. Those shares are isotope-based estimates and depend in part on assumed early soil-pool enrichment. |

## Limits And Additional Notes

- One wheat field and one preplant irrigation interval were studied. Adjacent tracer rings and fresh sampling locations on later dates are nested within the same three source plots.
- Proportions and time-integrated source losses depend on isotope-mixing assumptions and extrapolation from sampled fluxes. The two-hour substrate enrichments were assumed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T130609Z-yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide
kind: record
repository: CultureBotAI/HabitatMech
title: Field isotope evidence for changing nitrous oxide sources in irrigated Yaqui
  Valley wheat soil
started_at: '2026-12-18T13:05:05.560709Z'
finished_at: '2026-12-18T13:06:09.611899Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the field design, isotope
    source attribution and plotted enrichment for the two labelled groups. The measured
    values were read from the image of the published original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nitrous oxide emitted by ammonium-labelled soil was enriched in nitrogen-15
  during drainage. From measured gas and soil isotopes the authors estimated a shift
  from denitrification to nitrification after irrigation and similar shares of four-week
  N₂O loss.
source:
  git_revision: 7f192741ecce9fe412ef690dae76086a1708c527
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: d9e773b5aca7b549be91f077b37ff5488b9981664a23411a598d10b8ea7be3d1
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T125837Z-yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement/review.yaml
    sha256: 4d4c1a6ca601c07854e910ba7cf80631ccc4dcbd83fd6e98f8bc6bb9df4169c3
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
  description: One existing process-to-gas edge in the agricultural soil synthesis.
    The field comparison used raised beds in one irrigated Mexican wheat field before
    planting.
  selection: The existing edge cites a review. Soil nitrogen-15 tracers and directly
    measured field gas provided an independent source comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Agricultural nitrogen nitrification loss; nitrification generates nitrous
    oxide
  summary: The existing edge describes process-specific N₂O formation using a synthesis
    citation.
  snapshot_sha256: 3ed419b726edc0ffe0c3e28ce5c33d8fbca30b8e7e1501a8a47c043d1ec2543a
  accessed_at: '2026-12-18T13:06:09.611899Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T125837Z-yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement/review.yaml
  locator: Yangtze field trial of fertilizer management and extractable ammonium
  summary: The earlier field study measured an ammonium pool under two fertilizer
    treatments. It did not measure N₂O source contributions.
  snapshot_sha256: 4d4c1a6ca601c07854e910ba7cf80631ccc4dcbd83fd6e98f8bc6bb9df4169c3
  accessed_at: '2026-12-18T13:06:09.611899Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.2307/2641110
  locator: Panek et al., pp. 507–510, study design, isotope measurements and source
    partitioning; Figs. 2b, 3a–b and 4; Appendix.
  summary: Panek et al., Yaqui Valley wheat-field beds, November 1995, Figs. 2–4.
    In three fertilized plots, the authors measured the nitrogen isotope enrichment
    of emitted N₂O with paired ammonium or nitrate tracers. The 17 November means
    were approximately 2.9% versus 0.6% atom excess, respectively (Fig. 3a, ±1 SE).
    They estimated source fractions from gas and soil isotope enrichments and applied
    them to chamber fluxes in the neighboring unlabelled rings. Denitrification predominated
    two days after irrigation. The two processes contributed about equally on day
    four, and nitrification predominated by day six. Each accounted for approximately
    half the integrated four-week preplant N₂O loss. Those shares are isotope-based
    estimates and depend in part on assumed early soil-pool enrichment.
  snapshot_sha256: 99b593711d1679bf9a3884a0d6eace7bc03784bb24babc5da118e15f785e6aa4
  accessed_at: '2026-12-18T13:06:09.611899Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide/projected.tsv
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
  topic: Measured nitrogen isotope enrichment and the estimated contribution of nitrification
    to field N₂O loss
  outcome: supported
  summary: Panek et al., Yaqui Valley wheat-field beds, November 1995, Figs. 2–4.
    In three fertilized plots, the authors measured the nitrogen isotope enrichment
    of emitted N₂O with paired ammonium or nitrate tracers. The 17 November means
    were approximately 2.9% versus 0.6% atom excess, respectively (Fig. 3a, ±1 SE).
    They estimated source fractions from gas and soil isotope enrichments and applied
    them to chamber fluxes in the neighboring unlabelled rings. Denitrification predominated
    two days after irrigation. The two processes contributed about equally on day
    four, and nitrification predominated by day six. Each accounted for approximately
    half the integrated four-week preplant N₂O loss. Those shares are isotope-based
    estimates and depend in part on assumed early soil-pool enrichment.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: yaqui-valley-wheat-soil-isotope-attribution-of-nitrous-oxide
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Source-specific field evidence is absent from the nitrification-to-nitrous-oxide
    edge
  description: A generic process relationship gives no field isotope observation and
    no indication that the contributing process can change within one irrigation interval.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured gas isotope contrast and the separately estimated
    temporal contributions to the existing nitrification-to-nitrous-oxide edge.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the November date, tracer assignments, isotope units, sampling period and
    measured versus estimated endpoints.
  - Keep the three tracer plots separate from the four routine flux plots and the
    additional dinitrogen experiment.
  - Verify all earlier study graphs, edge and node identities, source attestations
    and existing evidence items survive regeneration.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- One wheat field and one preplant irrigation interval were studied. Adjacent tracer
  rings and fresh sampling locations on later dates are nested within the same three
  source plots.
- Proportions and time-integrated source losses depend on isotope-mixing assumptions
  and extrapolation from sampled fluxes. The two-hour substrate enrichments were assumed.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T125837Z-yangtze-rice-field-soil-extractable-ammonium-and-fertilizer-placement
  relationship: The prior rice-field experiment assayed soil ammonium as a function
    of fertilizer regimen. This independent wheat-field experiment traced the source
    of emitted nitrous oxide.
```
