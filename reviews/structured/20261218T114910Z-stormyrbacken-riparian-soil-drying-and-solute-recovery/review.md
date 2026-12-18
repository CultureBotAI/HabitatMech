# Drying and rewetting altered dissolved organic carbon and sulfate in Stormyrbäcken riparian soil

- Review: 20261218T114910Z-stormyrbacken-riparian-soil-drying-and-solute-recovery
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:45:58.105772Z
- Finished UTC: 2026-12-18T11:49:10.921293Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After rewetting, previously dried riparian soil cores initially had lower porewater DOC and higher sulfate than cores kept at field moisture. The DOC difference reversed later, while sulfate returned to pre-drought levels. Ammonium showed no detectable treatment effect.

## Scope And Provenance

In November 2022 the researchers collected intact 23–26 cm cores from saturated soil about 5 m from Stormyrbäcken, a headwater stream in the Krycklan catchment, Sweden. They removed moss and fresh litter before coring. The sampled soil consisted mainly of the decomposed organic Oa horizon, with a shallower Oe layer. All cores came from one 3 × 3 m area.

Selection: The frozen GOLD path describes riparian zone soil and combines two uncounted ecosystem nodes. Independently, the study identified and sampled organic soil five metres from Stormyrbäcken. The three earlier graphs cover Shatto Ditch nitrogen assays, Oregon grazing histories and Bear Creek infiltration.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6b1dea54805e8459b4c7719874111023eb71082b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e87336ed95 | data/habitats/terrestrial/riparian_zone.yaml | generated | riparian zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |

## Scientific And Domain Assessments

### Direct physical manipulation of riparian soil water and measured soil-solution responses

evidence: supported. Targets: habitatmech:GOLD.e87336ed95.

Fifteen randomly selected cores were divided into three groups of five. Dry cores lost 75 ± 3% of their original water mass in 43 days, semi-dry cores lost 36 ± 1% in 14 days, and controls were kept at their initial field moisture. Water was then replaced to the original core weight. The researchers repeatedly sampled porewater on eight dates over 57 days. Duration and extent of drying varied together. On day 1 after rewetting, soil-solution DOC concentrations were 44 mg C/L in the dry group and 47 mg C/L in the semi-dry group. Both were lower than the field-moist controls (adjusted P &lt; 0.05). By day 9 the dried groups were comparable to the controls. These concentrations describe water within the experimental soil cores. From day 34, DOC was higher in the two rewet groups than in field-moist controls (adjusted P &lt; 0.01). Figure 1 shows day-57 medians of about 140 mg C/L (dry), 146 mg C/L (semi-dry), and 90 mg C/L (control), with five cores per group. The dry and semi-dry groups did not differ significantly at any date. Controls showed no significant time effect across the experiment. Pre-drought porewater sulfate was below 1.2 mg/L in all three groups. Three days after rewetting, it averaged 21 mg sulfate/L in dry cores and 17 mg/L in semi-dry cores. Both were elevated relative to controls during the first nine days (adjusted P &lt; 0.001). Values were comparable to pre-drought levels by day 21 (adjusted P &gt; 0.05), while controls stayed low. Ammonium in soil solution gradually increased across the experiment in all groups. No sampling date showed a significant treatment effect on ammonium concentration. Section 3.2 gives a pooled mean of 3.5 mg/L (SD 1.8) in its account of post-rewetting observations. These observations do not measure an ammonium-production rate.

## Findings

### F1: The riparian soil record lacks the measured reversal in its porewater carbon response following drought

minor / open / confirmed; issue key: stormyrbacken-riparian-soil-drying-and-solute-recovery.

After rewetting, previously dried riparian soil cores initially had lower porewater DOC and higher sulfate than cores kept at field moisture. The DOC difference reversed later, while sulfate returned to pre-drought levels. Ammonium showed no detectable treatment effect.

## Recommended Actions And Acceptance Checks

### ACT1

Append the controlled riparian soil drying and rewetting results for porewater carbon, sulfate and ammonium.

