# Denitrification in alder swamp soil slurries and synonym scope

- Review: 20261215T103009Z-swamp-slurry-and-synonym-scopes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:27:04.905249Z
- Finished UTC: 2026-12-15T10:30:09.273929Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One controlled slurry assay supports higher potential denitrification after nitrate addition on two collection dates. The source ontology also supports two corrections to the current synonym scopes.

## Scope And Provenance

One current swamp ecosystem, its prior finding, two ENVO synonym scopes and one experimental contrast in soil from a named alder swamp.

Selection: The red-alder swamp supplies a direct site-to-sample connection to the graphless owner.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000233 | data/habitats/aquatic/swamp_ecosystem.yaml | generated | swamp ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000233 | Completed in the isolated source checkout against the captured record or reviewed standalone candidate. |
| baseline-strict | passed | True | ENVO:00000233 | Completed in the isolated source checkout against the captured record or reviewed standalone candidate. |
| candidate-graph | passed | True | ENVO:00000233 | Completed in the isolated source checkout against the captured record or reviewed standalone candidate. |
| candidate-record | passed | True | ENVO:00000233 | Completed in the isolated source checkout against the captured record or reviewed standalone candidate. |

## Scientific And Domain Assessments

### Source site and habitat identity

identity: supported. Targets: ENVO:00000233.

The permanently waterlogged alder stand supports a studied example of the broader swamp ecosystem. BacDive, GOLD and PREGO retain their distinct native units.

### Sample origin and treatment outcome

graph: supported. Targets: ENVO:00000233.

Two contextual edges trace the ecosystem to the field site and its soil. The third records the within-date nitrate contrast. Both collection dates show higher short-term rates in treated slurry.

### Source-specific annotation scopes

grounding: concern. Targets: ENVO:00000233.

The original ENVO entry identifies cienaga as related and wetland as broad. Both are currently displayed as exact. The remaining spellings and genus already match their current source contexts.

## Findings

### F1: Broad and related swamp aliases are promoted to exact equivalence

major / open / confirmed; issue key: envo-00000233-synonym-scope.

The generated record at the reviewed revision calls cienaga and wetland exact ENVO synonyms. The original typed release and the guarded two-row projection support correcting those specific annotations.

Disposition: Both exact-equivalence assertions are still present in the reviewed base. The global source-extraction issue #1249 remains separately tracked.

### F2: The record lacks the measured alder swamp slurry nitrate response

minor / open / confirmed; issue key: envo-00000233-bounded-causal-evidence-gap.

This record has no graph for the measured nitrate response in swamp-derived slurries. Site provenance and the tested comparison support a four-node graph.

## Recommended Actions And Acceptance Checks

### R1

Apply the two guarded annotation rows to the swamp record.

- For source ENVO and expected EXACT_SYNONYM, change cienaga to RELATED_SYNONYM and wetland to BROAD_SYNONYM.
- Check all other aliases, three source attestations, the retained wetland-ecosystem genus, existing histories and 26 ranked association entries against the baseline. Record input histories and review the two derived annotation events.
- Keep the record finding open pending maintained acceptance and track the general extraction issue separately.

### R2

Apply the assessed nitrate response through the swamp causal overlay.

