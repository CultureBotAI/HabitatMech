# Temperate mixed forest biome: nitrogen addition and a potential enzyme activity ratio

- Review: 20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T04:08:56.057989Z
- Finished UTC: 2026-12-13T04:12:52.050048Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native temperate mixed-forest identity, climax definition, three parents and PREGO metadata reproduce the committed inputs. A four-node proposal represents the Changbai N50-versus-CK field comparison and lower potential beta-glucosidase/acid-phosphatase activity ratio in each of three sampled layers. Broadleaf/coniferous vegetation and temperate continental monsoon climate are explicitly reported. The assay ratio, three-block design, conflicting replication wording and incomplete assay protocol remain explicit. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole temperate mixed forest biome owner, selected native inputs, original Changbai field comparison and separate graph projection.

Selection: Graphless temperate broadleaf-coniferous forest biome with a directly measured soil assay response to experimental nitrogen addition.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000212 | data/habitats/terrestrial/temperate_mixed_forest_biome.yaml | generated | temperate mixed forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000212 | Actual exit 0; log .temp/soil-causal-20261210/temperate-mixed-xiao-overlay-validation.log SHA256 d442353ca96c7e3c2d065b43655ed946d838eaafe53c5204f8f8a3bfe9d12917. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000212 | Actual exit 0; log .temp/soil-causal-20261210/temperate-mixed-xiao-current-validation.log SHA256 2d9896dce7e0608bc5e0fa4a0d824e8ea4a12725c3ec24c29925f427f7390fac. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000212 | Actual exit 0; log .temp/soil-causal-20261210/temperate-mixed-xiao-projection-validation.log SHA256 7df34359737c7144a4dfa1f53665b5e12d46b9512fbcad8dff03c37f2d947c0d. |
| Maintained full acceptance | unavailable | True | ENVO:01000212 | The live frozen-base QC excludes this private proposal. Maintained application requires reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Temperate climate, mixed vegetation and sampled soil

identity: supported. Targets: ENVO:01000212.

The original names Korean pine, Mongolian oak and Amur linden as dominants, with average tree age 200 years. It reports temperate continental monsoon climate, 3.6 C mean annual air temperature and 740 mm annual rain. This satisfies the broadleaf/coniferous vegetation distinction absent from merely mixed-deciduous or mixed-coniferous labels. Regional temperate mixed-biome classification remains ecological; canopy light attenuation and sample-patch climax state are not measured. Soil layers are compartments and are not assigned unsupported mineral-horizon identities.

### Experimental nitrogen contrast and a measured enzyme ratio

graph: supported. Targets: ENVO:01000212.

Three cited edges connect biome to soil layers, soil to N50-versus-CK under ambient throughfall, and that complete treatment to the lower potential BG/ACP ratio. Distinct Figure 2 letters corroborate the reported P&lt;0.05 in each depth. The endpoint is an ENVIRONMENTAL_PARAMETER assay ratio, not absolute enzyme expression, a specific protein or in-situ nutrient acquisition. No mediator chain is added.

### Replication, assay detail and inferential limits

evidence: concern. Targets: ENVO:01000212.

Methods initially specify three blocks/replicates, 12 subplots and 36 depth composites; captions say n=3. A later sentence says four replications while naming four treatments, so that inconsistency is retained. Fifteen pooled cores and analytical triplicates do not increase field replication. Mixed models include block and treatment/depth interactions, with Tukey comparisons, but a complete covariance specification is absent. Exact assay mass, buffer, pH, temperature and duration are unspecified. Ratios, RDA and correlations do not prove P limitation or physiological adaptation.

### Native hierarchy and source association units

consistency: supported. Targets: ENVO:01000212.

Preserve EXACT/SEEDED, climax definition, mixed-forest-biome/temperate-mixed-forest/temperate-biome parents, two source-tagged related synonyms and 25 ranked associations. The 232 TAXON units and 232 direct assertions remain different units despite numerical equality. Every ranked association has environmental-sample evidence, score 4 and candidate pool 232; none is a causal mediator.

### Bounded enrichment and pending acceptance

completeness: concern. Targets: ENVO:01000212.

One site, one August 2019 sampling and one treatment-specific potential ratio do not cover all temperate mixed-forest microbiology. No universal biome response, isolated salt component, acidification mechanism, nutrient-limitation chain or carbon-stock consequence is established. Original supplement, raw-data reanalysis, current taxonomy, PREGO sample-site audit, maintained application and applied follow-up remain incomplete.

