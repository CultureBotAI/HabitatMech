# Forest soil: experimental endpoints and limits on fungal-guild mediation

- Review: 20261210T132308Z-forest-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T13:21:05Z
- Finished UTC: 2026-12-10T13:23:08Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed evidence-scope finding concerns a generalized cross-study graph. A private seven-edge replacement and two compatible source-qualified additions validate but remain unapplied. Whole-goal and final checks remain incomplete.

## Scope And Provenance

Whole canonical record and maintained overlay inspected, with focused primary-source assessment of its enzyme and guild-mediation edges and replacement field evidence.

Selection: Existing forest-soil causal graph in the frozen soil-priority worklist.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75cc9eeba893ea0d365548fff90c1d3e9d372555.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002261 | data/habitats/terrestrial/forest_soil.yaml | generated | forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current canonical record strict validation | passed | True | ENVO:00002261 | One record scanned, zero error rows; structural validity does not resolve evidence scope. |
| Private candidate schema validation | passed | False | ENVO:00002261 | All three private candidates passed LinkML validation after prose normalization. |
| Private graph and owner integrity | passed | False | ENVO:00002261 | Three private overlays/graphs passed native integrity; all remain unapplied. |
| Final offline quality gates | unavailable | True | ENVO:00002261 | A full run remains active on unchanged commit 75cc9ee. No terminal result or full-QC pass is claimed; required review-base publication is pending explicit approval. |

## Scientific And Domain Assessments

### Forest-soil identity, source roles and units

identity: supported. Targets: ENVO:00002261.

The canonical soil identity and superclass are supported. Source counts, qualitative bands and taxa are retained as source observations, not causal measurements.

### Experimental causal input versus inferred mediator

graph: concern. Targets: ENVO:00002261.

The current chain does not expose the distinction between root-connection disruption, measured endpoints and proposed competition-mediated explanations.

### Source access and replacement scope

provenance: supported. Targets: ENVO:00002261.

Original Sterkenburg HTML and figures, the full Baldrian 2012 provider extraction and the licensed Fernandez review were inspected. A rejected CAPTCHA response is not article evidence; the other two reference full texts remain unavailable.

## Findings

### F1: The graph hides the distinction between measured responses and proposed mediation

major / open / confirmed; issue key: forest-soil-measurement-versus-guild-mediation.

Expose the actual root-connection intervention, source-specific horizons and measured endpoints. Separate family-level transcript/assay observations from a broad enzyme-pool contribution to field decomposition. Preserve legitimate context and record intentional retirements; the replacement must not portray proposed guild interactions as disproved.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained forest-soil overlay with source-scoped treatment-to-endpoint edges, record retained and retired IDs, append native curation history and regenerate through an inspected forced canary.

