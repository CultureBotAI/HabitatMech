# Ammonium accumulation and nitrous oxide production in steam-heated Yellowstone loam

- Review: 20261217T071754Z-fairy-falls-geothermal-soil-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:16:07.007117Z
- Finished UTC: 2026-12-17T07:17:54.848868Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In recovered steam-heated soil, net ammonium accumulation slowed after the first three days at 65 °C. In a separate assay, identically amended soil slurries produced the most nitrous oxide at 65 °C among the three temperatures tested.

## Scope And Provenance

Laboratory nitrogen measurements on loam from one steam-heated depression at Fairy Falls in Yellowstone.

Selection: The researchers documented a terrestrial geothermal soil with a steam source, sulfurous gas and acidic pH. The GOLD source records one organism assertion over two path nodes. The Yellowstone case is independent of that occurrence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 15f18dc593000c0ab6989c2d9395315fe57564f9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.df411b28d5 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml | generated | geothermal field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.df411b28d5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.df411b28d5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.df411b28d5 | The native validation passed. |

## Scientific And Domain Assessments

### Ammonium accumulation and measured nitrous oxide production in geothermal soil incubations

evidence: supported. Targets: habitatmech:GOLD.df411b28d5.

Burr et al. sampled wet, unsubmerged loam near the Fairy Falls trailhead in Yellowstone. Steam heated the depression and carried hydrogen sulfide. At collection the soil was 65 °C at the surface and 92 °C about 12 cm below it. The researchers followed ammonium in aerobic incubations of amended soil from this location. At 65 °C, extractable ammonium accumulated at about 0.32 µmol NH₄⁺ per gram of dry soil per hour during the first three days and 0.069 during the next seven. These are consecutive intervals of the same ten-day incubation. Methods §2.4.2 specifies the dry-soil basis for extraction. Figure 2A gives means and standard errors from three soil replicates. The authors separately compared three laboratory temperatures in identically amended slurries of the geothermal soil. Each fully amended group had three replicate soil samples; the control conditions each had one sample per temperature. Figure 2B shows approximately 0.17, 0.54 and 0.40 nmol N₂O per gram of dry soil per hour at 50, 65 and 80 °C, respectively, in the fully amended soil slurries. The highest mean was at 65 °C. Standard errors are plotted for these three groups. The authors report no pairwise significance test for the temperature means.

## Findings

### F1: The Fairy Falls original supplies a distinct whole-soil nitrogen experiment

minor / open / confirmed; issue key: fairy-falls-geothermal-soil-nitrogen.

Burr et al. sampled wet, unsubmerged loam near the Fairy Falls trailhead in Yellowstone. Steam heated the depression and carried hydrogen sulfide. At collection the soil was 65 °C at the surface and 92 °C about 12 cm below it. The researchers followed ammonium in aerobic incubations of amended soil from this location. At 65 °C, extractable ammonium accumulated at about 0.32 µmol NH₄⁺ per gram of dry soil per hour during the first three days and 0.069 during the next seven. These are consecutive intervals of the same ten-day incubation. Methods §2.4.2 specifies the dry-soil basis for extraction. Figure 2A gives means and standard errors from three soil replicates. The authors separately compared three laboratory temperatures in identically amended slurries of the geothermal soil. Each fully amended group had three replicate soil samples; the control conditions each had one sample per temperature. Figure 2B shows approximately 0.17, 0.54 and 0.40 nmol N₂O per gram of dry soil per hour at 50, 65 and 80 °C, respectively, in the fully amended soil slurries. The highest mean was at 65 °C. Standard errors are plotted for these three groups. The authors report no pairwise significance test for the temperature means.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two Fairy Falls soil assays with their mass denominators, separate time intervals and temperature comparison.

- Preserve both earlier graphs and the frozen source attestation.
- Verify the numerator, soil mass basis, replication and temporal scope in each panel.
- Run the forced one-owner canary, schema validation and evidence checks at the resulting commit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml; Native identity and source attestation | supports | The researchers documented a terrestrial geothermal soil with a steam source, sulfurous gas and acidic pH. The GOLD source records one organism assertion over two path nodes. The Yellowstone case is independent of that occurrence. |
| E2 | https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf; Methods §2.1, Results §3.1, Table 1 and Figure 1 | supports | Burr et al. sampled wet, unsubmerged loam near the Fairy Falls trailhead in Yellowstone. Steam heated the depression and carried hydrogen sulfide. At collection the soil was 65 °C at the surface and 92 °C about 12 cm below it. The researchers followed ammonium in aerobic incubations of amended soil from this location. |
| E3 | https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf; Methods §2.4.2, Results §3.2 and Figure 2A | supports | At 65 °C, extractable ammonium accumulated at about 0.32 µmol NH₄⁺ per gram of dry soil per hour during the first three days and 0.069 during the next seven. These are consecutive intervals of the same ten-day incubation. Methods §2.4.2 specifies the dry-soil basis for extraction. Figure 2A gives means and standard errors from three soil replicates. |
| E4 | https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf; Methods §2.4.3 and Figure 2B, caption and treatments | supports | The authors separately compared three laboratory temperatures in identically amended slurries of the geothermal soil. Each fully amended group had three replicate soil samples; the control conditions each had one sample per temperature. |
| E5 | https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf; Results §3.2 and Figure 2B, fully amended soil samples | supports | Figure 2B shows approximately 0.17, 0.54 and 0.40 nmol N₂O per gram of dry soil per hour at 50, 65 and 80 °C, respectively, in the fully amended soil slurries. The highest mean was at 65 °C. Standard errors are plotted for these three groups. The authors report no pairwise significance test for the temperature means. |

