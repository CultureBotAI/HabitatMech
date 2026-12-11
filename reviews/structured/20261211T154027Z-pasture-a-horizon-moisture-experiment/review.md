# Pasture A horizon: measured and isotope-inferred nitrogen-gas responses

- Review: 20261211T154027Z-pasture-a-horizon-moisture-experiment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T15:33:04.241898Z
- Finished UTC: 2026-12-11T15:40:27Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The source explicitly samples pasture A-horizon soil. The proposed graph records a controlled moisture contrast under equal urea addition, preserving the difference between measured N2O emission and isotope-inferred codenitrification N2. It makes no unsupported microbial, oxygen-mediated or field-scale causal claim.

## Scope And Provenance

Whole record, exact native input rows, all three proposed edges, original source methods and results, the author correction and the complete private projection.

Selection: The remaining pasture A-horizon owner, separate from the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ed11bccaa8 | data/habitats/terrestrial/pasture_soil_a_horizon.yaml | generated | pasture soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.ed11bccaa8 | Terminal exit 0; log SHA256 b509477dd306bd63c91987f4387ce646179776b4f173e4e4672cd533cf7b1aa0 |
| baseline-strict | passed | True | habitatmech:GOLD.ed11bccaa8 | Terminal exit 0; log SHA256 a6134a1739967d3582322f2f00579e69d2767db44a6be0093772adaec67be24a |
| Complete native conservation proof | passed | True | habitatmech:GOLD.ed11bccaa8 | All 3218 other complete concepts and all other target fields are identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.ed11bccaa8 | Actual events/history, forced canary, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Explicit horizon scope and native identity

identity: supported. Targets: habitatmech:GOLD.ed11bccaa8.

The author-designated A horizon at 5-20 cm matches the target. No depth-only horizon inference or transfer from the removed upper layer is needed. The ungrounded minted identity and soil-horizon parent remain intact.

### Controlled moisture responses

graph: supported. Targets: habitatmech:GOLD.ed11bccaa8.

The near-saturated and field-capacity +N arms differ in both cumulative N2O and operational codenitrification N2. Selected table rows and A/B comparison groups support the directions. Both flux endpoints use ENVIRONMENTAL_PARAMETER nodes, avoiding a claim of uniquely biological origin.

### Isotope inference and limits

evidence: supported. Targets: habitatmech:GOLD.ed11bccaa8.

Codenitrification is an inferred hybrid-N flux under denitrifying-pool and natural-abundance partner assumptions. No organism, enzyme, specific nitrogen donor or oxygen mediation is isolated. Conventional denitrification and the codenitrification proportion do not have significant moisture contrasts. The DOC-unit correction does not alter selected endpoints.

### Experimental and source units

provenance: supported. Targets: habitatmech:GOLD.ed11bccaa8.

Four repeatedly sampled laboratory cores per treatment are distinct from 112 total destructive-sampling cores and from independent pasture sites. The GOLD node attestation remains uncounted. Complete native-concept comparison preserves all other fields.

### Original-source registration

evidence: supported. Targets: habitatmech:GOLD.ed11bccaa8.

Both publisher PDFs have verified identity, intact bytes and explicit CC BY 4.0 licenses. Original downloads and rendered evidence pages remain private. The main article has a verified durable local library object and pending publication. Registration of the correction is tracked separately; no success is inferred from a running command.

## Findings

### F1: Pasture A horizon lacks a bounded evidence-backed graph

minor / open / confirmed; issue key: pasture-a-horizon-evidence-backed-graph-gap.

Add the three-edge moisture-response example with exact treatment, horizon, replication and isotope-assumption scope. Preserve all native identity and source fields.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the pasture A-horizon graph against the actual later base.

