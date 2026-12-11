# Moraine: landform parent and soil-component amendment response

- Review: 20261211T223954Z-moraine-parent-soil-component-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T22:30:53.902239Z
- Finished UTC: 2026-12-11T22:39:54Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The maintained moraine record incorrectly inherits a glacial-soil material parent. A private guarded exclusion preserves the landform identity and independent parent. A separate scoped graph represents the combined nutrient amendment response in experimentally processed moraine soil; neither change is applied yet.

## Scope And Provenance

Whole maintained record and contextual parent, exact source and ontology rows, selected original experimental Methods and Results, original Figure 2a, and the complete private projection.

Selection: One graphless owner in the frozen soil-source routes; its resolved identity is a moraine landform.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b72eb9bb96f015426d9653a915ed411143dc3621.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000177 | data/habitats/terrestrial/moraine.yaml | generated | moraine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Candidate closed-schema validation | passed | True | ENVO:00000177 | Terminal exit 0 retained in the session; log SHA256 09c5a50aa6bc05ccb757c9c30fb2cf967e1b6501c9954806b2761519143aecf8 |
| Maintained record and private projection strict validation | passed | True | ENVO:00000177 | Two records and zero errors; terminal log SHA256 34419ee3c0eb4e474aee9cdf97624e9a727a20fdd31b7eb54e076ad8c9f8f446 |
| Complete private concept conservation | passed | True | ENVO:00000177 | Exactly one guarded parent row and one graph; 3217 unrelated complete concepts unchanged. Actual graph events and maintained application are absent. |
| Applied full repository gates | skipped | True | ENVO:00000177 | No maintained moraine application exists. Current full QC concerns the preceding 30-record batch and does not certify this private proposal. |

## Scientific And Domain Assessments

### Landform identity and exact source-parent scope

identity: concern. Targets: ENVO:00000177.

The original identity and deliberately CLOSE mapping remain defensible. Remove the material-class context parent without changing source counts, synonyms or the independent surface-landform parent.

### Experimental nutrient response in the sampled soil component

graph: supported. Targets: ENVO:00000177.

The combined amendment versus water-control contrast supports increased measured respiration in site E soil. The habitat edge records experimental context, not a causal effect of landform identity. No population growth, priming, specific taxon or enzyme mediation is inferred.

### Bounded projection and committed-input continuity

provenance: supported. Targets: ENVO:00000177.

One guarded row and a three-node, two-edge graph affect one concept. All other complete concepts remain unchanged, and the historical proof inputs exactly match the current inspection. Actual curation events and application gates remain pending.

## Findings

### F1: Moraine landform inherits a glacial-soil material parent

major / open / confirmed; issue key: moraine-landform-glacial-soil-context-parent.

The GOLD hierarchy contributes habitatmech:GOLD.72c624d166, whose maintained meaning is glacial soil. A moraine landform is not a subtype of that soil material. Suppress only the exact contextual source-path contribution; retain ENVO:01001884 and the CLOSE source mapping.

## Recommended Actions And Acceptance Checks

### A1

Apply the guarded context-parent exclusion and scoped experimental overlay after batch integration proof.

