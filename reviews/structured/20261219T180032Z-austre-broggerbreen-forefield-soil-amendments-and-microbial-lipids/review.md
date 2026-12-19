# Microbial phospholipid pool and composition after amendments in Austre Brøggerbreen mineral soils

- Review: 20261219T180032Z-austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:59:04.433553Z
- Finished UTC: 2026-12-19T18:00:32.226295Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The nutrient amendments changed respiration in these soils. The total phospholipid fatty acid (PLFA) pool showed no detectable difference among the four treatments in either mineral soil. Combined carbon and nitrogen addition increased the relative abundance of unsaturated fatty acids on day 15 in early-stage soil and on day 10 in late-stage mineral soil.

## Scope And Provenance

Controlled amendment contrasts in mineral-soil portions from two field sites in a Svalbard glacier forefield.

Selection: The forefield soil record already includes the same experiment on soil respiration. The original places both mineral soils in the named forefield.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1f622716af3356cdb34606a99efcfcf99cb9d686.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c5545d6102 | data/habitats/terrestrial/forefield_soil.yaml | generated | proglacial forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c5545d6102 | The native validation passed. |

## Scientific And Domain Assessments

### Did the nutrient amendments change the total microbial lipid pool or its relative composition?

evidence: concern. Targets: habitatmech:GOLD.c5545d6102.

Yoshitake et al. sampled five points at each of two sites in the Austre Brøggerbreen forefield, Svalbard. The upper 5 cm of mineral soil came from beneath the surface crust at the early site E and beneath the organic horizon at the later site L. The treatments were assigned to portions of collected soil. Figure 2 reports means and SE for five respiration portions, and Figure 3 reports means and SE for three lipid portions per treatment and time. Each stage is represented by one field site. The nutrient amendments changed respiration in these soils. The total phospholipid fatty acid (PLFA) pool showed no detectable difference among the four treatments in either mineral soil. Combined carbon and nitrogen addition increased the relative abundance of unsaturated fatty acids on day 15 in early-stage soil and on day 10 in late-stage mineral soil. Yoshitake et al., Figure 3a and Results, pp. 26–27. The early-site mineral soil showed no detected difference in total phospholipid fatty acids among water control, carbon, nitrogen and combined carbon plus nitrogen on days 2, 10 or 15 (Tukey–Kramer, P&gt;0.05). In that order the day-15 means read approximately 35, 30, 30 and 33 nmol/g dry soil. Bars are means ± SE of three soil portions. The day-2 control mean reported in the text was 31 nmol/g. This is a biomass indicator. Yoshitake et al., Figure 3b and Results, pp. 26–27. None of the four treatments differed significantly in late-site mineral soil total PLFA on days 2, 10 or 15 (Tukey–Kramer, P&gt;0.05). At day 15 the water control, carbon, nitrogen and combined treatments read approximately 210, 250, 210 and 245 nmol/g dry soil (means ± SE, n=3). The reported day-2 control mean was 211 nmol/g. The overlying organic soil was measured separately in Figure 3c. Yoshitake et al., Results p. 27. On day 15 the combined amendment gave a higher unsaturated fatty acid fraction than the water control in early-site mineral soil (Tukey–Kramer, P&lt;0.05). The comparison concerns molar percentage. The authors give the direction and test without numerical percentages. They tabulated no corresponding change in absolute unsaturated fatty acid concentration. Yoshitake et al., Results p. 27. The combined amendment increased the unsaturated fatty acid fraction relative to the water control on day 10 in late-site mineral soil (Tukey–Kramer, P&lt;0.05). The paper reports a relative composition contrast without its numerical size. The decline in the branched-chain fraction described in the same paragraph was in the separate organic sample.

## Findings

### F1: The original forefield soil graph omits the treatment contrasts for the total microbial lipid pool and relative composition

minor / open / confirmed; issue key: austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids.

The nutrient amendments changed respiration in these soils. The total phospholipid fatty acid (PLFA) pool showed no detectable difference among the four treatments in either mineral soil. Combined carbon and nitrogen addition increased the relative abundance of unsaturated fatty acids on day 15 in early-stage soil and on day 10 in late-stage mineral soil.

## Recommended Actions And Acceptance Checks

### ACT1

Retain the respiration measurements and add the two site-specific total PLFA nulls and the two relative unsaturated-fraction contrasts.

