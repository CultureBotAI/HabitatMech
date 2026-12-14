# Geological sediment: material hierarchy and two controlled assay responses

- Review: 20261213T192805Z-geologic-sediment-hayakawa-response-v2
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T19:16:29Z
- Finished UTC: 2026-12-13T19:28:05.531115Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

GOLD.e00433021f is defined as a terrestrial biome environment determined by geological formations. Sediment material can occur in that biome without being a subtype. Remove only the GOLD context contribution and retain ENVO:00002007 sediment. A validated private projection adds the scoped Hayakawa 2013 assay graph. Application and fresh acceptance remain pending.

## Scope And Provenance

One exact sediment owner, its source-context parent, and the selected controlled treatment response.

Selection: habitatmech:GOLD.eac5ec40c9 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.eac5ec40c9 | data/habitats/terrestrial/sediment__45c94e49.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.eac5ec40c9 | Actual native validation; log SHA256 3d87acc4975385190b9c2c9a01bebf4d4baefe1e3426f7cb2826e2ebcbd3142a. |
| overlay | passed | True | habitatmech:GOLD.eac5ec40c9 | Actual native validation; log SHA256 e75f4b2f17024a650ef0f0878ae46a001938abbfc7fec3327a753fe5b27d57c9. |
| projection-strict | passed | True | habitatmech:GOLD.eac5ec40c9 | Actual native validation; log SHA256 7e686d90b080b00ce85b2342f2636a1698cb9d0fb8974e9008517f4c52db74a7. |
| Complete-corpus private isolation | passed | True | habitatmech:GOLD.eac5ec40c9 | Only causal_graphs, parent_habitats and derived exclusion history change. All 3217 other complete concepts are unchanged. |
| Maintained generation and full acceptance | unavailable | True | habitatmech:GOLD.eac5ec40c9 | The active run concerns the preceding fixed commit. This proposal still needs actual overlay/event/history application, forced canary, regeneration, rendering and fresh QC. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.eac5ec40c9 | Canonical frozen labels and definitions were inspected. Fresh applied-product correspondence remains required. |

## Scientific And Domain Assessments

### Scoped sediment material

identity: supported. Targets: habitatmech:GOLD.eac5ec40c9.

Sediment from a near-surface volcanic sulfide deposit is a scoped example for this geological-sediment source path. A riverbed setting does not establish dry material or identity with the exact GOLD organisms and BioSamples.

### Context used as material superclass

grounding: concern. Targets: habitatmech:GOLD.eac5ec40c9.

GOLD.e00433021f is defined as a terrestrial biome environment determined by geological formations. Sediment material can occur in that biome without being a subtype. Remove only the GOLD context contribution and retain ENVO:00002007 sediment.

### Controlled treatment response and measured endpoint

graph: supported. Targets: habitatmech:GOLD.eac5ec40c9.

One graph, five nodes, two context links and two treatment-response edges. Autoclaving affects chemistry as well as biology. No exclusive electron donor, organism, microbial-only fraction, nitrate-pathway partition or field flux is assigned.

### Assay applicability and inference limits

evidence: supported. Targets: habitatmech:GOLD.eac5ec40c9.

Table 2: riverbed sulfate change 2.4 +/- 0.66 versus 0.23 +/- 0.53 mmol/L, mean +/- SD, nonoverlapping c/d and b letters, Tukey P&lt;0.05. Figure 5a: autoclaved riverbed sediment retains more nitrate-N than untreated at day 15, P&lt;0.01, t test. Keep distinct assay endpoints and units; no digitized bar estimate.

### Counts, optional fields and status

provenance: supported. Targets: habitatmech:GOLD.eac5ec40c9.

Two vocabulary nodes and two ORGANISM assertions are distinct from the 192-BioSample lookup, the 189-sample/six-study triad summary and seven frozen study rows. Counts are not summed or replaced by experimental replication. No taxon or parameter range is inherited from the parent, and no ITEM decision or status promotion is manufactured.

### Supported changes remain unapplied

completeness: concern. Targets: habitatmech:GOLD.eac5ec40c9.

The hierarchy correction and optional graph gap remain open pending maintained application and fresh acceptance. This is not whole-corpus or exhaustive mechanism clearance.

### Current source metadata and limits of transfer

provenance: supported. Targets: habitatmech:GOLD.eac5ec40c9.

The material class and scoped natural-sediment experiment remain applicable. Current source membership is heterogeneous and includes nonhabitat controls; do not infer all members are undisturbed terrestrial material or assign the experiment to every member. Retain historical counts and NARROW/SEEDED status. A future inventory refresh needs item-level provenance reconciliation; this private graph proposal does not clear that work.

