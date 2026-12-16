# Field recovery of added litter carbon in Damma Glacier forefield soil

- Review: 20261216T080207Z-damma-glacial-soil-litter-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T08:00:15.217494Z
- Finished UTC: 2026-12-16T08:02:07.743143Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At harvest on day 83, plant material was removed by hand and soil was sieved at 2 mm. Isotope-ratio mass spectrometry measured organic carbon δ¹³C in the 0–1 cm soil of the labelled columns at −5.55 ± 5.0‰ relative to V-PDB (mean ± SE, five plots). The isotope mixing calculation attributed 23 ± 4.6% of organic carbon in this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0% of the applied litter carbon (mean ± SE, n = 5).

## Scope And Provenance

Guelland et al. studied Hyperskeletic Leptosols on the Damma Glacier forefield in the Swiss Alps. Mapped moraines and records of glacier retreat identify the youngest group as less than 10 years since deglaciation; the authors report it as their 10-year site. In late June 2009 each of five plots at the youngest site received three field columns, one with ¹³C-labelled Leucanthemopsis alpina leaf and stem litter, one with equal unlabelled litter and one without litter. The litter was incorporated into the upper 0.5 cm at 31.5 g C/m². The tubes were installed directly in the soil.

Selection: GOLD ecosystem nodes 4744 and 4745 share Environmental &gt; Terrestrial &gt; Soil &gt; Glacier. The record counts ten organism assertions. A separate bulk row reports 94 BioSamples for 4745. This independent field experiment meets the soil definition; no study or specimen link to those source counts was established.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.72c624d166 | data/habitats/terrestrial/glacier__8fd0a16a.yaml | generated | glacial soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.72c624d166 | The native validation passed. |

## Scientific And Domain Assessments

### A field isotope tracer in newly exposed glacial soil

evidence: supported. Targets: habitatmech:GOLD.72c624d166.

The isotope mixing calculation attributed 23 ± 4.6% of organic carbon in this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0% of the applied litter carbon (mean ± SE, n = 5). The two percentages use different denominators. The recovery applies only to the sampled layer at day 83. Table 2 provides no numerical paired δ¹³C value for the unlabelled treatment. The age classes represent different sites.

## Findings

### F1: The present glacial-soil graph lacks the measured field tracer fate at Damma

minor / open / confirmed; issue key: damma-glacial-soil-litter-carbon.

The accepted Yoshitake laboratory amendment is retained. Its F14 in the 82-owner follow-up remains resolved. Damma provides a different tracer experiment on field soil and requires a separate finding. At harvest on day 83, plant material was removed by hand and soil was sieved at 2 mm. Isotope-ratio mass spectrometry measured organic carbon δ¹³C in the 0–1 cm soil of the labelled columns at −5.55 ± 5.0‰ relative to V-PDB (mean ± SE, five plots). The isotope mixing calculation attributed 23 ± 4.6% of organic carbon in this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0% of the applied litter carbon (mean ± SE, n = 5).

## Recommended Actions And Acceptance Checks

### ACT1

Add the Damma field litter application and its measured tracer recovery in the upper centimetre of young forefield soil.

- Verify soil formation after glacier retreat, the five field plots and the labelled, unlabelled and no-litter arms.
- Check the measured isotope value and both Table 2 percentages, denominators, uncertainties, depth and 83-day endpoint.
- Retain the previous graph, occurrence counts, native parent and complete history. Compare the forced canary to the projected record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacier__8fd0a16a.yaml; Definition, ORGANISM assertion count, parents, existing Yoshitake graph | supports | GOLD ecosystem nodes 4744 and 4745 share Environmental &gt; Terrestrial &gt; Soil &gt; Glacier. The record counts ten organism assertions. A separate bulk row reports 94 BioSamples for 4745. This independent field experiment meets the soil definition; no study or specimen link to those source counts was established. |
| E2 | GOLD ecosystem nodes 4744/4745; Exact frozen ecosystem and bulk BioSample rows, term definition, decisions and paths | supports | GOLD ecosystem nodes 4744 and 4745 share Environmental &gt; Terrestrial &gt; Soil &gt; Glacier. The record counts ten organism assertions. A separate bulk row reports 94 BioSamples for 4745. This independent field experiment meets the soil definition; no study or specimen link to those source counts was established. |
| E3 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; 82-owner applied follow-up, F14 | supports | The accepted Yoshitake laboratory amendment is retained. Its F14 in the 82-owner follow-up remains resolved. Damma provides a different tracer experiment on field soil and requires a separate finding. |
| E4 | https://doi.org/10.3929/ethz-a-007575005; Guelland, accepted paper, chapter 3, title page, §§3.2.1–3.2.2, Fig. 1 and Table 1 | supports | Guelland et al. studied Hyperskeletic Leptosols on the Damma Glacier forefield in the Swiss Alps. Mapped moraines and records of glacier retreat identify the youngest group as less than 10 years since deglaciation; the authors report it as their 10-year site. In late June 2009 each of five plots at the youngest site received three field columns, one with ¹³C-labelled Leucanthemopsis alpina leaf and stem litter, one with equal unlabelled litter and one without litter. The litter was incorporated into the upper 0.5 cm at 31.5 g C/m². The tubes were installed directly in the soil. |
| E5 | https://doi.org/10.3929/ethz-a-007575005; Chapter 3, pp. 60–63 and 70–71, isotope methods and Table 2 | supports | At harvest on day 83, plant material was removed by hand and soil was sieved at 2 mm. Isotope-ratio mass spectrometry measured organic carbon δ¹³C in the 0–1 cm soil of the labelled columns at −5.55 ± 5.0‰ relative to V-PDB (mean ± SE, five plots). The isotope mixing calculation attributed 23 ± 4.6% of organic carbon in this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0% of the applied litter carbon (mean ± SE, n = 5). |

