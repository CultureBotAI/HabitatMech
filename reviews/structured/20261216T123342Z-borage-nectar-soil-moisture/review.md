# Soil watering and floral nectar of borage

- Review: 20261216T123342Z-borage-nectar-soil-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T12:31:54.008415Z
- Finished UTC: 2026-12-16T12:33:42.674632Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Descamps et al. compared daily and twice-weekly watering within each of three growth chambers. In the 21 °C day/19 °C night chamber, pots had about 30% substrate water content with daily watering and below 15% with restricted watering. The potting medium was equal parts sand and peat compost. Twelve borage plants were allocated per watering-by-temperature group. The Methods describe seven flowers per treatment in weeks 2–3, and Figure 2 identifies seven plants per treatment and labels the result at three weeks. Within the 21 °C chamber, the mean nectar volume was 6.1 ± 0.5 µL per flower under daily watering and approximately 3.2 µL under restricted watering. The corresponding total sugar mass was 3.57 ± 0.28 mg and approximately 2.0 mg per flower. The well-watered values and their SE are printed in Results. The restricted-water means are read from Figure 2A and C. Distinct compact-letter groups indicate pairwise P &lt; 0.05 for each endpoint.

## Scope And Provenance

Check matched-water evidence in floral nectar and distinguish prior composition-survey claims.

Selection: BTO:0000537 denotes nectar secreted by plant nectaries. Its floral GOLD path contributes one organism assertion and PREGO records 226 taxon assertions. This independent experiment examined borage floral nectar. Its results apply to the measured host and growth conditions. The insect-regurgitated nectar owner represents a different material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0000537 | data/habitats/host_associated/nectar.yaml | generated | nectar |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0000537 | The native validation passed. |
| overlay | passed | True | BTO:0000537 | The native validation passed. |
| strict | passed | True | BTO:0000537 | The native validation passed. |

## Scientific And Domain Assessments

### Borage nectar volume and sugar mass per flower

evidence: supported. Targets: BTO:0000537.

Within the 21 °C chamber, the mean nectar volume was 6.1 ± 0.5 µL per flower under daily watering and approximately 3.2 µL under restricted watering. The corresponding total sugar mass was 3.57 ± 0.28 mg and approximately 2.0 mg per flower. The well-watered values and their SE are printed in Results. The restricted-water means are read from Figure 2A and C. Distinct compact-letter groups indicate pairwise P &lt; 0.05 for each endpoint. Nectar column length gave the volume per flower, a refractometer gave the sugar concentration in °Brix, and volume, °Brix and sucrose-solution density gave the calculated sugar mass per flower.

## Findings

### F1: The nectar record lacks direct evidence for soil-water effects on nectar quantity

minor / open / confirmed; issue key: borage-nectar-soil-moisture.

The three edges of the legacy microbial graph have no support ratings and do not quantify a controlled soil-water response in nectar.

### F2: Two nectar evidence citations have incorrect attribution

minor / open / confirmed; issue key: nectar-legacy-bibliographic-attribution.

The first edge names another author and year for Sharaby et al. (2020). Its Lievens et al. (2015) note identifies the wrong journal.

### F3: The tobacco-tree field survey supports composition associations, while the graph asserts additional mechanisms

minor / open / confirmed; issue key: nectar-legacy-survey-direction-and-endpoints.

The abstract distinguishes bacterial community profiles and site covariates from background about nectar volatiles and pollinators. The evidence does not establish that the nectar maintains site climate, that joint bacterial and fungal selection was tested, or that pollinator attractiveness was measured in this survey.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured borage nectar volume and calculated sugar mass per flower under different watering regimes within the 21 °C chamber.

- Check the same-temperature contrast, sampling units and plotted mean estimates against Figure 2.
- Preserve the existing graph, source rows, taxa, and history; reproduce the exact forced canary.

### ACT2

Audit and correct the existing microbial graph in a separate scientific review, retaining independently supported observations.

