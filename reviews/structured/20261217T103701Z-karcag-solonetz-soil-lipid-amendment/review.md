# Phosphogypsum amendment and rhizosphere microbial lipids in Karcag Solonetz

- Review: 20261217T103701Z-karcag-solonetz-soil-lipid-amendment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:34:20.051313Z
- Finished UTC: 2026-12-17T10:37:01.840571Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After two wheat crops, pots receiving a low phosphogypsum dose in the first year or in both years had more total phospholipid fatty acids and higher concentrations of the 16:1ω5 marker than unamended pots. The summed 10-methyl markers increased only in the annually amended group among these three treatments.

## Scope And Provenance

Postharvest wheat rhizosphere from the Karcag Solonetz arm of a two-year planted pot experiment performed at Debrecen.

Selection: The source soil was classified as Solonetz at Karcag, Hungary. Its profile had a deep solonetzic layer. Investigators transferred the upper 0–30 cm to pots and subsequently sampled soil from the wheat rhizosphere. This study provides an independent example of the soil class; the four GOLD organism assertions have their own provenance.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ac7fe1b0d40822cadf6c4c5e599d5521b4bbd973.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002255 | data/habitats/terrestrial/solonetz.yaml | generated | solonetz |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002255 | The native validation passed. |
| overlay | passed | True | ENVO:00002255 | The native validation passed. |
| strict | passed | True | ENVO:00002255 | The native validation passed. |

## Scientific And Domain Assessments

### Second-harvest soil lipid contrasts under residual and repeated low-dose amendment

evidence: supported. Targets: ENVO:00002255.

The authors collected 0–30 cm Solonetz at Karcag and grew spring wheat in pots at Debrecen. They compared pots receiving no phosphogypsum, the low dose in 2024 only, or the same dose in both 2024 and 2025 (2 t/ha equivalent per application). After the second harvest they sampled the rhizosphere soil from three pots per arm. All arms received the same nitrogen and potassium fertilization. After the 2025 harvest, total phospholipid fatty acids (PLFA) in wheat rhizosphere soil averaged 220.9, 260.3 and 301.7 nmol/g dry soil in the control, first-year-only and annually amended low-dose arms, respectively (Figure 2, Tukey groups A, B and C; three pots per arm). The 16:1ω5 lipid used as an arbuscular mycorrhizal indicator averaged 10.7 ± 6.0, 37.3 ± 3.4 and 47.3 ± 10.1 nmol/g dry rhizosphere soil in control, first-year-only and annually amended low-dose pots, respectively (Table 12, mean ± SD, groups a, b and b). Both amended arms exceeded the control. The summed 10-methyl lipids used as actinomycete indicators averaged 11.2 ± 0.7, 11.8 ± 0.5 and 14.6 ± 0.6 nmol/g dry rhizosphere soil in the control, first-year-only and annually amended low-dose arms, respectively (Table 12, mean ± SD, groups a, a and b). Only the annual arm exceeded the control for these markers among the three selected arms.

## Findings

### F1: The Solonetz overlay lacks the controlled rhizosphere lipid response to phosphogypsum

minor / open / confirmed; issue key: karcag-solonetz-soil-lipid-amendment.

After two wheat crops, pots receiving a low phosphogypsum dose in the first year or in both years had more total phospholipid fatty acids and higher concentrations of the 16:1ω5 marker than unamended pots. The summed 10-methyl markers increased only in the annually amended group among these three treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three second-harvest wheat rhizosphere lipid measurements from the controlled Karcag Solonetz pot experiment.

