# Coastal plain: a bounded wetland-soil saltwater response

- Review: 20261213T075629Z-coastal-plain-saltwater-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T07:53:37.884990Z
- Finished UTC: 2026-12-13T07:56:29.189384Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A five-node, four-edge graph is privately validated for one coastal-plain forested-wetland soil experiment. Two edges record reduced cumulative CO2 and CH4 production under saltwater-mixture treatments. Maintained application and acceptance remain pending; imported taxon associations are preserved without fresh original-sample verification.

## Scope And Provenance

Complete coastal-plain record and native source rows, with a source-backed local graph proposal. Scientific assessment of original taxon sampling provenance and all regional mechanisms is outside this bounded review.

Selection: Exact graphless ENVO:00000090 owner from the expanded terrestrial routing inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000090 | data/habitats/terrestrial/coastal_plain.yaml | generated | coastal plain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000090 | Actual exit zero; log SHA256 36d92e0bc4ee648cda8b811087fccc50747fba843c495891f555f55626ec0159. |
| Native focused validation: current-strict | passed | True | ENVO:00000090 | Actual exit zero; log SHA256 15d8e07d22e8b4e9f1542208ae43bbda539b0a0d214f2738e8bb22d8ea163e71. |
| Native focused validation: projection-strict | passed | True | ENVO:00000090 | Actual exit zero; log SHA256 dffed6f0e6a5eb385126c67ef33142dd53a05dc83af84053f18676ff77f19510. |
| Acceptance of maintained application | unavailable | True | ENVO:00000090 | The candidate is private. The running QC accepts an earlier committed batch and cannot accept this proposal. Native history, forced canary, full generation, product checks and full QC remain pending. |

## Scientific And Domain Assessments

### Landform, sampled component and source identity

identity: supported. Targets: ENVO:00000090.

Preserve the native coastal-plain identity and strictly broader plain parent. The forested-wetland soil is represented as a sampled component of one local example, not as an identity synonym or universal landform property.

### Measured treatment effects and causal limits

graph: supported. Targets: ENVO:00000090.

The saline-water mixture lowers cumulative CO2-C and CH4-C relative to flooded freshwater in wood-free soil. Distinct context edges do not imply causal mediation. No sulfate competition, named taxon, gene, isolated pH effect or specific methanogenesis pathway is inferred.

### Imported counts and ranked associations

provenance: supported. Targets: ENVO:00000090.

Retain 27 TAXON assertions, 25 ranked associations, scores and the annotated_genomes_isolates channel. These are source associations, not 27 experimental plots or demonstrated actors in the Minick experiment. All eleven imported related-synonym annotations remain source-attributed.

### Original sampling roles of imported taxa

provenance: unknown. Targets: ENVO:00000090.

The frozen source rows were read, but original isolate/sample geography and habitat roles were not independently reconstructed. No causal role or characteristic occurrence is assigned from the taxon list.

### Maintained graph application

completeness: concern. Targets: ENVO:00000090.

The source-supported private proposal is absent from maintained curation. Application and all subsequent native acceptance steps remain required; validation of the projection does not close the goal.

## Findings

### F1: Supported local water-treatment graph is not yet maintained

minor / open / confirmed; issue key: envo-00000090-minick2019-water-treatment-example-missing.

The complete private projection supports a bounded example with two measured treatment effects, but no maintained overlay, actual curation event or acceptance exists for this proposal.

## Recommended Actions And Acceptance Checks

### R1

Persist this proposal, recheck it against the execution base, then apply the exact graph through native curation after the already-prepared fifty-three-owner batch.

