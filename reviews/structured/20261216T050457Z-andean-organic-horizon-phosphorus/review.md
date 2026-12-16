# Organic-horizon phosphorus after nutrient addition in the Ecuadorian Andes

- Review: 20261216T050457Z-andean-organic-horizon-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:00:15.992422Z
- Finished UTC: 2026-12-16T05:04:57.586056Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Homeier et al. found 125.6 kg P/ha in the complete forest O horizon under combined N and P addition, compared with 98.6 kg P/ha under the untreated control. This April 2009 field measurement came from four randomized blocks in Ecuador.

## Scope And Provenance

The San Francisco Reserve field study sampled Oi, Oe and Oa together to the mineral boundary. This review covers only combined N+P and untreated plots and their total organic-layer phosphorus stocks.

Selection: The paper explicitly identifies the full tropical forest soil organic horizon and a randomized treatment comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1683146938 | data/habitats/terrestrial/o_horizon_organic_layer.yaml | generated | tropical forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record schema | passed | True | habitatmech:GOLD.1683146938 | Native schema validation passed for the current record. |
| Projected overlay | passed | True | habitatmech:GOLD.1683146938 | The two-graph overlay passed native validation. |
| Projected strict validation | passed | True | habitatmech:GOLD.1683146938 | Strict validation returned zero errors. |
| Full native projection | passed | True | habitatmech:GOLD.1683146938 | The projected change affected one of 3,218 concepts, preserving every assigned path and the existing Hawaiian study. The source rows and three prior heads matched the cumulative checkout. |

## Scientific And Domain Assessments

### Sampled soil horizon

identity: supported. Targets: habitatmech:GOLD.1683146938.

The NUMEX material matches the defined tropical forest organic horizon. The native GOLD path reports this concept without an individual specimen or a study accession.

### April 2009 field stock and replication

evidence: supported. Targets: habitatmech:GOLD.1683146938.

Each treatment had one independent plot per block. Whole-horizon subsamples belong to a plot. Table S2 reports untransformed areal stocks and Figure 1b provides the test against the untreated plots.

### Separate Ecuadorian and Hawaiian studies

completeness: supported. Targets: habitatmech:GOLD.1683146938.

The Ecuadorian field study measures organic-horizon phosphorus stock under a combined addition. The Hawaiian graph retains its field treatment followed by nitrogen-transformation assays.

## Findings

### F1: The tropical forest O horizon lacks the Ecuador field phosphorus-stock comparison

minor / open / confirmed; issue key: numex-andean-organic-horizon-field-phosphorus.

The NUMEX field experiment sampled the complete organic horizon after combined N and P addition. Its measured April 2009 phosphorus stocks add a distinct site and response to the existing Hawaiian nitrogen study.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Ecuador NUMEX field treatment and organic-horizon phosphorus-stock comparison.

- Confirm the kg P/ha values against original Table S2 and the marked pairwise comparison in Figure 1b.
- Force the native seed canary, preserve the previous graph and history bytes, and validate the resulting overlay, record and session history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizon_organic_layer.yaml; GOLD source attestation and Lohse graph | supports | The native owner represents the designated organic horizon in a tropical forest soil. The existing study of a Hawaiian forest measured nitrogen transformations in laboratory incubations of field-treated soil. |
| E2 | reviews/structured/20261211T041557Z-tropical-o-horizon-applied-nitrogen/review.yaml; Applied review F1, F2 and F3 | supports | Three resolved findings concern the forest context parent, unrelated citations and the O-horizon definition. The Lohse study and current hierarchy already reflect the previous work. |
| E3 | https://doi.org/10.1371/journal.pone.0047128; Homeier et al. (2012), Experimental design and Organic layer nutrient pools, pp. 6–7 | supports | In the Andean tropical montane forest, the investigators allocated four field treatments within each of four blocks. In April 2009 they sampled all three organic subhorizons to the mineral boundary at five points per plot. |
| E4 | https://doi.org/10.1371/journal.pone.0047128; Fig. 1b, Results p. 2 and Statistical analyses p. 8 | supports | The combined treatment yielded a higher organic-layer phosphorus stock than the untreated comparison, P ≤ 0.05. The plot shows a log response ratio. The Fig. 1 caption reports the control mean of 98.6 kg P/ha with a standard error of 6.8. |
| E5 | https://doi.org/10.1371/journal.pone.0047128.s003; Original Table S2, organic layer P pool, April 2009 row | supports | Mean stocks in kg P/ha were 125.6 in combined N+P plots (range 110.1–142.1) and 98.6 in controls (78.8–109.5). The paper identifies Table S2 as the untransformed means and ranges. |

