# BTO root nodule: Lotus leghemoglobin perturbation proposal

- Review: 20261212T150650Z-bto-root-nodule-leghemoglobin-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T15:03:37.869695Z
- Finished UTC: 2026-12-12T15:06:50.192896Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A private four-node, three-edge proposal captures a bounded Lotus nodule perturbation experiment. Native projection changes only the target graph field and preserves all 3,217 other complete concepts, including the distinct ENVO root-nodule owner. Application remains pending.

## Scope And Provenance

BTO:0001190 and one controlled leghemoglobin study.

Selection: Exact graphless BTO owner selected from the soil-related label screen; ENVO:01000164 remains a separate unmodified record.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001190 | data/habitats/host_associated/root_nodule.yaml | generated | root nodule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict validation | passed | True | BTO:0001190 | Observed session 13999 exit 0. One complete record. |
| Candidate overlay validation | passed | True | BTO:0001190 | Observed session 43129 exit 0. Four nodes and three cited edges. |
| Native projection and unrelated-concept comparison | passed | True | BTO:0001190 | Observed session 43910 exit 0. Only target causal_graphs differs; validated writer used. |
| Projected strict validation | passed | True | BTO:0001190 | Observed session 71724 exit 0. Complete projected target. |
| Applied full quality gates | skipped | True | BTO:0001190 | QC session 68223 remains live on the frozen committed base. This proposal is unapplied; actual canary, event, history, site and acceptance gates are pending. |

## Scientific And Domain Assessments

### Anatomical habitat and owner boundary

identity: supported. Targets: BTO:0001190.

The BTO definition denotes the microbial site on legume roots. Retain exact BTO identity and HOST_ASSOCIATED category. Use the unique future owner curation/causal_graphs/bto_root_nodule.yaml. Similar labels do not establish equivalence with the broader ENVO wording.

### Source counts, synonyms and status

provenance: supported. Targets: BTO:0001190.

Preserve 91 TAXON assertions, score 4, annotated_genomes_isolates and 25 ranked entries with candidate_pool 91. The 92 direct assertions are not substituted for distinct taxa. Broad words such as nodule remain RELATED_SYNONYM. SEEDED follows the absent ITEM decision keyed by habitatmech:PREGO.31576f0f1e.

### Taxon association and missing environmental parameters

scope: unknown. Targets: BTO:0001190.

The 25 entries reproduce PREGO associations, not independently demonstrated characteristic residents. Nonlegume-associated and broad taxon entries require source-level adjudication before deletion or promotion. No environmental parameter, parent or experiment-derived taxon is added.

### Perturbation-to-assay support

graph: supported. Targets: BTO:0001190.

The graph keeps the experimental interventions and comparative endpoint explicit. It does not convert the separate R7A transcriptome experiment into evidence for the MAFF303099 phenotype or infer downstream oxygen mediation.

### Pending application and bounded source access

completeness: unknown. Targets: BTO:0001190.

The current graph gap has a supported private proposal. Application, actual histories, rendering and final checks remain outstanding. Ott (2005) remains a lead rather than an additional supporting experiment.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### R1

Persist the assessed proposal and apply it through the unique BTO overlay after current QC completes.

- Recheck pinned current and candidate bytes and prove composition with the next batch.
- Append an actual graph curation event and native session history at application.
- Validate, force-canary and inspect the full record, then regenerate without pruning.
- Preserve the separate ENVO record and all non-graph BTO fields; render and complete required quality gates.
- Save a native applied follow-up with actual outcomes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/root_nodule.yaml; Whole record | supports | Exact BTO anatomical habitat, SEEDED status, eight related synonyms, one PREGO attestation, 25 ranked source-associated taxa and one seed-history event. |
| E2 | Authoritative HabitatMech source rows; PATHS 216/786; PREGO habitats 197; PREGO taxa 1715-1739; ontology 1191/7669; decisions 1579 | supports | BTO has no item decision or parent edge in the captured inputs. The ENVO-directed GOLD decision belongs to a different source owner. The PREGO row reports 91 taxa and 92 direct assertions, which are different counts. |
| E3 | https://doi.org/10.1111/nph.16077; Wang et al. (2019), Materials and Methods; Results on knockout and complementation; Figures 2-3 captions; relevant Discussion | supports | Original publisher-provided text was read through the ResearchGate preview. It supports the three comparative activity edges and their stated controls. |
| E4 | Private native projection; Whole projected record and complete-concept comparison | supports | Identity, source counts, taxa, category, status and existing history remain unchanged. |
| E5 | Current native capture; Ignored-inclusive overlay and saved-review inventory | supports | All 323 maintained overlay YAML descendants and all saved review YAML descendants were examined for exact ownership. No BTO overlay or saved BTO review was found; root_nodule.yaml belongs to ENVO:01000164. |

## Limits And Additional Notes