- Distinguish early needle-litter mass loss from four-year mor measurements and whole-soil carbon storage.
- Do not infer isolated nitrogen competition, absolute taxon counts, root-free soil or a specific enzyme producer from this treatment.
- Preserve original source counts/units, taxa, identity, parents and native mapping status.
- Pass native history, schema/graph validation, canary, reproduction, site/map checks and full QC before final scientific completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/forest_soil.yaml; Whole overlay and all 545 lines of the generated canonical record, including source units, qualitative bands, ranked taxa and history | supports | The 14-edge graph joins forest context, a broad extracellular-enzyme pool, root carbon and fungal-guild mediation. PMID:21776033 supports the enzyme-to-decomposition edge and PMID:29880913 supports the competition-to-decomposition edge. No exact protein_examples are present in the enzyme-pool node. |
| E2 | data/raw/ontology_terms.tsv; Forest-soil row 7331; soil row 7157; organic-horizon row 10061; exact parameter/MADIN/PREGO rows | supports | The canonical owner is soil in a forested area and has the soil superclass. Ten physicochemical parameter bands are source annotations, not conditions measured by the replacement experiment. MADIN 67 TAXON and PREGO 2139 TAXON associations remain distinct; PREGO 2218 direct assertions are not substituted for its taxon count. All emitted associations retain their provenance and are not assigned the experimental mechanism. |
| E3 | https://doi.org/10.1038/s41396-018-0181-2; Sterkenburg 2018 original PMC HTML; complete Methods, Results and Discussion; original Figures 3 and 4 visually inspected | supports | Eight trenched plots and eight controls at one Swedish mixed coniferous forest test root-connection disruption, not an isolated fungal-competition intervention. Needle-bag mass loss and isotope composition are separate from four-year mor potential-enzyme, ergosterol and ITS2-composition responses. The authors explicitly leave overall mor decomposition and the extent of nitrogen release/carbon solubilization unresolved. Understory roots/fungi remain; this is not a root-free bulk-soil experiment. |
| E4 | https://doi.org/10.1038/ismej.2011.95; Baldrian 2012 full PMC content obtained through CBORG Tavily, Materials and methods, Results and discussion, Conclusions | supports | The study compares DNA/RNA, partial cbhI amplicons and potential enzyme activities across spruce-forest litter and organic horizons. These measure family-level transcription and assay profiles, not an isolated causal contribution of the broad hydrolytic/oxidative enzyme pool to field litter decomposition. The native direct download was a CAPTCHA page and was rejected; the separate retained provider response contains the inspected article. |
| E5 | https://doi.org/10.1111/nph.13648; Fernandez and Kennedy 2016 original licensed Wiley PDF; introduction, proposed mechanisms, scaling and conclusions | supports | This narrative review describes variable Gadgil effects and competing mechanisms, including nitrogen competition, chemical inhibition, mycoparasitism and altered water availability. It cautions against extrapolating small-scale or short-term results to whole-ecosystem carbon storage. The present finding concerns evidence scope, not proof that fungal competition is biologically false. |
| E6 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml; Whole organic-layer and unclassified-source forest-soil records; exact GOLD path rows 1668 and 188 | supports | The separate GOLD owners retain organic-layer and unclassified-soil source contexts, respectively. The former has zero frozen organism assertions and no emitted count; the latter has 105 ORGANISM assertions. They are compatible candidates for the directly identified forest organic-horizon example; the loam, sand and mineral-horizon variants require different evidence. Other triad rows mentioning forest soil are not contributions to these source identities. |
| E7 | https://pubmed.ncbi.nlm.nih.gov/27856492/; Exact Valency metadata and attempted legal full-text acquisition; Clemmensen 2013 PMID:23539604 publisher metadata/abstract | supports | Baldrian 2017 and Clemmensen 2013 identities are verified but their full texts were not acquired through the attempted routes in this assessment. The finding does not purport to assess every claim in those papers. No author-request email was sent. |

## Limits And Additional Notes

- Partial same-agent assessment, not independent endorsement or final scientific completion. No maintained scientific input changed in this audit.
- Baldrian 2017 and Clemmensen 2013 full texts remain unavailable through the attempted routes; the two specifically assessed edge gaps do not imply those entire papers were reviewed.
- The source study uses eight plots per treatment within one hectare; randomized allocation is not stated, and its results do not establish a universal forest response.
- Selected raw originals remain in durable private staging. Shared-library registration is running after sandboxed imports failed; no successful publication is claimed.
- The retained review-base publication approval remains pending, and full QC has not reached a terminal result.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T132308Z-forest-soil-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forest soil: experimental endpoints and limits on fungal-guild mediation'
started_at: '2026-12-10T13:21:05Z'
finished_at: '2026-12-10T13:23:08Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and edge assessment by the curation agent; no
    independent endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: One confirmed evidence-scope finding concerns a generalized cross-study graph.
  A private seven-edge replacement and two compatible source-qualified additions validate
  but remain unapplied. Whole-goal and final checks remain incomplete.
source:
  git_revision: 75cc9eeba893ea0d365548fff90c1d3e9d372555
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/forest_soil.yaml
    sha256: d270b7bc2fcf07a00485f6e0c7d9fba7e2235a7099aed39a139349a7b0dbc179
    role: context
  - path: curation/decisions.tsv
    sha256: d63a8439c9997c2d8352c1e663d4a05191d404d0dfeff5119aa580e0364c9dd3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 76f26607ce13afa5f71e0c4f9ca6db7fe6a89a251754fdf660ec4081d99a4f87
    role: context
  - path: curation/term_requests.tsv
    sha256: 4625b92e89c041c0f467e328567f7bcc53f4637b5938ee796abcec362da01cae
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: b8803ad9aea35590f7a4bc991ef0a109509fea81c5bc3534e6e177b8b9cbd876
    role: target
  - path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
    sha256: 7d67c40b60e7044e82a2ccd0225d27f4c6116398e39e7405afcd590652e769e6
    role: context
  - path: data/habitats/terrestrial/forest_soil__758d20e2.yaml
    sha256: e270aea64129b0f7f771a19889938e51257d5aedefc7e3115f41330418a08258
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
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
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
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00002261
  path: data/habitats/terrestrial/forest_soil.yaml
  label: forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generated-record writer and source harmonization
