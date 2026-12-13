# Steppe: add bounded rainfall effects on laboratory soil respiration

- Review: 20261213T023746Z-steppe-rainfall-soil-respiration-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T02:31:37.747883Z
- Finished UTC: 2026-12-13T02:37:46.317937Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The steppe identity and broader grassland-area parent reproduce the committed ontology slice. Zhao et al. provide a randomized field rainfall experiment with a laboratory assay of sampled topsoil. The proposed four-node graph encodes two specific rainfall contrasts and preserves the distinction between field treatment and laboratory respiration. Existing ontology synonyms, source units, native status and taxon metadata remain unchanged. Maintained application and full acceptance are pending.

## Scope And Provenance

Entire steppe record, exact PREGO and ontology inputs, selected rainfall experiment, private overlay and complete native projection.

Selection: One graphless terrestrial owner outside the original soil worklist and existing queued proposals.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000262 | data/habitats/terrestrial/steppe.yaml | generated | steppe |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:00000262 | Actual exit 0; log .temp/soil-causal-20261210/steppe-zhao-overlay-validation.log SHA256 d36ce75406278ae8c0cae9a6594969a5fbeb0cd1ab0302b8dd2e39b1056e7e95. |
| Native overlay or strict record check 2 | passed | True | ENVO:00000262 | Actual exit 0; log .temp/soil-causal-20261210/steppe-zhao-current-validation.log SHA256 353d9f6e282f8188ead23ed3107f90cdf01b00a2f0198ac86d657b93be07bd94. |
| Native overlay or strict record check 3 | passed | True | ENVO:00000262 | Actual exit 0; log .temp/soil-causal-20261210/steppe-zhao-projection-validation.log SHA256 7716c7e76728d56bc75e6c84258d221ef9d724ffdb2f1071d59dd183fd7f5030. |
| Complete maintained acceptance | unavailable | True | ENVO:00000262 | The running frozen-base QC excludes this private candidate. Maintained application needs its own reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Steppe setting and soil compartment

identity: supported. Targets: ENVO:00000262.

The record remains the steppe landscape, with its broader grassland-area parent. The author-described Duolun semiarid steppe and short vegetation provide a bounded setting; topsoil is the measured compartment. Ontology-source aliases are preserved as source provenance, without treating every grassland biome or source taxon isolation site as this experiment.

### Two controlled rainfall contrasts

graph: supported. Targets: ENVO:00000262.

Two field-treatment context edges and two measured-response edges encode -60% rainfall decreasing and +40% rainfall increasing laboratory soil respiration relative to ambient. Treatments are experimental factors and the measured endpoint is an environmental parameter. Source types distinguish natural-system treatment from the laboratory measurement.

### Replication and interpretation limits

evidence: concern. Targets: ENVO:00000262.

Six plot composites per treatment are the field replicates; four cores per plot are pooled. Respiration is measured only in 2012. Moisture normalization is unspecified and the endpoint includes the total treatment response carried into fresh soil. The experiment does not isolate microbial acclimation, establish whole-soil field flux or support a monotonic all-range rainfall response.

### Native provenance and taxa

consistency: supported. Targets: ENVO:00000262.

The four TAXON units, score, ranks and candidate pools retain PREGO association meaning. No listed taxon is inserted as a mediator or linked to the Duolun samples. No source-concept ITEM decision supports promoting SEEDED to REVIEWED. Host, anatomy and MIxS roles are not introduced.

### Bounded proposal and incomplete external checks

completeness: concern. Targets: ENVO:00000262.

This is one evidence-backed enrichment, not comprehensive steppe mechanisms. External taxonomy remains partial, and original isolation-source support is not audited. Maintained application, actual histories, full acceptance and an applied review remain necessary.

## Findings

### F1: Supported rainfall effects on sampled-soil respiration are not represented

minor / open / confirmed; issue key: envo-00000262-supported-rainfall-soil-respiration-graph-missing.