- Verify the current reviewed source revision, preserve the two finding families, and apply the standalone owner graph.
- Check each graph edge against the study. Preserve separate date-specific control and treatment means, standard deviations, the vial replicate unit and the potential-rate measurement.
- Append one graph event and a native graph history. Force and inspect a native canary, regenerate the complete corpus and site, and run the full acceptance checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/swamp_ecosystem.yaml; Current record, all fields | supports | Reviewed three-source swamp ecosystem. BacDive reports 171 strain assertions, GOLD eight organism assertions, and PREGO one taxon assertion. There are 26 ranked entries and a single wetland-ecosystem parent. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00000233 and three item-level mappings | supports | The frozen inventory records the spellings without individual ontology scopes. All three source-specific decisions and the exclusion of the GOLD wetland-area parent reproduce from the current inputs. The BacDive rankings and PREGO association remain separate from the experiment. |
| E3 | https://doi.org/10.1128/aem.53.10.2554-2559.1987; Westermann and Ahring, pp. 2554–2556, Sampling, slurry and analytical methods, Results and Table 2 | supports | Soil came from the upper 10 cm of a permanently waterlogged alder stand in Dyrehaven. The investigators apportioned one blended slurry batch per date between control and nitrate-treated vials, measuring initial N₂O accumulation under acetylene block at 15 °C. |
| E4 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; ENVO release 2026-10-23, complete ENVO:00000233 entry | supports | The entry marks cienaga as RELATED, the two wetland annotations as BROAD, and both Swamp and swamp as EXACT. Its direct parent is ENVO:01001209. |
| E5 | reviews/structured/20261013T024744Z-swamp_ecosystem/review.yaml; F1, prior source-scope finding and acceptance action | supports | The immutable review identifies exact-synonym inflation on this record. A fresh ignored-inclusive search of structured review YAML for this identifier and both issue keys, followed by native reading of each matched review, finds a single open F1 predecessor. |
| E6 | curation/record_annotation_corrections.tsv; Current table and the tested standalone two-row delta | supports | The tested append changes the source-ENVO annotations for cienaga and wetland. The original and predicted records otherwise have identical synonym assertions, rankings, source counts and native status. |
| E7 | https://journals.asm.org/doi/pdf/10.1128/aem.53.10.2554-2559.1987; Table 2, p. 2556, Control and Nitrate columns, both date rows and footnote | supports | Mean rates (SD) in µmol L⁻¹ h⁻¹ for control and nitrate were 0.02 (0.00) and 1.67 (0.16) on June 24, and 0.02 (0.00) and 1.40 (0.11) on November 1. Triplicate vials shared the slurry batch on each date. The nitrate addition was 1 mM. Background nitrate was 11 and 15 µM, respectively. |

## Limits And Additional Notes

- The original publisher table and article text were inspected through web extraction. The available screenshot did not provide inspectable pixels. A licensed original was not published.
- Each collection supplied one slurry batch. The assay estimated short-term potential activity in triplicate vials. Field nitrogen flux, independent site-level replication, named taxa and specific protein mediation were outside the experiment.
- The two findings describe the source revision. Application, rendering and whole-repository acceptance follow separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T103009Z-swamp-slurry-and-synonym-scopes
kind: record
repository: CultureBotAI/HabitatMech
title: Denitrification in alder swamp soil slurries and synonym scope
started_at: '2026-12-15T10:27:04.905249Z'
finished_at: '2026-12-15T10:30:09.273929Z'
reviewer:
  identity: codex-gpt-6
  model: gpt-6
  kind: agent
  independence: self_review
  independence_basis: Codex previously prepared the standalone proposal and rechecked
    the original study table, typed ontology and current record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: One controlled slurry assay supports higher potential denitrification after
  nitrate addition on two collection dates. The source ontology also supports two
  corrections to the current synonym scopes.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 1e3b4c9c7d6b0c399500d8a11c8c74593621a3a53b7a6e9b14b59869477457e3
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/swamp_ecosystem.yaml
    sha256: 1c6cc6186199917308c789a59ec167a8ac72d95b06cc05577f08b301c993f576
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261013T024744Z-swamp_ecosystem/review.yaml
    sha256: 83674a0324476e5f753a61395617653d081f697cfe32e3f0a48e3457dfd0170c
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000233
  path: data/habitats/aquatic/swamp_ecosystem.yaml
  label: swamp ecosystem
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/swamp_ecosystem.yaml
    role: Prospective exact-owner mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded wetland-area parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_isolation_sources.tsv
    role: BacDive isolation-source counts
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_source_taxa.tsv
    role: BacDive taxon rankings
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: GOLD ecosystem classification and source count
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Contributing source-specific decisions; native status preserved
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition policy; current ENVO definition and PREGO scope preserved
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native source-label policy
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat association count, score and lexical provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO ranked taxon associations and missing-label semantics
scope:
  description: One current swamp ecosystem, its prior finding, two ENVO synonym scopes
    and one experimental contrast in soil from a named alder swamp.
  selection: The red-alder swamp supplies a direct site-to-sample connection to the
    graphless owner.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000233
  exclusions: []
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/swamp_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000233
  summary: Completed in the isolated source checkout against the captured record or
    reviewed standalone candidate.
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/aquatic/swamp_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000233
  summary: Completed in the isolated source checkout against the captured record or
    reviewed standalone candidate.
