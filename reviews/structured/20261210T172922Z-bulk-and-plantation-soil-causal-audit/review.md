# Bulk and tree-plantation soil: graph opportunities and citation audit

- Review: 20261210T172922Z-bulk-and-plantation-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T17:21:34Z
- Finished UTC: 2026-12-10T17:29:22Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two precise experimental graphs are supported as scoped examples for bulk and plantation soil. Both existing tree-plantation PMID/DOI pairings are incorrect and require maintained-note repair. Full publication QC and independent ecological validation of source-projected taxa remain incomplete.

## Scope And Provenance

Both complete generated records, exact maintained source and curation inputs, publication identity cross-checks and two private mechanism candidates.

Selection: Two unassessed soil-priority records selected from the frozen coverage ledger by source abundance and a verified habitat-compatible experimental source.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base f797ef1669302112ffa837db13440ec1a11d911e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |
| habitatmech:GOLD.ef5c9d42f2 | data/habitats/terrestrial/tree_plantation.yaml | generated | tree plantation soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current bulk_soil strict validation | passed | True | ENVO:00005802 | Complete existing target passes the native closed-schema check. This does not validate publication pairing or scientific support. |
| Current tree_plantation strict validation | passed | True | habitatmech:GOLD.ef5c9d42f2 | Complete existing target passes the native closed-schema check. This does not validate publication pairing or scientific support. |
| Private overlay schema and owner integrity | passed | False | ENVO:00005802, habitatmech:GOLD.ef5c9d42f2 | Both private two-edge candidates pass native overlay/owner validation against the current corpus; no authoritative graph has yet been applied. |
| Full publication QC | unavailable | True | ENVO:00005802, habitatmech:GOLD.ef5c9d42f2 | The existing retained-base publication prerequisite remains blocked after automatic rejection. No full-QC result or whole-record scientific completion is declared. |

## Scientific And Domain Assessments

### Soil material and source-unit scope

identity: supported. Targets: ENVO:00005802, habitatmech:GOLD.ef5c9d42f2.

Both records denote soil material. Plantation management is contextual identity, not a whole-plantation ecosystem superclass; the source triad does not replace identity. Counts retain TAXON and ORGANISM units and are not combined.

### Publication identifier pairing

evidence: concern. Targets: habitatmech:GOLD.ef5c9d42f2.

Both DOI strings are mismatched to their accompanying PMIDs in the maintained definition and decision notes.

### Narrow intervention-response enrichment

graph: supported. Targets: ENVO:00005802, habitatmech:GOLD.ef5c9d42f2.

The proposed broad bulk-soil graph retains a boreal root-exclusion experiment; the plantation graph retains a separated bulk-soil endpoint. Their scopes do not generalize a treatment response to every member of either habitat class.

### Remaining source and publication limits

completeness: unknown. Targets: ENVO:00005802, habitatmech:GOLD.ef5c9d42f2.

Private graph candidates remain unapplied, source-projected taxa are not independently certified and full publication QC is unavailable.

## Findings

### F1: Tree plantation definition notes pair both PMIDs with incorrect DOIs

major / open / confirmed; issue key: habitatmech.tree-plantation-mismatched-publication-pairs.

Both exact maintained notes rows pair PMID 24056463 with DOI 10.1128/AEM.02475-13 and PMID 38980023 with DOI 10.3389/fmicb.2024.1398127. Verified identifiers are 10.1128/AEM.02541-13 and 10.1128/spectrum.04075-23, respectively. Correct those pairings in the two maintained note fields, retain the habitat definition and source identity, and append native history. The material evidence-provenance mismatch is major; no assertion is made that the two incorrect DOI strings do not exist.

## Recommended Actions And Acceptance Checks

### R1

Correct both PMID/DOI pairings in the two exact maintained tree-plantation note fields and append native history.

- PMID 24056463 pairs with DOI 10.1128/AEM.02541-13; PMID 38980023 pairs with DOI 10.1128/spectrum.04075-23.
- Only those two notes fields change; definition, identifier, source counts and statuses remain intact.
- Forced canary and full regeneration reproduce the corrected notes; prior committed history stays immutable.

### R2

Apply both scoped mechanism candidates through maintained overlays and native regeneration.