The maintained record is graphless. A four-node, four-edge private overlay captures two experimentally supported contrasts while retaining laboratory measurement and field-sampling limits. This goal-specific enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the two bounded rainfall contrasts after preceding curation is accepted and reviewed.

- Recheck the accepted execution-base owner, source inputs and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session-history record with real agent identity and executed checks.
- Inspect the native canary and complete generated diff; pass causal/strict validation, reproduction, rendering and full QC.
- Preserve SEEDED status, ontology-source synonym provenance, TAXON units and existing PREGO associations.
- Retain the plot/core distinction, 2012-only laboratory endpoint and bounded rainfall contrasts; save an evidence-backed applied follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/steppe.yaml; Entire generated record | supports | The EXACT, SEEDED steppe record contains an ENVO definition, grassland-area parent, ontology and PREGO synonyms, one TAXON-unit attestation of four and four ranked taxon associations. It has one seeding event and no causal graph. |
| E2 | .temp/soil-causal-20261210/steppe-current-native-context.json; Physical lines: PATHS 531; PREGO habitat 417; taxa 4396-4399; ontology 6699/6851; subclass 4895 | supports | Identity, parent and source metadata match committed input rows; ontology rows are neither deprecated nor label-only. No exact-owner decision, definition, exclusion or annotation-correction row exists. Physical recursive overlay scanning found no owner overlay. The separate hidden/ignored-inclusive exact-ID review search returned no matches; broad steppe text matched only a taxon epithet in an alkaline-water review. |
| E3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4830937/; Zhao et al. 2016, Methods; Table 1; original PDF page 4 Figure 4a | supports | Six randomized field plots per rainfall level supply pooled 0-10 cm topsoil. After root removal, fresh soil was incubated at 25 C for 14 days and evolved CO2 measured by alkali absorption and titration. Figure 4a places -60%, ambient and +40% treatments in different letter groups. The snapshot hashes the validated publisher PDF. |
| E4 | https://doi.org/10.1038/srep24317; Complete primary main text; original page 4; selected contrast and assay assessment | supports | The complete reading preserves plot versus core replication, 2012-only respiration, field treatment versus laboratory endpoint and unspecified assay moisture normalization. It excludes converted field flux, direct carbon-use efficiency, marginal biomass effects and unproven PLFA mediation. This hash identifies the reading assessment. |
| E5 | https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=396595; NCBI pages for 396595 and 555779; two additional pages unavailable | supports | Two cached NCBI pages, seven and six months old, confirm the retained K90mix and ASO3-1 names. Browser verification prevented complete checks for 308853 and 332522. This is a partial name check, not habitat-prevalence or isolation-source evidence. |
| E6 | .temp/soil-causal-20261210/steppe-zhao-projection-proof.json; Three actual native focused checks and complete before/after comparison | supports | Overlay and strict current/projected validation pass. Only causal_graphs changes in this owner and 3217 other complete native concepts remain equal. No maintained graph event or native session history has been written. |

## Limits And Additional Notes

