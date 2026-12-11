# Meadow ecosystem: P20 fertilizer effects on soil enzyme assays

- Review: 20261211T203856Z-meadow-ecosystem-p20-soil-assays
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T20:37:32.202737Z
- Finished UTC: 2026-12-11T20:38:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph records three measured soil enzyme-assay responses to a defined field fertilizer regime in an explicitly identified alpine meadow. Ecosystem identity and native source associations remain unchanged.

## Scope And Provenance

Whole maintained meadow ecosystem and exact native inputs; original experimental Methods, Results, enzyme Discussion and Figure 3; complete private generated projection.

Selection: One remaining meadow ecosystem owner in the frozen soil-route inventory, separate from meadow-soil material owners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000108 | data/habitats/terrestrial/meadow_ecosystem.yaml | generated | meadow ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000108 | Observed terminal exit 0; log SHA256 e4135b8b46ad49eb060dc5de2c0165929bce717b5fa8e501a43c1eaeb3e6d33d |
| baseline-strict | passed | True | ENVO:00000108 | Observed terminal exit 0; log SHA256 3612b6933e17e506072d65ab829926e09b1a693b6795a3a18454f5da6fac968b |
| Complete concept/document conservation | passed | True | ENVO:00000108 | One graph-only addition; all 3218 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | ENVO:00000108 | No maintained graph, actual event/history, forced canary or applied full gate yet. |

## Scientific And Domain Assessments

### Meadow environment and sampled soil

identity: supported. Targets: ENVO:00000108.

The authors explicitly identify the Hongyuan experimental setting as an alpine meadow. Soil assays are outcomes within that environment; the ecosystem is not merged with a soil-material owner.

### Dose-specific parallel responses

graph: supported. Targets: ENVO:00000108.

P20 versus CK increases invertase and phosphatase assay activity and decreases peroxidase activity. The original figure supports these selected contrasts. No enzyme-to-enzyme chain or fitted structural-equation mediator is treated as experimental evidence.

### Source units and replication

provenance: supported. Targets: ENVO:00000108.

Three sampled subplots per treatment remain the field replication unit. Composited cores, assay repeats, source strains and taxon associations are not substituted for experimental replicates or measured active taxa.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded meadow field-response graph on the later actual base.

