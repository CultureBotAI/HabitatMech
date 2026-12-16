# Sediment observations and genomic evidence from four solar saltern studies

- Review: 20261216T020741Z-solar-saltern-sediment-evidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:01:09Z
- Finished UTC: 2026-12-16T02:07:41.097375Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The primary papers support extract salinity, marker occurrence and genome annotations at their named sites. They do not establish a shared expression or catalysis mechanism across those materials.

## Scope And Provenance

Four compound edges within the existing solar saltern sediment graph.

Selection: The aquatic GOLD sediment owner and its original site-specific evidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d9d8c58a7b | data/habitats/aquatic/solar_salterns_sediment.yaml | generated | solar saltern sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original record | passed | True | habitatmech:GOLD.d9d8c58a7b | The original record passed closed validation. |
| Original strict record | passed | True | habitatmech:GOLD.d9d8c58a7b | The existing graph-bearing record passed strict validation. |
| Revised overlay | passed | True | habitatmech:GOLD.d9d8c58a7b | The proposed six source-specific edges passed closed overlay validation. |
| One-owner projection | passed | True | habitatmech:GOLD.d9d8c58a7b | Only the selected record changed across all 3,218 native owners. Its projected record passed strict validation. |

## Scientific And Domain Assessments

### Sediment versus brine salinity and sequence composition

evidence: supported. Targets: habitatmech:GOLD.d9d8c58a7b.

The extracts and domain read fractions concern actual Siridao sediment. Salinity selection was not isolated.

### Crystallizer marker and lagoon rate

graph: supported. Targets: habitatmech:GOLD.d9d8c58a7b.

S’Avall E supports DNA-marker occurrence. Its neighboring overflow lagoon L supplies the separately measured rate.

### Site and material of genome annotations

graph: supported. Targets: habitatmech:GOLD.d9d8c58a7b.

The South Bay MAG concerns a former salt pond. The Sfax annotations concern sediment-derived isolates. No expression or whole-site causal activity was measured for these genes.

### Reference protein identity and family scope

evidence: supported. Targets: habitatmech:GOLD.d9d8c58a7b.

All four prior protein examples match their accessions. The zinc transporter from NRC-1 is a family example for the Sfax metal-ATPase annotations.

### Frozen GOLD source and existing context-parent finding

identity: supported. Targets: habitatmech:GOLD.d9d8c58a7b.

GOLD attests this marine sediment record through node 8055 and 42 organism assertions. The independent grounding question remains open.

## Findings

### F1: Four edges pool different compartments and infer unmeasured activity

major / open / confirmed; issue key: gold-d9d8c58a7b-saltern-cross-study-expression-and-catalysis.

The sediment graph treats brine ions as sediment chemistry, correlations as selection, gene sequences as expression, and predictions as measured enzyme contributions to whole-site processes.

## Recommended Actions And Acceptance Checks

### ACT1

Revise the four composite edges in the existing graph to represent the separately observed materials, measurements and gene annotations.