- Same-agent review of one selected experiment; no independent scientific review or exhaustive steppe mechanism coverage.
- Main article text, Table 1 and captions were read; original PDF page 4 with Figures4-5 was visually inspected. Other original pages, supplements and raw data were not visually audited. No exact plot digitization or pairwise P value is supplied.
- One site and one 2012 respiration sampling date. Six randomized plots per level are genuine field replication; pooled cores and laboratory aliquots are not additional independent plots. Assay moisture normalization and technical replicate counts are unspecified.
- Fresh-soil laboratory respiration is not whole-soil field heterotrophic flux. The omnibus treatment test is not either pairwise P value. Metabolic quotient, PLFA correlations and a marginal biomass test do not establish direct carbon-use efficiency, mediation or significant biomass increase.
- Two cached NCBI pages support retained names, while two other pages returned browser verification. No complete current taxonomic, original isolation-source or habitat-prevalence audit is claimed.
- The library catalog returned an empty object and PDF get failed generically; neither proves remote absence. CC BY 4.0 XML and publisher PDF were acquired and validated through public services. XML import returned exit 2 with a verified durable local object; all observed registration states are in the hashed reading receipt. No successful shared publication is claimed.
- Ontology identity, parent and synonyms were checked against the committed slice rather than a new ontology release. No grounding, hierarchy, source or taxon change is proposed.
- Private proposal only. Native review persistence, maintained overlay/event/history, generated changes, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T023746Z-steppe-rainfall-soil-respiration-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Steppe: add bounded rainfall effects on laboratory soil respiration'
started_at: '2026-12-13T02:31:37.747883Z'
finished_at: '2026-12-13T02:37:46.317937Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    exact native rows, primary main text and original Figure 4, complete candidate
    and native projection. No independent review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/steppe.yaml
    sha256: afdb812629fc6bcb4100b718fc0d2bdedbea90cd4c8679b1db179d412d6c0a65
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000262
  path: data/habitats/terrestrial/steppe.yaml
  label: steppe
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/steppe.yaml
    role: Proposed native causal overlay
summary: The steppe identity and broader grassland-area parent reproduce the committed
  ontology slice. Zhao et al. provide a randomized field rainfall experiment with
  a laboratory assay of sampled topsoil. The proposed four-node graph encodes two
  specific rainfall contrasts and preserves the distinction between field treatment
  and laboratory respiration. Existing ontology synonyms, source units, native status
  and taxon metadata remain unchanged. Maintained application and full acceptance
  are pending.
scope:
  description: Entire steppe record, exact PREGO and ontology inputs, selected rainfall
    experiment, private overlay and complete native projection.
  selection: One graphless terrestrial owner outside the original soil worklist and
    existing queued proposals.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000262
  exclusions:
  - target: Other rainfall levels, broader biome records and source taxon isolation
      sites
    reason: The graph selects -60% and +40% rainfall versus ambient. It does not accept
      all-range monotonicity, infer soil mechanisms from source taxon associations
      or automatically enrich related habitats.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/steppe-zhao-candidate/steppe.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000262
  summary: Actual exit 0; log .temp/soil-causal-20261210/steppe-zhao-overlay-validation.log
    SHA256 d36ce75406278ae8c0cae9a6594969a5fbeb0cd1ab0302b8dd2e39b1056e7e95.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/steppe.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000262
  summary: Actual exit 0; log .temp/soil-causal-20261210/steppe-zhao-current-validation.log
    SHA256 353d9f6e282f8188ead23ed3107f90cdf01b00a2f0198ac86d657b93be07bd94.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/steppe-zhao-projection/steppe.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000262
  summary: Actual exit 0; log .temp/soil-causal-20261210/steppe-zhao-projection-validation.log
    SHA256 7716c7e76728d56bc75e6c84258d221ef9d724ffdb2f1071d59dd183fd7f5030.
- check_id: C4
  name: Complete maintained acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000262
  summary: The running frozen-base QC excludes this private candidate. Maintained
    application needs its own reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/steppe.yaml
  locator: Entire generated record
  summary: The EXACT, SEEDED steppe record contains an ENVO definition, grassland-area
    parent, ontology and PREGO synonyms, one TAXON-unit attestation of four and four
    ranked taxon associations. It has one seeding event and no causal graph.
  accessed_at: '2026-12-13T02:37:46.317937Z'
  support: supports
  snapshot_sha256: afdb812629fc6bcb4100b718fc0d2bdedbea90cd4c8679b1db179d412d6c0a65
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/steppe-current-native-context.json
  locator: 'Physical lines: PATHS 531; PREGO habitat 417; taxa 4396-4399; ontology
    6699/6851; subclass 4895'
  summary: Identity, parent and source metadata match committed input rows; ontology
    rows are neither deprecated nor label-only. No exact-owner decision, definition,
    exclusion or annotation-correction row exists. Physical recursive overlay scanning
    found no owner overlay. The separate hidden/ignored-inclusive exact-ID review
    search returned no matches; broad steppe text matched only a taxon epithet in
    an alkaline-water review.
  accessed_at: '2026-12-13T02:37:46.317937Z'
  support: supports
  snapshot_sha256: 90887407adde917161f4569bee534bd056831df25f24847357cd81efd1df1163