- Verify accurate bibliographic details and identify direct endpoints in original publications.
- Preserve the separate borage experiment when revising the legacy graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/nectar.yaml; Both source attestations, BTO definition, existing three-edge graph | supports | BTO:0000537 denotes nectar secreted by plant nectaries. Its floral GOLD path contributes one organism assertion and PREGO records 226 taxon assertions. This independent experiment examined borage floral nectar. Its results apply to the measured host and growth conditions. The insect-regurgitated nectar owner represents a different material. The three edges of the legacy microbial graph have no support ratings and do not quantify a controlled soil-water response in nectar. |
| E2 | PMID:34707633; Descamps et al. 2021, Materials and Methods, Nectar Volume and Sugar Concentration, and Discussion | supports | Descamps et al. compared daily and twice-weekly watering within each of three growth chambers. In the 21 °C day/19 °C night chamber, pots had about 30% substrate water content with daily watering and below 15% with restricted watering. The potting medium was equal parts sand and peat compost. Twelve borage plants were allocated per watering-by-temperature group. The Methods describe seven flowers per treatment in weeks 2–3, and Figure 2 identifies seven plants per treatment and labels the result at three weeks. Nectar column length gave the volume per flower, a refractometer gave the sugar concentration in °Brix, and volume, °Brix and sucrose-solution density gave the calculated sugar mass per flower. For the combined 21 °C well-watered versus 27 °C water-stressed comparison, Results print 3.57 and 0.57 mg sugar per flower, a ratio of about 6.3. The abstract gives a 60% reduction and Discussion describes a 3.5-fold reduction. Only the matched 21 °C watering comparison is included in the graph. |
| E3 | https://www.frontiersin.org/files/Articles/755843/xml-images/fpls-12-755843-g002.webp; Original Figure 2A–C, means with SE, 21WW and 21WS | supports | Within the 21 °C chamber, the mean nectar volume was 6.1 ± 0.5 µL per flower under daily watering and approximately 3.2 µL under restricted watering. The corresponding total sugar mass was 3.57 ± 0.28 mg and approximately 2.0 mg per flower. The well-watered values and their SE are printed in Results. The restricted-water means are read from Figure 2A and C. Distinct compact-letter groups indicate pairwise P &lt; 0.05 for each endpoint. The three temperatures each had one chamber, and the two watering regimes occupied separate sections of each chamber. The text does not establish independent chambers or spatially replicated treatment sections at 21 °C. Across temperatures the water main effect on concentration was F(1,36) = 0.06, P = 0.80. The 21 °C concentration means of about 48 and 53 °Brix share a post-hoc group in Figure 2B. |
| E4 | PMID:33370885; Original title, authors and measured endpoints reported by Sharaby et al. (2020) | supports | Bacterial community profiles in Nicotiana glauca nectar across six continents were compared with climate and vegetation covariates. The opening statement about chemical and pollinator effects supplies background. |
| E5 | PMID:25041632; Bibliographic metadata and published abstract of Lievens et al. (2015), Environmental Microbiology | supports | This review used published examples of nectar and other sugar-rich habitats to discuss community composition and physicochemical constraints. |

## Limits And Additional Notes

- The three temperatures each had one chamber, and the two watering regimes occupied separate sections of each chamber. The text does not establish independent chambers or spatially replicated treatment sections at 21 °C. Across temperatures the water main effect on concentration was F(1,36) = 0.06, P = 0.80. The 21 °C concentration means of about 48 and 53 °Brix share a post-hoc group in Figure 2B.
- For the combined 21 °C well-watered versus 27 °C water-stressed comparison, Results print 3.57 and 0.57 mg sugar per flower, a ratio of about 6.3. The abstract gives a 60% reduction and Discussion describes a 3.5-fold reduction. Only the matched 21 °C watering comparison is included in the graph.
- The independent white mustard study (DOI:10.3390/su17146550) measured nectar mass and reported higher sugar concentration under drought than irrigation in that crop. Its species, watering baselines, sampling interval and mass endpoint differ from the borage measurements.
- BTO:0000537 denotes nectar secreted by plant nectaries. Its floral GOLD path contributes one organism assertion and PREGO records 226 taxon assertions. This independent experiment examined borage floral nectar. Its results apply to the measured host and growth conditions. The insect-regurgitated nectar owner represents a different material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T123342Z-borage-nectar-soil-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Soil watering and floral nectar of borage
started_at: '2026-12-16T12:31:54.008415Z'
finished_at: '2026-12-16T12:33:42.674632Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the published study design, original Figure
    2 and its statistical results. A second reader independently checked the 21 °C
    watering contrast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Descamps et al. compared daily and twice-weekly watering within each of three
  growth chambers. In the 21 °C day/19 °C night chamber, pots had about 30% substrate
  water content with daily watering and below 15% with restricted watering. The potting
  medium was equal parts sand and peat compost. Twelve borage plants were allocated
  per watering-by-temperature group. The Methods describe seven flowers per treatment
  in weeks 2–3, and Figure 2 identifies seven plants per treatment and labels the
  result at three weeks. Within the 21 °C chamber, the mean nectar volume was 6.1
  ± 0.5 µL per flower under daily watering and approximately 3.2 µL under restricted
  watering. The corresponding total sugar mass was 3.57 ± 0.28 mg and approximately
  2.0 mg per flower. The well-watered values and their SE are printed in Results.
  The restricted-water means are read from Figure 2A and C. Distinct compact-letter
  groups indicate pairwise P < 0.05 for each endpoint.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/nectar.yaml
    sha256: 6d291a82b894906cb12b1f95857628e3c2edfea2c5f0c5a257cccd61b7a9ffbb
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: references_cache/PMID_25041632.md
    sha256: 9fbf52970bf472e04839881f3ab293fca21436af98944299531c6bb1447c24aa
    role: context
  - path: references_cache/PMID_33370885.md
    sha256: ebcb06c5ef2f97c653de1fbcd03f5e24e8d01707fe131f70a1549cfbb50d3c8c
    role: context