- Verify each new edge against the named site, compound, measurement or annotation and distinguish observed sequences from activity.
- Preserve the graph and habitat IDs, four reference protein identities, prior events, frozen counts and independent October finding.
- Regenerate the owner with the forced native canary and pass closed, strict, evidence and history validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/solar_salterns_sediment.yaml; Four original graph edges and protein examples | supports | The existing graph combines brine and sediment chemistry, infers guild selection, and attributes expression and multiple sediment processes to pooled observations. |
| E2 | https://doi.org/10.3389/fmicb.2020.01891; Sediment sampling; Table 1 footnote a; Fig. 2B and Table 2, sediment CP entries | supports | At Siridao, Goa, 0–5 cm sediments in the evaporator and crystallizer had extract salinities of 9.1% and 22.3% in February 2014, and 13.5% and 24.8% in May. The samples were measured as sediment/water extracts (1:5). The main ion-concentration entries belong to brine. Bacteria and archaea comprised approximately 40%/60% of crystallizer sediment amplicon reads initially and 51%/49% at peak harvest. These are read fractions from two sampling periods. |
| E3 | https://doi.org/10.1111/j.1758-2229.2009.00108.x; S’Avall site descriptions, Table 1, Fig. 5 deep-layer dsrAB markers and sulfate-reduction Results | supports | Harvested crystallizer station E and adjoining overflow-lagoon station L had 35% porewater salinity. Fig. 5 shows sediment dsrAB marker sequences for the 2–8 cm layer at both. Only station E is used as crystallizer evidence. The 155 mM sulfate concentration and the upper-8-cm mean sulfate-reduction rate of 4.4 ± 1.4 mmol m⁻² d⁻¹ belong to lagoon L. No rate is transferred to E or assigned to particular marker groups. Read in the original online author text. |
| E4 | https://doi.org/10.3390/genes12101609; Section 2.1; R1_A_D2, comparative genomics Results and Fig. 3 | supports | The SBSPR1A draft genome came from 5–15 cm depth in sediment of former industrial salt pond R1 in South San Francisco Bay. The sample chloride was reported as 97.2 ppt. DNA annotations support predicted methylamine pathway genes. Environmental associations between MAG abundance and previously measured bulk gas flux do not measure expression or allocate that flux to the reconstructed population. |
| E5 | https://doi.org/10.1007/s00792-022-01273-0; Sediment origin; Tables 2 and 3, annotated metal and potassium transport proteins | supports | Five sequenced Halobacterium salinarum isolates came from Sfax saltern sediment. Their genomes contain predicted potassium transport and copper-translocating ATPase genes. The study provides no in situ pond-sediment homeostasis, gene expression or ion-flux measurement. The reference NRC-1 zinc ATPase is a protein-family example only. |
| E6 | https://www.uniprot.org/uniprotkb/Q27RV8/entry; Q27RV8_9BACT curated accession, taxon, sequence length and CRC64 | supports | The previously recorded accession, protein name, taxon and sequence metadata matched the reference entry. It is a comparative protein and does not identify the protein expressed in a field sample. |
| E7 | https://www.uniprot.org/uniprotkb/A0AA51YMY0/entry; A0AA51YMY0_9EURY curated accession, taxon, sequence length and CRC64 | supports | The previously recorded accession, protein name, taxon and sequence metadata matched the reference entry. It is a comparative protein and does not identify the protein expressed in a field sample. |
| E8 | https://www.uniprot.org/uniprotkb/P57684/entry; KDPA_HALSA curated accession, taxon, sequence length and CRC64 | supports | The previously recorded accession, protein name, taxon and sequence metadata matched the reference entry. It is a comparative protein and does not identify the protein expressed in a field sample. |
| E9 | https://www.uniprot.org/uniprotkb/Q9HSN5/entry; Q9HSN5_HALSA curated accession, taxon, sequence length and CRC64 | supports | The previously recorded accession, protein name, taxon and sequence metadata matched the reference entry. It is a comparative protein and does not identify the protein expressed in a field sample. |
| E10 | reviews/structured/20261012T142054Z-solar_salterns_sediment/review.yaml; F1 about the unfixed GOLD intertidal-zone context parent | supports | The separate grounding question stays open for its original target and source. |

## Limits And Additional Notes

- The field comparisons and genomic annotations concern different materials in four coastal saltern systems. There is no shared intervention or shared sample series.
- Gene and marker occurrence support only the reported DNA-level observation. Reference proteins come from separate isolates. Neither abundance nor an annotation establishes in situ expression or a causal contribution to whole-site flux.
- The October F1 concerns the GOLD intertidal parent. Its original owner, status and evidence remain independent of this graph review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T020741Z-solar-saltern-sediment-evidence
kind: record
repository: CultureBotAI/HabitatMech
title: Sediment observations and genomic evidence from four solar saltern studies
started_at: '2026-12-16T02:01:09Z'
finished_at: '2026-12-16T02:07:41.097375Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the four primary papers, current protein
    metadata and a scoped native projection. An independent reader checked the site-specific
    chemistry, markers and genomic interpretations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/solar_salterns_sediment.yaml
    sha256: 848f0bd410131974c64163b7e687d8f2ae5ad2ae090555a8b96c8d56d01d89b1
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/aquatic/solar_salterns_sediment.yaml
    sha256: a700d9c6aeab7d7b3091032d996ecb847cc8b79d5a3f9e7c2b2beea5816559b2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T142054Z-solar_salterns_sediment/review.yaml
    sha256: 887ddf57e91ce6fc623c72b5636cd4f5203dbe885650bc238575f16d06eaaf6d
    role: context
targets:
- target_id: habitatmech:GOLD.d9d8c58a7b
  path: data/habitats/aquatic/solar_salterns_sediment.yaml
  kind: generated
  label: solar saltern sediment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solar_salterns_sediment.yaml
    role: Authoritative solar saltern sediment mechanism overlay