## Findings

### F1: Supported nitrogen-associated enzyme-ratio response is absent from the temperate mixed forest graph

minor / open / confirmed; issue key: envo-01000212-supported-nitrogen-enzyme-ratio-missing.

The maintained owner is graphless. A private four-node, three-edge candidate preserves the complete N50-versus-CK comparison and measured BG/ACP ratio at each sampled depth. The enrichment remains open until native application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped temperate mixed-forest nitrogen and enzyme-ratio graph after preceding curation is accepted and this proposal is saved.

- Recheck actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass validation, reproduction, rendering and full QC.
- Preserve native metadata, ambient-throughfall N50-versus-CK contrast, depth-specific ratio and source limitations.
- Save an assessed applied follow-up; do not mark the finding resolved from a private projection or graph presence alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_mixed_forest_biome.yaml; Entire generated record | supports | EXACT/SEEDED temperate mixed forest biome, climax definition, three parents, two PREGO synonyms, 232 TAXON units and 25 ranked environmental-sample associations; no graph. |
| E2 | .temp/soil-causal-20261210/temperate-mixed-current-native-context.json; PATHS 805; PREGO 136 and taxa 8274-8298; ontology 7703/7717/9289/9324; subclass 5901-5903 | supports | Native rows reproduce the owner and parent definitions. PREGO separately records 232 direct assertions. Hidden- and ignored-inclusive review search found no matching identifier, label or slug. Current external taxonomy was not comprehensively audited. |
| E3 | https://doi.org/10.3390/f16010004; Xiao et al. 2025, original pp. 3-8: Methods 2.1-2.6, Results 3.1-3.3 and visually read Figure 2 | supports | A three-block split-plot trial reports lower N50-versus-CK potential BG/ACP ratio separately at 0-5, 5-10 and 10-20 cm. The original figure gives distinct comparison letters. The measured ratio is not a direct P-limitation experiment. |
| E4 | .temp/soil-causal-20261210/temperate-mixed-xiao-source-reading.json; Owner-specific original-source assessment and acquisition provenance | supports | Records the versioned publisher PDF, visual design/figure checks, three-versus-four replication wording, potential assay limitations and treatment-specific scope. Failed unversioned responses are not treated as originals. |
| E5 | .temp/soil-causal-20261210/temperate-mixed-xiao-projection-proof.json; Focused native validation and all-concept comparison | supports | Only causal_graphs changes; 3217 other complete concepts remain equal. Overlay and strict current/projected checks pass. No maintained event or session history has been written. |
| E6 | .temp/soil-causal-20261210/xiao2025-post-ingest-verification.json; Actual registration terminal and byte-identical durable object | supports | Canonical publisher metadata is imported durably. The actual command ended2 and the verified local receipt is pending publication-failed; no shared availability is claimed. |

## Limits And Additional Notes

- This graph uses the same Changbai experiment as the broader mixed-forest proposal. It supplies owner-specific coverage, not independent replication.
- Same-agent owner-specific assessment, not independent scientific review or an exhaustive forest survey.
- Regional biome assignment is ecological. Both broadleaf and coniferous dominants and temperate climate are explicitly reported; canopy light attenuation and sample-patch climax state are not measured.
- Read original main Methods/Results and publisher Discussion/conclusion; visually read original pages 3, 7 and 8. Text extraction duplicates some figure-page content, so visual comparisons control. No original supplement or raw-data reanalysis.
- One forest and one August2019 sampling after a reported ten-year trial. Three blocks/n=3 and 12 subplots are corroborated, but the source also says four replications while listing four treatments. Do not invent 16 plots or treat pooled cores as independent replicates.
- The application sentence names 2009 without a complete annual log. Keep the authors reported ten-year regimen and annual rate without inventing execution records. Retain the full ammonium-nitrate comparison, not a unique ammonium, nitrate, acidification or plant-uptake mechanism.
- Potential enzyme assays use supplied nitrophenyl substrates and 405 nm detection. Exact soil mass, buffer, pH, temperature and duration are unspecified. The ratio does not determine absolute enzyme activity, expression, in-situ nutrient acquisition or an accession-specific protein.
- No pooled-depth percentage or PREC/combined-treatment effect is inferred. An unrelated PREC deepest-layer comparison does not fully agree with prose. The selected N50-versus-CK comparisons agree between Results and figure letters.
- RDA, correlations and resource-ratio proxies do not establish mediation or P limitation. The authors themselves call for P-addition experiments to test limitation. No downstream C-stock or decomposition effect is added.
- Native identity and hierarchy use the committed ontology slice. Current external taxonomy and original PREGO sample sites remain incompletely audited.
- The original PDF is CC BY 4.0. Earlier attempts ended 1; the exact versioned source URL violates the library metadata query restriction. Canonical publisher metadata now preserves a byte-identical durable import, verified against the original and pending receipt. Actual registration ended 2: publication failed and remains pending. Exact retrieval provenance is retained; no shared availability or retry is claimed.
- Private proposal only. Canonical persistence, maintained event/history and graph, generated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Temperate mixed forest biome: nitrogen addition and a potential enzyme activity
  ratio'
