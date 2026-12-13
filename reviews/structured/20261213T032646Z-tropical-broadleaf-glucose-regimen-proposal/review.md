# Tropical broadleaf forest biome: glucose delivery and estimated soil-carbon respiration

- Review: 20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T03:13:26.594661Z
- Finished UTC: 2026-12-13T03:26:46.137484Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native tropical broadleaf biome identity, climax definition, three parents and PREGO metadata reproduce the committed inputs. A four-node proposal places the studied Xishuangbanna mineral soil in a regional biome setting and records higher estimated cumulative priming under one initial glucose pulse than monthly or weekly delivery of the same total glucose carbon. The graph preserves the complete delivery regimen, isotope-model endpoint and regional applicability limits. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole tropical broadleaf forest biome owner, selected PREGO and ontology inputs, primary glucose-incubation comparison, regional vegetation context and separate native graph projection.

Selection: A graphless biome with an experimentally studied tropical soil example and independently described regional climax vegetation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000200 | data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml | generated | tropical broadleaf forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000200 | Actual exit 0; log .temp/soil-causal-20261210/tropical-broadleaf-qiao-overlay-validation.log SHA256 c614821c271c23ab6f213a2df1d7b42b9509e71502b41aa00c9ca4baeb5e13d8. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000200 | Actual exit 0; log .temp/soil-causal-20261210/tropical-broadleaf-qiao-current-validation.log SHA256 38271316457daa087c75e1924a46b0a7284dacc0cdcf6f6e19ced0a9f48834db. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000200 | Actual exit 0; log .temp/soil-causal-20261210/tropical-broadleaf-qiao-projection-validation.log SHA256 50bb38435fe4517b70dc4efb2b4550968733409957ca2e2b54eb3f4330397c13. |
| Maintained full acceptance | unavailable | True | ENVO:01000200 | The live frozen-base QC excludes this private proposal. Maintained application needs reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Regional biome and sampled soil compartment

identity: supported. Targets: ENVO:01000200.

The named tropical rainforest station, broadleaved assemblage and regional climax-vegetation context support an ecological inference to this biome. Authors do not assign an ENVO ID. No identical study plots or per-patch climax measurement is asserted. Sampled mineral soil is a compartment, not the biome identity.

### Entire glucose regimen and estimated respiratory outcome

graph: supported. Targets: ENVO:01000200.

Three cited edges link the biome to the studied soil example, that soil to the complete glucose-regimen comparison, and the single initial pulse versus monthly or weekly delivery to greater estimated cumulative priming. The measurement is an ENVIRONMENTAL_PARAMETER; no taxon, gene or enzyme mediator is invented.

### Dose, timing, replication and isotope-model limits

evidence: concern. Targets: ENVO:01000200.

The same 2% initial-SOC carbon total is delivered once, in six monthly portions or in 24 weekly pulses. Pulse size, timing and residence time co-vary. Four bottles per treatment are not four independent field sites; randomized allocation is not established. The endpoint subtracts estimated glucose-derived and water-control CO2 from total treatment CO2. Repeated treatments fluctuate around zero, so a generic glucose-induced positive priming claim is unsupported.

### Native definition, hierarchy and association provenance

consistency: supported. Targets: ENVO:01000200.

Retain the climax qualifier, broadleaf-biome/tropical-broadleaf-forest/tropical-biome parents, synonyms and SEEDED status. The attestation has 2101 TAXON units; 2101 direct assertions is a distinct count. All 25 ranked associations derive from environmental samples, with scores 1.96116-1.75104 and candidate pool 2101. Their presence does not identify causal participants.

### Bounded enrichment and outstanding acceptance

completeness: concern. Targets: ENVO:01000200.

One controlled incubation supplies a scoped response, not comprehensive tropical-biome mechanisms. Full taxonomy and original PREGO sample-site support remain unaudited. Maintained graph/event/history application, native review persistence, full QC and an applied follow-up remain required.

## Findings

