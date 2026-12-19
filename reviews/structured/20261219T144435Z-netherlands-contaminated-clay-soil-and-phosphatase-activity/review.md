# Metal additions and phosphatase activity in a Dutch clay soil

- Review: 20261219T144435Z-netherlands-contaminated-clay-soil-and-phosphatase-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T14:41:36.718610Z
- Finished UTC: 2026-12-19T14:44:35.362373Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The investigators measured phosphatase activity six weeks and eighteen months after separate metal additions to Dutch clay. The estimated dose that halved activity fell for cadmium and rose for chromium. The highest chromium dose also lowered soil pH. Scatter prevented estimation of the longer-term nickel and lead responses.

## Scope And Provenance

The graph follows the phosphatase activity of the clay soil treated with one metal at a time under laboratory conditions.

Selection: The Dutch study identifies its clay separately from four other soils. The experimental subsamples received metals in the laboratory. The GOLD organism count concerns the archived habitat vocabulary and is independent of this experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 68482dacf452ed90139a7c39f7febcf2df16a376.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7f389946d7 | data/habitats/terrestrial/contaminated_clay_soil.yaml | generated | contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |

## Scientific And Domain Assessments

### Clay-soil phosphatase response to metal additions over time

evidence: supported. Targets: habitatmech:GOLD.7f389946d7.

Five Dutch soils supplied separate laboratory series. The clay soil contained 60% particles smaller than 2 µm and 40% sand. Its initial pH was 7.5 in water and 6.8 in KCl. Subsamples of this soil received one of six metals or remained untreated. The paper reports triplicate enzyme determinations without specifying independent clay collection sites or treatment-vessel counts. The authors measured whole-soil phosphatase at six weeks and eighteen months. For unamended clay, Table 1 gives 183 and 164 mmol per kilogram dry soil per hour, respectively, as printed. Table 2 gives a separately fitted maximum velocity of 1.582 ± 0.404 in nominally the same units. The publication does not reconcile the scales. The assay measures potential substrate hydrolysis under laboratory conditions. The authors fitted phosphatase activity against the added amount of each metal, using the untreated and low-dose activities to estimate the uninhibited level. In clay, the estimated dose for 50% inhibition by Cd fell from 87.0 at six weeks to 47.2 at eighteen months, in mmol added metal per kilogram dry soil. Table 3 marks this difference between times as significant. For Cr, the estimated dose for 50% phosphatase inhibition rose from 22.5 to 51.0 mmol/kg between six weeks and eighteen months. The authors marked this time comparison as significant. At the largest Cr addition the clay pH in KCl fell from 6.8 to 3.1, so the measured response includes the acidity change. At six weeks and eighteen months, the corresponding fitted doses for 50% inhibition were 43.3 and 43.6 mmol/kg for Cu, and 55.4 and 43.5 mmol/kg for Zn. Neither comparison carries the table’s time-difference marker. At eighteen months, the fitted doses for 10% inhibition by Cd, Cr, Cu and Zn were 7.38, 41.4, 15.1 and 0.55 mmol/kg, respectively. The dose ranges describe the modeled inhibition curve. For Ni and Pb, Table 3 gives six-week doses for 50% inhibition of 111 and 53.9 mmol/kg, respectively. At eighteen months, scatter prevented either model from converging. The longer-term comparison therefore lacks an estimated inhibitory dose for these metals.

## Findings

### F1: The existing contaminated clay graphs lack the Dutch soil phosphatase comparison

minor / open / confirmed; issue key: netherlands-contaminated-clay-soil-and-phosphatase-activity.

The experiments already curated for contaminated clay document petroleum extraction, hydraulic properties and cellulose-degrading enzymes. This study adds phosphatase measurements, separate metal series and endpoints at two times in Dutch clay.

## Recommended Actions And Acceptance Checks

### ACT1

Add the direct clay-soil phosphatase assays, time-specific fitted inhibitory doses, chromium-associated pH change and unresolved long-term fits.