started_at: '2026-12-13T04:08:56.057989Z'
finished_at: '2026-12-13T04:12:52.050048Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the complete owner, exact
    native inputs, original PDF Methods and Results, visual Figure 2 comparisons,
    full candidate and native projection. No independent scientific review.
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
  - path: data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
    sha256: 4567b6cdcaf04307c373412ab423b79ea73ea68d756d3c8771702e0973ef7ba5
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
- target_id: ENVO:01000212
  path: data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
  label: temperate mixed forest biome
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
    path: curation/causal_graphs/temperate_mixed_forest_biome.yaml
    role: Proposed native causal overlay
summary: The native temperate mixed-forest identity, climax definition, three parents
  and PREGO metadata reproduce the committed inputs. A four-node proposal represents
  the Changbai N50-versus-CK field comparison and lower potential beta-glucosidase/acid-phosphatase
  activity ratio in each of three sampled layers. Broadleaf/coniferous vegetation
  and temperate continental monsoon climate are explicitly reported. The assay ratio,
  three-block design, conflicting replication wording and incomplete assay protocol
  remain explicit. Maintained application and acceptance remain pending.
scope:
  description: Whole temperate mixed forest biome owner, selected native inputs, original
    Changbai field comparison and separate graph projection.
  selection: Graphless temperate broadleaf-coniferous forest biome with a directly
    measured soil assay response to experimental nitrogen addition.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000212
  exclusions:
  - target: Other owners, exhaustive taxonomy and all forest mechanisms
    reason: One local treatment/assay example does not establish universal forest
      responses or molecular mediation.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/temperate-mixed-xiao-candidate/temperate_mixed_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000212
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-mixed-xiao-overlay-validation.log
    SHA256 d442353ca96c7e3c2d065b43655ed946d838eaafe53c5204f8f8a3bfe9d12917.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000212
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-mixed-xiao-current-validation.log
    SHA256 2d9896dce7e0608bc5e0fa4a0d824e8ea4a12725c3ec24c29925f427f7390fac.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/temperate-mixed-xiao-projection/temperate_mixed_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000212
  summary: Actual exit 0; log .temp/soil-causal-20261210/temperate-mixed-xiao-projection-validation.log
    SHA256 7df34359737c7144a4dfa1f53665b5e12d46b9512fbcad8dff03c37f2d947c0d.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000212
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    requires reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED temperate mixed forest biome, climax definition, three parents,
    two PREGO synonyms, 232 TAXON units and 25 ranked environmental-sample associations;
    no graph.
  accessed_at: '2026-12-13T04:12:52.050048Z'
  support: supports
  snapshot_sha256: 4567b6cdcaf04307c373412ab423b79ea73ea68d756d3c8771702e0973ef7ba5
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/temperate-mixed-current-native-context.json
  locator: PATHS 805; PREGO 136 and taxa 8274-8298; ontology 7703/7717/9289/9324;
    subclass 5901-5903
  summary: Native rows reproduce the owner and parent definitions. PREGO separately
    records 232 direct assertions. Hidden- and ignored-inclusive review search found
    no matching identifier, label or slug. Current external taxonomy was not comprehensively
    audited.
  accessed_at: '2026-12-13T04:12:52.050048Z'
  support: supports
  snapshot_sha256: 03a3bccce43cc76224488401ab445b0856879c1b9e2b751fce44b0e45e98f7c0
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/f16010004
  locator: 'Xiao et al. 2025, original pp. 3-8: Methods 2.1-2.6, Results 3.1-3.3 and
    visually read Figure 2'
  summary: A three-block split-plot trial reports lower N50-versus-CK potential BG/ACP
    ratio separately at 0-5, 5-10 and 10-20 cm. The original figure gives distinct
    comparison letters. The measured ratio is not a direct P-limitation experiment.
  accessed_at: '2026-12-13T04:12:52.050048Z'
  support: supports
  snapshot_sha256: 73e7fead055fc53dcd4ad2e6d7dff2a92fb8894acb723541db734a9d907486ce
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/temperate-mixed-xiao-source-reading.json
  locator: Owner-specific original-source assessment and acquisition provenance
  summary: Records the versioned publisher PDF, visual design/figure checks, three-versus-four
    replication wording, potential assay limitations and treatment-specific scope.
    Failed unversioned responses are not treated as originals.
  accessed_at: '2026-12-13T04:12:52.050048Z'
  support: supports
  snapshot_sha256: 2df5cf533cf13c8ab20ea61a9e19df37d2c16262918e660fdd6119d64d59a964
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/temperate-mixed-xiao-projection-proof.json
  locator: Focused native validation and all-concept comparison
  summary: Only causal_graphs changes; 3217 other complete concepts remain equal.
    Overlay and strict current/projected checks pass. No maintained event or session
    history has been written.
  accessed_at: '2026-12-13T04:12:52.050048Z'
  support: supports
  snapshot_sha256: 22e332aa035660c9450ddfb48f0d9e054143bf6125c6218ba9f30262b1302be9
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/xiao2025-post-ingest-verification.json
  locator: Actual registration terminal and byte-identical durable object
  summary: Canonical publisher metadata is imported durably. The actual command ended2
    and the verified local receipt is pending publication-failed; no shared availability
    is claimed.
  accessed_at: '2026-12-13T04:12:52.050048Z'
  support: supports
  snapshot_sha256: 644978f317434272f8bd48e8ebecc7abe39324c494b77ba692e4be5e2ee2d39b