## Limits And Additional Notes

- The soil came from one steam-heated depression. The replicate samples represent the laboratory assays of this soil. Field replication across vents was not reported.
- The ammonium experiment began with added inorganic nitrogen. The slope measures net change in the extractable pool and does not identify a particular nitrogen transformation. The original abstract summarizes ammonification as 0.19 µmol per gram of soil per hour; the two interval-specific rates reported in Results §3.2 describe different durations.
- The nitrous oxide assay measured potential production in amended soil slurries. Its control observations are single measurements per condition and temperature. The source does not quantify an in-place gas flux.
- The field site provides an independent soil example. The paper does not identify the GOLD occurrence or document a thermal runoff bank.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T071754Z-fairy-falls-geothermal-soil-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Ammonium accumulation and nitrous oxide production in steam-heated Yellowstone
  loam
started_at: '2026-12-17T07:16:07.007117Z'
finished_at: '2026-12-17T07:17:54.848868Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original source Methods, Results and Figure 2 and compared
    both experiments to the recorded site and units. A second reader independently
    checked the figure axes, bar heights and replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In recovered steam-heated soil, net ammonium accumulation slowed after the
  first three days at 65 °C. In a separate assay, identically amended soil slurries
  produced the most nitrous oxide at 65 °C among the three temperatures tested.
source:
  git_revision: 15f18dc593000c0ab6989c2d9395315fe57564f9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
    sha256: 0b11f3eaf0b0164c4b0f5e0b44a1c15e6228f06d1349a22c2012a06ba3087a37
    role: target
  - path: reviews/structured/20261216T114317Z-kamchatka-geothermal-field-soil/review.yaml
    sha256: a2cce1c42325b06731f23c04625a9795d0d88af69ef42529f98661033ed26c10
    role: context
targets:
- target_id: habitatmech:GOLD.df411b28d5
  label: geothermal field soil
  path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Authoritative study graph