### F1: The supported glucose-regimen response is absent from the tropical broadleaf biome graph

minor / open / confirmed; issue key: envo-01000200-supported-glucose-regimen-response-missing.

The maintained owner is graphless. A four-node, three-edge private proposal preserves the controlled delivery comparison and its estimated respiratory outcome, with a separate soil compartment and explicit regional scope. The enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped tropical soil glucose-regimen graph after preceding curation is accepted and this proposal is saved.

- Recheck the actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve identity, definition, hierarchy, synonyms, status, source units and associations; retain complete regimen, model endpoint and regional applicability limits.
- Save a scientifically assessed applied follow-up without claiming universal or comprehensive biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml; Entire generated record | supports | EXACT/SEEDED tropical broadleaf forest biome, native climax-succession definition, three parents, two related synonyms, 2101 TAXON units and 25 ranked environmental-sample associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/tropical-broadleaf-current-native-context.json; PATHS798; PREGO33 and taxa8126-8150; ontology7702/7705/9285/9323; owner subclass5877-5879 and incoming5932/5934 | supports | The selected native rows reproduce identity, definition, hierarchy and associations. All listed labels are present but not externally taxonomy-verified. A hidden- and ignored-inclusive structured-review search found no identifier, label or slug match for this owner. |
| E3 | https://doi.org/10.1111/gcb.12458; Qiao et al. 2014, institute-hosted advance PDF: Methods pp.3-4, isotope calculations p.4, Results p.5, original Figure1 p.6 and caption/results p.7 | supports | In the tropical arm, equal total glucose carbon delivered once gives greater positive cumulative native-carbon priming than monthly or weekly portions. The result is isotope-modelled treated native-carbon respiration above the water control, in 170-day laboratory incubations. |
| E4 | https://doi.org/10.3390/f10030242; Mani and Cao 2019, abstract, study-area Methods pp.2-3, visually inspected original p.3 and CC BY license p.12 | supports | Regional lowland tropical seasonal primary rainforest is described as climax vegetation. Meteorological data come from the same named station. This contextual statement supports a regional ecological inference, without establishing shared plots or the climax state of each Qiao soil patch. |
| E5 | .temp/soil-causal-20261210/tropical-broadleaf-qiao-source-reading.json; Source identity, original figures, controlled comparison and applicability assessment | supports | Documents treatment doses and timing, four bottle replicates, isotope partitioning, compound-regimen limits, regional versus plot identity, source versions and actual literature access outcomes. |
| E6 | .temp/soil-causal-20261210/tropical-broadleaf-qiao-projection-proof.json; Three focused native checks and all-concept comparison | supports | Only causal_graphs changes for this owner; 3217 other complete native concepts remain equal. Overlay and strict current/projected validation pass. No maintained graph event or session history exists for the proposal. |

## Limits And Additional Notes

- Same-agent review of one selected experiment plus regional context; no independent scientific review or exhaustive biome-mechanism survey.
- Regional climax vegetation and the tropical broadleaved station setting support an ecological inference. No plot identity is established across Qiao and Mani/Cao, and no measured climax state is assigned to each Qiao sample patch.
- Original Qiao Methods, calculations and selected Results were read, with Figure 1 and caption visually inspected. Discussion, supplementary tables and raw data were not audited; exact curve values and independent statistical reanalysis are not supplied.
- The full delivery regimen changes pulse size, timing and residence time together. Four bottles per treatment do not establish independent field replication or randomized allocation. The subtropical arm is not a tropical replicate.
- Cumulative priming is an isotope-modelled respiratory estimate relative to water controls. No frequency-only effect, root-exudation experiment, causal climate contrast, biochemical mediator, field carbon flux, stable mineral-associated carbon or long-term sequestration is inferred.
- Mani/Cao was used for regional context only. Its observational nutrient relationships are not causal interventions. The mirror PDF text contains overlapping hidden figure content; the relevant study-area paragraph was verified on the rendered page.
- No full external taxonomy or original PREGO source-site audit was performed. Identity and hierarchy were checked against the committed ontology slice, not a new release.
- Qiao is a validated institute-hosted advance PDF with a 2013 copyright and 2014 bibliographic year. Its durable local import remains publication-pending; no retry occurred. Mani/Cao is a validated 12-page CC BY 4.0 paper acquired from its public Semantic Scholar mirror after a failed publisher PDF request. At the source-reading capture, its registration was still running and no shared copy was verified. Preserve any later terminal receipt separately; acquisition and license alone do not prove publication.
- Private proposal only. Native review persistence, maintained graph/event/history, regenerated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tropical broadleaf forest biome: glucose delivery and estimated soil-carbon
  respiration'
