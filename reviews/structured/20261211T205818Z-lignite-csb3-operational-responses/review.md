# Lignite: optical and gravimetric responses to CSB3 inoculation

- Review: 20261211T205818Z-lignite-csb3-operational-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:55:59.727803Z
- Finished UTC: 2026-12-11T20:58:18Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph retains two controlled response directions in a lignite-containing broth assay, with calibration, material-recovery and organism-identification limits stated explicitly.

## Scope And Provenance

Whole maintained lignite record, all exact native source inputs, original full Methods/Results/Discussion and selected figure panels, complete private projection.

Selection: One remaining coal material reached by the frozen soil-route worklist.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:2000008 | data/habitats/terrestrial/lignite.yaml | generated | lignite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:2000008 | Observed terminal exit 0; log SHA256 42b52c617eeb7078d14c7d563a9572e05643cb055549745b873f888bb2db0ba1 |
| baseline-strict | passed | True | ENVO:2000008 | Observed terminal exit 0; log SHA256 19719ac1a01fa6b3883121988279c1f53cc33f1f94cae73254532a7c85f2739c |
| Complete concept/document conservation | passed | True | ENVO:2000008 | One graph-only addition; all 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | ENVO:2000008 | No maintained graph, actual event/history, forced canary or applied full gate yet. |

## Scientific And Domain Assessments

### Lignite material and its source context

identity: supported. Targets: ENVO:2000008.

The source directly characterizes the experimental coal as lignite. Preserve the native rock identity, parent exclusion and source count units without assigning the laboratory study to GOLD sample membership.

### Operational assay outcomes

graph: supported. Targets: ENVO:2000008.

CSB3 increases the optical proxy and recoverable-solid mass loss relative to uninoculated lignite-containing broth. Keep these outcomes parallel and restrict the optical claim to direction.

### Organism and mechanistic limits

provenance: supported. Targets: ENVO:2000008.

CSB3 is the source isolate label. Its 98% 16S nearest-match reference is not its exact sequence identity. Rich broth, absent inoculated coal-free control and operational mass recovery prevent sole-carbon, uniquely humic-origin or complete-mineralization claims.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded lignite-assay graph on the later actual base.

