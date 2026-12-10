# Proglacial soil: definition citation audit

- Review: 20261210T105806Z-proglacial-soil-citation-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T10:55:58Z
- Finished UTC: 2026-12-10T10:58:06Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed major provenance finding: the definition cites a medical PMID alongside a different phylogenetic-methods DOI. Inspected proglacial-soil experimental evidence supports a correction and scoped graph, neither yet applied.

## Scope And Provenance

Entire generated record, exact maintained rows, source path and soil genus read. This scientific observation covers definition-reference correspondence and fit of the proposed experimental habitat.

Selection: Exact minted proglacial-soil owner from the frozen soil-priority inventory; no maintained graph or native target review found by ignored-inclusive searches of causal overlays and structured reviews.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5298c8bbdd671a36037e0fb3fa874925935deb98.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a3ca3bd7a0 | data/habitats/terrestrial/proglacial_area.yaml | generated | proglacial soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record closed-schema validation | passed | True | habitatmech:GOLD.a3ca3bd7a0 | Observed exit 0; one file scanned with no errors. Structural validity does not verify references. |
| Full offline QC | unavailable | True | habitatmech:GOLD.a3ca3bd7a0 | The existing corpus QC run has no terminal result. This partial observation does not claim a pass. |

## Scientific And Domain Assessments

### Soil material in a proglacial setting

identity: supported. Targets: habitatmech:GOLD.a3ca3bd7a0.

Retain the minted soil owner, soil genus and distinction from the landform. The glacier-front study is an example within this habitat.

### Definition citation identity

provenance: concern. Targets: habitatmech:GOLD.a3ca3bd7a0.

The PMID is a medical trial and the DOI is a distinct phylogenetic-methods paper. The cited pair is not a verified habitat-definition source.

### Primary experimental support

graph: supported. Targets: habitatmech:GOLD.a3ca3bd7a0.

Yoshitake et al. supports stage-specific nutrient-amendment responses. Laboratory respiration responses do not establish field biomass increases or universal glacier-retreat effects.

## Findings

### F1: Proglacial-soil definition carries a medical PMID and a mismatched methods DOI

major / open / confirmed; issue key: proglacial-soil-definition-reference-mismatch.

The maintained citation pair resolves to two different works, including an unrelated pregnancy insulin trial. The available methods-paper abstract does not establish this habitat definition. Correct both maintained rows using inspected proglacial-soil evidence, simplify unsupported process qualifiers, and regenerate while preserving immutable history.

## Recommended Actions And Acceptance Checks

### R1

Correct both maintained citation rows, simplify the definition, and add a scoped nutrient-response graph through the overlay and validated seeder.

- Definition references match inspected proglacial soil evidence.
- Stage-specific laboratory outcomes remain separate from field generalizations.
- History, regeneration, required native checks and final scientific assessment are complete.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Exact GOLD.a3ca3bd7a0 row and matching decisions.tsv row; full generated record | supports | Both 2026-10-17 maintained rows cite PMID:22851598 and DOI:10.1038/ismej.2012.88 for the proglacial-soil definition; generated history projects those references. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/22851598/; Exact CBORG Valency PubMed lookup and PubMed page | refutes | The PMID identifies Mathiesen et al. 2012, a randomized insulin detemir versus NPH trial in pregnant women with type 1 diabetes. The PubMed page gives DOI:10.2337/dc11-2264. This is unrelated to proglacial soil. |
| E3 | https://doi.org/10.1038/ismej.2012.88; Publisher title and abstract | refutes | The DOI identifies Parks and Beiko, Measures of phylogenetic differentiation provide robust and complementary insights into microbial communities. Its abstract describes comparison of 39 phylogenetic beta-diversity measures. It does not match the maintained PMID; the inspected title/abstract do not establish the habitat definition. No claim about unread full-text passages is made. |
| E4 | https://doi.org/10.3402/polar.v26i1.6201; Yoshitake et al. 2007, Study site p. 23; methods pp. 24-25; Fig. 2 | supports | The inspected full paper sampled soil at the front of Austre Broggerbreen. The early site was a newly deglaciated moraine near the glacier tip; the late site was older vegetated foreland. The source supports a soil-in-front-of-glacier definition and scoped laboratory nutrient-addition responses. It does not establish meltwater and freeze-thaw as universal defining processes. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Terrestrial &gt; Soil &gt; Proglacial area, gold.ecosystem:6299; PATHS.tsv; ENVO:00001998 ontology row | supports | The exact GOLD soil path resolves to the minted proglacial-soil record, with soil as broader genus and the bare landform label excluded from exact synonyms. No organism count is attached in the generated source attestation; the raw zero count is not invented as a mechanism measurement. |

