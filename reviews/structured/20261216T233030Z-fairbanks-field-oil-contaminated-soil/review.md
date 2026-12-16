# Field landfarming and petroleum hydrocarbon concentrations in heavy-oil-contaminated soil

- Review: 20261216T233030Z-fairbanks-field-oil-contaminated-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:28:51.000550Z
- Finished UTC: 2026-12-16T23:30:30.730072Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the first follow-up, 54 days after placement, soil in the nutrient-amended landfarm contained about 4,800 mg total petroleum hydrocarbons per kg soil, compared with about 5,450 mg/kg in the unamended landfarm. These are approximate readings from Figure 3. At the final visit, labeled day 362, the reported mean concentrations were 4,262 mg/kg in the nutrient-amended landfarm and 4,959 mg/kg in the unamended landfarm. The authors found no statistically significant difference among heavy-oil treatments at that visit.

## Scope And Provenance

Reynolds, Bhunia and Koenen studied heavy-oil-contaminated soil collected from a gravel pad near Pump Station 10 on the Trans-Alaska Pipeline. They measured petroleum hydrocarbons after transporting the soil to field treatment cells at Farmers Loop, Fairbanks.

Selection: Two frozen GOLD paths identify oil-contaminated terrestrial soil, one under Unclassified with 96 organism assertions and the other under Contaminated with one. The Fairbanks study supplies independent field chemistry for soil from a gravel pad. The source counts do not identify Alaska samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c5b0ec0b1557a8d538508ebb25bd3378f4b407fe.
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

### Oil-soil field chemistry under contrasting nutrient amendments

evidence: supported. Targets: ENVO:00002875.

Soil from the heavy-oil site was pooled and mixed. The researchers buried permeable bags of that material in landfarm cells with or without added fertilizer and used triplicate bags per treatment and sampling time. The report does not identify replicate landfarm cells within either treatment. The first two dates in Figure 3 are 29 July and 21 September 1995. The report identifies the final sample as both 17 September 1996 and day 362, although the printed calendar dates are 416 days apart. Figure 3 does not define its error bars. Its caption says reduction, while its vertical axis reports concentration.

## Findings

### F1: Oil-contaminated soil lacks the field landfarm concentration comparison

minor / open / confirmed; issue key: fairbanks-field-oil-contaminated-soil.

The two prior graphs describe a soil isolate and a separate laboratory washing assay. Reynolds, Bhunia and Koenen studied heavy-oil-contaminated soil collected from a gravel pad near Pump Station 10 on the Trans-Alaska Pipeline. They measured petroleum hydrocarbons after transporting the soil to field treatment cells at Farmers Loop, Fairbanks.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Fairbanks field comparison of petroleum hydrocarbon concentrations in bagged heavy-oil soil under nutrient-amended and unamended landfarming.

- Preserve both existing graphs, their history and the two reviewed soil attestations.
- Retain approximate and tabulated values at their respective visits, with the final null result.
- Scope results to the sampled field soil and distinguish bag sampling from treatment-cell replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Two exact GOLD soil paths, nodes 4220 and 8383 | supports | Two frozen GOLD paths identify oil-contaminated terrestrial soil, one under Unclassified with 96 organism assertions and the other under Contaminated with one. The Fairbanks study supplies independent field chemistry for soil from a gravel pad. The source counts do not identify Alaska samples. |
| E2 | reviews/structured/20261216T054509Z-oil-soil-isolate-evidence-source/review.yaml; Existing scientific review of the separate isolate graph | supports | This source-specific review narrowed the isolate observation. The earlier graphs retain their study-specific scope. |
| E3 | https://usace.contentdm.oclc.org/digital/collection/p266001coll1/id/6228; Report pp. 2–3, site history, Table 1 and sampling | supports | Reynolds, Bhunia and Koenen studied heavy-oil-contaminated soil collected from a gravel pad near Pump Station 10 on the Trans-Alaska Pipeline. They measured petroleum hydrocarbons after transporting the soil to field treatment cells at Farmers Loop, Fairbanks. Soil from the heavy-oil site was pooled and mixed. The researchers buried permeable bags of that material in landfarm cells with or without added fertilizer and used triplicate bags per treatment and sampling time. The report does not identify replicate landfarm cells within either treatment. |
| E4 | https://usace.contentdm.oclc.org/digital/collection/p266001coll1/id/6228; Table 3 and Figure 3, pp. 5–6 | supports | At the first follow-up, 54 days after placement, soil in the nutrient-amended landfarm contained about 4,800 mg total petroleum hydrocarbons per kg soil, compared with about 5,450 mg/kg in the unamended landfarm. These are approximate readings from Figure 3. The executive-summary table gives an initial heavy-oil concentration of 6,157 mg/kg. Table 3 gives 6,072 ± 266 mg/kg by gas chromatography and 11,389 ± 309 mg/kg by gravimetry. Both field contrasts compare the two landfarm arms at the same visit. |
| E5 | https://usace.contentdm.oclc.org/digital/collection/p266001coll1/id/6228; Executive summary p. iii and final-period Results pp. 6–7 | supports | At the final visit, labeled day 362, the reported mean concentrations were 4,262 mg/kg in the nutrient-amended landfarm and 4,959 mg/kg in the unamended landfarm. The authors found no statistically significant difference among heavy-oil treatments at that visit. The first two dates in Figure 3 are 29 July and 21 September 1995. The report identifies the final sample as both 17 September 1996 and day 362, although the printed calendar dates are 416 days apart. Figure 3 does not define its error bars. Its caption says reduction, while its vertical axis reports concentration. |

