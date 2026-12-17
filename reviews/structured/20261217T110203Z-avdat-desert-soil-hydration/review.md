# Simulated rain and bacterial community richness in Avdat desert soil

- Review: 20261217T110203Z-avdat-desert-soil-hydration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:59:53.022568Z
- Finished UTC: 2026-12-17T11:02:03.949021Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In crust-free Negev Desert soil held at 25 °C, a heavier simulated rain raised early soil water content and was followed by fewer detectable bacterial RNA sequence clusters than a lighter rain three weeks later.

## Scope And Provenance

Rainfall comparison within the two 25 °C treatments in a laboratory experiment on field-collected desert soil.

Selection: Two frozen GOLD desert-soil paths resolve to this habitat. Their separate organism attestations count 66 and 102. The Negev study documents an independent desert-soil example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2384cc67c8d358c235197e387094bbbed07483d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |

## Scientific And Domain Assessments

### Soil water content and bacterial community variation after a simulated rain

evidence: supported. Targets: habitatmech:GOLD.e2cd238930.

Šťovíček and colleagues sampled barren patches of one plot at Avdat in the Negev Desert. They removed the surface crust and pooled eight randomly collected subsamples of bulk soil from the upper 5 cm. The matched conditions compared single simulated rain events equivalent to 10 or 50 mm at a constant 25 °C. Each condition had three columns of homogenized soil. Day zero used the soil stock before column packing. Samples from the columns were collected from 0.5 to 21 days after wetting. At 0.5 days, Figure 2B shows approximately 15% gravimetric water content after 50 mm and 5% after 10 mm at 25 °C. The figure reports SEM over 12 observations per point from the replicated columns. At day 21, Figure 4 shows mean bacterial RNA sequence-cluster richness of about 680 after 50 mm and just above 800 after 10 mm at 25 °C. The corresponding Pielou evenness indices were about 0.55 and 0.58. Each plotted mean has three observations and SEM. The day-specific comparison is descriptive.

## Findings

### F1: A heavier simulated rain changed soil hydration and was followed by lower bacterial community richness in Avdat columns

minor / open / confirmed; issue key: avdat-desert-soil-hydration.

Šťovíček and colleagues sampled barren patches of one plot at Avdat in the Negev Desert. They removed the surface crust and pooled eight randomly collected subsamples of bulk soil from the upper 5 cm. The matched conditions compared single simulated rain events equivalent to 10 or 50 mm at a constant 25 °C. Each condition had three columns of homogenized soil. Day zero used the soil stock before column packing. Samples from the columns were collected from 0.5 to 21 days after wetting. At 0.5 days, Figure 2B shows approximately 15% gravimetric water content after 50 mm and 5% after 10 mm at 25 °C. The figure reports SEM over 12 observations per point from the replicated columns. At day 21, Figure 4 shows mean bacterial RNA sequence-cluster richness of about 680 after 50 mm and just above 800 after 10 mm at 25 °C. The corresponding Pielou evenness indices were about 0.55 and 0.58. Each plotted mean has three observations and SEM. The day-specific comparison is descriptive.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured hydration and community responses after light and heavy rain in collected Avdat soil.

- Verify the two 25 °C treatments, figure-based means and the hierarchy of the observations.
- Preserve all three prior studies and both GOLD source paths.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__f8795d72.yaml; Native identity and source attestation | supports | Two frozen GOLD desert-soil paths resolve to this habitat. Their separate organism attestations count 66 and 102. The Negev study documents an independent desert-soil example. |
| E2 | https://doi.org/10.3389/fmicb.2017.01078; Soil collection and experimental design, Table 1 and sampling schedule | supports | Šťovíček and colleagues sampled barren patches of one plot at Avdat in the Negev Desert. They removed the surface crust and pooled eight randomly collected subsamples of bulk soil from the upper 5 cm. The matched conditions compared single simulated rain events equivalent to 10 or 50 mm at a constant 25 °C. Each condition had three columns of homogenized soil. Day zero used the soil stock before column packing. Samples from the columns were collected from 0.5 to 21 days after wetting. |
| E3 | https://doi.org/10.3389/fmicb.2017.01078; Figure 2B, first two bars 0.5 days after wetting | supports | At 0.5 days, Figure 2B shows approximately 15% gravimetric water content after 50 mm and 5% after 10 mm at 25 °C. The figure reports SEM over 12 observations per point from the replicated columns. |
| E4 | https://doi.org/10.3389/fmicb.2017.01078; Figure 4, first two columns at day 21 | supports | At day 21, Figure 4 shows mean bacterial RNA sequence-cluster richness of about 680 after 50 mm and just above 800 after 10 mm at 25 °C. The corresponding Pielou evenness indices were about 0.55 and 0.58. Each plotted mean has three observations and SEM. The day-specific comparison is descriptive. |
| E5 | https://doi.org/10.3389/fmicb.2017.01078; Tables 2–3 and Results, scope of water-content regression and condition-specific observations | supports | The mixed model across samples gave a negative water-content association with richness (P = 0.0009). Table 2 gives P = 0.159 for evenness versus water content. These tests have a wider scope than the day-21 observations. Figure 4 prints unevenly spaced numerical labels above 800 on the richness axis. |