targets:
- target_id: BTO:0000537
  label: nectar
  path: data/habitats/host_associated/nectar.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nectar.yaml
    role: Authoritative study graph
scope:
  description: Check matched-water evidence in floral nectar and distinguish prior
    composition-survey claims.
  selection: BTO:0000537 denotes nectar secreted by plant nectaries. Its floral GOLD
    path contributes one organism assertion and PREGO records 226 taxon assertions.
    This independent experiment examined borage floral nectar. Its results apply to
    the measured host and growth conditions. The insect-regurgitated nectar owner
    represents a different material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0000537
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/nectar.yaml
  locator: Both source attestations, BTO definition, existing three-edge graph
  summary: BTO:0000537 denotes nectar secreted by plant nectaries. Its floral GOLD
    path contributes one organism assertion and PREGO records 226 taxon assertions.
    This independent experiment examined borage floral nectar. Its results apply to
    the measured host and growth conditions. The insect-regurgitated nectar owner
    represents a different material. The three edges of the legacy microbial graph
    have no support ratings and do not quantify a controlled soil-water response in
    nectar.
  snapshot_sha256: 6d291a82b894906cb12b1f95857628e3c2edfea2c5f0c5a257cccd61b7a9ffbb
  accessed_at: '2026-12-16T12:33:42.674632Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:34707633
  locator: Descamps et al. 2021, Materials and Methods, Nectar Volume and Sugar Concentration,
    and Discussion
  summary: Descamps et al. compared daily and twice-weekly watering within each of
    three growth chambers. In the 21 °C day/19 °C night chamber, pots had about 30%
    substrate water content with daily watering and below 15% with restricted watering.
    The potting medium was equal parts sand and peat compost. Twelve borage plants
    were allocated per watering-by-temperature group. The Methods describe seven flowers
    per treatment in weeks 2–3, and Figure 2 identifies seven plants per treatment
    and labels the result at three weeks. Nectar column length gave the volume per
    flower, a refractometer gave the sugar concentration in °Brix, and volume, °Brix
    and sucrose-solution density gave the calculated sugar mass per flower. For the
    combined 21 °C well-watered versus 27 °C water-stressed comparison, Results print
    3.57 and 0.57 mg sugar per flower, a ratio of about 6.3. The abstract gives a
    60% reduction and Discussion describes a 3.5-fold reduction. Only the matched
    21 °C watering comparison is included in the graph.
  snapshot_sha256: 4b532b3fa2e927c598b1e6eaa0f6a181193666657f9568e39c4c5585ebb7014c
  accessed_at: '2026-12-16T12:33:42.674632Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/755843/xml-images/fpls-12-755843-g002.webp
  locator: Original Figure 2A–C, means with SE, 21WW and 21WS
  summary: Within the 21 °C chamber, the mean nectar volume was 6.1 ± 0.5 µL per flower
    under daily watering and approximately 3.2 µL under restricted watering. The corresponding
    total sugar mass was 3.57 ± 0.28 mg and approximately 2.0 mg per flower. The well-watered
    values and their SE are printed in Results. The restricted-water means are read
    from Figure 2A and C. Distinct compact-letter groups indicate pairwise P < 0.05
    for each endpoint. The three temperatures each had one chamber, and the two watering
    regimes occupied separate sections of each chamber. The text does not establish
    independent chambers or spatially replicated treatment sections at 21 °C. Across
    temperatures the water main effect on concentration was F(1,36) = 0.06, P = 0.80.
    The 21 °C concentration means of about 48 and 53 °Brix share a post-hoc group
    in Figure 2B.
  snapshot_sha256: e4ff70a183142e19fce80c3816bce69ef2587d4df7d1402174d36d41bf5ca7a8
  accessed_at: '2026-12-16T12:33:42.674632Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:33370885
  locator: Original title, authors and measured endpoints reported by Sharaby et al.
    (2020)
  summary: Bacterial community profiles in Nicotiana glauca nectar across six continents
    were compared with climate and vegetation covariates. The opening statement about
    chemical and pollinator effects supplies background.
  snapshot_sha256: ebcb06c5ef2f97c653de1fbcd03f5e24e8d01707fe131f70a1549cfbb50d3c8c
  accessed_at: '2026-12-16T12:33:42.674632Z'
  support: supports