- Confirm study material, five cores per treatment, drought duration and moisture denominator.
- Verify the timing and direction of DOC and sulfate and preserve the ammonium null.
- Validate the regenerated record and the three existing graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_zone.yaml; Native source and three preceding graphs | supports | The frozen GOLD path describes riparian zone soil and combines two uncounted ecosystem nodes. Independently, the study identified and sampled organic soil five metres from Stormyrbäcken. The three earlier graphs cover Shatto Ditch nitrogen assays, Oregon grazing histories and Bear Creek infiltration. |
| E2 | DOI:10.1016/j.soilbio.2025.110012; §§2.1–2.4; Table 2; field collection, core allocation, drying/rewetting and porewater assay | supports | In November 2022 the researchers collected intact 23–26 cm cores from saturated soil about 5 m from Stormyrbäcken, a headwater stream in the Krycklan catchment, Sweden. They removed moss and fresh litter before coring. The sampled soil consisted mainly of the decomposed organic Oa horizon, with a shallower Oe layer. All cores came from one 3 × 3 m area. Fifteen randomly selected cores were divided into three groups of five. Dry cores lost 75 ± 3% of their original water mass in 43 days, semi-dry cores lost 36 ± 1% in 14 days, and controls were kept at their initial field moisture. Water was then replaced to the original core weight. The researchers repeatedly sampled porewater on eight dates over 57 days. Duration and extent of drying varied together. |
| E3 | DOI:10.1016/j.soilbio.2025.110012; Original Figures 1 and 2a and Results §§3.1–3.2 | supports | On day 1 after rewetting, soil-solution DOC concentrations were 44 mg C/L in the dry group and 47 mg C/L in the semi-dry group. Both were lower than the field-moist controls (adjusted P &lt; 0.05). By day 9 the dried groups were comparable to the controls. These concentrations describe water within the experimental soil cores. From day 34, DOC was higher in the two rewet groups than in field-moist controls (adjusted P &lt; 0.01). Figure 1 shows day-57 medians of about 140 mg C/L (dry), 146 mg C/L (semi-dry), and 90 mg C/L (control), with five cores per group. The dry and semi-dry groups did not differ significantly at any date. Controls showed no significant time effect across the experiment. Pre-drought porewater sulfate was below 1.2 mg/L in all three groups. Three days after rewetting, it averaged 21 mg sulfate/L in dry cores and 17 mg/L in semi-dry cores. Both were elevated relative to controls during the first nine days (adjusted P &lt; 0.001). Values were comparable to pre-drought levels by day 21 (adjusted P &gt; 0.05), while controls stayed low. |
| E4 | DOI:10.1016/j.soilbio.2025.110012; Results §3.2, dissolved inorganic nitrogen | supports | Ammonium in soil solution gradually increased across the experiment in all groups. No sampling date showed a significant treatment effect on ammonium concentration. Section 3.2 gives a pooled mean of 3.5 mg/L (SD 1.8) in its account of post-rewetting observations. These observations do not measure an ammonium-production rate. |
| E5 | reviews/structured/20261218T052229Z-shatto-riparian-soil-water-and-nitrogen-assays/review.yaml; F1, Shatto Ditch base-flow soil assay | supports | The frozen GOLD path describes riparian zone soil and combines two uncounted ecosystem nodes. Independently, the study identified and sampled organic soil five metres from Stormyrbäcken. The three earlier graphs cover Shatto Ditch nitrogen assays, Oregon grazing histories and Bear Creek infiltration. |

## Limits And Additional Notes

- The cores replicated the laboratory treatments within one streamside sampling area. Soil porewater solute concentration and export to a stream have different denominators. Sulfate and DOC changed together, but the experiment did not independently manipulate sulfate or measure downstream DOC export.
- The authors state that the 15 cores were selected randomly and divided equally among the treatments. The reported Methods do not separately specify random treatment allocation. Repeated sampling dates are not additional replicates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T114910Z-stormyrbacken-riparian-soil-drying-and-solute-recovery
kind: record
repository: CultureBotAI/HabitatMech
title: Drying and rewetting altered dissolved organic carbon and sulfate in Stormyrbäcken
  riparian soil
started_at: '2026-12-18T11:45:58.105772Z'
finished_at: '2026-12-18T11:49:10.921293Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original manuscript and checked the porewater sampling
    design, numerical text and figure medians for the three time courses.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After rewetting, previously dried riparian soil cores initially had lower
  porewater DOC and higher sulfate than cores kept at field moisture. The DOC difference
  reversed later, while sulfate returned to pre-drought levels. Ammonium showed no
  detectable treatment effect.
