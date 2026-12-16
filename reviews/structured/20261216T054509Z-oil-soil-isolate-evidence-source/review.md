# Laboratory recovery and genomic evidence for an oil-soil isolate

- Review: 20261216T054509Z-oil-soil-isolate-evidence-source
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:41:59.105818Z
- Finished UTC: 2026-12-16T05:45:09.477978Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Stancu reports recovery of IBBPo1 from a Poeni soil sample and a genomic DNA fragment in that isolate. The UniProt reference identifies the translated fragment as predicted. Three evidence entries should distinguish these observations.

## Scope And Provenance

Evidence origin and support on the two IBBPo1 edges and one strain-specific protein example.

Selection: The two original edges have a single primary report without a designated study type. The exact translated fragment has both primary and database evidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002875 | data/habitats/terrestrial/oil_contaminated_soil.yaml | generated | oil contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Source-bound native validation | passed | True | ENVO:00002875 | The current oil-soil record passed. |
| Revised overlay | passed | True | ENVO:00002875 | The proposed two-graph overlay passed. |
| Projected record strict validation | passed | True | ENVO:00002875 | The proposed native record passed the strict schema check. |
| Owner and lineage comparison | passed | True | ENVO:00002875 | Across 3,218 concepts this proposal changes only this owner, preserving all assigned paths. The source and cumulative worktrees agree on the three resolved families and exact target inputs. |

## Scientific And Domain Assessments

### Soil and cultured isolate provenance

identity: supported. Targets: ENVO:00002875.

The sample is soil contaminated with crude oil. Recovery in culture supports the sampled-material link. Its result does not estimate field abundance. The study is an example for the habitat, with no link to an individual GOLD occurrence.

### Claim and primary source type

evidence: supported. Targets: ENVO:00002875.

The primary laboratory study supports cultured recovery and the genomic fragment. Its support for the exact protein example extends to the underlying DNA. The database supplies the predicted translation and its identity fields.

### Other graph and finding history

evidence: supported. Targets: ENVO:00002875.

Pacheco et al. used a preparation from ATCC 4277 in a separate washing experiment. Its evidence, the graph and all earlier findings retain their scientific scope.

## Findings

### F1: Distinguish the primary isolate observations from the predicted protein record

minor / open / confirmed; issue key: envo-00002875-stancu-primary-evidence-attribution.

The two isolate-graph edges and its protein example cite Stancu without a source type. On the protein example the primary paper currently has full support even though UniProt limits that citation to the underlying DNA.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the three paper references as IN_VITRO and qualify the protein example’s primary reference as PARTIAL. Cite the original soil provenance and retain the two existing DATABASE entries and the separate washing graph.

- Compare the canonical projection, existing graph and exact accession fields with the original record.
- Regenerate this owner, verify the reviewed changes and run native overlay, record, evidence and history checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Two GOLD attestations, two curated graphs, and the native isolate/fragment edges | supports | One GOLD source path records 96 organism assertions and the other records one. The native graph names IBBPo1 as a reported soil isolate and treats its genomic fragment as an annotation. Three occurrences of the primary paper currently lack a source class. |
| E2 | https://doi.org/10.1016/j.jes.2014.08.006; Original publisher preview, sampling and strain isolation sections. Abstract accessible under PMID 25288551. Digest binds the preserved original Europe PMC metadata and abstract. | supports | Stancu identifies one crude-oil-contaminated soil sample from Poeni, Teleorman County, Romania. Recovery of IBBPo1 was observed in a laboratory culture from that sample. The paper identifies the isolate genomic accession KF059973.1. |
| E3 | https://www.ebi.ac.uk/ena/browser/view/KF059973.1; Author submission, source and partial CDS features. Digest binds the locally recorded feature metadata. | supports | The submitted record attributes a genomic DNA fragment to IBBPo1 from crude-oil-contaminated soil. It links the paper, describes a CDS with two partial ends and identifies the submitted translation AGT29728.1. |
| E4 | https://rest.uniprot.org/uniprotkb/S5Z076.json; UniProtKB S5Z076, entry version 16 and sequence version 1. Digest binds the metadata readback. | supports | The unreviewed entry identifies a predicted protein fragment of 151 residues with CRC64 FC5587C204985205. UniProt scopes the Stancu publication reference to the nucleotide sequence. |
| E5 | reviews/structured/20261214T055710Z-historical-contamination-soil-followup/review.yaml; F2 unrelated PMID, F3 mixed assay/causal inference, and F4 texture parents | supports | The latest existing heads resolve the prior citation, inference and parent findings. The two independent texture owners keep their prior splits and the generic record retains its two GOLD paths. |
| E6 | src/habitatmech/schema/habitatmech.yaml; EvidenceSourceEnum and the evidence support vocabulary | supports | The vocabulary assigns culture observations to IN_VITRO and accession assertions drawn from curated databases to DATABASE. A citation can support part of an exact protein example. |

