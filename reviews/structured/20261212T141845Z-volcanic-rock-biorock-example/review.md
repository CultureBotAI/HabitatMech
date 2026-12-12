# Volcanic rock: bounded olivine-basalt experimental example

- Review: 20261212T141845Z-volcanic-rock-biorock-example
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T14:16:37.650947Z
- Finished UTC: 2026-12-12T14:18:45.097341Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A private three-node, two-edge graph represents the BioRock inoculation response as an explicit olivine-basalt example within volcanic rock. It shares evidence with the basalt proposal and adds no independent replication. The complete native projection changes only this target graph; application and final gates remain pending.

## Scope And Provenance

Volcanic-rock material ENVO:00002015, its PREGO source concept, and the selected olivine-basalt experimental example.

Selection: Graphless lithic material adjacent to soil-weathering curation; distinguish broad material scope from the exact experimental substrate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002015 | data/habitats/terrestrial/volcanic_rock.yaml | generated | volcanic rock |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current closed-schema validation | passed | True | ENVO:00002015 | Observed session 77105 exit 0. One complete target, zero errors. |
| Candidate overlay schema | passed | True | ENVO:00002015 | Observed session 35858 exit 0. Three nodes and two cited laboratory edges. |
| Complete native projection comparison | passed | True | ENVO:00002015 | Observed session 15631 exit 0. All 3,217 unrelated complete concepts are unchanged. Only causal_graphs differs in the selected document. |
| Projected closed-schema validation | passed | True | ENVO:00002015 | Observed session 70487 exit 0. One target, zero errors. Whole current and projected documents and whole candidate read. |
| Current input fidelity | passed | True | ENVO:00002015 | Observed session 80194 exit 0. The native seeder reproduces the whole current document; all ten PREGO labels or missing labels, ranks, scores and pool sizes match the frozen inventory. |
| Applied products and full quality gates | skipped | True | ENVO:00002015 | Full-QC session 68223 remains running on this frozen base. This private proposal has no actual curation event, maintained canary or rendered product; applied gates remain pending. |

## Scientific And Domain Assessments

### Material scope and strictly broader parent

identity: supported. Targets: ENVO:00002015.

Retain ENVO:00002015 volcanic rock and ENVO:00001995 rock parent. Original substrate identification plus the basalt definition supports inclusion of this narrow example; no source or habitat identity is remapped.

### Source annotations and native status

provenance: supported. Targets: ENVO:00002015.

Preserve ten TAXON assertions, score 4, the environmental_samples channel, one related synonym and ten source-associated taxa. Two taxa lack labels in the frozen inventory. These data do not prove prevalence or a shared community. The exact minted PREGO source key lacks a decision in the ignored-inclusive maintained-input search; retain SEEDED status.

### Within-condition treatment responses

graph: supported. Targets: ENVO:00002015.

Two edges preserve separate comparisons of complete inoculation protocol against matching sterile controls at nominal 0.4 g and 1 g on the ISS. They do not compare gravity effects or isolate an EPS, enzyme or acidification mechanism.

### Reused experimental example and measurement limits

scope: supported. Targets: ENVO:00002015.

This is the same study proposed for basalt, not additional replication. Three chambers per group share some hardware. Technical readings and eight measured elements do not increase biological replication; unadjusted tests, fixation and later processing limit inference.

### Application remains pending

completeness: unknown. Targets: ENVO:00002015.

Isolated schema and complete-corpus checks pass. Maintained application, actual histories, full quality gates, rendering and native review persistence are outstanding. No completed-enrichment credit is assigned.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### R1

Apply this scoped volcanic-rock example with the reviewed material batch once the frozen quality check and prior applied assessment permit maintained edits.