- This private proposal is not a saved review or completed maintained enrichment.
- Selected original text and captions were inspected. Figure images, raw data and Supplementary Methods S1 were not visually or independently checked; no absolute flux or unreported growth-medium details are claimed.
- The primary paper is free to read but copyrighted; no local Wang article file or shared copy has been acquired in this pass.
- Ott (2005) publisher PDF retrieval returned HTTP 403 after OpenAlex resolution. ORBi offered only a copy request; no author was contacted. No edge relies on its abstract.
- PREGO taxon associations remain source annotations and are not a scientific endorsement of all 25 organisms as characteristic legume-nodule inhabitants.
- The absence findings are bounded to the captured maintained overlay and saved-review inventories, including hidden and ignored files.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T150650Z-bto-root-nodule-leghemoglobin-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'BTO root nodule: Lotus leghemoglobin perturbation proposal'
started_at: '2026-12-12T15:03:37.869695Z'
finished_at: '2026-12-12T15:06:50.192896Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific assessment of the whole target and projection,
    exact native rows, and selected original experimental text. No independent peer
    review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: A private four-node, three-edge proposal captures a bounded Lotus nodule
  perturbation experiment. Native projection changes only the target graph field and
  preserves all 3,217 other complete concepts, including the distinct ENVO root-nodule
  owner. Application remains pending.
source:
  git_revision: 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/root_nodule.yaml
    sha256: a910b2e51fdec4f1d4b5db863be0a449d72df69663284f12c1389b778d73ef14
    role: context
  - path: curation/decisions.tsv
    sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1234e5d330315081e7e5c6c3bad2971292b7aff64666fe432103086bdb4809a1
    role: context
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/root_nodule.yaml
    sha256: 8864a65aa5f7ecca2168ea470264016459f1b5037d73c66844270487c3235307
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: BTO:0001190
  path: data/habitats/host_associated/root_nodule.yaml
  label: root nodule
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bto_root_nodule.yaml
    role: Proposed unique BTO mechanism overlay; currently absent
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source review decisions keyed by habitatmech:PREGO.31576f0f1e
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: PREGO source counts, channels and related synonyms
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: PREGO source-associated taxa
scope:
  description: BTO:0001190 and one controlled leghemoglobin study.
  selection: Exact graphless BTO owner selected from the soil-related label screen;
    ENVO:01000164 remains a separate unmodified record.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - BTO:0001190
  exclusions:
  - target: ENVO:01000164 scientific content
    reason: Only its owner identifier, path and definition were checked to avoid a
      same-slug overlay collision; its existing mechanism was not assessed here.
checks:
- check_id: C1
  name: Current strict validation
  command: just validate-strict data/habitats/host_associated/root_nodule.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001190
  summary: Observed session 13999 exit 0. One complete record.
- check_id: C2
  name: Candidate overlay validation
  command: just validate-causal .temp/soil-causal-20261210/bto-root-nodule-candidate/bto_root_nodule.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001190
  summary: Observed session 43129 exit 0. Four nodes and three cited edges.
- check_id: C3
  name: Native projection and unrelated-concept comparison
  command: uv run python .temp/soil-causal-20261210/prove_bto_root_nodule_candidate.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001190
  summary: Observed session 43910 exit 0. Only target causal_graphs differs; validated
    writer used.
- check_id: C4
  name: Projected strict validation
  command: just validate-strict .temp/soil-causal-20261210/bto-root-nodule-projection/root_nodule.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - BTO:0001190
  summary: Observed session 71724 exit 0. Complete projected target.
- check_id: C5
  name: Applied full quality gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - BTO:0001190
  summary: QC session 68223 remains live on the frozen committed base. This proposal
    is unapplied; actual canary, event, history, site and acceptance gates are pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/root_nodule.yaml
  locator: Whole record
  summary: Exact BTO anatomical habitat, SEEDED status, eight related synonyms, one
    PREGO attestation, 25 ranked source-associated taxa and one seed-history event.
  accessed_at: '2026-12-12T15:06:50.192896Z'
  support: supports
  snapshot_sha256: 8864a65aa5f7ecca2168ea470264016459f1b5037d73c66844270487c3235307
- evidence_id: E2
  kind: record_content
  reference: Authoritative HabitatMech source rows
  locator: PATHS 216/786; PREGO habitats 197; PREGO taxa 1715-1739; ontology 1191/7669;
    decisions 1579
  summary: BTO has no item decision or parent edge in the captured inputs. The ENVO-directed
    GOLD decision belongs to a different source owner. The PREGO row reports 91 taxa
    and 92 direct assertions, which are different counts.
  accessed_at: '2026-12-12T15:06:50.192896Z'
  support: supports
  snapshot_sha256: 7844dc527bbb7718cea073e2e1d31da39fb7d7c7ea508b01685c72bce8cc3e03
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/nph.16077
  locator: Wang et al. (2019), Materials and Methods; Results on knockout and complementation;
    Figures 2-3 captions; relevant Discussion
  summary: Original publisher-provided text was read through the ResearchGate preview.
    It supports the three comparative activity edges and their stated controls.
  accessed_at: '2026-12-12T15:06:50.192896Z'
  support: supports
