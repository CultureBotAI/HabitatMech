# Nitrogen supply and bacterial communities in surface-sterilized maize roots

- Review: 20261217T135730Z-zhao-maize-root-nitrogen-and-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:56:27.812604Z
- Finished UTC: 2026-12-17T13:57:30.243644Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Field nitrogen supply accounted for 6% of variation in bacterial community composition on analysis of surface-sterilized maize roots from Zhao County. The same samples showed no detectable nitrogen effect on Shannon diversity. Host genotype also explained variation after the researchers excluded sequences assigned to plant organelles.

## Scope And Provenance

Field nitrogen and genotype differences in bacterial diversity and composition in surface-sterilized maize roots at flowering.

Selection: The reviewed BacDive source is a surface-sterilized plant part, mapped narrowly to ENVO:01001057. It has 156 strain assertions and 151 candidate taxa. The native frozen taxon list includes Runella zeae DSM 19591. The DSMZ collection identifies surface-sterilized maize stems from Madison, Wisconsin, as its source. The Zhao County root samples constitute a separate example of the same material class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.27fe5ab8fb | data/habitats/other/sterilized_plant_part.yaml | generated | Sterilized-plant-part |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:BACDIVE.27fe5ab8fb | The native validation passed. |
| overlay | passed | True | habitatmech:BACDIVE.27fe5ab8fb | The native validation passed. |
| strict | passed | True | habitatmech:BACDIVE.27fe5ab8fb | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen supply and bacterial communities in maize root tissue

evidence: supported. Targets: habitatmech:BACDIVE.27fe5ab8fb.

In summer 2024 in Zhao County, Hebei, Ren and colleagues sampled flowering maize roots after removing the surrounding soil and surface-sterilizing the tissue. Three multi-plant root composites per nitrogen regime and genotype gave 24 intended samples across four inbred lines. Twenty-three root composites passed quality control. Roots from plots receiving no added nitrogen or 240 kg N per hectare as urea differed in bacterial community composition at flowering. After excluding sequences assigned to plant organelles, nitrogen accounted for 6% of Bray–Curtis variation (PERMANOVA pseudo-F = 1.59, P = 0.011). The analyses used relative sequence abundances. After excluding organelle sequences, maize inbred line accounted for 18% of Bray–Curtis variation in root bacterial composition (pseudo-F = 1.50, P = 0.002). The genotype result was sensitive to this filtering step. The nitrogen-by-genotype interaction had R² = 0.14, pseudo-F = 1.14 and P = 0.127. Shannon diversity in the root samples ranged from about 1.0 to 5.5. The two-way ANOVA on the organelle-filtered root dataset detected no nitrogen main effect (F = 0.266, P = 0.613).

## Findings

### F1: Field nitrogen supply explained variation in maize root bacterial composition

minor / open / confirmed; issue key: zhao-maize-root-nitrogen-and-community.

In summer 2024 in Zhao County, Hebei, Ren and colleagues sampled flowering maize roots after removing the surrounding soil and surface-sterilizing the tissue. Three multi-plant root composites per nitrogen regime and genotype gave 24 intended samples across four inbred lines. Twenty-three root composites passed quality control. Roots from plots receiving no added nitrogen or 240 kg N per hectare as urea differed in bacterial community composition at flowering. After excluding sequences assigned to plant organelles, nitrogen accounted for 6% of Bray–Curtis variation (PERMANOVA pseudo-F = 1.59, P = 0.011). The analyses used relative sequence abundances. After excluding organelle sequences, maize inbred line accounted for 18% of Bray–Curtis variation in root bacterial composition (pseudo-F = 1.50, P = 0.002). The genotype result was sensitive to this filtering step. The nitrogen-by-genotype interaction had R² = 0.14, pseudo-F = 1.14 and P = 0.127. Shannon diversity in the root samples ranged from about 1.0 to 5.5. The two-way ANOVA on the organelle-filtered root dataset detected no nitrogen main effect (F = 0.266, P = 0.613).

## Recommended Actions And Acceptance Checks

### ACT1

Represent the observed root community responses and the within-sample diversity result, with the sample counts and limits of the material assignment.