scope:
  description: Laboratory nitrogen measurements on loam from one steam-heated depression
    at Fairy Falls in Yellowstone.
  selection: The researchers documented a terrestrial geothermal soil with a steam
    source, sulfurous gas and acidic pH. The GOLD source records one organism assertion
    over two path nodes. The Yellowstone case is independent of that occurrence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.df411b28d5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  locator: Native identity and source attestation
  summary: The researchers documented a terrestrial geothermal soil with a steam source,
    sulfurous gas and acidic pH. The GOLD source records one organism assertion over
    two path nodes. The Yellowstone case is independent of that occurrence.
  snapshot_sha256: 0b11f3eaf0b0164c4b0f5e0b44a1c15e6228f06d1349a22c2012a06ba3087a37
  accessed_at: '2026-12-17T07:17:54.848868Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf
  locator: Methods §2.1, Results §3.1, Table 1 and Figure 1
  summary: Burr et al. sampled wet, unsubmerged loam near the Fairy Falls trailhead
    in Yellowstone. Steam heated the depression and carried hydrogen sulfide. At collection
    the soil was 65 °C at the surface and 92 °C about 12 cm below it. The researchers
    followed ammonium in aerobic incubations of amended soil from this location.
  snapshot_sha256: 9c410bb53855714f27e9252d12d9f130e4000c4bdbc36a6aafd8219496b744b5
  accessed_at: '2026-12-17T07:17:54.848868Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf
  locator: Methods §2.4.2, Results §3.2 and Figure 2A
  summary: At 65 °C, extractable ammonium accumulated at about 0.32 µmol NH₄⁺ per
    gram of dry soil per hour during the first three days and 0.069 during the next
    seven. These are consecutive intervals of the same ten-day incubation. Methods
    §2.4.2 specifies the dry-soil basis for extraction. Figure 2A gives means and
    standard errors from three soil replicates.
  snapshot_sha256: 9c410bb53855714f27e9252d12d9f130e4000c4bdbc36a6aafd8219496b744b5
  accessed_at: '2026-12-17T07:17:54.848868Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf
  locator: Methods §2.4.3 and Figure 2B, caption and treatments
  summary: The authors separately compared three laboratory temperatures in identically
    amended slurries of the geothermal soil. Each fully amended group had three replicate
    soil samples; the control conditions each had one sample per temperature.
  snapshot_sha256: 9c410bb53855714f27e9252d12d9f130e4000c4bdbc36a6aafd8219496b744b5
  accessed_at: '2026-12-17T07:17:54.848868Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://rcn.montana.edu/Publications/Pdf/2005/2_10Burr.pdf
  locator: Results §3.2 and Figure 2B, fully amended soil samples
  summary: Figure 2B shows approximately 0.17, 0.54 and 0.40 nmol N₂O per gram of
    dry soil per hour at 50, 65 and 80 °C, respectively, in the fully amended soil
    slurries. The highest mean was at 65 °C. Standard errors are plotted for these
    three groups. The authors report no pairwise significance test for the temperature
    means.
  snapshot_sha256: 9c410bb53855714f27e9252d12d9f130e4000c4bdbc36a6aafd8219496b744b5
  accessed_at: '2026-12-17T07:17:54.848868Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fairy-falls-geothermal-soil-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fairy-falls-geothermal-soil-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fairy-falls-geothermal-soil-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Ammonium accumulation and measured nitrous oxide production in geothermal
    soil incubations
  outcome: supported
  summary: Burr et al. sampled wet, unsubmerged loam near the Fairy Falls trailhead
    in Yellowstone. Steam heated the depression and carried hydrogen sulfide. At collection
    the soil was 65 °C at the surface and 92 °C about 12 cm below it. The researchers
    followed ammonium in aerobic incubations of amended soil from this location. At
    65 °C, extractable ammonium accumulated at about 0.32 µmol NH₄⁺ per gram of dry
    soil per hour during the first three days and 0.069 during the next seven. These
    are consecutive intervals of the same ten-day incubation. Methods §2.4.2 specifies
    the dry-soil basis for extraction. Figure 2A gives means and standard errors from
    three soil replicates. The authors separately compared three laboratory temperatures
    in identically amended slurries of the geothermal soil. Each fully amended group
    had three replicate soil samples; the control conditions each had one sample per
    temperature. Figure 2B shows approximately 0.17, 0.54 and 0.40 nmol N₂O per gram
    of dry soil per hour at 50, 65 and 80 °C, respectively, in the fully amended soil
    slurries. The highest mean was at 65 °C. Standard errors are plotted for these
    three groups. The authors report no pairwise significance test for the temperature
    means.
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: fairy-falls-geothermal-soil-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Fairy Falls original supplies a distinct whole-soil nitrogen experiment
  description: Burr et al. sampled wet, unsubmerged loam near the Fairy Falls trailhead
    in Yellowstone. Steam heated the depression and carried hydrogen sulfide. At collection
    the soil was 65 °C at the surface and 92 °C about 12 cm below it. The researchers
    followed ammonium in aerobic incubations of amended soil from this location. At
    65 °C, extractable ammonium accumulated at about 0.32 µmol NH₄⁺ per gram of dry
    soil per hour during the first three days and 0.069 during the next seven. These
    are consecutive intervals of the same ten-day incubation. Methods §2.4.2 specifies
    the dry-soil basis for extraction. Figure 2A gives means and standard errors from
    three soil replicates. The authors separately compared three laboratory temperatures
    in identically amended slurries of the geothermal soil. Each fully amended group
    had three replicate soil samples; the control conditions each had one sample per
    temperature. Figure 2B shows approximately 0.17, 0.54 and 0.40 nmol N₂O per gram
    of dry soil per hour at 50, 65 and 80 °C, respectively, in the fully amended soil
    slurries. The highest mean was at 65 °C. Standard errors are plotted for these
    three groups. The authors report no pairwise significance test for the temperature
    means.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.df411b28d5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two Fairy Falls soil assays with their mass denominators, separate
    time intervals and temperature comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier graphs and the frozen source attestation.
  - Verify the numerator, soil mass basis, replication and temporal scope in each
    panel.
  - Run the forced one-owner canary, schema validation and evidence checks at the
    resulting commit.
  target_ids:
  - habitatmech:GOLD.df411b28d5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Authoritative study graph
limitations:
- The soil came from one steam-heated depression. The replicate samples represent
  the laboratory assays of this soil. Field replication across vents was not reported.
- The ammonium experiment began with added inorganic nitrogen. The slope measures
  net change in the extractable pool and does not identify a particular nitrogen transformation.
  The original abstract summarizes ammonification as 0.19 µmol per gram of soil per
  hour; the two interval-specific rates reported in Results §3.2 describe different
  durations.
- The nitrous oxide assay measured potential production in amended soil slurries.
  Its control observations are single measurements per condition and temperature.
  The source does not quantify an in-place gas flux.
- The field site provides an independent soil example. The paper does not identify
  the GOLD occurrence or document a thermal runoff bank.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T114317Z-kamchatka-geothermal-field-soil
  relationship: The previous review documented the Kamchatka mineral transect and
    earlier New Zealand microbial tracer graph. The Yellowstone study measures nitrogen
    accumulation and gas formation in recovered soil.
```
