# Wetting and connected macropore water in arable topsoil from Ultuna

- Review: 20261218T132500Z-ultuna-arable-soil-macropore-water-connectivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:23:58.584251Z
- Finished UTC: 2026-12-18T13:25:00.752986Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the highest rate both topsoil cores gained water in visible macropores, while only one developed a detectable spanning water cluster. The field cores give partial evidence for the broader water-film claims.

## Scope And Provenance

Two existing physical edges in the broad terrestrial biome synthesis. The soil-core observations give one agricultural example within that record.

Selection: The synthesis attributes continuous water films around substrates and cells to rain and pore geometry. The selected original directly imaged water redistribution during successive irrigation of intact arable soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 365e86ca09e72d7e06c83675d95a5c2d06e324d7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000446 | data/habitats/terrestrial/terrestrial_biome.yaml | generated | terrestrial biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000446 | The native validation passed. |
| overlay | passed | True | ENVO:00000446 | The native validation passed. |
| strict | passed | True | ENVO:00000446 | The native validation passed. |

## Scientific And Domain Assessments

### Water-filled pore volume and connectivity during increasing irrigation of two intact topsoil cores

evidence: supported. Targets: ENVO:00000446.

Between 10 and 50 mm/h the fraction of imaged macropore volume with a detectable water increase rose from about 0.16 to 0.29 in T1 and 0.13 to 0.66 in T2. T2 alone ponded and one cluster held 82% of its visible macropore water at 50 mm/h. The reported connection probability was 0.695. Figure 12d displays a fraction of about 0.83.

## Findings

### F1: The synthesis assigns cellular-scale film connectivity to wetting and pore geometry without primary measurements at the scale claimed

minor / open / confirmed; issue key: ultuna-arable-soil-macropore-water-connectivity.

The existing descriptions extend from soil wetting and pores to water continuity around individual cells. The original soil-core measurements establish how visible water volume and connectivity change under increased irrigation and set an explicit spatial limit on the inference.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two primary physical comparisons and qualify each edge to the scale at which soil water was observed.

- Verify the pore-volume denominators and controls at 10 and 50 mm/h.
- Distinguish T1 from T2 and an imaged top-to-bottom water cluster from thin films around individual cells.
- Preserve both graphs, all existing nodes and edges, original evidence and the frozen memberships.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/terrestrial_biome.yaml; Terrestrial biome root, litter and soil pulses, two water-film edges | supports | Each edge cites the soil-drought review. Their descriptions extend to continuous water around individual cells. |
| E2 | reviews/structured/20261215T170306Z-terrestrial-biome-litter-loss/review.yaml; Djukic et al. terrestrial field comparison | supports | The previous review documents cross-biome litter loss and provides a separate unchanged primary graph on this record. |
| E3 | DOI:10.1016/j.geoderma.2023.116721; Schwenk, Jarvis, Larsbo and Koestel (2023), Sections 2.1, 2.3–2.5, 3.2–3.4 and 4. Figures 8, 9d and 12d. | supports | The increasing irrigation series links imposed wetting to the imaged macropore-water fraction and displays different connectivity in the two intact topsoils. |

## Limits And Additional Notes

- One field supplied two topsoil cores. Irrigation rates were successively increased in each core and there were no independent replicate fields or reported significance tests for this comparison.
- Image analysis detected substantial increases in voxel water content relative to initial drainage. Its effective spatial resolution was about 330 µm. Registration uncertainty limits the interpretation of wall-film-like features.
- Ponding occurred only in T2 at 50 mm/h. Differences in pore geometry were observed, while the proposed flow-restricting layer and transport through subresolution pores remained inferences. The study did not follow cells.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T132500Z-ultuna-arable-soil-macropore-water-connectivity
kind: record
repository: CultureBotAI/HabitatMech
title: Wetting and connected macropore water in arable topsoil from Ultuna
started_at: '2026-12-18T13:23:58.584251Z'
finished_at: '2026-12-18T13:25:00.752986Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original figures, sample
    identities, repeated irrigation rates, distinction between thresholded changes
    and total water, and limits on thin-film observations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the highest rate both topsoil cores gained water in visible macropores,
  while only one developed a detectable spanning water cluster. The field cores give
  partial evidence for the broader water-film claims.