## Limits And Additional Notes

- The mesocosms contained a composite from one desert plot. Sampling times are repeated observations from columns. Table 1 contains four combinations, including heavier rain at two other temperatures. A full crossing of temperature and rainfall and a continuously dry comparator were absent.
- Community richness counts 90%-similarity clusters of bacterial ribosomal RNA sequences after standardizing sequencing depth. The assay does not resolve a species count or distinguish changes in cell numbers from changes in expression.
- The mixed model across samples gave a negative water-content association with richness (P = 0.0009). Table 2 gives P = 0.159 for evenness versus water content. These tests have a wider scope than the day-21 observations. Figure 4 prints unevenly spaced numerical labels above 800 on the richness axis.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T110203Z-avdat-desert-soil-hydration
kind: record
repository: CultureBotAI/HabitatMech
title: Simulated rain and bacterial community richness in Avdat desert soil
started_at: '2026-12-17T10:59:53.022568Z'
finished_at: '2026-12-17T11:02:03.949021Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field provenance, laboratory design and published
    plots. A second reader checked the figure values, axis irregularity, replication
    and scope of the pooled model.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In crust-free Negev Desert soil held at 25 °C, a heavier simulated rain raised
  early soil water content and was followed by fewer detectable bacterial RNA sequence
  clusters than a lighter rain three weeks later.
