# Unclassified riparian source: definition and material-scope evidence gap

- Review: 20261212T064504Z-riparian-public-source-identity-gap
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T06:38:00Z
- Finished UTC: 2026-12-12T06:45:04Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The exact source owner remains unresolved: its authored classification-absence condition lacks support, and current GOLD material witnesses include both riparian soil and pond microbial mats. Preserve the prior citation correction and distinct source identity while withholding a source-wide graph.

## Scope And Provenance

Whole unchanged target and exact maintained rows; current public-source material witnesses and target-specific prior scientific assessments.

Selection: One unresolved owner from the frozen soil-route inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0a25c948fa | data/habitats/terrestrial/riparian_soil.yaml | generated | unclassified riparian soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native source capture and unchanged target | passed | True | habitatmech:GOLD.0a25c948fa | Inspect session 48819 exited zero with 17 tracked input hashes at 69588b4. The target matches the selected-metadata snapshot SHA256 7ca7a3911415822f768fd7c741d168d31148258cd9296ac8c0a44821b67fbcd0. |
| Current full repository QC | unavailable | True | habitatmech:GOLD.0a25c948fa | Existing session 57253 is still live on the frozen baseline. No terminal pass or new applied correction is claimed. |

## Scientific And Domain Assessments

### Source path versus authored restriction

identity: concern. Targets: habitatmech:GOLD.0a25c948fa.

Neither the specific classification-absence restriction nor a universal soil-only source-member scope is established by the inspected path and current metadata. The five mat witnesses are positive evidence requiring adjudication.

### Preserved citation correction

evidence: supported. Targets: habitatmech:GOLD.0a25c948fa.

The current maintained notes preserve the applied riparian-context references. This review introduces a distinct identity-scope finding and does not change the prior multi-target citation disposition.

### Mechanism applicability

graph: unknown. Targets: habitatmech:GOLD.0a25c948fa.

Existing riparian soil assays remain bounded leads. A current database attestation, zero Organism matches or a source-branch label cannot establish a causal edge for this unresolved owner.

## Findings

### F1: Authored classification condition and source material scope remain unsupported

major / open / confirmed; issue key: habitatmech-gold.0a25c948fa-unclassified-material-scope.

The authored absence of pedological or vegetation classification is more specific than the source path. Current exact-node BioSamples also include five explicitly named microbial-mat samples from backwater ponds alongside riparian soil samples. These are concrete source-scope concerns, not evidence that every historical member is misclassified or that the owner should be merged with another riparian record. A defensible definition and source-member treatment must be established before assigning a mechanism to this owner.

## Recommended Actions And Acceptance Checks

### A1

Resolve the exact-node material witnesses and the authored classification-absence restriction through native inputs. Determine whether source exceptions, a revised supported definition or a reviewed split is needed; do not invent a replacement merely to attach a graph.

- Preserve the frozen source path, units and all existing citation corrections.
- Use exact material evidence and explicitly adjudicate the five pond-mat witnesses and the relationship to the separate Riparian zone owner.
- For any supported curation, append native history, inspect a forced canary, regenerate and pass the required corpus, strict, history and full QC gates.
- Add only a scoped experimental mechanism whose material and treatment match the resolved owner.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_soil.yaml; Whole generated record and exact decision, definition and source-label exclusion rows; native input capture at 69588b4 | supports | The definition turns the middle GOLD Unclassified path component into an absence of pedological-horizon or vegetation-subclass assignment. The maintained notes assert distinctness from the separate Riparian zone source branch. The path itself does not state that specific absence condition. |
| E2 | https://gold.jgi.doe.gov/download?mode=site_excel; Validated 2026-12-11 public workbook; exact ecosystem node 5244; 132 BioSample material names/sites, linked project and study context | context_only | The current exact-path entries include 16 Cottonwood Creek riparian topsoil samples, 111 Lancang riparian-soil samples and five North Slope microbial-mat samples from freshwater river backwater pond material. The last five are Gb0280648 through Gb0280652. The positive mat witnesses require reconciliation before treating every current source member as the same soil matrix. No sample is asserted to be classified or unclassified pedologically solely from these names. |
| E3 | reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml; Previously applied citation disposition F1 and target-specific assessments A1, A2 and A5; limitations read | context_only | The unrelated surgery/chemistry reference pair was already corrected. That resolved finding is not reopened or superseded here. The earlier assessment retained an identity/applicability gap. Its inspected Manis and Roley sources support bounded riparian-soil contexts, without establishing the absence-of-classification condition or a universal source-wide mechanism. |
| E4 | https://gold.jgi.doe.gov/download?mode=site_excel; Complete 533619-row current Organism worksheet scan for nine unresolved owners; exact node 5244 for this target | context_only | No current Organism row matched this node. This adds no positive mechanism evidence and does not establish historical absence, resolve the 132 current BioSample witnesses, or justify replacing the frozen inventory. |