- Preserve exact horizon identity and all source observations.
- Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
- Inspect the forced canary with all three edges and isotope-inference limits.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact authoritative rows | supports | The minted pasture A horizon has the strictly broader soil-horizon parent, one reviewed source concept and one uncounted GOLD node attestation. The displaced generic leaf label remains excluded as an exact synonym. Raw organism, study and BioSample counts are zero; none are converted to experimental replication. |
| E2 | https://doi.org/10.1038/s41598-017-02278-y; Original PDF Methods pages 9-10; Results and Discussion pages 5-8 | supports | One dairy pasture supplies explicitly designated A-horizon soil. Four repacked cores per treatment provide repeated gas flux measurements after equal labeled urea addition at two moisture levels. N2O is measured by gas chromatography, whereas codenitrification N2 is inferred by isotope pairing with explicit assumptions and possible abiotic contributions. |
| E3 | https://doi.org/10.1038/s41598-017-02278-y; Visually inspected original Table 1, page 6 | supports | The +N near-saturated and field-capacity rows report N2O-N 3.99 versus 0.18 g N per square metre and inferred codenitrification N2-N 1.92 versus 0.26, both with distinct A/B groups. Conventional denitrification N2 has A/A groups, P = 0.0554. The prose gives 1.91 for the first codenitrification value; table values are retained explicitly. |
| E4 | https://doi.org/10.1038/s41598-018-22645-7; Original correction, page 1; original license, page 2 | supports | The correction fixes dissolved-organic-carbon Figure 3 units to micrograms per gram, not milligrams per gram. It does not change the gas-flux endpoints selected for the graph. Both original PDFs explicitly carry CC BY 4.0. |
| E5 | src/habitatmech/seed.py; Complete native-corpus isolation proof | supports | Only the target causal_graphs field changes. All 3218 other complete concepts and all other target fields remain identical. Candidate and baseline strict checks pass, and the private projection is written through closed-schema validation. |
| E6 | reviews/structured; Ignored-inclusive prior-review traversal | supports | All 4954 regular files under structured reviews, including hidden and ignored entries, were searched for the exact identifier, label and source path. No match was found. This is not a literature-absence or independent-review claim. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner/twenty-eight-review plans; no maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw isotope data and calculations were not reanalyzed.
- The single-pasture repacked-core assay used an extreme labeled-urea surrogate, not real urine or an intact field plot.
- Biological versus abiotic hybrid-N formation and organisms, enzymes, nucleophiles and mediation remain unresolved.
- Table values are used explicitly because the original prose differs for the first codenitrification cumulative value and presents additional marginal averages and significance statements.
- Original-source literature registration states: pasture-a-clough2017 = pending; pasture-a-clough2017-correction = registration still running; no terminal receipt. Pending is not publication success.
- Full clean-baseline QC remains active; application checks remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T154027Z-pasture-a-horizon-moisture-experiment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pasture A horizon: measured and isotope-inferred nitrogen-gas responses'
started_at: '2026-12-11T15:33:04.241898Z'
finished_at: '2026-12-11T15:40:27Z'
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
summary: The source explicitly samples pasture A-horizon soil. The proposed graph
  records a controlled moisture contrast under equal urea addition, preserving the
  difference between measured N2O emission and isotope-inferred codenitrification
  N2. It makes no unsupported microbial, oxygen-mediated or field-scale causal claim.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: b0f78e33392da6a84a30cd6ae0f03ace7ec93e452a84be55f17dea755236483e
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: 3d258c419b8d78b1c70c0d3061b87543daca1c6f0b29e8aea7ec7c9a37a8652f
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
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
  - path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
    sha256: f8fb656525bf83d5f4ebe611cdba951d1b73d64d09c4e60de9c3793ecd5943f5
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.ed11bccaa8
  path: data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  label: pasture soil A horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved horizon overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Native causal overlay to create
scope:
  description: Whole record, exact native input rows, all three proposed edges, original
    source methods and results, the author correction and the complete private projection.
  selection: The remaining pasture A-horizon owner, separate from the frozen thirty-owner
    application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ed11bccaa8
  exclusions:
  - target: Pasture O horizon, intact turf and other pasture soils
    reason: The source removed the upper 5 cm and explicitly sampled only the A horizon;
      the graph remains confined to the tested laboratory material.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact authoritative rows
  summary: The minted pasture A horizon has the strictly broader soil-horizon parent,
    one reviewed source concept and one uncounted GOLD node attestation. The displaced
    generic leaf label remains excluded as an exact synonym. Raw organism, study and
    BioSample counts are zero; none are converted to experimental replication.
  accessed_at: '2026-12-11T15:40:27Z'
  support: supports
  snapshot_sha256: b67aadb25907e62f305f0c74293b6393b3aaf948e6bb010420c5afd34cf7c5ec
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-02278-y
  locator: Original PDF Methods pages 9-10; Results and Discussion pages 5-8
  summary: One dairy pasture supplies explicitly designated A-horizon soil. Four repacked
    cores per treatment provide repeated gas flux measurements after equal labeled
    urea addition at two moisture levels. N2O is measured by gas chromatography, whereas
    codenitrification N2 is inferred by isotope pairing with explicit assumptions
    and possible abiotic contributions.
  accessed_at: '2026-12-11T15:40:27Z'
  support: supports
  snapshot_sha256: 372cbc74ab4f2237f0ed7c2cb17aceafce22185f611d3ce61d7b33b22a122a56
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-02278-y
  locator: Visually inspected original Table 1, page 6
  summary: The +N near-saturated and field-capacity rows report N2O-N 3.99 versus
    0.18 g N per square metre and inferred codenitrification N2-N 1.92 versus 0.26,
    both with distinct A/B groups. Conventional denitrification N2 has A/A groups,
    P = 0.0554. The prose gives 1.91 for the first codenitrification value; table
    values are retained explicitly.
  accessed_at: '2026-12-11T15:40:27Z'
  support: supports
  snapshot_sha256: fc04f3fe98a91e26a2602d7ee7da2100a2439a1f16fce91b1571ee9ff6502fad
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-018-22645-7
  locator: Original correction, page 1; original license, page 2
  summary: The correction fixes dissolved-organic-carbon Figure 3 units to micrograms
    per gram, not milligrams per gram. It does not change the gas-flux endpoints selected
    for the graph. Both original PDFs explicitly carry CC BY 4.0.
  accessed_at: '2026-12-11T15:40:27Z'
  support: supports
  snapshot_sha256: 32b0bf60c1795241fba5e83405bf0a2c3c004762b09a85dd0e230b1849848684
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete native-corpus isolation proof
  summary: Only the target causal_graphs field changes. All 3218 other complete concepts
    and all other target fields remain identical. Candidate and baseline strict checks
    pass, and the private projection is written through closed-schema validation.
  accessed_at: '2026-12-11T15:40:27Z'
  support: supports
  snapshot_sha256: 45d7e9e630ca0bddf079a72b65e84cfe08a0e1c9e99e60604442a6289bcbc0b0