source:
  git_revision: 2384cc67c8d358c235197e387094bbbed07483d4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: c5a641a93b3f494f8d47ddd532451c4a0f82ce3027b5b323e763cb48fc26d869
    role: target
  - path: reviews/structured/20261216T174737Z-fort-irwin-desert-soil-wind/review.yaml
    sha256: 2896828f6e62809c0bbb5096c86cdfb955746611fa0b0ec64508a07bdcbbe1db
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  label: desert soil
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
scope:
  description: Rainfall comparison within the two 25 °C treatments in a laboratory
    experiment on field-collected desert soil.
  selection: Two frozen GOLD desert-soil paths resolve to this habitat. Their separate
    organism attestations count 66 and 102. The Negev study documents an independent
    desert-soil example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__f8795d72.yaml
  locator: Native identity and source attestation
  summary: Two frozen GOLD desert-soil paths resolve to this habitat. Their separate
    organism attestations count 66 and 102. The Negev study documents an independent
    desert-soil example.
  snapshot_sha256: c5a641a93b3f494f8d47ddd532451c4a0f82ce3027b5b323e763cb48fc26d869
  accessed_at: '2026-12-17T11:02:03.949021Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.01078
  locator: Soil collection and experimental design, Table 1 and sampling schedule
  summary: Šťovíček and colleagues sampled barren patches of one plot at Avdat in
    the Negev Desert. They removed the surface crust and pooled eight randomly collected
    subsamples of bulk soil from the upper 5 cm. The matched conditions compared single
    simulated rain events equivalent to 10 or 50 mm at a constant 25 °C. Each condition
    had three columns of homogenized soil. Day zero used the soil stock before column
    packing. Samples from the columns were collected from 0.5 to 21 days after wetting.
  snapshot_sha256: 5be06f1c551b5591ed678fbbb3087258a522b2bb420dc21a59a53fc9f2a40fde
  accessed_at: '2026-12-17T11:02:03.949021Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.01078
  locator: Figure 2B, first two bars 0.5 days after wetting
  summary: At 0.5 days, Figure 2B shows approximately 15% gravimetric water content
    after 50 mm and 5% after 10 mm at 25 °C. The figure reports SEM over 12 observations
    per point from the replicated columns.
  snapshot_sha256: a88be6f64469f9abdf596f66a8a532e26f7255147a176e6324941f4d1cd695b1
  accessed_at: '2026-12-17T11:02:03.949021Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.01078
  locator: Figure 4, first two columns at day 21
  summary: At day 21, Figure 4 shows mean bacterial RNA sequence-cluster richness
    of about 680 after 50 mm and just above 800 after 10 mm at 25 °C. The corresponding
    Pielou evenness indices were about 0.55 and 0.58. Each plotted mean has three
    observations and SEM. The day-specific comparison is descriptive.
  snapshot_sha256: 13575c9bc49f5d45719b573d56afed123cb8a9d298dd4077e85ebbc3585479ea
  accessed_at: '2026-12-17T11:02:03.949021Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.01078
  locator: Tables 2–3 and Results, scope of water-content regression and condition-specific
    observations
  summary: The mixed model across samples gave a negative water-content association
    with richness (P = 0.0009). Table 2 gives P = 0.159 for evenness versus water
    content. These tests have a wider scope than the day-21 observations. Figure 4
    prints unevenly spaced numerical labels above 800 on the richness axis.
  snapshot_sha256: 5be06f1c551b5591ed678fbbb3087258a522b2bb420dc21a59a53fc9f2a40fde
  accessed_at: '2026-12-17T11:02:03.949021Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert__f8795d72.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/avdat-desert-soil-hydration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/avdat-desert-soil-hydration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/avdat-desert-soil-hydration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil water content and bacterial community variation after a simulated rain
  outcome: supported
  summary: Šťovíček and colleagues sampled barren patches of one plot at Avdat in
    the Negev Desert. They removed the surface crust and pooled eight randomly collected
    subsamples of bulk soil from the upper 5 cm. The matched conditions compared single
    simulated rain events equivalent to 10 or 50 mm at a constant 25 °C. Each condition
    had three columns of homogenized soil. Day zero used the soil stock before column
    packing. Samples from the columns were collected from 0.5 to 21 days after wetting.
    At 0.5 days, Figure 2B shows approximately 15% gravimetric water content after
    50 mm and 5% after 10 mm at 25 °C. The figure reports SEM over 12 observations
    per point from the replicated columns. At day 21, Figure 4 shows mean bacterial
    RNA sequence-cluster richness of about 680 after 50 mm and just above 800 after
    10 mm at 25 °C. The corresponding Pielou evenness indices were about 0.55 and
    0.58. Each plotted mean has three observations and SEM. The day-specific comparison
    is descriptive.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: avdat-desert-soil-hydration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A heavier simulated rain changed soil hydration and was followed by lower
    bacterial community richness in Avdat columns
  description: Šťovíček and colleagues sampled barren patches of one plot at Avdat
    in the Negev Desert. They removed the surface crust and pooled eight randomly
    collected subsamples of bulk soil from the upper 5 cm. The matched conditions
    compared single simulated rain events equivalent to 10 or 50 mm at a constant
    25 °C. Each condition had three columns of homogenized soil. Day zero used the
    soil stock before column packing. Samples from the columns were collected from
    0.5 to 21 days after wetting. At 0.5 days, Figure 2B shows approximately 15% gravimetric
    water content after 50 mm and 5% after 10 mm at 25 °C. The figure reports SEM
    over 12 observations per point from the replicated columns. At day 21, Figure
    4 shows mean bacterial RNA sequence-cluster richness of about 680 after 50 mm
    and just above 800 after 10 mm at 25 °C. The corresponding Pielou evenness indices
    were about 0.55 and 0.58. Each plotted mean has three observations and SEM. The
    day-specific comparison is descriptive.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured hydration and community responses after light and
    heavy rain in collected Avdat soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the two 25 °C treatments, figure-based means and the hierarchy of the observations.
  - Preserve all three prior studies and both GOLD source paths.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
limitations:
- The mesocosms contained a composite from one desert plot. Sampling times are repeated
  observations from columns. Table 1 contains four combinations, including heavier
  rain at two other temperatures. A full crossing of temperature and rainfall and
  a continuously dry comparator were absent.
- Community richness counts 90%-similarity clusters of bacterial ribosomal RNA sequences
  after standardizing sequencing depth. The assay does not resolve a species count
  or distinguish changes in cell numbers from changes in expression.
- The mixed model across samples gave a negative water-content association with richness
  (P = 0.0009). Table 2 gives P = 0.159 for evenness versus water content. These tests
  have a wider scope than the day-21 observations. Figure 4 prints unevenly spaced
  numerical labels above 800 on the richness axis.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T174737Z-fort-irwin-desert-soil-wind
  relationship: follows_up
```
