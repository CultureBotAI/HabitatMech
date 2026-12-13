# Animal manure: residual pig-slurry acidification proposal

- Review: 20261212T204311Z-animal-manure-acidification-proposal
- Repository: culturebotai/HabitatMech
- Started UTC: 2026-12-12T20:42:01Z
- Finished UTC: 2026-12-12T20:43:11Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private four-node, three-edge example is supported by the selected two-week acidification experiment. Its whole projection composes with thirteen queued owners. One minor missing-label provenance finding remains open; application and final acceptance are pending.

## Scope And Provenance

Whole exact animal manure record, contributing native rows, hierarchy and one bounded experiment.

Selection: Graphless soil-amendment-related material selected during the soil-priority whole-corpus goal.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00003031 | data/habitats/other/animal_manure.yaml | generated | animal manure |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| animal current strict | passed | True | ENVO:00003031 | Observed terminal session 71307 exit zero; exact log hash is retained in manure-current-checks.json. |
| animal v2 overlay | passed | True | ENVO:00003031 | Observed terminal session 32013 exit zero; exact log hash is retained in manure-current-checks.json. |
| two-owner native projection | passed | True | ENVO:00003031 | Observed terminal session 18242 exit zero; exact log hash is retained in manure-current-checks.json. |
| animal v2 projection strict | passed | True | ENVO:00003031 | Observed terminal session 15491 exit zero; exact log hash is retained in manure-current-checks.json. |
| Fourteen-owner private composition | passed | True | ENVO:00003031 | Observed session 73197 exit zero. This whole projected record equals the separately read two-owner projection; 3204 other complete concepts are unchanged. |
| Current source capture | passed | True | ENVO:00003031 | Native inspect_source and assert_current_source returned successfully at the retained commit. Capture helper session 84470 previously completed with exit zero and retained 69 selected native rows. |
| Maintained application and acceptance | skipped | True | ENVO:00003031 | Actual event/history, forced canary, full generation, render, required gates and saved applied review are still outstanding. Earlier running QC cannot certify a future edit. |

## Scientific And Domain Assessments

### Material identity and broader hierarchy

identity: supported. Targets: ENVO:00003031.

The exact material definition and direct PREGO source agree with the native parent. The graph is explicitly a residual pig-slurry example; the broader animal-manure placement is not independent replication.

### Association units and native status

provenance: supported. Targets: ENVO:00003031.

2077 TAXON assertions are retained with their source channels and 25 ranked score-4 associations. Counts are not abundance, prevalence or a characteristic-role claim. No parameter or taxonomy association is promoted to mechanism evidence.

### Three experimentally bounded acid-treatment edges

graph: supported. Targets: ENVO:00003031.

Every directed edge cites the selected original experiment. Experimental factors retain simultaneous changes in pH and anion supply. Methane and nitrous oxide are chemical nodes with cumulative-amount endpoints, not molecular pathway or organism-specific activity measurements.

### Missing association labels and sample role

evidence: concern. Targets: ENVO:00003031.

The ranks 1 and 2 taxids 100671 and 10090 association entries lack labels. Their original PREGO sample roles remain uninspected; the graph does not rely on those entries. An inaccessible browser route cannot establish absence or justify a guessed correction.

### Private proposal versus applied acceptance

completeness: unknown. Targets: ENVO:00003031.

The full private projection was read and passes the documented gates. Actual maintained application, histories, corpus/site regeneration, final gates and applied follow-up remain outstanding. No coverage or status promotion is credited.

## Findings

### F1: Ranked associations retain missing scientific labels

minor / open / confirmed; issue key: envo-00003031-prego-unlabeled-association-provenance.

The ranks 1 and 2 taxids 100671 and 10090 entries lack scientific labels in the maintained record and selected source rows. No original sample role has been established. Retain attributed associations without assigning a microbial, characteristic or host role; resolve names only against verified authority and through a supported native input.

