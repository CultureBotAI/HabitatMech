# Loam and clay agricultural land: bounded sampled-soil DCD responses

- Review: 20261211T192937Z-agricultural-land-sampled-soil-dcd
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T19:24:58.387525Z
- Finished UTC: 2026-12-11T19:29:37Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two private graphs retain agricultural-ecosystem identities while documenting distinct sampled-soil DCD experiments. Loam uses the Hangzhou isotope incubation; clay uses the Qujing unlabelled incubation.

## Scope And Provenance

Both whole targets and native rows; agricultural context and measured texture; original treatment, extraction, qPCR and DNA-SIP Methods; relevant Results and Figures1-2,5-6; complete private projections.

Selection: The two native agricultural-land ecosystem owners distinguished by soil texture, outside frozen30 and future57.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.41a1abb4c2 | data/habitats/terrestrial/agricultural_land.yaml | generated | loam agricultural land |
| habitatmech:GOLD.9f684e44fb | data/habitats/terrestrial/agricultural_land__d3a12788.yaml | generated | clay-soil agricultural land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| loam-agland candidate-schema | passed | True | habitatmech:GOLD.41a1abb4c2 | Terminal exit0; log SHA256 0972318e574287802851a3a8bf14bccb1fb2d7aa8b34b795fcccf0bde9461182 |
| loam-agland baseline-strict | passed | True | habitatmech:GOLD.41a1abb4c2 | Terminal exit0; log SHA256 22e1361ff8b124cd145a1bb52b0199e64d8e15256175f4a842c8a981943f3c93 |
| clay-agland candidate-schema | passed | True | habitatmech:GOLD.9f684e44fb | Terminal exit0; log SHA256 4e8e4f89df3b315f080243c6ed7368b71e33ae597fd06b1518dc85ca2cbf4708 |
| clay-agland baseline-strict | passed | True | habitatmech:GOLD.9f684e44fb | Terminal exit0; log SHA256 f8628a5a65d4d8325d10e5ef5f2a466ce741c2feb5941d9c2eb3ec55629ef14f |
| Individual concept/document conservation | passed | True | habitatmech:GOLD.41a1abb4c2, habitatmech:GOLD.9f684e44fb | Both private one-owner proofs pass independently. No joint applied result is claimed. |
| Actual application gates | skipped | True | habitatmech:GOLD.41a1abb4c2, habitatmech:GOLD.9f684e44fb | No maintained graph, actual graph event/history or forced canary yet. |

## Scientific And Domain Assessments

### Land versus sampled material

identity: supported. Targets: habitatmech:GOLD.41a1abb4c2, habitatmech:GOLD.9f684e44fb.

Neither ecosystem owner is collapsed into a soil-material record. Agricultural context and measured texture establish bounded sample provenance.

### Separate experimental responses

graph: supported. Targets: habitatmech:GOLD.41a1abb4c2, habitatmech:GOLD.9f684e44fb.

Only intervention-supported endpoints are connected. HZ isotope labeling is not transferred to QJ; gene-copy abundance is not enzyme activity.

### Native data conservation

provenance: supported. Targets: habitatmech:GOLD.41a1abb4c2, habitatmech:GOLD.9f684e44fb.

Definitions, parent, synonyms, source counts and units, and non-graph target fields are unchanged in each private proof.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply both scoped graphs on the later actual base.

- Preserve ecosystem identity and separate source-observation units.
- Retain laboratory scope, explicit texture inference and study reuse disclosure.
- Keep HZ isotope evidence separate from QJ results.
- Append actual graph events/history; inspect forced canaries and complete generated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save applied assessments.

## Category Boundaries

- retain: habitatmech:GOLD.41a1abb4c2, habitatmech:GOLD.9f684e44fb. Loam and clay agricultural-land ecosystems are distinct texture-qualified owners. Preserve both and their distinction from soil-material records; shared publication evidence does not merge identities.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole loam agricultural-land record and exact native rows | supports | Ecosystem identity and ENVO:00000077 parent are preserved; one organism assertion is distinct from135 BioSamples and one study. |
| E2 | curation/term_requests.tsv; Whole clay agricultural-land record and exact native rows | supports | Ecosystem identity and ENVO:00000077 parent are preserved; eleven organism assertions are distinct from46 BioSamples and three studies. |
| E3 | https://doi.org/10.1038/ismej.2011.168; Final Introduction paragraph, Soil sampling, Table1, incubation and DNA-SIP Methods; selected Results | supports | All five soils are explicitly agricultural. HZ supports a loam example and QJ supports a clay example through measured texture. Intervention effects are confined to sampled-soil incubations. |
| E4 | https://doi.org/10.1038/ismej.2011.168; Figures5-6, HZ isotope incubation | supports | DCD produces four parallel nitrogen-pool, gene-copy and heavy-DNA responses; no mediation or field effect is assigned. |
| E5 | https://doi.org/10.1038/ismej.2011.168; Figures1-2, QJ panels | supports | DCD reduces nitrate accumulation and thaumarchaeal amoA copy abundance. Qujing was not the isotope-labeling soil. |
| E6 | src/habitatmech/seed.py; Individual complete concept/document proofs | supports | Each one-owner proof preserves all3218 other complete concepts and every non-graph target field. This is not a combined two-owner application proof. |