## Limits And Additional Notes

- Partial audit; this record and the full corpus remain incomplete.
- Existing native identity and mapping status are retained without claiming a new ontology search.
- Only the Parks and Beiko publisher title/abstract were inspected; no full-text absence assertion is made.
- Yoshitake full text is registered locally; its last shared-library publication receipt remained pending.
- Self-review; full QC remains running.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T105806Z-proglacial-soil-citation-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Proglacial soil: definition citation audit'
started_at: '2026-12-10T10:55:58Z'
finished_at: '2026-12-10T10:58:06Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate citation and habitat-scope pass by the agent curating
    this goal; not independent reviewer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'One confirmed major provenance finding: the definition cites a medical PMID
  alongside a different phylogenetic-methods DOI. Inspected proglacial-soil experimental
  evidence supports a correction and scoped graph, neither yet applied.'
source:
  git_revision: 5298c8bbdd671a36037e0fb3fa874925935deb98
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/decisions.tsv
    sha256: 4033f14336f3e2be053e0a553bc89331db0a525a9cd2ece6679dbbe2cd00206a
    role: context
  - path: curation/term_requests.tsv
    sha256: 06899933f50e4e11961f2932e3f176b11511c40a3dc984879a7ed48838fc6ebc
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/proglacial_area.yaml
    sha256: 4447e0dda2eced7df90aa9b2fd38cc6e39a7d2a8f2c225abccddaebe1d045fee
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.a3ca3bd7a0
  path: data/habitats/terrestrial/proglacial_area.yaml
  label: proglacial soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
scope:
  description: Entire generated record, exact maintained rows, source path and soil
    genus read. This scientific observation covers definition-reference correspondence
    and fit of the proposed experimental habitat.
  selection: Exact minted proglacial-soil owner from the frozen soil-priority inventory;
    no maintained graph or native target review found by ignored-inclusive searches
    of causal overlays and structured reviews.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  exclusions:
  - target: Other 3208 records and a new exhaustive ontology search
    reason: Outside this per-record observation.
checks:
- check_id: C1
  name: Current record closed-schema validation
  command: just validate-strict data/habitats/terrestrial/proglacial_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  summary: Observed exit 0; one file scanned with no errors. Structural validity does
    not verify references.