## Limits And Additional Notes

- The stock covers Oi, Oe and Oa together. It does not distinguish subhorizon contributions or the fate of the applied fertilizer.
- The combined-treatment comparison cannot separate the contribution of each nutrient. Figure 1 reports the transformed response and its standard error. Absolute ranges are in Table S2.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T050457Z-andean-organic-horizon-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Organic-horizon phosphorus after nutrient addition in the Ecuadorian Andes
started_at: '2026-12-16T05:00:15.992422Z'
finished_at: '2026-12-16T05:04:57.586056Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Original publisher article, Figure 1b and original supplemental
    Table S2 were read locally. A second curator independently checked the plot design,
    sampled horizons, absolute means and ranges, and statistical comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Homeier et al. found 125.6 kg P/ha in the complete forest O horizon under
  combined N and P addition, compared with 98.6 kg P/ha under the untreated control.
  This April 2009 field measurement came from four randomized blocks in Ecuador.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/o_horizon_organic_layer.yaml
    sha256: 93b6f75afd761d8696bc9c3edc0847a96b6b7a731827fbc0c2756e23fc863eb7
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
    sha256: 288daec75109884a4cba56a28499cdd446742f4a172bbbdc842c2ec1d95e8287
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T041557Z-tropical-o-horizon-applied-nitrogen/review.yaml
    sha256: 16266f9ef820bd5efa1d1f1c66cc8c171d6c7eec8a40b0eb3b7698d24467936c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1683146938
  label: tropical forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Causal graph overlay for tropical forest soil O horizon
scope:
  description: The San Francisco Reserve field study sampled Oi, Oe and Oa together
    to the mineral boundary. This review covers only combined N+P and untreated plots
    and their total organic-layer phosphorus stocks.
  selection: The paper explicitly identifies the full tropical forest soil organic
    horizon and a randomized treatment comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1683146938
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  locator: GOLD source attestation and Lohse graph
  accessed_at: '2026-12-16T05:04:57.586056Z'
  support: supports
  summary: The native owner represents the designated organic horizon in a tropical
    forest soil. The existing study of a Hawaiian forest measured nitrogen transformations
    in laboratory incubations of field-treated soil.
  snapshot_sha256: 288daec75109884a4cba56a28499cdd446742f4a172bbbdc842c2ec1d95e8287
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261211T041557Z-tropical-o-horizon-applied-nitrogen/review.yaml
  locator: Applied review F1, F2 and F3
  accessed_at: '2026-12-16T05:04:57.586056Z'
  support: supports
  summary: Three resolved findings concern the forest context parent, unrelated citations
    and the O-horizon definition. The Lohse study and current hierarchy already reflect
    the previous work.
  snapshot_sha256: 16266f9ef820bd5efa1d1f1c66cc8c171d6c7eec8a40b0eb3b7698d24467936c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128
  locator: Homeier et al. (2012), Experimental design and Organic layer nutrient pools,
    pp. 6–7
  accessed_at: '2026-12-16T05:04:57.586056Z'
  support: supports
  summary: In the Andean tropical montane forest, the investigators allocated four
    field treatments within each of four blocks. In April 2009 they sampled all three
    organic subhorizons to the mineral boundary at five points per plot.
  snapshot_sha256: 4de864732874eb1c2909e2909ba459564726fe4a701b91d8d28132365c862819
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128
  locator: Fig. 1b, Results p. 2 and Statistical analyses p. 8
  accessed_at: '2026-12-16T05:04:57.586056Z'
  support: supports
  summary: The combined treatment yielded a higher organic-layer phosphorus stock
    than the untreated comparison, P ≤ 0.05. The plot shows a log response ratio.
    The Fig. 1 caption reports the control mean of 98.6 kg P/ha with a standard error
    of 6.8.
  snapshot_sha256: 4de864732874eb1c2909e2909ba459564726fe4a701b91d8d28132365c862819
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128.s003
  locator: Original Table S2, organic layer P pool, April 2009 row
  accessed_at: '2026-12-16T05:04:57.586056Z'
  support: supports
  summary: Mean stocks in kg P/ha were 125.6 in combined N+P plots (range 110.1–142.1)
    and 98.6 in controls (78.8–109.5). The paper identifies Table S2 as the untransformed
    means and ranges.
  snapshot_sha256: c0b9363055e80df32648fa532f805ada8d5cae6bc9094b74d207debcd22a0e83