assessments:
- assessment_id: A1
  area: identity
  topic: Temperate climate, mixed vegetation and sampled soil
  outcome: supported
  target_ids:
  - ENVO:01000212
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The original names Korean pine, Mongolian oak and Amur linden as dominants,
    with average tree age 200 years. It reports temperate continental monsoon climate,
    3.6 C mean annual air temperature and 740 mm annual rain. This satisfies the broadleaf/coniferous
    vegetation distinction absent from merely mixed-deciduous or mixed-coniferous
    labels. Regional temperate mixed-biome classification remains ecological; canopy
    light attenuation and sample-patch climax state are not measured. Soil layers
    are compartments and are not assigned unsupported mineral-horizon identities.
- assessment_id: A2
  area: graph
  topic: Experimental nitrogen contrast and a measured enzyme ratio
  outcome: supported
  target_ids:
  - ENVO:01000212
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Three cited edges connect biome to soil layers, soil to N50-versus-CK under
    ambient throughfall, and that complete treatment to the lower potential BG/ACP
    ratio. Distinct Figure 2 letters corroborate the reported P<0.05 in each depth.
    The endpoint is an ENVIRONMENTAL_PARAMETER assay ratio, not absolute enzyme expression,
    a specific protein or in-situ nutrient acquisition. No mediator chain is added.
- assessment_id: A3
  area: evidence
  topic: Replication, assay detail and inferential limits
  outcome: concern
  target_ids:
  - ENVO:01000212
  evidence_ids:
  - E3
  - E4
  summary: Methods initially specify three blocks/replicates, 12 subplots and 36 depth
    composites; captions say n=3. A later sentence says four replications while naming
    four treatments, so that inconsistency is retained. Fifteen pooled cores and analytical
    triplicates do not increase field replication. Mixed models include block and
    treatment/depth interactions, with Tukey comparisons, but a complete covariance
    specification is absent. Exact assay mass, buffer, pH, temperature and duration
    are unspecified. Ratios, RDA and correlations do not prove P limitation or physiological
    adaptation.