- Retain exact sampled compartments, full interventions and operational endpoints.
- Append native history, inspect both forced canaries, verify corpus reproduction, evidence checks and generated site.
- Do not promote status or treat shared experimental sources as independent replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Complete bulk_soil.yaml and tree_plantation.yaml; exact maintained source/definition rows | supports | Bulk soil is the exact ENVO root-excluded material class with a 2036-TAXON PREGO attestation and 25 ranked source-projected taxa. Tree plantation soil is a minted soil material with 159 GOLD ORGANISM assertions, a soil parent, a native definition and REVIEWED mapping. Neither has a maintained graph. Recursive overlay traversal and rg -uu searched hidden and ignored inputs; the whole current records and exact source rows were read. The taxa are associations, not experiment participants. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; EXT_ID:24056463 AND SRC:MED; original core JSON; corroborating Valency PMC3837752 metadata | supports | PMID 24056463 is Lee-Cruz et al. 2013, Impact of logging and forest conversion to oil palm plantations on soil bacterial communities in Borneo, DOI 10.1128/AEM.02541-13. The maintained notes pair this PMID with 10.1128/AEM.02475-13 instead. The abstract establishes a plantation-soil microbial survey context, not an intervention mechanism. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/38980023/; PubMed metadata and abstract; corroborating Europe PMC core JSON and Valency PMC11302042 | supports | PMID 38980023 is Hu et al. 2024, Effects of forest age and season on soil microbial communities in Chinese fir plantations, DOI 10.1128/spectrum.04075-23. The maintained notes pair it with 10.3389/fmicb.2024.1398127 instead. Its abstract supports plantation-soil microbial context but not causal attribution to stand age or a microbial mediator. |
| E4 | https://doi.org/10.1038/s41467-019-11993-1; Adamczyk 2019 original JATS Methods/Results, Figure 2b and Reporting Summary; existing boreal graph assessment | supports | Root-free prepared soil retained in both 50 and 1 micrometre bags provides an experimentally root-excluded bulk-soil example. Greater third-harvest N loss in the wider-mesh treatment supports the exact intervention-response graph. Physical mesh effects, single-site evidence and unresolved loss route remain explicit. Representation at the broad class and boreal-qualified record reuses one experiment. |
| E5 | https://doi.org/10.5424/fs/2025341-20913; Fei and Guan 2025 original Methods pages 3-5, Results page 9 and original Figure 7a page 10 | supports | The warm-temperate Platycladus plantation gap experiment supports the selected August bulk-soil microbial-biomass-C decrease after the combined large-gap felling/debris-removal intervention. Northward stations lie at the boundary and beyond the opening. Five pooled cores are subsamples; three gaps per treatment are not replicated plantation sites. The graph preserves the explicitly separated bulk fraction and does not assign an enzyme, nutrient or taxon mediator. |

## Limits And Additional Notes

- The assessment covers the two exact targets at the captured f797ef1669302112ffa837db13440ec1a11d911e revision; inspected bytes match that historical tree.
- Publication metadata and abstracts were inspected for the two existing definition PMIDs; their full texts were not read for experimental claims.
- Europe PMC returned zero hits for the first incorrect DOI; lookup of the second incorrect DOI timed out. Neither result establishes that the DOI does not exist. Correct pairings are established by positive PMID metadata and Valency cross-checks.
- Three selected Europe PMC responses are locally registered with Drive publication pending. Earlier sandboxed import attempts failed before verified registration; later authorized imports returned exit 2.
- Existing whole-record status and PREGO source associations are retained; missing graph coverage is not a reason to invent a causal chain.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T172922Z-bulk-and-plantation-soil-causal-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Bulk and tree-plantation soil: graph opportunities and citation audit'
started_at: '2026-12-10T17:21:34Z'
finished_at: '2026-12-10T17:29:22Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same curation agent; separate source and input assessment without
    independent peer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Two precise experimental graphs are supported as scoped examples for bulk
  and plantation soil. Both existing tree-plantation PMID/DOI pairings are incorrect
  and require maintained-note repair. Full publication QC and independent ecological
  validation of source-projected taxa remain incomplete.
source:
  git_revision: f797ef1669302112ffa837db13440ec1a11d911e
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: a3a65ca7721c43bc067f62d8fa4109a7e95ba23f158510c2075e55ba6b10d52b
    role: context
  - path: curation/term_requests.tsv
    sha256: c20267efc9bc53e816ca13df81c2392f298f78f06c51a92a02a8115e7f023b4a
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: e39610209274334e2ea0995fb18d079ca12774427264850b7b24a203a5e673b6
    role: target
  - path: data/habitats/terrestrial/tree_plantation.yaml
    sha256: cfde7e8db417bf9007f46cb928cbfa647b6d130b672d75a53c2f0b5431a6191d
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00005802
  path: data/habitats/terrestrial/bulk_soil.yaml
  label: bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Prospective mechanism overlay; not yet maintained
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated projection owner
- target_id: habitatmech:GOLD.ef5c9d42f2
  path: data/habitats/terrestrial/tree_plantation.yaml
  label: tree plantation soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Authoritative source, definition or mapping input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Prospective mechanism overlay; not yet maintained
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated projection owner
scope:
  description: Both complete generated records, exact maintained source and curation
    inputs, publication identity cross-checks and two private mechanism candidates.
  selection: Two unassessed soil-priority records selected from the frozen coverage
    ledger by source abundance and a verified habitat-compatible experimental source.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  exclusions:
  - target: Independent verification of all 25 PREGO taxon occurrences and exhaustive
      mechanism literature
    reason: The record projection was source-checked; ecological residency and all
      possible mechanisms were not independently reviewed.