- check_id: C3
  name: candidate-graph
  command: just validate-causal ../soil-causal-20261210/swamp-westermann1987-c384/proposal/causal_graphs/swamp_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000233
  summary: Completed in the isolated source checkout against the captured record or
    reviewed standalone candidate.
- check_id: C4
  name: candidate-record
  command: just validate-strict ../soil-causal-20261210/swamp-westermann1987-c384/proposal/swamp_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000233
  summary: Completed in the isolated source checkout against the captured record or
    reviewed standalone candidate.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/swamp_ecosystem.yaml
  locator: Current record, all fields
  summary: Reviewed three-source swamp ecosystem. BacDive reports 171 strain assertions,
    GOLD eight organism assertions, and PREGO one taxon assertion. There are 26 ranked
    entries and a single wetland-ecosystem parent.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
  snapshot_sha256: 1c6cc6186199917308c789a59ec167a8ac72d95b06cc05577f08b301c993f576
- evidence_id: E2
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000233 and three item-level mappings
  summary: The frozen inventory records the spellings without individual ontology
    scopes. All three source-specific decisions and the exclusion of the GOLD wetland-area
    parent reproduce from the current inputs. The BacDive rankings and PREGO association
    remain separate from the experiment.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.53.10.2554-2559.1987
  locator: Westermann and Ahring, pp. 2554–2556, Sampling, slurry and analytical methods,
    Results and Table 2
  summary: Soil came from the upper 10 cm of a permanently waterlogged alder stand
    in Dyrehaven. The investigators apportioned one blended slurry batch per date
    between control and nitrate-treated vials, measuring initial N₂O accumulation
    under acetylene block at 15 °C.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
- evidence_id: E4
  kind: authority
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: ENVO release 2026-10-23, complete ENVO:00000233 entry
  summary: The entry marks cienaga as RELATED, the two wetland annotations as BROAD,
    and both Swamp and swamp as EXACT. Its direct parent is ENVO:01001209.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261013T024744Z-swamp_ecosystem/review.yaml
  locator: F1, prior source-scope finding and acceptance action
  summary: The immutable review identifies exact-synonym inflation on this record.
    A fresh ignored-inclusive search of structured review YAML for this identifier
    and both issue keys, followed by native reading of each matched review, finds
    a single open F1 predecessor.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
  snapshot_sha256: 83674a0324476e5f753a61395617653d081f697cfe32e3f0a48e3457dfd0170c
- evidence_id: E6
  kind: validation
  reference: curation/record_annotation_corrections.tsv
  locator: Current table and the tested standalone two-row delta
  summary: The tested append changes the source-ENVO annotations for cienaga and wetland.
    The original and predicted records otherwise have identical synonym assertions,
    rankings, source counts and native status.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
  snapshot_sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
- evidence_id: E7
  kind: primary_source
  reference: https://journals.asm.org/doi/pdf/10.1128/aem.53.10.2554-2559.1987
  locator: Table 2, p. 2556, Control and Nitrate columns, both date rows and footnote
  summary: Mean rates (SD) in µmol L⁻¹ h⁻¹ for control and nitrate were 0.02 (0.00)
    and 1.67 (0.16) on June 24, and 0.02 (0.00) and 1.40 (0.11) on November 1. Triplicate
    vials shared the slurry batch on each date. The nitrate addition was 1 mM. Background
    nitrate was 11 and 15 µM, respectively.
  accessed_at: '2026-12-15T10:30:09.273929Z'
  support: supports
