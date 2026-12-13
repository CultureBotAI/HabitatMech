# Regolith: sampled-component and interface-inoculum experiments

- Review: 20261212T223926Z-regolith-two-experimental-contexts-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T22:28:57.357609Z
- Finished UTC: 2026-12-12T22:39:26Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two private graphs (nine nodes, seven edges) preserve distinct experiments: organic amendment of sampled Tontouta saprolite and Guaba Ridge regolith-derived inoculation of fresh ground quartz diorite. The whole-layer identity and source lifecycle remain intact. Both addition findings stay open pending applied acceptance; current GOLD membership does not reconcile frozen counts or identify publication specimens.

## Scope And Provenance

One exact regolith owner, its native identity/source inputs, current node-matched GOLD membership and two bounded experimental examples.

Selection: Graphless terrestrial regolith owner considered alongside the existing separate saprolite graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000747 | data/habitats/terrestrial/regolith.yaml | generated | regolith |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema validation | passed | True | ENVO:01000747 | Actual zero exit; .temp/soil-causal-20261210/regolith-two-experiments-candidate-validation.log SHA256 5abc3f75c7fd564fc84ad36db789d0abcb2d267b2e2125cc847f4b8374300865 |
| Complete native projection comparison | passed | True | ENVO:01000747 | Actual terminal zero; only two causal graphs added to the target, with all non-graph fields and 3217 other complete concepts unchanged. |
| Applied acceptance | skipped | True | ENVO:01000747 | Maintained integration, actual event and session history, forced canary, regeneration, rendering and required acceptance checks remain pending. The running baseline QC does not cover this private candidate. |

## Scientific And Domain Assessments

### Layer and material remain distinct

identity: supported. Targets: ENVO:01000747.

The existing regolith identity and solid-layer parent are retained. The first experiment uses a saprolitic component under explicitly cited geological usage; the second source directly describes its field profile as regolith. Neither sample context is an equivalent label or new subclass relation for the entire owner.

### Two distinct experimental contexts

graph: supported. Targets: ENVO:01000747.

The first graph preserves organic-amendment responses in sampled saprolite. The second separates regolith inoculum provenance, fresh quartz-diorite culture substrate, the dilute-HCl iron ratio and later nitric-acid extraction. Neither establishes whole-layer rates, a unique microbial mediator, Cyc2-specific causality or independent replication across graph placements.

### Source channels and reuse limits

provenance: concern. Targets: ENVO:01000747.

Frozen classification and triad counts remain unreconciled. The current public export contains six exact-node BioSamples under the same regolith path, with six projects in Gs0128736: three field-source entries and three smectite/diorite enrichments. The export has no publication identifier or accession in those selected project fields. This establishes a current source observation, not historical membership or a link to the Tontouta experiment. The separate saprolite owner cites that same Tontouta experiment.

### Ion-specific outcomes and source statistics

graph: supported. Targets: ENVO:01000747.

The post-incubation acid assay yielded more calcium and magnesium but less potassium; sodium and incubation-water major cations did not show significant increases. Calcium and potassium text/figure significance thresholds differ and remain recorded. Six biotic cultures are nested duplicates of three inocula, and the ten unoxidized observations pool time-zero and abiotic endpoints; these are not independent field replicates.

## Findings

### F1: The bounded component experiment is not represented

minor / open / confirmed; issue key: envo-01000747-saprolitic-component-assay-unrepresented.

The first three-node, two-edge component graph remains unapplied within the two-experiment proposal. Its geological relevance is a curator inference combining regolith-profile usage with the Tontouta sampled-saprolite provenance. It must remain a component-level laboratory example.

### F2: The regolith-inoculum experiment is not represented

minor / open / confirmed; issue key: envo-01000747-interface-inoculum-assay-unrepresented.

The second six-node, five-edge private graph is supported as an inoculum-source example. Its habitat edge records sampling provenance; the experimental culture used fresh ground rock and a separate later acid assay. It remains unapplied and does not establish whole-layer weathering.

## Recommended Actions And Acceptance Checks

### R1