scope:
  description: Four compound edges within the existing solar saltern sediment graph.
  selection: The aquatic GOLD sediment owner and its original site-specific evidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d9d8c58a7b
summary: The primary papers support extract salinity, marker occurrence and genome
  annotations at their named sites. They do not establish a shared expression or catalysis
  mechanism across those materials.
checks:
- check_id: C1
  name: Original record
  command: just validate data/habitats/aquatic/solar_salterns_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  summary: The original record passed closed validation.
- check_id: C2
  name: Original strict record
  command: just validate-strict data/habitats/aquatic/solar_salterns_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  summary: The existing graph-bearing record passed strict validation.
- check_id: C3
  name: Revised overlay
  command: just validate-causal .temp/solar-saltern-sediment-evidence/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  summary: The proposed six source-specific edges passed closed overlay validation.
- check_id: C4
  name: One-owner projection
  command: just validate-strict .temp/solar-saltern-sediment-evidence/solar_salterns_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  summary: Only the selected record changed across all 3,218 native owners. Its projected
    record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/solar_salterns_sediment.yaml
  locator: Four original graph edges and protein examples
  summary: The existing graph combines brine and sediment chemistry, infers guild
    selection, and attributes expression and multiple sediment processes to pooled
    observations.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
  snapshot_sha256: 848f0bd410131974c64163b7e687d8f2ae5ad2ae090555a8b96c8d56d01d89b1
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2020.01891
  locator: Sediment sampling; Table 1 footnote a; Fig. 2B and Table 2, sediment CP
    entries
  summary: At Siridao, Goa, 0–5 cm sediments in the evaporator and crystallizer had
    extract salinities of 9.1% and 22.3% in February 2014, and 13.5% and 24.8% in
    May. The samples were measured as sediment/water extracts (1:5). The main ion-concentration
    entries belong to brine. Bacteria and archaea comprised approximately 40%/60%
    of crystallizer sediment amplicon reads initially and 51%/49% at peak harvest.
    These are read fractions from two sampling periods.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
  snapshot_sha256: c52618b10b0d485949f68119bfdf31763dbb0a90665c3d800c0b34583f6aaf3f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1758-2229.2009.00108.x
  locator: S’Avall site descriptions, Table 1, Fig. 5 deep-layer dsrAB markers and
    sulfate-reduction Results
  summary: Harvested crystallizer station E and adjoining overflow-lagoon station
    L had 35% porewater salinity. Fig. 5 shows sediment dsrAB marker sequences for
    the 2–8 cm layer at both. Only station E is used as crystallizer evidence. The
    155 mM sulfate concentration and the upper-8-cm mean sulfate-reduction rate of
    4.4 ± 1.4 mmol m⁻² d⁻¹ belong to lagoon L. No rate is transferred to E or assigned
    to particular marker groups. Read in the original online author text.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/genes12101609
  locator: Section 2.1; R1_A_D2, comparative genomics Results and Fig. 3
  summary: The SBSPR1A draft genome came from 5–15 cm depth in sediment of former
    industrial salt pond R1 in South San Francisco Bay. The sample chloride was reported
    as 97.2 ppt. DNA annotations support predicted methylamine pathway genes. Environmental
    associations between MAG abundance and previously measured bulk gas flux do not
    measure expression or allocate that flux to the reconstructed population.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
  snapshot_sha256: 36190e52978bcb3c977d02a42ba58e890c94a1164df0bf34a668b8132bbca688
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s00792-022-01273-0
  locator: Sediment origin; Tables 2 and 3, annotated metal and potassium transport
    proteins
  summary: Five sequenced Halobacterium salinarum isolates came from Sfax saltern
    sediment. Their genomes contain predicted potassium transport and copper-translocating
    ATPase genes. The study provides no in situ pond-sediment homeostasis, gene expression
    or ion-flux measurement. The reference NRC-1 zinc ATPase is a protein-family example
    only.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
  snapshot_sha256: 1887703cfd14a87ec2aad31a4c7c327f762472e9a22a7acb7e675651f92936fa
- evidence_id: E6
  kind: primary_source
  reference: https://www.uniprot.org/uniprotkb/Q27RV8/entry
  locator: Q27RV8_9BACT curated accession, taxon, sequence length and CRC64
  summary: The previously recorded accession, protein name, taxon and sequence metadata
    matched the reference entry. It is a comparative protein and does not identify
    the protein expressed in a field sample.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