## Limits And Additional Notes

- The two percentages use different denominators. The recovery applies only to the sampled layer at day 83. Table 2 provides no numerical paired δ¹³C value for the unlabelled treatment. The age classes represent different sites.
- GOLD ecosystem nodes 4744 and 4745 share Environmental &gt; Terrestrial &gt; Soil &gt; Glacier. The record counts ten organism assertions. A separate bulk row reports 94 BioSamples for 4745. This independent field experiment meets the soil definition; no study or specimen link to those source counts was established.
- The field design provides no independent manipulation of retreat age, no full tracer mass balance and no long-term carbon residence estimate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T080207Z-damma-glacial-soil-litter-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Field recovery of added litter carbon in Damma Glacier forefield soil
started_at: '2026-12-16T08:00:15.217494Z'
finished_at: '2026-12-16T08:02:07.743143Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the first author’s accepted chapter and the
    published article record and inspected the field design, soil identity and two
    denominators in Table 2. A second reader independently checked the accepted manuscript.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At harvest on day 83, plant material was removed by hand and soil was sieved
  at 2 mm. Isotope-ratio mass spectrometry measured organic carbon δ¹³C in the 0–1
  cm soil of the labelled columns at −5.55 ± 5.0‰ relative to V-PDB (mean ± SE, five
  plots). The isotope mixing calculation attributed 23 ± 4.6% of organic carbon in
  this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0% of
  the applied litter carbon (mean ± SE, n = 5).
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
    sha256: 30ce9679f3d82299991ce40e9cd454774c6c0d02b24b84f83eb24186008ba1b3
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.72c624d166
  label: glacial soil
  path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