Integrate both exact reviewed experimental graphs through the regolith overlay and native provenance.

- Recheck captured inputs and the complete two-graph candidate/projection against the execution revision.
- Preserve all non-graph fields, the component versus inoculum contexts, distinct experimental preparations and shared-study limits.
- Append actual graph-addition events for both graphs and native session history; force and inspect the canary, regenerate without pruning and render.
- Run required schema, evidence, ontology-label, reproduction and quality gates; save an applied follow-up retaining any unresolved source-membership limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/regolith.yaml; Whole current record and complete two-graph candidate; equal non-graph projection components | supports | Regolith remains an EXACT/REVIEWED solid-layer owner with one GOLD source path, three noted classification nodes and the reviewed exclusion of the terrestrial-biome parent. No graph is maintained for this exact owner. |
| E2 | .temp/soil-causal-20261210/regolith-component-native-rows.json; Decision logical row1867; parent exclusion790; PATHS852; GOLD classification1623; triads920-922; ontology terms8242/8763/10059 and edges6520/8461 | supports | The native terms distinguish regolith as a solid layer and saprolite as weathered rock. The source classification has zero specimen counts; the separate triad extract reports three samples/one study. These counts are neither combined nor treated as matched publication specimens. Broad biome, local mountain and medium regolith retain separate roles. |
| E3 | https://www.researchgate.net/publication/10630491_Release_of_Ni_and_Co_by_microbial_activity_in_New_Caledonian_ultramafic_soils; Amir and Pineau2003 original article text: source collection, Experiment1 and Table2 | supports | The source supports an organic-amendment intervention in one prepared saprolite material and the two selected operational extraction responses. It does not independently manipulate a microbial mediator or measure an intact field layer. |
| E4 | https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2016JF003914; Braun et al.2016 section3 opening, Figure1 caption and section3.1 opening | supports | The geological model describes a regolith profile containing soil and saprolite. This provides component context only; the hydrological model is not experimental support for the nickel or cobalt response. |
| E5 | .temp/soil-causal-20261210/regolith-component-source-reading.json; Browser reading, selected contextual inference and library terminal observations | supports | Access limits for the first experiment and geological context: author-uploaded experiment text and publisher model text were inspected without article-image audit. Neither geological-context get succeeded. These limits do not describe the separate locally held Napieralski originals and figures assessed in E10-E11. |
| E6 | .temp/soil-causal-20261210/regolith-two-experiments-projection-proof.json; Actual two-graph validation and complete native corpus comparison | supports | Only the target causal_graphs changes. Two graphs contain nine nodes and seven edges; all target non-graph fields and 3217 other complete concepts remain equal. |
| E7 | .temp/soil-causal-20261210/regolith-component-candidate-preparation.json; Exact-current-owner and source-concept bounded absence inspection | supports | Physical traversal included hidden and ignored files. No maintained overlay or canonical review target matched the selected identifiers; this is not an exhaustive literature or historical-alias result. |
| E8 | curation/causal_graphs/saprolite.yaml; Whole related maintained overlay, unchanged | supports | The separate saprolite owner already cites the same experiment. The new proposal is a different owner context, not an independent experiment, automatic identity merge or replacement for that graph. |
| E9 | .temp/soil-causal-20261210/regolith-public-gold-selected.json; Complete Biosample/SequencingProject/Study worksheet scans; exact frozen nodes8453/8454/8455 and selected rows recorded in JSON | supports | The validated 2026-12-11 original yielded six BioSamples and six projects in one Guaba Ridge study; all current paths match. Two field entries describe the bedrock-saprolite interface, one upper regolith, and three mineral enrichments. Original SHA256 2aad593f3d47687db839940e1449f6faa3f15cd5b3df18bda84a7b6a2621ca64. This local-only selection neither refreshes frozen tables nor supplies experimental causality. |
| E10 | .temp/soil-causal-20261210/tropical-c-napieralski2019-original.html; Napieralski et al.2019 DOI:10.1073/pnas.1909970117; original Methods, selected oxidation/weatherability Results and Figures1/2/7 captions | supports | The original explicitly calls the sampled field profile regolith. Three interface inocula were tested on separate fresh ground quartz diorite. The selected graph preserves the operational iron-pool response and later ion-specific nitric-acid extraction. |
| E11 | .temp/soil-causal-20261210/regolith-napieralski-source-reading.json; Fresh original-HTML and original-image assessment with exact hashes | supports | Original Figures1,2 and7 were visually read and checked against the original Methods/Results/captions. The field profile, duplicate cultures within three inocula, extractable iron fraction, separate acid challenge and significance discrepancies remain explicit. |
| E12 | curation/causal_graphs/rock.yaml; Whole maintained five-node rock experiment, unchanged | supports | The same Napieralski experiment already supports a prepared-rock owner. The new proposal retains its measured-response limits and expressly disclaims independent replication. |
| E13 | curation/causal_graphs/saprolite_bedrock_interface.yaml; Whole maintained six-node interface experiment, unchanged | supports | The same natural inocula support a separate interface owner. The regolith example neither merges these identities nor counts repeated placement as a separate study. |