- Preserve the preceding combined fifty-three-owner plan and its acceptance sequence; this additional owner is a separate later proposal.
- Recheck exact current owner, source hashes and absent overlay; preserve all identity, synonym, count, taxon and parent fields.
- Append one actual ADD_CAUSAL_GRAPH event and one native curation-history record. Read the forced canary before full regeneration.
- Run required causal/record/evidence/ontology/corpus/product/full-QC gates and save an applied follow-up with finding continuity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coastal_plain.yaml; Complete maintained record | supports | Coastal-plain landform identity, plain parent, one PREGO TAXON-count attestation, eleven related synonyms, twenty-five ranked associations, and original SEEDED history read. No graph is maintained. |
| E2 | .temp/soil-causal-20261210/coastal-plain-current-native-context.json; All twenty-nine exact native rows and absence searches | supports | Identity and hierarchy agree with the vendored ontology. The source supplies twenty-seven TAXON assertions and twenty-five ranked rows. Recursive maintained-overlay traversal and hidden/ignored-inclusive canonical/private review search found no exact owner overlay or predecessor target review. |
| E3 | https://doi.org/10.5194/bg-16-4671-2019; Methods 2.1-2.8; Results 3.2; original Figure 3, page 9; Table 4, page 10; Discussion | supports | The four-plot wood-free flooded comparison supports two total treatment effects, with P&lt;0.05 pairwise significance. Original figure pixels were inspected, including the methane-axis break and the contrasting wood-amended CO2 result. |
| E4 | .temp/soil-causal-20261210/coastal-plain-minick2019-source-assessment.json; Scientific scope, visual findings and source-registration verification | supports | The complete HTML scientific main text and selected original PDF material were inspected. The PDF is CC BY 4.0 and durably imported, with actual exit-2 publication pending and exact object/metadata hashes verified. |
| E5 | .temp/soil-causal-20261210/coastal-plain-minick2019-projection-proof.json; Native full composition and focused validation | supports | Only this owner gains a graph; every other field and all 3217 unrelated complete concepts are unchanged. Candidate and complete projection passed native validation. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive coastal-plain mechanism coverage.
- Whole current record, twenty-nine native rows, candidate, projection and complete generated diff were read. No fresh external taxonomic audit or original PREGO sample-provenance reconstruction is asserted.
- The experiment uses four plot composites at one wetland. Seven subsamples per composite are not separate experimental replicates.
- The waters jointly differ in ions, organic carbon and microbial inocula. Only total treatment effects are represented, under the reported storage and incubation conditions.
- The CO2 response is restricted to wood-free flooded soil. Potential cumulative microcosm production is not field atmospheric flux, and no numerical magnitude is digitized.
- The article has inconsistent CO2:CH4 ratio wording between Results and Discussion; that ratio and isotope-inferred pathway claims are not selected.
- Publisher HTML main text and original Figure 3/Table 4 were inspected. Not every PDF page, raw dataset or cited paper was independently reviewed.
- The original is durably imported with publication pending after exit 2. No shared status or publication retry is claimed. Ury 2022 remains an abstract-level alternative; its access ladder found no usable full text.
- Canonical persistence, actual events/history, maintained generation, commit and full acceptance remain pending. The running twenty-four-owner QC does not accept this candidate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T075629Z-coastal-plain-saltwater-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coastal plain: a bounded wetland-soil saltwater response'
started_at: '2026-12-13T07:53:37.884990Z'
finished_at: '2026-12-13T07:56:29.189384Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate scientific assessment of the complete current
    record, source rows, primary experiment, original figure and complete private
    projection. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/coastal_plain.yaml
    sha256: 22fb55b3f634477edf71162cafb89f436e8e00b439432e35997aa55d26add081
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
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000090
  path: data/habitats/terrestrial/coastal_plain.yaml
  label: coastal plain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_plain.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Potential imported annotation correction after source adjudication
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
summary: A five-node, four-edge graph is privately validated for one coastal-plain
  forested-wetland soil experiment. Two edges record reduced cumulative CO2 and CH4
  production under saltwater-mixture treatments. Maintained application and acceptance
  remain pending; imported taxon associations are preserved without fresh original-sample
  verification.