- assessment_id: A4
  area: consistency
  topic: Native hierarchy and source association units
  outcome: supported
  target_ids:
  - ENVO:01000212
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve EXACT/SEEDED, climax definition, mixed-forest-biome/temperate-mixed-forest/temperate-biome
    parents, two source-tagged related synonyms and 25 ranked associations. The 232
    TAXON units and 232 direct assertions remain different units despite numerical
    equality. Every ranked association has environmental-sample evidence, score 4
    and candidate pool 232; none is a causal mediator.
- assessment_id: A5
  area: completeness
  topic: Bounded enrichment and pending acceptance
  outcome: concern
  target_ids:
  - ENVO:01000212
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: One site, one August 2019 sampling and one treatment-specific potential
    ratio do not cover all temperate mixed-forest microbiology. No universal biome
    response, isolated salt component, acidification mechanism, nutrient-limitation
    chain or carbon-stock consequence is established. Original supplement, raw-data
    reanalysis, current taxonomy, PREGO sample-site audit, maintained application
    and applied follow-up remain incomplete.
findings:
- finding_id: F1
  issue_key: envo-01000212-supported-nitrogen-enzyme-ratio-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported nitrogen-associated enzyme-ratio response is absent from the temperate
    mixed forest graph
  description: The maintained owner is graphless. A private four-node, three-edge
    candidate preserves the complete N50-versus-CK comparison and measured BG/ACP
    ratio at each sampled depth. The enrichment remains open until native application
    and acceptance.
  target_ids:
  - ENVO:01000212
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_mixed_forest_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded causal enrichment; the evidence does not justify
    speculative molecular or nutrient-limitation mediators or unrelated taxonomy repairs.
actions:
- action_id: R1
  description: Apply the scoped temperate mixed-forest nitrogen and enzyme-ratio graph
    after preceding curation is accepted and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000212
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_mixed_forest_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass validation, reproduction,
    rendering and full QC.
  - Preserve native metadata, ambient-throughfall N50-versus-CK contrast, depth-specific
    ratio and source limitations.
  - Save an assessed applied follow-up; do not mark the finding resolved from a private
    projection or graph presence alone.
limitations:
- This graph uses the same Changbai experiment as the broader mixed-forest proposal.
  It supplies owner-specific coverage, not independent replication.
- Same-agent owner-specific assessment, not independent scientific review or an exhaustive
  forest survey.
- Regional biome assignment is ecological. Both broadleaf and coniferous dominants
  and temperate climate are explicitly reported; canopy light attenuation and sample-patch
  climax state are not measured.
- Read original main Methods/Results and publisher Discussion/conclusion; visually
  read original pages 3, 7 and 8. Text extraction duplicates some figure-page content,
  so visual comparisons control. No original supplement or raw-data reanalysis.
- One forest and one August2019 sampling after a reported ten-year trial. Three blocks/n=3
  and 12 subplots are corroborated, but the source also says four replications while
  listing four treatments. Do not invent 16 plots or treat pooled cores as independent
  replicates.
- The application sentence names 2009 without a complete annual log. Keep the authors
  reported ten-year regimen and annual rate without inventing execution records. Retain
  the full ammonium-nitrate comparison, not a unique ammonium, nitrate, acidification
  or plant-uptake mechanism.
- Potential enzyme assays use supplied nitrophenyl substrates and 405 nm detection.
  Exact soil mass, buffer, pH, temperature and duration are unspecified. The ratio
  does not determine absolute enzyme activity, expression, in-situ nutrient acquisition
  or an accession-specific protein.
- No pooled-depth percentage or PREC/combined-treatment effect is inferred. An unrelated
  PREC deepest-layer comparison does not fully agree with prose. The selected N50-versus-CK
  comparisons agree between Results and figure letters.
- RDA, correlations and resource-ratio proxies do not establish mediation or P limitation.
  The authors themselves call for P-addition experiments to test limitation. No downstream
  C-stock or decomposition effect is added.
- Native identity and hierarchy use the committed ontology slice. Current external
  taxonomy and original PREGO sample sites remain incompletely audited.
- 'The original PDF is CC BY 4.0. Earlier attempts ended 1; the exact versioned source
  URL violates the library metadata query restriction. Canonical publisher metadata
  now preserves a byte-identical durable import, verified against the original and
  pending receipt. Actual registration ended 2: publication failed and remains pending.
  Exact retrieval provenance is retained; no shared availability or retry is claimed.'
- Private proposal only. Canonical persistence, maintained event/history and graph,
  generated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.3390/f16010004
```