## Findings

### F1: Environmental context is incorrectly a superclass

major / open / confirmed; issue key: geologic-sediment-context-parent.

GOLD.e00433021f is defined as a terrestrial biome environment determined by geological formations. Sediment material can occur in that biome without being a subtype. Remove only the GOLD context contribution and retain ENVO:00002007 sediment.

### F2: Supported sediment assay graph is not maintained

minor / open / confirmed; issue key: geologic-sediment-assay-graph-missing.

One graph, five nodes, two context links and two treatment-response edges. Autoclaving affects chemistry as well as biology. No exclusive electron donor, organism, microbial-only fraction, nitrate-pathway partition or field flux is assigned.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped graph and exact context-parent correction after preceding-batch acceptance.

- Wait for the preceding full QC terminal audit and required repair; refresh exact inputs and review heads before native persistence.
- Append only the inspected parent-exclusion row and causal overlay; preserve the true sediment superclass, original source path, count units, category and derived status.
- Append one actual graph event and two native histories: overlay CREATE and source-parent exclusion EDIT. Preserve private licensed originals.
- Validate the overlay and strict record, preview seed and force the target canary, inspect the complete output, then regenerate the corpus and site and review complete diffs.
- Pass reproduction, evidence, ontology-label and fresh full QC checks. Save an applied follow-up before resolving findings; retain approved provenance for off-base review commits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__45c94e49.yaml; Whole maintained record | supports | NARROW/SEEDED sediment in TERRESTRIAL category. No definition, taxon, parameter or causal graph. Two vocabulary nodes and two ORGANISM assertions are distinct from the 192-BioSample lookup, the 189-sample/six-study triad summary and seven frozen study rows. Counts are not summed or replaced by experimental replication. |
| E2 | .temp/soil-causal-20261210/geologic-sediment-private/exact-context.json; PATHS row 3043; GOLD path 817; BioSample lookup 150; triads 875-877; seven captured study rows; ontology 7164 | supports | The exact path and minted ID agree. No matching target decision, definition, parent exclusion or annotation row. Two discovered review bundles concern pyrite-containing sediment and defined media, not this owner; they were read as context only. |
| E3 | curation/term_requests.tsv; Parent definition row 543 and decision row 1261; full generated geologic__c55de755 record; ontology terrestrial biome row 7024 | supports | GOLD.e00433021f is defined as a terrestrial biome environment determined by geological formations. Sediment material can occur in that biome without being a subtype. Remove only the GOLD context contribution and retain ENVO:00002007 sediment. |
| E4 | https://doi.org/10.1002/jgrg.20060; Hayakawa et al. 2013, original Methods 2.1-2.3 and 2.6, pages 640-642 | supports | Sediment from a near-surface volcanic sulfide deposit is a scoped example for this geological-sediment source path. A riverbed setting does not establish dry material or identity with the exact GOLD organisms and BioSamples. Riverbed KN versus CT: three bottles per treatment, 20 g dry-equivalent sediment and 400 mL solution, 100 mg N/L KNO3 versus deionized water, N2 purge, 20 C, 208 days. Separate sterilization assay: 15 g sediment plus 50 mL nitrate solution, autoclaved 121 C for 20 minutes versus untreated, three bottles per treatment, nitrate-N at 15 days. |
| E5 | https://doi.org/10.1002/jgrg.20060; Original Table 2 page 643; for riverbed sterilization, Results 3.2 paragraph 26 and Figure 5a page 646 | supports | Table 2: riverbed sulfate change 2.4 +/- 0.66 versus 0.23 +/- 0.53 mmol/L, mean +/- SD, nonoverlapping c/d and b letters, Tukey P&lt;0.05. Figure 5a: autoclaved riverbed sediment retains more nitrate-N than untreated at day 15, P&lt;0.01, t test. Keep distinct assay endpoints and units; no digitized bar estimate. |
| E6 | .temp/soil-causal-20261210/geologic-sediment-hayakawa2013-source-reading.json; Source identity, actual reread scope, habitat applicability, exclusions and rights | supports | One graph, five nodes, two context links and two treatment-response edges. Autoclaving affects chemistry as well as biology. No exclusive electron donor, organism, microbial-only fraction, nitrate-pathway partition or field flux is assigned. The licensed original remains local and was not reacquired, registered or shared. |
| E7 | .temp/soil-causal-20261210/geologic-sediment-hayakawa2013-projection-proof.json; Native checks, exact append-only context-parent exclusion and full private corpus comparison | supports | One graph with 5 nodes and 4 edges; one parent-exclusion row. Actual maintained application, graph events, native histories and canonical review saves remain zero. |
| E8 | .temp/soil-causal-20261210/geologic-sediment-proposal-reading.json; Whole current record, overlay, projection, diff and all three check logs | supports | Preserve source provenance, path, category, grounding and mapping status. The parent exclusion is limited to the contextual contribution; every earlier input row and all unrelated complete records are preserved. |
| E9 | .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json; Daily GOLD export 2026-12-11; exact selected BioSample/organism paths and linked studies; recorded project-reading scope | supports | One Rifle background sediment sample (Gb0156031, well D04, 13 ft) links PMID27774985. It is not assigned to the Hayakawa or Holmes experiment. Fourteen Dusseldorf contaminated subsurface specimens and three Beijing sediment cultures have different preparation contexts. Three entries are explicitly Tonga Trench marine sediment (Gb0145774-Gb0145776) despite the terrestrial source path. Sixty-four Greenland midden entries include parasite-egg-enriched preparations and sediment; 99 Eurasian archaeological entries include 14 named library-preparation/extraction negative controls. Eight Orkney entries are sediment horizons in a mire basin. The selected daily export has no organisms at this path; it does not retrospectively invalidate or replace the frozen two-ORGANISM count. The material class and scoped natural-sediment experiment remain applicable. Current source membership is heterogeneous and includes nonhabitat controls; do not infer all members are undisturbed terrestrial material or assign the experiment to every member. Retain historical counts and NARROW/SEEDED status. A future inventory refresh needs item-level provenance reconciliation; this private graph proposal does not clear that work. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive habitat-mechanism coverage.
- Current metadata include 192 BioSamples across seven studies and no organisms on this exact path, whereas the frozen vocabulary count is two ORGANISM assertions. Metadata include three marine Tonga Trench samples, enrichment cultures, parasite-egg preparations and 14 named negative controls (Gb0164830-Gb0164843). They do not establish 192 independent undisturbed terrestrial habitats. The proposal does not refresh counts, clear source membership, or assign sulfide-rich chemistry and responses to every member. The existing pyrite-overlay section locator remains a separate pending correction.
- Original main prose and selected original figures were inspected in the recorded scopes. Raw replicate data and other cited studies were not independently assessed; laboratory bottles do not establish independent landscape replication.
- Concentration change is not a daily or field-normalized rate. No exclusive causal mediator or taxon is inferred from correlations or taxonomic abundance.
- Wiley original is all rights reserved and remains private, unregistered and unshared.
- Actual maintained writes, graph events, native histories and canonical review saves are zero. The preceding full QC is still active; fresh acceptance is required after applying this proposal.
- All 256 selected BioSample rows, six organism rows and 14 study rows were read across the five-path source assessment. Ninety-nine project rows were read in full; varying fields of the 64-row and 99-row archaeological project groups were not individually read. No complete-export or external-sequence validation is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T192805Z-geologic-sediment-hayakawa-response-v2
kind: record
repository: CultureBotAI/HabitatMech
title: 'Geological sediment: material hierarchy and two controlled assay responses'
started_at: '2026-12-13T19:16:29Z'
finished_at: '2026-12-13T19:28:05.531115Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate reading of complete current and projected records,
    exact source inputs, relevant parent definition and primary Methods/Results with
    original Table 2 and Figure 5. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: conf/record_review.yaml
    sha256: c2f5d0eb4c5744f5fe354c92184ddab144dc2688dba952b032b4f3d597bc08d6
    role: context
  - path: curation/causal_graphs/pyrite_containing.yaml
    sha256: 08f1d6dd7605d4583a811b53ad2cdcc69b24ee8c77232094339194150d4a8f93
    role: context
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/geologic__c55de755.yaml
    sha256: b301977f8a706d0601b5d3084cc788280e3521a5062ed03f62b8eae20ecffd51
    role: context
  - path: data/habitats/terrestrial/sediment__45c94e49.yaml
    sha256: b8ac5a9b6f821434584e0906e158ff2fe8643bc218961cc2c59362b0130c0aa9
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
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
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.eac5ec40c9
  path: data/habitats/terrestrial/sediment__45c94e49.yaml
  label: Sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__45c94e49.yaml
    role: Maintained target input