source:
  git_revision: 365e86ca09e72d7e06c83675d95a5c2d06e324d7
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/terrestrial_biome.yaml
    sha256: ed1a44301a9324e1f8371bed4547eb8210f4aea8b07611d36a4f72fc2327aae5
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261215T170306Z-terrestrial-biome-litter-loss/review.yaml
    sha256: c974bbe41859cd2d929c52137fc7135325f862148f2cf8246a730a9c65a18436
    role: context
targets:
- target_id: ENVO:00000446
  label: terrestrial biome
  path: data/habitats/terrestrial/terrestrial_biome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/terrestrial_biome.yaml
    role: Authoritative study graph
scope:
  description: Two existing physical edges in the broad terrestrial biome synthesis.
    The soil-core observations give one agricultural example within that record.
  selection: The synthesis attributes continuous water films around substrates and
    cells to rain and pore geometry. The selected original directly imaged water redistribution
    during successive irrigation of intact arable soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000446
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/terrestrial_biome.yaml
  locator: Terrestrial biome root, litter and soil pulses, two water-film edges
  summary: Each edge cites the soil-drought review. Their descriptions extend to continuous
    water around individual cells.
  snapshot_sha256: 54def7ca36951f716deb3bbd744f0d68334d4a7434e698666719b6fb63343162
  accessed_at: '2026-12-18T13:25:00.752986Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T170306Z-terrestrial-biome-litter-loss/review.yaml
  locator: Djukic et al. terrestrial field comparison
  summary: The previous review documents cross-biome litter loss and provides a separate
    unchanged primary graph on this record.
  snapshot_sha256: c974bbe41859cd2d929c52137fc7135325f862148f2cf8246a730a9c65a18436
  accessed_at: '2026-12-18T13:25:00.752986Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.geoderma.2023.116721
  locator: Schwenk, Jarvis, Larsbo and Koestel (2023), Sections 2.1, 2.3–2.5, 3.2–3.4
    and 4. Figures 8, 9d and 12d.
  summary: The increasing irrigation series links imposed wetting to the imaged macropore-water
    fraction and displays different connectivity in the two intact topsoils.
  snapshot_sha256: 547df632f1ef7a25fac31f3dac80670e632f1948a1c129de686168acd6f5f1f5
  accessed_at: '2026-12-18T13:25:00.752986Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/terrestrial_biome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000446
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ultuna-arable-soil-macropore-water-connectivity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000446
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ultuna-arable-soil-macropore-water-connectivity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/ultuna-arable-soil-macropore-water-connectivity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000446
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water-filled pore volume and connectivity during increasing irrigation of
    two intact topsoil cores
  outcome: supported
  summary: Between 10 and 50 mm/h the fraction of imaged macropore volume with a detectable
    water increase rose from about 0.16 to 0.29 in T1 and 0.13 to 0.66 in T2. T2 alone
    ponded and one cluster held 82% of its visible macropore water at 50 mm/h. The
    reported connection probability was 0.695. Figure 12d displays a fraction of about
    0.83.
  target_ids:
  - ENVO:00000446
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: ultuna-arable-soil-macropore-water-connectivity
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The synthesis assigns cellular-scale film connectivity to wetting and pore
    geometry without primary measurements at the scale claimed
  description: The existing descriptions extend from soil wetting and pores to water
    continuity around individual cells. The original soil-core measurements establish
    how visible water volume and connectivity change under increased irrigation and
    set an explicit spatial limit on the inference.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00000446
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/terrestrial_biome.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two primary physical comparisons and qualify each edge to the
    scale at which soil water was observed.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the pore-volume denominators and controls at 10 and 50 mm/h.
  - Distinguish T1 from T2 and an imaged top-to-bottom water cluster from thin films
    around individual cells.
  - Preserve both graphs, all existing nodes and edges, original evidence and the
    frozen memberships.
  target_ids:
  - ENVO:00000446
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/terrestrial_biome.yaml
    role: Authoritative study graph
limitations:
- One field supplied two topsoil cores. Irrigation rates were successively increased
  in each core and there were no independent replicate fields or reported significance
  tests for this comparison.
- Image analysis detected substantial increases in voxel water content relative to
  initial drainage. Its effective spatial resolution was about 330 µm. Registration
  uncertainty limits the interpretation of wall-film-like features.
- Ponding occurred only in T2 at 50 mm/h. Differences in pore geometry were observed,
  while the proposed flow-restricting layer and transport through subresolution pores
  remained inferences. The study did not follow cells.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T170306Z-terrestrial-biome-litter-loss
  relationship: The previous review documented litter mass loss in a separate graph
    on the same broad habitat. This revision concerns soil water in one arable topsoil.
```
