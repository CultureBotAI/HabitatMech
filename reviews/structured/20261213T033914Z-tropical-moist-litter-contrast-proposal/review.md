# Tropical moist forest biome: litter addition versus removal and measured carbon responses

- Review: 20261213T033914Z-tropical-moist-litter-contrast-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T03:24:42.489184Z
- Finished UTC: 2026-12-13T03:39:14.985789Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native tropical moist forest identity, climax definition, two parents, synonyms and PREGO metadata reproduce the committed inputs. A five-node proposal records higher surface-soil carbon concentration and cumulative soil-surface CO2 release in litter-addition plots than litter-removal plots at an Osa Peninsula primary rainforest. The exact 2x-versus-0x comparison, measured endpoints and local scope are retained. Neither litter treatment differs significantly from ambient controls for cumulative CO2 release. Maintained application and acceptance remain pending.

## Scope And Provenance

Whole tropical moist broadleaf forest owner, selected native inputs, primary litter-manipulation experiment and separate graph projection.

Selection: A graphless rainforest biome with a primary field experiment meeting the native rainfall threshold and supporting a bounded local carbon response.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000228 | data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml | generated | tropical moist broadleaf forest biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000228 | Actual exit 0; log .temp/soil-causal-20261210/tropical-moist-leff-overlay-validation.log SHA256 a230bcf87602cedd8c5fc8a41bf483bc8501518cde5ae041f912b8fdf6358fc1. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000228 | Actual exit 0; log .temp/soil-causal-20261210/tropical-moist-leff-current-validation.log SHA256 53bf57db0cdb49fbd905e29ef1b783b5f897fb59ea87b8123898925364d20ebf. |
| Native overlay or strict record check 3 | passed | True | ENVO:01000228 | Actual exit 0; log .temp/soil-causal-20261210/tropical-moist-leff-projection-validation.log SHA256 66b9677d29bed8e97e22fe95da578b81904084d90f205548f0bcde52bffc82ac. |
| Maintained full acceptance | unavailable | True | ENVO:01000228 | The live frozen-base QC excludes this private proposal. Maintained application needs reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Primary wet rainforest and sampled soil compartment

identity: supported. Targets: ENVO:01000228.

The source names a primary lowland tropical rainforest, and 4430 mm annual rainfall exceeds the native parent threshold. The native exact rainforest-biome synonym and site description support an ecological classification inference. No author ENVO ID, quantitative air-temperature variability, canopy phenology survey or patch-specific climax measurement is invented. The sampled surface soil remains a compartment, not the biome identity.

### Exact litter contrast and two measured carbon outcomes

graph: supported. Targets: ENVO:01000228.

Four cited edges link the biome to studied soil, that soil to doubled litter inputs versus litter removal, and that full contrast to higher carbon concentration and greater cumulative CO2 release. Both outcomes are ENVIRONMENTAL_PARAMETER nodes. The gas comparison is specifically 2x versus 0x; ambient-control differences are not declared significant.

### Field handling, measurement and statistical limits

evidence: concern. Targets: ENVO:01000228.

Ten plots per treatment at one forest do not provide regional replication. Leff does not detail treatment allocation; random collar placement does not establish random treatment assignment. Monthly harvested litter was pooled and redistributed, and woody debris was excluded. The two-year CO2 endpoint includes soil and surface litter and is not partitioned among microbial, root or litter sources. Total carbon concentration is distinct from bulk-density-derived areal carbon pools.

### Native hierarchy, synonyms and association provenance

consistency: supported. Targets: ENVO:01000228.

Preserve the climax definition, tropical-broadleaf-biome and tropical-moist-broadleaf-forest parents, eight source-tagged synonyms and SEEDED status. The ENVO exact rainforest-biome synonym and PREGO related synonym remain separate provenance assertions. The 267 TAXON units and numerically equal direct-assertion count are distinct. All 25 ranked associations are environmental-sample evidence at score 4 with candidate pool 267, and none is a causal participant.

### Scoped enrichment and remaining work

completeness: concern. Targets: ENVO:01000228.

One litter experiment supplies bounded responses, not comprehensive rainforest mechanisms. DOC, biomass, roots, moisture and nutrients are correlated outcomes, not established mediators. Full taxonomy and original PREGO source-site support remain unaudited. Native review persistence, maintained graph/event/history application, full QC and an applied follow-up remain required.

