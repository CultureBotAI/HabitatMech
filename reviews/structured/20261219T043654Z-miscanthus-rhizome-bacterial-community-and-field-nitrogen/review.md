# Bacterial communities in rhizomes of field-grown Miscanthus

- Review: 20261219T043654Z-miscanthus-rhizome-bacterial-community-and-field-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:35:23.557922Z
- Finished UTC: 2026-12-19T04:36:54.275929Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rhizome bacterial composition differed from lateral roots. The reported Shannon index was 3.5 for rhizomes, 4.4 for roots and 5.7 for soil fractions. Ribosomal marker proportions in rhizomes also differed between the long-term field treatments.

## Scope And Provenance

Rhizomes and comparison samples from a 14-year Miscanthus × giganteus field experiment in southern Germany.

Selection: The GOLD path describes plant rhizomes. The field investigators sampled the subterranean Miscanthus stem separately from lateral roots, rhizosphere soil and bulk soil. This is an independent example of the organ.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b7d3472ba9a74b2c1420c92a7754b232a12a9623.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001181 | data/habitats/host_associated/rhizome.yaml | generated | rhizome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0001181 | The native validation passed. |
| overlay | passed | True | BTO:0001181 | The native validation passed. |
| strict | passed | True | BTO:0001181 | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial communities in rhizomes of field-grown Miscanthus

evidence: supported. Targets: BTO:0001181.

Rhizomes were collected separately from lateral roots and two soil fractions in July 2015. Four biological field replicates per treatment were pooled pairwise by block to give two final samples per treatment. The authors used bacterial marker sequences from separately prepared rhizomes to compare their assemblages with those in roots and soil. The rhizome material came from 14-year field plots. The bacterial composition of rhizomes and lateral roots differed in the organ comparison (PERMANOVA R² = 0.4059, P = 0.021). This statistic concerns organs. The separate test of fertilizer across endophytic samples had P = 0.065. The authors reported Shannon diversity of 3.5 for rhizomes and 4.4 for roots, compared with 5.7 for the soil fractions. Figure 4a specifies the phylum-level summary. The Shannon index describes diversity of the marker profiles. The rhizome libraries averaged 7.0% Bradyrhizobiaceae in the unfertilized plots and 0.5% in the fertilized plots. The table marks the enrichment significant under its family-level t test (P &lt; 0.05). Relative abundance does not measure nitrogen-fixing activity. The two field regimes were no nitrogen fertilizer and 80 kg N per hectare per year. Both supplied separately collected rhizomes. The site, season and small number of final pooled samples bound this comparison.

## Findings

### F1: The rhizome record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: miscanthus-rhizome-bacterial-community-and-field-nitrogen.

Rhizomes were collected separately from lateral roots and two soil fractions in July 2015. Four biological field replicates per treatment were pooled pairwise by block to give two final samples per treatment. The authors used bacterial marker sequences from separately prepared rhizomes to compare their assemblages with those in roots and soil. The rhizome material came from 14-year field plots. The bacterial composition of rhizomes and lateral roots differed in the organ comparison (PERMANOVA R² = 0.4059, P = 0.021). This statistic concerns organs. The separate test of fertilizer across endophytic samples had P = 0.065. The authors reported Shannon diversity of 3.5 for rhizomes and 4.4 for roots, compared with 5.7 for the soil fractions. Figure 4a specifies the phylum-level summary. The Shannon index describes diversity of the marker profiles. The rhizome libraries averaged 7.0% Bradyrhizobiaceae in the unfertilized plots and 0.5% in the fertilized plots. The table marks the enrichment significant under its family-level t test (P &lt; 0.05). Relative abundance does not measure nitrogen-fixing activity. The two field regimes were no nitrogen fertilizer and 80 kg N per hectare per year. Both supplied separately collected rhizomes. The site, season and small number of final pooled samples bound this comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Liu and Ludewig and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizome.yaml; Native identity and source attestation | supports | The GOLD path describes plant rhizomes. The field investigators sampled the subterranean Miscanthus stem separately from lateral roots, rhizosphere soil and bulk soil. This is an independent example of the organ. |
| E2 | https://doi.org/10.1111/gcbb.12634; Methods §§2.1–2.2 and Figure 1a, field blocks, collection and sample pooling. | supports | Rhizomes were collected separately from lateral roots and two soil fractions in July 2015. Four biological field replicates per treatment were pooled pairwise by block to give two final samples per treatment. |
| E3 | https://doi.org/10.1111/gcbb.12634; Results §3.1, Methods §2.2 and Figure 1b. | supports | The authors used bacterial marker sequences from separately prepared rhizomes to compare their assemblages with those in roots and soil. The rhizome material came from 14-year field plots. |
| E4 | https://doi.org/10.1111/gcbb.12634; Results §3.1 and Figure 1b, Bray–Curtis analysis of plant organ types. | supports | The bacterial composition of rhizomes and lateral roots differed in the organ comparison (PERMANOVA R² = 0.4059, P = 0.021). This statistic concerns organs. The separate test of fertilizer across endophytic samples had P = 0.065. |
| E5 | https://doi.org/10.1111/gcbb.12634; Results §3.3 and Figure 4a, Shannon indices across compartments. | supports | The authors reported Shannon diversity of 3.5 for rhizomes and 4.4 for roots, compared with 5.7 for the soil fractions. Figure 4a specifies the phylum-level summary. The Shannon index describes diversity of the marker profiles. |
| E6 | https://doi.org/10.1111/gcbb.12634; Results §3.4 and Table 1, rhizome columns, Bradyrhizobiaceae row. | supports | The rhizome libraries averaged 7.0% Bradyrhizobiaceae in the unfertilized plots and 0.5% in the fertilized plots. The table marks the enrichment significant under its family-level t test (P &lt; 0.05). Relative abundance does not measure nitrogen-fixing activity. |
| E7 | https://doi.org/10.1111/gcbb.12634; Methods §2.1 and Figure 2 caption, long-term field contrast. | supports | The two field regimes were no nitrogen fertilizer and 80 kg N per hectare per year. Both supplied separately collected rhizomes. The site, season and small number of final pooled samples bound this comparison. |