## Limits And Additional Notes

- Partial same-agent review; no independent scientific review or whole-habitat acceptance.
- The Amir2003 original experimental article was read through author-uploaded extracted text, including the selected table. No table pixels were inspected for that experiment and no new original file was acquired.
- The geological sources support contextual inclusion only. Model equations, full model validation and publication illustrations were not audited. The Phillips screenshot request failed without usable pixels.
- The selected carbon source is the reported cellulose/pectin/starch mixture. Its approximate total percentage is not reinterpreted as pure elemental carbon, and the intervention does not isolate microbial mediation.
- There are three laboratory jars per treatment from one prepared saprolite source, not three independent field sites. The reported significance-letter comparison does not supply an exact P value, uncertainty or a named statistical test.
- The maintained regolith record has no taxa, environmental parameter ranges, host identity or merged non-GOLD source attestations requiring invented additions. Current GOLD node-matched BioSamples, their projects and linked study were inspected; no historical-count reconciliation or independent accession verification was performed.
- Both new context catalog lists returned empty successful objects; both get commands exited1 generically. No failure cause, local import or shared publication is inferred. Old Amir acquisition routes were not retried.
- This candidate is outside the twenty-four-owner application plan and does not alter the separate saprolite overlay. No maintained event, session history, record, overlay or review was written.
- The six selected GOLD samples, projects and study and their original workbook remain local under the user instruction. No upload or external source mutation occurred.
- Napieralski2019 was reused from a validated local PNAS-license original; Figures1/2/7 were freshly inspected. The selected Methods and Results were read from original HTML, but complete supplementary data, all other figures, full bibliography and independent sample accession identities were not audited. No acquisition, library retry or upload occurred.
- The whole-inoculum treatment does not isolate protein-specific causality or exclusively iron-driven mediation. A mechanistic interpretation of structural mineral change is kept separate from measured iron-pool and ion-extraction outcomes. No exact UniProtKB examples are inferred from genomic homology.
- The two experiments also occur under other habitat owners. This adds contextual coverage to regolith without adding independent experiments to the evidence base. The proposal is outside the unchanged twenty-four-owner application plan.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T223926Z-regolith-two-experimental-contexts-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Regolith: sampled-component and interface-inoculum experiments'
started_at: '2026-12-12T22:28:57.357609Z'
finished_at: '2026-12-12T22:39:26Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent complete current-record and candidate reading, original-source
    assessment and independent corpus projection. The second experiment includes fresh
    original-HTML Methods, selected Results and Figures1/2/7 visual inspection; not
    independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Two private graphs (nine nodes, seven edges) preserve distinct experiments:
  organic amendment of sampled Tontouta saprolite and Guaba Ridge regolith-derived
  inoculation of fresh ground quartz diorite. The whole-layer identity and source
  lifecycle remain intact. Both addition findings stay open pending applied acceptance;
  current GOLD membership does not reconcile frozen counts or identify publication
  specimens.'
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/rock.yaml
    sha256: f09a85a8d12b65d6a8a248dcbebf586a05b482b3ec8f4611e42f987a6fd3f930
    role: context
  - path: curation/causal_graphs/saprolite.yaml
    sha256: 05546c1f0ba029881c23f31ff078e8188aa5d6df2a9bae0f38371f302e9ec3dd
    role: context
  - path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    sha256: 1e860c5a231f516fa0b5740119a579e56575886da1b1550c26567d16950e81e7
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/regolith.yaml
    sha256: 307f9b1d3e77453c6018484b3159de1b816d76376babfb40f4c2ecb525dd8a9e
    role: target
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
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
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000747
  path: data/habitats/terrestrial/regolith.yaml
  label: regolith
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Proposed authoritative graph overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
scope:
  description: One exact regolith owner, its native identity/source inputs, current
    node-matched GOLD membership and two bounded experimental examples.
  selection: Graphless terrestrial regolith owner considered alongside the existing
    separate saprolite graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000747
  exclusions:
  - target: Whole-layer weathering, comprehensive regolith microbiology and source-specimen
      membership
    reason: Two prepared-material experiments do not establish universal whole-layer
      mechanisms. Current node-matched membership was inspected, but historical membership
      and publication-specimen equivalence remain unresolved.