- Check the sampled wheat rhizosphere, pot replication, treatment histories, concentration denominator and within-soil group letters against the original.
- Preserve the three existing graphs, historical reviews and four native organism assertions.
- Regenerate the one-owner canary and verify the committed graph, history and source references.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/solonetz.yaml; Native definition, GOLD source occurrence unit and three previous graphs | supports | The source soil was classified as Solonetz at Karcag, Hungary. Its profile had a deep solonetzic layer. Investigators transferred the upper 0–30 cm to pots and subsequently sampled soil from the wheat rhizosphere. This study provides an independent example of the soil class; the four GOLD organism assertions have their own provenance. |
| E2 | https://doi.org/10.3390/agriculture16192066; Sections 2.1–2.5, Tables 1 and 3; treated soil and postharvest sample | supports | The authors collected 0–30 cm Solonetz at Karcag and grew spring wheat in pots at Debrecen. They compared pots receiving no phosphogypsum, the low dose in 2024 only, or the same dose in both 2024 and 2025 (2 t/ha equivalent per application). After the second harvest they sampled the rhizosphere soil from three pots per arm. All arms received the same nitrogen and potassium fertilization. |
| E3 | https://doi.org/10.3390/agriculture16192066; Figure 2, right-hand Solonetz bars, and section 3.2 | supports | After the 2025 harvest, total phospholipid fatty acids (PLFA) in wheat rhizosphere soil averaged 220.9, 260.3 and 301.7 nmol/g dry soil in the control, first-year-only and annually amended low-dose arms, respectively (Figure 2, Tukey groups A, B and C; three pots per arm). |
| E4 | https://doi.org/10.3390/agriculture16192066; Section 2.5 and Table 12, AM fungi, Solonetz column | supports | The 16:1ω5 lipid used as an arbuscular mycorrhizal indicator averaged 10.7 ± 6.0, 37.3 ± 3.4 and 47.3 ± 10.1 nmol/g dry rhizosphere soil in control, first-year-only and annually amended low-dose pots, respectively (Table 12, mean ± SD, groups a, b and b). Both amended arms exceeded the control. |
| E5 | https://doi.org/10.3390/agriculture16192066; Section 2.5 and Table 12, Actinomycetes, Solonetz column | supports | The summed 10-methyl lipids used as actinomycete indicators averaged 11.2 ± 0.7, 11.8 ± 0.5 and 14.6 ± 0.6 nmol/g dry rhizosphere soil in the control, first-year-only and annually amended low-dose arms, respectively (Table 12, mean ± SD, groups a, a and b). Only the annual arm exceeded the control for these markers among the three selected arms. |

## Limits And Additional Notes

- Pots were experimental units in a randomized complete-block design. The six 2024 pots per soil and dose were split into three-pot groups in 2025. The authors measured PLFA only in year two. Differences across the three groups are postharvest treatment contrasts.
- The assay material was wheat rhizosphere soil recovered from transplanted and sieved Karcag topsoil. Pots were outdoors during daylight and sheltered at night; these observations cover a controlled planted mesocosm. The deep solonetzic horizon was described in the source profile without a separate sample from that horizon.
- Total PLFA is a biomass proxy. The indicator lipids do not count cells or colonized roots. The measured concentrations do not identify a microbial mediator of wheat yield. The other-fungal, Gram-negative and Gram-positive indicator columns did not distinguish the three selected treatments.
- Figure 2 gives the within-Solonetz letter groups and absolute total PLFA values. Table 12 gives concentrations and SD. The relative abundances in Figure 3, the Arenosol series and the separate high-dose arms are outside the selected contrasts.
- The older Da’an acetylene microcosm, Kumane field reclamation and Glenside field ripping graphs retain their own designs. The independent soil sample supplies no new link between the four native GOLD organism occurrences and these experimental pots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T103701Z-karcag-solonetz-soil-lipid-amendment
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphogypsum amendment and rhizosphere microbial lipids in Karcag Solonetz
started_at: '2026-12-17T10:34:20.051313Z'
finished_at: '2026-12-17T10:37:01.840571Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The original publisher PDF, printed Figure 2 and Table 12 were
    checked against the methods. A second reader independently verified the selected
    arm values, units and within-soil significance groups.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After two wheat crops, pots receiving a low phosphogypsum dose in the first
  year or in both years had more total phospholipid fatty acids and higher concentrations
  of the 16:1ω5 marker than unamended pots. The summed 10-methyl markers increased
  only in the annually amended group among these three treatments.
source:
  git_revision: ac7fe1b0d40822cadf6c4c5e599d5521b4bbd973
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/solonetz.yaml
    sha256: 303184bd8b00a843f15d5a8f3e6f8e0bae58bd68e00bd3810ca09bf2837c63bf
    role: target
  - path: reviews/structured/20261211T124329Z-leptosol-eutric-solonetz-rebased/review.yaml
    sha256: 97312dc19fe3fc99cac9f0b1db368ecb73f6fa33ad96caf14740931053a3099f
    role: context
  - path: reviews/structured/20261215T190503Z-kumane-solonetz-field-reclamation/review.yaml
    sha256: 9b67ffcc85c73ffde4e757e77b5ac4a8b2db265e81e5b59c98faf58b3a353322
    role: context
  - path: reviews/structured/20261217T015631Z-glenside-solonetz-deep-ripping/review.yaml
    sha256: a2fcc8792492124f9a38b3dda82c6335e92ca52dc7befe83dfac4a85fd8e370c
    role: context
