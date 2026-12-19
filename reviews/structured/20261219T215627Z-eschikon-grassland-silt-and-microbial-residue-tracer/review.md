# Carbon isotope tracing of microbial residues in silt separated from Eschikon grassland soil

- Review: 20261219T215627Z-eschikon-grassland-silt-and-microbial-residue-tracer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T21:55:07.389208Z
- Finished UTC: 2026-12-19T21:56:27.685229Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Eschikon field enrichment experiment, carbon from the isotopically distinct atmosphere was recovered in microbial cell-wall amino sugars of the separated 2–20 µm silt. The isotope series and estimates describe the residue pool recovered with those particles.

## Scope And Provenance

Compound-specific carbon isotope measurements in amino sugars recovered with the 2–20 µm silt fraction of Eschikon grassland soil.

Selection: ENVO:01000016 denotes silt particulate material. The authors separated the 2–20 µm fraction from 0–10 cm clay-loam soil. The frozen GOLD classification and the earlier silt studies are independent of the Eschikon field material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cb8755fb4204af1ce427c1d069100f2c11f0c803.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000016 | data/habitats/terrestrial/silt.yaml | generated | silt |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000016 | The native validation passed. |
| overlay | passed | True | ENVO:01000016 | The native validation passed. |
| strict | passed | True | ENVO:01000016 | The native validation passed. |

## Scientific And Domain Assessments

### Field tracer recovery in microbial amino sugars of separated silt

evidence: supported. Targets: ENVO:01000016.

In the Eschikon field enrichment experiment, carbon from the isotopically distinct atmosphere was recovered in microbial cell-wall amino sugars of the separated 2–20 µm silt. The isotope series and estimates describe the residue pool recovered with those particles. The ryegrass field experiment at Eschikon had three rings under ambient CO₂ and three rings under elevated, ¹³C-depleted CO₂. Figure 1 identifies two field replicates for the isotope series. Chemical analyses were repeated on material from these plots.

## Findings

### F1: Existing silt studies lack a tracer measurement of microbial residues recovered with the field soil fraction

minor / open / confirmed; issue key: eschikon-grassland-silt-and-microbial-residue-tracer.

In the Eschikon field enrichment experiment, carbon from the isotopically distinct atmosphere was recovered in microbial cell-wall amino sugars of the separated 2–20 µm silt. The isotope series and estimates describe the residue pool recovered with those particles. The ryegrass field experiment at Eschikon had three rings under ambient CO₂ and three rings under elevated, ¹³C-depleted CO₂. Figure 1 identifies two field replicates for the isotope series. Chemical analyses were repeated on material from these plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field isotope contrasts and the estimated recovery of new carbon in silt-fraction amino sugars.

- Confirm 2–20 µm particle separation from the sampled surface soil.
- Verify the isotope series, field replicates and analytical repetitions.
- Check the five total new-carbon estimates and year-seven component values against Table 1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/silt.yaml; Native identity and source attestation | supports | ENVO:01000016 denotes silt particulate material. The authors separated the 2–20 µm fraction from 0–10 cm clay-loam soil. The frozen GOLD classification and the earlier silt studies are independent of the Eschikon field material. |
| E2 | https://doi.org/10.1111/j.1365-2486.2006.01186.x; Methods, pp. 1523–1524, treatment, soil collection and particle-size separation; Fig. 1 caption, p. 1525 | supports | At Eschikon, field rings with perennial ryegrass received ambient CO₂ at 36 Pa or elevated CO₂ at 60 Pa with a depleted ¹³C signature. The authors collected 0–10 cm clay-loam soil before enrichment in 1993 and after one, two, four and seven years. They separated the 2–20 µm silt from clay and both sand fractions before measuring its amino sugars. There were three rings per atmospheric treatment. |
| E3 | https://doi.org/10.1111/j.1365-2486.2006.01186.x; Figure 1 and caption, p. 1525; Calculation, Equations 1–2, pp. 1524–1525; Fig. 2, p. 1528 | supports | Figure 1 separately reports the silt-fraction isotope series for glucosamine, mannosamine, galactosamine and muramic acid in the ambient and elevated rings, using two field replicates. The compounds in the enriched-field material became depleted in ¹³C over the experiment. The four repeated determinations of each derivative and reagent quantify analytical variation. |
| E4 | https://doi.org/10.1111/j.1365-2486.2006.01186.x; Table 1, p. 1527, Silt rows and g/kg columns: new amino-sugar carbon, 1993–2000 | supports | Using the ambient compound isotope composition and the ryegrass-root carbon endmember, Table 1 estimates new amino-sugar C recovered with silt at −0.90, −0.32, 0.00, 1.58 and 1.35 g/kg before exposure and after one, two, four and seven years. At year seven the silt row gives 0.80 glucosamine-C, 0.04 mannosamine-C, 0.47 galactosamine-C and 0.05 muramic-acid-C, in its printed g/kg units. Table 1 gives no more specific kilogram basis or uncertainty for these estimates. The negative baseline reflects the isotope contrast before treatment. |