## Findings

### F1: Supported litter-contrast carbon responses are absent from the tropical moist forest graph

minor / open / confirmed; issue key: envo-01000228-supported-litter-contrast-carbon-responses-missing.

The maintained owner is graphless. A five-node, four-edge private proposal preserves the addition-versus-removal comparison and its two measured carbon outcomes, with a separate soil compartment and explicit regional scope. The enrichment remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped rainforest litter-contrast graph after preceding curation is accepted and this proposal is saved.

- Recheck the actual execution-base owner, source hashes and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with real agent identity and executed checks.
- Inspect native canary and complete generated diff; pass overlay/strict validation, reproduction, rendering and full QC.
- Preserve identity, definition, hierarchy, synonyms, status, source units and associations; retain the exact comparison, concentration and unpartitioned gas endpoints.
- Save a scientifically assessed applied follow-up without control-relative gas significance, invented mediation or universal biome coverage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml; Entire generated record | supports | EXACT/SEEDED tropical moist broadleaf forest biome with a climax-succession definition, two parents, eight source-tagged synonyms, 267 TAXON units and 25 ranked environmental-sample associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/tropical-moist-current-native-context.json; PATHS807; PREGO125 and taxa8324-8348; ontology7705/7733/9293; subclass5934-5935 | supports | Selected native rows reproduce the owner and the parent definition requiring rainfall above 200 cm, low annual-temperature variability and semi-evergreen/evergreen dominance. Labels are present but not externally taxonomy-verified. A hidden- and ignored-inclusive review search found no identifier, label or slug match for this owner. |
| E3 | https://doi.org/10.1111/j.1365-2486.2012.02749.x; Leff et al. 2012, original pp.2970-2975: site and field design, carbon and chamber methods, statistics, Results, Tables1-2 and Figure3; selected discussion | supports | The primary wet rainforest received 4430 mm annual rainfall. Ten plots per litter treatment were studied from April 2007 to March 2009. Addition plots have higher carbon concentration than removal plots; cumulative CO2 release differs between those treatments at P=0.006, while neither differs from controls at P&gt;0.1. |
| E4 | .temp/soil-causal-20261210/tropical-moist-leff-source-reading.json; Original-source validation, measured endpoints, comparator and habitat assessment | supports | Documents the 11-page Wiley TDM PDF, complete handling contrast, concentration versus areal-pool distinction, unpartitioned chamber endpoint, source wording ambiguity, regional habitat inference and local-only acquisition status. |
| E5 | .temp/soil-causal-20261210/tropical-moist-leff-projection-proof.json; Three focused native checks and all-concept comparison | supports | Only causal_graphs changes for this owner; 3217 other complete native concepts remain equal. Overlay and strict current/projected checks pass. No maintained graph event or session history exists for this proposal. |

## Limits And Additional Notes

- Same-agent review of one selected field experiment; no independent scientific review or exhaustive rainforest-mechanism survey.
- Primary wet rainforest context and rainfall support an ecological assignment. The paper does not quantify air-temperature variability, canopy phenology or climax state at each sampling patch. Its approximate 25 C value is mean annual surface-soil temperature, not air-temperature variation.
- Read original abstract, introduction, Methods, statistics and Results, plus selected discussion. Visually inspect original pages 3, 4, 5 and 7. Remaining discussion, complete references, underlying observations and statistical reanalysis were not fully audited.
- The full monthly litter-handling contrast is retained. Ten plots per treatment belong to one forest site. Treatment allocation is not detailed in Leff; random collar placement is not a substitute for that information.
- Cumulative CO2 release differs between addition and removal plots, but neither treatment differs significantly from controls. A literal 1x-and-2x sentence on p2973 is preserved as a source ambiguity; the unambiguous cumulative comparison on p2974 supplies the selected claim. Table2 alone does not establish significance.
- The elemental carbon concentration endpoint is not automatically an areal stock, mineral-associated fraction or enduring sequestration. The chamber signal includes litter and belowground sources and is not microbial SOC respiration alone. The source does not strongly support an important priming effect.
- Correlations among DOC, biomass, roots, moisture, nutrients and gas flux do not establish mediation. No isolated nutrient effect, specific taxon, gene or enzyme, or biome-wide response is inferred. The separate three-year chemistry analysis does not replace the two-year field response.
- No full current taxonomy or original PREGO sample-site audit was performed. Identity and hierarchy were checked against the committed ontology slice, not a new release.
- The validated 11-page original was obtained through the pinned Wiley TDM access ladder after an empty catalog lookup and generic get failure. It is copyright-asserted Blackwell full text, retained privately for curation without a verified permissive redistribution license. No Drive publication or scheduled-sync registration was queued and no shared-library import is claimed.
- Private proposal only. Native review persistence, maintained graph/event/history, regenerated artifacts, commit and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T033914Z-tropical-moist-litter-contrast-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tropical moist forest biome: litter addition versus removal and measured carbon
  responses'