## Limits And Additional Notes

- The public article preview supplies Methods and Results excerpts, and the author abstract identifies the genomic accession. Complete paper access was unavailable through the institutional retrieval route.
- The study, the author submission and the translated database record describe the same isolate. They provide one underlying observation. The predicted protein’s expression and activity in soil remain unmeasured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T054509Z-oil-soil-isolate-evidence-source
kind: record
repository: CultureBotAI/HabitatMech
title: Laboratory recovery and genomic evidence for an oil-soil isolate
started_at: '2026-12-16T05:41:59.105818Z'
finished_at: '2026-12-16T05:45:09.477978Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original publisher excerpts and checked
    primary accession records. A second curator checked the publication and NCBI submission
    independently.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Stancu reports recovery of IBBPo1 from a Poeni soil sample and a genomic
  DNA fragment in that isolate. The UniProt reference identifies the translated fragment
  as predicted. Three evidence entries should distinguish these observations.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/oil_contaminated_soil.yaml
    sha256: 87e8daad8e3114291e4b59504d0c0741b6134b8f31e9e9dbbdd36be6096f8677
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: 5567fb50904011f6c291e9ec91cdbfd80f4e93780422bcb8f5b0d041bbc5f6f0
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261210T175333Z-oil-soil-causal-and-parent-audit/review.yaml
    sha256: f91023f9a559ac260f4cca775b728cec956cb25af80b54ad06cb89036f778bf2
    role: context
  - path: reviews/structured/20261210T181144Z-oil-soil-applied-graph-and-parent-assessment/review.yaml
    sha256: 90f8aee2f237a39e78970a096411de37f8fe288a5a8e069cb2e8df990cb511d8
    role: context
  - path: reviews/structured/20261214T055710Z-historical-contamination-soil-followup/review.yaml
    sha256: 8d82c2e8340533e93fc715daf76c081b54129dff95a16e01247c7709d1315682
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002875
  label: oil contaminated soil
  kind: generated
  path: data/habitats/terrestrial/oil_contaminated_soil.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative oil contaminated soil causal graph overlay
scope:
  description: Evidence origin and support on the two IBBPo1 edges and one strain-specific
    protein example.
  selection: The two original edges have a single primary report without a designated
    study type. The exact translated fragment has both primary and database evidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Two GOLD attestations, two curated graphs, and the native isolate/fragment
    edges
  accessed_at: '2026-12-16T05:45:09.477978Z'
  support: supports
  summary: One GOLD source path records 96 organism assertions and the other records
    one. The native graph names IBBPo1 as a reported soil isolate and treats its genomic
    fragment as an annotation. Three occurrences of the primary paper currently lack
    a source class.
  snapshot_sha256: 5567fb50904011f6c291e9ec91cdbfd80f4e93780422bcb8f5b0d041bbc5f6f0
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jes.2014.08.006
  locator: Original publisher preview, sampling and strain isolation sections. Abstract
    accessible under PMID 25288551. Digest binds the preserved original Europe PMC
    metadata and abstract.
  accessed_at: '2026-12-16T05:45:09.477978Z'
  support: supports
  summary: Stancu identifies one crude-oil-contaminated soil sample from Poeni, Teleorman
    County, Romania. Recovery of IBBPo1 was observed in a laboratory culture from
    that sample. The paper identifies the isolate genomic accession KF059973.1.
  snapshot_sha256: f8f0d03f06ef427626621a137f6baf15154798ae32b25205556c39101fe42ab6
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/ena/browser/view/KF059973.1
  locator: Author submission, source and partial CDS features. Digest binds the locally
    recorded feature metadata.
  accessed_at: '2026-12-16T05:45:09.477978Z'
  support: supports
  summary: The submitted record attributes a genomic DNA fragment to IBBPo1 from crude-oil-contaminated
    soil. It links the paper, describes a CDS with two partial ends and identifies
    the submitted translation AGT29728.1.
  snapshot_sha256: 6ced5a1ac094e81e05b9ce9d1e7dfd486d31e41d61f6dba6d43f2fc84067f6b6