## Limits And Additional Notes

- The facility had three field rings per arm. Figure 1 attributes the isotope series to two field replicates, and the four instrument determinations per derivative and reagent are technical repetitions. Table 1 gives point estimates.
- The year-seven amounts depend on a two-endmember isotope model using the ambient amino sugar and ryegrass roots. A negative estimate at baseline documents background differences.
- These measurements establish recovery of carbon in cell-wall markers with the silt fraction. Living biomass, site of synthesis, adsorption to mineral surfaces and permanent storage were not measured.
- Table 1 prints g/kg for the silt concentration rows without specifying a more detailed mass basis for the kilogram.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T215627Z-eschikon-grassland-silt-and-microbial-residue-tracer
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon isotope tracing of microbial residues in silt separated from Eschikon
  grassland soil
started_at: '2026-12-19T21:55:07.389208Z'
finished_at: '2026-12-19T21:56:27.685229Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read primary site design, particle separation, compound-specific
    isotope calculation, Figure 1 and Table 1 and cross-checked the silt row with
    an independent reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Eschikon field enrichment experiment, carbon from the isotopically
  distinct atmosphere was recovered in microbial cell-wall amino sugars of the separated
  2–20 µm silt. The isotope series and estimates describe the residue pool recovered
  with those particles.
source:
  git_revision: cb8755fb4204af1ce427c1d069100f2c11f0c803
  state: git_commit
  inputs:
  - path: curation/causal_graphs/silt.yaml
    sha256: 26526456667325115fa9104c72c1c1243c082c621342ddf4f3521df9a1adb087
    role: context
  - path: data/habitats/terrestrial/silt.yaml
    sha256: 4df44d5f151ef98599e5bc5898e22e396d8dfcd64f70690fe80aeea1960e01f8
    role: target
  - path: reviews/structured/20261219T045603Z-ultuna-taiwan-field-soil-silt-community/review.yaml
    sha256: bda8d66751573b3e24976062fb37b68aa293036ddd97920a77d3acf140966a04
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01000016
  label: silt
  path: data/habitats/terrestrial/silt.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