- evidence_id: E3
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4830937/
  locator: Zhao et al. 2016, Methods; Table 1; original PDF page 4 Figure 4a
  summary: Six randomized field plots per rainfall level supply pooled 0-10 cm topsoil.
    After root removal, fresh soil was incubated at 25 C for 14 days and evolved CO2
    measured by alkali absorption and titration. Figure 4a places -60%, ambient and
    +40% treatments in different letter groups. The snapshot hashes the validated
    publisher PDF.
  accessed_at: '2026-12-13T02:37:46.317937Z'
  support: supports
  snapshot_sha256: 0b35b41b61a9784014bca2bd53dcf1cca06e52c4bc9f286074666ff38e61a38c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/srep24317
  locator: Complete primary main text; original page 4; selected contrast and assay
    assessment
  summary: The complete reading preserves plot versus core replication, 2012-only
    respiration, field treatment versus laboratory endpoint and unspecified assay
    moisture normalization. It excludes converted field flux, direct carbon-use efficiency,
    marginal biomass effects and unproven PLFA mediation. This hash identifies the
    reading assessment.
  accessed_at: '2026-12-13T02:37:46.317937Z'
  support: supports
  snapshot_sha256: 6113e277080bfad7dc68b3d3f151134a17efdeedb40fb6366e2dde0239c87cea
- evidence_id: E5
  kind: primary_source
  reference: https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=396595
  locator: NCBI pages for 396595 and 555779; two additional pages unavailable
  summary: Two cached NCBI pages, seven and six months old, confirm the retained K90mix
    and ASO3-1 names. Browser verification prevented complete checks for 308853 and
    332522. This is a partial name check, not habitat-prevalence or isolation-source
    evidence.
  accessed_at: '2026-12-13T02:37:46.317937Z'
  support: supports
  snapshot_sha256: 6113e277080bfad7dc68b3d3f151134a17efdeedb40fb6366e2dde0239c87cea
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/steppe-zhao-projection-proof.json
  locator: Three actual native focused checks and complete before/after comparison
  summary: Overlay and strict current/projected validation pass. Only causal_graphs
    changes in this owner and 3217 other complete native concepts remain equal. No
    maintained graph event or native session history has been written.
  accessed_at: '2026-12-13T02:37:46.317937Z'
  support: supports
  snapshot_sha256: 7a35380b32c99f83b05ebc240b4e2ef628fe1459ccf9a1dd41cc5c5f508f64bd
assessments:
- assessment_id: A1
  area: identity
  topic: Steppe setting and soil compartment
  outcome: supported
  target_ids:
  - ENVO:00000262
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The record remains the steppe landscape, with its broader grassland-area
    parent. The author-described Duolun semiarid steppe and short vegetation provide
    a bounded setting; topsoil is the measured compartment. Ontology-source aliases
    are preserved as source provenance, without treating every grassland biome or
    source taxon isolation site as this experiment.
- assessment_id: A2
  area: graph
  topic: Two controlled rainfall contrasts
  outcome: supported
  target_ids:
  - ENVO:00000262
  evidence_ids:
  - E3
  - E4
  summary: Two field-treatment context edges and two measured-response edges encode
    -60% rainfall decreasing and +40% rainfall increasing laboratory soil respiration
    relative to ambient. Treatments are experimental factors and the measured endpoint
    is an environmental parameter. Source types distinguish natural-system treatment
    from the laboratory measurement.
