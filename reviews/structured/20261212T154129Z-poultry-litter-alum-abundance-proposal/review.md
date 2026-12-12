# Poultry litter: alum-incubation abundance graph proposal

- Review: 20261212T154129Z-poultry-litter-alum-abundance-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T15:37:59.779638Z
- Finished UTC: 2026-12-12T15:41:29.754173Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A three-node, two-edge laboratory graph is supported as a bounded abundance comparison. Its private native projection preserves all other target fields and 3,217 unrelated concepts. The existing provisional minor PREGO provenance finding remains open; maintained application and final acceptance are pending.

## Scope And Provenance

Whole exact poultry-litter owner, both source concepts, prior finding and one controlled incubation.

Selection: Graphless soil-amendment material selected from the label screen, with exact GOLD/PREGO owner resolution.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002192 | data/habitats/engineered/poultry_litter.yaml | generated | poultry litter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict validation | passed | True | ENVO:00002192 | Observed session 90814 exit 0. One record, zero errors. |
| Candidate overlay validation | passed | True | ENVO:00002192 | Observed session 66817 exit 0. Three nodes and two cited edges; corrected the rejected evidence enum before this pass. |
| Native projection and complete-concept comparison | passed | True | ENVO:00002192 | Observed session 12810 exit 0. Only the target causal_graphs field changes. |
| Projected strict validation | passed | True | ENVO:00002192 | Observed session 23246 exit 0. One projected record, zero errors. |
| Applied full acceptance | skipped | True | ENVO:00002192 | The proposal is unapplied; baseline QC68223 remains live at frozen HEAD3c42fa4. Real event, history, forced canary, generation and final gates remain outstanding. |

## Scientific And Domain Assessments

### Merged material scope

identity: supported. Targets: ENVO:00002192.

Retain the GOLD/PREGO poultry-litter identity. The study concerns used bedding material; it does not merge litter with the bird, poultry-house air or the separate deep-litter subtype.

### Parents and definition boundary

grounding: supported. Targets: ENVO:00002192.

Animal litter is the ontology parent; animal waste is contributed by the GOLD path. Used litter supports this context. The absence of an ontology text definition is not filled by extrapolating the assay; fresh unused bedding remains a boundary limitation.

### Units, scores and status

provenance: supported. Targets: ENVO:00002192.

Keep ORGANISM and TAXON counts separate. Score 4 is a source association score, not measured prevalence or experimental confidence. Two ITEM decisions derive REVIEWED without a status edit.

### Existing PREGO association lineage

evidence: concern. Targets: ENVO:00002192.

All three source associations are preserved without characteristic-role promotion. The prior metazoan association finding remains open and the graph provides no evidence resolving it.

### Treatment and measurement scope

graph: supported. Targets: ENVO:00002192.

Edges concern measured abundance of the incubated assemblages. They do not assert viability, growth rate, universal field response, pH mediation or ammonia flux. Community nodes denote sampled assemblages rather than a universal bacterial or fungal taxon.

### Accepted enrichment and missing source detail

completeness: unknown. Targets: ENVO:00002192.

Whole private projection is supported. Actual application and acceptance remain pending; original PREGO samples and frozen GOLD membership are not reconstructed.

## Findings

### F1: Unlabeled metazoan PREGO association needs sample-level role verification

minor / open / provisional; issue key: envo-00002192-prego-36987-association-provenance.

The unchanged PREGO association for NCBITaxon:36987 still lacks inspected sample-level support. The prior review identified it as the metazoan Coptotermes formosanus; this pass has not re-fetched that taxonomy response or the original association samples. Preserve its source attribution and tied score without assigning a microbial, characteristic or host role. The proposed graph does not use this taxon.

## Recommended Actions And Acceptance Checks

### R1

Retain the existing PREGO provenance follow-up and resolve it only with original association-level evidence.

- Preserve the exact predecessor finding identity; do not infer resolution from the new graph or valid taxonomy alone.

### R2

Apply the assessed graph after baseline QC and saved proposal review.

