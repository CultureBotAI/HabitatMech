# Intertidal soil contexts: labeled glucose carbon recovered in gases

- Review: 20261211T155307Z-intertidal-soil-glucose-carbon-tracer
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T15:50:12.454688Z
- Finished UTC: 2026-12-11T15:53:07Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two graph contexts use the same tidally flushed tall-Spartina soil experiment. Measured carbon-14 in separated gas fractions supports glucose-carbon transfer to carbon dioxide and methane. The graphs preserve shared-study provenance and do not infer field rates, sulfate-effect magnitudes or causal vegetation contrasts.

## Scope And Provenance

Both whole records, exact native input rows, all six proposed edges, all five original article pages and both complete private projections.

Selection: Intertidal salt-marsh soil and broader intertidal-zone soil owners; separate from the frozen thirty-owner application.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.22385a9b81 | data/habitats/terrestrial/salt_marsh__3c0519d1.yaml | generated | intertidal salt marsh soil |
| habitatmech:GOLD.38f7a3c934 | data/habitats/terrestrial/intertidal_zone__37facab6.yaml | generated | intertidal zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.22385a9b81 | passed | True | habitatmech:GOLD.22385a9b81 | Terminal exit 0; log SHA256 f74d56e6924fc709ba34144786c8307782ba01c86da6388ad273b96ccbdc6eba |
| baseline-strict habitatmech:GOLD.22385a9b81 | passed | True | habitatmech:GOLD.22385a9b81 | Terminal exit 0; log SHA256 05943a58e880f78ea24e5c5afde19d6a3721632ce90d5a387f95941ef6cd390c |
| candidate-schema habitatmech:GOLD.38f7a3c934 | passed | True | habitatmech:GOLD.38f7a3c934 | Terminal exit 0; log SHA256 b3122424e74cf358d37b905ff54dceab75d5b1509061565ddd0001edc72799dc |
| baseline-strict habitatmech:GOLD.38f7a3c934 | passed | True | habitatmech:GOLD.38f7a3c934 | Terminal exit 0; log SHA256 200e8afd8171644cf27adb3c6ac1904b14b5ce072a881f4aa1f770dd1076e3f6 |
| Complete native conservation proof | passed | True | habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934 | All 3217 other complete concepts and all other target fields are identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934 | Actual events/history, forced canaries, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Tidal soil material and hierarchy

identity: supported. Targets: habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934.

The source explicitly identifies marsh soil and tidal flushing of the selected tall-Spartina material. That sample illustrates both the narrower salt-marsh soil and its broader intertidal-soil class. Their identities and hierarchy remain distinct; no horizon is inferred from depth.

### Carbon-source transfer

graph: supported. Targets: habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934.

One habitat exposure edge and two tracer-carbon-transfer edges per graph are supported by original sampling, tracer Methods and positive gas-fraction radioactivity. The direction is from supplied glucose carbon to the measured labeled products, not from observational abundance or vegetation differences.

### Sulfate labeling ambiguity and causal limits

evidence: supported. Targets: habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934.

The displayed Table 1 does not clearly label its two blocks by sulfate regime. Neither block is assigned a numeric sulfate effect. Positive tracer recovery is supported in both TS blocks independently of that ambiguity. No ambient rate, complete carbon budget, unique organism or intermediate pathway is asserted.

### One study and separate source observations

provenance: supported. Targets: habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934.

Two contextual graph projections reuse one TS experiment, not two independent studies. Six laboratory samples are not asserted to be independent marsh sites. Native 34- and 50-ORGANISM observations and the two-node provenance note remain separately preserved.

### Original source access

evidence: supported. Targets: habitatmech:GOLD.22385a9b81, habitatmech:GOLD.38f7a3c934.

Valency and primary PubMed/PMC establish article identity. Five original PMC page scans were validated and visually read in full; Table 1 and tidal-flushing text were inspected directly. Scans remain local and unregistered because no redistribution license was established.

## Findings

### F1: Two intertidal soil records lack bounded carbon-flow graphs

minor / open / confirmed; issue key: intertidal-soil-tracer-supported-graph-gaps.

Add two explicitly shared-study graph contexts with source-carbon transfer edges and the stated assay limits. Preserve distinct native identities, broader-parent relationships and original source counts.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the two intertidal soil graphs against the actual later base.