summary: GOLD.e00433021f is defined as a terrestrial biome environment determined
  by geological formations. Sediment material can occur in that biome without being
  a subtype. Remove only the GOLD context contribution and retain ENVO:00002007 sediment.
  A validated private projection adds the scoped Hayakawa 2013 assay graph. Application
  and fresh acceptance remain pending.
scope:
  description: One exact sediment owner, its source-context parent, and the selected
    controlled treatment response.
  selection: habitatmech:GOLD.eac5ec40c9 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.eac5ec40c9
  exclusions:
  - target: Exact GOLD item membership and other habitats
    reason: The selected daily GOLD metadata were assessed in the recorded scope,
      but complete item-level reconciliation with the frozen inventories and external
      archives remains incomplete. The experimental example is not assigned to every
      source member.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/sediment__45c94e49.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  summary: Actual native validation; log SHA256 3d87acc4975385190b9c2c9a01bebf4d4baefe1e3426f7cb2826e2ebcbd3142a.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/geologic-sediment-private/sediment__45c94e49.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  summary: Actual native validation; log SHA256 e75f4b2f17024a650ef0f0878ae46a001938abbfc7fec3327a753fe5b27d57c9.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/geologic-sediment-private/projection-sediment__45c94e49.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  summary: Actual native validation; log SHA256 7e686d90b080b00ce85b2342f2636a1698cb9d0fb8974e9008517f4c52db74a7.