scope:
  description: Whole canonical record and maintained overlay inspected, with focused
    primary-source assessment of its enzyme and guild-mediation edges and replacement
    field evidence.
  selection: Existing forest-soil causal graph in the frozen soil-priority worklist.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002261
  exclusions:
  - target: Independent biological validation of all source taxon associations
    reason: Emitted taxa and source counts/units were inspected and preserved; the
      2139 and 67 source populations are not experimentally verified here.
  - target: Full text of Baldrian 2017 and Clemmensen 2013
    reason: Metadata and access attempts inspected; full content unavailable through
      the attempted routes.
  - target: Final scientific completion of the two separate source-qualified forest-soil
      records
    reason: They were inspected as compatible prospective attachments and private
      drafts, not marked complete.
checks:
- check_id: C1
  name: Current canonical record strict validation
  command: just validate-strict data/habitats/terrestrial/forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: One record scanned, zero error rows; structural validity does not resolve
    evidence scope.
- check_id: C2
  name: Private candidate schema validation
  command: just validate-causal .temp/soil-causal-20261210/forest-next-drafts/forest_soil.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: All three private candidates passed LinkML validation after prose normalization.
- check_id: C3
  name: Private graph and owner integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/forest-next-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: Three private overlays/graphs passed native integrity; all remain unapplied.
- check_id: C4
  name: Final offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002261
  summary: A full run remains active on unchanged commit 75cc9ee. No terminal result
    or full-QC pass is claimed; required review-base publication is pending explicit
    approval.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/forest_soil.yaml
  locator: Whole overlay and all 545 lines of the generated canonical record, including
    source units, qualitative bands, ranked taxa and history
  summary: The 14-edge graph joins forest context, a broad extracellular-enzyme pool,
    root carbon and fungal-guild mediation. PMID:21776033 supports the enzyme-to-decomposition
    edge and PMID:29880913 supports the competition-to-decomposition edge. No exact
    protein_examples are present in the enzyme-pool node.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Forest-soil row 7331; soil row 7157; organic-horizon row 10061; exact parameter/MADIN/PREGO
    rows
  summary: The canonical owner is soil in a forested area and has the soil superclass.
    Ten physicochemical parameter bands are source annotations, not conditions measured
    by the replacement experiment. MADIN 67 TAXON and PREGO 2139 TAXON associations
    remain distinct; PREGO 2218 direct assertions are not substituted for its taxon
    count. All emitted associations retain their provenance and are not assigned the
    experimental mechanism.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
  snapshot_sha256: 4b43d09b25d0b208c68efecc9ba9373a0e41af972746759be9997d6416130b53
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-018-0181-2
  locator: Sterkenburg 2018 original PMC HTML; complete Methods, Results and Discussion;
    original Figures 3 and 4 visually inspected
  summary: Eight trenched plots and eight controls at one Swedish mixed coniferous
    forest test root-connection disruption, not an isolated fungal-competition intervention.
    Needle-bag mass loss and isotope composition are separate from four-year mor potential-enzyme,
    ergosterol and ITS2-composition responses. The authors explicitly leave overall
    mor decomposition and the extent of nitrogen release/carbon solubilization unresolved.
    Understory roots/fungi remain; this is not a root-free bulk-soil experiment.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
  snapshot_sha256: 5e363442e65c88bc07ae827601b0cf0de631a00f9a5714147b17f4e25984c2c0
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.95
  locator: Baldrian 2012 full PMC content obtained through CBORG Tavily, Materials
    and methods, Results and discussion, Conclusions
  summary: The study compares DNA/RNA, partial cbhI amplicons and potential enzyme
    activities across spruce-forest litter and organic horizons. These measure family-level
    transcription and assay profiles, not an isolated causal contribution of the broad
    hydrolytic/oxidative enzyme pool to field litter decomposition. The native direct
    download was a CAPTCHA page and was rejected; the separate retained provider response
    contains the inspected article.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
  snapshot_sha256: b6fccaee0b2d8b5458096ef556af07341b4fc4fde60e4da6420304065c2ecbd4
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/nph.13648
  locator: Fernandez and Kennedy 2016 original licensed Wiley PDF; introduction, proposed
    mechanisms, scaling and conclusions
  summary: This narrative review describes variable Gadgil effects and competing mechanisms,
    including nitrogen competition, chemical inhibition, mycoparasitism and altered
    water availability. It cautions against extrapolating small-scale or short-term
    results to whole-ecosystem carbon storage. The present finding concerns evidence
    scope, not proof that fungal competition is biologically false.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
  snapshot_sha256: 7feb7fce4542f47e00bbf5373494395fcb129b5bf2b748e4a3dbe725ac21aa5e