## Recommended Actions And Acceptance Checks

### R1

Verify missing labels and the original PREGO association provenance before any supported correction.

- Confirm exact taxon identifiers with original authority evidence and inspect sample-role evidence before assigning an ecological interpretation.
- Preserve stable identifiers, ranking, scores, candidate pool, source channels and raw provenance; use a native correction route without bypassing guards.

### R2

Apply the assessed graph with actual provenance after predecessor acceptance.

- Save and check the current proposal review before maintained application.
- Record an actual native graph event and session history, force-canary and inspect the target, regenerate the full corpus and render.
- Run required gates, prove unrelated concepts unchanged, and save an applied scientific follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/animal_manure.yaml; Whole maintained record, all 25 taxon rows, source attestation and seed history | supports | Exact animal manure identity with unchanged SEEDED mapping status; no graph currently present. |
| E2 | .temp/soil-causal-20261210/manure-current-native-rows.json; Logical CSV rows: ontology 7361, subclass 5486, PREGO habitat 34, taxa 6633-6657, PATHS 700. These are parsed-record locators, not physical line numbers. | supports | 2077 TAXON assertions with 25 displayed score-4 associations. Selected decision, term-request, parent-exclusion and annotation tables have no exact-owner row. Physical overlay/review traversal included ignored files and found no exact-target overlay or prior exact-target review. |
| E3 | http://purl.obolibrary.org/obo/ENVO_00003031; Exact ENVO:00003860, ENVO:00003031 and ENVO:03501300 stanzas in retained woodland-envo-2026-10-23-original.obo | supports | Read names, definitions, comments and pig-to-animal-to-manure hierarchy. The original pig-slurry specimen supports a bounded example within this class, not an assertion about every manure material. |
| E4 | https://doi.org/10.1371/journal.pone.0267693; Dalby et al. 2022 original publisher PDF: derived pages 3-8, 10 and 12-15; original pages 4, 6, 10 and 12 visually read. Selected experiment B, Table 3B, Figure 3B and Methods statistics. | supports | Residual finishing-pig slurry, 500 g per 1 L flask, triplicate flasks per treatment, two weeks with 1.3 L/min humidified headspace air. Initial pH 5.5 acidification lowered methane under both pure sulfuric and nitric acids (p&lt;0.05); pure nitric acid increased N2O-N (p&lt;0.01). Unequal-variance t-tests compare each treatment with untreated slurry. No isolated pH or molecular mediator is established. |
| E5 | .temp/soil-causal-20261210/fourteen-current-projection-proof.json; Whole native composition at dc13ac850509bfb6ff0809621c8e9381bded7871 | supports | Thirteen candidate graphs across fourteen owners; this owner changes only causal_graphs and equals its fully read independent projection. The previous twelve-owner plan requires updates for three chemical-node refinements. No event is fabricated. |
| E6 | .temp/soil-causal-20261210/manure-current-reading.json; Bounded reading, route results, library status and private projection assessment | supports | The 19-page CC BY original is validated locally. Catalog lookup returned an empty local result; get and ingest each returned generic exit one. No verified library registration or sharing is claimed. Fresh NCBI browser attempts yielded inaccessible/reCAPTCHA responses, so no new label confirmation is asserted. |
| E7 | .temp/soil-causal-20261210/manure-current-checks.json; Actually observed terminal checks and preserved failures | supports | Current records, corrected overlays, native projection and strict projected records passed. Initial PROCESS enum rejection and missing-v2-file attempts are preserved; they are not successful checks. |

## Limits And Additional Notes

