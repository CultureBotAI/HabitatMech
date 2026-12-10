# Forested area: material parent and scope of tracer, profile and deadwood evidence

- Review: 20261210T140517Z-forested-area-causal-and-parent-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T13:50:35Z
- Finished UTC: 2026-12-10T14:05:17Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Four confirmed major findings concern the material parent and overextended cellulose, nutrient-mobilization and deadwood-cooperation claims. Canopy, exudate and root-carbon citations still require assessment; no science correction is applied.

## Scope And Provenance

Whole generated record and maintained graph read; native source-parent proof and three selected original studies assessed.

Selection: Soil-priority continuation from the forest-soil and boreal-forest audits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75cc9eeba893ea0d365548fff90c1d3e9d372555.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000111 | data/habitats/terrestrial/forested_area.yaml | generated | forested area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record validation | passed | True | ENVO:00000111 | One current record scanned, zero errors. This is structural validation, not scientific endorsement. |
| Final offline quality gates | unavailable | True | ENVO:00000111 | Full QC is active on unchanged committed science. No terminal pass exists; retained-base publication also remains pending explicit approval. |

## Scientific And Domain Assessments

### Identity and source roles

identity: supported. Targets: ENVO:00000111.

Retain the current forested-area identity and existing explicit decisions. The source-triad medium is contextual evidence, not an automatic identity override.

### Strictly broader hierarchy

grounding: concern. Targets: ENVO:00000111.

The sole GOLD soil-parent contribution is a material-context error; independent woodland superclass remains supported.

### Measured tracer, profile and transcript endpoints versus causal interpretation

graph: concern. Targets: ENVO:00000111.

Three primary studies support scoped tracer, spatial-profile and deadwood-transcript/community-assay results. They do not support isolated lignin selection, combined nitrogen/phosphorus mobilization or experimentally isolated fungal-bacterial cooperation. Remaining unassessed claims are not declared disproved.

### Quote exceptions

evidence: concern. Targets: ENVO:00000111.

The existing quote-repair issue remains open; quotation validation and mechanistic support are distinct checks.

## Findings

### F1: A GOLD context path makes soil a superclass of forested area

major / open / confirmed; issue key: forested-area-material-parent.

Exclude only the verified GOLD.d7f0578b0b contribution to ENVO:00001998. Keep ENVO:00000109, existing source identity decisions and native status; do not reinterpret soil medium as area identity.

### F2: Cellulose tracing is generalized to lignocellulose selection and direct decomposition

major / open / confirmed; issue key: forested-area-cellulose-tracing-overclaim.

Use the measured substrate and carbon-tracer endpoints, with horizon, incubation, replication and cross-feeding limits. Do not infer a lignin effect, cellulose-caused biomass proliferation versus an unamended control, or direct extracellular degradation by every labelled organism.

### F3: Observational nitrogen profiles are extended to causal nitrogen and phosphorus mobilization

major / open / confirmed; issue key: forested-area-nutrient-profile-overclaim.

Separate measured community and isotope profiles from inferred nitrogen uptake, and remove the unsupported phosphorus endpoint. Retain source and horizon scope; do not substitute a title quote for mechanistic evidence.

### F4: Deadwood transcript and community assays are extended to an isolated fungal-bacterial causal chain

major / open / confirmed; issue key: forested-area-deadwood-cooperation-overclaim.

Represent functional transcript assignments and whole-community gas assays with their measurement limitations. Do not equate transcript fractions with enzyme-specific activity or infer that a tested substrate or fungal intervention isolated bacterial access to wood.

## Recommended Actions And Acceptance Checks

### R1

Finish source-by-source graph assessment, curate the evidence-scoped overlay and exact source-parent exclusion, append native history and regenerate through the native writer.