- Append an actual graph event and native session history.
- Validate overlays, force-canary and inspect the whole target; regenerate and render through native tools.
- Preserve all other fields and unrelated concepts; pass required gates and save an applied follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/poultry_litter.yaml; Whole record | supports | Exact ENVO material, two parents, two attestations, three PREGO associations and three derived history entries. |
| E2 | Authoritative native rows; decisions.tsv:532,1488; gold_ecosystem_paths.tsv:402; prego_habitats.tsv:462; prego_habitat_taxa.tsv:6270-6272; ontology_terms.tsv:7275 | supports | GOLD contributes 21 ORGANISM assertions and PREGO three TAXON associations with tied score 4. Both contributors have ITEM REVIEW decisions. No exact-path BioSample, triad, study or parameter contribution in the captured rows; the litter bioaerosol triad is another source path. |
| E3 | reviews/structured/20261010T011542Z-poultry_litter/review.yaml; Whole immutable review and F1 | supports | Prior source/ontology review and taxonomy lookup support the recorded identity and unresolved association concern. Its dated workbook counts and external sample checks are historical evidence, not newly inspected memberships. |
| E4 | https://www.researchgate.net/publication/23411122_Effect_of_Alum_Treatment_on_the_Concentration_of_Total_and_Ureolytic_Microorganisms_in_Poultry_Litter; Cook et al. 2008 author-uploaded full text; incubation and molecular Methods, Results, tables/captions and Discussion | supports | Triplicate incubations show lower bacterial abundance estimates at week 12 and higher fungal estimates at week 16 under alum. DNA-based cell estimates use assumed rRNA copy numbers. The separate field comparison did not reproduce the bacterial decrease. |
| E5 | https://www.ars.usda.gov/research/publications/publication/?seqNo115=219250; USDA ARS publication record and technical abstract | supports | Confirms authors, title and Journal of Environmental Quality 37:2360-2367; summarizes the same laboratory comparison, not independent replication. |
| E6 | Private native projection; Complete written target and concept comparison | supports | All source counts, taxa, status, hierarchy and prior history remain unchanged; actual graph event is not fabricated. |
| E7 | Current owner capture; Ignored-inclusive overlay and exact-target structured-review search | supports | No overlay among 323; one prior exact-target review. Other reviews mentioning the term only as context were not counted as exact-target reviews. |

## Limits And Additional Notes

- Private, unapplied and unsaved; no completed enrichment is claimed.
- Original author-uploaded article text, tables and captions were inspected in the browser. Figures were not visually inspected. No p-value or formal significance test is inferred from means and standard deviations.
- One source house supplied the incubation. Lower bacterial abundance was not reproduced by the separate four-house comparison; neither field randomization nor a general field effect is asserted.
- Assumed rRNA copies per cell and total-DNA measurements limit absolute abundance interpretation. The complete treatment also changed litter pH, moisture and initial litter mass; mediation was not isolated.
- Shared-library list completed with an empty catalog; get ended with generic exit1 in session6604. This is not proof of remote absence. No local article file, durable import or publication is claimed.
- The first candidate validation failed in session6322 because LABORATORY_EXPERIMENT is not a native evidence enum. It was corrected to LABORATORY and revalidated successfully.
- Prior external taxonomy, sample and licensed workbook observations are attributed to the historical review and were not re-fetched here. No whole-corpus scientific completion is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T154129Z-poultry-litter-alum-abundance-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Poultry litter: alum-incubation abundance graph proposal'
started_at: '2026-12-12T15:37:59.779638Z'
finished_at: '2026-12-12T15:41:29.754173Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-target, native-row, primary-text and private-projection
    review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A three-node, two-edge laboratory graph is supported as a bounded abundance
  comparison. Its private native projection preserves all other target fields and
  3,217 unrelated concepts. The existing provisional minor PREGO provenance finding
  remains open; maintained application and final acceptance are pending.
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
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/poultry_litter.yaml
    sha256: 5c22c29b2f019d5b4003a2cfa50f7171b1131f6e7413d9e8b112811db41d38b6
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: reviews/structured/20261010T011542Z-poultry_litter/review.yaml
    sha256: 864ae6f157aea09e007a7f26a4d5430c6324925740c2839cb765317935e01262
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002192
  path: data/habitats/engineered/poultry_litter.yaml
  label: poultry litter
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/poultry_litter.yaml
    role: Proposed mechanism overlay; currently absent
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD and PREGO source decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definitions, if present
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen GOLD source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO associations
scope:
  description: Whole exact poultry-litter owner, both source concepts, prior finding
    and one controlled incubation.
  selection: Graphless soil-amendment material selected from the label screen, with
    exact GOLD/PREGO owner resolution.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002192
  exclusions:
  - target: Poultry deep litter, generic animal litter and poultry-litter bioaerosol
    reason: Read as hierarchy or source context only; no graph transfer or full neighboring-record
      review.
checks:
- check_id: C1
  name: Current strict validation
  command: just validate-strict data/habitats/engineered/poultry_litter.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002192
  summary: Observed session 90814 exit 0. One record, zero errors.
- check_id: C2
  name: Candidate overlay validation
  command: just validate-causal .temp/soil-causal-20261210/poultry-litter-candidate/poultry_litter.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002192
  summary: Observed session 66817 exit 0. Three nodes and two cited edges; corrected
    the rejected evidence enum before this pass.
