# Saline pan: sediment carbon tracing and contextual parent repair

- Review: 20261211T212316Z-saline-pan-conversion-and-parent-repair
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T21:21:08.722953Z
- Finished UTC: 2026-12-11T21:23:16Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph records labeled substrate conversion in salt-pan sediment. Three private exclusions correct contextual source-parent contributions while preserving the independent landform identity and native observations.

## Scope And Provenance

Whole record and exact native rows; original Introduction, selected sampling/incubation Methods, Results, full Table 1 and relevant Discussion; complete private projection.

Selection: One saline-pan owner in the frozen soil-route inventory, separate from the conservative thirty and seventy-five earlier private graph owners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000279 | data/habitats/terrestrial/saline_pan.yaml | generated | saline pan |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000279 | Observed terminal exit 0; log SHA256 19775a96ea108ef481fa1fa4b8e61c0bf8d60d9c359d9588ba8010990733459a |
| baseline-strict | passed | True | ENVO:00000279 | Observed terminal exit 0; log SHA256 a60b40333ecda2ff39dde93653ed93ea41eec18efadd03049a7cd1064d81d62c |
| Complete native concept conservation | passed | True | ENVO:00000279 | All 3218 other complete concepts unchanged; selected changes restricted to graph, three parent contributions and corresponding derived history. |
| Actual application gates | skipped | True | ENVO:00000279 | Actual application, event/history, forced canary and full applied gates remain pending. |

## Scientific And Domain Assessments

### Pan versus sediment and water

identity: supported. Targets: ENVO:00000279.

Preserve the landform owner and dry-lake-bed parent. The graph explicitly locates a sediment experiment within the pan.

### Measured labeled-substrate conversion

graph: supported. Targets: ENVO:00000279.

The operational conversion endpoint is supported; no relative stimulation, field flux, microbial share, isolated oxygen effect or protein identity is inferred.

### Source observation conservation

provenance: supported. Targets: ENVO:00000279.

Retain all source paths, exact mappings, omission of the zero count, separate ORGANISM assertions and distinct later BioSample context.

## Findings

### F1: The saline-pan landform inherits three contextual parents

major / open / confirmed; issue key: saline-pan-context-parent-contributions.

The generated landform inherits soil material, an enclosing desert and a hypersaline-water environmental system from immediate GOLD paths. These contextual relationships are not strictly broader landform identities. Three private guarded exclusions retain its independent dry-lake-bed parent. The repair is not applied yet.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the graph with the three guarded source-parent exclusions on the later actual base.

