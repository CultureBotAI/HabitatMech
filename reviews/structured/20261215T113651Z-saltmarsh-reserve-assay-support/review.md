# Goodwin Islands site description and transition-soil tracer evidence

- Review: 20261215T113651Z-saltmarsh-reserve-assay-support
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:30:01.753332Z
- Finished UTC: 2026-12-15T11:36:51.869699Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The reserve description corroborates the salt-marsh and maritime upland setting. Wilson and Megonigal identify the sampled transition zone, its soil cores and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay edge.

## Scope And Provenance

Evidence-item support, experiment design and the measured endpoint in the existing graph.

Selection: Target selected by the integrated soil-material boundary audit, checked against the c384 baseline.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-schema | passed | True | habitatmech:GOLD.0bf8cdd127 | Native check completed on the named file. |
| baseline-overlay | passed | True | habitatmech:GOLD.0bf8cdd127 | Native check completed on the named file. |
| candidate | passed | True | habitatmech:GOLD.0bf8cdd127 | Native check completed on the named file. |

## Scientific And Domain Assessments

### Measured endpoint and experimental source

evidence: supported. Targets: habitatmech:GOLD.0bf8cdd127.

The authors describe a transect from upland forest to tidal salt marsh, three replicate cores from the transition zone and duplicate subsamples. Table 2 reports potential dinitrogen production of 12 ± 2.3 and ammonium production of 4.8 ± 0.38 nmol nitrogen per gram wet soil per hour for that zone, means and standard errors.

### Reserve geography provides partial support for the assay attribution

evidence: concern. Targets: habitatmech:GOLD.0bf8cdd127.

The reserve description corroborates the salt-marsh and maritime upland setting. Wilson and Megonigal identify the sampled transition zone, its soil cores and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay edge.

## Findings

### F1: Reserve geography provides partial support for the assay attribution

minor / open / confirmed; issue key: saltmarsh-transition-reserve-citation-assay-support.

The reserve description corroborates the salt-marsh and maritime upland setting. Wilson and Megonigal identify the sampled transition zone, its soil cores and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay edge.

## Recommended Actions And Acceptance Checks

### ACT1

The reserve description corroborates the salt-marsh and maritime upland setting. Wilson and Megonigal identify the sampled transition zone, its soil cores and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay edge.

- Apply the reviewed evidence qualification, preserving the identifiers and measured endpoints.
- Run and inspect a forced native canary, then validate the overlay, generated record and appended history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/salt_marsh.yaml; saltmarsh_transition_wilson2025_nitrate_tracer_products | supports | The reserve website and the primary study both carry SUPPORT on the soil-to-assay edge. Its reserve-specific note limits the website to corroboration of the geographic setting. |
| E2 | https://doi.org/10.1016/j.soilbio.2025.109904; Wilson and Megonigal, sections 2.1, 2.4 and 2.5, Results 3.2, Figures 3c and 6c, and Table 2, Goodwin Islands transition row | supports | The authors describe a transect from upland forest to tidal salt marsh, three replicate cores from the transition zone and duplicate subsamples. Table 2 reports potential dinitrogen production of 12 ± 2.3 and ammonium production of 4.8 ± 0.38 nmol nitrogen per gram wet soil per hour for that zone, means and standard errors. |
| E3 | https://www.vims.edu/cbnerr/about/reserve_components/goodwin/; The Goodwin Islands, opening site description and Representative Coastal Habitats | partial | The reserve documents tidal salt marsh and maritime upland forest as local habitats. It gives regional vegetation and water-quality records. It does not identify the sampled cores or report a tracer incubation. |
| E4 | reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml; Earlier assessment of this habitat | context_only | Prior review of the measured experiment and its stated limits. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; Earlier assessment of this habitat | context_only | Existing finding heads retain their status. F17 gold-0bf8cdd127-transition-soil-tracer-graph-gap (resolved). |

## Limits And Additional Notes

- The three transition-zone cores are the sampling units. The potential rates are incubation measurements. The parent habitat reuses the same experiment.
- The scope covers this graph and the cited sources. Other current finding families retain their existing heads.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T113651Z-saltmarsh-reserve-assay-support
kind: record
repository: CultureBotAI/HabitatMech
title: Goodwin Islands site description and transition-soil tracer evidence
started_at: '2026-12-15T11:30:01.753332Z'
finished_at: '2026-12-15T11:36:51.869699Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator independently read the primary study and checked
    the maintained graph while preparing its correction.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/salt_marsh.yaml
    sha256: 2ff785fd1152b7116f99c6de6ff6d8c736b649d97e74b34c5e3dfb40cc194289
    role: context
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: a20f42336bad5c380867e2aa78e359eb081b9bf3dd5297f8f39adf233c24237d
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml
    sha256: fb744e89ee5970132926543fc4857ee4b6b4620bb427a1f26d9d233984033a3d
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
targets:
- target_id: habitatmech:GOLD.0bf8cdd127
  label: wetland-upland transition salt marsh soil
  path: data/habitats/terrestrial/salt_marsh.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal-graph overlay