- Keep ENVO:00000177, canonical label, definition, CLOSE mapping, related source alias and one ORGANISM observation unchanged.
- Exclude only the reviewed GOLD parent contribution; retain ENVO:01001884.
- Append actual curation and history events; inspect a forced canary and all changed generated content.
- Pass causal, strict, evidence, history, label, reproduction and full QC checks; save an applied assessment before resolving the finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/moraine.yaml; Whole maintained moraine and glacial-soil parent; exact GOLD path, decision and ontology rows | supports | Moraine retains ENVO landform identity, CLOSE source mapping, a RELATED source alias and one ORGANISM observation. The additional GOLD parent denotes glacial soil material; the independent ontology parent is surface landform. |
| E2 | https://polarresearch.net/index.php/polar/article/view/2003; Primary publisher bibliographic identity and DOI redirect | supports | The DOI printed in the inspected PDF resolves to the publisher page that lists DOI 10.3402/polar.v26i1.6201 with matching authors, title, year, volume and pages. |
| E3 | https://doi.org/10.3402/polar.v26i1.6201; Original Methods pages 23–25; Results pages 25–27; visually inspected Figure 2a on page 26 | supports | At newly deglaciated moraine site E, combined glucose and ammonium nitrate amendment increased measured soil respiration after day 5 relative to the water control. Single amendments were not significant, and total PLFA did not differ significantly. The graph uses only the soil component and this combined treatment contrast. |
| E4 | src/habitatmech/seed.py; Private one-row and one-overlay projection with complete concept comparison | supports | The projection changes the guarded context-parent contribution and adds the scoped graph. All 3217 unrelated complete concepts are unchanged. Identity, source observation, mapping status and existing history are retained. |
| E5 | scripts/record_review.py; Native input inspection on the committed redirect revision | supports | All 23 scientific inputs are unchanged from the private proof at 41f29467e720f9b0500787a25ea6138f7ff4117e to the inspected revision b72eb9bb96f015426d9653a915ed411143dc3621. Only redirect outputs were committed between them. |

## Limits And Additional Notes

- Private preparation only. The maintained finding remains open; no applied curation or whole-goal completion is claimed.
- Same-agent review and selected experimental reading, not independent peer review or raw-data statistical reanalysis.
- The original GOLD organism membership is not reconstructed, and the experimental source is not substituted for the one source assertion.
- Only site E explicitly described as newly deglaciated moraine is represented. Site L and other successional stages are excluded.
- Five treatment subsamples are laboratory replicates; they are not independent moraine sites.
- The assay measured unpartitioned CO2 emission from processed mineral soil. It does not establish native-carbon priming, biomass increase, field emissions or taxon-specific mediation.
- Nonsignificant single amendments do not establish absence of an effect. The measured combined response is not treated as proof of a specific biochemical limitation mechanism.
- The inspected local PDF matches the existing catalog object. A failed fresh library retrieval does not establish new acquisition or publication, and rights status is unchanged.
- The graph is a bounded experimental example, not an exhaustive mechanism model for every moraine.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T223954Z-moraine-parent-soil-component-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Moraine: landform parent and soil-component amendment response'
started_at: '2026-12-11T22:30:53.902239Z'
finished_at: '2026-12-11T22:39:54Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent record, original evidence and private projection
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The maintained moraine record incorrectly inherits a glacial-soil material
  parent. A private guarded exclusion preserves the landform identity and independent
  parent. A separate scoped graph represents the combined nutrient amendment response
  in experimentally processed moraine soil; neither change is applied yet.
source:
  git_revision: b72eb9bb96f015426d9653a915ed411143dc3621
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 27ceb623659c465cf5d03d2340d91ef04ce212bde559e8d885716fec652fa93b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: b520f36558a8f6de1e589d29b682b701cf1cf3e9a4af36eef59685d5e1ba113e
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: fa95313c8cfb01f7d6e8f527b16105585723ee261820d0a956024633472df8b4
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 97ad861617bf3f1f0da3caf08b5ac0229990535c8119f08adf90eda23123b87d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/glacier__8fd0a16a.yaml
    sha256: b4565443ebe27fb93f9865704343658d1804678a2cc762bf68c3115673f4566e
    role: context
  - path: data/habitats/terrestrial/moraine.yaml
    sha256: d5ce36e7ac9de7591c7f544c6110130dbe01da8faf223c5f5cc9b2c73caafaab
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000177
  path: data/habitats/terrestrial/moraine.yaml
  label: moraine
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept grounding decision
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded GOLD context-parent exclusion to add
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Source identity, path and counted observations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Moraine identity and canonical label
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Independent broader landform parent
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/moraine.yaml
    role: Native experimental graph overlay to create
