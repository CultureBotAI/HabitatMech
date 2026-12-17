# Trace-element enrichment and strontium isotope contrasts in medieval dental calculus at Jewbury Cemetery

- Review: 20261217T171003Z-york-archaeological-calculus-trace-elements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:08:56.089169Z
- Finished UTC: 2026-12-17T17:10:03.698968Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Excavated medieval dental calculus had higher strontium and uranium concentrations than a separate modern reference series. Within one named archaeological specimen the associated calculus also had a higher median strontium isotope ratio than enamel and dentine. The investigators interpreted these results as evidence of post-burial alteration.

## Scope And Provenance

Trace element and isotope measurements of dental calculus preserved on medieval human teeth from Jewbury Cemetery, York.

Selection: The native GOLD path identifies calculus on skeletonized human remains. Its frozen inventory counts zero organisms and the record has no projected assertion count. The later inventory lists 210 BioSamples on that path and four studies. Gb0135172 documents fossilized dental plaque from Dalheim, Germany. The separately classified path 6139 has 111 BioSamples. The named York specimens come from an independent excavation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.da4109db9e | data/habitats/host_associated/dental_calculus__8a0a99ac.yaml | generated | skeletonized human remains dental calculus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.da4109db9e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.da4109db9e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.da4109db9e | The native validation passed. |

## Scientific And Domain Assessments

### Trace element and isotope measurements of dental calculus preserved on medieval human teeth from Jewbury Cemetery, York.

evidence: supported. Targets: habitatmech:GOLD.da4109db9e.

Dosseto and colleagues examined five named archaeological calculus samples from Jewbury Cemetery in York, dated to 1200–1300 CE. Their separate comparison comprised six modern calculus samples supplied by a practice in Wollongong, Australia, in 2022 (Methods and Table 1). The two groups have different geographic origins, collection histories and analytical sessions. Table 1 reports 225–520 ppm strontium in the five York calculus samples and 14.2–73.5 ppm in the six modern Australian reference samples. The ranges describe separate specimens. The archaeological and modern materials were analyzed three years apart with different internal-standard treatment. Bulk uranium in the five archaeological samples ranged from 0.88 to 4.61 ppm. Each of the six modern calculus samples was reported below 0.002 ppm (Table 1). This contrast supports the authors’ interpretation of post-burial uptake. A burial-soil source and an uptake rate were unmeasured. For archaeological sample ACAD8327, Table 1 reports 520 ppm strontium in dissolved calculus. Supplementary Table 1 gives median strontium concentrations of 201.4 ppm across six enamel spots and 202.8 ppm across fourteen dentine spots in the associated tooth. These within-tooth measurements use a different analytical method from the bulk calculus result. For ACAD8327, the median in situ ⁸⁷Sr/⁸⁶Sr was 0.711012 in calculus (16 readings), 0.709984 in enamel (61) and 0.709839 in dentine (45), calculated by material from Supplementary Table 2. Bulk calculus measured in solution gave 0.710732 ± 0.000019 (internal 2 SE, Table 1). The observations are nested within one archaeological specimen.

## Findings

### F1: Trace-element enrichment and strontium isotope contrasts in medieval dental calculus at Jewbury Cemetery

minor / open / confirmed; issue key: york-archaeological-calculus-trace-elements.