started_at: '2026-12-13T03:13:26.594661Z'
finished_at: '2026-12-13T03:26:46.137484Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the complete owner, selected
    native inputs, original experimental methods and figures, regional context, complete
    candidate and native projection. No independent scientific review.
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
  - path: data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml
    sha256: 3d71526e03a8f3c32c541f269f8480600990ac8537c9e67070befdef433267a9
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
- target_id: ENVO:01000200
  path: data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml
  label: tropical broadleaf forest biome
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
    path: curation/causal_graphs/tropical_broadleaf_forest_biome.yaml
    role: Proposed native causal overlay
summary: The native tropical broadleaf biome identity, climax definition, three parents
  and PREGO metadata reproduce the committed inputs. A four-node proposal places the
  studied Xishuangbanna mineral soil in a regional biome setting and records higher
  estimated cumulative priming under one initial glucose pulse than monthly or weekly
  delivery of the same total glucose carbon. The graph preserves the complete delivery
  regimen, isotope-model endpoint and regional applicability limits. Maintained application
  and acceptance remain pending.
scope:
  description: Whole tropical broadleaf forest biome owner, selected PREGO and ontology
    inputs, primary glucose-incubation comparison, regional vegetation context and
    separate native graph projection.
  selection: A graphless biome with an experimentally studied tropical soil example
    and independently described regional climax vegetation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000200
  exclusions:
  - target: Other habitat records, exhaustive taxonomy and all tropical carbon mechanisms
    reason: One local soil intervention supports a bounded comparison. The separate
      subtropical arm and observational nutrient study are not additional causal tests
      for this owner.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/tropical-broadleaf-qiao-candidate/tropical_broadleaf_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000200
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-broadleaf-qiao-overlay-validation.log
    SHA256 c614821c271c23ab6f213a2df1d7b42b9509e71502b41aa00c9ca4baeb5e13d8.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000200
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-broadleaf-qiao-current-validation.log
    SHA256 38271316457daa087c75e1924a46b0a7284dacc0cdcf6f6e19ced0a9f48834db.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/tropical-broadleaf-qiao-projection/tropical_broadleaf_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000200
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-broadleaf-qiao-projection-validation.log
    SHA256 50bb38435fe4517b70dc4efb2b4550968733409957ca2e2b54eb3f4330397c13.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000200
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    needs reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED tropical broadleaf forest biome, native climax-succession
    definition, three parents, two related synonyms, 2101 TAXON units and 25 ranked
    environmental-sample associations; no causal graph.
  accessed_at: '2026-12-13T03:26:46.137484Z'
  support: supports
  snapshot_sha256: 3d71526e03a8f3c32c541f269f8480600990ac8537c9e67070befdef433267a9
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-broadleaf-current-native-context.json
  locator: PATHS798; PREGO33 and taxa8126-8150; ontology7702/7705/9285/9323; owner
    subclass5877-5879 and incoming5932/5934
  summary: The selected native rows reproduce identity, definition, hierarchy and
    associations. All listed labels are present but not externally taxonomy-verified.
    A hidden- and ignored-inclusive structured-review search found no identifier,
    label or slug match for this owner.
  accessed_at: '2026-12-13T03:26:46.137484Z'
  support: supports
  snapshot_sha256: c368b87a45a086170250ff4f2f74c8755f167d851ff15da403e6470fea7a66d5
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12458
  locator: 'Qiao et al. 2014, institute-hosted advance PDF: Methods pp.3-4, isotope
    calculations p.4, Results p.5, original Figure1 p.6 and caption/results p.7'
  summary: In the tropical arm, equal total glucose carbon delivered once gives greater
    positive cumulative native-carbon priming than monthly or weekly portions. The
    result is isotope-modelled treated native-carbon respiration above the water control,
    in 170-day laboratory incubations.
  accessed_at: '2026-12-13T03:26:46.137484Z'
  support: supports
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/f10030242
  locator: Mani and Cao 2019, abstract, study-area Methods pp.2-3, visually inspected
    original p.3 and CC BY license p.12
  summary: Regional lowland tropical seasonal primary rainforest is described as climax
    vegetation. Meteorological data come from the same named station. This contextual
    statement supports a regional ecological inference, without establishing shared
    plots or the climax state of each Qiao soil patch.
  accessed_at: '2026-12-13T03:26:46.137484Z'
  support: supports
  snapshot_sha256: 5c6d567c35d747bce802284e7c698d8fb91ed6f3332ec2fb822503dc76490e0a
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-broadleaf-qiao-source-reading.json
  locator: Source identity, original figures, controlled comparison and applicability
    assessment
  summary: Documents treatment doses and timing, four bottle replicates, isotope partitioning,
    compound-regimen limits, regional versus plot identity, source versions and actual
    literature access outcomes.
  accessed_at: '2026-12-13T03:26:46.137484Z'
  support: supports
  snapshot_sha256: 228020bde3c2e745d0b1ccc5456f1f4a91af6ae932de855482af41663528dffe
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-broadleaf-qiao-projection-proof.json
  locator: Three focused native checks and all-concept comparison
  summary: Only causal_graphs changes for this owner; 3217 other complete native concepts
    remain equal. Overlay and strict current/projected validation pass. No maintained
    graph event or session history exists for the proposal.
  accessed_at: '2026-12-13T03:26:46.137484Z'
  support: supports
  snapshot_sha256: 99b0f1cdcedafed54939931ff983b16b798dfb993339cb5a3fb197c2a2b91d3d
