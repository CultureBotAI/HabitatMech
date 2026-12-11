# Wetland area: bounded soil responses and retained synonym-scope finding

- Review: 20261211T210540Z-wetland-area-edge-soil-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T21:03:59.952138Z
- Finished UTC: 2026-12-11T21:05:40Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph places two experimental soil responses in their explicitly described wetland-edge setting. The existing synonym-scope defect remains open and all native source provenance is preserved.

## Scope And Provenance

Whole wetland-area record, exact native rows and predecessor finding; original experiment Methods and selected Results/figures; complete private projection. Original organism membership and all 48 studies were not independently reconstructed.

Selection: One wetland-area owner in the frozen soil-route inventory, separate from the conservative thirty and seventy-three earlier private graph preparations.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000043 | data/habitats/aquatic/wetland_area.yaml | generated | wetland area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000043 | Observed terminal exit 0; log SHA256 380985f662993f47fe010cd1c049a5a1f3ea48aa09c0a87f4df382c8fff62034 |
| baseline-strict | passed | True | ENVO:00000043 | Observed terminal exit 0; log SHA256 b76cd468029ae452f4d82e6b9f4c9df2fef22435186e1dae11baf9ce83f2a04a |
| Complete concept/document conservation | passed | True | ENVO:00000043 | All 3218 other complete concepts and every non-graph target field unchanged. |
| Actual application gates | skipped | True | ENVO:00000043 | Actual native application, event/history, forced canary and full applied gates remain pending. |

## Scientific And Domain Assessments

### Wetland area and sampled soil

identity: supported. Targets: ENVO:00000043.

The explicit vegetated-marsh setting supports the area context. Retain the vegetated-area parent and distinguish sampled soil and reserve designation.

### Parallel field-treatment responses

graph: supported. Targets: ENVO:00000043.

Low-N increased the two stated measurements. No causal role is assigned to area identity, taxon association or an untested mediator.

### Heterogeneous native units and shared experiment

provenance: supported. Targets: ENVO:00000043.

All native source paths, observations, taxa, exclusions and statuses remain unchanged. The three graph attachments share one experiment and do not represent independent replication.

## Findings

### F1: Non-exact ontology synonyms are emitted as exact

major / open / confirmed; issue key: envo-00000043-synonym-scope.

The prior inspected ontology evidence identifies WetlandRegion as related. The current frozen ontology row still carries an untyped synonym string, and the generated record still emits the ENVO assertion as EXACT_SYNONYM. This graph-only projection preserves that field. Issue 1249 remains open; no new ontology release verification or repair is claimed.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded wetland-area graph on the actual later base.

- Preserve area/material distinctions, source units, all taxa and lifecycle.
- Retain site, dose, plot-level replication, timing, measurement and shared-experiment limits.
- Append actual event/history and inspect forced canary and full regenerated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates.

### A2

Carry the existing ontology synonym-scope finding through the governed source/extraction repair tracked by issue 1249.