Dosseto and colleagues examined five named archaeological calculus samples from Jewbury Cemetery in York, dated to 1200–1300 CE. Their separate comparison comprised six modern calculus samples supplied by a practice in Wollongong, Australia, in 2022 (Methods and Table 1). The two groups have different geographic origins, collection histories and analytical sessions. Table 1 reports 225–520 ppm strontium in the five York calculus samples and 14.2–73.5 ppm in the six modern Australian reference samples. The ranges describe separate specimens. The archaeological and modern materials were analyzed three years apart with different internal-standard treatment. Bulk uranium in the five archaeological samples ranged from 0.88 to 4.61 ppm. Each of the six modern calculus samples was reported below 0.002 ppm (Table 1). This contrast supports the authors’ interpretation of post-burial uptake. A burial-soil source and an uptake rate were unmeasured. For archaeological sample ACAD8327, Table 1 reports 520 ppm strontium in dissolved calculus. Supplementary Table 1 gives median strontium concentrations of 201.4 ppm across six enamel spots and 202.8 ppm across fourteen dentine spots in the associated tooth. These within-tooth measurements use a different analytical method from the bulk calculus result. For ACAD8327, the median in situ ⁸⁷Sr/⁸⁶Sr was 0.711012 in calculus (16 readings), 0.709984 in enamel (61) and 0.709839 in dentine (45), calculated by material from Supplementary Table 2. Bulk calculus measured in solution gave 0.710732 ± 0.000019 (internal 2 SE, Table 1). The observations are nested within one archaeological specimen.

## Recommended Actions And Acceptance Checks

### ACT1

Add the archaeological material comparison and the separate within-tooth measurements.

- Verify the measured solid, site and centuries, and the different origins of the reference group.
- Reproduce the per-specimen concentrations, units, detection limits and tissue-specific isotope medians from the original tables.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/dental_calculus__8a0a99ac.yaml; Native identity and source attestation | supports | The native GOLD path identifies calculus on skeletonized human remains. Its frozen inventory counts zero organisms and the record has no projected assertion count. The later inventory lists 210 BioSamples on that path and four studies. Gb0135172 documents fossilized dental plaque from Dalheim, Germany. The separately classified path 6139 has 111 BioSamples. The named York specimens come from an independent excavation. |
| E2 | https://doi.org/10.1007/s10816-024-09651-y; Material and Methods, pp. 1572–1573; Table 1, specimen identities | supports | Dosseto and colleagues examined five named archaeological calculus samples from Jewbury Cemetery in York, dated to 1200–1300 CE. Their separate comparison comprised six modern calculus samples supplied by a practice in Wollongong, Australia, in 2022 (Methods and Table 1). The two groups have different geographic origins, collection histories and analytical sessions. |
| E3 | https://doi.org/10.1007/s10816-024-09651-y; Table 1, strontium column, pp. 1575–1576 | supports | Table 1 reports 225–520 ppm strontium in the five York calculus samples and 14.2–73.5 ppm in the six modern Australian reference samples. The ranges describe separate specimens. The archaeological and modern materials were analyzed three years apart with different internal-standard treatment. |
| E4 | https://doi.org/10.1007/s10816-024-09651-y; Table 1, uranium column; Discussion on diagenetic alteration | supports | Bulk uranium in the five archaeological samples ranged from 0.88 to 4.61 ppm. Each of the six modern calculus samples was reported below 0.002 ppm (Table 1). This contrast supports the authors’ interpretation of post-burial uptake. A burial-soil source and an uptake rate were unmeasured. |
| E5 | https://doi.org/10.1007/s10816-024-09651-y; Supplementary Table 1, ACAD8327 in situ Sr; main Table 1, bulk calculus | supports | For archaeological sample ACAD8327, Table 1 reports 520 ppm strontium in dissolved calculus. Supplementary Table 1 gives median strontium concentrations of 201.4 ppm across six enamel spots and 202.8 ppm across fourteen dentine spots in the associated tooth. These within-tooth measurements use a different analytical method from the bulk calculus result. |
| E6 | https://doi.org/10.1007/s10816-024-09651-y; Supplementary Table 2, Samples sheet, ACAD8327; main Table 1, solution analysis | supports | For ACAD8327, the median in situ ⁸⁷Sr/⁸⁶Sr was 0.711012 in calculus (16 readings), 0.709984 in enamel (61) and 0.709839 in dentine (45), calculated by material from Supplementary Table 2. Bulk calculus measured in solution gave 0.710732 ± 0.000019 (internal 2 SE, Table 1). The observations are nested within one archaeological specimen. |