assessments:
- assessment_id: A1
  area: identity
  topic: Regional biome and sampled soil compartment
  outcome: supported
  target_ids:
  - ENVO:01000200
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The named tropical rainforest station, broadleaved assemblage and regional
    climax-vegetation context support an ecological inference to this biome. Authors
    do not assign an ENVO ID. No identical study plots or per-patch climax measurement
    is asserted. Sampled mineral soil is a compartment, not the biome identity.
- assessment_id: A2
  area: graph
  topic: Entire glucose regimen and estimated respiratory outcome
  outcome: supported
  target_ids:
  - ENVO:01000200
  evidence_ids:
  - E3
  - E5
  - E6
  summary: Three cited edges link the biome to the studied soil example, that soil
    to the complete glucose-regimen comparison, and the single initial pulse versus
    monthly or weekly delivery to greater estimated cumulative priming. The measurement
    is an ENVIRONMENTAL_PARAMETER; no taxon, gene or enzyme mediator is invented.
- assessment_id: A3
  area: evidence
  topic: Dose, timing, replication and isotope-model limits
  outcome: concern
  target_ids:
  - ENVO:01000200
  evidence_ids:
  - E3
  - E5
  summary: The same 2% initial-SOC carbon total is delivered once, in six monthly
    portions or in 24 weekly pulses. Pulse size, timing and residence time co-vary.
    Four bottles per treatment are not four independent field sites; randomized allocation
    is not established. The endpoint subtracts estimated glucose-derived and water-control
    CO2 from total treatment CO2. Repeated treatments fluctuate around zero, so a
    generic glucose-induced positive priming claim is unsupported.