- Verify clay texture and assay replication in Methods and Table 1.
- Compare Table 1 control units with Table 2 fitted kinetics.
- Check the clay rows of Table 3 against its time-comparison and nonconvergence footnotes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_clay_soil.yaml; Native identity and source attestation | supports | The Dutch study identifies its clay separately from four other soils. The experimental subsamples received metals in the laboratory. The GOLD organism count concerns the archived habitat vocabulary and is independent of this experiment. |
| E2 | https://doi.org/10.1007/BF00266485; Methods and Table 1, clay column, p. 236 | supports | Five Dutch soils supplied separate laboratory series. The clay soil contained 60% particles smaller than 2 µm and 40% sand. Its initial pH was 7.5 in water and 6.8 in KCl. Subsamples of this soil received one of six metals or remained untreated. The paper reports triplicate enzyme determinations without specifying independent clay collection sites or treatment-vessel counts. |
| E3 | https://doi.org/10.1007/BF00266485; Table 1 and Results on unamended soil, pp. 236–237, and Table 2 on separately fitted kinetics | supports | The authors measured whole-soil phosphatase at six weeks and eighteen months. For unamended clay, Table 1 gives 183 and 164 mmol per kilogram dry soil per hour, respectively, as printed. Table 2 gives a separately fitted maximum velocity of 1.582 ± 0.404 in nominally the same units. The publication does not reconcile the scales. The assay measures potential substrate hydrolysis under laboratory conditions. |
| E4 | https://doi.org/10.1007/BF00266485; Methods and Table 3, clay Cd row and significance footnote, pp. 236–238 | supports | The authors fitted phosphatase activity against the added amount of each metal, using the untreated and low-dose activities to estimate the uninhibited level. In clay, the estimated dose for 50% inhibition by Cd fell from 87.0 at six weeks to 47.2 at eighteen months, in mmol added metal per kilogram dry soil. Table 3 marks this difference between times as significant. |
| E5 | https://doi.org/10.1007/BF00266485; Methods and Table 3, clay Cr row and significance footnote, pp. 236–238 | supports | For Cr, the estimated dose for 50% phosphatase inhibition rose from 22.5 to 51.0 mmol/kg between six weeks and eighteen months. The authors marked this time comparison as significant. At the largest Cr addition the clay pH in KCl fell from 6.8 to 3.1, so the measured response includes the acidity change. |
| E6 | https://doi.org/10.1007/BF00266485; Table 3, clay Cu and Zn rows and lower bounds of dose ranges, p. 238, and Figure 2d, p. 239 | supports | At six weeks and eighteen months, the corresponding fitted doses for 50% inhibition were 43.3 and 43.6 mmol/kg for Cu, and 55.4 and 43.5 mmol/kg for Zn. Neither comparison carries the table’s time-difference marker. At eighteen months, the fitted doses for 10% inhibition by Cd, Cr, Cu and Zn were 7.38, 41.4, 15.1 and 0.55 mmol/kg, respectively. The dose ranges describe the modeled inhibition curve. |
| E7 | https://doi.org/10.1007/BF00266485; Table 3, clay Ni and Pb rows and code B footnote, p. 238 | supports | For Ni and Pb, Table 3 gives six-week doses for 50% inhibition of 111 and 53.9 mmol/kg, respectively. At eighteen months, scatter prevented either model from converging. The longer-term comparison therefore lacks an estimated inhibitory dose for these metals. |

## Limits And Additional Notes

- The Dutch clay was contaminated in the laboratory. The study describes triplicate analytical measurements, without a count of independently collected clay sites or vessels per treatment.
- The phosphatase assay measures whole-soil activity. Its microbial, root-derived and soil-stabilized enzyme fractions are unresolved. Field phosphorus availability and mineralization flux were unmeasured.
- Table 1 and Table 2 report different numerical scales for measured control activity and separately fitted maximum velocity. Table 3 reports model-derived metal doses and curve ranges. Neither a failed fit nor an unmarked time comparison establishes absence of inhibition.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T144435Z-netherlands-contaminated-clay-soil-and-phosphatase-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Metal additions and phosphatase activity in a Dutch clay soil
started_at: '2026-12-19T14:41:36.718610Z'
finished_at: '2026-12-19T14:44:35.362373Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original printed tables and distinguished direct
    hydrolysis assays and experimental pH measurements from the modeled response curves.
    A second reader verified the clay-specific results and units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The investigators measured phosphatase activity six weeks and eighteen months
  after separate metal additions to Dutch clay. The estimated dose that halved activity
  fell for cadmium and rose for chromium. The highest chromium dose also lowered soil
  pH. Scatter prevented estimation of the longer-term nickel and lead responses.
source:
  git_revision: 68482dacf452ed90139a7c39f7febcf2df16a376
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_clay_soil.yaml
    sha256: 54c3429192d68bb0e8fbac3a92c7ad286f914184ce8b6d8324094792f136c26b
    role: target
  - path: reviews/structured/20261217T121652Z-el-minia-contaminated-clay-soil-enzyme-activity/review.yaml
    sha256: b1e92b29980514c30edb0e608fcec10fe5b454666f17f7e2dc6f0b8a7650a423
    role: context