## Limits And Additional Notes

- Private preparation only; no maintained application, actual history or completion credit.
- Same-agent assessment, not independent review or raw-data reanalysis.
- Texture labels are curator inferences from measured particle-size fractions; the study does not manipulate texture.
- Agricultural context is explicit for all five source soils; the exact QJ crop is not reported and is not invented.
- The experiment uses sampled surface soil and bottles. No field response or land-use effect is claimed.
- The HZ graph reuses the same experiment as existing loam/orchard-soil and privately prepared agricultural-loam examples. These attachments are not independent experiments.
- QJ has no selected DNA-SIP or ammonium-response edge.
- Extractable nitrate is a net pool; amoA copy number is a DNA endpoint. Neither identifies the molecular target of DCD.
- Original article and HZ figures have verified durable local catalog objects with publication pending. Newly acquired QJ figure originals remain local because no redistribution license was verified. No source is represented as shared.
- The existing definition citation PMID27812029 resolves to DOI10.1038/srep36587 and provides land-use context only; it supplies no new causal edge.
- Alternative source screening found an explicit texture inconsistency in Ahmed2024 and unavailable complete Methods for Guo2026; neither is used here.
- Full applied gates remain pending after the baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T192937Z-agricultural-land-sampled-soil-dcd
kind: category
repository: CultureBotAI/HabitatMech
title: 'Loam and clay agricultural land: bounded sampled-soil DCD responses'
started_at: '2026-12-11T19:24:58.387525Z'
finished_at: '2026-12-11T19:29:37Z'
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
summary: Two private graphs retain agricultural-ecosystem identities while documenting
  distinct sampled-soil DCD experiments. Loam uses the Hangzhou isotope incubation;
  clay uses the Qujing unlabelled incubation.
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
  - path: data/habitats/terrestrial/agricultural_land.yaml
    sha256: a2e76c3e3d156948823f57c090d35b90993b1d0be40bec4aed0c76e0424be163
    role: target
  - path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
    sha256: a4ddfd2a887ba4aad9145964968f6af8fca21be9da697612ede6418628c02f28
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.41a1abb4c2
  path: data/habitats/terrestrial/agricultural_land.yaml
  label: loam agricultural land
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
    path: curation/causal_graphs/agricultural_land.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.9f684e44fb
  path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  label: clay-soil agricultural land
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
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Native causal overlay to create
scope:
  description: Both whole targets and native rows; agricultural context and measured
    texture; original treatment, extraction, qPCR and DNA-SIP Methods; relevant Results
    and Figures1-2,5-6; complete private projections.
  selection: The two native agricultural-land ecosystem owners distinguished by soil
    texture, outside frozen30 and future57.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  exclusions:
  - target: Field fertilizer effectiveness and causal texture contrasts
    reason: The selected interventions are laboratory incubations, and soil texture
      was not manipulated.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole loam agricultural-land record and exact native rows
  summary: Ecosystem identity and ENVO:00000077 parent are preserved; one organism
    assertion is distinct from135 BioSamples and one study.
  accessed_at: '2026-12-11T19:29:37Z'
  support: supports
  snapshot_sha256: bfb27b885a10fe893fac188783e45f0b70418a9d13eca76c3a517eeea6912206
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole clay agricultural-land record and exact native rows
  summary: Ecosystem identity and ENVO:00000077 parent are preserved; eleven organism
    assertions are distinct from46 BioSamples and three studies.
  accessed_at: '2026-12-11T19:29:37Z'
  support: supports
  snapshot_sha256: f4dbaf64770b9043096a2583b063c35a15b70532d7da1fb8f485565bb9c41b93
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Final Introduction paragraph, Soil sampling, Table1, incubation and DNA-SIP
    Methods; selected Results
  summary: All five soils are explicitly agricultural. HZ supports a loam example
    and QJ supports a clay example through measured texture. Intervention effects
    are confined to sampled-soil incubations.
  accessed_at: '2026-12-11T19:29:37Z'
  support: supports
  snapshot_sha256: 82b8ddede26491e409e68106d2eef4e80ffd80de153d389ae861dbf4debd6fa6
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Figures5-6, HZ isotope incubation
  summary: DCD produces four parallel nitrogen-pool, gene-copy and heavy-DNA responses;
    no mediation or field effect is assigned.
  accessed_at: '2026-12-11T19:29:37Z'
  support: supports
  snapshot_sha256: d6a48de2c3e9ede76088f8b0add08baa3e4922727568d65ff9adf9e4ad0e6daa
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Figures1-2, QJ panels
  summary: DCD reduces nitrate accumulation and thaumarchaeal amoA copy abundance.
    Qujing was not the isotope-labeling soil.
  accessed_at: '2026-12-11T19:29:37Z'
  support: supports
  snapshot_sha256: 391f38b64ac2f3ec3245ee7d55886163b467bd70228266f63b088d192073030c
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Individual complete concept/document proofs
  summary: Each one-owner proof preserves all3218 other complete concepts and every
    non-graph target field. This is not a combined two-owner application proof.
  accessed_at: '2026-12-11T19:29:37Z'
  support: supports
  snapshot_sha256: 76f4a188fbd33b7407f6e1db692c39887632e384e3fde62b12e7b36489ccdae8
