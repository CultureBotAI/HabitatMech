# Four permafrost variants: citation identity and material hierarchy

- Review: 20261210T114424Z-permafrost-variant-citation-hierarchy-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T11:34:04Z
- Finished UTC: 2026-12-10T11:44:24Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed citation mismatches and three context-parent contributions need correction. Seven permafrost overlays are privately prepared; none has been applied. This audit covers four exact source concepts, not the whole soil cohort.

## Scope And Provenance

Whole generated records and exact source/decision/definition rows inspected; scientific assessment covers source identity, citation correspondence, material-versus-location boundaries and suitability of proposed experimental evidence.

Selection: The four source-qualified permafrost records with confirmed citation or hierarchy findings, selected during soil-priority curation.
Coverage: full; 4 reviewed / 4 in the declared population.
Source: git_commit at Git base de2b0d1ce88fe7197be46ab4cf897d69d92e1081.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.52092cfbb2 | data/habitats/terrestrial/dry_permafrost.yaml | generated | dry permafrost |
| habitatmech:GOLD.78b905bd97 | data/habitats/terrestrial/peat_permafrost.yaml | generated | palsa peat permafrost |
| habitatmech:GOLD.6d092784ef | data/habitats/terrestrial/permafrost__b91065f7.yaml | generated | wetland-associated permafrost |
| habitatmech:GOLD.83818dd6ed | data/habitats/terrestrial/permafrost__db55a8c6.yaml | generated | tundra-associated permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed-schema validation of four current records | passed | True | habitatmech:GOLD.52092cfbb2, habitatmech:GOLD.78b905bd97, habitatmech:GOLD.6d092784ef, habitatmech:GOLD.83818dd6ed | Observed four files scanned, zero error rows. This does not validate scientific claims. |
| Private next-batch graph validation | passed | False | habitatmech:GOLD.52092cfbb2, habitatmech:GOLD.78b905bd97, habitatmech:GOLD.6d092784ef, habitatmech:GOLD.83818dd6ed | Observed seven private overlay files and eight graphs pass native validation. The maintained records still have no new graph. |
| Full offline quality gates | unavailable | True | habitatmech:GOLD.52092cfbb2, habitatmech:GOLD.78b905bd97, habitatmech:GOLD.6d092784ef, habitatmech:GOLD.83818dd6ed | Full run is still active and has already reported a citation-note formatting test failure in the prior science batch. No terminal result or complete pass is claimed; review-base publication approval is also pending. |

## Scientific And Domain Assessments

### Source-qualified material identities

identity: supported. Targets: habitatmech:GOLD.52092cfbb2, habitatmech:GOLD.78b905bd97, habitatmech:GOLD.6d092784ef, habitatmech:GOLD.83818dd6ed.

Keep all four source mints and their permafrost material genus. Wetland, tundra and palsa contexts remain visible in original source paths.

### Definition citation correspondence

evidence: concern. Targets: habitatmech:GOLD.52092cfbb2, habitatmech:GOLD.78b905bd97.

Two maintained PMID/DOI pairs identify different publications; correction is required.

### Strictly broader material parents

identity: concern. Targets: habitatmech:GOLD.78b905bd97, habitatmech:GOLD.6d092784ef, habitatmech:GOLD.83818dd6ed.

Three context-derived area/landform parents violate the material hierarchy boundary.

### Experimental graph suitability

graph: supported. Targets: habitatmech:GOLD.52092cfbb2, habitatmech:GOLD.78b905bd97, habitatmech:GOLD.6d092784ef, habitatmech:GOLD.83818dd6ed.

Source-scoped dry-soil biomass amendment, palsa pond-water treatment and Barrow temperature responses supply reviewable graph candidates; controls, horizons and endpoints must stay explicit. These remain private drafts awaiting curation and final checks.

## Findings

### F1: Dry-permafrost definition pairs a valid DOI with an unrelated chemistry PMID

major / open / confirmed; issue key: dry-permafrost-definition-pmid-mismatch.

Correct PMID 26785172 to the verified PMID 27323892 in both authoritative tables. Retain the actual Goordial DOI, material identity and permafrost genus; simplify any definition wording that assumes microbial activity.

### F2: Palsa-peat definition cites an unrelated medical PMID and a separate meta-analysis DOI

major / open / confirmed; issue key: palsa-peat-definition-reference-mismatch.

Replace the mismatched pair with directly inspected palsa-permafrost material evidence. Baysinger 2025 supplies that support. Preserve the current material definition, source-qualified mint and defensible permafrost genus; do not infer that unread meta-analysis methods contain no relevant observations.