## Limits And Additional Notes

- This draft is private and unsaved. No maintained record, table, overlay, history or GitHub issue changes are made.
- The current 132 BioSamples and zero Organism rows are distinct source units and snapshots; no ecological or historical absence is inferred.
- The five pond-mat names establish a source-scope concern, not a complete material characterization or a universal rejection of the historical soil class.
- Prior paper assessments are reused only within their stated scope. No new full-paper, supplementary-data, taxon or protein audit is claimed.
- The prior resolved citation finding affects two owners and is not superseded by this single-owner assessment.
- The whole GOLD workbook remains private because it includes unrelated contacts. Selected material evidence excludes contacts and precise coordinates.
- Graph coverage remains incomplete; the prepared sixteen-graph batch does not include this owner.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T064504Z-riparian-public-source-identity-gap
kind: record
repository: CultureBotAI/HabitatMech
title: 'Unclassified riparian source: definition and material-scope evidence gap'
started_at: '2026-12-12T06:38:00Z'
finished_at: '2026-12-12T06:45:04Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source-scope assessment; no independent peer review
    or new whole-paper analysis.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'The exact source owner remains unresolved: its authored classification-absence
  condition lacks support, and current GOLD material witnesses include both riparian
  soil and pond microbial mats. Preserve the prior citation correction and distinct
  source identity while withholding a source-wide graph.'
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: 7ca7a3911415822f768fd7c741d168d31148258cd9296ac8c0a44821b67fbcd0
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
    sha256: c19c1678d9788e8e1405835c38a6e84b2d03724e05f7d45333590a265017f56e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.0a25c948fa
  path: data/habitats/terrestrial/riparian_soil.yaml
  label: unclassified riparian soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Displaced source-label treatment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source path and node identity
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation
scope:
  description: Whole unchanged target and exact maintained rows; current public-source
    material witnesses and target-specific prior scientific assessments.
  selection: One unresolved owner from the frozen soil-route inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0a25c948fa
  exclusions:
  - target: Complete historical source-member reconstruction
    reason: The current public workbook is a later snapshot; it is not substituted
      for frozen inventories.
  - target: Every genomic and accession field of all 132 BioSamples
    reason: Material names/sites and selected exact links were read. A comprehensive
      field-level source audit is not claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_soil.yaml
  locator: Whole generated record and exact decision, definition and source-label
    exclusion rows; native input capture at 69588b4
  summary: The definition turns the middle GOLD Unclassified path component into an
    absence of pedological-horizon or vegetation-subclass assignment. The maintained
    notes assert distinctness from the separate Riparian zone source branch. The path
    itself does not state that specific absence condition.
  accessed_at: '2026-12-12T06:45:04Z'
  support: supports
  snapshot_sha256: 5475c1591c7437c3bd1e963c8dba4d82aecdb1da248195a81ffed631c82ee8bb
- evidence_id: E2
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Validated 2026-12-11 public workbook; exact ecosystem node 5244; 132 BioSample
    material names/sites, linked project and study context
  summary: The current exact-path entries include 16 Cottonwood Creek riparian topsoil
    samples, 111 Lancang riparian-soil samples and five North Slope microbial-mat
    samples from freshwater river backwater pond material. The last five are Gb0280648
    through Gb0280652. The positive mat witnesses require reconciliation before treating
    every current source member as the same soil matrix. No sample is asserted to
    be classified or unclassified pedologically solely from these names.
  accessed_at: '2026-12-12T06:45:04Z'
  support: context_only
  snapshot_sha256: 798323864efe5dc512d7fd22a3d82f5c59fac92c2389ce93a3771244c08e2d71
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
  locator: Previously applied citation disposition F1 and target-specific assessments
    A1, A2 and A5; limitations read
  summary: The unrelated surgery/chemistry reference pair was already corrected. That
    resolved finding is not reopened or superseded here. The earlier assessment retained
    an identity/applicability gap. Its inspected Manis and Roley sources support bounded
    riparian-soil contexts, without establishing the absence-of-classification condition
    or a universal source-wide mechanism.
  accessed_at: '2026-12-12T06:45:04Z'
  support: context_only
  snapshot_sha256: c19c1678d9788e8e1405835c38a6e84b2d03724e05f7d45333590a265017f56e