- check_id: C2
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  summary: The existing corpus QC run has no terminal result. This partial observation
    does not claim a pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact GOLD.a3ca3bd7a0 row and matching decisions.tsv row; full generated
    record
  accessed_at: '2026-12-10T10:58:06Z'
  support: supports
  summary: Both 2026-10-17 maintained rows cite PMID:22851598 and DOI:10.1038/ismej.2012.88
    for the proglacial-soil definition; generated history projects those references.
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/22851598/
  locator: Exact CBORG Valency PubMed lookup and PubMed page
  accessed_at: '2026-12-10T10:58:06Z'
  support: refutes
  summary: The PMID identifies Mathiesen et al. 2012, a randomized insulin detemir
    versus NPH trial in pregnant women with type 1 diabetes. The PubMed page gives
    DOI:10.2337/dc11-2264. This is unrelated to proglacial soil.
  snapshot_sha256: ffbac7908e44d23efa4a7536fe80fed04227c1aaff1690027ef446a50db4cabe
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2012.88
  locator: Publisher title and abstract
  accessed_at: '2026-12-10T10:58:06Z'
  support: refutes
  summary: The DOI identifies Parks and Beiko, Measures of phylogenetic differentiation
    provide robust and complementary insights into microbial communities. Its abstract
    describes comparison of 39 phylogenetic beta-diversity measures. It does not match
    the maintained PMID; the inspected title/abstract do not establish the habitat
    definition. No claim about unread full-text passages is made.
  snapshot_sha256: ffbac7908e44d23efa4a7536fe80fed04227c1aaff1690027ef446a50db4cabe
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3402/polar.v26i1.6201
  locator: Yoshitake et al. 2007, Study site p. 23; methods pp. 24-25; Fig. 2
  accessed_at: '2026-12-10T10:58:06Z'
  support: supports
  summary: The inspected full paper sampled soil at the front of Austre Broggerbreen.
    The early site was a newly deglaciated moraine near the glacier tip; the late
    site was older vegetated foreland. The source supports a soil-in-front-of-glacier
    definition and scoped laboratory nutrient-addition responses. It does not establish
    meltwater and freeze-thaw as universal defining processes.
  snapshot_sha256: 2236e8994b6c33862e1488412c707c4fe1dd4852cac0899d55533cec84d487e4
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Terrestrial > Soil > Proglacial area, gold.ecosystem:6299;
    PATHS.tsv; ENVO:00001998 ontology row
  accessed_at: '2026-12-10T10:58:06Z'
  support: supports
  summary: The exact GOLD soil path resolves to the minted proglacial-soil record,
    with soil as broader genus and the bare landform label excluded from exact synonyms.
    No organism count is attached in the generated source attestation; the raw zero
    count is not invented as a mechanism measurement.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material in a proglacial setting
  outcome: supported
  summary: Retain the minted soil owner, soil genus and distinction from the landform.
    The glacier-front study is an example within this habitat.
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  evidence_ids:
  - E4
  - E5
- assessment_id: A2
  area: provenance
  topic: Definition citation identity
  outcome: concern
  summary: The PMID is a medical trial and the DOI is a distinct phylogenetic-methods
    paper. The cited pair is not a verified habitat-definition source.
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A3
  area: graph
  topic: Primary experimental support
  outcome: supported
  summary: Yoshitake et al. supports stage-specific nutrient-amendment responses.
    Laboratory respiration responses do not establish field biomass increases or universal
    glacier-retreat effects.
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  evidence_ids:
  - E4
findings:
- finding_id: F1
  issue_key: proglacial-soil-definition-reference-mismatch
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Proglacial-soil definition carries a medical PMID and a mismatched methods
    DOI
  description: The maintained citation pair resolves to two different works, including
    an unrelated pregnancy insulin trial. The available methods-paper abstract does
    not establish this habitat definition. Correct both maintained rows using inspected
    proglacial-soil evidence, simplify unsupported process qualifiers, and regenerate
    while preserving immutable history.
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
actions:
- action_id: R1
  description: Correct both maintained citation rows, simplify the definition, and
    add a scoped nutrient-response graph through the overlay and validated seeder.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Definition references match inspected proglacial soil evidence.
  - Stage-specific laboratory outcomes remain separate from field generalizations.
  - History, regeneration, required native checks and final scientific assessment
    are complete.
limitations:
- Partial audit; this record and the full corpus remain incomplete.
- Existing native identity and mapping status are retained without claiming a new
  ontology search.
- Only the Parks and Beiko publisher title/abstract were inspected; no full-text absence
  assertion is made.
- Yoshitake full text is registered locally; its last shared-library publication receipt
  remained pending.
- Self-review; full QC remains running.
```