## Limits And Additional Notes

- Four field blocks per treatment contributed to two pooled sequencing samples. The results describe material in this trial.
- Amplicon proportions describe relative representation. Neither nitrogen fixation nor another nitrogen transformation was measured in the rhizomes.
- The organ comparison combines the treatment groups. The reported endosphere-wide test for the fertilizer effect had P = 0.065.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T043654Z-miscanthus-rhizome-bacterial-community-and-field-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial communities in rhizomes of field-grown Miscanthus
started_at: '2026-12-19T04:35:23.557922Z'
finished_at: '2026-12-19T04:36:54.275929Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Checked the two
    pooled samples per treatment, the organ PERMANOVA, the diversity comparisons and
    the rhizome columns of Table 1 against the publisher PDF.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rhizome bacterial composition differed from lateral roots. The reported Shannon
  index was 3.5 for rhizomes, 4.4 for roots and 5.7 for soil fractions. Ribosomal
  marker proportions in rhizomes also differed between the long-term field treatments.
source:
  git_revision: b7d3472ba9a74b2c1420c92a7754b232a12a9623
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizome.yaml
    sha256: 2036b991d3fd5fa2346102a8a3d2bcf3ae5f8c4ea294c4e44e53d99565c168c5
    role: target
  - path: reviews/structured/20261217T081835Z-turner-couch-grass-rhizome-burial/review.yaml
    sha256: 6c7e07a27765bc0a1cc31a96070bbafe5a6f77ce0af5cb813520ac9936eec89b
    role: context
targets:
- target_id: BTO:0001181
  label: rhizome
  path: data/habitats/host_associated/rhizome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizome.yaml
    role: Authoritative study graph