targets:
- target_id: habitatmech:GOLD.7f389946d7
  label: contaminated clay soil
  path: data/habitats/terrestrial/contaminated_clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
scope:
  description: The graph follows the phosphatase activity of the clay soil treated
    with one metal at a time under laboratory conditions.
  selection: The Dutch study identifies its clay separately from four other soils.
    The experimental subsamples received metals in the laboratory. The GOLD organism
    count concerns the archived habitat vocabulary and is independent of this experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7f389946d7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_clay_soil.yaml
  locator: Native identity and source attestation
  summary: The Dutch study identifies its clay separately from four other soils. The
    experimental subsamples received metals in the laboratory. The GOLD organism count
    concerns the archived habitat vocabulary and is independent of this experiment.
  snapshot_sha256: 54c3429192d68bb0e8fbac3a92c7ad286f914184ce8b6d8324094792f136c26b
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/BF00266485
  locator: Methods and Table 1, clay column, p. 236
  summary: Five Dutch soils supplied separate laboratory series. The clay soil contained
    60% particles smaller than 2 µm and 40% sand. Its initial pH was 7.5 in water
    and 6.8 in KCl. Subsamples of this soil received one of six metals or remained
    untreated. The paper reports triplicate enzyme determinations without specifying
    independent clay collection sites or treatment-vessel counts.
  snapshot_sha256: d0cf89ddf0ae37cc2d5721318465110f037291719beff2fba99e1c29aa5d1ee3
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/BF00266485
  locator: Table 1 and Results on unamended soil, pp. 236–237, and Table 2 on separately
    fitted kinetics
  summary: The authors measured whole-soil phosphatase at six weeks and eighteen months.
    For unamended clay, Table 1 gives 183 and 164 mmol per kilogram dry soil per hour,
    respectively, as printed. Table 2 gives a separately fitted maximum velocity of
    1.582 ± 0.404 in nominally the same units. The publication does not reconcile
    the scales. The assay measures potential substrate hydrolysis under laboratory
    conditions.
  snapshot_sha256: d0cf89ddf0ae37cc2d5721318465110f037291719beff2fba99e1c29aa5d1ee3
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/BF00266485
  locator: Methods and Table 3, clay Cd row and significance footnote, pp. 236–238
  summary: The authors fitted phosphatase activity against the added amount of each
    metal, using the untreated and low-dose activities to estimate the uninhibited
    level. In clay, the estimated dose for 50% inhibition by Cd fell from 87.0 at
    six weeks to 47.2 at eighteen months, in mmol added metal per kilogram dry soil.
    Table 3 marks this difference between times as significant.
  snapshot_sha256: d0cf89ddf0ae37cc2d5721318465110f037291719beff2fba99e1c29aa5d1ee3
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/BF00266485
  locator: Methods and Table 3, clay Cr row and significance footnote, pp. 236–238
  summary: For Cr, the estimated dose for 50% phosphatase inhibition rose from 22.5
    to 51.0 mmol/kg between six weeks and eighteen months. The authors marked this
    time comparison as significant. At the largest Cr addition the clay pH in KCl
    fell from 6.8 to 3.1, so the measured response includes the acidity change.
  snapshot_sha256: d0cf89ddf0ae37cc2d5721318465110f037291719beff2fba99e1c29aa5d1ee3
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/BF00266485
  locator: Table 3, clay Cu and Zn rows and lower bounds of dose ranges, p. 238, and
    Figure 2d, p. 239
  summary: At six weeks and eighteen months, the corresponding fitted doses for 50%
    inhibition were 43.3 and 43.6 mmol/kg for Cu, and 55.4 and 43.5 mmol/kg for Zn.
    Neither comparison carries the table’s time-difference marker. At eighteen months,
    the fitted doses for 10% inhibition by Cd, Cr, Cu and Zn were 7.38, 41.4, 15.1
    and 0.55 mmol/kg, respectively. The dose ranges describe the modeled inhibition
    curve.
  snapshot_sha256: d0cf89ddf0ae37cc2d5721318465110f037291719beff2fba99e1c29aa5d1ee3
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/BF00266485
  locator: Table 3, clay Ni and Pb rows and code B footnote, p. 238
  summary: For Ni and Pb, Table 3 gives six-week doses for 50% inhibition of 111 and
    53.9 mmol/kg, respectively. At eighteen months, scatter prevented either model
    from converging. The longer-term comparison therefore lacks an estimated inhibitory
    dose for these metals.
  snapshot_sha256: d0cf89ddf0ae37cc2d5721318465110f037291719beff2fba99e1c29aa5d1ee3
  accessed_at: '2026-12-19T14:44:35.362373Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dutch-clay-phosphatase/.temp/netherlands-contaminated-clay-soil-and-phosphatase-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dutch-clay-phosphatase/.temp/netherlands-contaminated-clay-soil-and-phosphatase-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dutch-clay-phosphatase/.temp/netherlands-contaminated-clay-soil-and-phosphatase-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Clay-soil phosphatase response to metal additions over time
  outcome: supported
  summary: Five Dutch soils supplied separate laboratory series. The clay soil contained
    60% particles smaller than 2 µm and 40% sand. Its initial pH was 7.5 in water
    and 6.8 in KCl. Subsamples of this soil received one of six metals or remained
    untreated. The paper reports triplicate enzyme determinations without specifying
    independent clay collection sites or treatment-vessel counts. The authors measured
    whole-soil phosphatase at six weeks and eighteen months. For unamended clay, Table
    1 gives 183 and 164 mmol per kilogram dry soil per hour, respectively, as printed.
    Table 2 gives a separately fitted maximum velocity of 1.582 ± 0.404 in nominally
    the same units. The publication does not reconcile the scales. The assay measures
    potential substrate hydrolysis under laboratory conditions. The authors fitted
    phosphatase activity against the added amount of each metal, using the untreated
    and low-dose activities to estimate the uninhibited level. In clay, the estimated
    dose for 50% inhibition by Cd fell from 87.0 at six weeks to 47.2 at eighteen
    months, in mmol added metal per kilogram dry soil. Table 3 marks this difference
    between times as significant. For Cr, the estimated dose for 50% phosphatase inhibition
    rose from 22.5 to 51.0 mmol/kg between six weeks and eighteen months. The authors
    marked this time comparison as significant. At the largest Cr addition the clay
    pH in KCl fell from 6.8 to 3.1, so the measured response includes the acidity
    change. At six weeks and eighteen months, the corresponding fitted doses for 50%
    inhibition were 43.3 and 43.6 mmol/kg for Cu, and 55.4 and 43.5 mmol/kg for Zn.
    Neither comparison carries the table’s time-difference marker. At eighteen months,
    the fitted doses for 10% inhibition by Cd, Cr, Cu and Zn were 7.38, 41.4, 15.1
    and 0.55 mmol/kg, respectively. The dose ranges describe the modeled inhibition
    curve. For Ni and Pb, Table 3 gives six-week doses for 50% inhibition of 111 and
    53.9 mmol/kg, respectively. At eighteen months, scatter prevented either model
    from converging. The longer-term comparison therefore lacks an estimated inhibitory
    dose for these metals.
  target_ids:
  - habitatmech:GOLD.7f389946d7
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
  issue_key: netherlands-contaminated-clay-soil-and-phosphatase-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing contaminated clay graphs lack the Dutch soil phosphatase comparison
  description: The experiments already curated for contaminated clay document petroleum
    extraction, hydraulic properties and cellulose-degrading enzymes. This study adds
    phosphatase measurements, separate metal series and endpoints at two times in
    Dutch clay.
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
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the direct clay-soil phosphatase assays, time-specific fitted inhibitory
    doses, chromium-associated pH change and unresolved long-term fits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify clay texture and assay replication in Methods and Table 1.
  - Compare Table 1 control units with Table 2 fitted kinetics.
  - Check the clay rows of Table 3 against its time-comparison and nonconvergence
    footnotes.
  target_ids:
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
limitations:
- The Dutch clay was contaminated in the laboratory. The study describes triplicate
  analytical measurements, without a count of independently collected clay sites or
  vessels per treatment.
- The phosphatase assay measures whole-soil activity. Its microbial, root-derived
  and soil-stabilized enzyme fractions are unresolved. Field phosphorus availability
  and mineralization flux were unmeasured.
- Table 1 and Table 2 report different numerical scales for measured control activity
  and separately fitted maximum velocity. Table 3 reports model-derived metal doses
  and curve ranges. Neither a failed fit nor an unmarked time comparison establishes
  absence of inhibition.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T121652Z-el-minia-contaminated-clay-soil-enzyme-activity
  relationship: The preceding review covers cobalt addition and cellulose-degrading
    enzyme activity in Egyptian clay.
```