- evidence_id: E5
  kind: database
  reference: PMID:25041632
  locator: Bibliographic metadata and published abstract of Lievens et al. (2015),
    Environmental Microbiology
  summary: This review used published examples of nectar and other sugar-rich habitats
    to discuss community composition and physicochemical constraints.
  snapshot_sha256: 9fbf52970bf472e04839881f3ab293fca21436af98944299531c6bb1447c24aa
  accessed_at: '2026-12-16T12:33:42.674632Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/nectar.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0000537
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/borage-nectar-soil-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0000537
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/borage-nectar-soil-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/borage-nectar-soil-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0000537
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Borage nectar volume and sugar mass per flower
  outcome: supported
  summary: Within the 21 °C chamber, the mean nectar volume was 6.1 ± 0.5 µL per flower
    under daily watering and approximately 3.2 µL under restricted watering. The corresponding
    total sugar mass was 3.57 ± 0.28 mg and approximately 2.0 mg per flower. The well-watered
    values and their SE are printed in Results. The restricted-water means are read
    from Figure 2A and C. Distinct compact-letter groups indicate pairwise P < 0.05
    for each endpoint. Nectar column length gave the volume per flower, a refractometer
    gave the sugar concentration in °Brix, and volume, °Brix and sucrose-solution
    density gave the calculated sugar mass per flower.
  target_ids:
  - BTO:0000537
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: borage-nectar-soil-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The nectar record lacks direct evidence for soil-water effects on nectar
    quantity
  description: The three edges of the legacy microbial graph have no support ratings
    and do not quantify a controlled soil-water response in nectar.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - BTO:0000537
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nectar.yaml
    role: Authoritative study graph
- finding_id: F2
  issue_key: nectar-legacy-bibliographic-attribution
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two nectar evidence citations have incorrect attribution
  description: The first edge names another author and year for Sharaby et al. (2020).
    Its Lievens et al. (2015) note identifies the wrong journal.
  field_paths:
  - causal_graphs[0].edges[0].description
  - causal_graphs[0].edges[0].evidence
  evidence_ids:
  - E1
  - E4
  - E5
  target_ids:
  - BTO:0000537
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nectar.yaml
    role: Authoritative study graph
- finding_id: F3
  issue_key: nectar-legacy-survey-direction-and-endpoints
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The tobacco-tree field survey supports composition associations, while the
    graph asserts additional mechanisms
  description: The abstract distinguishes bacterial community profiles and site covariates
    from background about nectar volatiles and pollinators. The evidence does not
    establish that the nectar maintains site climate, that joint bacterial and fungal
    selection was tested, or that pollinator attractiveness was measured in this survey.
  field_paths:
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E4
  - E5
  target_ids:
  - BTO:0000537
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nectar.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured borage nectar volume and calculated sugar mass per flower
    under different watering regimes within the 21 °C chamber.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the same-temperature contrast, sampling units and plotted mean estimates
    against Figure 2.
  - Preserve the existing graph, source rows, taxa, and history; reproduce the exact
    forced canary.
  target_ids:
  - BTO:0000537
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nectar.yaml
    role: Authoritative study graph
- action_id: ACT2
  description: Audit and correct the existing microbial graph in a separate scientific
    review, retaining independently supported observations.
  finding_ids:
  - F2
  - F3
  acceptance_checks:
  - Verify accurate bibliographic details and identify direct endpoints in original
    publications.
  - Preserve the separate borage experiment when revising the legacy graph.
  target_ids:
  - BTO:0000537
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nectar.yaml
    role: Authoritative study graph
limitations:
- The three temperatures each had one chamber, and the two watering regimes occupied
  separate sections of each chamber. The text does not establish independent chambers
  or spatially replicated treatment sections at 21 °C. Across temperatures the water
  main effect on concentration was F(1,36) = 0.06, P = 0.80. The 21 °C concentration
  means of about 48 and 53 °Brix share a post-hoc group in Figure 2B.
- For the combined 21 °C well-watered versus 27 °C water-stressed comparison, Results
  print 3.57 and 0.57 mg sugar per flower, a ratio of about 6.3. The abstract gives
  a 60% reduction and Discussion describes a 3.5-fold reduction. Only the matched
  21 °C watering comparison is included in the graph.
- The independent white mustard study (DOI:10.3390/su17146550) measured nectar mass
  and reported higher sugar concentration under drought than irrigation in that crop.
  Its species, watering baselines, sampling interval and mass endpoint differ from
  the borage measurements.
- BTO:0000537 denotes nectar secreted by plant nectaries. Its floral GOLD path contributes
  one organism assertion and PREGO records 226 taxon assertions. This independent
  experiment examined borage floral nectar. Its results apply to the measured host
  and growth conditions. The insect-regurgitated nectar owner represents a different
  material.
related_reviews: []
```