- Keep the earlier respiration edges, owner scope, attestation and previous history.
- Compare Figure 3a and 3b separately and verify the lipid n and soil-mass denominator.
- Keep the relative lipid class separate from the total pool and read both stage-specific days from the Results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/forefield_soil.yaml; forefield_soil_stage_specific_nutrient_limitation | supports | All three existing result edges use increases for the respiration comparison. |
| E2 | DOI:10.3402/polar.v26i1.6201; Yoshitake et al. 2007, Methods pp. 24–25, Figure 2 and Figure 3a–b, Results pp. 26–27 | supports | Yoshitake et al. sampled five points at each of two sites in the Austre Brøggerbreen forefield, Svalbard. The upper 5 cm of mineral soil came from beneath the surface crust at the early site E and beneath the organic horizon at the later site L. The treatments were assigned to portions of collected soil. Figure 2 reports means and SE for five respiration portions, and Figure 3 reports means and SE for three lipid portions per treatment and time. Each stage is represented by one field site. The nutrient amendments changed respiration in these soils. The total phospholipid fatty acid (PLFA) pool showed no detectable difference among the four treatments in either mineral soil. Combined carbon and nitrogen addition increased the relative abundance of unsaturated fatty acids on day 15 in early-stage soil and on day 10 in late-stage mineral soil. Yoshitake et al., Figure 3a and Results, pp. 26–27. The early-site mineral soil showed no detected difference in total phospholipid fatty acids among water control, carbon, nitrogen and combined carbon plus nitrogen on days 2, 10 or 15 (Tukey–Kramer, P&gt;0.05). In that order the day-15 means read approximately 35, 30, 30 and 33 nmol/g dry soil. Bars are means ± SE of three soil portions. The day-2 control mean reported in the text was 31 nmol/g. This is a biomass indicator. Yoshitake et al., Figure 3b and Results, pp. 26–27. None of the four treatments differed significantly in late-site mineral soil total PLFA on days 2, 10 or 15 (Tukey–Kramer, P&gt;0.05). At day 15 the water control, carbon, nitrogen and combined treatments read approximately 210, 250, 210 and 245 nmol/g dry soil (means ± SE, n=3). The reported day-2 control mean was 211 nmol/g. The overlying organic soil was measured separately in Figure 3c. |

## Limits And Additional Notes

- The study had one site per stage, with separate mineral and organic soils at the late site.
- The day-15 totals are approximate readings of Figure 3. The investigators reported no numerical percentages for the relative unsaturated fraction.
- The total PLFA concentration is a biomass indicator. The response does not measure organism numbers or group-specific biomass.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T180032Z-austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial phospholipid pool and composition after amendments in Austre Brøggerbreen
  mineral soils
started_at: '2026-12-19T17:59:04.433553Z'
finished_at: '2026-12-19T18:00:32.226295Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original figure with group means and SE, the separate
    source text on molar fractions, the field sampling and the two assay counts. Checked
    the other two native Yoshitake owner graphs for the same missing outcome.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The nutrient amendments changed respiration in these soils. The total phospholipid
  fatty acid (PLFA) pool showed no detectable difference among the four treatments
  in either mineral soil. Combined carbon and nitrogen addition increased the relative
  abundance of unsaturated fatty acids on day 15 in early-stage soil and on day 10
  in late-stage mineral soil.
source:
  git_revision: 1f622716af3356cdb34606a99efcfcf99cb9d686
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forefield_soil.yaml
    sha256: 76b0459f06fee3e92d32b37931d8bc0b429916a59084dcef61217bfb64eb28a3
    role: target
  - path: reviews/structured/20261218T002235Z-stein-glacier-forefield-soil-dye-tracing/review.yaml
    sha256: bfda8930fc2d99b85de954fc59e4f678c4b615e6133a7b2b2a4c708a6bb39c37
    role: context
targets:
- target_id: habitatmech:GOLD.c5545d6102
  label: proglacial forefield soil
  path: data/habitats/terrestrial/forefield_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