checks:
- check_id: C1
  name: Private overlay schema validation
  command: just validate-causal .temp/soil-causal-20261210/regolith-two-experiments-candidate/regolith.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000747
  summary: Actual zero exit; .temp/soil-causal-20261210/regolith-two-experiments-candidate-validation.log
    SHA256 5abc3f75c7fd564fc84ad36db789d0abcb2d267b2e2125cc847f4b8374300865
- check_id: C2
  name: Complete native projection comparison
  command: uv run python .temp/soil-causal-20261210/project_regolith_two_experiments.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000747
  summary: Actual terminal zero; only two causal graphs added to the target, with
    all non-graph fields and 3217 other complete concepts unchanged.
- check_id: C3
  name: Applied acceptance
  status: skipped
  required: true
  target_ids:
  - ENVO:01000747
  summary: Maintained integration, actual event and session history, forced canary,
    regeneration, rendering and required acceptance checks remain pending. The running
    baseline QC does not cover this private candidate.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/regolith.yaml
  locator: Whole current record and complete two-graph candidate; equal non-graph
    projection components
  summary: Regolith remains an EXACT/REVIEWED solid-layer owner with one GOLD source
    path, three noted classification nodes and the reviewed exclusion of the terrestrial-biome
    parent. No graph is maintained for this exact owner.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
  snapshot_sha256: 307f9b1d3e77453c6018484b3159de1b816d76376babfb40f4c2ecb525dd8a9e
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/regolith-component-native-rows.json
  locator: Decision logical row1867; parent exclusion790; PATHS852; GOLD classification1623;
    triads920-922; ontology terms8242/8763/10059 and edges6520/8461
  summary: The native terms distinguish regolith as a solid layer and saprolite as
    weathered rock. The source classification has zero specimen counts; the separate
    triad extract reports three samples/one study. These counts are neither combined
    nor treated as matched publication specimens. Broad biome, local mountain and
    medium regolith retain separate roles.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
  snapshot_sha256: a84f586dab090461078c53f23c3afedd8e9841da8d7dab84b380659afc219e1a