- evidence_id: E6
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review traversal
  summary: All 4954 regular files under structured reviews, including hidden and ignored
    entries, were searched for the exact identifier, label and source path. No match
    was found. This is not a literature-absence or independent-review claim.
  accessed_at: '2026-12-11T15:40:27Z'
  support: supports
  snapshot_sha256: 53789bae83da0aa31f3ed2757a00658e1d7c2f7b4facb9e38dc07358623ba772
findings:
- finding_id: F1
  issue_key: pasture-a-horizon-evidence-backed-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Pasture A horizon lacks a bounded evidence-backed graph
  description: Add the three-edge moisture-response example with exact treatment,
    horizon, replication and isotope-assumption scope. Preserve all native identity
    and source fields.
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/pasture-a-horizon-drafts-v2/pasture_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: Terminal exit 0; log SHA256 b509477dd306bd63c91987f4387ce646179776b4f173e4e4672cd533cf7b1aa0
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/pasture_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: Terminal exit 0; log SHA256 a6134a1739967d3582322f2f00579e69d2767db44a6be0093772adaec67be24a
- check_id: C3
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_pasture_a_horizon_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: All 3218 other complete concepts and all other target fields are identical.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  summary: Actual events/history, forced canary, regeneration and applied gates remain
    pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Explicit horizon scope and native identity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E1
  - E2
  summary: The author-designated A horizon at 5-20 cm matches the target. No depth-only
    horizon inference or transfer from the removed upper layer is needed. The ungrounded
    minted identity and soil-horizon parent remain intact.
- assessment_id: A2
  area: graph
  topic: Controlled moisture responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E2
  - E3
  summary: The near-saturated and field-capacity +N arms differ in both cumulative
    N2O and operational codenitrification N2. Selected table rows and A/B comparison
    groups support the directions. Both flux endpoints use ENVIRONMENTAL_PARAMETER
    nodes, avoiding a claim of uniquely biological origin.
- assessment_id: A3
  area: evidence
  topic: Isotope inference and limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Codenitrification is an inferred hybrid-N flux under denitrifying-pool
    and natural-abundance partner assumptions. No organism, enzyme, specific nitrogen
    donor or oxygen mediation is isolated. Conventional denitrification and the codenitrification
    proportion do not have significant moisture contrasts. The DOC-unit correction
    does not alter selected endpoints.
- assessment_id: A4
  area: provenance
  topic: Experimental and source units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Four repeatedly sampled laboratory cores per treatment are distinct from
    112 total destructive-sampling cores and from independent pasture sites. The GOLD
    node attestation remains uncounted. Complete native-concept comparison preserves
    all other fields.
- assessment_id: A5
  area: evidence
  topic: Original-source registration
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  evidence_ids:
  - E2
  - E4
  summary: Both publisher PDFs have verified identity, intact bytes and explicit CC
    BY 4.0 licenses. Original downloads and rendered evidence pages remain private.
    The main article has a verified durable local library object and pending publication.
    Registration of the correction is tracked separately; no success is inferred from
    a running command.
actions:
- action_id: A1
  description: Re-prove and apply the pasture A-horizon graph against the actual later
    base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.ed11bccaa8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil_a_horizon.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve exact horizon identity and all source observations.
  - Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
  - Inspect the forced canary with all three edges and isotope-inference limits.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates, then save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner/twenty-eight-review plans; no
  maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw isotope data and calculations
  were not reanalyzed.
- The single-pasture repacked-core assay used an extreme labeled-urea surrogate, not
  real urine or an intact field plot.
- Biological versus abiotic hybrid-N formation and organisms, enzymes, nucleophiles
  and mediation remain unresolved.
- Table values are used explicitly because the original prose differs for the first
  codenitrification cumulative value and presents additional marginal averages and
  significance statements.
- 'Original-source literature registration states: pasture-a-clough2017 = pending;
  pasture-a-clough2017-correction = registration still running; no terminal receipt.
  Pending is not publication success.'
- Full clean-baseline QC remains active; application checks remain pending.
links:
- https://doi.org/10.1038/s41598-017-02278-y
- https://doi.org/10.1038/s41598-018-22645-7
- https://pubmed.ncbi.nlm.nih.gov/28526821/
```
