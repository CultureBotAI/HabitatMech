# Fen: material-parent correction and scoped flooding evidence

- Review: 20261210T130814Z-fen-parent-and-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T13:05:21Z
- Finished UTC: 2026-12-10T13:08:14Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed major finding: a GOLD source-path context adds peat soil as a superclass of the fen ecosystem. Two experimentally scoped private graphs validate but have not been applied. Final checks remain pending.

## Scope And Provenance

Whole canonical fen record and relevant exact source/ontology/decision inputs inspected; prospective graph evidence assessed at experiment and measured-endpoint level.

Selection: Soil-priority causal curation: follow the peat-soil source branch to its fen ecosystem record.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75cc9eeba893ea0d365548fff90c1d3e9d372555.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000232 | data/habitats/terrestrial/fen.yaml | generated | fen |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record strict validation | passed | True | ENVO:00000232 | Three current files scanned; zero error rows. Structural validity does not resolve the parent finding. |
| Private fen overlay schema | passed | False | ENVO:00000232 | Private two-graph/six-edge candidate passed closed-schema validation. |
| Private overlay owner integrity | passed | False | ENVO:00000232 | Four private overlays with six graphs validated against their live owners; none applied. |
| Final offline quality gates | unavailable | True | ENVO:00000232 | A full run remains active on unchanged committed science inputs. No terminal result or full-QC pass exists. Required review-base publication still awaits explicit approval. |

## Scientific And Domain Assessments

### Canonical ecosystem and source roles

identity: supported. Targets: ENVO:00000232.

Retain canonical fen ecosystem identity, local-versus-medium distinction, source assertions and native status.

### Strictly broader parents

grounding: concern. Targets: ENVO:00000232.

The source-derived peat-soil parent is a material-context error; its independent peatland parent is retained.

### Prospective experimental scope

graph: supported. Targets: ENVO:00000232.

The private candidate preserves author-identified floating-fen material, sodium co-addition, laboratory replication and separate endpoints; it neither generalizes to all fens nor substitutes soil pore-water pH for groundwater measurements.

### Prior findings and alternative sources

provenance: supported. Targets: ENVO:00000232.

Existing aquatic-source issues remain distinct and unresolved. Acidic-fen and nutrient-gradient evidence is retained with access and identity limitations rather than forced into a causal graph.

## Findings

### F1: Fen ecosystem inherits a soil-material superclass

major / open / confirmed; issue key: fen-ecosystem-has-peat-soil-parent.

Exclude the exact Soil &gt; Peat &gt; Fen GOLD parent contribution to peat soil. Keep the independent peatland ontology parent, source identity decision, original counts/units, taxon association and native lifecycle. The material is a sampled component/context rather than a superclass of the ecosystem.

## Recommended Actions And Acceptance Checks

### R1

Exclude the exact guarded material-parent contribution, append native history and regenerate through an inspected forced canary. Optional source-scoped graph enrichment must retain the assessed treatment and habitat limits.

