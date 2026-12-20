# Natural radiocarbon in microbial lipids of petroleum-contaminated Sarnia landfarm soil

- Review: 20261220T074201Z-sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T07:39:51.153701Z
- Finished UTC: 2026-12-20T07:42:01.272321Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Selected microbial lipids had markedly depleted natural radiocarbon in the oil-contaminated landfarm soil. The investigators used isotopic mass balance to estimate the proportion of lipid carbon derived from petroleum.

## Scope And Provenance

Field microbial phospholipid carbon composition and natural isotope-based source attribution in Sarnia landfarm soil.

Selection: The investigators identify petroleum-impacted landfarm soil, and supplementary Table S1 documents petroleum hydrocarbon concentrations in this material. The uncontaminated reference came from a separate nearby soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5b71b21cf9ba0cba816db7ae1e4933801b96a27b.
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

### What natural carbon isotope composition did microbial lipids have in Sarnia landfarm soil, and what do the measured isotope ratios establish about their carbon sources?

evidence: supported. Targets: ENVO:00002875.

Selected microbial lipids had markedly depleted natural radiocarbon in the oil-contaminated landfarm soil. The investigators used isotopic mass balance to estimate the proportion of lipid carbon derived from petroleum.

## Findings

### F1: The existing soil studies lack the distribution of measured radiocarbon in microbial phospholipids and estimate of petroleum-derived lipid carbon at Sarnia.

minor / open / confirmed; issue key: sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids.

Selected microbial lipids had markedly depleted natural radiocarbon in the oil-contaminated landfarm soil. The investigators used isotopic mass balance to estimate the proportion of lipid carbon derived from petroleum.

## Recommended Actions And Acceptance Checks

### ACT1

Add field microbial lipid radiocarbon measurements alongside five earlier soil studies.

- Verify oil-contaminated field material in Table S1.
- Check the measured lipid isotope values against the distinct relative abundances in Table S2.
- Distinguish isotope mixing estimates from petroleum removal, field flux and treatment effects.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Native identity and source attestation | supports | The investigators identify petroleum-impacted landfarm soil, and supplementary Table S1 documents petroleum hydrocarbon concentrations in this material. The uncontaminated reference came from a separate nearby soil. |
| E2 | https://doi.org/10.1021/es9029717; Original study abstract and supplement Table S1; site properties adapted from Gurska et al. (2009, DOI 10.1021/es801540h). | supports | The investigators sampled petroleum-contaminated landfarm soil in Sarnia, Ontario, and used nearby uncontaminated soil for comparison. Table S1 reports baseline petroleum hydrocarbons of 129.3 ± 7.78 g per kg with n ≥ 5. These values describe the oil-bearing field material. Its sample count applies to the baseline petroleum measurement, and the independent plot count for the isotope measurements was not stated in the available paper abstract or supplement. |
| E3 | https://doi.org/10.1021/es9029717; Published abstract, compound-specific natural lipid radiocarbon; supplementary Table S2 identifies the measured samples. | supports | Natural-abundance Δ¹⁴C in selected microbial phospholipid fatty acids from contaminated field soil ranged from −897 to −793‰. Table S2 marks the lipids selected for radiocarbon in the BRF+ and nearby uncontaminated columns. These values give the isotope composition of lipid carbon, without addition of an isotope tracer. The range spans measured lipid samples; compounds and analytical repetitions do not supply independent field plots. |
| E4 | https://doi.org/10.1021/es9029717; Published abstract, microbial lipid and total organic carbon measurements in the nearby reference soil. | supports | The nearby uncontaminated soil yielded microbial lipid Δ¹⁴C from −147 to +36‰ and bulk soil organic carbon Δ¹⁴C of −148‰. The microbial lipid range is more modern than the contaminated-site range. This is an observational field comparison. The soil locations and management histories were not independently assigned. |
| E5 | https://doi.org/10.1021/es9029717; Published abstract, two-source isotopic mass balance. | supports | The authors’ isotopic mass balance attributed more than 80% of carbon in the selected microbial lipids to petroleum and at most 20% to more modern carbon. The fossil petroleum endmember was −1000‰. The estimated fraction depends on the source mixture. Its denominator is carbon in measured lipids. It does not quantify the fraction of site petroleum removed, a controlled treatment effect or an in situ rate. |
| E6 | https://doi.org/10.1021/es9029717; Original supplementary Table S2, p. 4, branched C15:0 lipid shares and boldface footnote. | supports | Table S2 reports branched i-C15:0 and a-C15:0 at 8 and 6 mol %, respectively, in contaminated BRF+ soil, and 4 and 3 mol % in nearby uncontaminated soil. Those numbers describe relative shares of the lipid distribution. The bold type marks lipids selected for radiocarbon analysis. Table S2 gives neither individual Δ¹⁴C values nor an independent field replicate count. |