scope:
  description: Rhizomes and comparison samples from a 14-year Miscanthus × giganteus
    field experiment in southern Germany.
  selection: The GOLD path describes plant rhizomes. The field investigators sampled
    the subterranean Miscanthus stem separately from lateral roots, rhizosphere soil
    and bulk soil. This is an independent example of the organ.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0001181
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizome.yaml
  locator: Native identity and source attestation
  summary: The GOLD path describes plant rhizomes. The field investigators sampled
    the subterranean Miscanthus stem separately from lateral roots, rhizosphere soil
    and bulk soil. This is an independent example of the organ.
  snapshot_sha256: 2036b991d3fd5fa2346102a8a3d2bcf3ae5f8c4ea294c4e44e53d99565c168c5
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcbb.12634
  locator: Methods §§2.1–2.2 and Figure 1a, field blocks, collection and sample pooling.
  summary: Rhizomes were collected separately from lateral roots and two soil fractions
    in July 2015. Four biological field replicates per treatment were pooled pairwise
    by block to give two final samples per treatment.
  snapshot_sha256: 3b303c216c2ff3e3ec44f9908300cf594216087799e1e230a162e5c98665d1d9
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcbb.12634
  locator: Results §3.1, Methods §2.2 and Figure 1b.
  summary: The authors used bacterial marker sequences from separately prepared rhizomes
    to compare their assemblages with those in roots and soil. The rhizome material
    came from 14-year field plots.
  snapshot_sha256: 3b303c216c2ff3e3ec44f9908300cf594216087799e1e230a162e5c98665d1d9
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcbb.12634
  locator: Results §3.1 and Figure 1b, Bray–Curtis analysis of plant organ types.
  summary: The bacterial composition of rhizomes and lateral roots differed in the
    organ comparison (PERMANOVA R² = 0.4059, P = 0.021). This statistic concerns organs.
    The separate test of fertilizer across endophytic samples had P = 0.065.
  snapshot_sha256: 3b303c216c2ff3e3ec44f9908300cf594216087799e1e230a162e5c98665d1d9
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/gcbb.12634
  locator: Results §3.3 and Figure 4a, Shannon indices across compartments.
  summary: The authors reported Shannon diversity of 3.5 for rhizomes and 4.4 for
    roots, compared with 5.7 for the soil fractions. Figure 4a specifies the phylum-level
    summary. The Shannon index describes diversity of the marker profiles.
  snapshot_sha256: 3b303c216c2ff3e3ec44f9908300cf594216087799e1e230a162e5c98665d1d9
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/gcbb.12634
  locator: Results §3.4 and Table 1, rhizome columns, Bradyrhizobiaceae row.
  summary: The rhizome libraries averaged 7.0% Bradyrhizobiaceae in the unfertilized
    plots and 0.5% in the fertilized plots. The table marks the enrichment significant
    under its family-level t test (P < 0.05). Relative abundance does not measure
    nitrogen-fixing activity.
  snapshot_sha256: 3b303c216c2ff3e3ec44f9908300cf594216087799e1e230a162e5c98665d1d9
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/gcbb.12634
  locator: Methods §2.1 and Figure 2 caption, long-term field contrast.
  summary: The two field regimes were no nitrogen fertilizer and 80 kg N per hectare
    per year. Both supplied separately collected rhizomes. The site, season and small
    number of final pooled samples bound this comparison.
  snapshot_sha256: 3b303c216c2ff3e3ec44f9908300cf594216087799e1e230a162e5c98665d1d9
  accessed_at: '2026-12-19T04:36:54.275929Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001181
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/miscanthus-rhizome-bacterial-community-and-field-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001181
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/miscanthus-rhizome-bacterial-community-and-field-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edgewater-crab-carapace/.temp/miscanthus-rhizome-bacterial-community-and-field-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001181
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial communities in rhizomes of field-grown Miscanthus
  outcome: supported
  summary: Rhizomes were collected separately from lateral roots and two soil fractions
    in July 2015. Four biological field replicates per treatment were pooled pairwise
    by block to give two final samples per treatment. The authors used bacterial marker
    sequences from separately prepared rhizomes to compare their assemblages with
    those in roots and soil. The rhizome material came from 14-year field plots. The
    bacterial composition of rhizomes and lateral roots differed in the organ comparison
    (PERMANOVA R² = 0.4059, P = 0.021). This statistic concerns organs. The separate
    test of fertilizer across endophytic samples had P = 0.065. The authors reported
    Shannon diversity of 3.5 for rhizomes and 4.4 for roots, compared with 5.7 for
    the soil fractions. Figure 4a specifies the phylum-level summary. The Shannon
    index describes diversity of the marker profiles. The rhizome libraries averaged
    7.0% Bradyrhizobiaceae in the unfertilized plots and 0.5% in the fertilized plots.
    The table marks the enrichment significant under its family-level t test (P <
    0.05). Relative abundance does not measure nitrogen-fixing activity. The two field
    regimes were no nitrogen fertilizer and 80 kg N per hectare per year. Both supplied
    separately collected rhizomes. The site, season and small number of final pooled
    samples bound this comparison.
  target_ids:
  - BTO:0001181
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: miscanthus-rhizome-bacterial-community-and-field-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The rhizome record lacks a microbial measurement from this field comparison
  description: Rhizomes were collected separately from lateral roots and two soil
    fractions in July 2015. Four biological field replicates per treatment were pooled
    pairwise by block to give two final samples per treatment. The authors used bacterial
    marker sequences from separately prepared rhizomes to compare their assemblages
    with those in roots and soil. The rhizome material came from 14-year field plots.
    The bacterial composition of rhizomes and lateral roots differed in the organ
    comparison (PERMANOVA R² = 0.4059, P = 0.021). This statistic concerns organs.
    The separate test of fertilizer across endophytic samples had P = 0.065. The authors
    reported Shannon diversity of 3.5 for rhizomes and 4.4 for roots, compared with
    5.7 for the soil fractions. Figure 4a specifies the phylum-level summary. The
    Shannon index describes diversity of the marker profiles. The rhizome libraries
    averaged 7.0% Bradyrhizobiaceae in the unfertilized plots and 0.5% in the fertilized
    plots. The table marks the enrichment significant under its family-level t test
    (P < 0.05). Relative abundance does not measure nitrogen-fixing activity. The
    two field regimes were no nitrogen fertilizer and 80 kg N per hectare per year.
    Both supplied separately collected rhizomes. The site, season and small number
    of final pooled samples bound this comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - BTO:0001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizome.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Liu and Ludewig and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - BTO:0001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizome.yaml
    role: Authoritative study graph
limitations:
- Four field blocks per treatment contributed to two pooled sequencing samples. The
  results describe material in this trial.
- Amplicon proportions describe relative representation. Neither nitrogen fixation
  nor another nitrogen transformation was measured in the rhizomes.
- The organ comparison combines the treatment groups. The reported endosphere-wide
  test for the fertilizer effect had P = 0.065.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T081835Z-turner-couch-grass-rhizome-burial
  relationship: The two earlier graphs report host outcomes from different studies.
    This field study sampled the bacterial assemblage in the rhizome itself.
```