## Limits And Additional Notes

- Soil from the heavy-oil site was pooled and mixed. The researchers buried permeable bags of that material in landfarm cells with or without added fertilizer and used triplicate bags per treatment and sampling time. The report does not identify replicate landfarm cells within either treatment.
- The first two dates in Figure 3 are 29 July and 21 September 1995. The report identifies the final sample as both 17 September 1996 and day 362, although the printed calendar dates are 416 days apart. Figure 3 does not define its error bars. Its caption says reduction, while its vertical axis reports concentration.
- The executive-summary table gives an initial heavy-oil concentration of 6,157 mg/kg. Table 3 gives 6,072 ± 266 mg/kg by gas chromatography and 11,389 ± 309 mg/kg by gravimetry. Both field contrasts compare the two landfarm arms at the same visit.
- The assay quantified extractable petroleum hydrocarbons in bagged soil. The study could not distinguish biodegradation from transport and other causes of concentration change. The diesel comparison used soil from a different source.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T233030Z-fairbanks-field-oil-contaminated-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Field landfarming and petroleum hydrocarbon concentrations in heavy-oil-contaminated
  soil
started_at: '2026-12-16T23:28:51.000550Z'
finished_at: '2026-12-16T23:30:30.730072Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original release, Methods, Figure 3, executive summary
    and Table 3. A second reader checked the plotted concentrations and treatment
    labels, final printed values and field sampling units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the first follow-up, 54 days after placement, soil in the nutrient-amended
  landfarm contained about 4,800 mg total petroleum hydrocarbons per kg soil, compared
  with about 5,450 mg/kg in the unamended landfarm. These are approximate readings
  from Figure 3. At the final visit, labeled day 362, the reported mean concentrations
  were 4,262 mg/kg in the nutrient-amended landfarm and 4,959 mg/kg in the unamended
  landfarm. The authors found no statistically significant difference among heavy-oil
  treatments at that visit.