- evidence_id: E7
  kind: primary_source
  reference: https://www.uniprot.org/uniprotkb/A0AA51YMY0/entry
  locator: A0AA51YMY0_9EURY curated accession, taxon, sequence length and CRC64
  summary: The previously recorded accession, protein name, taxon and sequence metadata
    matched the reference entry. It is a comparative protein and does not identify
    the protein expressed in a field sample.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
- evidence_id: E8
  kind: primary_source
  reference: https://www.uniprot.org/uniprotkb/P57684/entry
  locator: KDPA_HALSA curated accession, taxon, sequence length and CRC64
  summary: The previously recorded accession, protein name, taxon and sequence metadata
    matched the reference entry. It is a comparative protein and does not identify
    the protein expressed in a field sample.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
- evidence_id: E9
  kind: primary_source
  reference: https://www.uniprot.org/uniprotkb/Q9HSN5/entry
  locator: Q9HSN5_HALSA curated accession, taxon, sequence length and CRC64
  summary: The previously recorded accession, protein name, taxon and sequence metadata
    matched the reference entry. It is a comparative protein and does not identify
    the protein expressed in a field sample.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
- evidence_id: E10
  kind: prior_review
  reference: reviews/structured/20261012T142054Z-solar_salterns_sediment/review.yaml
  locator: F1 about the unfixed GOLD intertidal-zone context parent
  summary: The separate grounding question stays open for its original target and
    source.
  support: supports
  accessed_at: '2026-12-16T02:07:41.097375Z'
  snapshot_sha256: 887ddf57e91ce6fc623c72b5636cd4f5203dbe885650bc238575f16d06eaaf6d
assessments:
- assessment_id: A1
  area: evidence
  topic: Sediment versus brine salinity and sequence composition
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  evidence_ids:
  - E1
  - E2
  summary: The extracts and domain read fractions concern actual Siridao sediment.
    Salinity selection was not isolated.
- assessment_id: A2
  area: graph
  topic: Crystallizer marker and lagoon rate
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  evidence_ids:
  - E3
  summary: S’Avall E supports DNA-marker occurrence. Its neighboring overflow lagoon
    L supplies the separately measured rate.
- assessment_id: A3
  area: graph
  topic: Site and material of genome annotations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  evidence_ids:
  - E4
  - E5
  summary: The South Bay MAG concerns a former salt pond. The Sfax annotations concern
    sediment-derived isolates. No expression or whole-site causal activity was measured
    for these genes.
- assessment_id: A4
  area: evidence
  topic: Reference protein identity and family scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  evidence_ids:
  - E6
  - E7
  - E8
  - E9
  summary: All four prior protein examples match their accessions. The zinc transporter
    from NRC-1 is a family example for the Sfax metal-ATPase annotations.
- assessment_id: A5
  area: identity
  topic: Frozen GOLD source and existing context-parent finding
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  evidence_ids:
  - E1
  - E10
  summary: GOLD attests this marine sediment record through node 8055 and 42 organism
    assertions. The independent grounding question remains open.
findings:
- finding_id: F1
  issue_key: gold-d9d8c58a7b-saltern-cross-study-expression-and-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Four edges pool different compartments and infer unmeasured activity
  description: The sediment graph treats brine ions as sediment chemistry, correlations
    as selection, gene sequences as expression, and predictions as measured enzyme
    contributions to whole-site processes.
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solar_salterns_sediment.yaml
    role: Authoritative solar saltern sediment mechanism overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
actions:
- action_id: ACT1
  description: Revise the four composite edges in the existing graph to represent
    the separately observed materials, measurements and gene annotations.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.d9d8c58a7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solar_salterns_sediment.yaml
    role: Authoritative solar saltern sediment mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify each new edge against the named site, compound, measurement or annotation
    and distinguish observed sequences from activity.
  - Preserve the graph and habitat IDs, four reference protein identities, prior events,
    frozen counts and independent October finding.
  - Regenerate the owner with the forced native canary and pass closed, strict, evidence
    and history validation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T142054Z-solar_salterns_sediment
  relationship: Preserves the separate open intertidal-zone context-parent finding.
limitations:
- The field comparisons and genomic annotations concern different materials in four
  coastal saltern systems. There is no shared intervention or shared sample series.
- Gene and marker occurrence support only the reported DNA-level observation. Reference
  proteins come from separate isolates. Neither abundance nor an annotation establishes
  in situ expression or a causal contribution to whole-site flux.
- The October F1 concerns the GOLD intertidal parent. Its original owner, status and
  evidence remain independent of this graph review.
```