started_at: '2026-12-13T03:24:42.489184Z'
finished_at: '2026-12-13T03:39:14.985789Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the complete owner, native
    inputs, primary field methods and Results, visually inspected tables and Figure
    3, complete candidate and native projection. No independent scientific review.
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
  - path: data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
    sha256: 724eaa7015f72db56a1fd3e635d2a4955c84a06f03a36f9e49084597d7e75c1c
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
- target_id: ENVO:01000228
  path: data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
  label: tropical moist broadleaf forest biome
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
    path: curation/causal_graphs/tropical_moist_broadleaf_forest_biome.yaml
    role: Proposed native causal overlay
summary: The native tropical moist forest identity, climax definition, two parents,
  synonyms and PREGO metadata reproduce the committed inputs. A five-node proposal
  records higher surface-soil carbon concentration and cumulative soil-surface CO2
  release in litter-addition plots than litter-removal plots at an Osa Peninsula primary
  rainforest. The exact 2x-versus-0x comparison, measured endpoints and local scope
  are retained. Neither litter treatment differs significantly from ambient controls
  for cumulative CO2 release. Maintained application and acceptance remain pending.
scope:
  description: Whole tropical moist broadleaf forest owner, selected native inputs,
    primary litter-manipulation experiment and separate graph projection.
  selection: A graphless rainforest biome with a primary field experiment meeting
    the native rainfall threshold and supporting a bounded local carbon response.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000228
  exclusions:
  - target: Other habitat records, exhaustive taxonomy and all rainforest carbon mechanisms
    reason: The selected study supports a local treatment contrast and measured responses.
      The earlier Xishuangbanna source does not meet this narrower rainfall definition.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/tropical-moist-leff-candidate/tropical_moist_broadleaf_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000228
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-moist-leff-overlay-validation.log
    SHA256 a230bcf87602cedd8c5fc8a41bf483bc8501518cde5ae041f912b8fdf6358fc1.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000228
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-moist-leff-current-validation.log
    SHA256 53bf57db0cdb49fbd905e29ef1b783b5f897fb59ea87b8123898925364d20ebf.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/tropical-moist-leff-projection/tropical_moist_broadleaf_forest_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000228
  summary: Actual exit 0; log .temp/soil-causal-20261210/tropical-moist-leff-projection-validation.log
    SHA256 66b9677d29bed8e97e22fe95da578b81904084d90f205548f0bcde52bffc82ac.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000228
  summary: The live frozen-base QC excludes this private proposal. Maintained application
    needs reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
  locator: Entire generated record
  summary: EXACT/SEEDED tropical moist broadleaf forest biome with a climax-succession
    definition, two parents, eight source-tagged synonyms, 267 TAXON units and 25
    ranked environmental-sample associations; no causal graph.
  accessed_at: '2026-12-13T03:39:14.985789Z'
  support: supports
  snapshot_sha256: 724eaa7015f72db56a1fd3e635d2a4955c84a06f03a36f9e49084597d7e75c1c
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-moist-current-native-context.json
  locator: PATHS807; PREGO125 and taxa8324-8348; ontology7705/7733/9293; subclass5934-5935
  summary: Selected native rows reproduce the owner and the parent definition requiring
    rainfall above 200 cm, low annual-temperature variability and semi-evergreen/evergreen
    dominance. Labels are present but not externally taxonomy-verified. A hidden-
    and ignored-inclusive review search found no identifier, label or slug match for
    this owner.
  accessed_at: '2026-12-13T03:39:14.985789Z'
  support: supports
  snapshot_sha256: eedf7f26c7b6c079ccfd19dc5eaf16c43ff60325b7d87c931b8f82e61ef356a2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2012.02749.x
  locator: 'Leff et al. 2012, original pp.2970-2975: site and field design, carbon
    and chamber methods, statistics, Results, Tables1-2 and Figure3; selected discussion'
  summary: The primary wet rainforest received 4430 mm annual rainfall. Ten plots
    per litter treatment were studied from April 2007 to March 2009. Addition plots
    have higher carbon concentration than removal plots; cumulative CO2 release differs
    between those treatments at P=0.006, while neither differs from controls at P>0.1.
  accessed_at: '2026-12-13T03:39:14.985789Z'
  support: supports
  snapshot_sha256: e4935168824c828931e1004d5d6526f0c4f2cfb341457f7e805129b0c1ddb3f6
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-moist-leff-source-reading.json
  locator: Original-source validation, measured endpoints, comparator and habitat
    assessment
  summary: Documents the 11-page Wiley TDM PDF, complete handling contrast, concentration
    versus areal-pool distinction, unpartitioned chamber endpoint, source wording
    ambiguity, regional habitat inference and local-only acquisition status.
  accessed_at: '2026-12-13T03:39:14.985789Z'
  support: supports
  snapshot_sha256: 8f9566b5c4e97ac879b089a9afbc48e9d1e3b05b3b5c094f7582e46932a64823
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-moist-leff-projection-proof.json
  locator: Three focused native checks and all-concept comparison
  summary: Only causal_graphs changes for this owner; 3217 other complete native concepts
    remain equal. Overlay and strict current/projected checks pass. No maintained
    graph event or session history exists for this proposal.
  accessed_at: '2026-12-13T03:39:14.985789Z'
  support: supports
  snapshot_sha256: 08e1f42bf2fc6f932765fccc0a5f971baae7482dfdd163fe60fda211b0543f9a