scope:
  description: Guelland et al. studied Hyperskeletic Leptosols on the Damma Glacier
    forefield in the Swiss Alps. Mapped moraines and records of glacier retreat identify
    the youngest group as less than 10 years since deglaciation; the authors report
    it as their 10-year site. In late June 2009 each of five plots at the youngest
    site received three field columns, one with ¹³C-labelled Leucanthemopsis alpina
    leaf and stem litter, one with equal unlabelled litter and one without litter.
    The litter was incorporated into the upper 0.5 cm at 31.5 g C/m². The tubes were
    installed directly in the soil.
  selection: GOLD ecosystem nodes 4744 and 4745 share Environmental > Terrestrial
    > Soil > Glacier. The record counts ten organism assertions. A separate bulk row
    reports 94 BioSamples for 4745. This independent field experiment meets the soil
    definition; no study or specimen link to those source counts was established.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.72c624d166
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacier__8fd0a16a.yaml
  locator: Definition, ORGANISM assertion count, parents, existing Yoshitake graph
  summary: GOLD ecosystem nodes 4744 and 4745 share Environmental > Terrestrial >
    Soil > Glacier. The record counts ten organism assertions. A separate bulk row
    reports 94 BioSamples for 4745. This independent field experiment meets the soil
    definition; no study or specimen link to those source counts was established.
  snapshot_sha256: 30ce9679f3d82299991ce40e9cd454774c6c0d02b24b84f83eb24186008ba1b3
  accessed_at: '2026-12-16T08:02:07.743143Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: GOLD ecosystem nodes 4744/4745
  locator: Exact frozen ecosystem and bulk BioSample rows, term definition, decisions
    and paths
  summary: GOLD ecosystem nodes 4744 and 4745 share Environmental > Terrestrial >
    Soil > Glacier. The record counts ten organism assertions. A separate bulk row
    reports 94 BioSamples for 4745. This independent field experiment meets the soil
    definition; no study or specimen link to those source counts was established.
  snapshot_sha256: 589ab3c1419d221c6ef77bb6fe53cb61c0f4df5ee9f3e2572effcf31dcf345e4
  accessed_at: '2026-12-16T08:02:07.743143Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: 82-owner applied follow-up, F14
  summary: The accepted Yoshitake laboratory amendment is retained. Its F14 in the
    82-owner follow-up remains resolved. Damma provides a different tracer experiment
    on field soil and requires a separate finding.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T08:02:07.743143Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3929/ethz-a-007575005
  locator: Guelland, accepted paper, chapter 3, title page, §§3.2.1–3.2.2, Fig. 1
    and Table 1
  summary: Guelland et al. studied Hyperskeletic Leptosols on the Damma Glacier forefield
    in the Swiss Alps. Mapped moraines and records of glacier retreat identify the
    youngest group as less than 10 years since deglaciation; the authors report it
    as their 10-year site. In late June 2009 each of five plots at the youngest site
    received three field columns, one with ¹³C-labelled Leucanthemopsis alpina leaf
    and stem litter, one with equal unlabelled litter and one without litter. The
    litter was incorporated into the upper 0.5 cm at 31.5 g C/m². The tubes were installed
    directly in the soil.
  snapshot_sha256: 46b9a6899ab501432a6b7a169880f857a07a891dca2026a864afb20341bd4db2
  accessed_at: '2026-12-16T08:02:07.743143Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3929/ethz-a-007575005
  locator: Chapter 3, pp. 60–63 and 70–71, isotope methods and Table 2
  summary: At harvest on day 83, plant material was removed by hand and soil was sieved
    at 2 mm. Isotope-ratio mass spectrometry measured organic carbon δ¹³C in the 0–1
    cm soil of the labelled columns at −5.55 ± 5.0‰ relative to V-PDB (mean ± SE,
    five plots). The isotope mixing calculation attributed 23 ± 4.6% of organic carbon
    in this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0%
    of the applied litter carbon (mean ± SE, n = 5).
  snapshot_sha256: 46b9a6899ab501432a6b7a169880f857a07a891dca2026a864afb20341bd4db2
  accessed_at: '2026-12-16T08:02:07.743143Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier__8fd0a16a.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/damma-glacial-soil-litter-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/damma-glacial-soil-litter-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/damma-glacial-soil-litter-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.72c624d166
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: A field isotope tracer in newly exposed glacial soil
  outcome: supported
  summary: The isotope mixing calculation attributed 23 ± 4.6% of organic carbon in
    this soil layer to the added litter. The same layer accounted for 3.0 ± 1.0% of
    the applied litter carbon (mean ± SE, n = 5). The two percentages use different
    denominators. The recovery applies only to the sampled layer at day 83. Table
    2 provides no numerical paired δ¹³C value for the unlabelled treatment. The age
    classes represent different sites.
  target_ids:
  - habitatmech:GOLD.72c624d166
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: damma-glacial-soil-litter-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The present glacial-soil graph lacks the measured field tracer fate at Damma
  description: The accepted Yoshitake laboratory amendment is retained. Its F14 in
    the 82-owner follow-up remains resolved. Damma provides a different tracer experiment
    on field soil and requires a separate finding. At harvest on day 83, plant material
    was removed by hand and soil was sieved at 2 mm. Isotope-ratio mass spectrometry
    measured organic carbon δ¹³C in the 0–1 cm soil of the labelled columns at −5.55
    ± 5.0‰ relative to V-PDB (mean ± SE, five plots). The isotope mixing calculation
    attributed 23 ± 4.6% of organic carbon in this soil layer to the added litter.
    The same layer accounted for 3.0 ± 1.0% of the applied litter carbon (mean ± SE,
    n = 5).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.72c624d166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Damma field litter application and its measured tracer recovery
    in the upper centimetre of young forefield soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify soil formation after glacier retreat, the five field plots and the labelled,
    unlabelled and no-litter arms.
  - Check the measured isotope value and both Table 2 percentages, denominators, uncertainties,
    depth and 83-day endpoint.
  - Retain the previous graph, occurrence counts, native parent and complete history.
    Compare the forced canary to the projected record.
  target_ids:
  - habitatmech:GOLD.72c624d166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier__8fd0a16a.yaml
    role: Authoritative study graph
limitations:
- The two percentages use different denominators. The recovery applies only to the
  sampled layer at day 83. Table 2 provides no numerical paired δ¹³C value for the
  unlabelled treatment. The age classes represent different sites.
- GOLD ecosystem nodes 4744 and 4745 share Environmental > Terrestrial > Soil > Glacier.
  The record counts ten organism assertions. A separate bulk row reports 94 BioSamples
  for 4745. This independent field experiment meets the soil definition; no study
  or specimen link to those source counts was established.
- The field design provides no independent manipulation of retreat age, no full tracer
  mass balance and no long-term carbon residence estimate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The accepted Yoshitake laboratory amendment is retained. Its F14 in
    the 82-owner follow-up remains resolved. Damma provides a different tracer experiment
    on field soil and requires a separate finding.
```