- evidence_id: E6
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  locator: Whole organic-layer and unclassified-source forest-soil records; exact
    GOLD path rows 1668 and 188
  summary: The separate GOLD owners retain organic-layer and unclassified-soil source
    contexts, respectively. The former has zero frozen organism assertions and no
    emitted count; the latter has 105 ORGANISM assertions. They are compatible candidates
    for the directly identified forest organic-horizon example; the loam, sand and
    mineral-horizon variants require different evidence. Other triad rows mentioning
    forest soil are not contributions to these source identities.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
  snapshot_sha256: 4b43d09b25d0b208c68efecc9ba9373a0e41af972746759be9997d6416130b53
- evidence_id: E7
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27856492/
  locator: Exact Valency metadata and attempted legal full-text acquisition; Clemmensen
    2013 PMID:23539604 publisher metadata/abstract
  summary: Baldrian 2017 and Clemmensen 2013 identities are verified but their full
    texts were not acquired through the attempted routes in this assessment. The finding
    does not purport to assess every claim in those papers. No author-request email
    was sent.
  accessed_at: '2026-12-10T13:23:08Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Forest-soil identity, source roles and units
  outcome: supported
  summary: The canonical soil identity and superclass are supported. Source counts,
    qualitative bands and taxa are retained as source observations, not causal measurements.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E1
  - E2
- assessment_id: A2
  area: graph
  topic: Experimental causal input versus inferred mediator
  outcome: concern
  summary: The current chain does not expose the distinction between root-connection
    disruption, measured endpoints and proposed competition-mediated explanations.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
- assessment_id: A3
  area: provenance
  topic: Source access and replacement scope
  outcome: supported
  summary: Original Sterkenburg HTML and figures, the full Baldrian 2012 provider
    extraction and the licensed Fernandez review were inspected. A rejected CAPTCHA
    response is not article evidence; the other two reference full texts remain unavailable.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E3
  - E4
  - E5
  - E7
findings:
- finding_id: F1
  issue_key: forest-soil-measurement-versus-guild-mediation
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: The graph hides the distinction between measured responses and proposed mediation
  description: Expose the actual root-connection intervention, source-specific horizons
    and measured endpoints. Separate family-level transcript/assay observations from
    a broad enzyme-pool contribution to field decomposition. Preserve legitimate context
    and record intentional retirements; the replacement must not portray proposed
    guild interactions as disproved.
  target_ids:
  - ENVO:00002261
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generated-record writer and source harmonization
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2392
actions:
- action_id: R1
  description: Revise the maintained forest-soil overlay with source-scoped treatment-to-endpoint
    edges, record retained and retired IDs, append native curation history and regenerate
    through an inspected forced canary.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generated-record writer and source harmonization
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Distinguish early needle-litter mass loss from four-year mor measurements and
    whole-soil carbon storage.
  - Do not infer isolated nitrogen competition, absolute taxon counts, root-free soil
    or a specific enzyme producer from this treatment.
  - Preserve original source counts/units, taxa, identity, parents and native mapping
    status.
  - Pass native history, schema/graph validation, canary, reproduction, site/map checks
    and full QC before final scientific completion.
limitations:
- Partial same-agent assessment, not independent endorsement or final scientific completion.
  No maintained scientific input changed in this audit.
- Baldrian 2017 and Clemmensen 2013 full texts remain unavailable through the attempted
  routes; the two specifically assessed edge gaps do not imply those entire papers
  were reviewed.
- The source study uses eight plots per treatment within one hectare; randomized allocation
  is not stated, and its results do not establish a universal forest response.
- Selected raw originals remain in durable private staging. Shared-library registration
  is running after sandboxed imports failed; no successful publication is claimed.
- The retained review-base publication approval remains pending, and full QC has not
  reached a terminal result.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2392
```