- Preserve distinct soil identities, parent relationships and source observations.
- Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
- Inspect all six edges in forced canaries, preserving carrier-versus-tracer and shared-study distinctions.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole records and exact authoritative rows | supports | Intertidal salt-marsh soil retains soil and intertidal-soil parents, while intertidal-zone soil retains the soil parent. Their 34 and 50 ORGANISM observations remain separate. The broader path has two GOLD node IDs but one source concept; neither source counts nor study replication are summed. |
| E2 | https://doi.org/10.1128/aem.39.4.877-881.1980; Original scanned page 877, sampling and incubation Methods | supports | The selected tall-Spartina soil comes from 0-2 cm at Sapelo Island. Argon-flushed slurries receive artificial seawater and labeled glucose after an initial incubation. The short-Spartina depths and separate acetate arms are excluded. |
| E3 | https://doi.org/10.1128/aem.39.4.877-881.1980; Original scanned page 878, tracer measurement and Table 1 | supports | Gas separation, combustion/trapping and scintillation detect glucose-derived carbon-14 in carbon dioxide and methane in both displayed TS glucose blocks. Glucose stock contains unlabeled carrier with tracer activity 2 microcuries/mL; total glucose concentration is distinct from isotope activity. Table means and standard errors use six samples. |
| E4 | https://doi.org/10.1128/aem.39.4.877-881.1980; Original scanned page 881, tidal-water context | supports | The authors explicitly describe tidal-water flushing through tall-Spartina soils. This supplies the intertidal setting for the selected material, rather than transferring a generic marsh label or the contrasting short-Spartina hydrology. |
| E5 | https://doi.org/10.1128/aem.39.4.877-881.1980; Original scanned page 880, interpretation and limits | supports | The source discusses different carbon fates and warns that substrate concentrations exceed ambient conditions. It does not isolate a unique taxon or intermediate pathway. The new graphs record carbon transfer, not a field-rate enhancement or a causal effect of vegetation height. |
| E6 | src/habitatmech/seed.py; Complete two-owner native conservation proof | supports | Only the two target causal_graphs fields change. All 3217 other complete concepts and all other target fields remain identical. Four causal/strict checks and two closed-schema projected writes pass. |
| E7 | reviews/structured; Ignored-inclusive prior-review search | supports | All 4954 regular files under structured reviews, including hidden and ignored entries, were searched for exact identifiers, labels and source paths. No match was found; this is not a literature-absence or independent-review claim. |

## Limits And Additional Notes

- Private preparation outside frozen thirty-owner/twenty-eight-review plans; no maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw radioactivity measurements and carbon balances were not reanalyzed.
- The high-substrate anoxic slurry assay does not establish natural field rates, a microbial fraction from sterile controls or a uniquely resolved pathway.
- Displayed Table 1 sulfate-block labels are ambiguous. The graphs intentionally avoid a numeric sulfate-effect assignment.
- Two records reuse one experiment. Source observation counts and laboratory sample replication are distinct and are not added together.
- Library get returned exit 1; see the private receipt. This is not a claim of catalog absence.
- Original scans remain local and unregistered; no cloud publication is claimed.
- Full clean-baseline QC remains active; actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T155307Z-intertidal-soil-glucose-carbon-tracer
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Intertidal soil contexts: labeled glucose carbon recovered in gases'
started_at: '2026-12-11T15:50:12.454688Z'
finished_at: '2026-12-11T15:53:07Z'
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
summary: Two graph contexts use the same tidally flushed tall-Spartina soil experiment.
  Measured carbon-14 in separated gas fractions supports glucose-carbon transfer to
  carbon dioxide and methane. The graphs preserve shared-study provenance and do not
  infer field rates, sulfate-effect magnitudes or causal vegetation contrasts.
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
  - path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
    sha256: 629720a0a12ded7b4c88fb1f8aa37416938e9b72dd83aaad4e68806964a6f8ec
    role: target
  - path: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
    sha256: 49bc1244eed248e86c3a072d94f81b41cb0275ac0e230c558d2021894199e031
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
- target_id: habitatmech:GOLD.22385a9b81
  path: data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  label: intertidal salt marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.38f7a3c934
  path: data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  label: intertidal zone soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Native causal overlay to create