## Limits And Additional Notes

- There is one contaminated field site and one nearby reference. The original abstract and supplement give no independent field-plot sample count for the isotope ranges.
- The study measured natural-abundance radiocarbon in selected lipids. There was no added isotope and no resolved per-organism transformation rate.
- Petroleum source attribution depends on isotope mixing assumptions. The estimate is a share of lipid carbon.
- Table S2 reports relative lipid abundances for four conditions. Only the indicated lipids in two columns were measured for radiocarbon.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T074201Z-sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Natural radiocarbon in microbial lipids of petroleum-contaminated Sarnia landfarm
  soil
started_at: '2026-12-20T07:39:51.153701Z'
finished_at: '2026-12-20T07:42:01.272321Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the investigators’ original radiocarbon results and
    source estimate against ACS supplementary Tables S1 and S2 and an independent
    source reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Selected microbial lipids had markedly depleted natural radiocarbon in the
  oil-contaminated landfarm soil. The investigators used isotopic mass balance to
  estimate the proportion of lipid carbon derived from petroleum.
source:
  git_revision: 5b71b21cf9ba0cba816db7ae1e4933801b96a27b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: 3d73fece707dc462d53210527082403a8eedcf986e7dac325c81c1e7b7497fad
    role: target
  - path: reviews/structured/20261219T020609Z-stubaier-glacier-oil-contaminated-soil-activity/review.yaml
    sha256: 4808390641e3f4439a7ec706a21ebc172b381d690869cccf08cd098cbe8b7781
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
  description: Field microbial phospholipid carbon composition and natural isotope-based
    source attribution in Sarnia landfarm soil.
  selection: The investigators identify petroleum-impacted landfarm soil, and supplementary
    Table S1 documents petroleum hydrocarbon concentrations in this material. The
    uncontaminated reference came from a separate nearby soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Native identity and source attestation
  summary: The investigators identify petroleum-impacted landfarm soil, and supplementary
    Table S1 documents petroleum hydrocarbon concentrations in this material. The
    uncontaminated reference came from a separate nearby soil.
  snapshot_sha256: 3d73fece707dc462d53210527082403a8eedcf986e7dac325c81c1e7b7497fad
  accessed_at: '2026-12-20T07:42:01.272321Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1021/es9029717
  locator: Original study abstract and supplement Table S1; site properties adapted
    from Gurska et al. (2009, DOI 10.1021/es801540h).
  summary: The investigators sampled petroleum-contaminated landfarm soil in Sarnia,
    Ontario, and used nearby uncontaminated soil for comparison. Table S1 reports
    baseline petroleum hydrocarbons of 129.3 ± 7.78 g per kg with n ≥ 5. These values
    describe the oil-bearing field material. Its sample count applies to the baseline
    petroleum measurement, and the independent plot count for the isotope measurements
    was not stated in the available paper abstract or supplement.
  snapshot_sha256: 949d8f18b5bdeb2fdebd3b392479513ebe364fe43ed511dc26842c0438020179
  accessed_at: '2026-12-20T07:42:01.272321Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1021/es9029717
  locator: Published abstract, compound-specific natural lipid radiocarbon; supplementary
    Table S2 identifies the measured samples.
  summary: Natural-abundance Δ¹⁴C in selected microbial phospholipid fatty acids from
    contaminated field soil ranged from −897 to −793‰. Table S2 marks the lipids selected
    for radiocarbon in the BRF+ and nearby uncontaminated columns. These values give
    the isotope composition of lipid carbon, without addition of an isotope tracer.
    The range spans measured lipid samples; compounds and analytical repetitions do
    not supply independent field plots.
  snapshot_sha256: d1eeca51bf46a01d70be7aae9f5c567942837497080bd5f9c95bea624fb86ea7
  accessed_at: '2026-12-20T07:42:01.272321Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1021/es9029717
  locator: Published abstract, microbial lipid and total organic carbon measurements
    in the nearby reference soil.
  summary: The nearby uncontaminated soil yielded microbial lipid Δ¹⁴C from −147 to
    +36‰ and bulk soil organic carbon Δ¹⁴C of −148‰. The microbial lipid range is
    more modern than the contaminated-site range. This is an observational field comparison.
    The soil locations and management histories were not independently assigned.
  snapshot_sha256: d1eeca51bf46a01d70be7aae9f5c567942837497080bd5f9c95bea624fb86ea7
  accessed_at: '2026-12-20T07:42:01.272321Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1021/es9029717
  locator: Published abstract, two-source isotopic mass balance.
  summary: The authors’ isotopic mass balance attributed more than 80% of carbon in
    the selected microbial lipids to petroleum and at most 20% to more modern carbon.
    The fossil petroleum endmember was −1000‰. The estimated fraction depends on the
    source mixture. Its denominator is carbon in measured lipids. It does not quantify
    the fraction of site petroleum removed, a controlled treatment effect or an in
    situ rate.
  snapshot_sha256: d1eeca51bf46a01d70be7aae9f5c567942837497080bd5f9c95bea624fb86ea7
  accessed_at: '2026-12-20T07:42:01.272321Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1021/es9029717
  locator: Original supplementary Table S2, p. 4, branched C15:0 lipid shares and
    boldface footnote.
  summary: Table S2 reports branched i-C15:0 and a-C15:0 at 8 and 6 mol %, respectively,
    in contaminated BRF+ soil, and 4 and 3 mol % in nearby uncontaminated soil. Those
    numbers describe relative shares of the lipid distribution. The bold type marks
    lipids selected for radiocarbon analysis. Table S2 gives neither individual Δ¹⁴C
    values nor an independent field replicate count.
  snapshot_sha256: 949d8f18b5bdeb2fdebd3b392479513ebe364fe43ed511dc26842c0438020179
  accessed_at: '2026-12-20T07:42:01.272321Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids/projected.tsv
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
  topic: What natural carbon isotope composition did microbial lipids have in Sarnia
    landfarm soil, and what do the measured isotope ratios establish about their carbon
    sources?
  outcome: supported
  summary: Selected microbial lipids had markedly depleted natural radiocarbon in
    the oil-contaminated landfarm soil. The investigators used isotopic mass balance
    to estimate the proportion of lipid carbon derived from petroleum.
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: sarnia-landfarm-soil-and-petroleum-carbon-in-microbial-lipids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing soil studies lack the distribution of measured radiocarbon in
    microbial phospholipids and estimate of petroleum-derived lipid carbon at Sarnia.
  description: Selected microbial lipids had markedly depleted natural radiocarbon
    in the oil-contaminated landfarm soil. The investigators used isotopic mass balance
    to estimate the proportion of lipid carbon derived from petroleum.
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
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field microbial lipid radiocarbon measurements alongside five earlier
    soil studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify oil-contaminated field material in Table S1.
  - Check the measured lipid isotope values against the distinct relative abundances
    in Table S2.
  - Distinguish isotope mixing estimates from petroleum removal, field flux and treatment
    effects.
  target_ids:
  - ENVO:00002875
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative study graph
limitations:
- There is one contaminated field site and one nearby reference. The original abstract
  and supplement give no independent field-plot sample count for the isotope ranges.
- The study measured natural-abundance radiocarbon in selected lipids. There was no
  added isotope and no resolved per-organism transformation rate.
- Petroleum source attribution depends on isotope mixing assumptions. The estimate
  is a share of lipid carbon.
- Table S2 reports relative lipid abundances for four conditions. Only the indicated
  lipids in two columns were measured for radiocarbon.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T020609Z-stubaier-glacier-oil-contaminated-soil-activity
  relationship: follows_up
```
