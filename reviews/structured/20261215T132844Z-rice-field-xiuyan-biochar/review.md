# Soil bulk density and capillary porosity in a biochar-amended rice field

- Review: 20261215T132844Z-rice-field-xiuyan-biochar
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:27:12.543733Z
- Finished UTC: 2026-12-15T13:28:44.772837Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Gu et al. grew japonica rice on a paddy in Xiuyan County. In plots given the same chemical fertilizer, annual rice-straw biochar lowered soil bulk density and increased capillary porosity after five growing seasons.

## Scope And Provenance

The F and CF treatments at one rice-planted paddy, with measurements at rice maturity in 2021.

Selection: Both field treatments received the same chemical fertilizer doses and differed in annual biochar application. The study measured two physical soil properties in the randomized plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000296 | data/habitats/other/rice_field.yaml | generated | rice field |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | ENVO:00000296 | The starting habitat passed strict validation. |
| candidate-schema | passed | True | ENVO:00000296 | The native overlay validator accepted the proposed field comparison. |
| projected-strict | passed | True | ENVO:00000296 | The projected rice field passed strict validation. It was the sole changed concept among 3,218, and all locked paths matched. |

## Scientific And Domain Assessments

### Rice-planted paddy and the ENVO field identity

identity: supported. Targets: ENVO:00000296.

The studied paddy was planted with rice in each season. It satisfies the native definition of rice field, which excludes a purely upland rice plot without paddy provenance.

### Randomized annual biochar addition with matched fertilization

evidence: supported. Targets: ENVO:00000296.

CF and F differ in the annual biochar treatment. The soil response edges preserve the exact ring-knife endpoints, relative contrasts and plot replication. Sampling cores are subsamples.

## Findings

### F1: Rice field lacks the Xiuyan biochar comparison for soil physical properties

minor / open / confirmed; issue key: rice-field-xiuyan-biochar-soil-physical-response.

A replicated rice-planted paddy trial supports lower soil bulk density and higher capillary porosity with added rice-straw biochar under matched full fertilization. The owner currently has no graph for either measurement.

## Recommended Actions And Acceptance Checks

### A1

Add the Xiuyan field graph with its matched fertilizer comparator and separate bulk density and capillary porosity endpoints.

- Verify annual inputs, replication and the relative CF versus F contrasts against Table 3 and Figures 1 and 2.
- Verify the native forced canary against the full projection with one actual graph event, retaining all fields outside the new graph and event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/rice_field.yaml; Complete generated record, ENVO:00000296 | supports | The owner has the canonical label rice field and an ENVO definition requiring a paddy used for growing rice. It carries one PREGO source attestation with 19 taxon assertions. The field has no causal graph. |
| E2 | data/raw/ontology_terms.tsv; Rows for ENVO:00000296 and ENVO:00000297 | supports | Rice field specifies the cultivated crop. The neighboring paddy field class can include rice and other semiaquatic crops. The selected Xiuyan paddy was planted with Beigeng 2 japonica rice. |
| E3 | https://doi.org/10.3389/fenvs.2022.902752; Gu et al. (2022), Site Description and Experimental Design, pp. 2–3 and Table 3, p. 3 | supports | The authors established four randomized-block treatments in Xiuyan County, with three 30 m² plots per treatment. Rice was planted each year from 2017 to 2021. The CF and F arms both received 198 kg N, 97.5 kg P₂O₅ and 282 kg K₂O per hectare annually. CF additionally received 7.5 tonnes of rice-straw biochar per hectare each year. |
| E4 | https://doi.org/10.3389/fenvs.2022.902752; Experimental Method, p. 3; Soil Bulk Density and Figure 1, p. 4 | supports | At crop maturity in 2021 the ring-knife assay showed 5.61% lower mean soil bulk density in CF than F. In Figure 1 the corresponding bars have different significance letters, b and a, respectively. The figure axis uses g/cm³. |
| E5 | https://doi.org/10.3389/fenvs.2022.902752; Soil Porosity results, pp. 4–5 and Figure 2, p. 4, central capillary porosity group | supports | Mean capillary porosity was 10.01% higher in the full-fertilizer biochar arm relative to the matched control. Figure 2 gives F the letter c and CF the letter a for this endpoint, with p &lt; 0.05 for different letters. This is a relative change in capillary pore fraction. |
| E6 | reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml; 20261210T090235Z-paddy-field-soil-causal-audit target and scope | context_only | This prior scientific review addresses paddy field soil, ENVO:00005740, as a distinct material. The present proposal addresses a rice-planted field and its soil response under an imposed field treatment. It inherits no findings from that neighbor. |
| E7 | data/raw/prego_habitats.tsv; PREGO summary row for ENVO:00000296 | context_only | The PREGO count refers to taxon assertions from annotated genomes or isolates. The Xiuyan plots are independent field evidence. No taxon linkage to the treatment is proposed. |