- evidence_id: E3
  kind: primary_source
  reference: https://www.researchgate.net/publication/10630491_Release_of_Ni_and_Co_by_microbial_activity_in_New_Caledonian_ultramafic_soils
  locator: 'Amir and Pineau2003 original article text: source collection, Experiment1
    and Table2'
  summary: The source supports an organic-amendment intervention in one prepared saprolite
    material and the two selected operational extraction responses. It does not independently
    manipulate a microbial mediator or measure an intact field layer.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2016JF003914
  locator: Braun et al.2016 section3 opening, Figure1 caption and section3.1 opening
  summary: The geological model describes a regolith profile containing soil and saprolite.
    This provides component context only; the hydrological model is not experimental
    support for the nickel or cobalt response.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/regolith-component-source-reading.json
  locator: Browser reading, selected contextual inference and library terminal observations
  summary: 'Access limits for the first experiment and geological context: author-uploaded
    experiment text and publisher model text were inspected without article-image
    audit. Neither geological-context get succeeded. These limits do not describe
    the separate locally held Napieralski originals and figures assessed in E10-E11.'
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
  snapshot_sha256: 99b9de6a6af6a44a37c17d4e4ef06acdcd443b532ed98d8cdfa78900057e138f
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/regolith-two-experiments-projection-proof.json
  locator: Actual two-graph validation and complete native corpus comparison
  summary: Only the target causal_graphs changes. Two graphs contain nine nodes and
    seven edges; all target non-graph fields and 3217 other complete concepts remain
    equal.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
  snapshot_sha256: b98c57c082a7067814b96913cc9c41665b5e5fddc28e15dadd223ed6d1d7bfbd
- evidence_id: E7
  kind: search
  reference: .temp/soil-causal-20261210/regolith-component-candidate-preparation.json
  locator: Exact-current-owner and source-concept bounded absence inspection
  summary: Physical traversal included hidden and ignored files. No maintained overlay
    or canonical review target matched the selected identifiers; this is not an exhaustive
    literature or historical-alias result.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
  snapshot_sha256: bc2eddea2bf76d97a00aaa51c090c1e28f22d573b17bfbb68523a1265eab2b2b
  search_scope: Physical recursive traversal of curation/causal_graphs YAML and reviews/structured
    canonical review.yaml, including ignored and hidden files; exact parsed ENVO:01000747
    owner and habitatmech:GOLD.36180a9b4a review target IDs. Historical aliases, external
    issues and literature are excluded.
- evidence_id: E8
  kind: record_content
  reference: curation/causal_graphs/saprolite.yaml
  locator: Whole related maintained overlay, unchanged
  summary: The separate saprolite owner already cites the same experiment. The new
    proposal is a different owner context, not an independent experiment, automatic
    identity merge or replacement for that graph.
  accessed_at: '2026-12-12T22:30:23Z'
  support: supports
  snapshot_sha256: 05546c1f0ba029881c23f31ff078e8188aa5d6df2a9bae0f38371f302e9ec3dd
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/regolith-public-gold-selected.json
  locator: Complete Biosample/SequencingProject/Study worksheet scans; exact frozen
    nodes8453/8454/8455 and selected rows recorded in JSON
  summary: The validated 2026-12-11 original yielded six BioSamples and six projects
    in one Guaba Ridge study; all current paths match. Two field entries describe
    the bedrock-saprolite interface, one upper regolith, and three mineral enrichments.
    Original SHA256 2aad593f3d47687db839940e1449f6faa3f15cd5b3df18bda84a7b6a2621ca64.
    This local-only selection neither refreshes frozen tables nor supplies experimental
    causality.
  accessed_at: '2026-12-12T22:35:03Z'
  support: supports
  snapshot_sha256: 6be298241f1befe362351b30c2d843e7493dd10641891bf2c8370b31e68d8c65
- evidence_id: E10
  kind: primary_source
  reference: .temp/soil-causal-20261210/tropical-c-napieralski2019-original.html
  locator: Napieralski et al.2019 DOI:10.1073/pnas.1909970117; original Methods, selected
    oxidation/weatherability Results and Figures1/2/7 captions
  summary: The original explicitly calls the sampled field profile regolith. Three
    interface inocula were tested on separate fresh ground quartz diorite. The selected
    graph preserves the operational iron-pool response and later ion-specific nitric-acid
    extraction.
  accessed_at: '2026-12-12T22:39:26Z'
  support: supports
  snapshot_sha256: d1da78f8d03fa71cbfc9e4142bba604cb548e10833f4c1e7748de60cf80cdbfa