- Verify field exposure, pooled units, quality-control sample count and the source material.
- Verify the root-only variance fractions, main effects, interaction and Shannon test in the original Results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/sterilized_plant_part.yaml; Native identity and source attestation | supports | The reviewed BacDive source is a surface-sterilized plant part, mapped narrowly to ENVO:01001057. It has 156 strain assertions and 151 candidate taxa. The native frozen taxon list includes Runella zeae DSM 19591. The DSMZ collection identifies surface-sterilized maize stems from Madison, Wisconsin, as its source. The Zhao County root samples constitute a separate example of the same material class. |
| E2 | https://doi.org/10.32604/phyton.2026.090808; Sections 2.1 and 3.1, field design, tissue and retained samples | supports | In summer 2024 in Zhao County, Hebei, Ren and colleagues sampled flowering maize roots after removing the surrounding soil and surface-sterilizing the tissue. Three multi-plant root composites per nitrogen regime and genotype gave 24 intended samples across four inbred lines. Twenty-three root composites passed quality control. |
| E3 | https://doi.org/10.32604/phyton.2026.090808; Section 3.4, mean relative abundance in EP root samples | supports | Across the root samples, the reported mean relative abundances of Proteobacteria, Actinobacteriota and Bacteroidota were 57.5%, 17.4% and 6.8%, respectively. These values describe the community profiled in the root material by 16S rRNA gene sequencing. |
| E4 | https://doi.org/10.32604/phyton.2026.090808; Sections 2.1 and 3.3, organelle-filtered EP PERMANOVA | supports | Roots from plots receiving no added nitrogen or 240 kg N per hectare as urea differed in bacterial community composition at flowering. After excluding sequences assigned to plant organelles, nitrogen accounted for 6% of Bray–Curtis variation (PERMANOVA pseudo-F = 1.59, P = 0.011). The analyses used relative sequence abundances. |
| E5 | https://doi.org/10.32604/phyton.2026.090808; Section 3.3, organelle-filtered EP genotype and interaction tests | supports | After excluding organelle sequences, maize inbred line accounted for 18% of Bray–Curtis variation in root bacterial composition (pseudo-F = 1.50, P = 0.002). The genotype result was sensitive to this filtering step. The nitrogen-by-genotype interaction had R² = 0.14, pseudo-F = 1.14 and P = 0.127. |
| E6 | https://doi.org/10.32604/phyton.2026.090808; Section 3.2 and Figure 1B, root Shannon index and factorial ANOVA | supports | Shannon diversity in the root samples ranged from about 1.0 to 5.5. The two-way ANOVA on the organelle-filtered root dataset detected no nitrogen main effect (F = 0.266, P = 0.613). |
| E7 | https://www.dsmz.de/collection/catalogue/details/culture/DSM-19591; DSM 19591 collection fields Isolated from and Country | supports | The native frozen taxon list includes Runella zeae DSM 19591. The DSMZ collection identifies surface-sterilized maize stems from Madison, Wisconsin, as its source. The Zhao County root samples constitute a separate example of the same material class. |

## Limits And Additional Notes

- The results describe a single Chinese field and season. The study reports three pooled root samples per genotype and nitrogen combination, with no independent plot count or randomization specified. Phosphorus and potassium applications were common to both nitrogen regimes.
- The authors did not independently validate removal of exterior microorganisms. Residual root-surface material may contribute to the profiles. Separately collected root-zone soil and excluded rhizosphere soil are outside this graph.
- The study measured bacterial marker composition and diversity. Relative read abundances cannot establish absolute cell numbers, nitrogen fixation, root nitrogen transfer or the activity of the predicted pathways. The Wisconsin stem collection and the Chinese field experiment have separate plant parts and sample identities.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T135730Z-zhao-maize-root-nitrogen-and-community
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen supply and bacterial communities in surface-sterilized maize roots
started_at: '2026-12-17T13:56:27.812604Z'
finished_at: '2026-12-17T13:57:30.243644Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the author PDF, checked the figures and factorial tests
    and matched the frozen BacDive material against a DSMZ deposit. A second reader
    verified the field design and the root-only organelle-filtered results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Field nitrogen supply accounted for 6% of variation in bacterial community
  composition on analysis of surface-sterilized maize roots from Zhao County. The
  same samples showed no detectable nitrogen effect on Shannon diversity. Host genotype
  also explained variation after the researchers excluded sequences assigned to plant
  organelles.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/other/sterilized_plant_part.yaml
    sha256: abaa97c8c6aa50c2a5dc005b3b462f24f9cb537f7f0e37a4ebddf46fc173b4e3
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
targets:
- target_id: habitatmech:BACDIVE.27fe5ab8fb
  label: Sterilized-plant-part
  path: data/habitats/other/sterilized_plant_part.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sterilized_plant_part.yaml
    role: Authoritative study graph