- assessment_id: A4
  area: consistency
  topic: Native definition, hierarchy and association provenance
  outcome: supported
  target_ids:
  - ENVO:01000200
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Retain the climax qualifier, broadleaf-biome/tropical-broadleaf-forest/tropical-biome
    parents, synonyms and SEEDED status. The attestation has 2101 TAXON units; 2101
    direct assertions is a distinct count. All 25 ranked associations derive from
    environmental samples, with scores 1.96116-1.75104 and candidate pool 2101. Their
    presence does not identify causal participants.
- assessment_id: A5
  area: completeness
  topic: Bounded enrichment and outstanding acceptance
  outcome: concern
  target_ids:
  - ENVO:01000200
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  summary: One controlled incubation supplies a scoped response, not comprehensive
    tropical-biome mechanisms. Full taxonomy and original PREGO sample-site support
    remain unaudited. Maintained graph/event/history application, native review persistence,
    full QC and an applied follow-up remain required.
findings:
- finding_id: F1
  issue_key: envo-01000200-supported-glucose-regimen-response-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The supported glucose-regimen response is absent from the tropical broadleaf
    biome graph
  description: The maintained owner is graphless. A four-node, three-edge private
    proposal preserves the controlled delivery comparison and its estimated respiratory
    outcome, with a separate soil compartment and explicit regional scope. The enrichment
    remains open until maintained application and acceptance.
  target_ids:
  - ENVO:01000200
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_broadleaf_forest_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Native association rows do not
    justify unsupported taxonomic repairs or an inferred biochemical pathway.
actions:
- action_id: R1
  description: Apply the scoped tropical soil glucose-regimen graph after preceding
    curation is accepted and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000200
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_broadleaf_forest_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve identity, definition, hierarchy, synonyms, status, source units and associations;
    retain complete regimen, model endpoint and regional applicability limits.
  - Save a scientifically assessed applied follow-up without claiming universal or
    comprehensive biome coverage.
limitations:
- Same-agent review of one selected experiment plus regional context; no independent
  scientific review or exhaustive biome-mechanism survey.
- Regional climax vegetation and the tropical broadleaved station setting support
  an ecological inference. No plot identity is established across Qiao and Mani/Cao,
  and no measured climax state is assigned to each Qiao sample patch.
- Original Qiao Methods, calculations and selected Results were read, with Figure
  1 and caption visually inspected. Discussion, supplementary tables and raw data
  were not audited; exact curve values and independent statistical reanalysis are
  not supplied.
- The full delivery regimen changes pulse size, timing and residence time together.
  Four bottles per treatment do not establish independent field replication or randomized
  allocation. The subtropical arm is not a tropical replicate.
- Cumulative priming is an isotope-modelled respiratory estimate relative to water
  controls. No frequency-only effect, root-exudation experiment, causal climate contrast,
  biochemical mediator, field carbon flux, stable mineral-associated carbon or long-term
  sequestration is inferred.
- Mani/Cao was used for regional context only. Its observational nutrient relationships
  are not causal interventions. The mirror PDF text contains overlapping hidden figure
  content; the relevant study-area paragraph was verified on the rendered page.
- No full external taxonomy or original PREGO source-site audit was performed. Identity
  and hierarchy were checked against the committed ontology slice, not a new release.
- Qiao is a validated institute-hosted advance PDF with a 2013 copyright and 2014
  bibliographic year. Its durable local import remains publication-pending; no retry
  occurred. Mani/Cao is a validated 12-page CC BY 4.0 paper acquired from its public
  Semantic Scholar mirror after a failed publisher PDF request. At the source-reading
  capture, its registration was still running and no shared copy was verified. Preserve
  any later terminal receipt separately; acquisition and license alone do not prove
  publication.
- Private proposal only. Native review persistence, maintained graph/event/history,
  regenerated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.1111/gcb.12458
- https://doi.org/10.3390/f10030242
```