checks:
- check_id: C1
  name: Current bulk_soil strict validation
  command: just validate-strict data/habitats/terrestrial/bulk_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: Complete existing target passes the native closed-schema check. This does
    not validate publication pairing or scientific support.
- check_id: C2
  name: Current tree_plantation strict validation
  command: just validate-strict data/habitats/terrestrial/tree_plantation.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: Complete existing target passes the native closed-schema check. This does
    not validate publication pairing or scientific support.
- check_id: C3
  name: Private overlay schema and owner integrity
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/bulk-plantation-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  summary: Both private two-edge candidates pass native overlay/owner validation against
    the current corpus; no authoritative graph has yet been applied.
- check_id: C4
  name: Full publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  summary: The existing retained-base publication prerequisite remains blocked after
    automatic rejection. No full-QC result or whole-record scientific completion is
    declared.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Complete bulk_soil.yaml and tree_plantation.yaml; exact maintained source/definition
    rows
  summary: Bulk soil is the exact ENVO root-excluded material class with a 2036-TAXON
    PREGO attestation and 25 ranked source-projected taxa. Tree plantation soil is
    a minted soil material with 159 GOLD ORGANISM assertions, a soil parent, a native
    definition and REVIEWED mapping. Neither has a maintained graph. Recursive overlay
    traversal and rg -uu searched hidden and ignored inputs; the whole current records
    and exact source rows were read. The taxa are associations, not experiment participants.
  accessed_at: '2026-12-10T17:29:22Z'
  support: supports
  snapshot_sha256: 9b128217dae1c5e2903c12fe8b85cae817242023814177c26c2c09ec15cca8f4
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: EXT_ID:24056463 AND SRC:MED; original core JSON; corroborating Valency
    PMC3837752 metadata
  summary: PMID 24056463 is Lee-Cruz et al. 2013, Impact of logging and forest conversion
    to oil palm plantations on soil bacterial communities in Borneo, DOI 10.1128/AEM.02541-13.
    The maintained notes pair this PMID with 10.1128/AEM.02475-13 instead. The abstract
    establishes a plantation-soil microbial survey context, not an intervention mechanism.
  accessed_at: '2026-12-10T17:29:22Z'
  support: supports
  snapshot_sha256: c685dcd33921693a4a81cc80b216ad07ac4752f9752ec1652fa4f4c9e3d92586
- evidence_id: E3
  kind: authority
  reference: https://pubmed.ncbi.nlm.nih.gov/38980023/
  locator: PubMed metadata and abstract; corroborating Europe PMC core JSON and Valency
    PMC11302042
  summary: PMID 38980023 is Hu et al. 2024, Effects of forest age and season on soil
    microbial communities in Chinese fir plantations, DOI 10.1128/spectrum.04075-23.
    The maintained notes pair it with 10.3389/fmicb.2024.1398127 instead. Its abstract
    supports plantation-soil microbial context but not causal attribution to stand
    age or a microbial mediator.
  accessed_at: '2026-12-10T17:29:22Z'
  support: supports
  snapshot_sha256: fb853f6d035b542a00fb755971e964e19f8de2e9edab81abcdb11775352b71bb
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-11993-1
  locator: Adamczyk 2019 original JATS Methods/Results, Figure 2b and Reporting Summary;
    existing boreal graph assessment
  summary: Root-free prepared soil retained in both 50 and 1 micrometre bags provides
    an experimentally root-excluded bulk-soil example. Greater third-harvest N loss
    in the wider-mesh treatment supports the exact intervention-response graph. Physical
    mesh effects, single-site evidence and unresolved loss route remain explicit.
    Representation at the broad class and boreal-qualified record reuses one experiment.
  accessed_at: '2026-12-10T17:29:22Z'
  support: supports
  snapshot_sha256: 1806f6c72d9e7a13f5e9a818b8ce6de1c4146ea5d2831d8166720d8fe3a2f954
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5424/fs/2025341-20913
  locator: Fei and Guan 2025 original Methods pages 3-5, Results page 9 and original
    Figure 7a page 10
  summary: The warm-temperate Platycladus plantation gap experiment supports the selected
    August bulk-soil microbial-biomass-C decrease after the combined large-gap felling/debris-removal
    intervention. Northward stations lie at the boundary and beyond the opening. Five
    pooled cores are subsamples; three gaps per treatment are not replicated plantation
    sites. The graph preserves the explicitly separated bulk fraction and does not
    assign an enzyme, nutrient or taxon mediator.
  accessed_at: '2026-12-10T17:29:22Z'
  support: supports
  snapshot_sha256: ff4c831ca69129752ba32e8628ceb10f5894ebcb0408544db1529d008afbcc74
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material and source-unit scope
  outcome: supported
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  summary: Both records denote soil material. Plantation management is contextual
    identity, not a whole-plantation ecosystem superclass; the source triad does not
    replace identity. Counts retain TAXON and ORGANISM units and are not combined.