- check_id: C3
  name: Native projection and complete-concept comparison
  command: uv run python .temp/soil-causal-20261210/prove_poultry_litter_candidate.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002192
  summary: Observed session 12810 exit 0. Only the target causal_graphs field changes.
- check_id: C4
  name: Projected strict validation
  command: just validate-strict .temp/soil-causal-20261210/poultry-litter-projection/poultry_litter.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002192
  summary: Observed session 23246 exit 0. One projected record, zero errors.
- check_id: C5
  name: Applied full acceptance
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00002192
  summary: The proposal is unapplied; baseline QC68223 remains live at frozen HEAD3c42fa4.
    Real event, history, forced canary, generation and final gates remain outstanding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/poultry_litter.yaml
  locator: Whole record
  summary: Exact ENVO material, two parents, two attestations, three PREGO associations
    and three derived history entries.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
  snapshot_sha256: 5c22c29b2f019d5b4003a2cfa50f7171b1131f6e7413d9e8b112811db41d38b6
- evidence_id: E2
  kind: record_content
  reference: Authoritative native rows
  locator: decisions.tsv:532,1488; gold_ecosystem_paths.tsv:402; prego_habitats.tsv:462;
    prego_habitat_taxa.tsv:6270-6272; ontology_terms.tsv:7275
  summary: GOLD contributes 21 ORGANISM assertions and PREGO three TAXON associations
    with tied score 4. Both contributors have ITEM REVIEW decisions. No exact-path
    BioSample, triad, study or parameter contribution in the captured rows; the litter
    bioaerosol triad is another source path.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
  snapshot_sha256: 0f7a98b843596daeec53eb9dece1013dcf5ca88663647af6c2704b49df713e36
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261010T011542Z-poultry_litter/review.yaml
  locator: Whole immutable review and F1
  summary: Prior source/ontology review and taxonomy lookup support the recorded identity
    and unresolved association concern. Its dated workbook counts and external sample
    checks are historical evidence, not newly inspected memberships.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
  snapshot_sha256: 864ae6f157aea09e007a7f26a4d5430c6324925740c2839cb765317935e01262
- evidence_id: E4
  kind: primary_source
  reference: https://www.researchgate.net/publication/23411122_Effect_of_Alum_Treatment_on_the_Concentration_of_Total_and_Ureolytic_Microorganisms_in_Poultry_Litter
  locator: Cook et al. 2008 author-uploaded full text; incubation and molecular Methods,
    Results, tables/captions and Discussion
  summary: Triplicate incubations show lower bacterial abundance estimates at week
    12 and higher fungal estimates at week 16 under alum. DNA-based cell estimates
    use assumed rRNA copy numbers. The separate field comparison did not reproduce
    the bacterial decrease.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
- evidence_id: E5
  kind: authority
  reference: https://www.ars.usda.gov/research/publications/publication/?seqNo115=219250
  locator: USDA ARS publication record and technical abstract
  summary: Confirms authors, title and Journal of Environmental Quality 37:2360-2367;
    summarizes the same laboratory comparison, not independent replication.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
- evidence_id: E6
  kind: validation
  reference: Private native projection
  locator: Complete written target and concept comparison
  summary: All source counts, taxa, status, hierarchy and prior history remain unchanged;
    actual graph event is not fabricated.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
  snapshot_sha256: eb01191e6b437031fe437f21caf9950c842d04764d24b8ebf525869437cde48f
- evidence_id: E7
  kind: validation
  reference: Current owner capture
  locator: Ignored-inclusive overlay and exact-target structured-review search
  summary: No overlay among 323; one prior exact-target review. Other reviews mentioning
    the term only as context were not counted as exact-target reviews.
  accessed_at: '2026-12-12T15:41:29.754173Z'
  support: supports
  snapshot_sha256: 7eb37026cb1b6da598a2f9359590f7bc7950fdaf68f8d35e8a392ac97695ec93
assessments:
- assessment_id: A1
  area: identity
  topic: Merged material scope
  outcome: supported
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Retain the GOLD/PREGO poultry-litter identity. The study concerns used
    bedding material; it does not merge litter with the bird, poultry-house air or
    the separate deep-litter subtype.
- assessment_id: A2
  area: grounding
  topic: Parents and definition boundary
  outcome: supported
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Animal litter is the ontology parent; animal waste is contributed by the
    GOLD path. Used litter supports this context. The absence of an ontology text
    definition is not filled by extrapolating the assay; fresh unused bedding remains
    a boundary limitation.