scope:
  description: Complete coastal-plain record and native source rows, with a source-backed
    local graph proposal. Scientific assessment of original taxon sampling provenance
    and all regional mechanisms is outside this bounded review.
  selection: Exact graphless ENVO:00000090 owner from the expanded terrestrial routing
    inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000090
  exclusions:
  - target: Other plains, freshwater-marsh transition soils and separate wetland records
    reason: Distinct habitat owners; the experiment is not transferred to an ecotone
      or equated with the entire landform.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/coastal-plain-minick2019-private/coastal_plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000090
  summary: Actual exit zero; log SHA256 36d92e0bc4ee648cda8b811087fccc50747fba843c495891f555f55626ec0159.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/coastal_plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000090
  summary: Actual exit zero; log SHA256 15d8e07d22e8b4e9f1542208ae43bbda539b0a0d214f2738e8bb22d8ea163e71.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/coastal-plain-minick2019-private/projection-coastal_plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000090
  summary: Actual exit zero; log SHA256 dffed6f0e6a5eb385126c67ef33142dd53a05dc83af84053f18676ff77f19510.
- check_id: C4
  name: Acceptance of maintained application
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000090
  summary: The candidate is private. The running QC accepts an earlier committed batch
    and cannot accept this proposal. Native history, forced canary, full generation,
    product checks and full QC remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coastal_plain.yaml
  locator: Complete maintained record
  summary: Coastal-plain landform identity, plain parent, one PREGO TAXON-count attestation,
    eleven related synonyms, twenty-five ranked associations, and original SEEDED
    history read. No graph is maintained.
  accessed_at: '2026-12-13T07:56:29.189384Z'
  support: supports
  snapshot_sha256: 22fb55b3f634477edf71162cafb89f436e8e00b439432e35997aa55d26add081
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/coastal-plain-current-native-context.json
  locator: All twenty-nine exact native rows and absence searches
  summary: Identity and hierarchy agree with the vendored ontology. The source supplies
    twenty-seven TAXON assertions and twenty-five ranked rows. Recursive maintained-overlay
    traversal and hidden/ignored-inclusive canonical/private review search found no
    exact owner overlay or predecessor target review.
  accessed_at: '2026-12-13T07:56:29.189384Z'
  support: supports
  snapshot_sha256: e85947b8f06d995c1e549cd56cdbb51f97849187616475e22084890db90eaa11
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-16-4671-2019
  locator: Methods 2.1-2.8; Results 3.2; original Figure 3, page 9; Table 4, page
    10; Discussion
  summary: The four-plot wood-free flooded comparison supports two total treatment
    effects, with P<0.05 pairwise significance. Original figure pixels were inspected,
    including the methane-axis break and the contrasting wood-amended CO2 result.
  accessed_at: '2026-12-13T07:56:29.189384Z'
  support: supports
  snapshot_sha256: 320f54d705d2bc18bd1b8b264a16da43f21c53225a7300a456cb46c29e5001dc
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/coastal-plain-minick2019-source-assessment.json
  locator: Scientific scope, visual findings and source-registration verification
  summary: The complete HTML scientific main text and selected original PDF material
    were inspected. The PDF is CC BY 4.0 and durably imported, with actual exit-2
    publication pending and exact object/metadata hashes verified.
  accessed_at: '2026-12-13T07:56:29.189384Z'
  support: supports
  snapshot_sha256: 18cf69e53b0b8526b5d70affeb587187a7072504bcb7f0258bd3a601bd71f920
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/coastal-plain-minick2019-projection-proof.json
  locator: Native full composition and focused validation
  summary: Only this owner gains a graph; every other field and all 3217 unrelated
    complete concepts are unchanged. Candidate and complete projection passed native
    validation.
  accessed_at: '2026-12-13T07:56:29.189384Z'
  support: supports
  snapshot_sha256: 3c11f523b348415e7b3ef75c66362aaf49f00a32216ba0cf5acbdb74d1b99b1f
assessments:
- assessment_id: A1
  area: identity
  topic: Landform, sampled component and source identity
  outcome: supported
  target_ids:
  - ENVO:00000090
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Preserve the native coastal-plain identity and strictly broader plain parent.
    The forested-wetland soil is represented as a sampled component of one local example,
    not as an identity synonym or universal landform property.