- Preserve exact candidate and input hashes and the explicit shared-study, substrate and measurement limits.
- Verify combination with the other material candidates through the native corpus before applying them together.
- Append actual native event and session history, validate the overlay and inspect a complete forced canary.
- Preserve identity, source annotations, mapping status and unrelated records during regeneration.
- Complete product, reproduction, evidence, history and full quality gates; save a native applied follow-up with actual results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/volcanic_rock.yaml; Whole current document | supports | Exact ENVO material identity, rock parent, one PREGO attestation with ten TAXON assertions, one related synonym, ten source-associated taxa and original seed history. No present graph or material parameter. |
| E2 | data/raw/prego_habitats.tsv; Habitat row 337; taxon rows 5626-5635; ontology rows 7177 and 7741; subclass row 5276; PATHS row 609 | supports | The inventory supports the source projection. Basalt is explicitly defined as volcanic rock, while the volcanic-rock parent remains generic rock. The broad rock parameter rows 612-614 are not attached to this narrower owner. |
| E3 | https://doi.org/10.1038/s41467-020-19276-w; Original Results and Methods, especially Bioleaching substrate and sample processing | supports | The experiment uses Icelandic olivine-basalt slides, dried S. desiccabilis culture inoculation and matching uninoculated controls. The selected endpoints follow fixation and acid preservation. This is a substrate-specific example, not evidence for every volcanic rock. |
| E4 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-19276-w/MediaObjects/41467_2020_19276_MOESM1_ESM.pdf; Supplementary Tables 2, 4 and 8; earlier original-page and Figure 2 reading retained by exact hashes | supports | Eight heavy-element means are higher in both selected nominal-gravity conditions; individual reported comparisons support the direction. Shared hardware, small chamber count, multiple testing and sample processing remain explicit limits. |
| E5 | Private volcanic-rock native projection; Complete corpus comparison and schema-validated target | supports | Candidate e0982da2db57a1aa7c05353f7652f2156a0d6f7d8cf3af31e9df5f17d866f71e; projection 94fa5c5bf408c6bbe2bb3ec00866ae60f1f4a9654769163e16c68c43d33674cd. No unrelated complete concept changes and no actual event is written. |
| E6 | Volcanic-rock source scope and reuse record; Fresh selected primary-text reading plus exact-byte reuse of prior fuller source reading | supports | The same BioRock study is proposed for basalt and volcanic rock. The added placement contributes no independent experiment. Local literature registration remains pending, not shared. |

## Limits And Additional Notes

- Private partial review only; no maintained changes or saved bundle. Full QC and applied gates remain outstanding.
- One olivine-basalt experiment cannot establish the behavior of every volcanic lithology or all microbes in this habitat.
- The source leaves the biological mediator unresolved; the graph describes a preparation-to-endpoint response.
- No raw Edinburgh dataset reanalysis, multiplicity correction or hardware-cluster analysis was performed.
- The current review reread selected original experimental sections and reused earlier fuller source/figure reading by exact file hashes; it does not claim a second fresh complete-paper reading.
- Taxon annotations match the frozen source. Individual original PREGO associations, present nomenclature and characteristic residency were not independently established.
- The absence search included ignored files in the stated curation paths only; no global literature absence claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T141845Z-volcanic-rock-biorock-example
kind: record
repository: CultureBotAI/HabitatMech
title: 'Volcanic rock: bounded olivine-basalt experimental example'
started_at: '2026-12-12T14:16:37.650947Z'
finished_at: '2026-12-12T14:18:45.097341Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent review of the whole current record and projection,
    exact relevant source rows, and selected original experimental sections; earlier
    complete source and figure reading is reused by exact byte identity. Not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: A private three-node, two-edge graph represents the BioRock inoculation response
  as an explicit olivine-basalt example within volcanic rock. It shares evidence with
  the basalt proposal and adds no independent replication. The complete native projection
  changes only this target graph; application and final gates remain pending.
source:
  git_revision: 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1234e5d330315081e7e5c6c3bad2971292b7aff64666fe432103086bdb4809a1
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/volcanic_rock.yaml
    sha256: 1d6651e14b440a35e58a220ba8e7051124e744250fd6dff622e5478bc43cb09e
    role: target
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002015
  path: data/habitats/terrestrial/volcanic_rock.yaml
  label: volcanic rock
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native input and curation context
scope:
  description: Volcanic-rock material ENVO:00002015, its PREGO source concept, and
    the selected olivine-basalt experimental example.
  selection: Graphless lithic material adjacent to soil-weathering curation; distinguish
    broad material scope from the exact experimental substrate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002015
  exclusions:
  - target: Other volcanic lithologies, raw-data reanalysis and independent verification
      of every PREGO taxon association
    reason: No common response across all volcanic rocks or uniform resident community
      is inferred.
checks:
- check_id: C1
  name: Current closed-schema validation
  command: just validate-strict data/habitats/terrestrial/volcanic_rock.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002015
  summary: Observed session 77105 exit 0. One complete target, zero errors.