### F3: Three permafrost materials inherit whole-area or landform context parents

major / open / confirmed; issue key: permafrost-variant-context-parents.

Exclude only the exact GOLD parent contributions ENVO:00000043 for wetland permafrost, ENVO:00000112 for tundra permafrost and ENVO:00000489 for palsa peat permafrost. These are enclosing areas or a landform, not strictly broader material classes. Retain permafrost identity and all source attestations.

## Recommended Actions And Acceptance Checks

### R1

Correct the two citation pairs, exclude the three context parents, append history, add the scoped overlays and regenerate through forced canaries.

- Exact identities, source paths/counts/units and justified native statuses are preserved.
- All graph edges match the actual material, treatment, replication and measured endpoint.
- Source-note formatting, history, overlay validation, forced canary, full QC and native final review pass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; Exact rows GOLD.52092cfbb2 and GOLD.78b905bd97, also mirrored in curation/term_requests.tsv | supports | The dry-permafrost note pairs PMID 26785172 with DOI:10.1038/ismej.2015.239. The palsa-peat note pairs PMID 24603570 with DOI:10.1038/nature13164. Both mismatched pairs are repeated in the authoritative definition notes. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/26785172/; PubMed identity, independently confirmed by exact CBORG Valency lookup | refutes | PMID 26785172 identifies Sexton et al., Extraordinary Mechanism of the Diels-Alder Reaction, DOI:10.1021/acs.jpca.5b11493, not the dry-permafrost publication. Metadata, not full chemistry methods, establishes the mismatch. |
| E3 | https://doi.org/10.1038/ismej.2015.239; Goordial et al. 2016 original JATS, site description, sampling, radiorespiration Methods and Figure 4 | supports | The actual PMID is 27323892. The source distinguishes dry cryotic soil from underlying ice-cemented permafrost and reports a controlled OR1 biomass-addition isotope-respiration experiment. Indigenous field activity is not established by the introduced-isolate response. The original Figure 4 was inspected visually. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/24603570/; PubMed identity, independently confirmed by exact CBORG Valency lookup | refutes | PMID 24603570 identifies McGeer, Effective strategies for translating basic research into clinical success in Alzheimer's disease, DOI:10.1136/bmj.g1853. It does not identify the methane-temperature paper or support the palsa peat definition. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/24670769/; Exact-title CBORG Valency record and abstract for DOI:10.1038/nature13164 | supports | The DOI identifies Yvon-Durocher et al. 2014, Methane fluxes show consistent temperature dependence across microbial to ecosystem scales, PMID 24670769. Its abstract describes a broad meta-analysis. Full methods were not inspected, and absence of relevant peat data is not asserted. |
| E6 | https://doi.org/10.1029/2025JG008847; Baysinger et al. 2025 original PDF, Methods 2.1-2.5, Tables 1-2, Results 3.3 and Figure 5 | supports | The original directly describes permafrost peat within the intact Peera palsa, beneath its active layer. Equal portions from three field cores were pooled and split into three incubation replicates. Natural pond water versus autoclaved tap water reduced cumulative permafrost CO2 and CH4 under the stated 20 C anoxic incubation. The perturbation includes chemistry and microbial input; no organism-specific mechanism is isolated. Figure 5 was inspected visually; inconsistent absolute CH4 quantities are not adopted. |
| E7 | data/raw/ontology_terms.tsv; ENVO:00000043, ENVO:00000112, ENVO:00000489 and ENVO:00000134 | supports | The first two terms are vegetated areas; palsa is a frost-heave landform. These enclosing contexts are not broader material classes for frozen soil or peat. ENVO permafrost is the retained environmental-material genus. |
| E8 | data/raw/gold_ecosystem_paths.tsv; Exact leaf paths and immediate parents: Wetlands &gt; Permafrost; Tundra &gt; Permafrost; Palsa &gt; Peat permafrost | supports | The context parents arise from the immediate GOLD paths. Preserve the distinct source identities, labels and original organism assertion units. Wetland permafrost has 20 organism assertions, tundra permafrost one, dry permafrost one; palsa-peat has no assertion count emitted. Do not replace omitted counts with an invented measured zero. |
| E9 | https://doi.org/10.1111/gcb.12762; Roy Chowdhury et al. 2015, site description and separate permafrost-horizon incubation | supports | Wet-tundra frozen soil material and the enclosing low-centered polygon are explicitly distinguished. A scoped permafrost CO2 temperature response is available for the wetland- and tundra-qualified material owners. No identity with original GOLD occurrence membership is inferred. |