source:
  git_revision: c5b0ec0b1557a8d538508ebb25bd3378f4b407fe
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: d057bcc5464de7a76b9b9b93c7430a863e464b920a8b82978f62037dedae1b11
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T054509Z-oil-soil-isolate-evidence-source/review.yaml
    sha256: ea4c4c785f8bebd77cc9036f07572067bc56974dfaa6c2aab15b4b91da5e719a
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
  description: Reynolds, Bhunia and Koenen studied heavy-oil-contaminated soil collected
    from a gravel pad near Pump Station 10 on the Trans-Alaska Pipeline. They measured
    petroleum hydrocarbons after transporting the soil to field treatment cells at
    Farmers Loop, Fairbanks.
  selection: Two frozen GOLD paths identify oil-contaminated terrestrial soil, one
    under Unclassified with 96 organism assertions and the other under Contaminated
    with one. The Fairbanks study supplies independent field chemistry for soil from
    a gravel pad. The source counts do not identify Alaska samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Two exact GOLD soil paths, nodes 4220 and 8383
  summary: Two frozen GOLD paths identify oil-contaminated terrestrial soil, one under
    Unclassified with 96 organism assertions and the other under Contaminated with
    one. The Fairbanks study supplies independent field chemistry for soil from a
    gravel pad. The source counts do not identify Alaska samples.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-16T23:30:30.730072Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T054509Z-oil-soil-isolate-evidence-source/review.yaml
  locator: Existing scientific review of the separate isolate graph
  summary: This source-specific review narrowed the isolate observation. The earlier
    graphs retain their study-specific scope.
  snapshot_sha256: ea4c4c785f8bebd77cc9036f07572067bc56974dfaa6c2aab15b4b91da5e719a
  accessed_at: '2026-12-16T23:30:30.730072Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://usace.contentdm.oclc.org/digital/collection/p266001coll1/id/6228
  locator: Report pp. 2–3, site history, Table 1 and sampling
  summary: Reynolds, Bhunia and Koenen studied heavy-oil-contaminated soil collected
    from a gravel pad near Pump Station 10 on the Trans-Alaska Pipeline. They measured
    petroleum hydrocarbons after transporting the soil to field treatment cells at
    Farmers Loop, Fairbanks. Soil from the heavy-oil site was pooled and mixed. The
    researchers buried permeable bags of that material in landfarm cells with or without
    added fertilizer and used triplicate bags per treatment and sampling time. The
    report does not identify replicate landfarm cells within either treatment.
  snapshot_sha256: 98b822579d826c843cd22327af568a53568fcb09f5a4647bce61dca7c9ff274d
  accessed_at: '2026-12-16T23:30:30.730072Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://usace.contentdm.oclc.org/digital/collection/p266001coll1/id/6228
  locator: Table 3 and Figure 3, pp. 5–6
  summary: At the first follow-up, 54 days after placement, soil in the nutrient-amended
    landfarm contained about 4,800 mg total petroleum hydrocarbons per kg soil, compared
    with about 5,450 mg/kg in the unamended landfarm. These are approximate readings
    from Figure 3. The executive-summary table gives an initial heavy-oil concentration
    of 6,157 mg/kg. Table 3 gives 6,072 ± 266 mg/kg by gas chromatography and 11,389
    ± 309 mg/kg by gravimetry. Both field contrasts compare the two landfarm arms
    at the same visit.
  snapshot_sha256: 98b822579d826c843cd22327af568a53568fcb09f5a4647bce61dca7c9ff274d
  accessed_at: '2026-12-16T23:30:30.730072Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://usace.contentdm.oclc.org/digital/collection/p266001coll1/id/6228
  locator: Executive summary p. iii and final-period Results pp. 6–7
  summary: At the final visit, labeled day 362, the reported mean concentrations were
    4,262 mg/kg in the nutrient-amended landfarm and 4,959 mg/kg in the unamended
    landfarm. The authors found no statistically significant difference among heavy-oil
    treatments at that visit. The first two dates in Figure 3 are 29 July and 21 September
    1995. The report identifies the final sample as both 17 September 1996 and day
    362, although the printed calendar dates are 416 days apart. Figure 3 does not
    define its error bars. Its caption says reduction, while its vertical axis reports
    concentration.
  snapshot_sha256: 98b822579d826c843cd22327af568a53568fcb09f5a4647bce61dca7c9ff274d
  accessed_at: '2026-12-16T23:30:30.730072Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fairbanks-field-oil-contaminated-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fairbanks-field-oil-contaminated-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fairbanks-field-oil-contaminated-soil/projected.tsv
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
  topic: Oil-soil field chemistry under contrasting nutrient amendments
  outcome: supported
  summary: Soil from the heavy-oil site was pooled and mixed. The researchers buried
    permeable bags of that material in landfarm cells with or without added fertilizer
    and used triplicate bags per treatment and sampling time. The report does not
    identify replicate landfarm cells within either treatment. The first two dates
    in Figure 3 are 29 July and 21 September 1995. The report identifies the final
    sample as both 17 September 1996 and day 362, although the printed calendar dates
    are 416 days apart. Figure 3 does not define its error bars. Its caption says
    reduction, while its vertical axis reports concentration.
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
  issue_key: fairbanks-field-oil-contaminated-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Oil-contaminated soil lacks the field landfarm concentration comparison
  description: The two prior graphs describe a soil isolate and a separate laboratory
    washing assay. Reynolds, Bhunia and Koenen studied heavy-oil-contaminated soil
    collected from a gravel pad near Pump Station 10 on the Trans-Alaska Pipeline.
    They measured petroleum hydrocarbons after transporting the soil to field treatment
    cells at Farmers Loop, Fairbanks.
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
  description: Add the Fairbanks field comparison of petroleum hydrocarbon concentrations
    in bagged heavy-oil soil under nutrient-amended and unamended landfarming.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both existing graphs, their history and the two reviewed soil attestations.
  - Retain approximate and tabulated values at their respective visits, with the final
    null result.
  - Scope results to the sampled field soil and distinguish bag sampling from treatment-cell
    replication.
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- Soil from the heavy-oil site was pooled and mixed. The researchers buried permeable
  bags of that material in landfarm cells with or without added fertilizer and used
  triplicate bags per treatment and sampling time. The report does not identify replicate
  landfarm cells within either treatment.
- The first two dates in Figure 3 are 29 July and 21 September 1995. The report identifies
  the final sample as both 17 September 1996 and day 362, although the printed calendar
  dates are 416 days apart. Figure 3 does not define its error bars. Its caption says
  reduction, while its vertical axis reports concentration.
- The executive-summary table gives an initial heavy-oil concentration of 6,157 mg/kg.
  Table 3 gives 6,072 ± 266 mg/kg by gas chromatography and 11,389 ± 309 mg/kg by
  gravimetry. Both field contrasts compare the two landfarm arms at the same visit.
- The assay quantified extractable petroleum hydrocarbons in bagged soil. The study
  could not distinguish biodegradation from transport and other causes of concentration
  change. The diesel comparison used soil from a different source.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T054509Z-oil-soil-isolate-evidence-source
  relationship: follows_up
```