- evidence_id: E4
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/S5Z076.json
  locator: UniProtKB S5Z076, entry version 16 and sequence version 1. Digest binds
    the metadata readback.
  accessed_at: '2026-12-16T05:45:09.477978Z'
  support: supports
  summary: The unreviewed entry identifies a predicted protein fragment of 151 residues
    with CRC64 FC5587C204985205. UniProt scopes the Stancu publication reference to
    the nucleotide sequence.
  snapshot_sha256: 945589d4f1e4f8d5cc7c7f9db8b7c97be8c17deff286858d1a9ac1e948ef3ce3
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261214T055710Z-historical-contamination-soil-followup/review.yaml
  locator: F2 unrelated PMID, F3 mixed assay/causal inference, and F4 texture parents
  accessed_at: '2026-12-16T05:45:09.477978Z'
  support: supports
  summary: The latest existing heads resolve the prior citation, inference and parent
    findings. The two independent texture owners keep their prior splits and the generic
    record retains its two GOLD paths.
  snapshot_sha256: 8d82c2e8340533e93fc715daf76c081b54129dff95a16e01247c7709d1315682
- evidence_id: E6
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: EvidenceSourceEnum and the evidence support vocabulary
  accessed_at: '2026-12-16T05:45:09.477978Z'
  support: supports
  summary: The vocabulary assigns culture observations to IN_VITRO and accession assertions
    drawn from curated databases to DATABASE. A citation can support part of an exact
    protein example.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
checks:
- check_id: C1
  name: Source-bound native validation
  command: just validate data/habitats/terrestrial/oil_contaminated_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The current oil-soil record passed.
- check_id: C2
  name: Revised overlay
  command: just validate-causal .temp/stancu/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The proposed two-graph overlay passed.
- check_id: C3
  name: Projected record strict validation
  command: just validate-strict .temp/stancu/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: The proposed native record passed the strict schema check.
- check_id: C4
  name: Owner and lineage comparison
  command: python .temp/stancu/project.py and canonical review head scan
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Across 3,218 concepts this proposal changes only this owner, preserving
    all assigned paths. The source and cumulative worktrees agree on the three resolved
    families and exact target inputs.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil and cultured isolate provenance
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The sample is soil contaminated with crude oil. Recovery in culture supports
    the sampled-material link. Its result does not estimate field abundance. The study
    is an example for the habitat, with no link to an individual GOLD occurrence.
- assessment_id: A2
  area: evidence
  topic: Claim and primary source type
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E2
  - E3
  - E4
  - E6
  summary: The primary laboratory study supports cultured recovery and the genomic
    fragment. Its support for the exact protein example extends to the underlying
    DNA. The database supplies the predicted translation and its identity fields.
- assessment_id: A3
  area: evidence
  topic: Other graph and finding history
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E5
  summary: Pacheco et al. used a preparation from ATCC 4277 in a separate washing
    experiment. Its evidence, the graph and all earlier findings retain their scientific
    scope.
findings:
- finding_id: F1
  issue_key: envo-00002875-stancu-primary-evidence-attribution
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Distinguish the primary isolate observations from the predicted protein record
  description: The two isolate-graph edges and its protein example cite Stancu without
    a source type. On the protein example the primary paper currently has full support
    even though UniProt limits that citation to the underlying DNA.
  target_ids:
  - ENVO:00002875
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative oil contaminated soil causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
actions:
- action_id: ACT1
  description: Classify the three paper references as IN_VITRO and qualify the protein
    example’s primary reference as PARTIAL. Cite the original soil provenance and
    retain the two existing DATABASE entries and the separate washing graph.
  target_ids:
  - ENVO:00002875
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Authoritative oil contaminated soil causal graph overlay
  acceptance_checks:
  - Compare the canonical projection, existing graph and exact accession fields with
    the original record.
  - Regenerate this owner, verify the reviewed changes and run native overlay, record,
    evidence and history checks.
limitations:
- The public article preview supplies Methods and Results excerpts, and the author
  abstract identifies the genomic accession. Complete paper access was unavailable
  through the institutional retrieval route.
- The study, the author submission and the translated database record describe the
  same isolate. They provide one underlying observation. The predicted protein’s expression
  and activity in soil remain unmeasured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T175333Z-oil-soil-causal-and-parent-audit
  relationship: Earlier scientific assessment of the oil-soil graph or its source
    and hierarchy.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T181144Z-oil-soil-applied-graph-and-parent-assessment
  relationship: Earlier scientific assessment of the oil-soil graph or its source
    and hierarchy.
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T055710Z-historical-contamination-soil-followup
  relationship: Earlier scientific assessment of the oil-soil graph or its source
    and hierarchy.
```