assessments:
- assessment_id: A1
  area: identity
  topic: Primary wet rainforest and sampled soil compartment
  outcome: supported
  target_ids:
  - ENVO:01000228
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The source names a primary lowland tropical rainforest, and 4430 mm annual
    rainfall exceeds the native parent threshold. The native exact rainforest-biome
    synonym and site description support an ecological classification inference. No
    author ENVO ID, quantitative air-temperature variability, canopy phenology survey
    or patch-specific climax measurement is invented. The sampled surface soil remains
    a compartment, not the biome identity.
- assessment_id: A2
  area: graph
  topic: Exact litter contrast and two measured carbon outcomes
  outcome: supported
  target_ids:
  - ENVO:01000228
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Four cited edges link the biome to studied soil, that soil to doubled litter
    inputs versus litter removal, and that full contrast to higher carbon concentration
    and greater cumulative CO2 release. Both outcomes are ENVIRONMENTAL_PARAMETER
    nodes. The gas comparison is specifically 2x versus 0x; ambient-control differences
    are not declared significant.
- assessment_id: A3
  area: evidence
  topic: Field handling, measurement and statistical limits
  outcome: concern
  target_ids:
  - ENVO:01000228
  evidence_ids:
  - E3
  - E4
  summary: Ten plots per treatment at one forest do not provide regional replication.
    Leff does not detail treatment allocation; random collar placement does not establish
    random treatment assignment. Monthly harvested litter was pooled and redistributed,
    and woody debris was excluded. The two-year CO2 endpoint includes soil and surface
    litter and is not partitioned among microbial, root or litter sources. Total carbon
    concentration is distinct from bulk-density-derived areal carbon pools.
- assessment_id: A4
  area: consistency
  topic: Native hierarchy, synonyms and association provenance
  outcome: supported
  target_ids:
  - ENVO:01000228
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve the climax definition, tropical-broadleaf-biome and tropical-moist-broadleaf-forest
    parents, eight source-tagged synonyms and SEEDED status. The ENVO exact rainforest-biome
    synonym and PREGO related synonym remain separate provenance assertions. The 267
    TAXON units and numerically equal direct-assertion count are distinct. All 25
    ranked associations are environmental-sample evidence at score 4 with candidate
    pool 267, and none is a causal participant.