- Preserve typed exact, related, broad, narrow and multiple-scope ontology assertions.
- Use authoritative input and regeneration; do not patch the generated record.
- Reassess all affected witnesses and link explicit successor occurrences before terminal disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/wetland_area.yaml; Whole record and exact source concepts, decisions, ontology rows, parent exclusions, study/triad and PREGO tables | supports | The EXACT/REVIEWED area has three qualified GOLD paths with 3, 61 and 29 ORGANISM assertions and a PREGO source with 50 TAXON assertions, 63 direct assertions and 25 displayed associations. The separate bulk BioSample counts and study/triad rows are context, not replacements for original observation units. Its only parent is vegetated area; material and water-body context parents are excluded. |
| E2 | https://doi.org/10.1371/journal.pone.0211456; Original Methods pages 2-3, Results pages 4-5, Table 1 and visually re-inspected Figures 2-3 | supports | The study explicitly describes a temperate nitrogen-deficient marsh with 90% plant cover. Nine rarely flooded wetland-edge plots were randomized, with three plots per treatment. Low-N increased growing-season mean soil CO2 efflux in each of three years and the dehydrogenase assay endpoint after three annual treatments. |
| E3 | https://doi.org/10.1371/journal.pone.0211456; Measurement Methods and selected Results; distinction between experiment and proposed mechanisms | supports | CO2 efflux was not partitioned into root and microbial sources. TTC reduction is an operational assay on sampled field-treated soil. Correlations with temperature, water or enzyme activity do not independently test mediation. The high-N response differs with year. |
| E4 | reviews/structured/20261014T053406Z-wetland_area/review.yaml; Previous whole-record assessment, finding F1 and existing issue 1249 | supports | The prior review records related WetlandRegion as incorrectly promoted to an exact ENVO synonym. Current native input still stores an untyped synonym string and the whole record still emits the ENVO assertion as exact. Preserve this finding as open; the graph does not repair the ontology extraction contract. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/1249; Fresh read-only issue state and full body | supports | Issue 1249 remains OPEN and describes the shared extraction/emission scope defect and its native acceptance criteria. No issue mutation or terminal disposition is made. |
| E6 | src/habitatmech/seed.py; Complete private concept/document comparison | supports | Only causal_graphs changes for this area. All 3218 other complete concepts and every non-graph target field remain unchanged. |
| E7 | data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml; Distinct designated-area and reserve-meadow-soil owners and their private preparations | supports | The same experiment is attached to different material and area owners as a bounded example, not evidence to merge them or three independent experiments. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent review or a new statistical analysis.
- The graph is restricted to rarely flooded wetland-edge plots; area identity and hydroperiod were not experimentally manipulated.
- CO2 efflux has unresolved root and heterotrophic contributions; the TTC assay does not identify a specific enzyme, organism, biomass or in situ rate.
- Three plots per arm are experimental units; five collars per plot are subsamples. Growing-season mean measurements are not annual integrated carbon losses.
- High-N responses differ by year; no monotonic dose-response mechanism follows.
- The reserve-meadow-soil, designated-reserve and wetland-area attachments share one field experiment.
- Native ORGANISM/TAXON units, 63 PREGO direct assertions, later bulk BioSample counts, study paths and triads represent distinct inventories. Original study-to-organism memberships and occurrence of the 25 associated taxa were not independently verified.
- The known synonym-scope finding remains open. Its prior ontology evidence is explicitly historical; no new current-release ontology certification is claimed. Qualified-source equivalence remains a separate unresolved scope question.
- The original PDF and selected Methods/Results/Figures were re-read and the library object hash verified. Earlier registration returned exit 2: durable locally with Drive publication pending; no new upload or shared-status claim is made.
- Actual application gates remain pending, and the plan must be re-proved after the separate conservative batch changes authoritative inputs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T210540Z-wetland-area-edge-soil-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Wetland area: bounded soil responses and retained synonym-scope finding'
started_at: '2026-12-11T21:03:59.952138Z'
finished_at: '2026-12-11T21:05:40Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: One private graph places two experimental soil responses in their explicitly
  described wetland-edge setting. The existing synonym-scope defect remains open and
  all native source provenance is preserved.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 874b9e5a42f6760873d80d63306096e9930f10e79d5be3b4b0bba6ed2a7c80c8
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/aquatic/wetland_area.yaml
    sha256: 9b69cd8a60e7d7b828686e42ce29ddb9c82bcefac719aeb844496b69cf4e238b
    role: target
  - path: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
    sha256: 33c3a17d15ef4bdcffab80ad730b2451862410b5cc1e9875cd3baa5fa8a0d4b6
    role: context
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: f98d0a43e4cd619733496ab6e8078402a3a69861597a5baf39202bef3e9d103b
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: reviews/structured/20261014T053406Z-wetland_area/review.yaml
    sha256: 43774bd1225ce4c050c4ac148fb1ea458f8ca01d4f1299ef7f992714a4f55ba9
    role: context
  - path: src/habitatmech/extract.py
    sha256: 4d9397bda649381a5daf81937369531c6dc8b4518d6c7047e6f3f14e605bf860
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000043
  path: data/habitats/aquatic/wetland_area.yaml
  label: wetland area
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_area.yaml
    role: Native causal overlay to create