- Preserve stable identifiers where their scientific meaning remains valid, and document any explicitly retired composite claims.
- Use measured cellulose-carbon endpoints and distinguish direct degradation, assimilation, expression and association.
- Remove only the exact GOLD soil-context parent; retain woodland and all source count/unit/status fields.
- Resolve stale quote exceptions using the pinned native ledger tool, without new waivers.
- Append native history, inspect the forced canary, and pass strict evidence, structural, reproduction, ontology, site/map and full QC checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forested_area.yaml; Whole generated record, all 18 edges, 16 nodes, 50 characteristic-taxon entries and eight history events | supports | The EXACT/REVIEWED area has woodland and soil parents, 433 GOLD ORGANISM assertions, 420 BacDive STRAIN assertions and 2798 PREGO TAXON associations. No environmental-parameter bands or exact protein examples are emitted. |
| E2 | curation/causal_graphs/forested_area.yaml; Whole maintained overlay; lignocellulose_selects_saprotrophs and forest_bacteria_contribute_to_decomposition | supports | A cellulose tracer study is used for a recalcitrant-lignocellulose selection claim and an unqualified bacterial decomposition contribution. General forest compartments and several other studies are combined into one broad chain. |
| E3 | https://doi.org/10.1111/j.1574-6941.2012.01343.x; Original PDF Methods, relevant Results, Tables 1–2 and Discussion; Figures 1–2 visually inspected | supports | Separately pooled spruce litter and organic-horizon soil were incubated with 13C-cellulose. The study measures labelled CO2, heavy DNA and gene amplicons. No lignin manipulation or unamended incubation control is described. Cross-feeding risk and heavy-DNA backgrounds limit direct-degrader attribution; day 22 was excluded from taxonomic sequencing for that reason. |
| E4 | src/habitatmech/seed.py; Native ingest_gold with current decisions, ontology and guarded exclusions | supports | The sole GOLD path contributing to this owner is GOLD.d7f0578b0b, Soil &gt; Forest, which adds soil as a parent. The 591 path BioSamples and 567 triad-annotated samples are distinct from the 433 organism assertions. Triads distinguish local forest area from sampled soil medium. |
| E5 | data/raw/ontology_terms.tsv; ENVO:00000111, ENVO:00000109 and ENVO:00001998; ontology_subclass_edges.tsv | supports | The area is defined by dense tree cover and has the independent woodland-area superclass. Soil is defined as environmental material, not an area superclass. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2284; Open issue and the 15 current known-quote exceptions for forested_area | context_only | Existing quote-repair findings are retained as separate unresolved context. A title match or quote-gate exception does not prove a scientific mechanism. |
| E7 | https://doi.org/10.1111/j.1469-8137.2006.01936.x; Original PDF Methods, Results and Discussion; original Figures 2 and 3 visually inspected | supports | Observational vertical profiles combine fungal ITS, C:N, radiocarbon and natural-abundance nitrogen isotopes. The authors interpret the patterns as supporting mycorrhizal nitrogen acquisition; there is no phosphorus-mobilization assay or isolated causal nitrogen-transfer experiment. |
| E8 | https://doi.org/10.1128/mSystems.01078-20; Original Europe PMC JATS identity and selected Methods/Results, with complete Results/Discussion and Methods through metagenome-assembled-genome analysis read from the provider text | supports | Mixed-forest deadwood metatranscriptomes show functional transcript assignments, alongside CO2 production and acetylene-reduction assays. Fungal transcript dominance is not measured protein-specific catalytic activity. Observational log age and pH comparisons do not isolate fungal opening of wood to bacteria. No removal or substrate/nutrient intervention tests that proposed cooperation. |

## Limits And Additional Notes

- Partial self-review; maintained science inputs are unchanged.
- The full broader forest graph is not scientifically approved; canopy, exudate and root-carbon citations remain to be inspected in full.
- Laboratory replicates use pooled field material, and the tracer study does not describe an unamended incubation control.
- No isolated lignin, recalcitrance, nitrogen/phosphorus mobilization or protein-specific effect is inferred.
- Private source originals are retained; library publication is receipt-specific and not claimed here.
- Final QC and retained-review-base publication remain unfinished.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T140517Z-forested-area-causal-and-parent-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forested area: material parent and scope of tracer, profile and deadwood evidence'
started_at: '2026-12-10T13:50:35Z'
finished_at: '2026-12-10T14:05:17Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate scientific source assessment by the curation agent;
    no independent endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Four confirmed major findings concern the material parent and overextended
  cellulose, nutrient-mobilization and deadwood-cooperation claims. Canopy, exudate
  and root-carbon citations still require assessment; no science correction is applied.
source:
  git_revision: 75cc9eeba893ea0d365548fff90c1d3e9d372555
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/forested_area.yaml
    sha256: db1f2f510df61580fa5cf376313465d2c816ab42d31925d9328bccc5f790351d
    role: context
  - path: curation/decisions.tsv
    sha256: d63a8439c9997c2d8352c1e663d4a05191d404d0dfeff5119aa580e0364c9dd3
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 17079c424dc9db8a2f4ec14efeb566d4987c9d313f600095de5879b56bd8aebc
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
  - path: data/habitats/terrestrial/forested_area.yaml
    sha256: 5bf0cab169f679ca3777f3fc8aa9c6ba5e7d500837ee805814ac0c3be08f483b
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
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
  - path: references_cache/PMID_17244056.md
    sha256: ba475f26f0011f97b9037fa76ce55cc315b6779ab74e3d0d7c403366d5fc3d10
    role: context
  - path: references_cache/PMID_33436515.md
    sha256: c90b994887385c3ad856e1fbc353ea06fd73f8eeba8acc6798ac4b426a9dd364
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00000111
  path: data/habitats/terrestrial/forested_area.yaml
  label: forested area
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native harmonization and generated-record writer
scope:
  description: Whole generated record and maintained graph read; native source-parent
    proof and three selected original studies assessed.
  selection: Soil-priority continuation from the forest-soil and boreal-forest audits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000111
  exclusions:
  - target: Remaining forested-area graph citations
    reason: Complete source-level assessment of the remaining canopy, exudate and
      root-carbon citations is not finished. Unassessed claims are not declared false.
  - target: All associated-taxon identifiers
    reason: All 50 entries were read as source associations; no complete current taxonomy
      audit or claim of characteristic functional presence is made.