## Limits And Additional Notes

- Diagenetic uptake is the investigators’ interpretation of the concentration and isotope contrasts. They did not sample the associated soil or porewater or observe element movement over time. Their proposed burial-source isotope ratio draws partly on regional estimates.
- The six modern reference samples came from another country and period. Five archaeological specimens came from one cemetery. The article did not report an independent matched modern donor for each archaeological specimen or a test for that paired design.
- The isotope values given here are descriptive medians of the released measurements for ACAD8327. Individual measurements can include mass interference, and repeated readings on one tooth do not replicate skeletons or burial environments. The original also reports a separate cross-specimen summary.
- The earlier native review established material identity without a graph. The 210 later BioSamples include mixed written descriptions, including a root-labeled submission. The counts of organisms, BioSamples and studies belong to different source inventories.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T171003Z-york-archaeological-calculus-trace-elements
kind: record
repository: CultureBotAI/HabitatMech
title: Trace-element enrichment and strontium isotope contrasts in medieval dental
  calculus at Jewbury Cemetery
started_at: '2026-12-17T17:08:56.089169Z'
finished_at: '2026-12-17T17:10:03.698968Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original York material identities, trace-element
    measurements and between-tissue isotope results. The author workbooks were independently
    reduced by sample and tissue.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Excavated medieval dental calculus had higher strontium and uranium concentrations
  than a separate modern reference series. Within one named archaeological specimen
  the associated calculus also had a higher median strontium isotope ratio than enamel
  and dentine. The investigators interpreted these results as evidence of post-burial
  alteration.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/dental_calculus__8a0a99ac.yaml
    sha256: 4c7418e3357dea4bea915a65e91abc13f3a15e0ea56560c872e0a7ef46ba76a9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: reviews/structured/20261016T073713Z-dental_calculus__8a0a99ac-record/review.yaml
    sha256: b1925a127931af2ed5808ee6f862337bfb485057b64f3d4d0efc97779eb41244
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.da4109db9e
  label: skeletonized human remains dental calculus
  path: data/habitats/host_associated/dental_calculus__8a0a99ac.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dental_calculus__8a0a99ac.yaml
    role: Authoritative study graph