- check_id: C4
  name: Complete-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/prepare_geologic_sediment_hayakawa2013.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  summary: Only causal_graphs, parent_habitats and derived exclusion history change.
    All 3217 other complete concepts are unchanged.
- check_id: C5
  name: Maintained generation and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  summary: The active run concerns the preceding fixed commit. This proposal still
    needs actual overlay/event/history application, forced canary, regeneration, rendering
    and fresh QC.
- check_id: C6
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  summary: Canonical frozen labels and definitions were inspected. Fresh applied-product
    correspondence remains required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__45c94e49.yaml
  locator: Whole maintained record
  summary: NARROW/SEEDED sediment in TERRESTRIAL category. No definition, taxon, parameter
    or causal graph. Two vocabulary nodes and two ORGANISM assertions are distinct
    from the 192-BioSample lookup, the 189-sample/six-study triad summary and seven
    frozen study rows. Counts are not summed or replaced by experimental replication.
  snapshot_sha256: b8ac5a9b6f821434584e0906e158ff2fe8643bc218961cc2c59362b0130c0aa9
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-private/exact-context.json
  locator: PATHS row 3043; GOLD path 817; BioSample lookup 150; triads 875-877; seven
    captured study rows; ontology 7164
  summary: The exact path and minted ID agree. No matching target decision, definition,
    parent exclusion or annotation row. Two discovered review bundles concern pyrite-containing
    sediment and defined media, not this owner; they were read as context only.
  snapshot_sha256: 62ba6803000b3447aa383d22f5e29245f748907df218c7cb1bcb417117afdc04
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Parent definition row 543 and decision row 1261; full generated geologic__c55de755
    record; ontology terrestrial biome row 7024
  summary: GOLD.e00433021f is defined as a terrestrial biome environment determined
    by geological formations. Sediment material can occur in that biome without being
    a subtype. Remove only the GOLD context contribution and retain ENVO:00002007
    sediment.
  snapshot_sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Hayakawa et al. 2013, original Methods 2.1-2.3 and 2.6, pages 640-642
  summary: 'Sediment from a near-surface volcanic sulfide deposit is a scoped example
    for this geological-sediment source path. A riverbed setting does not establish
    dry material or identity with the exact GOLD organisms and BioSamples. Riverbed
    KN versus CT: three bottles per treatment, 20 g dry-equivalent sediment and 400
    mL solution, 100 mg N/L KNO3 versus deionized water, N2 purge, 20 C, 208 days.
    Separate sterilization assay: 15 g sediment plus 50 mL nitrate solution, autoclaved
    121 C for 20 minutes versus untreated, three bottles per treatment, nitrate-N
    at 15 days.'
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Original Table 2 page 643; for riverbed sterilization, Results 3.2 paragraph
    26 and Figure 5a page 646
  summary: 'Table 2: riverbed sulfate change 2.4 +/- 0.66 versus 0.23 +/- 0.53 mmol/L,
    mean +/- SD, nonoverlapping c/d and b letters, Tukey P<0.05. Figure 5a: autoclaved
    riverbed sediment retains more nitrate-N than untreated at day 15, P<0.01, t test.
    Keep distinct assay endpoints and units; no digitized bar estimate.'
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-hayakawa2013-source-reading.json
  locator: Source identity, actual reread scope, habitat applicability, exclusions
    and rights
  summary: One graph, five nodes, two context links and two treatment-response edges.
    Autoclaving affects chemistry as well as biology. No exclusive electron donor,
    organism, microbial-only fraction, nitrate-pathway partition or field flux is
    assigned. The licensed original remains local and was not reacquired, registered
    or shared.
  snapshot_sha256: e6290b7987db982cbd4df6e19b0aefaaef7d797996a2496a03291ccacfffa561
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/geologic-sediment-hayakawa2013-projection-proof.json
  locator: Native checks, exact append-only context-parent exclusion and full private
    corpus comparison
  summary: One graph with 5 nodes and 4 edges; one parent-exclusion row. Actual maintained
    application, graph events, native histories and canonical review saves remain
    zero.
  snapshot_sha256: 70666b89d4be20bab30de9c91a52a83ebf7f392ad81b4d6d27f0738f41849ea0
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/geologic-sediment-proposal-reading.json
  locator: Whole current record, overlay, projection, diff and all three check logs
  summary: Preserve source provenance, path, category, grounding and mapping status.
    The parent exclusion is limited to the contextual contribution; every earlier
    input row and all unrelated complete records are preserved.
  snapshot_sha256: dae320e64073cac0ee1c984ff7a7c74c72c44af2b2f15fa9bf20a095a45f9c29
  accessed_at: '2026-12-13T19:25:24.598771Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json
  locator: Daily GOLD export 2026-12-11; exact selected BioSample/organism paths and
    linked studies; recorded project-reading scope
  summary: One Rifle background sediment sample (Gb0156031, well D04, 13 ft) links
    PMID27774985. It is not assigned to the Hayakawa or Holmes experiment. Fourteen
    Dusseldorf contaminated subsurface specimens and three Beijing sediment cultures
    have different preparation contexts. Three entries are explicitly Tonga Trench
    marine sediment (Gb0145774-Gb0145776) despite the terrestrial source path. Sixty-four
    Greenland midden entries include parasite-egg-enriched preparations and sediment;
    99 Eurasian archaeological entries include 14 named library-preparation/extraction
    negative controls. Eight Orkney entries are sediment horizons in a mire basin.
    The selected daily export has no organisms at this path; it does not retrospectively
    invalidate or replace the frozen two-ORGANISM count. The material class and scoped
    natural-sediment experiment remain applicable. Current source membership is heterogeneous
    and includes nonhabitat controls; do not infer all members are undisturbed terrestrial
    material or assign the experiment to every member. Retain historical counts and
    NARROW/SEEDED status. A future inventory refresh needs item-level provenance reconciliation;
    this private graph proposal does not clear that work.
  snapshot_sha256: 8e76254a00c7734b3534c0b91a850917420d04d7a87d31c87af470563c910039
  accessed_at: '2026-12-13T19:28:05.531115Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Scoped sediment material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: Sediment from a near-surface volcanic sulfide deposit is a scoped example
    for this geological-sediment source path. A riverbed setting does not establish
    dry material or identity with the exact GOLD organisms and BioSamples.