scope:
  description: Whole wetland-area record, exact native rows and predecessor finding;
    original experiment Methods and selected Results/figures; complete private projection.
    Original organism membership and all 48 studies were not independently reconstructed.
  selection: One wetland-area owner in the frozen soil-route inventory, separate from
    the conservative thirty and seventy-three earlier private graph preparations.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000043
  exclusions:
  - target: Global synonym-scope repair and qualified-source re-harmonization
    reason: The narrow causal graph does not resolve shared extraction behavior or
      reconstruct historical GOLD organism membership.
  - target: Permanent flooding, marine wetlands and microbial-only CO2 flux
    reason: These extrapolations are not tested by the selected wetland-edge experiment.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/wetland_area.yaml
  locator: Whole record and exact source concepts, decisions, ontology rows, parent
    exclusions, study/triad and PREGO tables
  summary: The EXACT/REVIEWED area has three qualified GOLD paths with 3, 61 and 29
    ORGANISM assertions and a PREGO source with 50 TAXON assertions, 63 direct assertions
    and 25 displayed associations. The separate bulk BioSample counts and study/triad
    rows are context, not replacements for original observation units. Its only parent
    is vegetated area; material and water-body context parents are excluded.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: 3aeefb57fea86a20107d5d112d1406a3a0049a7eff7eb8acca245c40f1eed55a
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Original Methods pages 2-3, Results pages 4-5, Table 1 and visually re-inspected
    Figures 2-3
  summary: The study explicitly describes a temperate nitrogen-deficient marsh with
    90% plant cover. Nine rarely flooded wetland-edge plots were randomized, with
    three plots per treatment. Low-N increased growing-season mean soil CO2 efflux
    in each of three years and the dehydrogenase assay endpoint after three annual
    treatments.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Measurement Methods and selected Results; distinction between experiment
    and proposed mechanisms
  summary: CO2 efflux was not partitioned into root and microbial sources. TTC reduction
    is an operational assay on sampled field-treated soil. Correlations with temperature,
    water or enzyme activity do not independently test mediation. The high-N response
    differs with year.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261014T053406Z-wetland_area/review.yaml
  locator: Previous whole-record assessment, finding F1 and existing issue 1249
  summary: The prior review records related WetlandRegion as incorrectly promoted
    to an exact ENVO synonym. Current native input still stores an untyped synonym
    string and the whole record still emits the ENVO assertion as exact. Preserve
    this finding as open; the graph does not repair the ontology extraction contract.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: 43774bd1225ce4c050c4ac148fb1ea458f8ca01d4f1299ef7f992714a4f55ba9
- evidence_id: E5
  kind: database
  reference: https://github.com/CultureBotAI/HabitatMech/issues/1249
  locator: Fresh read-only issue state and full body
  summary: Issue 1249 remains OPEN and describes the shared extraction/emission scope
    defect and its native acceptance criteria. No issue mutation or terminal disposition
    is made.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: ff4b39bfaf09676f8fbe2f751437b33440edb01b4a9dd87bbd25eaa9045cdf71
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison
  summary: Only causal_graphs changes for this area. All 3218 other complete concepts
    and every non-graph target field remain unchanged.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: d9aa473a6d994970df12612e5d92271b3c8317e8721689efd3b41769a6777e78
- evidence_id: E7
  kind: record_content
  reference: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  locator: Distinct designated-area and reserve-meadow-soil owners and their private
    preparations
  summary: The same experiment is attached to different material and area owners as
    a bounded example, not evidence to merge them or three independent experiments.
  accessed_at: '2026-12-11T21:05:40Z'
  support: supports
  snapshot_sha256: 1f09c19776a1e4767090ac9ac48024432e86bbd09ed414d9482a0834b4eb8765