- check_id: C2
  name: Candidate overlay schema
  command: just validate-causal .temp/soil-causal-20261210/volcanic-rock-candidate/volcanic_rock.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002015
  summary: Observed session 35858 exit 0. Three nodes and two cited laboratory edges.
- check_id: C3
  name: Complete native projection comparison
  command: uv run python .temp/soil-causal-20261210/prove_volcanic_rock_candidate.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002015
  summary: Observed session 15631 exit 0. All 3,217 unrelated complete concepts are
    unchanged. Only causal_graphs differs in the selected document.
- check_id: C4
  name: Projected closed-schema validation
  command: just validate-strict .temp/soil-causal-20261210/volcanic-rock-projection/volcanic_rock.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002015
  summary: Observed session 70487 exit 0. One target, zero errors. Whole current and
    projected documents and whole candidate read.
- check_id: C5
  name: Current input fidelity
  command: uv run python .temp/soil-causal-20261210/inspect_volcanic_rock_3c42fa4.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002015
  summary: Observed session 80194 exit 0. The native seeder reproduces the whole current
    document; all ten PREGO labels or missing labels, ranks, scores and pool sizes
    match the frozen inventory.
- check_id: C6
  name: Applied products and full quality gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00002015
  summary: Full-QC session 68223 remains running on this frozen base. This private
    proposal has no actual curation event, maintained canary or rendered product;
    applied gates remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/volcanic_rock.yaml
  locator: Whole current document
  summary: Exact ENVO material identity, rock parent, one PREGO attestation with ten
    TAXON assertions, one related synonym, ten source-associated taxa and original
    seed history. No present graph or material parameter.
  accessed_at: '2026-12-12T14:18:45.097341Z'
  support: supports
  snapshot_sha256: 1d6651e14b440a35e58a220ba8e7051124e744250fd6dff622e5478bc43cb09e
- evidence_id: E2
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: Habitat row 337; taxon rows 5626-5635; ontology rows 7177 and 7741; subclass
    row 5276; PATHS row 609
  summary: The inventory supports the source projection. Basalt is explicitly defined
    as volcanic rock, while the volcanic-rock parent remains generic rock. The broad
    rock parameter rows 612-614 are not attached to this narrower owner.
  accessed_at: '2026-12-12T14:18:45.097341Z'
  support: supports
  snapshot_sha256: a38c842b922f7e974970f3ad19196f233b34f35a02dac2e8b8112043910fdf46
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-19276-w
  locator: Original Results and Methods, especially Bioleaching substrate and sample
    processing
  summary: The experiment uses Icelandic olivine-basalt slides, dried S. desiccabilis
    culture inoculation and matching uninoculated controls. The selected endpoints
    follow fixation and acid preservation. This is a substrate-specific example, not
    evidence for every volcanic rock.
  accessed_at: '2026-12-12T14:18:45.097341Z'
  support: supports
  snapshot_sha256: ced9ad060812013f60f9b748e1c1baf8e2c32a52bf1c82427b6fa84ff3fb427f
- evidence_id: E4
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-19276-w/MediaObjects/41467_2020_19276_MOESM1_ESM.pdf
  locator: Supplementary Tables 2, 4 and 8; earlier original-page and Figure 2 reading
    retained by exact hashes
  summary: Eight heavy-element means are higher in both selected nominal-gravity conditions;
    individual reported comparisons support the direction. Shared hardware, small
    chamber count, multiple testing and sample processing remain explicit limits.
  accessed_at: '2026-12-12T14:18:45.097341Z'
  support: supports
  snapshot_sha256: 9edfd2f55fc255b3715186de7fd97d2c73b112fbb2d7774ae67dcbb046c22a20
- evidence_id: E5
  kind: validation
  reference: Private volcanic-rock native projection
  locator: Complete corpus comparison and schema-validated target
  summary: Candidate e0982da2db57a1aa7c05353f7652f2156a0d6f7d8cf3af31e9df5f17d866f71e;
    projection 94fa5c5bf408c6bbe2bb3ec00866ae60f1f4a9654769163e16c68c43d33674cd. No
    unrelated complete concept changes and no actual event is written.
  accessed_at: '2026-12-12T14:18:45.097341Z'
  support: supports
  snapshot_sha256: be02f7d02a80d46749d2c55014e4f2615f47b80d42267615d9bb16dec97e7d84