## Limits And Additional Notes

- The result covers one long-established rice paddy and one five-year biochar dose. The study describes customary irrigation but supplies no water-depth comparison for these two arms.
- Three field plots per arm supply replication. Soil cores are subsamples. The measured physical endpoints do not isolate pore formation mechanisms, hydraulic conductivity, crop-yield mediation or microbial activity.
- The treatment descriptions and figures agree on the selected full-fertilizer contrast. The abstract and results also describe reduced-fertilizer arms, and the Results text interchanges the ranking and percentage order of CF1 and CF2 for bulk density. Those arms are outside the selected comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T132844Z-rice-field-xiuyan-biochar
kind: record
repository: CultureBotAI/HabitatMech
title: Soil bulk density and capillary porosity in a biochar-amended rice field
started_at: '2026-12-15T13:27:12.543733Z'
finished_at: '2026-12-15T13:28:44.772837Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator examined the native rice and paddy records, original
    publisher PDF and rendered treatment table and figures, including the capillary-porosity
    subgroup and pairwise significance letters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/paddy_field.yaml
    sha256: fe199f07cf52483b6cd690802523588ef5577bddf4a96ae8a2c12e4fc02785fb
    role: context
  - path: data/habitats/other/rice_field.yaml
    sha256: d7966e5cb5fdc07d2a33494e5cfaa8d7e70b75d2381b86192cc356a77e4b3363
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml
    sha256: 1340b58c41d8e5ae1d9484df7c8cef6881f97b88fa915c001282eebc1085bc89
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000296
  path: data/habitats/other/rice_field.yaml
  label: rice field
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rice_field.yaml
    role: Authoritative graph overlay for rice field
summary: Gu et al. grew japonica rice on a paddy in Xiuyan County. In plots given
  the same chemical fertilizer, annual rice-straw biochar lowered soil bulk density
  and increased capillary porosity after five growing seasons.
scope:
  description: The F and CF treatments at one rice-planted paddy, with measurements
    at rice maturity in 2021.
  selection: Both field treatments received the same chemical fertilizer doses and
    differed in annual biochar application. The study measured two physical soil properties
    in the randomized plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000296
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/other/rice_field.yaml
  status: passed
  required: true
  target_ids:
  - ENVO:00000296
  exit_code: 0
  summary: The starting habitat passed strict validation.
- check_id: C2
  name: candidate-schema
  command: just validate-causal .temp/rice-xiuyan/candidate.yaml
  status: passed
  required: true
  target_ids:
  - ENVO:00000296
  exit_code: 0
  summary: The native overlay validator accepted the proposed field comparison.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/rice-xiuyan/candidate-record.yaml
  status: passed
  required: true
  target_ids:
  - ENVO:00000296
  exit_code: 0
  summary: The projected rice field passed strict validation. It was the sole changed
    concept among 3,218, and all locked paths matched.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/rice_field.yaml
  locator: Complete generated record, ENVO:00000296
  summary: The owner has the canonical label rice field and an ENVO definition requiring
    a paddy used for growing rice. It carries one PREGO source attestation with 19
    taxon assertions. The field has no causal graph.
  support: supports
  accessed_at: '2026-12-15T13:28:44.713132Z'
  snapshot_sha256: d7966e5cb5fdc07d2a33494e5cfaa8d7e70b75d2381b86192cc356a77e4b3363