findings:
- finding_id: F1
  issue_key: envo-00000043-synonym-scope
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Non-exact ontology synonyms are emitted as exact
  description: The prior inspected ontology evidence identifies WetlandRegion as related.
    The current frozen ontology row still carries an untyped synonym string, and the
    generated record still emits the ENVO assertion as EXACT_SYNONYM. This graph-only
    projection preserves that field. Issue 1249 remains open; no new ontology release
    verification or repair is claimed.
  target_ids:
  - ENVO:00000043
  field_paths:
  - synonyms
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner for a separately authorized correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner for a separately authorized correction
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  rule_id: docs/CURATION.md; docs/record-review-profile.md
  native_severity: major
  normalization_reason: Material scope inflation, false strict genus, or mapping contract
    mismatch, not style; identity remains resolved and no new wrong-identity blocker
    is asserted.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261014T053406Z-wetland_area
    finding_id: F1
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/wetland-area-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000043
  summary: Observed terminal exit 0; log SHA256 380985f662993f47fe010cd1c049a5a1f3ea48aa09c0a87f4df382c8fff62034
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/aquatic/wetland_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000043
  summary: Observed terminal exit 0; log SHA256 b76cd468029ae452f4d82e6b9f4c9df2fef22435186e1dae11baf9ce83f2a04a
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000043
  summary: All 3218 other complete concepts and every non-graph target field unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000043
  summary: Actual native application, event/history, forced canary and full applied
    gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Wetland area and sampled soil
  outcome: supported
  target_ids:
  - ENVO:00000043
  evidence_ids:
  - E1
  - E2
  - E7
  summary: The explicit vegetated-marsh setting supports the area context. Retain
    the vegetated-area parent and distinguish sampled soil and reserve designation.
- assessment_id: A2
  area: graph
  topic: Parallel field-treatment responses
  outcome: supported
  target_ids:
  - ENVO:00000043
  evidence_ids:
  - E2
  - E3
  summary: Low-N increased the two stated measurements. No causal role is assigned
    to area identity, taxon association or an untested mediator.
- assessment_id: A3
  area: provenance
  topic: Heterogeneous native units and shared experiment
  outcome: supported
  target_ids:
  - ENVO:00000043
  evidence_ids:
  - E1
  - E6
  - E7
  summary: All native source paths, observations, taxa, exclusions and statuses remain
    unchanged. The three graph attachments share one experiment and do not represent
    independent replication.
actions:
- action_id: A1
  description: Re-prove and apply the bounded wetland-area graph on the actual later
    base.
  finding_ids: []
  target_ids:
  - ENVO:00000043
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_area.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve area/material distinctions, source units, all taxa and lifecycle.
  - Retain site, dose, plot-level replication, timing, measurement and shared-experiment
    limits.
  - Append actual event/history and inspect forced canary and full regenerated diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates.
- action_id: A2
  description: Carry the existing ontology synonym-scope finding through the governed
    source/extraction repair tracked by issue 1249.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000043
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner for a separately authorized correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner for a separately authorized correction
  acceptance_checks:
  - Preserve typed exact, related, broad, narrow and multiple-scope ontology assertions.
  - Use authoritative input and regeneration; do not patch the generated record.
  - Reassess all affected witnesses and link explicit successor occurrences before
    terminal disposition.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent review or a new statistical analysis.
- The graph is restricted to rarely flooded wetland-edge plots; area identity and
  hydroperiod were not experimentally manipulated.
- CO2 efflux has unresolved root and heterotrophic contributions; the TTC assay does
  not identify a specific enzyme, organism, biomass or in situ rate.
- Three plots per arm are experimental units; five collars per plot are subsamples.
  Growing-season mean measurements are not annual integrated carbon losses.
- High-N responses differ by year; no monotonic dose-response mechanism follows.
- The reserve-meadow-soil, designated-reserve and wetland-area attachments share one
  field experiment.
- Native ORGANISM/TAXON units, 63 PREGO direct assertions, later bulk BioSample counts,
  study paths and triads represent distinct inventories. Original study-to-organism
  memberships and occurrence of the 25 associated taxa were not independently verified.
- The known synonym-scope finding remains open. Its prior ontology evidence is explicitly
  historical; no new current-release ontology certification is claimed. Qualified-source
  equivalence remains a separate unresolved scope question.
- 'The original PDF and selected Methods/Results/Figures were re-read and the library
  object hash verified. Earlier registration returned exit 2: durable locally with
  Drive publication pending; no new upload or shared-status claim is made.'
- Actual application gates remain pending, and the plan must be re-proved after the
  separate conservative batch changes authoritative inputs.
links:
- https://doi.org/10.1371/journal.pone.0211456
- https://github.com/CultureBotAI/HabitatMech/issues/1249
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261014T053406Z-wetland_area
  relationship: Retains the open synonym-scope finding while preparing a bounded causal
    graph
```