- Private proposal, not an applied change or completed goal coverage.
- The source reading is bounded to the reported pages and figures; no raw-data, supplement or full-paper audit is claimed. No figure-derived numerical effect size is assigned.
- Triplicate laboratory flasks from one source are not independent farms. Other incubation protocols and long-term farm effects are excluded.
- Taxonomy labels and original PREGO sample roles were not comprehensively audited. Failed browser routes were not bypassed.
- The validated open-access PDF remains local; failed literature get and ingest are preserved without claiming sharing. User-designated local-only sources remain local.
- Actual histories, committed review persistence, maintained application and subsequent required gates remain outstanding.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T204311Z-animal-manure-acidification-proposal
kind: record
repository: culturebotai/HabitatMech
title: 'Animal manure: residual pig-slurry acidification proposal'
started_at: '2026-12-12T20:42:01Z'
finished_at: '2026-12-12T20:43:11Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-record, original-source figure, native-row
    and complete-projection assessment; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private four-node, three-edge example is supported by the selected two-week
  acidification experiment. Its whole projection composes with thirteen queued owners.
  One minor missing-label provenance finding remains open; application and final acceptance
  are pending.
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/animal_manure.yaml
    sha256: e6b1d70076846e15ac5874425cd3f4d2b971fe185f7a0c2146f95d1655d5a4d1
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00003031
  path: data/habitats/other/animal_manure.yaml
  label: animal manure
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_manure.yaml
    role: proposed mechanism overlay; currently absent
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level curation decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: source-qualified annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: ontology label, definition and parent identity inputs
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: source habitat association summary
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source taxon association rows
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: native record generation
scope:
  description: Whole exact animal manure record, contributing native rows, hierarchy
    and one bounded experiment.
  selection: Graphless soil-amendment-related material selected during the soil-priority
    whole-corpus goal.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00003031
  exclusions:
  - target: Other manure owners and remaining corpus
    reason: Shared study reuse does not independently certify another habitat or complete
      the goal.
checks:
- check_id: C1
  name: animal current strict
  command: just validate-strict data/habitats/other/animal_manure.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00003031
  summary: Observed terminal session 71307 exit zero; exact log hash is retained in
    manure-current-checks.json.
- check_id: C2
  name: animal v2 overlay
  command: just validate-causal .temp/soil-causal-20261210/manure-dalby2022-candidates-v2/animal_manure.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00003031
  summary: Observed terminal session 32013 exit zero; exact log hash is retained in
    manure-current-checks.json.
- check_id: C3
  name: two-owner native projection
  command: uv run python .temp/soil-causal-20261210/project_manure_current_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00003031
  summary: Observed terminal session 18242 exit zero; exact log hash is retained in
    manure-current-checks.json.
- check_id: C4
  name: animal v2 projection strict
  command: just validate-strict .temp/soil-causal-20261210/manure-current-v2-projections/animal_manure.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00003031
  summary: Observed terminal session 15491 exit zero; exact log hash is retained in
    manure-current-checks.json.
- check_id: C10
  name: Fourteen-owner private composition
  command: uv run python .temp/soil-causal-20261210/project_fourteen_current.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00003031
  summary: Observed session 73197 exit zero. This whole projected record equals the
    separately read two-owner projection; 3204 other complete concepts are unchanged.
- check_id: C11
  name: Current source capture
  status: passed
  required: true
  target_ids:
  - ENVO:00003031
  summary: Native inspect_source and assert_current_source returned successfully at
    the retained commit. Capture helper session 84470 previously completed with exit
    zero and retained 69 selected native rows.