- Preserve independent dry-lake-bed parent, source mapping decisions, paths and observation units.
- Retain the laboratory conversion endpoint, substrate, duration, medium and control limitations.
- Append actual graph and parent-exclusion history; inspect a forced canary and complete regenerated diff.
- Pass causal, strict, evidence, label, history, reproduction, rendering and full quality gates.
- Reassess the exact issue only after applied checks; preparation does not close it.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saline_pan.yaml; Whole record and exact native paths, decisions, ontology, study and triad rows | supports | Three GOLD paths resolve exactly to the saline-pan landform. Historical ORGANISM counts are 19 and 6 for two paths; the third omits a zero count. Two later BioSamples and one study have lake-water medium, and remain separate provenance. The ontology slice supplies dry lake bed; source paths independently contribute soil, desert and hypersaline water environment. |
| E2 | https://doi.org/10.1128/msystems.00846-22; Original Introduction; Sampling and DNA extraction; Stable isotope incubation experiments Methods | supports | Bonneville is explicitly a persistent salt pan with distinct evaporite sediments and seasonal water. Four sites supplied sediment for laboratory slurry incubations with separate carbon-13-labeled glucose and acetate treatments at room temperature for 60 days. |
| E3 | https://doi.org/10.1128/msystems.00846-22; Stable isotope Results; Table 1 aerobic glucose-to-CO2 and acetate-to-CO2 rows; selected Discussion | supports | Both selected rows are positive across twelve site-layer combinations. The authors describe a binary activity assay, unsuitable for metabolic rates or quantitative carbon yields. The graph retains measured conversion rather than taxon-specific activity or a field flux. |
| E4 | https://doi.org/10.1128/msystems.00846-22; Main-text incubation methods and complete Table 1 XML | supports | The selected rows do not supply independent replicate counts. Killed or sterile sediment controls are not described in these Methods; an abiotic contribution is not quantified. Aerobic and anaerobic conditions also differ in light, and an anaerobic row repeats the glucose label. No oxygen comparison or ambiguous anaerobic acetate row is encoded. |
| E5 | src/habitatmech/seed.py; Complete private concept comparison and guarded source exclusions | supports | Only this target changes: graph, three GOLD parent contributions and corresponding derived history. All 3218 other concepts, all three grounding decisions, original events and source observations are preserved. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2467; Created issue after three all-state title/body searches | supports | A new open issue tracks the landform parent contributions. Closed issue 1463 concerns a different sediment-material record, and issue 1398 concerns a shared mapping endpoint contract. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual appended history or completion credit.
- Same-agent assessment, not independent peer review or a statistical reanalysis.
- The experiment uses sediment slurry in amended artificial medium. It does not measure intact-pan field respiration or complete substrate mineralization.
- The main Methods do not describe killed/sterile sediment controls; the measured labeled conversion is retained without quantifying its biological share. The archived supplemental protocols were linked but not independently inspected.
- Only the two unambiguous aerobic conversion rows are used. Nominal oxygen conditions covary with light, and unavoidable field oxygen exposure prevents a clean oxygen-treatment interpretation.
- Table 1 gives single binary entries for these substrate rows. No independent replicate count, significance test or rate is inferred.
- The pinned ontology slice supports the retained dry-lake-bed parent; a new ontology-release audit is not claimed. The original qualified-source union and original organism memberships were not independently reconstructed.
- The two later lake-water BioSamples are context for a separate identity question. They are not substituted for the older ORGANISM assertion pools.
- Hidden/ignored-inclusive searches of maintained overlays and structured reviews found related salt-pan-sediment reviews rather than an exact-target bundle. Issue deduplication covered all states for saline pan, salt pan and ENVO:00000279; comments were not exhaustively searched.
- Initial candidate validation rejected an unsupported evidence enum; that failed attempt is preserved, and LABORATORY passes the native schema. No evidence or schema constraint was weakened.
- The selected original XML is CC BY 4.0. The library catalog was empty, get failed generically, and validated public XML was acquired separately. Registration returned exit 2: durable locally with Drive publication pending.
- This plan introduces a grouped three-row parent-exclusion table change. The later union/application must explicitly handle all three source keys and re-prove complete document conservation.
- Actual application gates remain pending; authoritative inputs will change when the separate frozen batch is applied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T212316Z-saline-pan-conversion-and-parent-repair
kind: record
repository: CultureBotAI/HabitatMech
title: 'Saline pan: sediment carbon tracing and contextual parent repair'
started_at: '2026-12-11T21:21:08.722953Z'
finished_at: '2026-12-11T21:23:16Z'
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
summary: One private graph records labeled substrate conversion in salt-pan sediment.
  Three private exclusions correct contextual source-parent contributions while preserving
  the independent landform identity and native observations.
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
  - path: data/habitats/terrestrial/saline_pan.yaml
    sha256: bc429b9f85818bcaa7ed3aa6b4f28ef7be379cb87cfbf5589bb1d5d840244591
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000279
  path: data/habitats/terrestrial/saline_pan.yaml
  label: saline pan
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
    path: curation/causal_graphs/saline_pan.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative source-parent exclusion rows