scope:
  description: Both whole records, exact native input rows, all six proposed edges,
    all five original article pages and both complete private projections.
  selection: Intertidal salt-marsh soil and broader intertidal-zone soil owners; separate
    from the frozen thirty-owner application.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  exclusions:
  - target: Short-Spartina soil, acetate experiments, wetland-upland transitions and
      formal soil horizons
    reason: These are distinct experimental arms, contexts or unsupported horizon
      designations. The selected material is tall-Spartina soil at 0-2 cm with explicitly
      described tidal flushing.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole records and exact authoritative rows
  summary: Intertidal salt-marsh soil retains soil and intertidal-soil parents, while
    intertidal-zone soil retains the soil parent. Their 34 and 50 ORGANISM observations
    remain separate. The broader path has two GOLD node IDs but one source concept;
    neither source counts nor study replication are summed.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: bef7a385c0651c1e2de75899acd0e69f449b91f4e14792e5f0bd5fa9d3b90267
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/aem.39.4.877-881.1980
  locator: Original scanned page 877, sampling and incubation Methods
  summary: The selected tall-Spartina soil comes from 0-2 cm at Sapelo Island. Argon-flushed
    slurries receive artificial seawater and labeled glucose after an initial incubation.
    The short-Spartina depths and separate acetate arms are excluded.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: 79b8ab3bb0d8b72b496d0814a16dec4b169c9e795ac03da95cbaa5e806a33af6
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.39.4.877-881.1980
  locator: Original scanned page 878, tracer measurement and Table 1
  summary: Gas separation, combustion/trapping and scintillation detect glucose-derived
    carbon-14 in carbon dioxide and methane in both displayed TS glucose blocks. Glucose
    stock contains unlabeled carrier with tracer activity 2 microcuries/mL; total
    glucose concentration is distinct from isotope activity. Table means and standard
    errors use six samples.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: 54fd6d70013401751efa19322a1532004ff0d8a40b575d4fe3724f30366bbc5e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/aem.39.4.877-881.1980
  locator: Original scanned page 881, tidal-water context
  summary: The authors explicitly describe tidal-water flushing through tall-Spartina
    soils. This supplies the intertidal setting for the selected material, rather
    than transferring a generic marsh label or the contrasting short-Spartina hydrology.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: 3f98a87c1d4a6cc251a9c4c9b523ada67acee42bc738ea27b305a322c257e65b
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/aem.39.4.877-881.1980
  locator: Original scanned page 880, interpretation and limits
  summary: The source discusses different carbon fates and warns that substrate concentrations
    exceed ambient conditions. It does not isolate a unique taxon or intermediate
    pathway. The new graphs record carbon transfer, not a field-rate enhancement or
    a causal effect of vegetation height.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: d3da7225738244c1316bf1869ec9beba111752d2978ad01649d5579c06672d5c
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete two-owner native conservation proof
  summary: Only the two target causal_graphs fields change. All 3217 other complete
    concepts and all other target fields remain identical. Four causal/strict checks
    and two closed-schema projected writes pass.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: 58f2a062edec4d782b993919d7cf6885f4ec553044f5ad71662b1fadecae23f0
- evidence_id: E7
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review search
  summary: All 4954 regular files under structured reviews, including hidden and ignored
    entries, were searched for exact identifiers, labels and source paths. No match
    was found; this is not a literature-absence or independent-review claim.
  accessed_at: '2026-12-11T15:53:07Z'
  support: supports
  snapshot_sha256: ecedb7af831b06b6abc137116cbcd5407094546bf246b6858e2b45d628757f8d
findings:
- finding_id: F1
  issue_key: intertidal-soil-tracer-supported-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Two intertidal soil records lack bounded carbon-flow graphs
  description: Add two explicitly shared-study graph contexts with source-carbon transfer
    edges and the stated assay limits. Preserve distinct native identities, broader-parent
    relationships and original source counts.
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.22385a9b81
  command: just validate-causal .temp/soil-causal-20261210/intertidal-soil-pair-drafts-v2/salt_marsh__3c0519d1.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: Terminal exit 0; log SHA256 f74d56e6924fc709ba34144786c8307782ba01c86da6388ad273b96ccbdc6eba
- check_id: C2
  name: baseline-strict habitatmech:GOLD.22385a9b81
  command: just validate-strict data/habitats/terrestrial/salt_marsh__3c0519d1.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  summary: Terminal exit 0; log SHA256 05943a58e880f78ea24e5c5afde19d6a3721632ce90d5a387f95941ef6cd390c