- assessment_id: A2
  area: evidence
  topic: Publication identifier pairing
  outcome: concern
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Both DOI strings are mismatched to their accompanying PMIDs in the maintained
    definition and decision notes.
- assessment_id: A3
  area: graph
  topic: Narrow intervention-response enrichment
  outcome: supported
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E4
  - E5
  summary: The proposed broad bulk-soil graph retains a boreal root-exclusion experiment;
    the plantation graph retains a separated bulk-soil endpoint. Their scopes do not
    generalize a treatment response to every member of either habitat class.
- assessment_id: A4
  area: completeness
  topic: Remaining source and publication limits
  outcome: unknown
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  summary: Private graph candidates remain unapplied, source-projected taxa are not
    independently certified and full publication QC is unavailable.
findings:
- finding_id: F1
  issue_key: habitatmech.tree-plantation-mismatched-publication-pairs
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Tree plantation definition notes pair both PMIDs with incorrect DOIs
  description: Both exact maintained notes rows pair PMID 24056463 with DOI 10.1128/AEM.02475-13
    and PMID 38980023 with DOI 10.3389/fmicb.2024.1398127. Verified identifiers are
    10.1128/AEM.02541-13 and 10.1128/spectrum.04075-23, respectively. Correct those
    pairings in the two maintained note fields, retain the habitat definition and
    source identity, and append native history. The material evidence-provenance mismatch
    is major; no assertion is made that the two incorrect DOI strings do not exist.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact tree plantation source-concept citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact tree plantation source-concept citation notes
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2401
actions:
- action_id: R1
  finding_ids:
  - F1
  description: Correct both PMID/DOI pairings in the two exact maintained tree-plantation
    note fields and append native history.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact tree plantation source-concept citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact tree plantation source-concept citation notes
  acceptance_checks:
  - PMID 24056463 pairs with DOI 10.1128/AEM.02541-13; PMID 38980023 pairs with DOI
    10.1128/spectrum.04075-23.
  - Only those two notes fields change; definition, identifier, source counts and
    statuses remain intact.
  - Forced canary and full regeneration reproduce the corrected notes; prior committed
    history stays immutable.
- action_id: R2
  finding_ids: []
  description: Apply both scoped mechanism candidates through maintained overlays
    and native regeneration.
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Prospective mechanism overlay; not yet maintained
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Prospective mechanism overlay; not yet maintained
  acceptance_checks:
  - Retain exact sampled compartments, full interventions and operational endpoints.
  - Append native history, inspect both forced canaries, verify corpus reproduction,
    evidence checks and generated site.
  - Do not promote status or treat shared experimental sources as independent replication.
limitations:
- The assessment covers the two exact targets at the captured f797ef1669302112ffa837db13440ec1a11d911e
  revision; inspected bytes match that historical tree.
- Publication metadata and abstracts were inspected for the two existing definition
  PMIDs; their full texts were not read for experimental claims.
- Europe PMC returned zero hits for the first incorrect DOI; lookup of the second
  incorrect DOI timed out. Neither result establishes that the DOI does not exist.
  Correct pairings are established by positive PMID metadata and Valency cross-checks.
- Three selected Europe PMC responses are locally registered with Drive publication
  pending. Earlier sandboxed import attempts failed before verified registration;
  later authorized imports returned exit 2.
- Existing whole-record status and PREGO source associations are retained; missing
  graph coverage is not a reason to invent a causal chain.
```
