# Culture readouts: strain objects preserve biomass and turbidity scope

- Review: 20261215T005000Z-culture-readout-strain-proposals-current
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T00:49:33Z
- Finished UTC: 2026-12-15T00:50:00Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two privately validated graph repairs name the assayed strains and retain biomass or OD600 as explicit culture responses. Neither measurement is promoted to growth rate or direct cell abundance. Both representation findings remain open until application.

## Scope And Provenance

Complete current and projected records, selected original assay text, two original figures, current catalog identity and the native node-type contract.

Selection: The two unresolved whole-culture QUALITY objects from the d44 representation census.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 6d47fa30ca8e3b4e8e4b3333991cbc85555a4d43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000169 | data/habitats/terrestrial/canyon.yaml | generated | canyon |
| ENVO:00000126 | data/habitats/terrestrial/sulfur_spring.yaml | generated | sulfur spring |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| ENVO:00000169 overlay | passed | True | ENVO:00000169 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete log was read. |
| ENVO:00000169 strict | passed | True | ENVO:00000169 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete log was read. |
| ENVO:00000126 overlay | passed | True | ENVO:00000126 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete log was read. |
| ENVO:00000126 strict | passed | True | ENVO:00000126 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete log was read. |
| Applied acceptance | unavailable | True | ENVO:00000169, ENVO:00000126 | Earlier batch acceptance and its saved follow-up are available. Application of these two repairs, actual revision events and histories, regeneration, required gates and linked applied review remain pending. |
| Current input and proposal correspondence | passed | True | ENVO:00000169, ENVO:00000126 | Actual completed input comparison passed. The entire intervening table diff was read and its disjoint owner scope reassessed. All target and proposal bytes match the prior inspected observations. |

## Scientific And Domain Assessments

### Native representation fit

graph: supported. Targets: ENVO:00000169, ENVO:00000126.

Strain entities fit TAXON. The response predicates specify the measured property of their cultures, avoiding both cellular-component QUALITY and unsupported process substitution. All stable IDs remain intact.

### Canyon culture biomass scope

graph: supported. Targets: ENVO:00000169.

The source supports the reported day-35 dry-mass-equivalent comparison for UTEX B 1581 cultures. Xenic status is explicit and no pure-organism biomass, field productivity or UTEX 2349 response is inferred.

### Sulfur-spring optical endpoint

graph: supported. Targets: ENVO:00000126.

The response remains measured culture OD600 at sampled days 2-5. The stated headspace treatment does not establish dissolved oxygen, cell counts, carbon fixation or an enzyme mechanism.

### Preservation and finding lineage

provenance: supported. Targets: ENVO:00000169, ENVO:00000126.

Only the graph representation changes in the complete native projection. Existing source associations, history, annotations, hierarchy, mapping status and all other owners remain unchanged. The existing pending issue keys are reused and no finding is resolved.

### Maintained application

completeness: concern. Targets: ENVO:00000169, ENVO:00000126.

Two revision events and two native session histories are required after predecessor acceptance. The private proposal is not current corpus content.

### Current source and retained evidence scope

provenance: supported. Targets: ENVO:00000169, ENVO:00000126.

Current committed input bytes and original proposal proof hashes are verified. The inspected intervening table rows do not alter this owner or its proposed mechanism. Earlier source-reading limits remain in force; application remains pending.

## Findings

### F1: canyon: culture readout requires an appropriate object

minor / open / confirmed; issue key: envo-00000169-quality-endpoint-representation.

The maintained QUALITY object denotes a whole-culture measurement. A validated private proposal names the assayed strain as TAXON and makes the measured quantity explicit in the response predicate. The repair remains unapplied; no process-rate inference is needed.

### F2: sulfur spring: culture readout requires an appropriate object

minor / open / confirmed; issue key: envo-00000126-quality-endpoint-representation.

The maintained QUALITY object denotes a whole-culture measurement. A validated private proposal names the assayed strain as TAXON and makes the measured quantity explicit in the response predicate. The repair remains unapplied; no process-rate inference is needed.