targets:
- target_id: ENVO:00002255
  label: solonetz
  path: data/habitats/terrestrial/solonetz.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
scope:
  description: Postharvest wheat rhizosphere from the Karcag Solonetz arm of a two-year
    planted pot experiment performed at Debrecen.
  selection: The source soil was classified as Solonetz at Karcag, Hungary. Its profile
    had a deep solonetzic layer. Investigators transferred the upper 0–30 cm to pots
    and subsequently sampled soil from the wheat rhizosphere. This study provides
    an independent example of the soil class; the four GOLD organism assertions have
    their own provenance.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002255
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/solonetz.yaml
  locator: Native definition, GOLD source occurrence unit and three previous graphs
  summary: The source soil was classified as Solonetz at Karcag, Hungary. Its profile
    had a deep solonetzic layer. Investigators transferred the upper 0–30 cm to pots
    and subsequently sampled soil from the wheat rhizosphere. This study provides
    an independent example of the soil class; the four GOLD organism assertions have
    their own provenance.
  snapshot_sha256: 303184bd8b00a843f15d5a8f3e6f8e0bae58bd68e00bd3810ca09bf2837c63bf
  accessed_at: '2026-12-17T10:37:01.840571Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/agriculture16192066
  locator: Sections 2.1–2.5, Tables 1 and 3; treated soil and postharvest sample
  summary: The authors collected 0–30 cm Solonetz at Karcag and grew spring wheat
    in pots at Debrecen. They compared pots receiving no phosphogypsum, the low dose
    in 2024 only, or the same dose in both 2024 and 2025 (2 t/ha equivalent per application).
    After the second harvest they sampled the rhizosphere soil from three pots per
    arm. All arms received the same nitrogen and potassium fertilization.
  snapshot_sha256: 14dc825bb68d8031ce898df41385ce79d4fc1098b81cd414dd5ffd0450f2e0e3
  accessed_at: '2026-12-17T10:37:01.840571Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/agriculture16192066
  locator: Figure 2, right-hand Solonetz bars, and section 3.2
  summary: After the 2025 harvest, total phospholipid fatty acids (PLFA) in wheat
    rhizosphere soil averaged 220.9, 260.3 and 301.7 nmol/g dry soil in the control,
    first-year-only and annually amended low-dose arms, respectively (Figure 2, Tukey
    groups A, B and C; three pots per arm).
  snapshot_sha256: 14dc825bb68d8031ce898df41385ce79d4fc1098b81cd414dd5ffd0450f2e0e3
  accessed_at: '2026-12-17T10:37:01.840571Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/agriculture16192066
  locator: Section 2.5 and Table 12, AM fungi, Solonetz column
  summary: The 16:1ω5 lipid used as an arbuscular mycorrhizal indicator averaged 10.7
    ± 6.0, 37.3 ± 3.4 and 47.3 ± 10.1 nmol/g dry rhizosphere soil in control, first-year-only
    and annually amended low-dose pots, respectively (Table 12, mean ± SD, groups
    a, b and b). Both amended arms exceeded the control.
  snapshot_sha256: 14dc825bb68d8031ce898df41385ce79d4fc1098b81cd414dd5ffd0450f2e0e3
  accessed_at: '2026-12-17T10:37:01.840571Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/agriculture16192066
  locator: Section 2.5 and Table 12, Actinomycetes, Solonetz column
  summary: The summed 10-methyl lipids used as actinomycete indicators averaged 11.2
    ± 0.7, 11.8 ± 0.5 and 14.6 ± 0.6 nmol/g dry rhizosphere soil in the control, first-year-only
    and annually amended low-dose arms, respectively (Table 12, mean ± SD, groups
    a, a and b). Only the annual arm exceeded the control for these markers among
    the three selected arms.
  snapshot_sha256: 14dc825bb68d8031ce898df41385ce79d4fc1098b81cd414dd5ffd0450f2e0e3
  accessed_at: '2026-12-17T10:37:01.840571Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/solonetz.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/karcag-solonetz-soil-lipid-amendment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/karcag-solonetz-soil-lipid-amendment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/karcag-solonetz-soil-lipid-amendment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002255
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Second-harvest soil lipid contrasts under residual and repeated low-dose
    amendment
  outcome: supported
  summary: The authors collected 0–30 cm Solonetz at Karcag and grew spring wheat
    in pots at Debrecen. They compared pots receiving no phosphogypsum, the low dose
    in 2024 only, or the same dose in both 2024 and 2025 (2 t/ha equivalent per application).
    After the second harvest they sampled the rhizosphere soil from three pots per
    arm. All arms received the same nitrogen and potassium fertilization. After the
    2025 harvest, total phospholipid fatty acids (PLFA) in wheat rhizosphere soil
    averaged 220.9, 260.3 and 301.7 nmol/g dry soil in the control, first-year-only
    and annually amended low-dose arms, respectively (Figure 2, Tukey groups A, B
    and C; three pots per arm). The 16:1ω5 lipid used as an arbuscular mycorrhizal
    indicator averaged 10.7 ± 6.0, 37.3 ± 3.4 and 47.3 ± 10.1 nmol/g dry rhizosphere
    soil in control, first-year-only and annually amended low-dose pots, respectively
    (Table 12, mean ± SD, groups a, b and b). Both amended arms exceeded the control.
    The summed 10-methyl lipids used as actinomycete indicators averaged 11.2 ± 0.7,
    11.8 ± 0.5 and 14.6 ± 0.6 nmol/g dry rhizosphere soil in the control, first-year-only
    and annually amended low-dose arms, respectively (Table 12, mean ± SD, groups
    a, a and b). Only the annual arm exceeded the control for these markers among
    the three selected arms.
  target_ids:
  - ENVO:00002255
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: karcag-solonetz-soil-lipid-amendment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Solonetz overlay lacks the controlled rhizosphere lipid response to phosphogypsum
  description: After two wheat crops, pots receiving a low phosphogypsum dose in the
    first year or in both years had more total phospholipid fatty acids and higher
    concentrations of the 16:1ω5 marker than unamended pots. The summed 10-methyl
    markers increased only in the annually amended group among these three treatments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three second-harvest wheat rhizosphere lipid measurements from
    the controlled Karcag Solonetz pot experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the sampled wheat rhizosphere, pot replication, treatment histories, concentration
    denominator and within-soil group letters against the original.
  - Preserve the three existing graphs, historical reviews and four native organism
    assertions.
  - Regenerate the one-owner canary and verify the committed graph, history and source
    references.
  target_ids:
  - ENVO:00002255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solonetz.yaml
    role: Authoritative study graph