scope:
  description: Compound-specific carbon isotope measurements in amino sugars recovered
    with the 2–20 µm silt fraction of Eschikon grassland soil.
  selection: ENVO:01000016 denotes silt particulate material. The authors separated
    the 2–20 µm fraction from 0–10 cm clay-loam soil. The frozen GOLD classification
    and the earlier silt studies are independent of the Eschikon field material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000016
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/silt.yaml
  locator: Native identity and source attestation
  summary: ENVO:01000016 denotes silt particulate material. The authors separated
    the 2–20 µm fraction from 0–10 cm clay-loam soil. The frozen GOLD classification
    and the earlier silt studies are independent of the Eschikon field material.
  snapshot_sha256: 4df44d5f151ef98599e5bc5898e22e396d8dfcd64f70690fe80aeea1960e01f8
  accessed_at: '2026-12-19T21:56:27.685229Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2006.01186.x
  locator: Methods, pp. 1523–1524, treatment, soil collection and particle-size separation;
    Fig. 1 caption, p. 1525
  summary: At Eschikon, field rings with perennial ryegrass received ambient CO₂ at
    36 Pa or elevated CO₂ at 60 Pa with a depleted ¹³C signature. The authors collected
    0–10 cm clay-loam soil before enrichment in 1993 and after one, two, four and
    seven years. They separated the 2–20 µm silt from clay and both sand fractions
    before measuring its amino sugars. There were three rings per atmospheric treatment.
  snapshot_sha256: 16913f5464c4b4c32864d3a6cbd4352943fb2ac1b3d34431eb6d4bf08766d176
  accessed_at: '2026-12-19T21:56:27.685229Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2006.01186.x
  locator: Figure 1 and caption, p. 1525; Calculation, Equations 1–2, pp. 1524–1525;
    Fig. 2, p. 1528
  summary: Figure 1 separately reports the silt-fraction isotope series for glucosamine,
    mannosamine, galactosamine and muramic acid in the ambient and elevated rings,
    using two field replicates. The compounds in the enriched-field material became
    depleted in ¹³C over the experiment. The four repeated determinations of each
    derivative and reagent quantify analytical variation.
  snapshot_sha256: 16913f5464c4b4c32864d3a6cbd4352943fb2ac1b3d34431eb6d4bf08766d176
  accessed_at: '2026-12-19T21:56:27.685229Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2006.01186.x
  locator: 'Table 1, p. 1527, Silt rows and g/kg columns: new amino-sugar carbon,
    1993–2000'
  summary: Using the ambient compound isotope composition and the ryegrass-root carbon
    endmember, Table 1 estimates new amino-sugar C recovered with silt at −0.90, −0.32,
    0.00, 1.58 and 1.35 g/kg before exposure and after one, two, four and seven years.
    At year seven the silt row gives 0.80 glucosamine-C, 0.04 mannosamine-C, 0.47
    galactosamine-C and 0.05 muramic-acid-C, in its printed g/kg units. Table 1 gives
    no more specific kilogram basis or uncertainty for these estimates. The negative
    baseline reflects the isotope contrast before treatment.
  snapshot_sha256: ffef40cb73d41592dcbd82875050a1880de03830773a9b3e40e7cf405fe9afdc
  accessed_at: '2026-12-19T21:56:27.685229Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/silt.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/eschikon-grassland-silt-and-microbial-residue-tracer/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/eschikon-grassland-silt-and-microbial-residue-tracer/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/eschikon-grassland-silt-and-microbial-residue-tracer/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field tracer recovery in microbial amino sugars of separated silt
  outcome: supported
  summary: In the Eschikon field enrichment experiment, carbon from the isotopically
    distinct atmosphere was recovered in microbial cell-wall amino sugars of the separated
    2–20 µm silt. The isotope series and estimates describe the residue pool recovered
    with those particles. The ryegrass field experiment at Eschikon had three rings
    under ambient CO₂ and three rings under elevated, ¹³C-depleted CO₂. Figure 1 identifies
    two field replicates for the isotope series. Chemical analyses were repeated on
    material from these plots.
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: eschikon-grassland-silt-and-microbial-residue-tracer
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Existing silt studies lack a tracer measurement of microbial residues recovered
    with the field soil fraction
  description: In the Eschikon field enrichment experiment, carbon from the isotopically
    distinct atmosphere was recovered in microbial cell-wall amino sugars of the separated
    2–20 µm silt. The isotope series and estimates describe the residue pool recovered
    with those particles. The ryegrass field experiment at Eschikon had three rings
    under ambient CO₂ and three rings under elevated, ¹³C-depleted CO₂. Figure 1 identifies
    two field replicates for the isotope series. Chemical analyses were repeated on
    material from these plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field isotope contrasts and the estimated recovery of new carbon
    in silt-fraction amino sugars.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm 2–20 µm particle separation from the sampled surface soil.
  - Verify the isotope series, field replicates and analytical repetitions.
  - Check the five total new-carbon estimates and year-seven component values against
    Table 1.
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
limitations:
- The facility had three field rings per arm. Figure 1 attributes the isotope series
  to two field replicates, and the four instrument determinations per derivative and
  reagent are technical repetitions. Table 1 gives point estimates.
- The year-seven amounts depend on a two-endmember isotope model using the ambient
  amino sugar and ryegrass roots. A negative estimate at baseline documents background
  differences.
- These measurements establish recovery of carbon in cell-wall markers with the silt
  fraction. Living biomass, site of synthesis, adsorption to mineral surfaces and
  permanent storage were not measured.
- Table 1 prints g/kg for the silt concentration rows without specifying a more detailed
  mass basis for the kilogram.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T045603Z-ultuna-taiwan-field-soil-silt-community
  relationship: follows_up
```