- evidence_id: E11
  kind: record_content
  reference: .temp/soil-causal-20261210/regolith-napieralski-source-reading.json
  locator: Fresh original-HTML and original-image assessment with exact hashes
  summary: Original Figures1,2 and7 were visually read and checked against the original
    Methods/Results/captions. The field profile, duplicate cultures within three inocula,
    extractable iron fraction, separate acid challenge and significance discrepancies
    remain explicit.
  accessed_at: '2026-12-12T22:39:26Z'
  support: supports
  snapshot_sha256: 5eac856b9666bc1ae13d84efbf71d8f7dd0e42c8f1cc899876104b7153a85b57
- evidence_id: E12
  kind: record_content
  reference: curation/causal_graphs/rock.yaml
  locator: Whole maintained five-node rock experiment, unchanged
  summary: The same Napieralski experiment already supports a prepared-rock owner.
    The new proposal retains its measured-response limits and expressly disclaims
    independent replication.
  accessed_at: '2026-12-12T22:39:26Z'
  support: supports
  snapshot_sha256: f09a85a8d12b65d6a8a248dcbebf586a05b482b3ec8f4611e42f987a6fd3f930
- evidence_id: E13
  kind: record_content
  reference: curation/causal_graphs/saprolite_bedrock_interface.yaml
  locator: Whole maintained six-node interface experiment, unchanged
  summary: The same natural inocula support a separate interface owner. The regolith
    example neither merges these identities nor counts repeated placement as a separate
    study.
  accessed_at: '2026-12-12T22:39:26Z'
  support: supports
  snapshot_sha256: 1e860c5a231f516fa0b5740119a579e56575886da1b1550c26567d16950e81e7
assessments:
- assessment_id: A1
  area: identity
  topic: Layer and material remain distinct
  outcome: supported
  target_ids:
  - ENVO:01000747
  evidence_ids:
  - E1
  - E2
  - E4
  - E8
  - E10
  - E11
  summary: The existing regolith identity and solid-layer parent are retained. The
    first experiment uses a saprolitic component under explicitly cited geological
    usage; the second source directly describes its field profile as regolith. Neither
    sample context is an equivalent label or new subclass relation for the entire
    owner.
- assessment_id: A2
  area: graph
  topic: Two distinct experimental contexts
  outcome: supported
  target_ids:
  - ENVO:01000747
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E10
  - E11
  - E12
  - E13
  summary: The first graph preserves organic-amendment responses in sampled saprolite.
    The second separates regolith inoculum provenance, fresh quartz-diorite culture
    substrate, the dilute-HCl iron ratio and later nitric-acid extraction. Neither
    establishes whole-layer rates, a unique microbial mediator, Cyc2-specific causality
    or independent replication across graph placements.
- assessment_id: A3
  area: provenance
  topic: Source channels and reuse limits
  outcome: concern
  target_ids:
  - ENVO:01000747
  evidence_ids:
  - E2
  - E5
  - E8
  - E9
  summary: 'Frozen classification and triad counts remain unreconciled. The current
    public export contains six exact-node BioSamples under the same regolith path,
    with six projects in Gs0128736: three field-source entries and three smectite/diorite
    enrichments. The export has no publication identifier or accession in those selected
    project fields. This establishes a current source observation, not historical
    membership or a link to the Tontouta experiment. The separate saprolite owner
    cites that same Tontouta experiment.'
- assessment_id: A4
  area: graph
  topic: Ion-specific outcomes and source statistics
  outcome: supported
  target_ids:
  - ENVO:01000747
  evidence_ids:
  - E10
  - E11
  summary: The post-incubation acid assay yielded more calcium and magnesium but less
    potassium; sodium and incubation-water major cations did not show significant
    increases. Calcium and potassium text/figure significance thresholds differ and
    remain recorded. Six biotic cultures are nested duplicates of three inocula, and
    the ten unoxidized observations pool time-zero and abiotic endpoints; these are
    not independent field replicates.
findings:
- finding_id: F1
  issue_key: envo-01000747-saprolitic-component-assay-unrepresented
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The bounded component experiment is not represented
  description: The first three-node, two-edge component graph remains unapplied within
    the two-experiment proposal. Its geological relevance is a curator inference combining
    regolith-profile usage with the Tontouta sampled-saprolite provenance. It must
    remain a component-level laboratory example.
  target_ids:
  - ENVO:01000747
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Proposed authoritative graph overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Goal-specific enrichment gap; a scoped example does not establish
    comprehensive scientific coverage of the habitat.