- assessment_id: A3
  area: evidence
  topic: Replication and interpretation limits
  outcome: concern
  target_ids:
  - ENVO:00000262
  evidence_ids:
  - E3
  - E4
  summary: Six plot composites per treatment are the field replicates; four cores
    per plot are pooled. Respiration is measured only in 2012. Moisture normalization
    is unspecified and the endpoint includes the total treatment response carried
    into fresh soil. The experiment does not isolate microbial acclimation, establish
    whole-soil field flux or support a monotonic all-range rainfall response.
- assessment_id: A4
  area: consistency
  topic: Native provenance and taxa
  outcome: supported
  target_ids:
  - ENVO:00000262
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The four TAXON units, score, ranks and candidate pools retain PREGO association
    meaning. No listed taxon is inserted as a mediator or linked to the Duolun samples.
    No source-concept ITEM decision supports promoting SEEDED to REVIEWED. Host, anatomy
    and MIxS roles are not introduced.
- assessment_id: A5
  area: completeness
  topic: Bounded proposal and incomplete external checks
  outcome: concern
  target_ids:
  - ENVO:00000262
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  summary: This is one evidence-backed enrichment, not comprehensive steppe mechanisms.
    External taxonomy remains partial, and original isolation-source support is not
    audited. Maintained application, actual histories, full acceptance and an applied
    review remain necessary.
findings:
- finding_id: F1
  issue_key: envo-00000262-supported-rainfall-soil-respiration-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported rainfall effects on sampled-soil respiration are not represented
  description: The maintained record is graphless. A four-node, four-edge private
    overlay captures two experimentally supported contrasts while retaining laboratory
    measurement and field-sampling limits. This goal-specific enrichment remains open
    until maintained application and acceptance.
  target_ids:
  - ENVO:00000262
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/steppe.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Partial external name checks
    do not establish an incorrect taxon annotation or justify an unsupported repair.
actions:
- action_id: R1
  description: Apply the two bounded rainfall contrasts after preceding curation is
    accepted and reviewed.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/steppe.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the accepted execution-base owner, source inputs and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session-history record
    with real agent identity and executed checks.
  - Inspect the native canary and complete generated diff; pass causal/strict validation,
    reproduction, rendering and full QC.
  - Preserve SEEDED status, ontology-source synonym provenance, TAXON units and existing
    PREGO associations.
  - Retain the plot/core distinction, 2012-only laboratory endpoint and bounded rainfall
    contrasts; save an evidence-backed applied follow-up.
limitations:
- Same-agent review of one selected experiment; no independent scientific review or
  exhaustive steppe mechanism coverage.
- Main article text, Table 1 and captions were read; original PDF page 4 with Figures4-5
  was visually inspected. Other original pages, supplements and raw data were not
  visually audited. No exact plot digitization or pairwise P value is supplied.
- One site and one 2012 respiration sampling date. Six randomized plots per level
  are genuine field replication; pooled cores and laboratory aliquots are not additional
  independent plots. Assay moisture normalization and technical replicate counts are
  unspecified.
- Fresh-soil laboratory respiration is not whole-soil field heterotrophic flux. The
  omnibus treatment test is not either pairwise P value. Metabolic quotient, PLFA
  correlations and a marginal biomass test do not establish direct carbon-use efficiency,
  mediation or significant biomass increase.
- Two cached NCBI pages support retained names, while two other pages returned browser
  verification. No complete current taxonomic, original isolation-source or habitat-prevalence
  audit is claimed.
- The library catalog returned an empty object and PDF get failed generically; neither
  proves remote absence. CC BY 4.0 XML and publisher PDF were acquired and validated
  through public services. XML import returned exit 2 with a verified durable local
  object; all observed registration states are in the hashed reading receipt. No successful
  shared publication is claimed.
- Ontology identity, parent and synonyms were checked against the committed slice
  rather than a new ontology release. No grounding, hierarchy, source or taxon change
  is proposed.
- Private proposal only. Native review persistence, maintained overlay/event/history,
  generated changes, commit and full acceptance remain pending.
links:
- https://doi.org/10.1038/srep24317
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4830937/
- https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=555779
```