checks:
- check_id: C1
  name: Current record schema
  command: just validate data/habitats/terrestrial/o_horizon_organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: Native schema validation passed for the current record.
- check_id: C2
  name: Projected overlay
  command: just validate-causal .temp/numexo/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The two-graph overlay passed native validation.
- check_id: C3
  name: Projected strict validation
  command: just validate-strict .temp/numexo/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: Strict validation returned zero errors.
- check_id: C4
  name: Full native projection
  command: python .temp/numexo/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The projected change affected one of 3,218 concepts, preserving every assigned
    path and the existing Hawaiian study. The source rows and three prior heads matched
    the cumulative checkout.
assessments:
- assessment_id: A1
  area: identity
  topic: Sampled soil horizon
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The NUMEX material matches the defined tropical forest organic horizon.
    The native GOLD path reports this concept without an individual specimen or a
    study accession.
- assessment_id: A2
  area: evidence
  topic: April 2009 field stock and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Each treatment had one independent plot per block. Whole-horizon subsamples
    belong to a plot. Table S2 reports untransformed areal stocks and Figure 1b provides
    the test against the untreated plots.
- assessment_id: A3
  area: completeness
  topic: Separate Ecuadorian and Hawaiian studies
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: The Ecuadorian field study measures organic-horizon phosphorus stock under
    a combined addition. The Hawaiian graph retains its field treatment followed by
    nitrogen-transformation assays.
findings:
- finding_id: F1
  issue_key: numex-andean-organic-horizon-field-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest O horizon lacks the Ecuador field phosphorus-stock comparison
  description: The NUMEX field experiment sampled the complete organic horizon after
    combined N and P addition. Its measured April 2009 phosphorus stocks add a distinct
    site and response to the existing Hawaiian nitrogen study.
  target_ids:
  - habitatmech:GOLD.1683146938
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Causal graph overlay for tropical forest soil O horizon
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
actions:
- action_id: ACT1
  description: Append the Ecuador NUMEX field treatment and organic-horizon phosphorus-stock
    comparison.
  target_ids:
  - habitatmech:GOLD.1683146938
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Causal graph overlay for tropical forest soil O horizon
  acceptance_checks:
  - Confirm the kg P/ha values against original Table S2 and the marked pairwise comparison
    in Figure 1b.
  - Force the native seed canary, preserve the previous graph and history bytes, and
    validate the resulting overlay, record and session history.
limitations:
- The stock covers Oi, Oe and Oa together. It does not distinguish subhorizon contributions
  or the fate of the applied fertilizer.
- The combined-treatment comparison cannot separate the contribution of each nutrient.
  Figure 1 reports the transformed response and its standard error. Absolute ranges
  are in Table S2.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T041557Z-tropical-o-horizon-applied-nitrogen
  relationship: Prior applied review of this owner’s Hawaiian study and three resolved
    source or definition findings.
```