## Recommended Actions And Acceptance Checks

### A1

Apply the source-scoped strain-object repair for canyon.

- Preserve this issue key and the exact saved fixed68 predecessor linked in this observation; verify native finding heads before application.
- Retain all graph, node and edge IDs and original evidence. Keep the culture quantity explicit in the response predicate.
- Append one actual REVISE_CAUSAL_GRAPH event and one native session history; inspect the forced canary.
- Regenerate corpus and site; inspect rendered readout and strain labels; pass required gates.
- Resolve only the representation finding after accepted application; do not close unrelated synonym or evidence concerns.

### A2

Apply the source-scoped strain-object repair for sulfur spring.

- Preserve this issue key and the exact saved fixed68 predecessor linked in this observation; verify native finding heads before application.
- Retain all graph, node and edge IDs and original evidence. Keep the culture quantity explicit in the response predicate.
- Append one actual REVISE_CAUSAL_GRAPH event and one native session history; inspect the forced canary.
- Regenerate corpus and site; inspect rendered readout and strain labels; pass required gates.
- Resolve only the representation finding after accepted application; do not close unrelated synonym or evidence concerns.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/culture-readout-repairs-d44/capture.json; Complete current records and authoritative overlays | supports | Canyon and sulfur-spring graphs currently type whole-culture biomass or OD600 as QUALITY. The full records were read, including histories, synonyms, parents and PREGO associations. This follow-up is bounded to representation, not renewed biological verification of every association. |
| E2 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum QUALITY and TAXON | supports | QUALITY means an attribute of a cellular component; TAXON denotes an organism or clade. The proposed objects name the exact assayed strains, while measured culture properties remain in explicit response predicates and descriptions. |
| E3 | DOI:10.18453/rosdok_id00000307; Kacan thesis: printed pages 9, 12, 21 and 33; Figure 17; fresh original PDF pages 15, 18, 27 and 39 | supports | The source identifies UTEX B 1581, its culture conditions and the day-35 biomass-equivalent comparison. The 25 C measurement exceeds the 30 C measurement; the chosen endpoint remains separate from cell counts, specific growth rate and fitted carrying capacity. |
| E4 | https://utex.org/products/utex-b-1581; Fresh catalog identity, condition and origin | supports | UTEX identifies Scytonema hofmanni 1581, xenic condition and Watkins Glen rocks on the Gorge trail. UTEX 2349 is listed as a relative, not established as the assayed accession. |
| E5 | http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874; Alibaglouei 2024 MS thesis: Methods 2.1, Results 3.2, Figure 2; original PDF pages 11-12 and 21-23 | supports | R3 culture OD600 is higher at 21 percent headspace oxygen than at 5 or 10 percent on sampled days 2-5. The caption specifies triplicates with an undefined deviation measure. The graph does not infer a formal statistical test, cell abundance, sulfur flux or carbon fixation. |
| E6 | .temp/soil-causal-20261210/culture-readout-repairs-d44/source-reading.json; Hash-verified original theses, relevant text and figure pixels | supports | Fresh text readings and visual checks of Kacan Figure 17 and Alibaglouei Figure 2 support the bounded readouts and strain identities. Original files remain local; no new acquisition or publication was attempted. |
| E7 | .temp/soil-causal-20261210/culture-readout-repairs-d44/terminal.json; Native complete-corpus projection and four actual checks | supports | Both candidate overlays and both projected records passed their checks. Only selected graph representations change; all 3216 other complete concepts are identical. Complete projected records, semantic diffs and check logs were read. |
| X1 | .temp/soil-causal-20261210/next13-input-refresh-6d47.json; Current committed input comparison and retained prior reading hashes | supports | The complete intervening table diff changes uranium-soil definition/support, chimney category context, and speleothem/mud-volcano parent contributions. These are disjoint from all thirteen selected owners and their contributing source mints. The eight draft targets, overlays, inventories, ontology slices, schema and generator inputs retain the inspected bytes. No scientific proposal change is needed; the new captures may use the current committed tables with this explicit reassessment. Original literature-access times, experimental scope and proposal proof hashes are retained; no source was newly acquired or shared. |
| X2 | reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml; Accepted preceding batch and full-QC evidence | supports | The preceding 17-owner batch is accepted on c7b8acbd1c338f5733c0cacd8623af065018be46 and its saved scientific follow-up is committed. This is prerequisite context, not acceptance of this unapplied proposal. |
| X3 | reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml; Exact open predecessor finding identities in previous_occurrences | supports | The referenced findings remain open in the saved 68-owner follow-up. This proposal retains their stable issue keys and all affected targets. Other findings from that review keep their existing dispositions. |