scope:
  description: Whole maintained record and contextual parent, exact source and ontology
    rows, selected original experimental Methods and Results, original Figure 2a,
    and the complete private projection.
  selection: One graphless owner in the frozen soil-source routes; its resolved identity
    is a moraine landform.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000177
  exclusions:
  - target: Other glacial habitats, the separate site L, taxa and specific enzymes
    reason: The soil experiment does not establish these identities or mechanisms,
      and their records are unchanged.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/moraine.yaml
  locator: Whole maintained moraine and glacial-soil parent; exact GOLD path, decision
    and ontology rows
  summary: Moraine retains ENVO landform identity, CLOSE source mapping, a RELATED
    source alias and one ORGANISM observation. The additional GOLD parent denotes
    glacial soil material; the independent ontology parent is surface landform.
  accessed_at: '2026-12-11T22:39:54Z'
  support: supports
  snapshot_sha256: 352b6c6538f6ba54a8b9e27e01d72932bc61760e8c4a7b9080501a07446b40f6
- evidence_id: E2
  kind: primary_source
  reference: https://polarresearch.net/index.php/polar/article/view/2003
  locator: Primary publisher bibliographic identity and DOI redirect
  summary: The DOI printed in the inspected PDF resolves to the publisher page that
    lists DOI 10.3402/polar.v26i1.6201 with matching authors, title, year, volume
    and pages.
  accessed_at: '2026-12-11T22:39:54Z'
  support: supports
  snapshot_sha256: e7628e2ca798eea7940de3dd4ff077af41d6533e8dc92b61b2bf71645d32f52a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3402/polar.v26i1.6201
  locator: Original Methods pages 23–25; Results pages 25–27; visually inspected Figure
    2a on page 26
  summary: At newly deglaciated moraine site E, combined glucose and ammonium nitrate
    amendment increased measured soil respiration after day 5 relative to the water
    control. Single amendments were not significant, and total PLFA did not differ
    significantly. The graph uses only the soil component and this combined treatment
    contrast.
  accessed_at: '2026-12-11T22:39:54Z'
  support: supports
  snapshot_sha256: 2236e8994b6c33862e1488412c707c4fe1dd4852cac0899d55533cec84d487e4
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private one-row and one-overlay projection with complete concept comparison
  summary: The projection changes the guarded context-parent contribution and adds
    the scoped graph. All 3217 unrelated complete concepts are unchanged. Identity,
    source observation, mapping status and existing history are retained.
  accessed_at: '2026-12-11T22:39:54Z'
  support: supports
  snapshot_sha256: 74841ba51bb6ce7aed099b5f2fcceb1dd66f390279424325695192db7e7cfea1
- evidence_id: E5
  kind: validation
  reference: scripts/record_review.py
  locator: Native input inspection on the committed redirect revision
  summary: All 23 scientific inputs are unchanged from the private proof at 41f29467e720f9b0500787a25ea6138f7ff4117e
    to the inspected revision b72eb9bb96f015426d9653a915ed411143dc3621. Only redirect
    outputs were committed between them.
  accessed_at: '2026-12-11T22:39:54Z'
  support: supports
  snapshot_sha256: 8bd971c8edfea66c0d046d8d0f99635f1b6ceedd0a3662be99a6ca5118b9086f
checks:
- check_id: C1
  name: Candidate closed-schema validation
  command: just validate-causal .temp/soil-causal-20261210/moraine-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000177
  summary: Terminal exit 0 retained in the session; log SHA256 09c5a50aa6bc05ccb757c9c30fb2cf967e1b6501c9954806b2761519143aecf8
- check_id: C2
  name: Maintained record and private projection strict validation
  command: just validate-strict data/habitats/terrestrial/moraine.yaml .temp/soil-causal-20261210/moraine-proof/moraine.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000177
  summary: Two records and zero errors; terminal log SHA256 34419ee3c0eb4e474aee9cdf97624e9a727a20fdd31b7eb54e076ad8c9f8f446
- check_id: C3
  name: Complete private concept conservation
  command: uv run python .temp/soil-causal-20261210/prepare_and_prove_moraine.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000177
  summary: Exactly one guarded parent row and one graph; 3217 unrelated complete concepts
    unchanged. Actual graph events and maintained application are absent.
- check_id: C4
  name: Applied full repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000177
  summary: No maintained moraine application exists. Current full QC concerns the
    preceding 30-record batch and does not certify this private proposal.
