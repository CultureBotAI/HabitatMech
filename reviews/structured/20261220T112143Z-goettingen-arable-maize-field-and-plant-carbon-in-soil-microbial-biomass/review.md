# Plant carbon in microbial lipids and biomass of a Göttingen maize field

- Review: 20261220T112143Z-goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T11:20:36.417628Z
- Finished UTC: 2026-12-20T11:21:43.413693Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two days after the field pulse, the fungal-associated 18:2ω6,9c lipid in rhizosphere soil had a δ¹³C of approximately +960‰ and the sampled maize roots approximately +510‰. The source also estimated excess tracer mass in fungal and bacterial biomass from the plot measurements.

## Scope And Provenance

Four plots within one loamy Luvisol field growing maize near Göttingen, Germany. Rhizosphere and bulk soil from 0–10 cm were distinguished within each plot.

Selection: The authors traced carbon from field-grown maize into a fungal-associated phospholipid measured in the soil adhering to its roots. Bulk soil and rhizosphere pool estimates were reported separately.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 96043694eca76aa23c54633a231b8e9ed70f679b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001177 | data/habitats/terrestrial/arable_land.yaml | generated | arable land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001177 | The native validation passed. |
| overlay | passed | True | ENVO:01001177 | The native validation passed. |
| strict | passed | True | ENVO:01001177 | The native validation passed. |

## Scientific And Domain Assessments

### Was newly assimilated maize carbon recovered in microbial lipids of the cultivated field soil?

evidence: supported. Targets: ENVO:01001177.

Two days after the field pulse, the fungal-associated 18:2ω6,9c lipid in rhizosphere soil had a δ¹³C of approximately +960‰ and the sampled maize roots approximately +510‰. The source also estimated excess tracer mass in fungal and bacterial biomass from the plot measurements.

## Findings

### F1: The three earlier graphs concern tillage responses and field soil stocks or loss. The Göttingen maize pulse traces plant carbon into soil microbial lipids in an independently sampled arable field.

minor / open / confirmed; issue key: goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass.

Two days after the field pulse, the fungal-associated 18:2ω6,9c lipid in rhizosphere soil had a δ¹³C of approximately +960‰ and the sampled maize roots approximately +510‰. The source also estimated excess tracer mass in fungal and bacterial biomass from the plot measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured rhizosphere lipid signal, field design, estimated microbial tracer pools and separately measured biomass stock.

- Verify four field plots with repeated destructive samples at one site.
- Distinguish a compound isotope ratio from excess tracer per area and standing biomass per area.
- Retain the three preceding studies and their measured endpoints.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_land.yaml; Native identity and source attestation | supports | The authors traced carbon from field-grown maize into a fungal-associated phospholipid measured in the soil adhering to its roots. Bulk soil and rhizosphere pool estimates were reported separately. |
| E2 | https://doi.org/10.1111/1365-2435.12512; Materials and methods, field and sample preparation, p. 480. | supports | In July 2010, investigators sampled the top 0–10 cm of a loamy Luvisol in one arable field growing maize near Göttingen at silking. Soil detached from handpicked roots by light shaking was designated rhizosphere soil. Bulk soil was sampled separately. |
| E3 | https://doi.org/10.1111/1365-2435.12512; Field sampling p. 480 and Calculations, Eq. 1, p. 481. | supports | Four 1 m² field plots contained nine maize plants each. At each visit investigators sampled one plant and soil at its position in each plot. Natural-abundance samples taken shortly before the pulse supplied isotope backgrounds for the individual pools. Four post-pulse visits followed at 2, 5, 10 and 25 days. Collars in a separate unlabelled plot supplied the soil CO₂ background. |
| E4 | https://doi.org/10.1111/1365-2435.12512; Isotope analyses p. 481 and Discussion p. 485, paragraph comparing rhizosphere biomarker and root δ¹³C. | supports | At day 2, δ¹³C was approximately +960‰ in rhizosphere 18:2ω6,9c and +510‰ in maize roots. The separated soil lipid was analysed by compound-specific isotope-ratio mass spectrometry. Its enrichment after the field pulse supports transfer of maize-derived carbon into a fungal-associated lipid. Residual root material could contribute some of the signal. The two reported values are isotope ratios relative to VPDB. The authors did not report a test of their difference. |
| E5 | https://doi.org/10.1111/1365-2435.12512; Methods, pp. 481–482, Eqs. 1–3, Results p. 482 and Fig. 1a p. 484. | supports | At day 2, the fungal-assigned excess tracer mass was 62 ± 28 mg ¹³C m⁻² in rhizosphere soil and 26 ± 14 mg ¹³C m⁻² in bulk soil (means ± SEM). Fig. 1a found greater fungal than bacterial tracer mass in rhizosphere soil on days 5 and 10 (Tukey P ≤ 0.05). The figure reports no significant difference between the soil fractions. Excess mass uses pre-pulse background, an estimated biomass carbon stock and the sampled soil area. Fungal carbon was calculated from marker abundance and bacterial carbon by difference. |
| E6 | https://doi.org/10.1111/1365-2435.12512; Soil sample preparation pp. 480–481 and Table 1 p. 483, bulk and rhizosphere microbial biomass rows. | supports | Table 1 reports time-averaged microbial biomass carbon of 28.9 ± 16.0 g C m⁻² in bulk soil and 20.9 ± 7.9 g C m⁻² in rhizosphere soil (means ± SEM). These standing stocks were estimated from the fumigated-minus-unfumigated soil carbon difference using an extraction-efficiency correction of 0.45. The tracer mass in Fig. 1a was calculated separately. |