## Limits And Additional Notes

- Same-agent bounded representation review; no independent approval or goal completion claim.
- Original theses remain local. Only the named assay sections and figures received renewed inspection.
- No fresh taxon CURIE or protein example is assigned; strain labels retain primary-source identity.
- This observation retains the exact saved predecessor findings F166 and F171 from 20261214T102127Z-sixty-eight-habitats-applied-followup. Both remain open until accepted application.
- Canyon synonym-source collisions and all unrelated prior findings retain their existing disposition.
- This is a current-source reassessment using the retained, hash-verified complete proposal readings. It is not a fresh independent literature review, new experiment or applied curation acceptance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T005000Z-culture-readout-strain-proposals-current
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Culture readouts: strain objects preserve biomass and turbidity scope'
started_at: '2026-12-15T00:49:33Z'
finished_at: '2026-12-15T00:50:00Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent renewed source reading, figure inspection and separate
    complete projection assessment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
scientific_review: true
verdict: needs_curation
source:
  git_revision: 6d47fa30ca8e3b4e8e4b3333991cbc85555a4d43
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/canyon.yaml
    sha256: 934ac7dba4e23686ee39530cdfced181d10ff06d4054450a6342be332bc70c75
    role: context
  - path: curation/causal_graphs/sulfur_spring.yaml
    sha256: 3fb0df6928a8a83bd53824b4fa392eb0481a13f632c30cb51c04be434664b729
    role: context
  - path: data/habitats/terrestrial/canyon.yaml
    sha256: 55567655539a0b09d696561acaf7ecebf296c7f3f424baf973d11428581cdaaf
    role: target
  - path: data/habitats/terrestrial/sulfur_spring.yaml
    sha256: bb297285e00c726683c80fa830864d5ef2fa3aaa468642ad5c6b0bebf349d664
    role: target
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
    sha256: 0fe2762db44b2455d69ec7bd158b46b8b86b7e3889c39fe4692d36da3fd6d2c2
    role: context
  - path: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
    sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000169
  path: data/habitats/terrestrial/canyon.yaml
  label: canyon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/canyon.yaml
    role: Authoritative causal graph overlay
- target_id: ENVO:00000126
  path: data/habitats/terrestrial/sulfur_spring.yaml
  label: sulfur spring
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sulfur_spring.yaml
    role: Authoritative causal graph overlay
summary: Two privately validated graph repairs name the assayed strains and retain
  biomass or OD600 as explicit culture responses. Neither measurement is promoted
  to growth rate or direct cell abundance. Both representation findings remain open
  until application.
scope:
  description: Complete current and projected records, selected original assay text,
    two original figures, current catalog identity and the native node-type contract.
  selection: The two unresolved whole-culture QUALITY objects from the d44 representation
    census.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - ENVO:00000169
  - ENVO:00000126
  exclusions:
  - target: Whole-record biological re-audit and all prior curation findings
    reason: This follow-up is limited to two object types and their exact assay response
      predicates.
  - target: Growth-rate, direct abundance or field-process claims
    reason: The selected comparisons are culture biomass equivalents and optical density.