findings:
- finding_id: F1
  issue_key: moraine-landform-glacial-soil-context-parent
  category: grounding
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Moraine landform inherits a glacial-soil material parent
  description: The GOLD hierarchy contributes habitatmech:GOLD.72c624d166, whose maintained
    meaning is glacial soil. A moraine landform is not a subtype of that soil material.
    Suppress only the exact contextual source-path contribution; retain ENVO:01001884
    and the CLOSE source mapping.
  target_ids:
  - ENVO:00000177
  field_paths:
  - parent_habitats
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded GOLD source-path context-parent contribution
  evidence_ids:
  - E1
  - E4
  rule_id: 'docs/CURATION.md: strictly broader parent_habitats'
  normalization_reason: A confirmed hierarchy scope error materially misclassifies
    the habitat; it does not invalidate the independently grounded moraine identity.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2472
assessments:
- assessment_id: A1
  area: identity
  topic: Landform identity and exact source-parent scope
  outcome: concern
  target_ids:
  - ENVO:00000177
  evidence_ids:
  - E1
  - E4
  summary: The original identity and deliberately CLOSE mapping remain defensible.
    Remove the material-class context parent without changing source counts, synonyms
    or the independent surface-landform parent.
- assessment_id: A2
  area: graph
  topic: Experimental nutrient response in the sampled soil component
  outcome: supported
  target_ids:
  - ENVO:00000177
  evidence_ids:
  - E2
  - E3
  summary: The combined amendment versus water-control contrast supports increased
    measured respiration in site E soil. The habitat edge records experimental context,
    not a causal effect of landform identity. No population growth, priming, specific
    taxon or enzyme mediation is inferred.
- assessment_id: A3
  area: provenance
  topic: Bounded projection and committed-input continuity
  outcome: supported
  target_ids:
  - ENVO:00000177
  evidence_ids:
  - E1
  - E4
  - E5
  summary: One guarded row and a three-node, two-edge graph affect one concept. All
    other complete concepts remain unchanged, and the historical proof inputs exactly
    match the current inspection. Actual curation events and application gates remain
    pending.
actions:
- action_id: A1
  description: Apply the guarded context-parent exclusion and scoped experimental
    overlay after batch integration proof.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded GOLD source-path context-parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/moraine.yaml
    role: Native experimental graph overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Keep ENVO:00000177, canonical label, definition, CLOSE mapping, related source
    alias and one ORGANISM observation unchanged.
  - Exclude only the reviewed GOLD parent contribution; retain ENVO:01001884.
  - Append actual curation and history events; inspect a forced canary and all changed
    generated content.
  - Pass causal, strict, evidence, history, label, reproduction and full QC checks;
    save an applied assessment before resolving the finding.
limitations:
- Private preparation only. The maintained finding remains open; no applied curation
  or whole-goal completion is claimed.
- Same-agent review and selected experimental reading, not independent peer review
  or raw-data statistical reanalysis.
- The original GOLD organism membership is not reconstructed, and the experimental
  source is not substituted for the one source assertion.
- Only site E explicitly described as newly deglaciated moraine is represented. Site
  L and other successional stages are excluded.
- Five treatment subsamples are laboratory replicates; they are not independent moraine
  sites.
- The assay measured unpartitioned CO2 emission from processed mineral soil. It does
  not establish native-carbon priming, biomass increase, field emissions or taxon-specific
  mediation.
- Nonsignificant single amendments do not establish absence of an effect. The measured
  combined response is not treated as proof of a specific biochemical limitation mechanism.
- The inspected local PDF matches the existing catalog object. A failed fresh library
  retrieval does not establish new acquisition or publication, and rights status is
  unchanged.
- The graph is a bounded experimental example, not an exhaustive mechanism model for
  every moraine.
links:
- https://doi.org/10.3402/polar.v26i1.6201
- https://polarresearch.net/index.php/polar/article/view/2003
- https://github.com/CultureBotAI/HabitatMech/issues/2472
related_reviews: []
```