- check_id: C12
  name: Maintained application and acceptance
  status: skipped
  required: true
  target_ids:
  - ENVO:00003031
  summary: Actual event/history, forced canary, full generation, render, required
    gates and saved applied review are still outstanding. Earlier running QC cannot
    certify a future edit.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/animal_manure.yaml
  locator: Whole maintained record, all 25 taxon rows, source attestation and seed
    history
  summary: Exact animal manure identity with unchanged SEEDED mapping status; no graph
    currently present.
  snapshot_sha256: e6b1d70076846e15ac5874425cd3f4d2b971fe185f7a0c2146f95d1655d5a4d1
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/manure-current-native-rows.json
  locator: 'Logical CSV rows: ontology 7361, subclass 5486, PREGO habitat 34, taxa
    6633-6657, PATHS 700. These are parsed-record locators, not physical line numbers.'
  summary: 2077 TAXON assertions with 25 displayed score-4 associations. Selected
    decision, term-request, parent-exclusion and annotation tables have no exact-owner
    row. Physical overlay/review traversal included ignored files and found no exact-target
    overlay or prior exact-target review.
  snapshot_sha256: 0de87d14772c54cd61609ba62e81bf8e3b93c368ed4c4394472dc89d71ff041d
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
- evidence_id: E3
  kind: authority
  reference: http://purl.obolibrary.org/obo/ENVO_00003031
  locator: Exact ENVO:00003860, ENVO:00003031 and ENVO:03501300 stanzas in retained
    woodland-envo-2026-10-23-original.obo
  summary: Read names, definitions, comments and pig-to-animal-to-manure hierarchy.
    The original pig-slurry specimen supports a bounded example within this class,
    not an assertion about every manure material.
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0267693
  locator: 'Dalby et al. 2022 original publisher PDF: derived pages 3-8, 10 and 12-15;
    original pages 4, 6, 10 and 12 visually read. Selected experiment B, Table 3B,
    Figure 3B and Methods statistics.'
  summary: Residual finishing-pig slurry, 500 g per 1 L flask, triplicate flasks per
    treatment, two weeks with 1.3 L/min humidified headspace air. Initial pH 5.5 acidification
    lowered methane under both pure sulfuric and nitric acids (p<0.05); pure nitric
    acid increased N2O-N (p<0.01). Unequal-variance t-tests compare each treatment
    with untreated slurry. No isolated pH or molecular mediator is established.
  snapshot_sha256: 781af756825aa0fe8bc5a36254d730a9745dd4b0a1fa17e4efd7e103d887c57e
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/fourteen-current-projection-proof.json
  locator: Whole native composition at dc13ac850509bfb6ff0809621c8e9381bded7871
  summary: Thirteen candidate graphs across fourteen owners; this owner changes only
    causal_graphs and equals its fully read independent projection. The previous twelve-owner
    plan requires updates for three chemical-node refinements. No event is fabricated.
  snapshot_sha256: de31fb1f498a40bd69af9a9ffafa718221bbaf07578b6e549265250d07cb8d64
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/manure-current-reading.json
  locator: Bounded reading, route results, library status and private projection assessment
  summary: The 19-page CC BY original is validated locally. Catalog lookup returned
    an empty local result; get and ingest each returned generic exit one. No verified
    library registration or sharing is claimed. Fresh NCBI browser attempts yielded
    inaccessible/reCAPTCHA responses, so no new label confirmation is asserted.
  snapshot_sha256: ad92992a11a8f7a4ff77f113be6b7e632061122cad267214cd0021e90b2eadef
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/manure-current-checks.json
  locator: Actually observed terminal checks and preserved failures
  summary: Current records, corrected overlays, native projection and strict projected
    records passed. Initial PROCESS enum rejection and missing-v2-file attempts are
    preserved; they are not successful checks.
  snapshot_sha256: 7c00bd71a796482db86fc611d6a36c2b53233fa0852532ac357f4352d74ace91
  accessed_at: '2026-12-12T20:42:01Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and broader hierarchy
  outcome: supported
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The exact material definition and direct PREGO source agree with the native
    parent. The graph is explicitly a residual pig-slurry example; the broader animal-manure
    placement is not independent replication.
- assessment_id: A2
  area: provenance
  topic: Association units and native status
  outcome: supported
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E1
  - E2
  summary: 2077 TAXON assertions are retained with their source channels and 25 ranked
    score-4 associations. Counts are not abundance, prevalence or a characteristic-role
    claim. No parameter or taxonomy association is promoted to mechanism evidence.