- finding_id: F2
  issue_key: envo-01000747-interface-inoculum-assay-unrepresented
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The regolith-inoculum experiment is not represented
  description: The second six-node, five-edge private graph is supported as an inoculum-source
    example. Its habitat edge records sampling provenance; the experimental culture
    used fresh ground rock and a separate later acid assay. It remains unapplied and
    does not establish whole-layer weathering.
  target_ids:
  - ENVO:01000747
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E6
  - E10
  - E11
  - E12
  - E13
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Proposed authoritative graph overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Distinct goal-specific enrichment gap; repeated source placement
    is not an additional independent study.
actions:
- action_id: R1
  description: Integrate both exact reviewed experimental graphs through the regolith
    overlay and native provenance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:01000747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Proposed authoritative graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck captured inputs and the complete two-graph candidate/projection against
    the execution revision.
  - Preserve all non-graph fields, the component versus inoculum contexts, distinct
    experimental preparations and shared-study limits.
  - Append actual graph-addition events for both graphs and native session history;
    force and inspect the canary, regenerate without pruning and render.
  - Run required schema, evidence, ontology-label, reproduction and quality gates;
    save an applied follow-up retaining any unresolved source-membership limits.
limitations:
- Partial same-agent review; no independent scientific review or whole-habitat acceptance.
- The Amir2003 original experimental article was read through author-uploaded extracted
  text, including the selected table. No table pixels were inspected for that experiment
  and no new original file was acquired.
- The geological sources support contextual inclusion only. Model equations, full
  model validation and publication illustrations were not audited. The Phillips screenshot
  request failed without usable pixels.
- The selected carbon source is the reported cellulose/pectin/starch mixture. Its
  approximate total percentage is not reinterpreted as pure elemental carbon, and
  the intervention does not isolate microbial mediation.
- There are three laboratory jars per treatment from one prepared saprolite source,
  not three independent field sites. The reported significance-letter comparison does
  not supply an exact P value, uncertainty or a named statistical test.
- The maintained regolith record has no taxa, environmental parameter ranges, host
  identity or merged non-GOLD source attestations requiring invented additions. Current
  GOLD node-matched BioSamples, their projects and linked study were inspected; no
  historical-count reconciliation or independent accession verification was performed.
- Both new context catalog lists returned empty successful objects; both get commands
  exited1 generically. No failure cause, local import or shared publication is inferred.
  Old Amir acquisition routes were not retried.
- This candidate is outside the twenty-four-owner application plan and does not alter
  the separate saprolite overlay. No maintained event, session history, record, overlay
  or review was written.
- The six selected GOLD samples, projects and study and their original workbook remain
  local under the user instruction. No upload or external source mutation occurred.
- Napieralski2019 was reused from a validated local PNAS-license original; Figures1/2/7
  were freshly inspected. The selected Methods and Results were read from original
  HTML, but complete supplementary data, all other figures, full bibliography and
  independent sample accession identities were not audited. No acquisition, library
  retry or upload occurred.
- The whole-inoculum treatment does not isolate protein-specific causality or exclusively
  iron-driven mediation. A mechanistic interpretation of structural mineral change
  is kept separate from measured iron-pool and ion-extraction outcomes. No exact UniProtKB
  examples are inferred from genomic homology.
- The two experiments also occur under other habitat owners. This adds contextual
  coverage to regolith without adding independent experiments to the evidence base.
  The proposal is outside the unchanged twenty-four-owner application plan.
links:
- .temp/soil-causal-20261210/regolith-two-experiments-projection-proof.json
- .temp/soil-causal-20261210/regolith-two-experiments-candidate-preparation.json
- .temp/soil-causal-20261210/regolith-component-source-reading.json
- .temp/soil-causal-20261210/regolith-napieralski-source-reading.json
- .temp/soil-causal-20261210/regolith-public-gold-selected.json
```