- Only the exact GOLD.7aa9e7da9a parent contribution to ENVO:00005774 is removed.
- Source counts/units, one taxon association, identity decision and native EXACT/SEEDED status remain unchanged.
- Each added graph edge reflects the inspected material, compound intervention and measured endpoint; no pooled P value is assigned to a fen-specific contrast.
- Native history, forced canary, strict/overlay validation, reproduction, ontology correspondence, site/map and full QC pass before final scientific completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fen.yaml; Whole generated record, all source attestations, sole ranked taxon and curation history | supports | The canonical fen is an EXACT/SEEDED ecosystem record with both peatland and peat-soil parents. Its GOLD source has no emitted zero organism count; its PREGO source reports one TAXON association. It has no asserted causal graph. |
| E2 | data/raw/ontology_terms.tsv; Exact fen, peatland and peat-soil rows; ontology_subclass_edges.tsv | supports | The pinned fen definition denotes a freshwater peatland with chemically basic groundwater. The ontology contributes peatland as a superclass. Peat soil is a histosol material, not a broader ecosystem. |
| E3 | src/habitatmech/seed.py; Native ingest_gold execution with committed decision, mapping, ontology and exclusion inputs | supports | Source mint GOLD.7aa9e7da9a resolves to canonical fen. Its Soil &gt; Peat &gt; Fen path contributes peat soil through the resolved Peat parent. The exact input row has GOLD node 5804 and zero organism/study/biosample assertions; the separate aquatic Fen source remains GOLD.9de4fdaa2a and has its own wetland-area parent. |
| E4 | data/raw/gold_path_triads.tsv; Exact Soil &gt; Peat &gt; Fen local and medium rows and separate count tables | supports | Five annotated samples across three studies agree on local fen. The most frequent medium is peat soil, with 0.80 sample share and two agreeing studies. These are different roles. The separate path-biosample count 159 and PREGO one TAXON assertion must not replace or be summed with frozen GOLD organism counts. |
| E5 | https://doi.org/10.1007/s10533-007-9135-x; Loeb et al. 2007 original 14-page PDF: Methods; Tables 1, 2, 4, 5; Figures 4–6; Results/Discussion | supports | A prospective site-scoped graph uses author-identified floating-fen soil from an old Meuse oxbow. Four laboratory replicates per treatment were subjected to sodium-sulfate enrichment; sodium changed from 2 to 4 mM as sulfate changed from 0 to 1 mM. Aquarium methane concentration, free sulfide and raft height are separate endpoints from anoxic-bottle methane-production slopes. No experiment isolates methane mediation or selects microbial guilds. The buffered soil pore water is not a direct measurement of groundwater chemistry. |
| E6 | reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml; Actual target, assessments, finding and action; current GitHub issues 1398 and 1155 bodies read | supports | The prior native review targets a different aquatic Fen source concept and retains an open mapping-endpoint finding. Issue 1155 corrects an older report's citation of PATHS.tsv as a source-parent authority. Neither is this canonical ecosystem-to-material parent defect, and neither is resolved here. |
| E7 | https://doi.org/10.1111/j.1574-6941.2008.00523.x; Reiche et al. 2008 original full PDF Methods, Table 1, Figure 7 and relevant Results/Discussion | context_only | This acidic-fen experiment is retained as research evidence but not selected for canonical-fen graph attachment because the exact habitat-definition match remains uncertain. Its FeIII treatment lowers methane production to 54 percent of control while FeII forms; that is not a demonstrated microbial-competition mechanism. |
| E8 | https://doi.org/10.1029/2005JG000152; Keller et al. 2006 publisher web Methods, Tables 1/2 and main Results; legal access attempts | context_only | Rich-fen surface peat responded to both phosphate and salt amendments. Pooled short-term samples and unreplicated field treatment plots limit causal interpretation. This study is not used for the prospective graph; failed PDF acquisition and unrelated Valency semantic fallback are preserved, not presented as successful full-text retrieval. |

## Limits And Additional Notes

- Private partial self-review; no maintained scientific inputs changed in this observation.
- Loeb et al. 2007 directly calls the site a floating fen and reports buffered pore water; direct groundwater chemistry was not independently measured in this review.
- Sodium co-addition prevents claiming an isolated sulfate-ion effect. Four laboratory replicates per treatment are not independent fen sites.
- The former aquatic Fen and Bog mapping-endpoint findings in issue 1398 remain unresolved; issue 1155 concerns a separate historical-report citation.
- Selected originals are locally durable but the shared-library receipts remain exit2 pendingDrive publication, not shared.
- Required full QC and retained-base publication are unfinished.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T130814Z-fen-parent-and-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Fen: material-parent correction and scoped flooding evidence'
started_at: '2026-12-10T13:05:21Z'
finished_at: '2026-12-10T13:08:14Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and evidence assessment by the curation agent;
    no independent endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'One confirmed major finding: a GOLD source-path context adds peat soil as
  a superclass of the fen ecosystem. Two experimentally scoped private graphs validate
  but have not been applied. Final checks remain pending.'
source:
  git_revision: 75cc9eeba893ea0d365548fff90c1d3e9d372555
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: d63a8439c9997c2d8352c1e663d4a05191d404d0dfeff5119aa580e0364c9dd3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 76f26607ce13afa5f71e0c4f9ca6db7fe6a89a251754fdf660ec4081d99a4f87
    role: context
  - path: curation/term_requests.tsv
    sha256: 4625b92e89c041c0f467e328567f7bcc53f4637b5938ee796abcec362da01cae
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/aquatic/fen__a3c5fc09.yaml
    sha256: c01c6ab70ac95f9ad7870aa5f2d2303adae534f4c78b0ffa6f0e55471600997b
    role: context
  - path: data/habitats/terrestrial/fen.yaml
    sha256: 6eab1399ef2127fcce40523e06759f438b37b27d24720f1d9414e4d427e939ab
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml
    sha256: 8614e8265b09596c6cb9e7c40ef19a3ea9471c5003bd42f6aec2bde13b7385e3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00000232
  path: data/habitats/terrestrial/fen.yaml
  label: fen
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Prospective mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
scope:
  description: Whole canonical fen record and relevant exact source/ontology/decision
    inputs inspected; prospective graph evidence assessed at experiment and measured-endpoint
    level.
  selection: 'Soil-priority causal curation: follow the peat-soil source branch to
    its fen ecosystem record.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000232
  exclusions:
  - target: Separate aquatic Fen and Bog scientific completion
    reason: Their current records and prior findings were read as context; this observation
      does not supersede or resolve their distinct mapping-endpoint findings.
  - target: Every microbial taxon potentially associated with a fen
    reason: The single emitted PREGO association is preserved as source evidence,
      not used to assign experimental mechanism to that taxon.