- assessment_id: A3
  area: graph
  topic: Three experimentally bounded acid-treatment edges
  outcome: supported
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Every directed edge cites the selected original experiment. Experimental
    factors retain simultaneous changes in pH and anion supply. Methane and nitrous
    oxide are chemical nodes with cumulative-amount endpoints, not molecular pathway
    or organism-specific activity measurements.
- assessment_id: A4
  area: evidence
  topic: Missing association labels and sample role
  outcome: concern
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The ranks 1 and 2 taxids 100671 and 10090 association entries lack labels.
    Their original PREGO sample roles remain uninspected; the graph does not rely
    on those entries. An inaccessible browser route cannot establish absence or justify
    a guessed correction.
- assessment_id: A5
  area: completeness
  topic: Private proposal versus applied acceptance
  outcome: unknown
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E5
  - E6
  - E7
  summary: The full private projection was read and passes the documented gates. Actual
    maintained application, histories, corpus/site regeneration, final gates and applied
    follow-up remain outstanding. No coverage or status promotion is credited.
findings:
- finding_id: F1
  issue_key: envo-00003031-prego-unlabeled-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Ranked associations retain missing scientific labels
  description: The ranks 1 and 2 taxids 100671 and 10090 entries lack scientific labels
    in the maintained record and selected source rows. No original sample role has
    been established. Retain attributed associations without assigning a microbial,
    characteristic or host role; resolve names only against verified authority and
    through a supported native input.
  target_ids:
  - ENVO:00003031
  field_paths:
  - characteristic_taxa[0].taxon_label
  - characteristic_taxa[1].taxon_label
  evidence_ids:
  - E1
  - E2
  - E6
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association identity, label and provenance
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Reviewed source-qualified correction input where natively supported
  rule_id: 'Native checklist: source association scope and provenance; docs/CURATION.md'
  native_severity: minor
  normalization_reason: Missing labels are directly observed. Their ecological roles
    are unassessed, not judged false. The bounded graph uses neither these associations
    nor inferred taxonomy.
actions:
- action_id: R1
  description: Verify missing labels and the original PREGO association provenance
    before any supported correction.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00003031
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association identity, label and provenance
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Reviewed source-qualified correction input where natively supported
  acceptance_checks:
  - Confirm exact taxon identifiers with original authority evidence and inspect sample-role
    evidence before assigning an ecological interpretation.
  - Preserve stable identifiers, ranking, scores, candidate pool, source channels
    and raw provenance; use a native correction route without bypassing guards.
- action_id: R2
  description: Apply the assessed graph with actual provenance after predecessor acceptance.
  finding_ids: []
  target_ids:
  - ENVO:00003031
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_manure.yaml
    role: proposed mechanism overlay; currently absent
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save and check the current proposal review before maintained application.
  - Record an actual native graph event and session history, force-canary and inspect
    the target, regenerate the full corpus and render.
  - Run required gates, prove unrelated concepts unchanged, and save an applied scientific
    follow-up.
limitations:
- Private proposal, not an applied change or completed goal coverage.
- The source reading is bounded to the reported pages and figures; no raw-data, supplement
  or full-paper audit is claimed. No figure-derived numerical effect size is assigned.
- Triplicate laboratory flasks from one source are not independent farms. Other incubation
  protocols and long-term farm effects are excluded.
- Taxonomy labels and original PREGO sample roles were not comprehensively audited.
  Failed browser routes were not bypassed.
- The validated open-access PDF remains local; failed literature get and ingest are
  preserved without claiming sharing. User-designated local-only sources remain local.
- Actual histories, committed review persistence, maintained application and subsequent
  required gates remain outstanding.
links:
- .temp/soil-causal-20261210/manure-current-reading.json
- .temp/soil-causal-20261210/manure-current-checks.json
- .temp/soil-causal-20261210/fourteen-current-projection-proof.json
```