checks:
- check_id: C1
  name: Current strict record validation
  command: just validate-strict data/habitats/terrestrial/forested_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000111
  summary: One current record scanned, zero errors. This is structural validation,
    not scientific endorsement.
- check_id: C2
  name: Final offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000111
  summary: Full QC is active on unchanged committed science. No terminal pass exists;
    retained-base publication also remains pending explicit approval.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forested_area.yaml
  locator: Whole generated record, all 18 edges, 16 nodes, 50 characteristic-taxon
    entries and eight history events
  summary: The EXACT/REVIEWED area has woodland and soil parents, 433 GOLD ORGANISM
    assertions, 420 BacDive STRAIN assertions and 2798 PREGO TAXON associations. No
    environmental-parameter bands or exact protein examples are emitted.
  accessed_at: '2026-12-10T13:58:25Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/forested_area.yaml
  locator: Whole maintained overlay; lignocellulose_selects_saprotrophs and forest_bacteria_contribute_to_decomposition
  summary: A cellulose tracer study is used for a recalcitrant-lignocellulose selection
    claim and an unqualified bacterial decomposition contribution. General forest
    compartments and several other studies are combined into one broad chain.
  accessed_at: '2026-12-10T13:58:25Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01343.x
  locator: Original PDF Methods, relevant Results, Tables 1–2 and Discussion; Figures
    1–2 visually inspected
  summary: Separately pooled spruce litter and organic-horizon soil were incubated
    with 13C-cellulose. The study measures labelled CO2, heavy DNA and gene amplicons.
    No lignin manipulation or unamended incubation control is described. Cross-feeding
    risk and heavy-DNA backgrounds limit direct-degrader attribution; day 22 was excluded
    from taxonomic sequencing for that reason.
  accessed_at: '2026-12-10T13:58:25Z'
  support: supports
  snapshot_sha256: f23570fd4c21362f6d0574400080d2273673f53247d160f89cbef34363ada32d
- evidence_id: E4
  kind: record_content
  reference: src/habitatmech/seed.py
  locator: Native ingest_gold with current decisions, ontology and guarded exclusions
  summary: The sole GOLD path contributing to this owner is GOLD.d7f0578b0b, Soil
    > Forest, which adds soil as a parent. The 591 path BioSamples and 567 triad-annotated
    samples are distinct from the 433 organism assertions. Triads distinguish local
    forest area from sampled soil medium.
  accessed_at: '2026-12-10T13:58:25Z'
  support: supports
  snapshot_sha256: 16f307b6d75dc8296463a0b5dda34834d80e1c3bc5acb235f4744b4b37aafdce
- evidence_id: E5
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000111, ENVO:00000109 and ENVO:00001998; ontology_subclass_edges.tsv
  summary: The area is defined by dense tree cover and has the independent woodland-area
    superclass. Soil is defined as environmental material, not an area superclass.
  accessed_at: '2026-12-10T13:58:25Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2284
  locator: Open issue and the 15 current known-quote exceptions for forested_area
  summary: Existing quote-repair findings are retained as separate unresolved context.
    A title match or quote-gate exception does not prove a scientific mechanism.
  accessed_at: '2026-12-10T13:58:25Z'
  support: context_only
  snapshot_sha256: af20d40185548dbd9568ec38e11e37622b47fec97541355b31e5dbd897122d2a
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.2006.01936.x
  locator: Original PDF Methods, Results and Discussion; original Figures 2 and 3
    visually inspected
  summary: Observational vertical profiles combine fungal ITS, C:N, radiocarbon and
    natural-abundance nitrogen isotopes. The authors interpret the patterns as supporting
    mycorrhizal nitrogen acquisition; there is no phosphorus-mobilization assay or
    isolated causal nitrogen-transfer experiment.
  accessed_at: '2026-12-10T14:05:17Z'
  support: supports
  snapshot_sha256: b77cbb3ff3e721cae1cdbe3f02a2f1e581397bb3a46139c98d8f669c58f30c8f
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1128/mSystems.01078-20
  locator: Original Europe PMC JATS identity and selected Methods/Results, with complete
    Results/Discussion and Methods through metagenome-assembled-genome analysis read
    from the provider text
  summary: Mixed-forest deadwood metatranscriptomes show functional transcript assignments,
    alongside CO2 production and acetylene-reduction assays. Fungal transcript dominance
    is not measured protein-specific catalytic activity. Observational log age and
    pH comparisons do not isolate fungal opening of wood to bacteria. No removal or
    substrate/nutrient intervention tests that proposed cooperation.
  accessed_at: '2026-12-10T14:05:17Z'
  support: supports
  snapshot_sha256: b142087cc0404c859438a32fe78cafbd8bbd7494fda93011a42ad663029d5f4b
