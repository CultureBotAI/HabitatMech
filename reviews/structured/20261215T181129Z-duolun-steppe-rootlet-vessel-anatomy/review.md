# Summer water addition and vessel anatomy of grass rootlets at Duolun

- Review: 20261215T181129Z-duolun-steppe-rootlet-vessel-anatomy
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T18:05:43.372209Z
- Finished UTC: 2026-12-15T18:11:29.101380Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two grasses, summer water addition altered vessel anatomy in the first and second distal root orders. The selected species showed different anatomical responses.

## Scope And Provenance

The first two distal root orders in two grass species collected from the experimental Duolun steppe plots in 2014.

Selection: The study isolated small distal roots and measured particular anatomical responses to an assigned field water treatment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001192 | data/habitats/host_associated/rootlet.yaml | generated | rootlet |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | BTO:0001192 | The existing anatomical rootlet record passed strict validation. |
| candidate-schema | passed | True | BTO:0001192 | The three field-study edges passed native overlay validation. |
| projected-strict | passed | True | BTO:0001192 | One of 3,218 concepts changed, all path assignments matched, and the projected rootlet passed strict validation. |

## Scientific And Domain Assessments

### Small distal grass roots

identity: supported. Targets: BTO:0001192.

The rootlet class covers the sampled small distal roots. The existing PREGO taxon, other root compartments and the broader root have separate provenance.

### Species-specific cross-section measurements

evidence: supported. Targets: BTO:0001192.

Both selected traits increased under assigned water addition. This evidence supports only the defined anatomical endpoints on the measured root orders.

## Findings

### F1: The rootlet record lacks the measured vessel responses in the Duolun field experiment

minor / open / confirmed; issue key: rootlet-steppe-water-addition-grass-vessel-anatomy.

Randomized water addition produced species-specific anatomical changes in first- and second-order distal grass roots.

## Recommended Actions And Acceptance Checks

### A1

Add the vessel density response in Stipa krylovii and the vessel count response in Agropyron cristatum. Retain the species identities and the sampled root-order scope.

- Verify the species, approximate response magnitudes, Table 1 definitions and Figure 2a/b significance markers against the original. Distinguish the independent field plots from anatomical subsamples.
- Match the forced canary to the reviewed projection plus one event and validate the history. Preserve the existing PREGO taxon, BTO parent and native identity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rootlet.yaml; BTO:0001192 definition and native PREGO assertion | supports | The rootlet definition refers to a small root. The SEEDED record retains its sole frozen PREGO taxon and the broader BTO root. |
| E2 | data/raw/prego_habitats.tsv; Exact PREGO association for BTO:0001192 | supports | The organ has one PREGO TAXON assertion in the annotated-genomes/isolate channel. The field study identifies different plant material and was not used to match the PREGO organism. |
| E3 | data/habitats/host_associated/root.yaml; Root anatomical parent BTO:0001188 | supports | The broader BTO root record is independently identified and describes whole roots. The rootlet owner separately describes small roots. |
| E4 | https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2435.13420; Zhou et al. (2019), §2.1 and §2.2.4, Table 1 | supports | In the field experiment, four of eight Duolun steppe plots were randomly assigned to summer water addition. The authors sampled intact roots in early August 2014 and examined cross-sections of the first two orders. They defined vessel density per unit stele area and separately counted vessels per section. |
| E5 | https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2435.13420; §§2.2.5 and 3.2, Figure 2a/b, p. 2036 | supports | The plots and text show that water addition increased vessel density in Stipa krylovii and vessel number in Agropyron cristatum. The plotted changes were about +120% and +32% relative to ambient. Both symbols denote p &lt; 0.05. The Figure 2 caption mislabels VD; Table 1 and the measurement method identify it as density. |

## Limits And Additional Notes