- Preserve CLOSE/REVIEWED meadow identity, parent, source attestations and all 25 taxon associations.
- Keep P20/CK, August 2013 sampling, field replication and technical assay repeats explicit.
- Preserve parallel operational assay endpoints without inferring pure microbial origins, specific proteins or field nutrient fluxes.
- Append actual events/history, inspect a forced canary and full generated diff, pass all required gates and save the applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/meadow_ecosystem.yaml; Whole record and exact BacDive/native inputs | supports | The meadow ecosystem remains CLOSE and REVIEWED, distinct from soil material. Fifty-two STRAIN assertions, a 38-taxon candidate pool and 25 displayed associations are preserved. |
| E2 | https://doi.org/10.3389/fpls.2022.829381; Original Study Site, Experimental Design, Field Sampling and enzyme Methods | supports | The experiment is explicitly located in a Hongyuan alpine meadow. Seven fertilizer treatments had six designed replicate subplots; three randomly selected subplots per treatment were sampled in August 2013. Five soil cores were composited per subplot and three colorimetric assay repeats are technical replicates. |
| E3 | https://doi.org/10.3389/fpls.2022.829381; Original enzyme Results, Table 1 and visually inspected Figure 3 | supports | At P20 versus CK, invertase and phosphatase have higher values with nonoverlapping significance letters, while peroxidase is lower. The P30 phosphatase label ab overlaps the control b, so a broader high-dose claim in Discussion is not adopted. |
| E4 | src/habitatmech/seed.py; Complete generated projection and conserved concepts | supports | Only causal_graphs changes. All 3218 other complete concepts and every nongraph target field, including all 25 taxon associations, remain unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The seven arms are separate N or P doses with a shared unfertilized control, not a complete N-by-P factorial experiment.
- The selected whole fertilizer treatment includes calcium-superphosphate chemistry; an isolated elemental-phosphorus mechanism is not established.
- The paper gives colorimetric assay methods by reference but not complete incubation conditions in the inspected text. No missing protocol detail is invented.
- Plant, microbial and stabilized extracellular contributions are not separated, so activity is not equated with microbial biomass, expression of one protein or in situ mineralization.
- Figure 3 shows no significant P30 phosphatase increase over CK by its letter groups; the graph restricts that response to P20. It also makes no significant P10/P30 invertase-increase claim.
- The authors fitted statistical mediation models; their proposed plant, pH and PLFA pathways are not carried into the causal graph.
- Ignored-inclusive searches found no prior exact meadow target in the maintained overlay and structured-review roots; this is not a claim about unsurveyed external repositories.
- Ren et al. 2016 was screened as an alternative, but no graph from that source was selected. Its site is described as alpine grassland, its replication and P-value reporting require care, and its figure was not recovered.
- The selected XML and original Figure 3 are preserved privately with library-registration receipts. No shared-publication claim is made.
- Native review-bundle contract tests and all actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T203856Z-meadow-ecosystem-p20-soil-assays
kind: record
repository: CultureBotAI/HabitatMech
title: 'Meadow ecosystem: P20 fertilizer effects on soil enzyme assays'
started_at: '2026-12-11T20:37:32.202737Z'
finished_at: '2026-12-11T20:38:56Z'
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
summary: A private graph records three measured soil enzyme-assay responses to a defined
  field fertilizer regime in an explicitly identified alpine meadow. Ecosystem identity
  and native source associations remain unchanged.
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
  - path: data/habitats/terrestrial/meadow_ecosystem.yaml
    sha256: 6c544513b62532b100f1f4e8011bd9a21ea045aff8bb794b789e7b0f88e86961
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
- target_id: ENVO:00000108
  path: data/habitats/terrestrial/meadow_ecosystem.yaml
  label: meadow ecosystem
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
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained meadow ecosystem and exact native inputs; original
    experimental Methods, Results, enzyme Discussion and Figure 3; complete private
    generated projection.
  selection: One remaining meadow ecosystem owner in the frozen soil-route inventory,
    separate from meadow-soil material owners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000108
  exclusions:
  - target: Universal phosphorus responses, all meadows and isolated enzyme or microbial
      mediation
    reason: The selected randomized fertilizer contrast and operational assays do
      not establish those claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/meadow_ecosystem.yaml
  locator: Whole record and exact BacDive/native inputs
  summary: The meadow ecosystem remains CLOSE and REVIEWED, distinct from soil material.
    Fifty-two STRAIN assertions, a 38-taxon candidate pool and 25 displayed associations
    are preserved.
  accessed_at: '2026-12-11T20:38:56Z'
  support: supports
  snapshot_sha256: 27d1ac3bd3c02b87dacb20eafee028992ade1e2161e1b4c8a7436890a68ec776
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2022.829381
  locator: Original Study Site, Experimental Design, Field Sampling and enzyme Methods
  summary: The experiment is explicitly located in a Hongyuan alpine meadow. Seven
    fertilizer treatments had six designed replicate subplots; three randomly selected
    subplots per treatment were sampled in August 2013. Five soil cores were composited
    per subplot and three colorimetric assay repeats are technical replicates.
  accessed_at: '2026-12-11T20:38:56Z'
  support: supports
  snapshot_sha256: 6bd271a6bb54b98c9f9a304e8b59c166e63caa3aa97eed97b65adbde2942795c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2022.829381
  locator: Original enzyme Results, Table 1 and visually inspected Figure 3
  summary: At P20 versus CK, invertase and phosphatase have higher values with nonoverlapping
    significance letters, while peroxidase is lower. The P30 phosphatase label ab
    overlaps the control b, so a broader high-dose claim in Discussion is not adopted.
  accessed_at: '2026-12-11T20:38:56Z'
  support: supports
  snapshot_sha256: ece2f0f41409bcb4d1f014b0d43eae151a22167ad9bf60adb86e75f402d823be
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete generated projection and conserved concepts
  summary: Only causal_graphs changes. All 3218 other complete concepts and every
    nongraph target field, including all 25 taxon associations, remain unchanged.
  accessed_at: '2026-12-11T20:38:56Z'
  support: supports
  snapshot_sha256: 4dfacab902608919f5d731155f81c0cfeb2a8105c3ebdb7177d9875f2a65d06f
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/meadow-ecosystem-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: Observed terminal exit 0; log SHA256 e4135b8b46ad49eb060dc5de2c0165929bce717b5fa8e501a43c1eaeb3e6d33d
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/meadow_ecosystem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: Observed terminal exit 0; log SHA256 3612b6933e17e506072d65ab829926e09b1a693b6795a3a18454f5da6fac968b
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: One graph-only addition; all 3218 other complete concepts and all other
    target fields unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000108
  summary: No maintained graph, actual event/history, forced canary or applied full
    gate yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Meadow environment and sampled soil
  outcome: supported
  target_ids:
  - ENVO:00000108
  evidence_ids:
  - E1
  - E2
  summary: The authors explicitly identify the Hongyuan experimental setting as an
    alpine meadow. Soil assays are outcomes within that environment; the ecosystem
    is not merged with a soil-material owner.