scope:
  description: Trace element and isotope measurements of dental calculus preserved
    on medieval human teeth from Jewbury Cemetery, York.
  selection: The native GOLD path identifies calculus on skeletonized human remains.
    Its frozen inventory counts zero organisms and the record has no projected assertion
    count. The later inventory lists 210 BioSamples on that path and four studies.
    Gb0135172 documents fossilized dental plaque from Dalheim, Germany. The separately
    classified path 6139 has 111 BioSamples. The named York specimens come from an
    independent excavation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.da4109db9e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/dental_calculus__8a0a99ac.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path identifies calculus on skeletonized human remains.
    Its frozen inventory counts zero organisms and the record has no projected assertion
    count. The later inventory lists 210 BioSamples on that path and four studies.
    Gb0135172 documents fossilized dental plaque from Dalheim, Germany. The separately
    classified path 6139 has 111 BioSamples. The named York specimens come from an
    independent excavation.
  snapshot_sha256: 4c7418e3357dea4bea915a65e91abc13f3a15e0ea56560c872e0a7ef46ba76a9
  accessed_at: '2026-12-17T17:10:03.698968Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10816-024-09651-y
  locator: Material and Methods, pp. 1572–1573; Table 1, specimen identities
  summary: Dosseto and colleagues examined five named archaeological calculus samples
    from Jewbury Cemetery in York, dated to 1200–1300 CE. Their separate comparison
    comprised six modern calculus samples supplied by a practice in Wollongong, Australia,
    in 2022 (Methods and Table 1). The two groups have different geographic origins,
    collection histories and analytical sessions.
  snapshot_sha256: f2be18c73613a968dc91d5291a6e760bbf30a8e7f79e5d42b73a3a43a18f3e19
  accessed_at: '2026-12-17T17:10:03.698968Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10816-024-09651-y
  locator: Table 1, strontium column, pp. 1575–1576
  summary: Table 1 reports 225–520 ppm strontium in the five York calculus samples
    and 14.2–73.5 ppm in the six modern Australian reference samples. The ranges describe
    separate specimens. The archaeological and modern materials were analyzed three
    years apart with different internal-standard treatment.
  snapshot_sha256: f2be18c73613a968dc91d5291a6e760bbf30a8e7f79e5d42b73a3a43a18f3e19
  accessed_at: '2026-12-17T17:10:03.698968Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10816-024-09651-y
  locator: Table 1, uranium column; Discussion on diagenetic alteration
  summary: Bulk uranium in the five archaeological samples ranged from 0.88 to 4.61
    ppm. Each of the six modern calculus samples was reported below 0.002 ppm (Table
    1). This contrast supports the authors’ interpretation of post-burial uptake.
    A burial-soil source and an uptake rate were unmeasured.
  snapshot_sha256: f2be18c73613a968dc91d5291a6e760bbf30a8e7f79e5d42b73a3a43a18f3e19
  accessed_at: '2026-12-17T17:10:03.698968Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10816-024-09651-y
  locator: Supplementary Table 1, ACAD8327 in situ Sr; main Table 1, bulk calculus
  summary: For archaeological sample ACAD8327, Table 1 reports 520 ppm strontium in
    dissolved calculus. Supplementary Table 1 gives median strontium concentrations
    of 201.4 ppm across six enamel spots and 202.8 ppm across fourteen dentine spots
    in the associated tooth. These within-tooth measurements use a different analytical
    method from the bulk calculus result.
  snapshot_sha256: ba81c82e8e2021529bf0b342cf1f2f053c8f3092361691d1438a5483e0b20767
  accessed_at: '2026-12-17T17:10:03.698968Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10816-024-09651-y
  locator: Supplementary Table 2, Samples sheet, ACAD8327; main Table 1, solution
    analysis
  summary: For ACAD8327, the median in situ ⁸⁷Sr/⁸⁶Sr was 0.711012 in calculus (16
    readings), 0.709984 in enamel (61) and 0.709839 in dentine (45), calculated by
    material from Supplementary Table 2. Bulk calculus measured in solution gave 0.710732
    ± 0.000019 (internal 2 SE, Table 1). The observations are nested within one archaeological
    specimen.
  snapshot_sha256: 6eecd35eadf4be74aa69226cbaab5c3fb84c43431eaafdd944547482aced9580
  accessed_at: '2026-12-17T17:10:03.698968Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/dental_calculus__8a0a99ac.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.da4109db9e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/york-archaeological-calculus-trace-elements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.da4109db9e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/york-archaeological-calculus-trace-elements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/york-archaeological-calculus-trace-elements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.da4109db9e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Trace element and isotope measurements of dental calculus preserved on medieval
    human teeth from Jewbury Cemetery, York.
  outcome: supported
  summary: Dosseto and colleagues examined five named archaeological calculus samples
    from Jewbury Cemetery in York, dated to 1200–1300 CE. Their separate comparison
    comprised six modern calculus samples supplied by a practice in Wollongong, Australia,
    in 2022 (Methods and Table 1). The two groups have different geographic origins,
    collection histories and analytical sessions. Table 1 reports 225–520 ppm strontium
    in the five York calculus samples and 14.2–73.5 ppm in the six modern Australian
    reference samples. The ranges describe separate specimens. The archaeological
    and modern materials were analyzed three years apart with different internal-standard
    treatment. Bulk uranium in the five archaeological samples ranged from 0.88 to
    4.61 ppm. Each of the six modern calculus samples was reported below 0.002 ppm
    (Table 1). This contrast supports the authors’ interpretation of post-burial uptake.
    A burial-soil source and an uptake rate were unmeasured. For archaeological sample
    ACAD8327, Table 1 reports 520 ppm strontium in dissolved calculus. Supplementary
    Table 1 gives median strontium concentrations of 201.4 ppm across six enamel spots
    and 202.8 ppm across fourteen dentine spots in the associated tooth. These within-tooth
    measurements use a different analytical method from the bulk calculus result.
    For ACAD8327, the median in situ ⁸⁷Sr/⁸⁶Sr was 0.711012 in calculus (16 readings),
    0.709984 in enamel (61) and 0.709839 in dentine (45), calculated by material from
    Supplementary Table 2. Bulk calculus measured in solution gave 0.710732 ± 0.000019
    (internal 2 SE, Table 1). The observations are nested within one archaeological
    specimen.
  target_ids:
  - habitatmech:GOLD.da4109db9e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: york-archaeological-calculus-trace-elements
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Trace-element enrichment and strontium isotope contrasts in medieval dental
    calculus at Jewbury Cemetery
  description: Dosseto and colleagues examined five named archaeological calculus
    samples from Jewbury Cemetery in York, dated to 1200–1300 CE. Their separate comparison
    comprised six modern calculus samples supplied by a practice in Wollongong, Australia,
    in 2022 (Methods and Table 1). The two groups have different geographic origins,
    collection histories and analytical sessions. Table 1 reports 225–520 ppm strontium
    in the five York calculus samples and 14.2–73.5 ppm in the six modern Australian
    reference samples. The ranges describe separate specimens. The archaeological
    and modern materials were analyzed three years apart with different internal-standard
    treatment. Bulk uranium in the five archaeological samples ranged from 0.88 to
    4.61 ppm. Each of the six modern calculus samples was reported below 0.002 ppm
    (Table 1). This contrast supports the authors’ interpretation of post-burial uptake.
    A burial-soil source and an uptake rate were unmeasured. For archaeological sample
    ACAD8327, Table 1 reports 520 ppm strontium in dissolved calculus. Supplementary
    Table 1 gives median strontium concentrations of 201.4 ppm across six enamel spots
    and 202.8 ppm across fourteen dentine spots in the associated tooth. These within-tooth
    measurements use a different analytical method from the bulk calculus result.
    For ACAD8327, the median in situ ⁸⁷Sr/⁸⁶Sr was 0.711012 in calculus (16 readings),
    0.709984 in enamel (61) and 0.709839 in dentine (45), calculated by material from
    Supplementary Table 2. Bulk calculus measured in solution gave 0.710732 ± 0.000019
    (internal 2 SE, Table 1). The observations are nested within one archaeological
    specimen.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.da4109db9e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dental_calculus__8a0a99ac.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the archaeological material comparison and the separate within-tooth
    measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measured solid, site and centuries, and the different origins of the
    reference group.
  - Reproduce the per-specimen concentrations, units, detection limits and tissue-specific
    isotope medians from the original tables.
  target_ids:
  - habitatmech:GOLD.da4109db9e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dental_calculus__8a0a99ac.yaml
    role: Authoritative study graph
limitations:
- Diagenetic uptake is the investigators’ interpretation of the concentration and
  isotope contrasts. They did not sample the associated soil or porewater or observe
  element movement over time. Their proposed burial-source isotope ratio draws partly
  on regional estimates.
- The six modern reference samples came from another country and period. Five archaeological
  specimens came from one cemetery. The article did not report an independent matched
  modern donor for each archaeological specimen or a test for that paired design.
- The isotope values given here are descriptive medians of the released measurements
  for ACAD8327. Individual measurements can include mass interference, and repeated
  readings on one tooth do not replicate skeletons or burial environments. The original
  also reports a separate cross-specimen summary.
- The earlier native review established material identity without a graph. The 210
  later BioSamples include mixed written descriptions, including a root-labeled submission.
  The counts of organisms, BioSamples and studies belong to different source inventories.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261016T073713Z-dental_calculus__8a0a99ac-record
  relationship: The prior native review identifies mineralized calculus on skeletonized
    human remains.
```