- evidence_id: E2
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: Rows for ENVO:00000296 and ENVO:00000297
  summary: Rice field specifies the cultivated crop. The neighboring paddy field class
    can include rice and other semiaquatic crops. The selected Xiuyan paddy was planted
    with Beigeng 2 japonica rice.
  support: supports
  accessed_at: '2026-12-15T13:28:44.713481Z'
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.902752
  locator: Gu et al. (2022), Site Description and Experimental Design, pp. 2–3 and
    Table 3, p. 3
  summary: The authors established four randomized-block treatments in Xiuyan County,
    with three 30 m² plots per treatment. Rice was planted each year from 2017 to
    2021. The CF and F arms both received 198 kg N, 97.5 kg P₂O₅ and 282 kg K₂O per
    hectare annually. CF additionally received 7.5 tonnes of rice-straw biochar per
    hectare each year.
  support: supports
  accessed_at: '2026-12-15T13:28:44.727032Z'
  snapshot_sha256: 0d4c6a7368a9e68195bcbbca2efd2f13271b78a82aa627df5e30736bdea4dce2
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.902752
  locator: Experimental Method, p. 3; Soil Bulk Density and Figure 1, p. 4
  summary: At crop maturity in 2021 the ring-knife assay showed 5.61% lower mean soil
    bulk density in CF than F. In Figure 1 the corresponding bars have different significance
    letters, b and a, respectively. The figure axis uses g/cm³.
  support: supports
  accessed_at: '2026-12-15T13:28:44.742646Z'
  snapshot_sha256: 0d4c6a7368a9e68195bcbbca2efd2f13271b78a82aa627df5e30736bdea4dce2
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.902752
  locator: Soil Porosity results, pp. 4–5 and Figure 2, p. 4, central capillary porosity
    group
  summary: Mean capillary porosity was 10.01% higher in the full-fertilizer biochar
    arm relative to the matched control. Figure 2 gives F the letter c and CF the
    letter a for this endpoint, with p < 0.05 for different letters. This is a relative
    change in capillary pore fraction.
  support: supports
  accessed_at: '2026-12-15T13:28:44.756481Z'
  snapshot_sha256: 0d4c6a7368a9e68195bcbbca2efd2f13271b78a82aa627df5e30736bdea4dce2
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml
  locator: 20261210T090235Z-paddy-field-soil-causal-audit target and scope
  summary: This prior scientific review addresses paddy field soil, ENVO:00005740,
    as a distinct material. The present proposal addresses a rice-planted field and
    its soil response under an imposed field treatment. It inherits no findings from
    that neighbor.
  support: context_only
  accessed_at: '2026-12-15T13:28:44.771041Z'
  snapshot_sha256: 1340b58c41d8e5ae1d9484df7c8cef6881f97b88fa915c001282eebc1085bc89
- evidence_id: E7
  kind: database
  reference: data/raw/prego_habitats.tsv
  locator: PREGO summary row for ENVO:00000296
  summary: The PREGO count refers to taxon assertions from annotated genomes or isolates.
    The Xiuyan plots are independent field evidence. No taxon linkage to the treatment
    is proposed.
  support: context_only
  accessed_at: '2026-12-15T13:28:44.771429Z'
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
assessments:
- assessment_id: A1
  area: identity
  topic: Rice-planted paddy and the ENVO field identity
  outcome: supported
  target_ids:
  - ENVO:00000296
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  summary: The studied paddy was planted with rice in each season. It satisfies the
    native definition of rice field, which excludes a purely upland rice plot without
    paddy provenance.
- assessment_id: A2
  area: evidence
  topic: Randomized annual biochar addition with matched fertilization
  outcome: supported
  target_ids:
  - ENVO:00000296
  evidence_ids:
  - E3
  - E4
  - E5
  summary: CF and F differ in the annual biochar treatment. The soil response edges
    preserve the exact ring-knife endpoints, relative contrasts and plot replication.
    Sampling cores are subsamples.
findings:
- finding_id: F1
  issue_key: rice-field-xiuyan-biochar-soil-physical-response
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: Rice field lacks the Xiuyan biochar comparison for soil physical properties
  description: A replicated rice-planted paddy trial supports lower soil bulk density
    and higher capillary porosity with added rice-straw biochar under matched full
    fertilization. The owner currently has no graph for either measurement.
  target_ids:
  - ENVO:00000296
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rice_field.yaml
    role: Authoritative graph overlay for rice field
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
actions:
- action_id: A1
  description: Add the Xiuyan field graph with its matched fertilizer comparator and
    separate bulk density and capillary porosity endpoints.
  target_ids:
  - ENVO:00000296
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rice_field.yaml
    role: Authoritative graph overlay for rice field
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify annual inputs, replication and the relative CF versus F contrasts against
    Table 3 and Figures 1 and 2.
  - Verify the native forced canary against the full projection with one actual graph
    event, retaining all fields outside the new graph and event.
limitations:
- The result covers one long-established rice paddy and one five-year biochar dose.
  The study describes customary irrigation but supplies no water-depth comparison
  for these two arms.
- Three field plots per arm supply replication. Soil cores are subsamples. The measured
  physical endpoints do not isolate pore formation mechanisms, hydraulic conductivity,
  crop-yield mediation or microbial activity.
- The treatment descriptions and figures agree on the selected full-fertilizer contrast.
  The abstract and results also describe reduced-fertilizer arms, and the Results
  text interchanges the ranking and percentage order of CF1 and CF2 for bulk density.
  Those arms are outside the selected comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T090235Z-paddy-field-soil-causal-audit
  relationship: Review of the distinct paddy-field-soil record.
```