checks:
- check_id: C1
  name: ENVO:00000169 overlay
  command: just validate-causal .temp/soil-causal-20261210/culture-readout-repairs-d44/overlays/canyon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E7
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete log was read.'
- check_id: C2
  name: ENVO:00000169 strict
  command: just validate-strict .temp/soil-causal-20261210/culture-readout-repairs-d44/records/canyon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E7
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete log was read.'
- check_id: C3
  name: ENVO:00000126 overlay
  command: just validate-causal .temp/soil-causal-20261210/culture-readout-repairs-d44/overlays/sulfur_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E7
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete log was read.'
- check_id: C4
  name: ENVO:00000126 strict
  command: just validate-strict .temp/soil-causal-20261210/culture-readout-repairs-d44/records/sulfur_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E7
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete log was read.'
- check_id: C5
  name: Applied acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000169
  - ENVO:00000126
  summary: Earlier batch acceptance and its saved follow-up are available. Application
    of these two repairs, actual revision events and histories, regeneration, required
    gates and linked applied review remain pending.
- check_id: C99
  name: Current input and proposal correspondence
  command: uv run python .temp/soil-causal-20261210/refresh_next13_review_inputs_6d47.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  - ENVO:00000126
  evidence_ids:
  - X1
  summary: Actual completed input comparison passed. The entire intervening table
    diff was read and its disjoint owner scope reassessed. All target and proposal
    bytes match the prior inspected observations.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/culture-readout-repairs-d44/capture.json
  locator: Complete current records and authoritative overlays
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: Canyon and sulfur-spring graphs currently type whole-culture biomass or
    OD600 as QUALITY. The full records were read, including histories, synonyms, parents
    and PREGO associations. This follow-up is bounded to representation, not renewed
    biological verification of every association.
  snapshot_sha256: 71bd7064402b6828b79a92a9c152ff29d72c1f4b980726c349f56afefd237e68
- evidence_id: E2
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum QUALITY and TAXON
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: QUALITY means an attribute of a cellular component; TAXON denotes an organism
    or clade. The proposed objects name the exact assayed strains, while measured
    culture properties remain in explicit response predicates and descriptions.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.18453/rosdok_id00000307
  locator: 'Kacan thesis: printed pages 9, 12, 21 and 33; Figure 17; fresh original
    PDF pages 15, 18, 27 and 39'
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: The source identifies UTEX B 1581, its culture conditions and the day-35
    biomass-equivalent comparison. The 25 C measurement exceeds the 30 C measurement;
    the chosen endpoint remains separate from cell counts, specific growth rate and
    fitted carrying capacity.
- evidence_id: E4
  kind: authority
  reference: https://utex.org/products/utex-b-1581
  locator: Fresh catalog identity, condition and origin
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: UTEX identifies Scytonema hofmanni 1581, xenic condition and Watkins Glen
    rocks on the Gorge trail. UTEX 2349 is listed as a relative, not established as
    the assayed accession.
- evidence_id: E5
  kind: primary_source
  reference: http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874
  locator: 'Alibaglouei 2024 MS thesis: Methods 2.1, Results 3.2, Figure 2; original
    PDF pages 11-12 and 21-23'
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: R3 culture OD600 is higher at 21 percent headspace oxygen than at 5 or
    10 percent on sampled days 2-5. The caption specifies triplicates with an undefined
    deviation measure. The graph does not infer a formal statistical test, cell abundance,
    sulfur flux or carbon fixation.
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/culture-readout-repairs-d44/source-reading.json
  locator: Hash-verified original theses, relevant text and figure pixels
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: Fresh text readings and visual checks of Kacan Figure 17 and Alibaglouei
    Figure 2 support the bounded readouts and strain identities. Original files remain
    local; no new acquisition or publication was attempted.
  snapshot_sha256: 6fe2f71c31ee59b2b9230e28f14874c6db73f549f4306b287259d688299b543e
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/culture-readout-repairs-d44/terminal.json
  locator: Native complete-corpus projection and four actual checks
  accessed_at: '2026-12-14T07:19:09Z'
  support: supports
  summary: Both candidate overlays and both projected records passed their checks.
    Only selected graph representations change; all 3216 other complete concepts are
    identical. Complete projected records, semantic diffs and check logs were read.
  snapshot_sha256: 3e3154c0f76091fd22682aa5592b8fefa2c337b2fe68f9d35bfd056d24a39ce5