summary: The reserve description corroborates the salt-marsh and maritime upland setting.
  Wilson and Megonigal identify the sampled transition zone, its soil cores and the
  isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay edge.
scope:
  description: Evidence-item support, experiment design and the measured endpoint
    in the existing graph.
  selection: Target selected by the integrated soil-material boundary audit, checked
    against the c384 baseline.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0bf8cdd127
checks:
- check_id: C1
  name: baseline-schema
  command: just validate data/habitats/terrestrial/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Native check completed on the named file.
- check_id: C2
  name: baseline-overlay
  command: just validate-causal curation/causal_graphs/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Native check completed on the named file.
- check_id: C3
  name: candidate
  command: just validate-causal .temp/mineral/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Native check completed on the named file.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/salt_marsh.yaml
  locator: saltmarsh_transition_wilson2025_nitrate_tracer_products
  accessed_at: '2026-12-15T11:31:26.012577Z'
  support: supports
  snapshot_sha256: 2ff785fd1152b7116f99c6de6ff6d8c736b649d97e74b34c5e3dfb40cc194289
  summary: The reserve website and the primary study both carry SUPPORT on the soil-to-assay
    edge. Its reserve-specific note limits the website to corroboration of the geographic
    setting.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2025.109904
  locator: Wilson and Megonigal, sections 2.1, 2.4 and 2.5, Results 3.2, Figures 3c
    and 6c, and Table 2, Goodwin Islands transition row
  summary: The authors describe a transect from upland forest to tidal salt marsh,
    three replicate cores from the transition zone and duplicate subsamples. Table
    2 reports potential dinitrogen production of 12 ± 2.3 and ammonium production
    of 4.8 ± 0.38 nmol nitrogen per gram wet soil per hour for that zone, means and
    standard errors.
  accessed_at: '2026-12-15T11:31:26.012577Z'
  support: supports
  snapshot_sha256: 35ff4ee9eba0068ea80c1962f42bec69467dd505e882152883ee858244b63dd6
- evidence_id: E3
  kind: authority
  reference: https://www.vims.edu/cbnerr/about/reserve_components/goodwin/
  locator: The Goodwin Islands, opening site description and Representative Coastal
    Habitats
  summary: The reserve documents tidal salt marsh and maritime upland forest as local
    habitats. It gives regional vegetation and water-quality records. It does not
    identify the sampled cores or report a tracer incubation.
  accessed_at: '2026-12-15T11:31:26.012577Z'
  support: partial
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml
  locator: Earlier assessment of this habitat
  accessed_at: '2026-12-15T11:31:26.012577Z'
  support: context_only
  snapshot_sha256: fb744e89ee5970132926543fc4857ee4b6b4620bb427a1f26d9d233984033a3d
  summary: Prior review of the measured experiment and its stated limits.
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: Earlier assessment of this habitat
  accessed_at: '2026-12-15T11:31:26.012577Z'
  support: context_only
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
  summary: Existing finding heads retain their status. F17 gold-0bf8cdd127-transition-soil-tracer-graph-gap
    (resolved).
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured endpoint and experimental source
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The authors describe a transect from upland forest to tidal salt marsh,
    three replicate cores from the transition zone and duplicate subsamples. Table
    2 reports potential dinitrogen production of 12 ± 2.3 and ammonium production
    of 4.8 ± 0.38 nmol nitrogen per gram wet soil per hour for that zone, means and
    standard errors.
- assessment_id: A2
  area: evidence
  topic: Reserve geography provides partial support for the assay attribution
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The reserve description corroborates the salt-marsh and maritime upland
    setting. Wilson and Megonigal identify the sampled transition zone, its soil cores
    and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay
    edge.
findings:
- finding_id: F1
  issue_key: saltmarsh-transition-reserve-citation-assay-support
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Reserve geography provides partial support for the assay attribution
  description: The reserve description corroborates the salt-marsh and maritime upland
    setting. Wilson and Megonigal identify the sampled transition zone, its soil cores
    and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay
    edge.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  field_paths:
  - causal_graphs.edges.evidence.supports
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal-graph overlay
actions:
- action_id: ACT1
  description: The reserve description corroborates the salt-marsh and maritime upland
    setting. Wilson and Megonigal identify the sampled transition zone, its soil cores
    and the isotope assay. Assign PARTIAL to the reserve citation on the soil-to-assay
    edge.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal-graph overlay
  acceptance_checks:
  - Apply the reviewed evidence qualification, preserving the identifiers and measured
    endpoints.
  - Run and inspect a forced native canary, then validate the overlay, generated record
    and appended history.
limitations:
- The three transition-zone cores are the sampling units. The potential rates are
  incubation measurements. The parent habitat reuses the same experiment.
- The scope covers this graph and the cited sources. Other current finding families
  retain their existing heads.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers
  relationship: Earlier source interpretation or exact finding lineage for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Earlier source interpretation or exact finding lineage for this owner.
```