- assessment_id: A2
  area: graph
  topic: Dose-specific parallel responses
  outcome: supported
  target_ids:
  - ENVO:00000108
  evidence_ids:
  - E2
  - E3
  summary: P20 versus CK increases invertase and phosphatase assay activity and decreases
    peroxidase activity. The original figure supports these selected contrasts. No
    enzyme-to-enzyme chain or fitted structural-equation mediator is treated as experimental
    evidence.
- assessment_id: A3
  area: provenance
  topic: Source units and replication
  outcome: supported
  target_ids:
  - ENVO:00000108
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Three sampled subplots per treatment remain the field replication unit.
    Composited cores, assay repeats, source strains and taxon associations are not
    substituted for experimental replicates or measured active taxa.
actions:
- action_id: A1
  description: Re-prove and apply the bounded meadow field-response graph on the later
    actual base.
  finding_ids: []
  target_ids:
  - ENVO:00000108
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve CLOSE/REVIEWED meadow identity, parent, source attestations and all 25
    taxon associations.
  - Keep P20/CK, August 2013 sampling, field replication and technical assay repeats
    explicit.
  - Preserve parallel operational assay endpoints without inferring pure microbial
    origins, specific proteins or field nutrient fluxes.
  - Append actual events/history, inspect a forced canary and full generated diff,
    pass all required gates and save the applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- The seven arms are separate N or P doses with a shared unfertilized control, not
  a complete N-by-P factorial experiment.
- The selected whole fertilizer treatment includes calcium-superphosphate chemistry;
  an isolated elemental-phosphorus mechanism is not established.
- The paper gives colorimetric assay methods by reference but not complete incubation
  conditions in the inspected text. No missing protocol detail is invented.
- Plant, microbial and stabilized extracellular contributions are not separated, so
  activity is not equated with microbial biomass, expression of one protein or in
  situ mineralization.
- Figure 3 shows no significant P30 phosphatase increase over CK by its letter groups;
  the graph restricts that response to P20. It also makes no significant P10/P30 invertase-increase
  claim.
- The authors fitted statistical mediation models; their proposed plant, pH and PLFA
  pathways are not carried into the causal graph.
- Ignored-inclusive searches found no prior exact meadow target in the maintained
  overlay and structured-review roots; this is not a claim about unsurveyed external
  repositories.
- Ren et al. 2016 was screened as an alternative, but no graph from that source was
  selected. Its site is described as alpine grassland, its replication and P-value
  reporting require care, and its figure was not recovered.
- The selected XML and original Figure 3 are preserved privately with library-registration
  receipts. No shared-publication claim is made.
- Native review-bundle contract tests and all actual application gates remain pending.
links:
- https://doi.org/10.3389/fpls.2022.829381
related_reviews: []
```