scope:
  description: Whole record and exact native rows; original Introduction, selected
    sampling/incubation Methods, Results, full Table 1 and relevant Discussion; complete
    private projection.
  selection: One saline-pan owner in the frozen soil-route inventory, separate from
    the conservative thirty and seventy-five earlier private graph owners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000279
  exclusions:
  - target: Original organism-to-path membership and identity of later individual
      BioSamples
    reason: Aggregated source inventories do not reconstruct these memberships.
  - target: Metagenomic pathway-to-flux assignments and field mineralogy or flooding
      effects
    reason: The selected incubation does not test these causal claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saline_pan.yaml
  locator: Whole record and exact native paths, decisions, ontology, study and triad
    rows
  summary: Three GOLD paths resolve exactly to the saline-pan landform. Historical
    ORGANISM counts are 19 and 6 for two paths; the third omits a zero count. Two
    later BioSamples and one study have lake-water medium, and remain separate provenance.
    The ontology slice supplies dry lake bed; source paths independently contribute
    soil, desert and hypersaline water environment.
  accessed_at: '2026-12-11T21:23:16Z'
  support: supports
  snapshot_sha256: 98c84291142ce536e30b8a175c1288bef7ac49cb14c0e29e8cc113b92d8b5d59
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/msystems.00846-22
  locator: Original Introduction; Sampling and DNA extraction; Stable isotope incubation
    experiments Methods
  summary: Bonneville is explicitly a persistent salt pan with distinct evaporite
    sediments and seasonal water. Four sites supplied sediment for laboratory slurry
    incubations with separate carbon-13-labeled glucose and acetate treatments at
    room temperature for 60 days.
  accessed_at: '2026-12-11T21:23:16Z'
  support: supports
  snapshot_sha256: 87d1e096403fdeeaeddd2f2a920d23b7a5c89e7aac43af3f53cbaa1ff399180c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/msystems.00846-22
  locator: Stable isotope Results; Table 1 aerobic glucose-to-CO2 and acetate-to-CO2
    rows; selected Discussion
  summary: Both selected rows are positive across twelve site-layer combinations.
    The authors describe a binary activity assay, unsuitable for metabolic rates or
    quantitative carbon yields. The graph retains measured conversion rather than
    taxon-specific activity or a field flux.
  accessed_at: '2026-12-11T21:23:16Z'
  support: supports
  snapshot_sha256: 87d1e096403fdeeaeddd2f2a920d23b7a5c89e7aac43af3f53cbaa1ff399180c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/msystems.00846-22
  locator: Main-text incubation methods and complete Table 1 XML
  summary: The selected rows do not supply independent replicate counts. Killed or
    sterile sediment controls are not described in these Methods; an abiotic contribution
    is not quantified. Aerobic and anaerobic conditions also differ in light, and
    an anaerobic row repeats the glucose label. No oxygen comparison or ambiguous
    anaerobic acetate row is encoded.
  accessed_at: '2026-12-11T21:23:16Z'
  support: supports
  snapshot_sha256: 87d1e096403fdeeaeddd2f2a920d23b7a5c89e7aac43af3f53cbaa1ff399180c
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept comparison and guarded source exclusions
  summary: 'Only this target changes: graph, three GOLD parent contributions and corresponding
    derived history. All 3218 other concepts, all three grounding decisions, original
    events and source observations are preserved.'
  accessed_at: '2026-12-11T21:23:16Z'
  support: supports
  snapshot_sha256: 550e1df3f352ca36421b8b33e6f9ffa525ccc95e131ddb3b132538225e1992b5
- evidence_id: E6
  kind: database
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2467
  locator: Created issue after three all-state title/body searches
  summary: A new open issue tracks the landform parent contributions. Closed issue
    1463 concerns a different sediment-material record, and issue 1398 concerns a
    shared mapping endpoint contract.
  accessed_at: '2026-12-11T21:23:16Z'
  support: supports
  snapshot_sha256: 72e018a827048e9647cda2ce83b15af24dfe8767aab4042fd486f8e3f3feb7de
