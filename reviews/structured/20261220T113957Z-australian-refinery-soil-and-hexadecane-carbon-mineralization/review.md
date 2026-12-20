# Hexadecane carbon mineralization in weathered oil-contaminated refinery soil

- Review: 20261220T113957Z-australian-refinery-soil-and-hexadecane-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T11:38:52.701630Z
- Finished UTC: 2026-12-20T11:39:57.123449Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nutrient-amended soil released 8.5% of the added hexadecane radiolabel as carbon dioxide by day 98. Parallel killed soil gave a signal near zero. The result establishes community mineralization of the added substrate in the assay.

## Scope And Provenance

Adetutu and colleagues tested weathered petroleum-contaminated soil from a stockpile at an Australian former refinery. In laboratory subsamples they measured recovery of an added hexadecane carbon tracer as carbon dioxide over 98 days.

Selection: The investigators obtained one bulk sample from the upper 20 cm of a weathered petroleum-contaminated soil stockpile at a former refinery in Australia. Table 1 identifies the soil as sandy loam with 70% sand, 14% silt and 16% clay. Each laboratory condition had three flasks drawn from that sample.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 942cba0a6a65af73fcb5ef249677a8bc8e4d69c8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002875 | data/habitats/terrestrial/oil_contaminated_soil.yaml | generated | oil contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002875 | The native validation passed. |
| overlay | passed | True | ENVO:00002875 | The native validation passed. |
| strict | passed | True | ENVO:00002875 | The native validation passed. |

## Scientific And Domain Assessments

### What fraction of added hexadecane radiocarbon was recovered as carbon dioxide in subsamples of the stockpiled soil?

evidence: supported. Targets: ENVO:00002875.

Nutrient-amended soil released 8.5% of the added hexadecane radiolabel as carbon dioxide by day 98. Parallel killed soil gave a signal near zero. The result establishes community mineralization of the added substrate in the assay.

## Findings

### F1: The six existing oil-soil graphs omit the Australian refinery tracer comparison.

minor / open / confirmed; issue key: australian-refinery-soil-and-hexadecane-carbon-mineralization.

Recovery of added hexadecane carbon in carbon dioxide with a killed comparator supplies direct evidence of community-level transformation in samples from this refinery.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured laboratory tracer outcome, the killed comparator, and the separately reported amendment arms.

- Preserve the six previously reviewed graphs and the native habitat source assertions.
- Match the 98-day tracer values and killed comparison to the published Figure 1.
- Retain the isotope denominator, experimental replication and inference limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Habitat definition, source assertions and six previously curated studies | supports | Adetutu and colleagues tested weathered petroleum-contaminated soil from a stockpile at an Australian former refinery. In laboratory subsamples they measured recovery of an added hexadecane carbon tracer as carbon dioxide over 98 days. |
| E2 | https://doi.org/10.1016/j.scitotenv.2011.11.044; Printed p. 586, sections 2.1 and 2.3 and Table 1, soil collection, texture and independent flask units | supports | The investigators obtained one bulk sample from the upper 20 cm of a weathered petroleum-contaminated soil stockpile at a former refinery in Australia. Table 1 identifies the soil as sandy loam with 70% sand, 14% silt and 16% clay. Each laboratory condition had three flasks drawn from that sample. |
| E3 | https://doi.org/10.1016/j.scitotenv.2011.11.044; Printed p. 587, Figure 1 filled circles and open squares, day 98, and Results section 3.1 | supports | By day 98 the nutrient-only soil had released 8.5 ± 3.7% of the added ¹⁴C-hexadecane label as cumulative ¹⁴CO₂. The killed-soil series stayed near zero. The comparison supports community mineralization of the supplied carbon in laboratory subsamples from one stockpile. Figure 1 and its caption leave the uncertainty convention unspecified. |
| E4 | https://doi.org/10.1016/j.scitotenv.2011.11.044; Abstract and Figure 1 open circles at day 98, compared with section 3.1 | supports | Cumulative ¹⁴CO₂ in the live unamended soil was approximately 1.2% of added hexadecane radiocarbon at day 98. The abstract reports the endpoint as less than 1.2%. The three flasks represent the same bulk soil sample. |
| E5 | https://doi.org/10.1016/j.scitotenv.2011.11.044; Printed p. 587, Figure 1 filled squares and filled circles, and section 3.1 terminal percentages | supports | In the arm receiving nutrients and a surfactant, cumulative ¹⁴CO₂ reached 28.9 ± 2.4% of added hexadecane radiocarbon by day 98. The nutrient-only arm gave 8.5 ± 3.7%. The reported percentages refer to the added labelled compound. The assay did not quantify mineralization of all petroleum carbon already present in the stockpile. |

## Limits And Additional Notes

- One field stockpile bulk sample supplied the assays. The laboratory replicates do not estimate variation across independent sites.
- Figure 1 and its caption leave the uncertainty convention and numerical killed-control limit unspecified.
- Tracer-carbon mineralization establishes a laboratory community process. Taxon-specific contributions, field rates and mineralization of the pre-existing oil were unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T113957Z-australian-refinery-soil-and-hexadecane-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Hexadecane carbon mineralization in weathered oil-contaminated refinery soil
started_at: '2026-12-20T11:38:52.701630Z'
finished_at: '2026-12-20T11:39:57.123449Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors' publication, sections 2.1, 2.3 and 3.1, and
    inspected the publisher's original Figure 1 against independent quantitative readings.
    Checked habitat identity and compared all six previous graphs at the reviewed
    Sarnia input.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nutrient-amended soil released 8.5% of the added hexadecane radiolabel as
  carbon dioxide by day 98. Parallel killed soil gave a signal near zero. The result
  establishes community mineralization of the added substrate in the assay.