limitations:
- Pots were experimental units in a randomized complete-block design. The six 2024
  pots per soil and dose were split into three-pot groups in 2025. The authors measured
  PLFA only in year two. Differences across the three groups are postharvest treatment
  contrasts.
- The assay material was wheat rhizosphere soil recovered from transplanted and sieved
  Karcag topsoil. Pots were outdoors during daylight and sheltered at night; these
  observations cover a controlled planted mesocosm. The deep solonetzic horizon was
  described in the source profile without a separate sample from that horizon.
- Total PLFA is a biomass proxy. The indicator lipids do not count cells or colonized
  roots. The measured concentrations do not identify a microbial mediator of wheat
  yield. The other-fungal, Gram-negative and Gram-positive indicator columns did not
  distinguish the three selected treatments.
- Figure 2 gives the within-Solonetz letter groups and absolute total PLFA values.
  Table 12 gives concentrations and SD. The relative abundances in Figure 3, the Arenosol
  series and the separate high-dose arms are outside the selected contrasts.
- The older Da’an acetylene microcosm, Kumane field reclamation and Glenside field
  ripping graphs retain their own designs. The independent soil sample supplies no
  new link between the four native GOLD organism occurrences and these experimental
  pots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T015631Z-glenside-solonetz-deep-ripping
  relationship: The latest review covers soil salt chemistry after ripping at Glenside.
    The prior Kumane study covers exchangeable sodium after field reclamation, and
    the Da’an acetylene experiment covers oxidized nitrogen. The three earlier graphs
    are retained.
```