- assessment_id: A3
  area: provenance
  topic: Units, scores and status
  outcome: supported
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E1
  - E2
  summary: Keep ORGANISM and TAXON counts separate. Score 4 is a source association
    score, not measured prevalence or experimental confidence. Two ITEM decisions
    derive REVIEWED without a status edit.
- assessment_id: A4
  area: evidence
  topic: Existing PREGO association lineage
  outcome: concern
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E1
  - E2
  - E3
  summary: All three source associations are preserved without characteristic-role
    promotion. The prior metazoan association finding remains open and the graph provides
    no evidence resolving it.
- assessment_id: A5
  area: graph
  topic: Treatment and measurement scope
  outcome: supported
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Edges concern measured abundance of the incubated assemblages. They do
    not assert viability, growth rate, universal field response, pH mediation or ammonia
    flux. Community nodes denote sampled assemblages rather than a universal bacterial
    or fungal taxon.
- assessment_id: A6
  area: completeness
  topic: Accepted enrichment and missing source detail
  outcome: unknown
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E3
  - E6
  - E7
  summary: Whole private projection is supported. Actual application and acceptance
    remain pending; original PREGO samples and frozen GOLD membership are not reconstructed.
findings:
- finding_id: F1
  issue_key: envo-00002192-prego-36987-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: provisional
  title: Unlabeled metazoan PREGO association needs sample-level role verification
  description: The unchanged PREGO association for NCBITaxon:36987 still lacks inspected
    sample-level support. The prior review identified it as the metazoan Coptotermes
    formosanus; this pass has not re-fetched that taxonomy response or the original
    association samples. Preserve its source attribution and tied score without assigning
    a microbial, characteristic or host role. The proposed graph does not use this
    taxon.
  target_ids:
  - ENVO:00002192
  field_paths:
  - characteristic_taxa[0]
  evidence_ids:
  - E1
  - E2
  - E3
  rule_id: 'Native checklist: source scope, strictly broader parents and evidence
    strength; docs/CURATION.md'
  native_severity: minor
  normalization_reason: Taxonomy identity is confirmed, but the record explicitly
    attributes an observed source association and does not set is_characteristic.
    Non-microbial identity alone does not prove the ecological association false,
    so this is a bounded provisional provenance finding, not a blocker.
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source-concept grounding and review depth
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: generated identity, parents, status and attestations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: source inventory transformations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source-scored taxon associations
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261010T011542Z-poultry_litter
    finding_id: F1
actions:
- action_id: R1
  description: Retain the existing PREGO provenance follow-up and resolve it only
    with original association-level evidence.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source-concept grounding and review depth
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: generated identity, parents, status and attestations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: source inventory transformations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source-scored taxon associations
  acceptance_checks:
  - Preserve the exact predecessor finding identity; do not infer resolution from
    the new graph or valid taxonomy alone.
- action_id: R2
  description: Apply the assessed graph after baseline QC and saved proposal review.
  finding_ids: []
  target_ids:
  - ENVO:00002192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/poultry_litter.yaml
    role: Proposed mechanism overlay; currently absent
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append an actual graph event and native session history.
  - Validate overlays, force-canary and inspect the whole target; regenerate and render
    through native tools.
  - Preserve all other fields and unrelated concepts; pass required gates and save
    an applied follow-up.
limitations:
- Private, unapplied and unsaved; no completed enrichment is claimed.
- Original author-uploaded article text, tables and captions were inspected in the
  browser. Figures were not visually inspected. No p-value or formal significance
  test is inferred from means and standard deviations.
- One source house supplied the incubation. Lower bacterial abundance was not reproduced
  by the separate four-house comparison; neither field randomization nor a general
  field effect is asserted.
- Assumed rRNA copies per cell and total-DNA measurements limit absolute abundance
  interpretation. The complete treatment also changed litter pH, moisture and initial
  litter mass; mediation was not isolated.
- Shared-library list completed with an empty catalog; get ended with generic exit1
  in session6604. This is not proof of remote absence. No local article file, durable
  import or publication is claimed.
- The first candidate validation failed in session6322 because LABORATORY_EXPERIMENT
  is not a native evidence enum. It was corrected to LABORATORY and revalidated successfully.
- Prior external taxonomy, sample and licensed workbook observations are attributed
  to the historical review and were not re-fetched here. No whole-corpus scientific
  completion is asserted.
links:
- https://www.researchgate.net/publication/23411122_Effect_of_Alum_Treatment_on_the_Concentration_of_Total_and_Ureolytic_Microorganisms_in_Poultry_Litter
- https://doi.org/10.2134/jeq2008.0024
native_verdict: Bounded laboratory graph supported; original minor association concern
  open; application pending
```