## Limits And Additional Notes

- Partial self-review; no authoritative correction has been applied and no target is scientifically completed.
- The methane-temperature meta-analysis was inspected at metadata/abstract level only; no claim about absent full-text support is made.
- Baysinger absolute CH4 prose and plot differ in scale; the draft uses the agreed treatment direction without adopting an absolute quantity.
- Goordial Methods mix ice-cemented terminology with the dry-surface sample label and use inconsistent normalized inoculum-dose wording. The draft follows the explicit dry-soil Results and Figure 4 while omitting a normalized dose.
- All three newly acquired original papers are locally durable but latest receipts remain pending Drive publication.
- Publication requires an approved retained-base tag; that approval remains pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T114424Z-permafrost-variant-citation-hierarchy-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Four permafrost variants: citation identity and material hierarchy'
started_at: '2026-12-10T11:34:04Z'
finished_at: '2026-12-10T11:44:24Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate evidence and source-boundary assessment by the agent
    preparing the curation; no independent reviewer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two confirmed citation mismatches and three context-parent contributions
  need correction. Seven permafrost overlays are privately prepared; none has been
  applied. This audit covers four exact source concepts, not the whole soil cohort.
source:
  git_revision: de2b0d1ce88fe7197be46ab4cf897d69d92e1081
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: curation/decisions.tsv
    sha256: 087e894682b751e1ef88e476388ef5d15227feb048081c72958ea35805fb6fe9
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4c1eac15d5a700b3687090f38cd08eb8d6434ba37772aa3c4e42c6df5433fda5
    role: context
  - path: curation/term_requests.tsv
    sha256: b99f539310a00c91565502dce3cde8c523ffe964debfb04ea3ebd82e2163eefa
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/dry_permafrost.yaml
    sha256: 05b6c917c1150997e9699c01eb5dc8f3defff65e88d96f355d1af5628e8fda5e
    role: target
  - path: data/habitats/terrestrial/peat_permafrost.yaml
    sha256: 6fbb9a78e8327f98cc43cab33ae5598dc55b60c9a177b4d605d2dd9126b7b4a3
    role: target
  - path: data/habitats/terrestrial/permafrost__b91065f7.yaml
    sha256: 053bc5e3a780bcfe07c3f10e13bc4bae61b78e6a0b78cddc2cf48381c2b7de43
    role: target
  - path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
    sha256: ba3aa8c3976760193018bc535d7d4e8f438929fd45ca20455e86d0db5d3050f6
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
- target_id: habitatmech:GOLD.52092cfbb2
  path: data/habitats/terrestrial/dry_permafrost.yaml
  label: dry permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: exact-source exclusions of context-only parent contributions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_permafrost.yaml
    role: proposed source-scoped mechanism overlay
- target_id: habitatmech:GOLD.78b905bd97
  path: data/habitats/terrestrial/peat_permafrost.yaml
  label: palsa peat permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: exact-source exclusions of context-only parent contributions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: proposed source-scoped mechanism overlay
- target_id: habitatmech:GOLD.6d092784ef
  path: data/habitats/terrestrial/permafrost__b91065f7.yaml
  label: wetland-associated permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: exact-source exclusions of context-only parent contributions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: proposed source-scoped mechanism overlay
- target_id: habitatmech:GOLD.83818dd6ed
  path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
  label: tundra-associated permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: exact-source exclusions of context-only parent contributions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: proposed source-scoped mechanism overlay
scope:
  description: Whole generated records and exact source/decision/definition rows inspected;
    scientific assessment covers source identity, citation correspondence, material-versus-location
    boundaries and suitability of proposed experimental evidence.
  selection: The four source-qualified permafrost records with confirmed citation
    or hierarchy findings, selected during soil-priority curation.
  coverage: full
  population_size: 4
  reviewed_target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  exclusions:
  - target: Remaining corpus records, including other permafrost variants
    reason: Outside this four-target finding assessment; full-corpus graph coverage
      remains incomplete.
checks:
- check_id: C1
  name: Closed-schema validation of four current records
  command: just validate-strict data/habitats/terrestrial/dry_permafrost.yaml data/habitats/terrestrial/peat_permafrost.yaml
    data/habitats/terrestrial/permafrost__b91065f7.yaml data/habitats/terrestrial/permafrost__db55a8c6.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  summary: Observed four files scanned, zero error rows. This does not validate scientific
    claims.
- check_id: C2
  name: Private next-batch graph validation
  command: just validate-causal-all --root .temp/soil-causal-20261210/permafrost-next-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  summary: Observed seven private overlay files and eight graphs pass native validation.
    The maintained records still have no new graph.