findings:
- finding_id: F1
  issue_key: envo-00000233-synonym-scope
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Broad and related swamp aliases are promoted to exact equivalence
  description: The generated record at the reviewed revision calls cienaga and wetland
    exact ENVO synonyms. The original typed release and the guarded two-row projection
    support correcting those specific annotations.
  target_ids:
  - ENVO:00000233
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained representation owner; generated YAML remains read-only
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained representation owner; generated YAML remains read-only
  rule_id: docs/CURATION.md; docs/record-review-profile.md
  native_severity: major
  normalization_reason: Material representation or semantic-scope mismatch, not stylistic
    wording.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261013T024744Z-swamp_ecosystem
    finding_id: F1
  disposition_reason: 'Both exact-equivalence assertions are still present in the
    reviewed base. The global source-extraction issue #1249 remains separately tracked.'
- finding_id: F2
  issue_key: envo-00000233-bounded-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks the measured alder swamp slurry nitrate response
  description: This record has no graph for the measured nitrate response in swamp-derived
    slurries. Site provenance and the tested comparison support a four-node graph.
  target_ids:
  - ENVO:00000233
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/swamp_ecosystem.yaml
    role: Prospective exact-owner mechanism overlay
actions:
- action_id: R1
  description: Apply the two guarded annotation rows to the swamp record.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000233
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - For source ENVO and expected EXACT_SYNONYM, change cienaga to RELATED_SYNONYM
    and wetland to BROAD_SYNONYM.
  - Check all other aliases, three source attestations, the retained wetland-ecosystem
    genus, existing histories and 26 ranked association entries against the baseline.
    Record input histories and review the two derived annotation events.
  - Keep the record finding open pending maintained acceptance and track the general
    extraction issue separately.
- action_id: R2
  description: Apply the assessed nitrate response through the swamp causal overlay.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000233
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/swamp_ecosystem.yaml
    role: Prospective exact-owner mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the current reviewed source revision, preserve the two finding families,
    and apply the standalone owner graph.
  - Check each graph edge against the study. Preserve separate date-specific control
    and treatment means, standard deviations, the vial replicate unit and the potential-rate
    measurement.
  - Append one graph event and a native graph history. Force and inspect a native
    canary, regenerate the complete corpus and site, and run the full acceptance checks.
assessments:
- assessment_id: A1
  area: identity
  topic: Source site and habitat identity
  outcome: supported
  target_ids:
  - ENVO:00000233
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The permanently waterlogged alder stand supports a studied example of the
    broader swamp ecosystem. BacDive, GOLD and PREGO retain their distinct native
    units.
- assessment_id: A2
  area: graph
  topic: Sample origin and treatment outcome
  outcome: supported
  target_ids:
  - ENVO:00000233
  evidence_ids:
  - E3
  - E7
  summary: Two contextual edges trace the ecosystem to the field site and its soil.
    The third records the within-date nitrate contrast. Both collection dates show
    higher short-term rates in treated slurry.
- assessment_id: A3
  area: grounding
  topic: Source-specific annotation scopes
  outcome: concern
  target_ids:
  - ENVO:00000233
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: The original ENVO entry identifies cienaga as related and wetland as broad.
    Both are currently displayed as exact. The remaining spellings and genus already
    match their current source contexts.
limitations:
- The original publisher table and article text were inspected through web extraction.
  The available screenshot did not provide inspectable pixels. A licensed original
  was not published.
- Each collection supplied one slurry batch. The assay estimated short-term potential
  activity in triplicate vials. Field nitrogen flux, independent site-level replication,
  named taxa and specific protein mediation were outside the experiment.
- The two findings describe the source revision. Application, rendering and whole-repository
  acceptance follow separately.
```