- assessment_id: A2
  area: grounding
  topic: Context used as material superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: GOLD.e00433021f is defined as a terrestrial biome environment determined
    by geological formations. Sediment material can occur in that biome without being
    a subtype. Remove only the GOLD context contribution and retain ENVO:00002007
    sediment.
- assessment_id: A3
  area: graph
  topic: Controlled treatment response and measured endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  - E8
  summary: One graph, five nodes, two context links and two treatment-response edges.
    Autoclaving affects chemistry as well as biology. No exclusive electron donor,
    organism, microbial-only fraction, nitrate-pathway partition or field flux is
    assigned.
- assessment_id: A4
  area: evidence
  topic: Assay applicability and inference limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E4
  - E5
  - E6
  summary: 'Table 2: riverbed sulfate change 2.4 +/- 0.66 versus 0.23 +/- 0.53 mmol/L,
    mean +/- SD, nonoverlapping c/d and b letters, Tukey P<0.05. Figure 5a: autoclaved
    riverbed sediment retains more nitrate-N than untreated at day 15, P<0.01, t test.
    Keep distinct assay endpoints and units; no digitized bar estimate.'
- assessment_id: A5
  area: provenance
  topic: Counts, optional fields and status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: Two vocabulary nodes and two ORGANISM assertions are distinct from the
    192-BioSample lookup, the 189-sample/six-study triad summary and seven frozen
    study rows. Counts are not summed or replaced by experimental replication. No
    taxon or parameter range is inherited from the parent, and no ITEM decision or
    status promotion is manufactured.