- evidence_id: X1
  kind: validation
  reference: .temp/soil-causal-20261210/next13-input-refresh-6d47.json
  locator: Current committed input comparison and retained prior reading hashes
  summary: The complete intervening table diff changes uranium-soil definition/support,
    chimney category context, and speleothem/mud-volcano parent contributions. These
    are disjoint from all thirteen selected owners and their contributing source mints.
    The eight draft targets, overlays, inventories, ontology slices, schema and generator
    inputs retain the inspected bytes. No scientific proposal change is needed; the
    new captures may use the current committed tables with this explicit reassessment.
    Original literature-access times, experimental scope and proposal proof hashes
    are retained; no source was newly acquired or shared.
  accessed_at: '2026-12-15T00:49:33Z'
  support: supports
  snapshot_sha256: 5a32a7079fbf91f4e10dcdbb1b7a7461c7cb348603f93dc9d830e11490e25ba1
- evidence_id: X2
  kind: prior_review
  reference: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
  locator: Accepted preceding batch and full-QC evidence
  summary: The preceding 17-owner batch is accepted on c7b8acbd1c338f5733c0cacd8623af065018be46
    and its saved scientific follow-up is committed. This is prerequisite context,
    not acceptance of this unapplied proposal.
  accessed_at: '2026-12-15T00:49:33Z'
  support: supports
  snapshot_sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
- evidence_id: X3
  kind: prior_review
  reference: reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
  locator: Exact open predecessor finding identities in previous_occurrences
  summary: The referenced findings remain open in the saved 68-owner follow-up. This
    proposal retains their stable issue keys and all affected targets. Other findings
    from that review keep their existing dispositions.
  accessed_at: '2026-12-15T00:49:33Z'
  support: supports
  snapshot_sha256: 0fe2762db44b2455d69ec7bd158b46b8b86b7e3889c39fe4692d36da3fd6d2c2
findings:
- finding_id: F1
  issue_key: envo-00000169-quality-endpoint-representation
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: 'canyon: culture readout requires an appropriate object'
  description: The maintained QUALITY object denotes a whole-culture measurement.
    A validated private proposal names the assayed strain as TAXON and makes the measured
    quantity explicit in the response predicate. The repair remains unapplied; no
    process-rate inference is needed.
  target_ids:
  - ENVO:00000169
  field_paths:
  - causal_graphs.nodes.canyon_kacan2007_endpoint
  - causal_graphs.edges.canyon_kacan2007_response.predicate
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
  - X3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/canyon.yaml
    role: Authoritative causal graph overlay
  rule_id: CausalNodeTypeEnum
  normalization_reason: Representation mismatch with a bounded private repair; the
    observed culture contrast is retained.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F166
- finding_id: F2
  issue_key: envo-00000126-quality-endpoint-representation
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: 'sulfur spring: culture readout requires an appropriate object'
  description: The maintained QUALITY object denotes a whole-culture measurement.
    A validated private proposal names the assayed strain as TAXON and makes the measured
    quantity explicit in the response predicate. The repair remains unapplied; no
    process-rate inference is needed.
  target_ids:
  - ENVO:00000126
  field_paths:
  - causal_graphs.nodes.sulfur_spring_alibaglouei2024_endpoint
  - causal_graphs.edges.sulfur_spring_alibaglouei2024_response.predicate
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  - E7
  - X3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sulfur_spring.yaml
    role: Authoritative causal graph overlay
  rule_id: CausalNodeTypeEnum
  normalization_reason: Representation mismatch with a bounded private repair; the
    observed culture contrast is retained.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F171