scope:
  description: Controlled amendment contrasts in mineral-soil portions from two field
    sites in a Svalbard glacier forefield.
  selection: The forefield soil record already includes the same experiment on soil
    respiration. The original places both mineral soils in the named forefield.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c5545d6102
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/forefield_soil.yaml
  locator: forefield_soil_stage_specific_nutrient_limitation
  summary: All three existing result edges use increases for the respiration comparison.
  snapshot_sha256: e8611f0b613d1f98d196af2563365e0a4fdc21fe8712ca2dc6b749f0f0b93052
  accessed_at: '2026-12-19T18:00:32.226295Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3402/polar.v26i1.6201
  locator: Yoshitake et al. 2007, Methods pp. 24–25, Figure 2 and Figure 3a–b, Results
    pp. 26–27
  summary: Yoshitake et al. sampled five points at each of two sites in the Austre
    Brøggerbreen forefield, Svalbard. The upper 5 cm of mineral soil came from beneath
    the surface crust at the early site E and beneath the organic horizon at the later
    site L. The treatments were assigned to portions of collected soil. Figure 2 reports
    means and SE for five respiration portions, and Figure 3 reports means and SE
    for three lipid portions per treatment and time. Each stage is represented by
    one field site. The nutrient amendments changed respiration in these soils. The
    total phospholipid fatty acid (PLFA) pool showed no detectable difference among
    the four treatments in either mineral soil. Combined carbon and nitrogen addition
    increased the relative abundance of unsaturated fatty acids on day 15 in early-stage
    soil and on day 10 in late-stage mineral soil. Yoshitake et al., Figure 3a and
    Results, pp. 26–27. The early-site mineral soil showed no detected difference
    in total phospholipid fatty acids among water control, carbon, nitrogen and combined
    carbon plus nitrogen on days 2, 10 or 15 (Tukey–Kramer, P>0.05). In that order
    the day-15 means read approximately 35, 30, 30 and 33 nmol/g dry soil. Bars are
    means ± SE of three soil portions. The day-2 control mean reported in the text
    was 31 nmol/g. This is a biomass indicator. Yoshitake et al., Figure 3b and Results,
    pp. 26–27. None of the four treatments differed significantly in late-site mineral
    soil total PLFA on days 2, 10 or 15 (Tukey–Kramer, P>0.05). At day 15 the water
    control, carbon, nitrogen and combined treatments read approximately 210, 250,
    210 and 245 nmol/g dry soil (means ± SE, n=3). The reported day-2 control mean
    was 211 nmol/g. The overlying organic soil was measured separately in Figure 3c.
  snapshot_sha256: 2236e8994b6c33862e1488412c707c4fe1dd4852cac0899d55533cec84d487e4
  accessed_at: '2026-12-19T18:00:32.226295Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forefield_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tabernas-physical-crust-treatment-and-carbon-exchange/.temp/austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Did the nutrient amendments change the total microbial lipid pool or its
    relative composition?
  outcome: concern
  summary: Yoshitake et al. sampled five points at each of two sites in the Austre
    Brøggerbreen forefield, Svalbard. The upper 5 cm of mineral soil came from beneath
    the surface crust at the early site E and beneath the organic horizon at the later
    site L. The treatments were assigned to portions of collected soil. Figure 2 reports
    means and SE for five respiration portions, and Figure 3 reports means and SE
    for three lipid portions per treatment and time. Each stage is represented by
    one field site. The nutrient amendments changed respiration in these soils. The
    total phospholipid fatty acid (PLFA) pool showed no detectable difference among
    the four treatments in either mineral soil. Combined carbon and nitrogen addition
    increased the relative abundance of unsaturated fatty acids on day 15 in early-stage
    soil and on day 10 in late-stage mineral soil. Yoshitake et al., Figure 3a and
    Results, pp. 26–27. The early-site mineral soil showed no detected difference
    in total phospholipid fatty acids among water control, carbon, nitrogen and combined
    carbon plus nitrogen on days 2, 10 or 15 (Tukey–Kramer, P>0.05). In that order
    the day-15 means read approximately 35, 30, 30 and 33 nmol/g dry soil. Bars are
    means ± SE of three soil portions. The day-2 control mean reported in the text
    was 31 nmol/g. This is a biomass indicator. Yoshitake et al., Figure 3b and Results,
    pp. 26–27. None of the four treatments differed significantly in late-site mineral
    soil total PLFA on days 2, 10 or 15 (Tukey–Kramer, P>0.05). At day 15 the water
    control, carbon, nitrogen and combined treatments read approximately 210, 250,
    210 and 245 nmol/g dry soil (means ± SE, n=3). The reported day-2 control mean
    was 211 nmol/g. The overlying organic soil was measured separately in Figure 3c.
    Yoshitake et al., Results p. 27. On day 15 the combined amendment gave a higher
    unsaturated fatty acid fraction than the water control in early-site mineral soil
    (Tukey–Kramer, P<0.05). The comparison concerns molar percentage. The authors
    give the direction and test without numerical percentages. They tabulated no corresponding
    change in absolute unsaturated fatty acid concentration. Yoshitake et al., Results
    p. 27. The combined amendment increased the unsaturated fatty acid fraction relative
    to the water control on day 10 in late-site mineral soil (Tukey–Kramer, P<0.05).
    The paper reports a relative composition contrast without its numerical size.
    The decline in the branched-chain fraction described in the same paragraph was
    in the separate organic sample.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: austre-broggerbreen-forefield-soil-amendments-and-microbial-lipids
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The original forefield soil graph omits the treatment contrasts for the total
    microbial lipid pool and relative composition
  description: The nutrient amendments changed respiration in these soils. The total
    phospholipid fatty acid (PLFA) pool showed no detectable difference among the
    four treatments in either mineral soil. Combined carbon and nitrogen addition
    increased the relative abundance of unsaturated fatty acids on day 15 in early-stage
    soil and on day 10 in late-stage mineral soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.c5545d6102
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Retain the respiration measurements and add the two site-specific total
    PLFA nulls and the two relative unsaturated-fraction contrasts.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the earlier respiration edges, owner scope, attestation and previous history.
  - Compare Figure 3a and 3b separately and verify the lipid n and soil-mass denominator.
  - Keep the relative lipid class separate from the total pool and read both stage-specific
    days from the Results.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: Authoritative study graph
limitations:
- The study had one site per stage, with separate mineral and organic soils at the
  late site.
- The day-15 totals are approximate readings of Figure 3. The investigators reported
  no numerical percentages for the relative unsaturated fraction.
- The total PLFA concentration is a biomass indicator. The response does not measure
  organism numbers or group-specific biomass.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T002235Z-stein-glacier-forefield-soil-dye-tracing
  relationship: follows_up
```