source:
  git_revision: 6b1dea54805e8459b4c7719874111023eb71082b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 9b7ed05cab0a0c63f528de879cf281a5bca17a80f96aaeaee9e863030ddf531f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T052229Z-shatto-riparian-soil-water-and-nitrogen-assays/review.yaml
    sha256: 46fcbbeea253621282a689ecbf007917e59486a3a111b9690d12eea7634f1794
    role: context
targets:
- target_id: habitatmech:GOLD.e87336ed95
  label: riparian zone soil
  path: data/habitats/terrestrial/riparian_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
scope:
  description: In November 2022 the researchers collected intact 23–26 cm cores from
    saturated soil about 5 m from Stormyrbäcken, a headwater stream in the Krycklan
    catchment, Sweden. They removed moss and fresh litter before coring. The sampled
    soil consisted mainly of the decomposed organic Oa horizon, with a shallower Oe
    layer. All cores came from one 3 × 3 m area.
  selection: The frozen GOLD path describes riparian zone soil and combines two uncounted
    ecosystem nodes. Independently, the study identified and sampled organic soil
    five metres from Stormyrbäcken. The three earlier graphs cover Shatto Ditch nitrogen
    assays, Oregon grazing histories and Bear Creek infiltration.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e87336ed95
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_zone.yaml
  locator: Native source and three preceding graphs
  summary: The frozen GOLD path describes riparian zone soil and combines two uncounted
    ecosystem nodes. Independently, the study identified and sampled organic soil
    five metres from Stormyrbäcken. The three earlier graphs cover Shatto Ditch nitrogen
    assays, Oregon grazing histories and Bear Creek infiltration.
  snapshot_sha256: 9b7ed05cab0a0c63f528de879cf281a5bca17a80f96aaeaee9e863030ddf531f
  accessed_at: '2026-12-18T11:49:10.921293Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.110012
  locator: §§2.1–2.4; Table 2; field collection, core allocation, drying/rewetting
    and porewater assay
  summary: In November 2022 the researchers collected intact 23–26 cm cores from saturated
    soil about 5 m from Stormyrbäcken, a headwater stream in the Krycklan catchment,
    Sweden. They removed moss and fresh litter before coring. The sampled soil consisted
    mainly of the decomposed organic Oa horizon, with a shallower Oe layer. All cores
    came from one 3 × 3 m area. Fifteen randomly selected cores were divided into
    three groups of five. Dry cores lost 75 ± 3% of their original water mass in 43
    days, semi-dry cores lost 36 ± 1% in 14 days, and controls were kept at their
    initial field moisture. Water was then replaced to the original core weight. The
    researchers repeatedly sampled porewater on eight dates over 57 days. Duration
    and extent of drying varied together.
  snapshot_sha256: 2bd2bcf2fcdfd5de77cc538462f5b9600681d167e517ea6f4ea8f0fd00bc115c
  accessed_at: '2026-12-18T11:49:10.921293Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.110012
  locator: Original Figures 1 and 2a and Results §§3.1–3.2
  summary: On day 1 after rewetting, soil-solution DOC concentrations were 44 mg C/L
    in the dry group and 47 mg C/L in the semi-dry group. Both were lower than the
    field-moist controls (adjusted P < 0.05). By day 9 the dried groups were comparable
    to the controls. These concentrations describe water within the experimental soil
    cores. From day 34, DOC was higher in the two rewet groups than in field-moist
    controls (adjusted P < 0.01). Figure 1 shows day-57 medians of about 140 mg C/L
    (dry), 146 mg C/L (semi-dry), and 90 mg C/L (control), with five cores per group.
    The dry and semi-dry groups did not differ significantly at any date. Controls
    showed no significant time effect across the experiment. Pre-drought porewater
    sulfate was below 1.2 mg/L in all three groups. Three days after rewetting, it
    averaged 21 mg sulfate/L in dry cores and 17 mg/L in semi-dry cores. Both were
    elevated relative to controls during the first nine days (adjusted P < 0.001).
    Values were comparable to pre-drought levels by day 21 (adjusted P > 0.05), while
    controls stayed low.
  snapshot_sha256: cc748e1b650dbe2f5a8154751b256a88d36149f1810afa3acff5a25a3a3a87fa
  accessed_at: '2026-12-18T11:49:10.921293Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2025.110012
  locator: Results §3.2, dissolved inorganic nitrogen
  summary: Ammonium in soil solution gradually increased across the experiment in
    all groups. No sampling date showed a significant treatment effect on ammonium
    concentration. Section 3.2 gives a pooled mean of 3.5 mg/L (SD 1.8) in its account
    of post-rewetting observations. These observations do not measure an ammonium-production
    rate.
  snapshot_sha256: 2bd2bcf2fcdfd5de77cc538462f5b9600681d167e517ea6f4ea8f0fd00bc115c
  accessed_at: '2026-12-18T11:49:10.921293Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T052229Z-shatto-riparian-soil-water-and-nitrogen-assays/review.yaml
  locator: F1, Shatto Ditch base-flow soil assay
  summary: The frozen GOLD path describes riparian zone soil and combines two uncounted
    ecosystem nodes. Independently, the study identified and sampled organic soil
    five metres from Stormyrbäcken. The three earlier graphs cover Shatto Ditch nitrogen
    assays, Oregon grazing histories and Bear Creek infiltration.
  snapshot_sha256: 46fcbbeea253621282a689ecbf007917e59486a3a111b9690d12eea7634f1794
  accessed_at: '2026-12-18T11:49:10.921293Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riparian_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/stormyrbacken-riparian-soil-drying-and-solute-recovery/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/stormyrbacken-riparian-soil-drying-and-solute-recovery/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/stormyrbacken-riparian-soil-drying-and-solute-recovery/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Direct physical manipulation of riparian soil water and measured soil-solution
    responses
  outcome: supported
  summary: Fifteen randomly selected cores were divided into three groups of five.
    Dry cores lost 75 ± 3% of their original water mass in 43 days, semi-dry cores
    lost 36 ± 1% in 14 days, and controls were kept at their initial field moisture.
    Water was then replaced to the original core weight. The researchers repeatedly
    sampled porewater on eight dates over 57 days. Duration and extent of drying varied
    together. On day 1 after rewetting, soil-solution DOC concentrations were 44 mg
    C/L in the dry group and 47 mg C/L in the semi-dry group. Both were lower than
    the field-moist controls (adjusted P < 0.05). By day 9 the dried groups were comparable
    to the controls. These concentrations describe water within the experimental soil
    cores. From day 34, DOC was higher in the two rewet groups than in field-moist
    controls (adjusted P < 0.01). Figure 1 shows day-57 medians of about 140 mg C/L
    (dry), 146 mg C/L (semi-dry), and 90 mg C/L (control), with five cores per group.
    The dry and semi-dry groups did not differ significantly at any date. Controls
    showed no significant time effect across the experiment. Pre-drought porewater
    sulfate was below 1.2 mg/L in all three groups. Three days after rewetting, it
    averaged 21 mg sulfate/L in dry cores and 17 mg/L in semi-dry cores. Both were
    elevated relative to controls during the first nine days (adjusted P < 0.001).
    Values were comparable to pre-drought levels by day 21 (adjusted P > 0.05), while
    controls stayed low. Ammonium in soil solution gradually increased across the
    experiment in all groups. No sampling date showed a significant treatment effect
    on ammonium concentration. Section 3.2 gives a pooled mean of 3.5 mg/L (SD 1.8)
    in its account of post-rewetting observations. These observations do not measure
    an ammonium-production rate.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: stormyrbacken-riparian-soil-drying-and-solute-recovery
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The riparian soil record lacks the measured reversal in its porewater carbon
    response following drought
  description: After rewetting, previously dried riparian soil cores initially had
    lower porewater DOC and higher sulfate than cores kept at field moisture. The
    DOC difference reversed later, while sulfate returned to pre-drought levels. Ammonium
    showed no detectable treatment effect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the controlled riparian soil drying and rewetting results for
    porewater carbon, sulfate and ammonium.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm study material, five cores per treatment, drought duration and moisture
    denominator.
  - Verify the timing and direction of DOC and sulfate and preserve the ammonium null.
  - Validate the regenerated record and the three existing graphs.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
limitations:
- The cores replicated the laboratory treatments within one streamside sampling area.
  Soil porewater solute concentration and export to a stream have different denominators.
  Sulfate and DOC changed together, but the experiment did not independently manipulate
  sulfate or measure downstream DOC export.
- The authors state that the 15 cores were selected randomly and divided equally among
  the treatments. The reported Methods do not separately specify random treatment
  allocation. Repeated sampling dates are not additional replicates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T052229Z-shatto-riparian-soil-water-and-nitrogen-assays
  relationship: The Shatto Ditch study used a different floodplain soil and nitrogen
    assay. It does not supply the Swedish porewater observations.
```