- evidence_id: E6
  kind: validation
  reference: Volcanic-rock source scope and reuse record
  locator: Fresh selected primary-text reading plus exact-byte reuse of prior fuller
    source reading
  summary: The same BioRock study is proposed for basalt and volcanic rock. The added
    placement contributes no independent experiment. Local literature registration
    remains pending, not shared.
  accessed_at: '2026-12-12T14:18:45.097341Z'
  support: supports
  snapshot_sha256: e7e5ce3613c21574cc182b88c253616e02a9e36fa3a959a23f2d7bd8cbacae6c
assessments:
- assessment_id: A1
  area: identity
  topic: Material scope and strictly broader parent
  outcome: supported
  target_ids:
  - ENVO:00002015
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Retain ENVO:00002015 volcanic rock and ENVO:00001995 rock parent. Original
    substrate identification plus the basalt definition supports inclusion of this
    narrow example; no source or habitat identity is remapped.
- assessment_id: A2
  area: provenance
  topic: Source annotations and native status
  outcome: supported
  target_ids:
  - ENVO:00002015
  evidence_ids:
  - E1
  - E2
  summary: Preserve ten TAXON assertions, score 4, the environmental_samples channel,
    one related synonym and ten source-associated taxa. Two taxa lack labels in the
    frozen inventory. These data do not prove prevalence or a shared community. The
    exact minted PREGO source key lacks a decision in the ignored-inclusive maintained-input
    search; retain SEEDED status.
- assessment_id: A3
  area: graph
  topic: Within-condition treatment responses
  outcome: supported
  target_ids:
  - ENVO:00002015
  evidence_ids:
  - E3
  - E4
  summary: Two edges preserve separate comparisons of complete inoculation protocol
    against matching sterile controls at nominal 0.4 g and 1 g on the ISS. They do
    not compare gravity effects or isolate an EPS, enzyme or acidification mechanism.
- assessment_id: A4
  area: scope
  topic: Reused experimental example and measurement limits
  outcome: supported
  target_ids:
  - ENVO:00002015
  evidence_ids:
  - E3
  - E4
  - E6
  summary: This is the same study proposed for basalt, not additional replication.
    Three chambers per group share some hardware. Technical readings and eight measured
    elements do not increase biological replication; unadjusted tests, fixation and
    later processing limit inference.
- assessment_id: A5
  area: completeness
  topic: Application remains pending
  outcome: unknown
  target_ids:
  - ENVO:00002015
  evidence_ids:
  - E5
  - E6
  summary: Isolated schema and complete-corpus checks pass. Maintained application,
    actual histories, full quality gates, rendering and native review persistence
    are outstanding. No completed-enrichment credit is assigned.
findings: []
actions:
- action_id: R1
  description: Apply this scoped volcanic-rock example with the reviewed material
    batch once the frozen quality check and prior applied assessment permit maintained
    edits.
  finding_ids: []
  target_ids:
  - ENVO:00002015
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/volcanic_rock.yaml
    role: Prospective authoritative overlay
  acceptance_checks:
  - Preserve exact candidate and input hashes and the explicit shared-study, substrate
    and measurement limits.
  - Verify combination with the other material candidates through the native corpus
    before applying them together.
  - Append actual native event and session history, validate the overlay and inspect
    a complete forced canary.
  - Preserve identity, source annotations, mapping status and unrelated records during
    regeneration.
  - Complete product, reproduction, evidence, history and full quality gates; save
    a native applied follow-up with actual results.
limitations:
- Private partial review only; no maintained changes or saved bundle. Full QC and
  applied gates remain outstanding.
- One olivine-basalt experiment cannot establish the behavior of every volcanic lithology
  or all microbes in this habitat.
- The source leaves the biological mediator unresolved; the graph describes a preparation-to-endpoint
  response.
- No raw Edinburgh dataset reanalysis, multiplicity correction or hardware-cluster
  analysis was performed.
- The current review reread selected original experimental sections and reused earlier
  fuller source/figure reading by exact file hashes; it does not claim a second fresh
  complete-paper reading.
- Taxon annotations match the frozen source. Individual original PREGO associations,
  present nomenclature and characteristic residency were not independently established.
- The absence search included ignored files in the stated curation paths only; no
  global literature absence claim is made.
links:
- https://doi.org/10.1038/s41467-020-19276-w
- https://doi.org/10.7488/ds/2908
native_verdict: supported basalt example within volcanic rock; application pending
```