checks:
- check_id: C1
  name: Current record strict validation
  command: just validate-strict data/habitats/terrestrial/fen.yaml data/habitats/aquatic/fen__a3c5fc09.yaml
    data/habitats/other/blanket_bog.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Three current files scanned; zero error rows. Structural validity does
    not resolve the parent finding.
- check_id: C2
  name: Private fen overlay schema
  command: just validate-causal .temp/soil-causal-20261210/fen-bog-next-drafts/fen.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Private two-graph/six-edge candidate passed closed-schema validation.
- check_id: C3
  name: Private overlay owner integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/fen-bog-next-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000232
  summary: Four private overlays with six graphs validated against their live owners;
    none applied.
- check_id: C4
  name: Final offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000232
  summary: A full run remains active on unchanged committed science inputs. No terminal
    result or full-QC pass exists. Required review-base publication still awaits explicit
    approval.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fen.yaml
  locator: Whole generated record, all source attestations, sole ranked taxon and
    curation history
  summary: The canonical fen is an EXACT/SEEDED ecosystem record with both peatland
    and peat-soil parents. Its GOLD source has no emitted zero organism count; its
    PREGO source reports one TAXON association. It has no asserted causal graph.
  accessed_at: '2026-12-10T13:08:14Z'
  support: supports
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Exact fen, peatland and peat-soil rows; ontology_subclass_edges.tsv
  summary: The pinned fen definition denotes a freshwater peatland with chemically
    basic groundwater. The ontology contributes peatland as a superclass. Peat soil
    is a histosol material, not a broader ecosystem.
  accessed_at: '2026-12-10T13:08:14Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: src/habitatmech/seed.py
  locator: Native ingest_gold execution with committed decision, mapping, ontology
    and exclusion inputs
  summary: Source mint GOLD.7aa9e7da9a resolves to canonical fen. Its Soil > Peat
    > Fen path contributes peat soil through the resolved Peat parent. The exact input
    row has GOLD node 5804 and zero organism/study/biosample assertions; the separate
    aquatic Fen source remains GOLD.9de4fdaa2a and has its own wetland-area parent.
  accessed_at: '2026-12-10T13:08:14Z'
  support: supports
  snapshot_sha256: 9d859e08d6d44119a610692ef740734fda03f6617ccd197852caec5b236c6195
- evidence_id: E4
  kind: record_content
  reference: data/raw/gold_path_triads.tsv
  locator: Exact Soil > Peat > Fen local and medium rows and separate count tables
  summary: Five annotated samples across three studies agree on local fen. The most
    frequent medium is peat soil, with 0.80 sample share and two agreeing studies.
    These are different roles. The separate path-biosample count 159 and PREGO one
    TAXON assertion must not replace or be summed with frozen GOLD organism counts.
  accessed_at: '2026-12-10T13:08:14Z'
  support: supports
  snapshot_sha256: 277c73fe4898399b4a11cfe010f03ea9b3b20954a99c0047d8b53aeb474c33ce
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-007-9135-x
  locator: 'Loeb et al. 2007 original 14-page PDF: Methods; Tables 1, 2, 4, 5; Figures
    4–6; Results/Discussion'
  summary: A prospective site-scoped graph uses author-identified floating-fen soil
    from an old Meuse oxbow. Four laboratory replicates per treatment were subjected
    to sodium-sulfate enrichment; sodium changed from 2 to 4 mM as sulfate changed
    from 0 to 1 mM. Aquarium methane concentration, free sulfide and raft height are
    separate endpoints from anoxic-bottle methane-production slopes. No experiment
    isolates methane mediation or selects microbial guilds. The buffered soil pore
    water is not a direct measurement of groundwater chemistry.
  accessed_at: '2026-12-10T13:08:14Z'
  support: supports
  snapshot_sha256: b148c75cca0c0492a08839ac01e230adc1c1f3d4c4e106e3c186df1846a13576
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml
  locator: Actual target, assessments, finding and action; current GitHub issues 1398
    and 1155 bodies read
  summary: The prior native review targets a different aquatic Fen source concept
    and retains an open mapping-endpoint finding. Issue 1155 corrects an older report's
    citation of PATHS.tsv as a source-parent authority. Neither is this canonical
    ecosystem-to-material parent defect, and neither is resolved here.
  accessed_at: '2026-12-10T13:08:14Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2008.00523.x
  locator: Reiche et al. 2008 original full PDF Methods, Table 1, Figure 7 and relevant
    Results/Discussion
  summary: This acidic-fen experiment is retained as research evidence but not selected
    for canonical-fen graph attachment because the exact habitat-definition match
    remains uncertain. Its FeIII treatment lowers methane production to 54 percent
    of control while FeII forms; that is not a demonstrated microbial-competition
    mechanism.
  accessed_at: '2026-12-10T13:08:14Z'
  support: context_only
  snapshot_sha256: 9884ab69d343f321e1ae3aefe8cff23823f46e96e919e253f1babe1ba3b55c0b
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1029/2005JG000152
  locator: Keller et al. 2006 publisher web Methods, Tables 1/2 and main Results;
    legal access attempts
  summary: Rich-fen surface peat responded to both phosphate and salt amendments.
    Pooled short-term samples and unreplicated field treatment plots limit causal
    interpretation. This study is not used for the prospective graph; failed PDF acquisition
    and unrelated Valency semantic fallback are preserved, not presented as successful
    full-text retrieval.
  accessed_at: '2026-12-10T13:08:14Z'
  support: context_only
  snapshot_sha256: 85d08966d2b5103c8c26e29263e2f605d67f08fde1e3a67f31f26513f422a866