- The percentages are approximate visual estimates of the reported response relative to ambient plots, computed as 100 × (water addition minus ambient) / ambient. Figure 2 marks both responses significant at p &lt; 0.05 and depicts their standard errors. Raw means and exact effect sizes were not independently available from the workbook.
- Figure 2’s caption expands VD as vessel diameter. Table 1 and the measurement method define VD as vessel density, with counting area in the stele. AVD is the authors’ distinct diameter variable.
- The study reports measurements from the first two distal root orders as a group. Root segments subsampled within each of four plots per arm do not add treatment replicates. The different 2015 regional transect and other plant species are outside this example.
- The PREGO taxon association, root parent and earlier unpublished strain-specific rootlet proposal are independent of these field grass roots. The anatomical outcomes are tissue structure; hydraulic conductivity and flux were not measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T181129Z-duolun-steppe-rootlet-vessel-anatomy
kind: record
repository: CultureBotAI/HabitatMech
title: Summer water addition and vessel anatomy of grass rootlets at Duolun
started_at: '2026-12-15T18:05:43.372209Z'
finished_at: '2026-12-15T18:11:29.101380Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original article, Table 1, §3.2 and the original rendered
    Figure 2. An independent reader verified the two species, approximate plotted
    changes, anatomy definitions, sampling units and the caption discrepancy.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/root.yaml
    sha256: bff8dbd6b887c04f59cf573e8a201cd30f49bc2c51e6e92d5fb72747cc55df25
    role: context
  - path: data/habitats/host_associated/rootlet.yaml
    sha256: ef225167db58617721d535b29caaf0caa258b448b28e40e60f92a867f8c33d95
    role: target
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
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: BTO:0001192
  path: data/habitats/host_associated/rootlet.yaml
  kind: generated
  label: rootlet
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rootlet.yaml
    role: Authoritative overlay for the exact BTO rootlet
summary: In two grasses, summer water addition altered vessel anatomy in the first
  and second distal root orders. The selected species showed different anatomical
  responses.
scope:
  description: The first two distal root orders in two grass species collected from
    the experimental Duolun steppe plots in 2014.
  selection: The study isolated small distal roots and measured particular anatomical
    responses to an assigned field water treatment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0001192
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/host_associated/rootlet.yaml
  status: passed
  required: true
  target_ids:
  - BTO:0001192
  exit_code: 0
  summary: The existing anatomical rootlet record passed strict validation.
- check_id: C2
  name: candidate-schema
  command: just validate-causal .temp/steppe-rootlet/candidate.yaml
  status: passed
  required: true
  target_ids:
  - BTO:0001192
  exit_code: 0
  summary: The three field-study edges passed native overlay validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/steppe-rootlet/candidate-record.yaml
  status: passed
  required: true
  target_ids:
  - BTO:0001192
  exit_code: 0
  summary: One of 3,218 concepts changed, all path assignments matched, and the projected
    rootlet passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rootlet.yaml
  locator: BTO:0001192 definition and native PREGO assertion
  summary: The rootlet definition refers to a small root. The SEEDED record retains
    its sole frozen PREGO taxon and the broader BTO root.
  support: supports
  accessed_at: '2026-12-15T18:11:29.088674Z'
  snapshot_sha256: ef225167db58617721d535b29caaf0caa258b448b28e40e60f92a867f8c33d95
- evidence_id: E2
  kind: database
  reference: data/raw/prego_habitats.tsv
  locator: Exact PREGO association for BTO:0001192
  summary: The organ has one PREGO TAXON assertion in the annotated-genomes/isolate
    channel. The field study identifies different plant material and was not used
    to match the PREGO organism.
  support: supports
  accessed_at: '2026-12-15T18:11:29.089027Z'
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
- evidence_id: E3
  kind: record_content
  reference: data/habitats/host_associated/root.yaml
  locator: Root anatomical parent BTO:0001188
  summary: The broader BTO root record is independently identified and describes whole
    roots. The rootlet owner separately describes small roots.
  support: supports
  accessed_at: '2026-12-15T18:11:29.089818Z'
  snapshot_sha256: bff8dbd6b887c04f59cf573e8a201cd30f49bc2c51e6e92d5fb72747cc55df25