- assessment_id: A6
  area: completeness
  topic: Supported changes remain unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E7
  - E8
  summary: The hierarchy correction and optional graph gap remain open pending maintained
    application and fresh acceptance. This is not whole-corpus or exhaustive mechanism
    clearance.
- assessment_id: A7
  area: provenance
  topic: Current source metadata and limits of transfer
  outcome: supported
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  evidence_ids:
  - E2
  - E6
  - E9
  summary: The material class and scoped natural-sediment experiment remain applicable.
    Current source membership is heterogeneous and includes nonhabitat controls; do
    not infer all members are undisturbed terrestrial material or assign the experiment
    to every member. Retain historical counts and NARROW/SEEDED status. A future inventory
    refresh needs item-level provenance reconciliation; this private graph proposal
    does not clear that work.
findings:
- finding_id: F1
  issue_key: geologic-sediment-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Environmental context is incorrectly a superclass
  description: GOLD.e00433021f is defined as a terrestrial biome environment determined
    by geological formations. Sediment material can occur in that biome without being
    a subtype. Remove only the GOLD context contribution and retain ENVO:00002007
    sediment.
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: An incorrect is-a relation is major; a supported optional
    graph gap is minor. Private validation does not resolve maintained findings.
- finding_id: F2
  issue_key: geologic-sediment-assay-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported sediment assay graph is not maintained
  description: One graph, five nodes, two context links and two treatment-response
    edges. Autoclaving affects chemistry as well as biology. No exclusive electron
    donor, organism, microbial-only fraction, nitrate-pathway partition or field flux
    is assigned.
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__45c94e49.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: An incorrect is-a relation is major; a supported optional
    graph gap is minor. Private validation does not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the scoped graph and exact context-parent correction after preceding-batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.eac5ec40c9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__45c94e49.yaml
    role: Maintained target input
  generator: Native GOLD exclusion and causal-overlay loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Wait for the preceding full QC terminal audit and required repair; refresh exact
    inputs and review heads before native persistence.
  - Append only the inspected parent-exclusion row and causal overlay; preserve the
    true sediment superclass, original source path, count units, category and derived
    status.
  - 'Append one actual graph event and two native histories: overlay CREATE and source-parent
    exclusion EDIT. Preserve private licensed originals.'
  - Validate the overlay and strict record, preview seed and force the target canary,
    inspect the complete output, then regenerate the corpus and site and review complete
    diffs.
  - Pass reproduction, evidence, ontology-label and fresh full QC checks. Save an
    applied follow-up before resolving findings; retain approved provenance for off-base
    review commits.
limitations:
- Same-agent partial review, not independent peer review or exhaustive habitat-mechanism
  coverage.
- Current metadata include 192 BioSamples across seven studies and no organisms on
  this exact path, whereas the frozen vocabulary count is two ORGANISM assertions.
  Metadata include three marine Tonga Trench samples, enrichment cultures, parasite-egg
  preparations and 14 named negative controls (Gb0164830-Gb0164843). They do not establish
  192 independent undisturbed terrestrial habitats. The proposal does not refresh
  counts, clear source membership, or assign sulfide-rich chemistry and responses
  to every member. The existing pyrite-overlay section locator remains a separate
  pending correction.
- Original main prose and selected original figures were inspected in the recorded
  scopes. Raw replicate data and other cited studies were not independently assessed;
  laboratory bottles do not establish independent landscape replication.
- Concentration change is not a daily or field-normalized rate. No exclusive causal
  mediator or taxon is inferred from correlations or taxonomic abundance.
- Wiley original is all rights reserved and remains private, unregistered and unshared.
- Actual maintained writes, graph events, native histories and canonical review saves
  are zero. The preceding full QC is still active; fresh acceptance is required after
  applying this proposal.
- All 256 selected BioSample rows, six organism rows and 14 study rows were read across
  the five-path source assessment. Ninety-nine project rows were read in full; varying
  fields of the 64-row and 99-row archaeological project groups were not individually
  read. No complete-export or external-sequence validation is claimed.
links:
- .temp/soil-causal-20261210/geologic-sediment-hayakawa2013-projection-proof.json
- .temp/soil-causal-20261210/geologic-sediment-proposal-reading.json
- https://doi.org/10.1002/jgrg.20060
- .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json
```