findings: []
checks:
- check_id: C1
  name: loam-agland candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/loam-agland-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  summary: Terminal exit0; log SHA256 0972318e574287802851a3a8bf14bccb1fb2d7aa8b34b795fcccf0bde9461182
- check_id: C2
  name: loam-agland baseline-strict
  command: just validate-strict data/habitats/terrestrial/agricultural_land.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  summary: Terminal exit0; log SHA256 22e1361ff8b124cd145a1bb52b0199e64d8e15256175f4a842c8a981943f3c93
- check_id: C3
  name: clay-agland candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/clay-agland-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: Terminal exit0; log SHA256 4e8e4f89df3b315f080243c6ed7368b71e33ae597fd06b1518dc85ca2cbf4708
- check_id: C4
  name: clay-agland baseline-strict
  command: just validate-strict data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: Terminal exit0; log SHA256 f8628a5a65d4d8325d10e5ef5f2a466ce741c2feb5941d9c2eb3ec55629ef14f
- check_id: C5
  name: Individual concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  summary: Both private one-owner proofs pass independently. No joint applied result
    is claimed.
- check_id: C6
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  summary: No maintained graph, actual graph event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Land versus sampled material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Neither ecosystem owner is collapsed into a soil-material record. Agricultural
    context and measured texture establish bounded sample provenance.
- assessment_id: A2
  area: graph
  topic: Separate experimental responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Only intervention-supported endpoints are connected. HZ isotope labeling
    is not transferred to QJ; gene-copy abundance is not enzyme activity.
- assessment_id: A3
  area: provenance
  topic: Native data conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Definitions, parent, synonyms, source counts and units, and non-graph target
    fields are unchanged in each private proof.
actions:
- action_id: A1
  description: Re-prove and apply both scoped graphs on the later actual base.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve ecosystem identity and separate source-observation units.
  - Retain laboratory scope, explicit texture inference and study reuse disclosure.
  - Keep HZ isotope evidence separate from QJ results.
  - Append actual graph events/history; inspect forced canaries and complete generated
    diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save applied assessments.
limitations:
- Private preparation only; no maintained application, actual history or completion
  credit.
- Same-agent assessment, not independent review or raw-data reanalysis.
- Texture labels are curator inferences from measured particle-size fractions; the
  study does not manipulate texture.
- Agricultural context is explicit for all five source soils; the exact QJ crop is
  not reported and is not invented.
- The experiment uses sampled surface soil and bottles. No field response or land-use
  effect is claimed.
- The HZ graph reuses the same experiment as existing loam/orchard-soil and privately
  prepared agricultural-loam examples. These attachments are not independent experiments.
- QJ has no selected DNA-SIP or ammonium-response edge.
- Extractable nitrate is a net pool; amoA copy number is a DNA endpoint. Neither identifies
  the molecular target of DCD.
- Original article and HZ figures have verified durable local catalog objects with
  publication pending. Newly acquired QJ figure originals remain local because no
  redistribution license was verified. No source is represented as shared.
- The existing definition citation PMID27812029 resolves to DOI10.1038/srep36587 and
  provides land-use context only; it supplies no new causal edge.
- Alternative source screening found an explicit texture inconsistency in Ahmed2024
  and unavailable complete Methods for Guo2026; neither is used here.
- Full applied gates remain pending after the baseline TSV repair.
links:
- https://doi.org/10.1038/ismej.2011.168
- https://pubmed.ncbi.nlm.nih.gov/27812029/
related_reviews: []
boundary_decisions:
- action: retain
  target_ids:
  - habitatmech:GOLD.41a1abb4c2
  - habitatmech:GOLD.9f684e44fb
  evidence_ids:
  - E1
  - E2
  - E3
  rationale: Loam and clay agricultural-land ecosystems are distinct texture-qualified
    owners. Preserve both and their distinction from soil-material records; shared
    publication evidence does not merge identities.
```