- Preserve native EXACT/REVIEWED identity, source count omissions and guarded peat-soil parent exclusion.
- Retain assay-specific optical direction and recoverable-solid mass loss.
- Do not promote the nearest-match accession to CSB3 identity or infer pH, enzyme, sole-carbon or mineralization mechanisms.
- Append actual events/history, inspect a forced canary and complete diff, pass required gates and save the applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/lignite.yaml; Whole record and exact native source rows | supports | Lignite retains its rock identity, coal parent and guarded peat-soil context exclusion. Preserve EXACT/REVIEWED status, omitted zero source counts, separate one-BioSample inventory and study association. |
| E2 | https://doi.org/10.1590/S1517-83822014000300021; Original full Methods, Results, Discussion and Tables1-2 | supports | The tested low-rank coal was explicitly characterized as lignite. CSB3 cultures were compared with uninoculated lignite-containing broth. The experiment measures optical signal and recoverable dry-solid loss, without isolating a molecular solubilization mechanism. |
| E3 | https://doi.org/10.1590/S1517-83822014000300021; Original Figure2A-B, visually inspected | supports | CSB3 exceeds the uninoculated lignite control in the reported optical proxy and gravimetric loss, with distinct significance groups in both panels. The high calibrated optical estimate exceeds the stated standard range, so only direction is retained. |
| E4 | src/habitatmech/seed.py; Complete generated projection | supports | Only causal_graphs changes; all 3218 other complete concepts and every nongraph target field remain unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The source experiment is triplicate, but independent biological provenance beyond the stated replicate count is not further specified.
- The source estimates approximately 3000 mg/L for CSB3 from an absorbance calibration stated as 100-1600 mg/L. No additional sample dilution is specified in the inspected Methods. The graph avoids a validated absolute-concentration claim.
- An inoculated coal-free comparator is not reported. Growth products can contribute optical signal; all absorbance is not assigned uniquely to coal-derived humic substances. The paper-filtered fraction is not asserted to be sterile or cell-free.
- Mass loss after washing and drying is operational recoverable-solid loss, not measured mineralization or complete molecular breakdown. The uninoculated control also loses material.
- Rich nutrient broth and humic-substance inducer provide other carbon. The selected experiment does not establish growth with lignite as the sole carbon source.
- pH covaries with the outcomes but was not independently manipulated here. Enzyme, alkaline-metabolite and pH mediation are not causal edges.
- The source identifies CSB3 as similar to Microbacterium sp. at 98% 16S identity. FJ357539.1 is the comparison sequence, not a verified CSB3 accession, and is not used as an isolate or protein reference.
- The separate source inventory retains one BioSample and a study link. No primary GOLD sample-to-publication correspondence was recovered or assumed.
- An ignored-inclusive exact-ID search of causal overlays, structured reviews and legacy record-review reports returned no target references; that bounded search is not a repository-wide absence claim.
- Original XML and Figure2 are marked CC BY-NC. Their literature registration receipts distinguish durable local import from successful publication.
- Native review-bundle contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T205818Z-lignite-csb3-operational-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Lignite: optical and gravimetric responses to CSB3 inoculation'
started_at: '2026-12-11T20:55:59.727803Z'
finished_at: '2026-12-11T20:58:18Z'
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
summary: A private graph retains two controlled response directions in a lignite-containing
  broth assay, with calibration, material-recovery and organism-identification limits
  stated explicitly.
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
  - path: data/habitats/terrestrial/lignite.yaml
    sha256: 4e3cb8fbc3a6c2326b543cf3a62f36fc7826eb37395630650c041b8b5d21c22a
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:2000008
  path: data/habitats/terrestrial/lignite.yaml
  label: lignite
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
    path: curation/causal_graphs/lignite.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained lignite record, all exact native source inputs, original
    full Methods/Results/Discussion and selected figure panels, complete private projection.
  selection: One remaining coal material reached by the frozen soil-route worklist.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:2000008
  exclusions:
  - target: Peat soil, universal lignite responses and field reclamation effects
    reason: The selected experiment tests powdered lignite in rich broth; it neither
      changes the rock identity nor measures field soil improvement.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/lignite.yaml
  locator: Whole record and exact native source rows
  summary: Lignite retains its rock identity, coal parent and guarded peat-soil context
    exclusion. Preserve EXACT/REVIEWED status, omitted zero source counts, separate
    one-BioSample inventory and study association.
  accessed_at: '2026-12-11T20:58:18Z'
  support: supports
  snapshot_sha256: be50c7ff162a1673665f24db41fb717ff606237e3c480906e78591e43ee17abd
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-83822014000300021
  locator: Original full Methods, Results, Discussion and Tables1-2
  summary: The tested low-rank coal was explicitly characterized as lignite. CSB3
    cultures were compared with uninoculated lignite-containing broth. The experiment
    measures optical signal and recoverable dry-solid loss, without isolating a molecular
    solubilization mechanism.
  accessed_at: '2026-12-11T20:58:18Z'
  support: supports
  snapshot_sha256: 35e89d6d9c844e0afb5dc81c686653cbf05c6ebd346970f61266a0cdececf1f1
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-83822014000300021
  locator: Original Figure2A-B, visually inspected
  summary: CSB3 exceeds the uninoculated lignite control in the reported optical proxy
    and gravimetric loss, with distinct significance groups in both panels. The high
    calibrated optical estimate exceeds the stated standard range, so only direction
    is retained.
  accessed_at: '2026-12-11T20:58:18Z'
  support: supports
  snapshot_sha256: e6cd2ebda40cea578d1d279ff01756d73bd88ccd190f6f6be2a1e87802f0516d
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete generated projection
  summary: Only causal_graphs changes; all 3218 other complete concepts and every
    nongraph target field remain unchanged.
  accessed_at: '2026-12-11T20:58:18Z'
  support: supports
  snapshot_sha256: fd56a75953db18d527011405099a805a35384b5df2d0f76e4dd103be5f75fb97
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/lignite-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: Observed terminal exit 0; log SHA256 42b52c617eeb7078d14c7d563a9572e05643cb055549745b873f888bb2db0ba1
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/lignite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: Observed terminal exit 0; log SHA256 19719ac1a01fa6b3883121988279c1f53cc33f1f94cae73254532a7c85f2739c
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: One graph-only addition; all 3218 other complete concepts and all other
    target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:2000008
  summary: No maintained graph, actual event/history, forced canary or applied full
    gate yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Lignite material and its source context
  outcome: supported
  target_ids:
  - ENVO:2000008
  evidence_ids:
  - E1
  - E2
  summary: The source directly characterizes the experimental coal as lignite. Preserve
    the native rock identity, parent exclusion and source count units without assigning
    the laboratory study to GOLD sample membership.