- check_id: C3
  name: candidate-schema habitatmech:GOLD.38f7a3c934
  command: just validate-causal .temp/soil-causal-20261210/intertidal-soil-pair-drafts-v2/intertidal_zone__37facab6.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: Terminal exit 0; log SHA256 b3122424e74cf358d37b905ff54dceab75d5b1509061565ddd0001edc72799dc
- check_id: C4
  name: baseline-strict habitatmech:GOLD.38f7a3c934
  command: just validate-strict data/habitats/terrestrial/intertidal_zone__37facab6.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.38f7a3c934
  summary: Terminal exit 0; log SHA256 200e8afd8171644cf27adb3c6ac1904b14b5ce072a881f4aa1f770dd1076e3f6
- check_id: C5
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_intertidal_soil_pair_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  summary: All 3217 other complete concepts and all other target fields are identical.
- check_id: C6
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  summary: Actual events/history, forced canaries, regeneration and applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Tidal soil material and hierarchy
  outcome: supported
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The source explicitly identifies marsh soil and tidal flushing of the selected
    tall-Spartina material. That sample illustrates both the narrower salt-marsh soil
    and its broader intertidal-soil class. Their identities and hierarchy remain distinct;
    no horizon is inferred from depth.
- assessment_id: A2
  area: graph
  topic: Carbon-source transfer
  outcome: supported
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E2
  - E3
  summary: One habitat exposure edge and two tracer-carbon-transfer edges per graph
    are supported by original sampling, tracer Methods and positive gas-fraction radioactivity.
    The direction is from supplied glucose carbon to the measured labeled products,
    not from observational abundance or vegetation differences.
- assessment_id: A3
  area: evidence
  topic: Sulfate labeling ambiguity and causal limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E3
  - E5
  summary: The displayed Table 1 does not clearly label its two blocks by sulfate
    regime. Neither block is assigned a numeric sulfate effect. Positive tracer recovery
    is supported in both TS blocks independently of that ambiguity. No ambient rate,
    complete carbon budget, unique organism or intermediate pathway is asserted.
- assessment_id: A4
  area: provenance
  topic: One study and separate source observations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E1
  - E3
  - E6
  summary: Two contextual graph projections reuse one TS experiment, not two independent
    studies. Six laboratory samples are not asserted to be independent marsh sites.
    Native 34- and 50-ORGANISM observations and the two-node provenance note remain
    separately preserved.
- assessment_id: A5
  area: evidence
  topic: Original source access
  outcome: supported
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: Valency and primary PubMed/PMC establish article identity. Five original
    PMC page scans were validated and visually read in full; Table 1 and tidal-flushing
    text were inspected directly. Scans remain local and unregistered because no redistribution
    license was established.
actions:
- action_id: A1
  description: Re-prove and apply the two intertidal soil graphs against the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.22385a9b81
  - habitatmech:GOLD.38f7a3c934
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__3c0519d1.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_zone__37facab6.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve distinct soil identities, parent relationships and source observations.
  - Append two actual ADD_CAUSAL_GRAPH events and two append-only histories.
  - Inspect all six edges in forced canaries, preserving carrier-versus-tracer and
    shared-study distinctions.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates, then save a linked applied assessment.
limitations:
- Private preparation outside frozen thirty-owner/twenty-eight-review plans; no maintained
  application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw radioactivity measurements
  and carbon balances were not reanalyzed.
- The high-substrate anoxic slurry assay does not establish natural field rates, a
  microbial fraction from sterile controls or a uniquely resolved pathway.
- Displayed Table 1 sulfate-block labels are ambiguous. The graphs intentionally avoid
  a numeric sulfate-effect assignment.
- Two records reuse one experiment. Source observation counts and laboratory sample
  replication are distinct and are not added together.
- Library get returned exit 1; see the private receipt. This is not a claim of catalog
  absence.
- Original scans remain local and unregistered; no cloud publication is claimed.
- Full clean-baseline QC remains active; actual application gates remain pending.
links:
- https://doi.org/10.1128/aem.39.4.877-881.1980
- https://pubmed.ncbi.nlm.nih.gov/16345551/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC291437/
```