scope:
  description: Field nitrogen and genotype differences in bacterial diversity and
    composition in surface-sterilized maize roots at flowering.
  selection: The reviewed BacDive source is a surface-sterilized plant part, mapped
    narrowly to ENVO:01001057. It has 156 strain assertions and 151 candidate taxa.
    The native frozen taxon list includes Runella zeae DSM 19591. The DSMZ collection
    identifies surface-sterilized maize stems from Madison, Wisconsin, as its source.
    The Zhao County root samples constitute a separate example of the same material
    class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.27fe5ab8fb
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/sterilized_plant_part.yaml
  locator: Native identity and source attestation
  summary: The reviewed BacDive source is a surface-sterilized plant part, mapped
    narrowly to ENVO:01001057. It has 156 strain assertions and 151 candidate taxa.
    The native frozen taxon list includes Runella zeae DSM 19591. The DSMZ collection
    identifies surface-sterilized maize stems from Madison, Wisconsin, as its source.
    The Zhao County root samples constitute a separate example of the same material
    class.
  snapshot_sha256: abaa97c8c6aa50c2a5dc005b3b462f24f9cb537f7f0e37a4ebddf46fc173b4e3
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.32604/phyton.2026.090808
  locator: Sections 2.1 and 3.1, field design, tissue and retained samples
  summary: In summer 2024 in Zhao County, Hebei, Ren and colleagues sampled flowering
    maize roots after removing the surrounding soil and surface-sterilizing the tissue.
    Three multi-plant root composites per nitrogen regime and genotype gave 24 intended
    samples across four inbred lines. Twenty-three root composites passed quality
    control.
  snapshot_sha256: 48ff2642715bd869395994e3af73af9c8309074b194758aa0974bdc9ecddf43a
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.32604/phyton.2026.090808
  locator: Section 3.4, mean relative abundance in EP root samples
  summary: Across the root samples, the reported mean relative abundances of Proteobacteria,
    Actinobacteriota and Bacteroidota were 57.5%, 17.4% and 6.8%, respectively. These
    values describe the community profiled in the root material by 16S rRNA gene sequencing.
  snapshot_sha256: 48ff2642715bd869395994e3af73af9c8309074b194758aa0974bdc9ecddf43a
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.32604/phyton.2026.090808
  locator: Sections 2.1 and 3.3, organelle-filtered EP PERMANOVA
  summary: Roots from plots receiving no added nitrogen or 240 kg N per hectare as
    urea differed in bacterial community composition at flowering. After excluding
    sequences assigned to plant organelles, nitrogen accounted for 6% of Bray–Curtis
    variation (PERMANOVA pseudo-F = 1.59, P = 0.011). The analyses used relative sequence
    abundances.
  snapshot_sha256: 48ff2642715bd869395994e3af73af9c8309074b194758aa0974bdc9ecddf43a
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.32604/phyton.2026.090808
  locator: Section 3.3, organelle-filtered EP genotype and interaction tests
  summary: After excluding organelle sequences, maize inbred line accounted for 18%
    of Bray–Curtis variation in root bacterial composition (pseudo-F = 1.50, P = 0.002).
    The genotype result was sensitive to this filtering step. The nitrogen-by-genotype
    interaction had R² = 0.14, pseudo-F = 1.14 and P = 0.127.
  snapshot_sha256: 48ff2642715bd869395994e3af73af9c8309074b194758aa0974bdc9ecddf43a
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.32604/phyton.2026.090808
  locator: Section 3.2 and Figure 1B, root Shannon index and factorial ANOVA
  summary: Shannon diversity in the root samples ranged from about 1.0 to 5.5. The
    two-way ANOVA on the organelle-filtered root dataset detected no nitrogen main
    effect (F = 0.266, P = 0.613).
  snapshot_sha256: 48ff2642715bd869395994e3af73af9c8309074b194758aa0974bdc9ecddf43a
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://www.dsmz.de/collection/catalogue/details/culture/DSM-19591
  locator: DSM 19591 collection fields Isolated from and Country
  summary: The native frozen taxon list includes Runella zeae DSM 19591. The DSMZ
    collection identifies surface-sterilized maize stems from Madison, Wisconsin,
    as its source. The Zhao County root samples constitute a separate example of the
    same material class.
  snapshot_sha256: a95af178a35d4b2aea5d5a6e2df2ac4992b6cfffd01ae81326a92fd264f7f1da
  accessed_at: '2026-12-17T13:57:30.243644Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/sterilized_plant_part.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.27fe5ab8fb
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/zhao-maize-root-nitrogen-and-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.27fe5ab8fb
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/zhao-maize-root-nitrogen-and-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/zhao-maize-root-nitrogen-and-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.27fe5ab8fb
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen supply and bacterial communities in maize root tissue
  outcome: supported
  summary: In summer 2024 in Zhao County, Hebei, Ren and colleagues sampled flowering
    maize roots after removing the surrounding soil and surface-sterilizing the tissue.
    Three multi-plant root composites per nitrogen regime and genotype gave 24 intended
    samples across four inbred lines. Twenty-three root composites passed quality
    control. Roots from plots receiving no added nitrogen or 240 kg N per hectare
    as urea differed in bacterial community composition at flowering. After excluding
    sequences assigned to plant organelles, nitrogen accounted for 6% of Bray–Curtis
    variation (PERMANOVA pseudo-F = 1.59, P = 0.011). The analyses used relative sequence
    abundances. After excluding organelle sequences, maize inbred line accounted for
    18% of Bray–Curtis variation in root bacterial composition (pseudo-F = 1.50, P
    = 0.002). The genotype result was sensitive to this filtering step. The nitrogen-by-genotype
    interaction had R² = 0.14, pseudo-F = 1.14 and P = 0.127. Shannon diversity in
    the root samples ranged from about 1.0 to 5.5. The two-way ANOVA on the organelle-filtered
    root dataset detected no nitrogen main effect (F = 0.266, P = 0.613).
  target_ids:
  - habitatmech:BACDIVE.27fe5ab8fb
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
  issue_key: zhao-maize-root-nitrogen-and-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field nitrogen supply explained variation in maize root bacterial composition
  description: In summer 2024 in Zhao County, Hebei, Ren and colleagues sampled flowering
    maize roots after removing the surrounding soil and surface-sterilizing the tissue.
    Three multi-plant root composites per nitrogen regime and genotype gave 24 intended
    samples across four inbred lines. Twenty-three root composites passed quality
    control. Roots from plots receiving no added nitrogen or 240 kg N per hectare
    as urea differed in bacterial community composition at flowering. After excluding
    sequences assigned to plant organelles, nitrogen accounted for 6% of Bray–Curtis
    variation (PERMANOVA pseudo-F = 1.59, P = 0.011). The analyses used relative sequence
    abundances. After excluding organelle sequences, maize inbred line accounted for
    18% of Bray–Curtis variation in root bacterial composition (pseudo-F = 1.50, P
    = 0.002). The genotype result was sensitive to this filtering step. The nitrogen-by-genotype
    interaction had R² = 0.14, pseudo-F = 1.14 and P = 0.127. Shannon diversity in
    the root samples ranged from about 1.0 to 5.5. The two-way ANOVA on the organelle-filtered
    root dataset detected no nitrogen main effect (F = 0.266, P = 0.613).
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
  - habitatmech:BACDIVE.27fe5ab8fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sterilized_plant_part.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the observed root community responses and the within-sample
    diversity result, with the sample counts and limits of the material assignment.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field exposure, pooled units, quality-control sample count and the source
    material.
  - Verify the root-only variance fractions, main effects, interaction and Shannon
    test in the original Results.
  target_ids:
  - habitatmech:BACDIVE.27fe5ab8fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sterilized_plant_part.yaml
    role: Authoritative study graph
limitations:
- The results describe a single Chinese field and season. The study reports three
  pooled root samples per genotype and nitrogen combination, with no independent plot
  count or randomization specified. Phosphorus and potassium applications were common
  to both nitrogen regimes.
- The authors did not independently validate removal of exterior microorganisms. Residual
  root-surface material may contribute to the profiles. Separately collected root-zone
  soil and excluded rhizosphere soil are outside this graph.
- The study measured bacterial marker composition and diversity. Relative read abundances
  cannot establish absolute cell numbers, nitrogen fixation, root nitrogen transfer
  or the activity of the predicted pathways. The Wisconsin stem collection and the
  Chinese field experiment have separate plant parts and sample identities.
related_reviews: []
```