actions:
- action_id: A1
  description: Apply the source-scoped strain-object repair for canyon.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000169
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/canyon.yaml
    role: Authoritative causal graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve this issue key and the exact saved fixed68 predecessor linked in this
    observation; verify native finding heads before application.
  - Retain all graph, node and edge IDs and original evidence. Keep the culture quantity
    explicit in the response predicate.
  - Append one actual REVISE_CAUSAL_GRAPH event and one native session history; inspect
    the forced canary.
  - Regenerate corpus and site; inspect rendered readout and strain labels; pass required
    gates.
  - Resolve only the representation finding after accepted application; do not close
    unrelated synonym or evidence concerns.
- action_id: A2
  description: Apply the source-scoped strain-object repair for sulfur spring.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000126
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sulfur_spring.yaml
    role: Authoritative causal graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve this issue key and the exact saved fixed68 predecessor linked in this
    observation; verify native finding heads before application.
  - Retain all graph, node and edge IDs and original evidence. Keep the culture quantity
    explicit in the response predicate.
  - Append one actual REVISE_CAUSAL_GRAPH event and one native session history; inspect
    the forced canary.
  - Regenerate corpus and site; inspect rendered readout and strain labels; pass required
    gates.
  - Resolve only the representation finding after accepted application; do not close
    unrelated synonym or evidence concerns.
assessments:
- assessment_id: A1
  area: graph
  topic: Native representation fit
  outcome: supported
  target_ids:
  - ENVO:00000169
  - ENVO:00000126
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Strain entities fit TAXON. The response predicates specify the measured
    property of their cultures, avoiding both cellular-component QUALITY and unsupported
    process substitution. All stable IDs remain intact.
- assessment_id: A2
  area: graph
  topic: Canyon culture biomass scope
  outcome: supported
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E3
  - E4
  - E6
  summary: The source supports the reported day-35 dry-mass-equivalent comparison
    for UTEX B 1581 cultures. Xenic status is explicit and no pure-organism biomass,
    field productivity or UTEX 2349 response is inferred.
- assessment_id: A3
  area: graph
  topic: Sulfur-spring optical endpoint
  outcome: supported
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E5
  - E6
  summary: The response remains measured culture OD600 at sampled days 2-5. The stated
    headspace treatment does not establish dissolved oxygen, cell counts, carbon fixation
    or an enzyme mechanism.
- assessment_id: A4
  area: provenance
  topic: Preservation and finding lineage
  outcome: supported
  target_ids:
  - ENVO:00000169
  - ENVO:00000126
  evidence_ids:
  - E1
  - E7
  summary: Only the graph representation changes in the complete native projection.
    Existing source associations, history, annotations, hierarchy, mapping status
    and all other owners remain unchanged. The existing pending issue keys are reused
    and no finding is resolved.
- assessment_id: A5
  area: completeness
  topic: Maintained application
  outcome: concern
  target_ids:
  - ENVO:00000169
  - ENVO:00000126
  evidence_ids:
  - E7
  summary: Two revision events and two native session histories are required after
    predecessor acceptance. The private proposal is not current corpus content.
- assessment_id: A99
  area: provenance
  topic: Current source and retained evidence scope
  outcome: supported
  target_ids:
  - ENVO:00000169
  - ENVO:00000126
  evidence_ids:
  - X1
  - X2
  - X3
  summary: Current committed input bytes and original proposal proof hashes are verified.
    The inspected intervening table rows do not alter this owner or its proposed mechanism.
    Earlier source-reading limits remain in force; application remains pending.
limitations:
- Same-agent bounded representation review; no independent approval or goal completion
  claim.
- Original theses remain local. Only the named assay sections and figures received
  renewed inspection.
- No fresh taxon CURIE or protein example is assigned; strain labels retain primary-source
  identity.
- This observation retains the exact saved predecessor findings F166 and F171 from
  20261214T102127Z-sixty-eight-habitats-applied-followup. Both remain open until accepted
  application.
- Canyon synonym-source collisions and all unrelated prior findings retain their existing
  disposition.
- This is a current-source reassessment using the retained, hash-verified complete
  proposal readings. It is not a fresh independent literature review, new experiment
  or applied curation acceptance.
links:
- https://doi.org/10.18453/rosdok_id00000307
- https://utex.org/products/utex-b-1581
- http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874
```