assessments:
- assessment_id: A1
  area: identity
  topic: Canonical ecosystem and source roles
  outcome: supported
  summary: Retain canonical fen ecosystem identity, local-versus-medium distinction,
    source assertions and native status.
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
- assessment_id: A2
  area: grounding
  topic: Strictly broader parents
  outcome: concern
  summary: The source-derived peat-soil parent is a material-context error; its independent
    peatland parent is retained.
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E2
  - E3
  - E4
- assessment_id: A3
  area: graph
  topic: Prospective experimental scope
  outcome: supported
  summary: The private candidate preserves author-identified floating-fen material,
    sodium co-addition, laboratory replication and separate endpoints; it neither
    generalizes to all fens nor substitutes soil pore-water pH for groundwater measurements.
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E5
- assessment_id: A4
  area: provenance
  topic: Prior findings and alternative sources
  outcome: supported
  summary: Existing aquatic-source issues remain distinct and unresolved. Acidic-fen
    and nutrient-gradient evidence is retained with access and identity limitations
    rather than forced into a causal graph.
  target_ids:
  - ENVO:00000232
  evidence_ids:
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: fen-ecosystem-has-peat-soil-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Fen ecosystem inherits a soil-material superclass
  description: Exclude the exact Soil > Peat > Fen GOLD parent contribution to peat
    soil. Keep the independent peatland ontology parent, source identity decision,
    original counts/units, taxon association and native lifecycle. The material is
    a sampled component/context rather than a superclass of the ecosystem.
  target_ids:
  - ENVO:00000232
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2391
actions:
- action_id: R1
  description: Exclude the exact guarded material-parent contribution, append native
    history and regenerate through an inspected forced canary. Optional source-scoped
    graph enrichment must retain the assessed treatment and habitat limits.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000232
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen.yaml
    role: Prospective mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Only the exact GOLD.7aa9e7da9a parent contribution to ENVO:00005774 is removed.
  - Source counts/units, one taxon association, identity decision and native EXACT/SEEDED
    status remain unchanged.
  - Each added graph edge reflects the inspected material, compound intervention and
    measured endpoint; no pooled P value is assigned to a fen-specific contrast.
  - Native history, forced canary, strict/overlay validation, reproduction, ontology
    correspondence, site/map and full QC pass before final scientific completion.
limitations:
- Private partial self-review; no maintained scientific inputs changed in this observation.
- Loeb et al. 2007 directly calls the site a floating fen and reports buffered pore
  water; direct groundwater chemistry was not independently measured in this review.
- Sodium co-addition prevents claiming an isolated sulfate-ion effect. Four laboratory
  replicates per treatment are not independent fen sites.
- The former aquatic Fen and Bog mapping-endpoint findings in issue 1398 remain unresolved;
  issue 1155 concerns a separate historical-report citation.
- Selected originals are locally durable but the shared-library receipts remain exit2
  pendingDrive publication, not shared.
- Required full QC and retained-base publication are unfinished.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2391
- https://github.com/CultureBotAI/HabitatMech/issues/1398
- https://github.com/CultureBotAI/HabitatMech/issues/1155
```