source:
  git_revision: 942cba0a6a65af73fcb5ef249677a8bc8e4d69c8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: 630acc540f600384e744e7c2fcbf15199d1acad7a44bcc5a30a93fc37e07418e
    role: target
  - path: reviews/structured/20261220T074201Z-sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids/review.yaml
    sha256: a459c6e27905080adf18b1d23448b820756d67c2bb42d76377d32605c6b893ea
    role: context
targets:
- target_id: ENVO:00002875
  label: oil contaminated soil
  path: data/habitats/terrestrial/oil_contaminated_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
scope:
  description: Adetutu and colleagues tested weathered petroleum-contaminated soil
    from a stockpile at an Australian former refinery. In laboratory subsamples they
    measured recovery of an added hexadecane carbon tracer as carbon dioxide over
    98 days.
  selection: The investigators obtained one bulk sample from the upper 20 cm of a
    weathered petroleum-contaminated soil stockpile at a former refinery in Australia.
    Table 1 identifies the soil as sandy loam with 70% sand, 14% silt and 16% clay.
    Each laboratory condition had three flasks drawn from that sample.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Habitat definition, source assertions and six previously curated studies
  summary: Adetutu and colleagues tested weathered petroleum-contaminated soil from
    a stockpile at an Australian former refinery. In laboratory subsamples they measured
    recovery of an added hexadecane carbon tracer as carbon dioxide over 98 days.
  snapshot_sha256: 630acc540f600384e744e7c2fcbf15199d1acad7a44bcc5a30a93fc37e07418e
  accessed_at: '2026-12-20T11:39:57.123449Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2011.11.044
  locator: Printed p. 586, sections 2.1 and 2.3 and Table 1, soil collection, texture
    and independent flask units
  summary: The investigators obtained one bulk sample from the upper 20 cm of a weathered
    petroleum-contaminated soil stockpile at a former refinery in Australia. Table
    1 identifies the soil as sandy loam with 70% sand, 14% silt and 16% clay. Each
    laboratory condition had three flasks drawn from that sample.
  snapshot_sha256: 576d41d554f389e92b064c8a87811f9949e58ec006980e373808ecdc1898f644
  accessed_at: '2026-12-20T11:39:57.123449Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2011.11.044
  locator: Printed p. 587, Figure 1 filled circles and open squares, day 98, and Results
    section 3.1
  summary: By day 98 the nutrient-only soil had released 8.5 ± 3.7% of the added ¹⁴C-hexadecane
    label as cumulative ¹⁴CO₂. The killed-soil series stayed near zero. The comparison
    supports community mineralization of the supplied carbon in laboratory subsamples
    from one stockpile. Figure 1 and its caption leave the uncertainty convention
    unspecified.
  snapshot_sha256: 174055985e384499cea30f2b0b685792ce9e5c498289b91f626189fe7eb3628d
  accessed_at: '2026-12-20T11:39:57.123449Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2011.11.044
  locator: Abstract and Figure 1 open circles at day 98, compared with section 3.1
  summary: Cumulative ¹⁴CO₂ in the live unamended soil was approximately 1.2% of added
    hexadecane radiocarbon at day 98. The abstract reports the endpoint as less than
    1.2%. The three flasks represent the same bulk soil sample.
  snapshot_sha256: 1dcd539440ccf4b5117bda103c36b01480189d3af50481f7b80ed77d390589fa
  accessed_at: '2026-12-20T11:39:57.123449Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2011.11.044
  locator: Printed p. 587, Figure 1 filled squares and filled circles, and section
    3.1 terminal percentages
  summary: In the arm receiving nutrients and a surfactant, cumulative ¹⁴CO₂ reached
    28.9 ± 2.4% of added hexadecane radiocarbon by day 98. The nutrient-only arm gave
    8.5 ± 3.7%. The reported percentages refer to the added labelled compound. The
    assay did not quantify mineralization of all petroleum carbon already present
    in the stockpile.
  snapshot_sha256: 174055985e384499cea30f2b0b685792ce9e5c498289b91f626189fe7eb3628d
  accessed_at: '2026-12-20T11:39:57.123449Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/australian-refinery-soil-and-hexadecane-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/australian-refinery-soil-and-hexadecane-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/australian-refinery-soil-and-hexadecane-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: What fraction of added hexadecane radiocarbon was recovered as carbon dioxide
    in subsamples of the stockpiled soil?
  outcome: supported
  summary: Nutrient-amended soil released 8.5% of the added hexadecane radiolabel
    as carbon dioxide by day 98. Parallel killed soil gave a signal near zero. The
    result establishes community mineralization of the added substrate in the assay.
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: australian-refinery-soil-and-hexadecane-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The six existing oil-soil graphs omit the Australian refinery tracer comparison.
  description: Recovery of added hexadecane carbon in carbon dioxide with a killed
    comparator supplies direct evidence of community-level transformation in samples
    from this refinery.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured laboratory tracer outcome, the killed comparator,
    and the separately reported amendment arms.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the six previously reviewed graphs and the native habitat source assertions.
  - Match the 98-day tracer values and killed comparison to the published Figure 1.
  - Retain the isotope denominator, experimental replication and inference limits.
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- One field stockpile bulk sample supplied the assays. The laboratory replicates do
  not estimate variation across independent sites.
- Figure 1 and its caption leave the uncertainty convention and numerical killed-control
  limit unspecified.
- Tracer-carbon mineralization establishes a laboratory community process. Taxon-specific
  contributions, field rates and mineralization of the pre-existing oil were unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261220T074201Z-sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids
  relationship: follows_up
```