## Limits And Additional Notes

- The plots were all in one cropped field. Fresh plants and soil were taken at successive visits within the same plots.
- The 18:2ω6,9c marker can include root lipids. The authors interpreted the large signal relative to whole-root δ¹³C as principally fungal. Individual taxa, routes of transfer and gross flux through biomass were unresolved.
- Tracer mass per square metre depends on assigned biomass pools and marker conversions. The study estimated fungal carbon from lipid mass and bacterial carbon as the remainder of the fumigation-derived microbial stock.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T112143Z-goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Plant carbon in microbial lipids and biomass of a Göttingen maize field
started_at: '2026-12-20T11:20:36.417628Z'
finished_at: '2026-12-20T11:21:43.413693Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Check the paired soil fractions, field plot denominator and
    natural-abundance background against the primary Methods, Fig. 1a, Table 1 and
    Discussion.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two days after the field pulse, the fungal-associated 18:2ω6,9c lipid in
  rhizosphere soil had a δ¹³C of approximately +960‰ and the sampled maize roots approximately
  +510‰. The source also estimated excess tracer mass in fungal and bacterial biomass
  from the plot measurements.
source:
  git_revision: 96043694eca76aa23c54633a231b8e9ed70f679b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_land.yaml
    sha256: 7d30fff863dab814017173bcf72dba7f4f35d3a59bc6279602b5e11dadcf501f
    role: target
  - path: reviews/structured/20261219T203214Z-boigneville-arable-tillage-and-community-profiles/review.yaml
    sha256: 6e1060c9404e07eb4adade59820e4f22636125b8dbc58410ff2cabcdb3d0c8ca
    role: context
targets:
- target_id: ENVO:01001177
  label: arable land
  path: data/habitats/terrestrial/arable_land.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