- check_id: C3
  name: Full offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  summary: Full run is still active and has already reported a citation-note formatting
    test failure in the prior science batch. No terminal result or complete pass is
    claimed; review-base publication approval is also pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact rows GOLD.52092cfbb2 and GOLD.78b905bd97, also mirrored in curation/term_requests.tsv
  summary: The dry-permafrost note pairs PMID 26785172 with DOI:10.1038/ismej.2015.239.
    The palsa-peat note pairs PMID 24603570 with DOI:10.1038/nature13164. Both mismatched
    pairs are repeated in the authoritative definition notes.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26785172/
  locator: PubMed identity, independently confirmed by exact CBORG Valency lookup
  summary: PMID 26785172 identifies Sexton et al., Extraordinary Mechanism of the
    Diels-Alder Reaction, DOI:10.1021/acs.jpca.5b11493, not the dry-permafrost publication.
    Metadata, not full chemistry methods, establishes the mismatch.
  accessed_at: '2026-12-10T11:44:24Z'
  support: refutes
  snapshot_sha256: 168b81466e9e474ee0c5fe6658e3a7d7caacef552cd2caa2af1ad33e8e9b2bbb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2015.239
  locator: Goordial et al. 2016 original JATS, site description, sampling, radiorespiration
    Methods and Figure 4
  summary: The actual PMID is 27323892. The source distinguishes dry cryotic soil
    from underlying ice-cemented permafrost and reports a controlled OR1 biomass-addition
    isotope-respiration experiment. Indigenous field activity is not established by
    the introduced-isolate response. The original Figure 4 was inspected visually.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
  snapshot_sha256: a80843e41d2a4900bb288b9186a635d451e2a2e06168016b991c83c48fc97bab
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/24603570/
  locator: PubMed identity, independently confirmed by exact CBORG Valency lookup
  summary: PMID 24603570 identifies McGeer, Effective strategies for translating basic
    research into clinical success in Alzheimer's disease, DOI:10.1136/bmj.g1853.
    It does not identify the methane-temperature paper or support the palsa peat definition.
  accessed_at: '2026-12-10T11:44:24Z'
  support: refutes
  snapshot_sha256: 9bf17a370f234f0083cc9098a08c4866adb113e1de6262f5a625d7113f852c84
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/24670769/
  locator: Exact-title CBORG Valency record and abstract for DOI:10.1038/nature13164
  summary: The DOI identifies Yvon-Durocher et al. 2014, Methane fluxes show consistent
    temperature dependence across microbial to ecosystem scales, PMID 24670769. Its
    abstract describes a broad meta-analysis. Full methods were not inspected, and
    absence of relevant peat data is not asserted.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
  snapshot_sha256: 58c01aa117933a09f0f5e8d67092613882f8171d191bc72e3dd5f1c9435e4d4d
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1029/2025JG008847
  locator: Baysinger et al. 2025 original PDF, Methods 2.1-2.5, Tables 1-2, Results
    3.3 and Figure 5
  summary: The original directly describes permafrost peat within the intact Peera
    palsa, beneath its active layer. Equal portions from three field cores were pooled
    and split into three incubation replicates. Natural pond water versus autoclaved
    tap water reduced cumulative permafrost CO2 and CH4 under the stated 20 C anoxic
    incubation. The perturbation includes chemistry and microbial input; no organism-specific
    mechanism is isolated. Figure 5 was inspected visually; inconsistent absolute
    CH4 quantities are not adopted.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
  snapshot_sha256: 5fbc7c3882a98802106221f6c0d06f025891eeb675733d8e79ad3f79f78c8dee
- evidence_id: E7
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000043, ENVO:00000112, ENVO:00000489 and ENVO:00000134
  summary: The first two terms are vegetated areas; palsa is a frost-heave landform.
    These enclosing contexts are not broader material classes for frozen soil or peat.
    ENVO permafrost is the retained environmental-material genus.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: 'Exact leaf paths and immediate parents: Wetlands > Permafrost; Tundra
    > Permafrost; Palsa > Peat permafrost'
  summary: The context parents arise from the immediate GOLD paths. Preserve the distinct
    source identities, labels and original organism assertion units. Wetland permafrost
    has 20 organism assertions, tundra permafrost one, dry permafrost one; palsa-peat
    has no assertion count emitted. Do not replace omitted counts with an invented
    measured zero.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12762
  locator: Roy Chowdhury et al. 2015, site description and separate permafrost-horizon
    incubation
  summary: Wet-tundra frozen soil material and the enclosing low-centered polygon
    are explicitly distinguished. A scoped permafrost CO2 temperature response is
    available for the wetland- and tundra-qualified material owners. No identity with
    original GOLD occurrence membership is inferred.
  accessed_at: '2026-12-10T11:44:24Z'
  support: supports
  snapshot_sha256: fdb70642cd34b23df7bc8785fa7f840b91d1cb890d4c89b99dcda545273df5ce