- assessment_id: A2
  area: graph
  topic: Operational assay outcomes
  outcome: supported
  target_ids:
  - ENVO:2000008
  evidence_ids:
  - E2
  - E3
  summary: CSB3 increases the optical proxy and recoverable-solid mass loss relative
    to uninoculated lignite-containing broth. Keep these outcomes parallel and restrict
    the optical claim to direction.
- assessment_id: A3
  area: provenance
  topic: Organism and mechanistic limits
  outcome: supported
  target_ids:
  - ENVO:2000008
  evidence_ids:
  - E1
  - E2
  - E4
  summary: CSB3 is the source isolate label. Its 98% 16S nearest-match reference is
    not its exact sequence identity. Rich broth, absent inoculated coal-free control
    and operational mass recovery prevent sole-carbon, uniquely humic-origin or complete-mineralization
    claims.
actions:
- action_id: A1
  description: Re-prove and apply the bounded lignite-assay graph on the later actual
    base.
  finding_ids: []
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve native EXACT/REVIEWED identity, source count omissions and guarded peat-soil
    parent exclusion.
  - Retain assay-specific optical direction and recoverable-solid mass loss.
  - Do not promote the nearest-match accession to CSB3 identity or infer pH, enzyme,
    sole-carbon or mineralization mechanisms.
  - Append actual events/history, inspect a forced canary and complete diff, pass
    required gates and save the applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The source experiment is triplicate, but independent biological provenance beyond
  the stated replicate count is not further specified.
- The source estimates approximately 3000 mg/L for CSB3 from an absorbance calibration
  stated as 100-1600 mg/L. No additional sample dilution is specified in the inspected
  Methods. The graph avoids a validated absolute-concentration claim.
- An inoculated coal-free comparator is not reported. Growth products can contribute
  optical signal; all absorbance is not assigned uniquely to coal-derived humic substances.
  The paper-filtered fraction is not asserted to be sterile or cell-free.
- Mass loss after washing and drying is operational recoverable-solid loss, not measured
  mineralization or complete molecular breakdown. The uninoculated control also loses
  material.
- Rich nutrient broth and humic-substance inducer provide other carbon. The selected
  experiment does not establish growth with lignite as the sole carbon source.
- pH covaries with the outcomes but was not independently manipulated here. Enzyme,
  alkaline-metabolite and pH mediation are not causal edges.
- The source identifies CSB3 as similar to Microbacterium sp. at 98% 16S identity.
  FJ357539.1 is the comparison sequence, not a verified CSB3 accession, and is not
  used as an isolate or protein reference.
- The separate source inventory retains one BioSample and a study link. No primary
  GOLD sample-to-publication correspondence was recovered or assumed.
- An ignored-inclusive exact-ID search of causal overlays, structured reviews and
  legacy record-review reports returned no target references; that bounded search
  is not a repository-wide absence claim.
- Original XML and Figure2 are marked CC BY-NC. Their literature registration receipts
  distinguish durable local import from successful publication.
- Native review-bundle contract tests and all actual application gates remain pending.
links:
- https://doi.org/10.1590/S1517-83822014000300021
related_reviews: []
```