- assessment_id: A5
  area: completeness
  topic: Scoped enrichment and remaining work
  outcome: concern
  target_ids:
  - ENVO:01000228
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: One litter experiment supplies bounded responses, not comprehensive rainforest
    mechanisms. DOC, biomass, roots, moisture and nutrients are correlated outcomes,
    not established mediators. Full taxonomy and original PREGO source-site support
    remain unaudited. Native review persistence, maintained graph/event/history application,
    full QC and an applied follow-up remain required.
findings:
- finding_id: F1
  issue_key: envo-01000228-supported-litter-contrast-carbon-responses-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported litter-contrast carbon responses are absent from the tropical moist
    forest graph
  description: The maintained owner is graphless. A five-node, four-edge private proposal
    preserves the addition-versus-removal comparison and its two measured carbon outcomes,
    with a separate soil compartment and explicit regional scope. The enrichment remains
    open until maintained application and acceptance.
  target_ids:
  - ENVO:01000228
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_moist_broadleaf_forest_biome.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Correlated measurements and
    native taxon associations do not establish molecular mediators or justify speculative
    taxonomic repairs.
actions:
- action_id: R1
  description: Apply the scoped rainforest litter-contrast graph after preceding curation
    is accepted and this proposal is saved.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000228
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_moist_broadleaf_forest_biome.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the actual execution-base owner, source hashes and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with real
    agent identity and executed checks.
  - Inspect native canary and complete generated diff; pass overlay/strict validation,
    reproduction, rendering and full QC.
  - Preserve identity, definition, hierarchy, synonyms, status, source units and associations;
    retain the exact comparison, concentration and unpartitioned gas endpoints.
  - Save a scientifically assessed applied follow-up without control-relative gas
    significance, invented mediation or universal biome coverage.
limitations:
- Same-agent review of one selected field experiment; no independent scientific review
  or exhaustive rainforest-mechanism survey.
- Primary wet rainforest context and rainfall support an ecological assignment. The
  paper does not quantify air-temperature variability, canopy phenology or climax
  state at each sampling patch. Its approximate 25 C value is mean annual surface-soil
  temperature, not air-temperature variation.
- Read original abstract, introduction, Methods, statistics and Results, plus selected
  discussion. Visually inspect original pages 3, 4, 5 and 7. Remaining discussion,
  complete references, underlying observations and statistical reanalysis were not
  fully audited.
- The full monthly litter-handling contrast is retained. Ten plots per treatment belong
  to one forest site. Treatment allocation is not detailed in Leff; random collar
  placement is not a substitute for that information.
- Cumulative CO2 release differs between addition and removal plots, but neither treatment
  differs significantly from controls. A literal 1x-and-2x sentence on p2973 is preserved
  as a source ambiguity; the unambiguous cumulative comparison on p2974 supplies the
  selected claim. Table2 alone does not establish significance.
- The elemental carbon concentration endpoint is not automatically an areal stock,
  mineral-associated fraction or enduring sequestration. The chamber signal includes
  litter and belowground sources and is not microbial SOC respiration alone. The source
  does not strongly support an important priming effect.
- Correlations among DOC, biomass, roots, moisture, nutrients and gas flux do not
  establish mediation. No isolated nutrient effect, specific taxon, gene or enzyme,
  or biome-wide response is inferred. The separate three-year chemistry analysis does
  not replace the two-year field response.
- No full current taxonomy or original PREGO sample-site audit was performed. Identity
  and hierarchy were checked against the committed ontology slice, not a new release.
- The validated 11-page original was obtained through the pinned Wiley TDM access
  ladder after an empty catalog lookup and generic get failure. It is copyright-asserted
  Blackwell full text, retained privately for curation without a verified permissive
  redistribution license. No Drive publication or scheduled-sync registration was
  queued and no shared-library import is claimed.
- Private proposal only. Native review persistence, maintained graph/event/history,
  regenerated artifacts, commit and full acceptance remain pending.
links:
- https://doi.org/10.1111/j.1365-2486.2012.02749.x
```
