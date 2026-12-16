# Nitrogen addition increased extractable soil nitrogen and nitrous oxide emissions from planted pots

- Review: 20261216T104625Z-growth-chamber-grassland-soil-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:44:21.874031Z
- Finished UTC: 2026-12-16T10:46:25.197885Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 100 days, grassland soil in the highest fertilizer treatment contained more extractable inorganic and organic nitrogen than the control. The planted pots also released more nitrous oxide over the experiment.

## Scope And Provenance

Knoblauch and colleagues placed intact perennial ryegrass sods and sieved Ah-horizon soil from a Lower Rhine grassland in pots in a programmable plant growth chamber. They assigned four calcium ammonium nitrate treatments in a randomized block design with seven pots per treatment. The total amounts were equivalent to 0, 85, 170 and 340 kg N per hectare, applied in four portions over 100 days.

Selection: The GOLD habitat represents soil held within a plant growth chamber. The authors specify that they placed their field soil and ryegrass sods in pots inside such a chamber in Kleve, Germany.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e9844fc187 | data/habitats/engineered/soil__5aefc937.yaml | generated | plant growth chamber soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e9844fc187 | The native validation passed. |

## Scientific And Domain Assessments

### Soil nitrogen pools and cumulative nitrous oxide flux under mineral fertilization in a plant growth chamber

evidence: supported. Targets: habitatmech:GOLD.e9844fc187.

Knoblauch and colleagues placed intact perennial ryegrass sods and sieved Ah-horizon soil from a Lower Rhine grassland in pots in a programmable plant growth chamber. They assigned four calcium ammonium nitrate treatments in a randomized block design with seven pots per treatment. The total amounts were equivalent to 0, 85, 170 and 340 kg N per hectare, applied in four portions over 100 days. At the final harvest, the soil in the highest nitrogen treatment contained a mean of 12.8 micrograms of extractable inorganic N per gram, compared with 8.9 in the control. Extractable organic N averaged 34.5 and 22.8 micrograms per gram, respectively. The control and highest treatment differed significantly for both measurements (Table 2, seven replicates). Over 100 days the pots receiving the largest addition emitted significantly more cumulative nitrous oxide than the unfertilized pots and those receiving 85 kg N per hectare (Figure 4A, Results section 3.3). The authors note that the gas measurements could have missed short peaks just after fertilization. Gas flux was measured over planted pots. The study did not partition the flux among nitrogen transformations or establish annual losses from the donor field.

## Findings

### F1: A randomized chamber experiment measured nitrogen retention in soil extracts and nitrous oxide loss from planted pots

minor / open / confirmed; issue key: growth-chamber-grassland-soil-nitrogen.

Knoblauch and colleagues placed intact perennial ryegrass sods and sieved Ah-horizon soil from a Lower Rhine grassland in pots in a programmable plant growth chamber. They assigned four calcium ammonium nitrate treatments in a randomized block design with seven pots per treatment. The total amounts were equivalent to 0, 85, 170 and 340 kg N per hectare, applied in four portions over 100 days. At the final harvest, the soil in the highest nitrogen treatment contained a mean of 12.8 micrograms of extractable inorganic N per gram, compared with 8.9 in the control. Extractable organic N averaged 34.5 and 22.8 micrograms per gram, respectively. The control and highest treatment differed significantly for both measurements (Table 2, seven replicates). Over 100 days the pots receiving the largest addition emitted significantly more cumulative nitrous oxide than the unfertilized pots and those receiving 85 kg N per hectare (Figure 4A, Results section 3.3). The authors note that the gas measurements could have missed short peaks just after fertilization. Gas flux was measured over planted pots. The study did not partition the flux among nitrogen transformations or establish annual losses from the donor field.

## Recommended Actions And Acceptance Checks

### ACT1

Add the fertilizer comparison for the two measured soil nitrogen pools and cumulative nitrous oxide from the planted pots.

- Verify the chamber enclosure, material, treatment allocation and total fertilizer amounts in section 2.1.
- Check the units, chemical identity and grouping letters in Table 2 and the significant cumulative flux comparisons in Figure 4A and section 3.3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__5aefc937.yaml; Native identity and source attestation | supports | The GOLD habitat represents soil held within a plant growth chamber. The authors specify that they placed their field soil and ryegrass sods in pots inside such a chamber in Kleve, Germany. |
| E2 | https://doi.org/10.3390/s17071483; Sections 2.1, 2.3–2.4 and 3.3, Figure 4A and Table 2, especially the table column headings and group letters. | supports | The methods identify the soil and its enclosure. Soil extracts and pot gas fluxes were measured independently across the fertilizer treatments. |

## Limits And Additional Notes

- Gas flux was measured over planted pots. The study did not partition the flux among nitrogen transformations or establish annual losses from the donor field.
- The Table 2 caption mentions inorganic carbon, but the column is labelled inorganic nitrogen, consistent with the extraction method and the Results. The intermediate treatments overlap the control in these soil comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T104625Z-growth-chamber-grassland-soil-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen addition increased extractable soil nitrogen and nitrous oxide emissions
  from planted pots
started_at: '2026-12-16T10:44:21.874031Z'
finished_at: '2026-12-16T10:46:25.197885Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked both the material and its actual chamber enclosure.
    Read the nitrogen measurements, units and group letters in Table 2 alongside the
    analytical methods and the gas-flux comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 100 days, grassland soil in the highest fertilizer treatment contained
  more extractable inorganic and organic nitrogen than the control. The planted pots
  also released more nitrous oxide over the experiment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__5aefc937.yaml
    sha256: e0516cbf2323ea6f38e55abf37ccc9c21bd55bdaa92a34fe778c37ed52fd0e6b
    role: target
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:GOLD.e9844fc187
  label: plant growth chamber soil
  path: data/habitats/engineered/soil__5aefc937.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