- evidence_id: E4
  kind: validation
  reference: Private native projection
  locator: Whole projected record and complete-concept comparison
  summary: Identity, source counts, taxa, category, status and existing history remain
    unchanged.
  accessed_at: '2026-12-12T15:06:50.192896Z'
  support: supports
  snapshot_sha256: ccc6c12e03e06df8eb6a898f9fd60b8359991a1b7f68527e0f55352ffd231ce5
- evidence_id: E5
  kind: validation
  reference: Current native capture
  locator: Ignored-inclusive overlay and saved-review inventory
  summary: All 323 maintained overlay YAML descendants and all saved review YAML descendants
    were examined for exact ownership. No BTO overlay or saved BTO review was found;
    root_nodule.yaml belongs to ENVO:01000164.
  accessed_at: '2026-12-12T15:06:50.192896Z'
  support: supports
  snapshot_sha256: cc77181cb1da206bb1500a5ed4d6ea7f0c712bbb7109fdd75ac9d4deb327bba4
assessments:
- assessment_id: A1
  area: identity
  topic: Anatomical habitat and owner boundary
  outcome: supported
  target_ids:
  - BTO:0001190
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The BTO definition denotes the microbial site on legume roots. Retain exact
    BTO identity and HOST_ASSOCIATED category. Use the unique future owner curation/causal_graphs/bto_root_nodule.yaml.
    Similar labels do not establish equivalence with the broader ENVO wording.
- assessment_id: A2
  area: provenance
  topic: Source counts, synonyms and status
  outcome: supported
  target_ids:
  - BTO:0001190
  evidence_ids:
  - E1
  - E2
  summary: Preserve 91 TAXON assertions, score 4, annotated_genomes_isolates and 25
    ranked entries with candidate_pool 91. The 92 direct assertions are not substituted
    for distinct taxa. Broad words such as nodule remain RELATED_SYNONYM. SEEDED follows
    the absent ITEM decision keyed by habitatmech:PREGO.31576f0f1e.
- assessment_id: A3
  area: scope
  topic: Taxon association and missing environmental parameters
  outcome: unknown
  target_ids:
  - BTO:0001190
  evidence_ids:
  - E1
  - E2
  summary: The 25 entries reproduce PREGO associations, not independently demonstrated
    characteristic residents. Nonlegume-associated and broad taxon entries require
    source-level adjudication before deletion or promotion. No environmental parameter,
    parent or experiment-derived taxon is added.
- assessment_id: A4
  area: graph
  topic: Perturbation-to-assay support
  outcome: supported
  target_ids:
  - BTO:0001190
  evidence_ids:
  - E3
  - E4
  summary: The graph keeps the experimental interventions and comparative endpoint
    explicit. It does not convert the separate R7A transcriptome experiment into evidence
    for the MAFF303099 phenotype or infer downstream oxygen mediation.
- assessment_id: A5
  area: completeness
  topic: Pending application and bounded source access
  outcome: unknown
  target_ids:
  - BTO:0001190
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The current graph gap has a supported private proposal. Application, actual
    histories, rendering and final checks remain outstanding. Ott (2005) remains a
    lead rather than an additional supporting experiment.
findings: []
actions:
- action_id: R1
  description: Persist the assessed proposal and apply it through the unique BTO overlay
    after current QC completes.
  finding_ids: []
  target_ids:
  - BTO:0001190
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bto_root_nodule.yaml
    role: Prospective BTO mechanism overlay
  acceptance_checks:
  - Recheck pinned current and candidate bytes and prove composition with the next
    batch.
  - Append an actual graph curation event and native session history at application.
  - Validate, force-canary and inspect the full record, then regenerate without pruning.
  - Preserve the separate ENVO record and all non-graph BTO fields; render and complete
    required quality gates.
  - Save a native applied follow-up with actual outcomes.
limitations:
- This private proposal is not a saved review or completed maintained enrichment.
- Selected original text and captions were inspected. Figure images, raw data and
  Supplementary Methods S1 were not visually or independently checked; no absolute
  flux or unreported growth-medium details are claimed.
- The primary paper is free to read but copyrighted; no local Wang article file or
  shared copy has been acquired in this pass.
- Ott (2005) publisher PDF retrieval returned HTTP 403 after OpenAlex resolution.
  ORBi offered only a copy request; no author was contacted. No edge relies on its
  abstract.
- PREGO taxon associations remain source annotations and are not a scientific endorsement
  of all 25 organisms as characteristic legume-nodule inhabitants.
- The absence findings are bounded to the captured maintained overlay and saved-review
  inventories, including hidden and ignored files.
links:
- https://doi.org/10.1111/nph.16077
- https://www.researchgate.net/publication/334750490_CRISPRCas9_knockout_of_leghemoglobin_genes_in_Lotus_japonicus_uncovers_their_synergistic_roles_in_symbiotic_nitrogen_fixation
native_verdict: bounded genetic perturbation proposal supported; application pending
```