- assessment_id: A2
  area: graph
  topic: Measured treatment effects and causal limits
  outcome: supported
  target_ids:
  - ENVO:00000090
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The saline-water mixture lowers cumulative CO2-C and CH4-C relative to
    flooded freshwater in wood-free soil. Distinct context edges do not imply causal
    mediation. No sulfate competition, named taxon, gene, isolated pH effect or specific
    methanogenesis pathway is inferred.
- assessment_id: A3
  area: provenance
  topic: Imported counts and ranked associations
  outcome: supported
  target_ids:
  - ENVO:00000090
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain 27 TAXON assertions, 25 ranked associations, scores and the annotated_genomes_isolates
    channel. These are source associations, not 27 experimental plots or demonstrated
    actors in the Minick experiment. All eleven imported related-synonym annotations
    remain source-attributed.
- assessment_id: A4
  area: provenance
  topic: Original sampling roles of imported taxa
  outcome: unknown
  target_ids:
  - ENVO:00000090
  evidence_ids:
  - E1
  - E2
  summary: The frozen source rows were read, but original isolate/sample geography
    and habitat roles were not independently reconstructed. No causal role or characteristic
    occurrence is assigned from the taxon list.
- assessment_id: A5
  area: completeness
  topic: Maintained graph application
  outcome: concern
  target_ids:
  - ENVO:00000090
  evidence_ids:
  - E1
  - E3
  - E5
  summary: The source-supported private proposal is absent from maintained curation.
    Application and all subsequent native acceptance steps remain required; validation
    of the projection does not close the goal.
findings:
- finding_id: F1
  issue_key: envo-00000090-minick2019-water-treatment-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported local water-treatment graph is not yet maintained
  description: The complete private projection supports a bounded example with two
    measured treatment effects, but no maintained overlay, actual curation event or
    acceptance exists for this proposal.
  target_ids:
  - ENVO:00000090
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_plain.yaml
    role: Conditional future owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded goal-specific completeness finding; no claim that
    the habitat identity or imported source observations are invalid.
actions:
- action_id: R1
  description: Persist this proposal, recheck it against the execution base, then
    apply the exact graph through native curation after the already-prepared fifty-three-owner
    batch.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000090
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_plain.yaml
    role: Conditional future owner-specific causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Preserve the preceding combined fifty-three-owner plan and its acceptance sequence;
    this additional owner is a separate later proposal.
  - Recheck exact current owner, source hashes and absent overlay; preserve all identity,
    synonym, count, taxon and parent fields.
  - Append one actual ADD_CAUSAL_GRAPH event and one native curation-history record.
    Read the forced canary before full regeneration.
  - Run required causal/record/evidence/ontology/corpus/product/full-QC gates and
    save an applied follow-up with finding continuity.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive coastal-plain
  mechanism coverage.
- Whole current record, twenty-nine native rows, candidate, projection and complete
  generated diff were read. No fresh external taxonomic audit or original PREGO sample-provenance
  reconstruction is asserted.
- The experiment uses four plot composites at one wetland. Seven subsamples per composite
  are not separate experimental replicates.
- The waters jointly differ in ions, organic carbon and microbial inocula. Only total
  treatment effects are represented, under the reported storage and incubation conditions.
- The CO2 response is restricted to wood-free flooded soil. Potential cumulative microcosm
  production is not field atmospheric flux, and no numerical magnitude is digitized.
- The article has inconsistent CO2:CH4 ratio wording between Results and Discussion;
  that ratio and isotope-inferred pathway claims are not selected.
- Publisher HTML main text and original Figure 3/Table 4 were inspected. Not every
  PDF page, raw dataset or cited paper was independently reviewed.
- The original is durably imported with publication pending after exit 2. No shared
  status or publication retry is claimed. Ury 2022 remains an abstract-level alternative;
  its access ladder found no usable full text.
- Canonical persistence, actual events/history, maintained generation, commit and
  full acceptance remain pending. The running twenty-four-owner QC does not accept
  this candidate.
links:
- https://doi.org/10.5194/bg-16-4671-2019
```