scope:
  description: Knoblauch and colleagues placed intact perennial ryegrass sods and
    sieved Ah-horizon soil from a Lower Rhine grassland in pots in a programmable
    plant growth chamber. They assigned four calcium ammonium nitrate treatments in
    a randomized block design with seven pots per treatment. The total amounts were
    equivalent to 0, 85, 170 and 340 kg N per hectare, applied in four portions over
    100 days.
  selection: The GOLD habitat represents soil held within a plant growth chamber.
    The authors specify that they placed their field soil and ryegrass sods in pots
    inside such a chamber in Kleve, Germany.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e9844fc187
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__5aefc937.yaml
  locator: Native identity and source attestation
  summary: The GOLD habitat represents soil held within a plant growth chamber. The
    authors specify that they placed their field soil and ryegrass sods in pots inside
    such a chamber in Kleve, Germany.
  snapshot_sha256: e0516cbf2323ea6f38e55abf37ccc9c21bd55bdaa92a34fe778c37ed52fd0e6b
  accessed_at: '2026-12-16T10:46:25.197885Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/s17071483
  locator: Sections 2.1, 2.3–2.4 and 3.3, Figure 4A and Table 2, especially the table
    column headings and group letters.
  summary: The methods identify the soil and its enclosure. Soil extracts and pot
    gas fluxes were measured independently across the fertilizer treatments.
  snapshot_sha256: 19afb5f34ae03bce745b2615fc058d13e77cdfc3837c730132a4167eaecbaa43
  accessed_at: '2026-12-16T10:46:25.197885Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5aefc937.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/growth-chamber-grassland-soil-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/growth-chamber-grassland-soil-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/growth-chamber-grassland-soil-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e9844fc187
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil nitrogen pools and cumulative nitrous oxide flux under mineral fertilization
    in a plant growth chamber
  outcome: supported
  summary: Knoblauch and colleagues placed intact perennial ryegrass sods and sieved
    Ah-horizon soil from a Lower Rhine grassland in pots in a programmable plant growth
    chamber. They assigned four calcium ammonium nitrate treatments in a randomized
    block design with seven pots per treatment. The total amounts were equivalent
    to 0, 85, 170 and 340 kg N per hectare, applied in four portions over 100 days.
    At the final harvest, the soil in the highest nitrogen treatment contained a mean
    of 12.8 micrograms of extractable inorganic N per gram, compared with 8.9 in the
    control. Extractable organic N averaged 34.5 and 22.8 micrograms per gram, respectively.
    The control and highest treatment differed significantly for both measurements
    (Table 2, seven replicates). Over 100 days the pots receiving the largest addition
    emitted significantly more cumulative nitrous oxide than the unfertilized pots
    and those receiving 85 kg N per hectare (Figure 4A, Results section 3.3). The
    authors note that the gas measurements could have missed short peaks just after
    fertilization. Gas flux was measured over planted pots. The study did not partition
    the flux among nitrogen transformations or establish annual losses from the donor
    field.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: growth-chamber-grassland-soil-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A randomized chamber experiment measured nitrogen retention in soil extracts
    and nitrous oxide loss from planted pots
  description: Knoblauch and colleagues placed intact perennial ryegrass sods and
    sieved Ah-horizon soil from a Lower Rhine grassland in pots in a programmable
    plant growth chamber. They assigned four calcium ammonium nitrate treatments in
    a randomized block design with seven pots per treatment. The total amounts were
    equivalent to 0, 85, 170 and 340 kg N per hectare, applied in four portions over
    100 days. At the final harvest, the soil in the highest nitrogen treatment contained
    a mean of 12.8 micrograms of extractable inorganic N per gram, compared with 8.9
    in the control. Extractable organic N averaged 34.5 and 22.8 micrograms per gram,
    respectively. The control and highest treatment differed significantly for both
    measurements (Table 2, seven replicates). Over 100 days the pots receiving the
    largest addition emitted significantly more cumulative nitrous oxide than the
    unfertilized pots and those receiving 85 kg N per hectare (Figure 4A, Results
    section 3.3). The authors note that the gas measurements could have missed short
    peaks just after fertilization. Gas flux was measured over planted pots. The study
    did not partition the flux among nitrogen transformations or establish annual
    losses from the donor field.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.e9844fc187
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the fertilizer comparison for the two measured soil nitrogen pools
    and cumulative nitrous oxide from the planted pots.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the chamber enclosure, material, treatment allocation and total fertilizer
    amounts in section 2.1.
  - Check the units, chemical identity and grouping letters in Table 2 and the significant
    cumulative flux comparisons in Figure 4A and section 3.3.
  target_ids:
  - habitatmech:GOLD.e9844fc187
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5aefc937.yaml
    role: Authoritative study graph
limitations:
- Gas flux was measured over planted pots. The study did not partition the flux among
  nitrogen transformations or establish annual losses from the donor field.
- The Table 2 caption mentions inorganic carbon, but the column is labelled inorganic
  nitrogen, consistent with the extraction method and the Results. The intermediate
  treatments overlap the control in these soil comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The earlier assessment reviewed an experiment on introduced bacteria
    in chamber soil. The Lower Rhine study measured extractable nitrogen and gas loss
    from fertilized grassland soil in a chamber.
```