- evidence_id: E4
  kind: primary_source
  reference: https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2435.13420
  locator: Zhou et al. (2019), §2.1 and §2.2.4, Table 1
  summary: In the field experiment, four of eight Duolun steppe plots were randomly
    assigned to summer water addition. The authors sampled intact roots in early August
    2014 and examined cross-sections of the first two orders. They defined vessel
    density per unit stele area and separately counted vessels per section.
  support: supports
  accessed_at: '2026-12-15T18:11:29.090050Z'
  snapshot_sha256: ecdaf26308de64bbaf6ae6ecea143e1a493efcb50635330bd3b138fc8deee675
- evidence_id: E5
  kind: primary_source
  reference: https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2435.13420
  locator: §§2.2.5 and 3.2, Figure 2a/b, p. 2036
  summary: The plots and text show that water addition increased vessel density in
    Stipa krylovii and vessel number in Agropyron cristatum. The plotted changes were
    about +120% and +32% relative to ambient. Both symbols denote p < 0.05. The Figure
    2 caption mislabels VD; Table 1 and the measurement method identify it as density.
  support: supports
  accessed_at: '2026-12-15T18:11:29.094942Z'
  snapshot_sha256: ecdaf26308de64bbaf6ae6ecea143e1a493efcb50635330bd3b138fc8deee675
assessments:
- assessment_id: A1
  area: identity
  topic: Small distal grass roots
  outcome: supported
  target_ids:
  - BTO:0001192
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The rootlet class covers the sampled small distal roots. The existing PREGO
    taxon, other root compartments and the broader root have separate provenance.
- assessment_id: A2
  area: evidence
  topic: Species-specific cross-section measurements
  outcome: supported
  target_ids:
  - BTO:0001192
  evidence_ids:
  - E4
  - E5
  summary: Both selected traits increased under assigned water addition. This evidence
    supports only the defined anatomical endpoints on the measured root orders.
findings:
- finding_id: F1
  issue_key: rootlet-steppe-water-addition-grass-vessel-anatomy
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: The rootlet record lacks the measured vessel responses in the Duolun field
    experiment
  description: Randomized water addition produced species-specific anatomical changes
    in first- and second-order distal grass roots.
  target_ids:
  - BTO:0001192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rootlet.yaml
    role: Authoritative overlay for the exact BTO rootlet
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
actions:
- action_id: A1
  description: Add the vessel density response in Stipa krylovii and the vessel count
    response in Agropyron cristatum. Retain the species identities and the sampled
    root-order scope.
  target_ids:
  - BTO:0001192
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rootlet.yaml
    role: Authoritative overlay for the exact BTO rootlet
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the species, approximate response magnitudes, Table 1 definitions and Figure
    2a/b significance markers against the original. Distinguish the independent field
    plots from anatomical subsamples.
  - Match the forced canary to the reviewed projection plus one event and validate
    the history. Preserve the existing PREGO taxon, BTO parent and native identity.
limitations:
- The percentages are approximate visual estimates of the reported response relative
  to ambient plots, computed as 100 × (water addition minus ambient) / ambient. Figure
  2 marks both responses significant at p < 0.05 and depicts their standard errors.
  Raw means and exact effect sizes were not independently available from the workbook.
- Figure 2’s caption expands VD as vessel diameter. Table 1 and the measurement method
  define VD as vessel density, with counting area in the stele. AVD is the authors’
  distinct diameter variable.
- The study reports measurements from the first two distal root orders as a group.
  Root segments subsampled within each of four plots per arm do not add treatment
  replicates. The different 2015 regional transect and other plant species are outside
  this example.
- The PREGO taxon association, root parent and earlier unpublished strain-specific
  rootlet proposal are independent of these field grass roots. The anatomical outcomes
  are tissue structure; hydraulic conductivity and flux were not measured.
```