findings:
- finding_id: F1
  issue_key: saline-pan-context-parent-contributions
  category: grounding
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: The saline-pan landform inherits three contextual parents
  description: The generated landform inherits soil material, an enclosing desert
    and a hypersaline-water environmental system from immediate GOLD paths. These
    contextual relationships are not strictly broader landform identities. Three private
    guarded exclusions retain its independent dry-lake-bed parent. The repair is not
    applied yet.
  target_ids:
  - ENVO:00000279
  field_paths:
  - parent_habitats
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded source-parent exclusion rows
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  rule_id: 'docs/CURATION.md: parent_habitats strictly broader'
  normalization_reason: Confirmed source-path hierarchy defect; separate from unresolved
    identity of later individual water BioSamples.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2467
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/saline-pan-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: Observed terminal exit 0; log SHA256 19775a96ea108ef481fa1fa4b8e61c0bf8d60d9c359d9588ba8010990733459a
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/saline_pan.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: Observed terminal exit 0; log SHA256 a60b40333ecda2ff39dde93653ed93ea41eec18efadd03049a7cd1064d81d62c
- check_id: C3
  name: Complete native concept conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: All 3218 other complete concepts unchanged; selected changes restricted
    to graph, three parent contributions and corresponding derived history.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000279
  summary: Actual application, event/history, forced canary and full applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Pan versus sediment and water
  outcome: supported
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E1
  - E2
  summary: Preserve the landform owner and dry-lake-bed parent. The graph explicitly
    locates a sediment experiment within the pan.
- assessment_id: A2
  area: graph
  topic: Measured labeled-substrate conversion
  outcome: supported
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The operational conversion endpoint is supported; no relative stimulation,
    field flux, microbial share, isolated oxygen effect or protein identity is inferred.
- assessment_id: A3
  area: provenance
  topic: Source observation conservation
  outcome: supported
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E1
  - E5
  summary: Retain all source paths, exact mappings, omission of the zero count, separate
    ORGANISM assertions and distinct later BioSample context.
actions:
- action_id: A1
  description: Re-prove and apply the graph with the three guarded source-parent exclusions
    on the later actual base.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact guarded source-parent exclusion rows
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve independent dry-lake-bed parent, source mapping decisions, paths and
    observation units.
  - Retain the laboratory conversion endpoint, substrate, duration, medium and control
    limitations.
  - Append actual graph and parent-exclusion history; inspect a forced canary and
    complete regenerated diff.
  - Pass causal, strict, evidence, label, history, reproduction, rendering and full
    quality gates.
  - Reassess the exact issue only after applied checks; preparation does not close
    it.
limitations:
- Private preparation only; no maintained application, actual appended history or
  completion credit.
- Same-agent assessment, not independent peer review or a statistical reanalysis.
- The experiment uses sediment slurry in amended artificial medium. It does not measure
  intact-pan field respiration or complete substrate mineralization.
- The main Methods do not describe killed/sterile sediment controls; the measured
  labeled conversion is retained without quantifying its biological share. The archived
  supplemental protocols were linked but not independently inspected.
- Only the two unambiguous aerobic conversion rows are used. Nominal oxygen conditions
  covary with light, and unavoidable field oxygen exposure prevents a clean oxygen-treatment
  interpretation.
- Table 1 gives single binary entries for these substrate rows. No independent replicate
  count, significance test or rate is inferred.
- The pinned ontology slice supports the retained dry-lake-bed parent; a new ontology-release
  audit is not claimed. The original qualified-source union and original organism
  memberships were not independently reconstructed.
- The two later lake-water BioSamples are context for a separate identity question.
  They are not substituted for the older ORGANISM assertion pools.
- Hidden/ignored-inclusive searches of maintained overlays and structured reviews
  found related salt-pan-sediment reviews rather than an exact-target bundle. Issue
  deduplication covered all states for saline pan, salt pan and ENVO:00000279; comments
  were not exhaustively searched.
- Initial candidate validation rejected an unsupported evidence enum; that failed
  attempt is preserved, and LABORATORY passes the native schema. No evidence or schema
  constraint was weakened.
- 'The selected original XML is CC BY 4.0. The library catalog was empty, get failed
  generically, and validated public XML was acquired separately. Registration returned
  exit 2: durable locally with Drive publication pending.'
- This plan introduces a grouped three-row parent-exclusion table change. The later
  union/application must explicitly handle all three source keys and re-prove complete
  document conservation.
- Actual application gates remain pending; authoritative inputs will change when the
  separate frozen batch is applied.
links:
- https://doi.org/10.1128/msystems.00846-22
- https://github.com/CultureBotAI/HabitatMech/issues/2467
related_reviews: []
```