assessments:
- assessment_id: A1
  area: identity
  topic: Source-qualified material identities
  outcome: supported
  summary: Keep all four source mints and their permafrost material genus. Wetland,
    tundra and palsa contexts remain visible in original source paths.
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  evidence_ids:
  - E3
  - E6
  - E7
  - E8
  - E9
- assessment_id: A2
  area: evidence
  topic: Definition citation correspondence
  outcome: concern
  summary: Two maintained PMID/DOI pairs identify different publications; correction
    is required.
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
- assessment_id: A3
  area: identity
  topic: Strictly broader material parents
  outcome: concern
  summary: Three context-derived area/landform parents violate the material hierarchy
    boundary.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  evidence_ids:
  - E6
  - E7
  - E8
  - E9
- assessment_id: A4
  area: graph
  topic: Experimental graph suitability
  outcome: supported
  summary: Source-scoped dry-soil biomass amendment, palsa pond-water treatment and
    Barrow temperature responses supply reviewable graph candidates; controls, horizons
    and endpoints must stay explicit. These remain private drafts awaiting curation
    and final checks.
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  evidence_ids:
  - E3
  - E6
  - E9
findings:
- finding_id: F1
  issue_key: dry-permafrost-definition-pmid-mismatch
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Dry-permafrost definition pairs a valid DOI with an unrelated chemistry PMID
  description: Correct PMID 26785172 to the verified PMID 27323892 in both authoritative
    tables. Retain the actual Goordial DOI, material identity and permafrost genus;
    simplify any definition wording that assumes microbial activity.
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2386
- finding_id: F2
  issue_key: palsa-peat-definition-reference-mismatch
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Palsa-peat definition cites an unrelated medical PMID and a separate meta-analysis
    DOI
  description: Replace the mismatched pair with directly inspected palsa-permafrost
    material evidence. Baysinger 2025 supplies that support. Preserve the current
    material definition, source-qualified mint and defensible permafrost genus; do
    not infer that unread meta-analysis methods contain no relevant observations.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2386
- finding_id: F3
  issue_key: permafrost-variant-context-parents
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Three permafrost materials inherit whole-area or landform context parents
  description: Exclude only the exact GOLD parent contributions ENVO:00000043 for
    wetland permafrost, ENVO:00000112 for tundra permafrost and ENVO:00000489 for
    palsa peat permafrost. These are enclosing areas or a landform, not strictly broader
    material classes. Retain permafrost identity and all source attestations.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  field_paths:
  - parent_habitats
  evidence_ids:
  - E6
  - E7
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: exact-source exclusions of context-only parent contributions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2386
actions:
- action_id: R1
  description: Correct the two citation pairs, exclude the three context parents,
    append history, add the scoped overlays and regenerate through forced canaries.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.52092cfbb2
  - habitatmech:GOLD.78b905bd97
  - habitatmech:GOLD.6d092784ef
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and supporting citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: exact-source exclusions of context-only parent contributions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_permafrost.yaml
    role: proposed source-scoped mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: proposed source-scoped mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__b91065f7.yaml
    role: proposed source-scoped mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: proposed source-scoped mechanism overlay
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Exact identities, source paths/counts/units and justified native statuses are
    preserved.
  - All graph edges match the actual material, treatment, replication and measured
    endpoint.
  - Source-note formatting, history, overlay validation, forced canary, full QC and
    native final review pass.
limitations:
- Partial self-review; no authoritative correction has been applied and no target
  is scientifically completed.
- The methane-temperature meta-analysis was inspected at metadata/abstract level only;
  no claim about absent full-text support is made.
- Baysinger absolute CH4 prose and plot differ in scale; the draft uses the agreed
  treatment direction without adopting an absolute quantity.
- Goordial Methods mix ice-cemented terminology with the dry-surface sample label
  and use inconsistent normalized inoculum-dose wording. The draft follows the explicit
  dry-soil Results and Figure 4 while omitting a normalized dose.
- All three newly acquired original papers are locally durable but latest receipts
  remain pending Drive publication.
- Publication requires an approved retained-base tag; that approval remains pending.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2386
```