scope:
  description: Four plots within one loamy Luvisol field growing maize near Göttingen,
    Germany. Rhizosphere and bulk soil from 0–10 cm were distinguished within each
    plot.
  selection: The authors traced carbon from field-grown maize into a fungal-associated
    phospholipid measured in the soil adhering to its roots. Bulk soil and rhizosphere
    pool estimates were reported separately.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001177
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_land.yaml
  locator: Native identity and source attestation
  summary: The authors traced carbon from field-grown maize into a fungal-associated
    phospholipid measured in the soil adhering to its roots. Bulk soil and rhizosphere
    pool estimates were reported separately.
  snapshot_sha256: 7d30fff863dab814017173bcf72dba7f4f35d3a59bc6279602b5e11dadcf501f
  accessed_at: '2026-12-20T11:21:43.413693Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.12512
  locator: Materials and methods, field and sample preparation, p. 480.
  summary: In July 2010, investigators sampled the top 0–10 cm of a loamy Luvisol
    in one arable field growing maize near Göttingen at silking. Soil detached from
    handpicked roots by light shaking was designated rhizosphere soil. Bulk soil was
    sampled separately.
  snapshot_sha256: 5d0e85754bdf758cedd661bde40373c64c61f1047db8c4e7c71e5b6ac6f7c1c5
  accessed_at: '2026-12-20T11:21:43.413693Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.12512
  locator: Field sampling p. 480 and Calculations, Eq. 1, p. 481.
  summary: Four 1 m² field plots contained nine maize plants each. At each visit investigators
    sampled one plant and soil at its position in each plot. Natural-abundance samples
    taken shortly before the pulse supplied isotope backgrounds for the individual
    pools. Four post-pulse visits followed at 2, 5, 10 and 25 days. Collars in a separate
    unlabelled plot supplied the soil CO₂ background.
  snapshot_sha256: 5d0e85754bdf758cedd661bde40373c64c61f1047db8c4e7c71e5b6ac6f7c1c5
  accessed_at: '2026-12-20T11:21:43.413693Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.12512
  locator: Isotope analyses p. 481 and Discussion p. 485, paragraph comparing rhizosphere
    biomarker and root δ¹³C.
  summary: At day 2, δ¹³C was approximately +960‰ in rhizosphere 18:2ω6,9c and +510‰
    in maize roots. The separated soil lipid was analysed by compound-specific isotope-ratio
    mass spectrometry. Its enrichment after the field pulse supports transfer of maize-derived
    carbon into a fungal-associated lipid. Residual root material could contribute
    some of the signal. The two reported values are isotope ratios relative to VPDB.
    The authors did not report a test of their difference.
  snapshot_sha256: 5d0e85754bdf758cedd661bde40373c64c61f1047db8c4e7c71e5b6ac6f7c1c5
  accessed_at: '2026-12-20T11:21:43.413693Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.12512
  locator: Methods, pp. 481–482, Eqs. 1–3, Results p. 482 and Fig. 1a p. 484.
  summary: At day 2, the fungal-assigned excess tracer mass was 62 ± 28 mg ¹³C m⁻²
    in rhizosphere soil and 26 ± 14 mg ¹³C m⁻² in bulk soil (means ± SEM). Fig. 1a
    found greater fungal than bacterial tracer mass in rhizosphere soil on days 5
    and 10 (Tukey P ≤ 0.05). The figure reports no significant difference between
    the soil fractions. Excess mass uses pre-pulse background, an estimated biomass
    carbon stock and the sampled soil area. Fungal carbon was calculated from marker
    abundance and bacterial carbon by difference.
  snapshot_sha256: 5d0e85754bdf758cedd661bde40373c64c61f1047db8c4e7c71e5b6ac6f7c1c5
  accessed_at: '2026-12-20T11:21:43.413693Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/1365-2435.12512
  locator: Soil sample preparation pp. 480–481 and Table 1 p. 483, bulk and rhizosphere
    microbial biomass rows.
  summary: Table 1 reports time-averaged microbial biomass carbon of 28.9 ± 16.0 g
    C m⁻² in bulk soil and 20.9 ± 7.9 g C m⁻² in rhizosphere soil (means ± SEM). These
    standing stocks were estimated from the fumigated-minus-unfumigated soil carbon
    difference using an extraction-efficiency correction of 0.45. The tracer mass
    in Fig. 1a was calculated separately.
  snapshot_sha256: 5d0e85754bdf758cedd661bde40373c64c61f1047db8c4e7c71e5b6ac6f7c1c5
  accessed_at: '2026-12-20T11:21:43.413693Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_land.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Was newly assimilated maize carbon recovered in microbial lipids of the cultivated
    field soil?
  outcome: supported
  summary: Two days after the field pulse, the fungal-associated 18:2ω6,9c lipid in
    rhizosphere soil had a δ¹³C of approximately +960‰ and the sampled maize roots
    approximately +510‰. The source also estimated excess tracer mass in fungal and
    bacterial biomass from the plot measurements.
  target_ids:
  - ENVO:01001177
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: goettingen-arable-maize-field-and-plant-carbon-in-soil-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The three earlier graphs concern tillage responses and field soil stocks
    or loss. The Göttingen maize pulse traces plant carbon into soil microbial lipids
    in an independently sampled arable field.
  description: Two days after the field pulse, the fungal-associated 18:2ω6,9c lipid
    in rhizosphere soil had a δ¹³C of approximately +960‰ and the sampled maize roots
    approximately +510‰. The source also estimated excess tracer mass in fungal and
    bacterial biomass from the plot measurements.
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
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured rhizosphere lipid signal, field design, estimated
    microbial tracer pools and separately measured biomass stock.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify four field plots with repeated destructive samples at one site.
  - Distinguish a compound isotope ratio from excess tracer per area and standing
    biomass per area.
  - Retain the three preceding studies and their measured endpoints.
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
limitations:
- The plots were all in one cropped field. Fresh plants and soil were taken at successive
  visits within the same plots.
- The 18:2ω6,9c marker can include root lipids. The authors interpreted the large
  signal relative to whole-root δ¹³C as principally fungal. Individual taxa, routes
  of transfer and gross flux through biomass were unresolved.
- Tracer mass per square metre depends on assigned biomass pools and marker conversions.
  The study estimated fungal carbon from lipid mass and bacterial carbon as the remainder
  of the fumigation-derived microbial stock.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T203214Z-boigneville-arable-tillage-and-community-profiles
  relationship: follows_up
```