- evidence_id: E4
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Complete 533619-row current Organism worksheet scan for nine unresolved
    owners; exact node 5244 for this target
  summary: No current Organism row matched this node. This adds no positive mechanism
    evidence and does not establish historical absence, resolve the 132 current BioSample
    witnesses, or justify replacing the frozen inventory.
  accessed_at: '2026-12-12T06:45:04Z'
  support: context_only
  snapshot_sha256: 4b3625051eddc0a1ecfb15bf9b143eef76c8bc0dfe5af3dc3ed35b3dd3a2400d
checks:
- check_id: C1
  name: Native source capture and unchanged target
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: Inspect session 48819 exited zero with 17 tracked input hashes at 69588b4.
    The target matches the selected-metadata snapshot SHA256 7ca7a3911415822f768fd7c741d168d31148258cd9296ac8c0a44821b67fbcd0.
- check_id: C2
  name: Current full repository QC
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: Existing session 57253 is still live on the frozen baseline. No terminal
    pass or new applied correction is claimed.
findings:
- finding_id: F1
  issue_key: habitatmech-gold.0a25c948fa-unclassified-material-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Authored classification condition and source material scope remain unsupported
  description: The authored absence of pedological or vegetation classification is
    more specific than the source path. Current exact-node BioSamples also include
    five explicitly named microbial-mat samples from backwater ponds alongside riparian
    soil samples. These are concrete source-scope concerns, not evidence that every
    historical member is misclassified or that the owner should be merged with another
    riparian record. A defensible definition and source-member treatment must be established
    before assigning a mechanism to this owner.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  field_paths:
  - definition
  - source_attestations
  - curation_history.changes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-concept interpretation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition and hierarchy
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-label treatment
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/SKILL.md
  native_severity: major
  normalization_reason: Unsupported identity restrictions and heterogeneous source
    material affect the applicability of a habitat-wide mechanism.
assessments:
- assessment_id: A1
  area: identity
  topic: Source path versus authored restriction
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  summary: Neither the specific classification-absence restriction nor a universal
    soil-only source-member scope is established by the inspected path and current
    metadata. The five mat witnesses are positive evidence requiring adjudication.
- assessment_id: A2
  area: evidence
  topic: Preserved citation correction
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E3
  summary: The current maintained notes preserve the applied riparian-context references.
    This review introduces a distinct identity-scope finding and does not change the
    prior multi-target citation disposition.
- assessment_id: A3
  area: graph
  topic: Mechanism applicability
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Existing riparian soil assays remain bounded leads. A current database
    attestation, zero Organism matches or a source-branch label cannot establish a
    causal edge for this unresolved owner.
actions:
- action_id: A1
  description: Resolve the exact-node material witnesses and the authored classification-absence
    restriction through native inputs. Determine whether source exceptions, a revised
    supported definition or a reviewed split is needed; do not invent a replacement
    merely to attach a graph.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-concept interpretation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition and hierarchy
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-label treatment
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve the frozen source path, units and all existing citation corrections.
  - Use exact material evidence and explicitly adjudicate the five pond-mat witnesses
    and the relationship to the separate Riparian zone owner.
  - For any supported curation, append native history, inspect a forced canary, regenerate
    and pass the required corpus, strict, history and full QC gates.
  - Add only a scoped experimental mechanism whose material and treatment match the
    resolved owner.
limitations:
- This draft is private and unsaved. No maintained record, table, overlay, history
  or GitHub issue changes are made.
- The current 132 BioSamples and zero Organism rows are distinct source units and
  snapshots; no ecological or historical absence is inferred.
- The five pond-mat names establish a source-scope concern, not a complete material
  characterization or a universal rejection of the historical soil class.
- Prior paper assessments are reused only within their stated scope. No new full-paper,
  supplementary-data, taxon or protein audit is claimed.
- The prior resolved citation finding affects two owners and is not superseded by
  this single-owner assessment.
- The whole GOLD workbook remains private because it includes unrelated contacts.
  Selected material evidence excludes contacts and precise coordinates.
- Graph coverage remains incomplete; the prepared sixteen-graph batch does not include
  this owner.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T203625Z-riparian-floodplain-soils-applied-curation
  relationship: 'Context only: preserves prior multi-target citation disposition;
    new source-material evidence develops the previously stated single-owner identity
    gap.'
links:
- https://gold.jgi.doe.gov/download?mode=site_excel
- reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
```