assessments:
- assessment_id: A1
  area: identity
  topic: Identity and source roles
  outcome: supported
  summary: Retain the current forested-area identity and existing explicit decisions.
    The source-triad medium is contextual evidence, not an automatic identity override.
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E4
  - E5
- assessment_id: A2
  area: grounding
  topic: Strictly broader hierarchy
  outcome: concern
  summary: The sole GOLD soil-parent contribution is a material-context error; independent
    woodland superclass remains supported.
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E4
  - E5
- assessment_id: A3
  area: graph
  topic: Measured tracer, profile and transcript endpoints versus causal interpretation
  outcome: concern
  summary: Three primary studies support scoped tracer, spatial-profile and deadwood-transcript/community-assay
    results. They do not support isolated lignin selection, combined nitrogen/phosphorus
    mobilization or experimentally isolated fungal-bacterial cooperation. Remaining
    unassessed claims are not declared disproved.
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E2
  - E3
  - E7
  - E8
- assessment_id: A4
  area: evidence
  topic: Quote exceptions
  outcome: concern
  summary: The existing quote-repair issue remains open; quotation validation and
    mechanistic support are distinct checks.
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E6
findings:
- finding_id: F1
  issue_key: forested-area-material-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: A GOLD context path makes soil a superclass of forested area
  description: Exclude only the verified GOLD.d7f0578b0b contribution to ENVO:00001998.
    Keep ENVO:00000109, existing source identity decisions and native status; do not
    reinterpret soil medium as area identity.
  target_ids:
  - ENVO:00000111
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
- finding_id: F2
  issue_key: forested-area-cellulose-tracing-overclaim
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Cellulose tracing is generalized to lignocellulose selection and direct decomposition
  description: Use the measured substrate and carbon-tracer endpoints, with horizon,
    incubation, replication and cross-feeding limits. Do not infer a lignin effect,
    cellulose-caused biomass proliferation versus an unamended control, or direct
    extracellular degradation by every labelled organism.
  target_ids:
  - ENVO:00000111
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
- finding_id: F3
  issue_key: forested-area-nutrient-profile-overclaim
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Observational nitrogen profiles are extended to causal nitrogen and phosphorus
    mobilization
  description: Separate measured community and isotope profiles from inferred nitrogen
    uptake, and remove the unsupported phosphorus endpoint. Retain source and horizon
    scope; do not substitute a title quote for mechanistic evidence.
  target_ids:
  - ENVO:00000111
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - E2
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
- finding_id: F4
  issue_key: forested-area-deadwood-cooperation-overclaim
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Deadwood transcript and community assays are extended to an isolated fungal-bacterial
    causal chain
  description: Represent functional transcript assignments and whole-community gas
    assays with their measurement limitations. Do not equate transcript fractions
    with enzyme-specific activity or infer that a tested substrate or fungal intervention
    isolated bacterial access to wood.
  target_ids:
  - ENVO:00000111
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - E2
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
actions:
- action_id: R1
  description: Finish source-by-source graph assessment, curate the evidence-scoped
    overlay and exact source-parent exclusion, append native history and regenerate
    through the native writer.
  finding_ids:
  - F1
  - F2
  - F3
  - F4
  target_ids:
  - ENVO:00000111
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native harmonization and generated-record writer
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Preserve stable identifiers where their scientific meaning remains valid, and
    document any explicitly retired composite claims.
  - Use measured cellulose-carbon endpoints and distinguish direct degradation, assimilation,
    expression and association.
  - Remove only the exact GOLD soil-context parent; retain woodland and all source
    count/unit/status fields.
  - Resolve stale quote exceptions using the pinned native ledger tool, without new
    waivers.
  - Append native history, inspect the forced canary, and pass strict evidence, structural,
    reproduction, ontology, site/map and full QC checks.
limitations:
- Partial self-review; maintained science inputs are unchanged.
- The full broader forest graph is not scientifically approved; canopy, exudate and
  root-carbon citations remain to be inspected in full.
- Laboratory replicates use pooled field material, and the tracer study does not describe
  an unamended incubation control.
- No isolated lignin, recalcitrance, nitrogen/phosphorus mobilization or protein-specific
  effect is inferred.
- Private source originals are retained; library publication is receipt-specific and
  not claimed here.
- Final QC and retained-review-base publication remain unfinished.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2395
- https://github.com/CultureBotAI/HabitatMech/issues/2284
```
