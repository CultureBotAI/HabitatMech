# Surface-mine soil: laboratory biochar graph and citation audit

- Review: 20261211T000625Z-surface-mine-soil-biochar-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T23:56:21Z
- Finished UTC: 2026-12-11T00:06:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

An inspected opencast mine-soil incubation supports three private candidate edges for experimental context, biomass-carbon estimates and endpoint bacterial richness. The two selected notes cite unrelated clinical and deep-sea papers. Replace those notes narrowly while preserving laboratory and single-composite limits. The reclaimed-soil neighbor, broader mechanisms and full publication QC remain incomplete.

## Scope And Provenance

Whole surface-mine soil record, exact source routes, narrower reclaimed context and every candidate node and edge.

Selection: Next soil-priority record lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4f306aa0f46615167921b657e618e433cca3adbe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6dcf5c1705 | data/habitats/terrestrial/surface_mine.yaml | generated | surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.6dcf5c1705 | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.6dcf5c1705 | One private overlay, one graph, four nodes and three edges validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.6dcf5c1705 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Soil material versus mine feature and reconstructed field

identity: supported. Targets: habitatmech:GOLD.6dcf5c1705.

Retain the source mint, soil parent, definition, two synonyms, source-label exclusion, one ORGANISM assertion and lifecycle. The primary site is soil on an opencast mine tailing slope. It does not establish the narrower reconstructed field. Mine tailing, technosol and open-pit mine in the ontology slice have different defining conditions and are not adopted as exact identity.

### Two unrelated citation identifiers

evidence: concern. Targets: habitatmech:GOLD.6dcf5c1705.

Replace both identifiers in the two selected notes with the inspected matching Qilian experiment. Leave the two reclaimed-soil occurrences pending under the same issue until matching evidence is available.

### Biochar-only laboratory endpoints

graph: supported. Targets: habitatmech:GOLD.6dcf5c1705.

The selected C-N0 versus CK contrast has one context edge and two response edges. Table 2 supports the aggregate biomass-carbon estimate; Table 4 supports endpoint estimated bacterial richness. Neither endpoint identifies a molecular mediator or a field restoration process.

### General mechanisms and field transfer

completeness: unknown. Targets: habitatmech:GOLD.6dcf5c1705.

Pore habitats, toxicity adsorption, nitrogen cycling and pH mediation were discussed or correlated, not isolated in the selected experiment. Field replication, universal amendment optimum, metal remediation and molecular proteins remain unsupported.

## Findings

### F1: Surface-mine soil notes cite clinical and deep-sea studies

major / open / confirmed; issue key: gold-6dcf5c1705-clinical-deepsea-citation.

The two selected notes pair a clinical PMID with an unrelated deep-sea DOI. Neither supports the defined mine-soil sampling context.

## Recommended Actions And Acceptance Checks

### A1

Apply the three-edge incubation graph and replace the two selected citation-note cells with matching primary evidence.

- Preserve all unrelated table cells, record fields and the reclaimed neighbor.
- Append native history; inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, corpus reproduction, ontology, evidence, graph/history and site checks.
- Save an applied scientific follow-up without claiming field transfer, full coverage or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_mine.yaml; Whole target and narrower reclaimed context; raw GOLD 997/998, decision 676/249, term 244/233, source exclusions 111/106 and exact native parent routes | supports | Surface-mine soil preserves a soil parent, two exact synonyms, one ORGANISM assertion across nodes 7739/7740 and UNGROUNDED/REVIEWED lifecycle. The narrower reclaimed record has one ORGANISM assertion and a separate 12-BioSample context inventory. Its broad biome, local land and medium soil triad terms do not replace identity or counted assertions. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/28484441/; Exact public Valency metadata, whole response | supports | The cited PMID identifies a clinical Pneumocystis outbreak study with DOI 10.3389/fmicb.2017.00700. It does not match the separately stored DOI or a mine-soil study. |
| E3 | https://doi.org/10.3389/fmicb.2017.00715; Primary study-sites and samples section including Table 1; not full main text | supports | The separately stored DOI identifies Congo deep-sea methanotroph research in marine sediments sampled thousands of metres below sea level. The inspected context does not establish surface-mine soil or reclaimed soil. |
| E4 | https://doi.org/10.1002/ece3.7715; Complete main text and parsed main-text tables/captions through preserved primary PMC extraction; original PDF unavailable | supports | A 90-day dark aerobic incubation used one pooled composite from an opencast coal-mine tailing slope, three beakers per arm and thirteen treatment arms. Biochar alone versus unamended soil increased the repeated-time aggregate fumigation-extraction biomass-carbon estimate and the endpoint bacterial Chao1 estimate. Tables 2 and 4 provide the selected contrasts. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2444; Whole body and exact OPEN-state readback | supports | Issue 2444 records four incorrect citation notes. This application concerns the two broader surface-mine notes; the two narrower reclaimed-soil notes require separately matching evidence. |

## Limits And Additional Notes

- Separate same-agent adversarial assessment, not independent peer review. The private candidate does not yet increase maintained coverage.
- Twenty-five samples from five plots were pooled into one composite before incubation. Three beakers per arm provide laboratory replication, not independent field-site replication. Random treatment allocation was not stated.
- Biomass carbon is an operational fumigation-extraction estimate. Table 2 aggregates repeated incubation times; no day-90 effect size, organism count or growth rate is inferred.
- Chao1 estimates richness from 97% OTUs in endpoint 16S amplicon data. It does not establish abundance, gene expression, ecosystem function or restored field diversity.
- The paper describes 90 days in Methods and roughly twelve weeks elsewhere. The graph uses the explicit 90-day protocol. The reported biochar dose is 30 g carbon per kg soil; no inferred reagent concentration, reconstructed dosage or universal optimum is assigned.
- The commercial microbial agent contains living organisms plus an organic carrier and nutrients. Its components are not isolated, and no microbial-inoculation mechanism is selected. RDA correlations do not establish pH or nutrient mediation.
- Complete main text and parsed main-text tables/captions were inspected through primary PMC extraction. Original PDF requests returned invalid HTML or failed; no visual inspection of original tables, supplementary tables or raw-data reanalysis is claimed.
- Only the old clinical publication metadata and the deep-sea publication study-sites/sample Methods were inspected. Neither old paper received a complete scientific review.
- Ducey et al. 2021 DOI 10.3390/microorganisms9122545 was inspected only through Methods 2.1–2.3. Its mining-impacted exposed subsoil did not establish the selected open-pit or reconstructed-field scope and was not selected.
- The primary CC BY extraction and exact public Valency metadata are verified durable library imports with Drive publication pending, exit 2; neither is reported shared. The exact Qilian Valency lookup timed out, while primary PMC and public PubMed metadata establish its identifiers.
- Ignored-inclusive exact target-ID/label/slug and DOI searches in maintained overlays and native reviews found no direct matching overlay or review there. These bounded pre-application results do not establish repository-wide absence.
- The two citation notes on reclaimed surface-mine soil remain pending under issue2444. The selected experiment does not establish grading, topsoil replacement and revegetation, so it must not be propagated mechanically.
- Earlier tag-publication and two unrelated copyrighted-source-upload rejections remain in force without retry.
- All inspected authoritative input hashes agree with commit 4f306aa0f46615167921b657e618e433cca3adbe.
- The separately preserved CC BY deep-sea primary-source extraction is also a verified durable library import with Drive publication pending, exit 2. Only its study-site/sample Methods were scientifically assessed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T000625Z-surface-mine-soil-biochar-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Surface-mine soil: laboratory biochar graph and citation audit'
started_at: '2026-12-10T23:56:21Z'
finished_at: '2026-12-11T00:06:25Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent adversarial scientific assessment; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: An inspected opencast mine-soil incubation supports three private candidate
  edges for experimental context, biomass-carbon estimates and endpoint bacterial
  richness. The two selected notes cite unrelated clinical and deep-sea papers. Replace
  those notes narrowly while preserving laboratory and single-composite limits. The
  reclaimed-soil neighbor, broader mechanisms and full publication QC remain incomplete.
source:
  git_revision: 4f306aa0f46615167921b657e618e433cca3adbe
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 0b86aae9e9bb227f909b557a2d05a73ea0657c0128262e6ef3cb1d1742207ee3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: 1240b16acb762e26436cf564ce2cc28e5ad5095f475974c2b13167335ccdc241
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/reclaimed.yaml
    sha256: f0fd83e452df3ac70265090dd6e0b6bf9fe407e948e7c4cbd404692ee5661cfa
    role: context
  - path: data/habitats/terrestrial/surface_mine.yaml
    sha256: 5687fcbf0ca3c84617919a59bd2112d0b84e7696eaf3fff40ab2a8b19949c060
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.6dcf5c1705
  path: data/habitats/terrestrial/surface_mine.yaml
  label: surface mine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/terrestrial/reclaimed.yaml
    role: Inspected source, curation, context or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole surface-mine soil record, exact source routes, narrower reclaimed
    context and every candidate node and edge.
  selection: Next soil-priority record lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6dcf5c1705
  exclusions:
  - target: Reclaimed surface-mine soil habitatmech:GOLD.18caa9152c
    reason: Whole record and citation notes inspected as context; its grading, topsoil
      replacement and revegetation conditions are not established by the selected
      incubation. Separate matching evidence and a record-level review remain pending.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/surface_mine.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/mine-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: One private overlay, one graph, four nodes and three edges validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_mine.yaml
  locator: Whole target and narrower reclaimed context; raw GOLD 997/998, decision
    676/249, term 244/233, source exclusions 111/106 and exact native parent routes
  summary: Surface-mine soil preserves a soil parent, two exact synonyms, one ORGANISM
    assertion across nodes 7739/7740 and UNGROUNDED/REVIEWED lifecycle. The narrower
    reclaimed record has one ORGANISM assertion and a separate 12-BioSample context
    inventory. Its broad biome, local land and medium soil triad terms do not replace
    identity or counted assertions.
  accessed_at: '2026-12-11T00:06:25Z'
  support: supports
  snapshot_sha256: bd6c1154a063ba295ff02eb36953b02cd8478a37a6c8d532e4de48eb7e47f859
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28484441/
  locator: Exact public Valency metadata, whole response
  summary: The cited PMID identifies a clinical Pneumocystis outbreak study with DOI
    10.3389/fmicb.2017.00700. It does not match the separately stored DOI or a mine-soil
    study.
  accessed_at: '2026-12-11T00:06:25Z'
  support: supports
  snapshot_sha256: fa8eea2ce027f60c42eddf1669dc50de67328ad7145f0c3398ae856608ed7209
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.00715
  locator: Primary study-sites and samples section including Table 1; not full main
    text
  summary: The separately stored DOI identifies Congo deep-sea methanotroph research
    in marine sediments sampled thousands of metres below sea level. The inspected
    context does not establish surface-mine soil or reclaimed soil.
  accessed_at: '2026-12-11T00:06:25Z'
  support: supports
  snapshot_sha256: 84df22379a54edafd29079de8a366804355b878334216ef76cc2533725e5e169
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/ece3.7715
  locator: Complete main text and parsed main-text tables/captions through preserved
    primary PMC extraction; original PDF unavailable
  summary: A 90-day dark aerobic incubation used one pooled composite from an opencast
    coal-mine tailing slope, three beakers per arm and thirteen treatment arms. Biochar
    alone versus unamended soil increased the repeated-time aggregate fumigation-extraction
    biomass-carbon estimate and the endpoint bacterial Chao1 estimate. Tables 2 and
    4 provide the selected contrasts.
  accessed_at: '2026-12-11T00:06:25Z'
  support: supports
  snapshot_sha256: 40b1f2237f683385184f4467df9a14e9e3922bdc00d6a8cd3c55439db2c4e894
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2444
  locator: Whole body and exact OPEN-state readback
  summary: Issue 2444 records four incorrect citation notes. This application concerns
    the two broader surface-mine notes; the two narrower reclaimed-soil notes require
    separately matching evidence.
  accessed_at: '2026-12-11T00:06:25Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material versus mine feature and reconstructed field
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E4
  summary: Retain the source mint, soil parent, definition, two synonyms, source-label
    exclusion, one ORGANISM assertion and lifecycle. The primary site is soil on an
    opencast mine tailing slope. It does not establish the narrower reconstructed
    field. Mine tailing, technosol and open-pit mine in the ontology slice have different
    defining conditions and are not adopted as exact identity.
- assessment_id: A2
  area: evidence
  topic: Two unrelated citation identifiers
  outcome: concern
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Replace both identifiers in the two selected notes with the inspected matching
    Qilian experiment. Leave the two reclaimed-soil occurrences pending under the
    same issue until matching evidence is available.
- assessment_id: A3
  area: graph
  topic: Biochar-only laboratory endpoints
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E4
  summary: The selected C-N0 versus CK contrast has one context edge and two response
    edges. Table 2 supports the aggregate biomass-carbon estimate; Table 4 supports
    endpoint estimated bacterial richness. Neither endpoint identifies a molecular
    mediator or a field restoration process.
- assessment_id: A4
  area: completeness
  topic: General mechanisms and field transfer
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E4
  summary: Pore habitats, toxicity adsorption, nitrogen cycling and pH mediation were
    discussed or correlated, not isolated in the selected experiment. Field replication,
    universal amendment optimum, metal remediation and molecular proteins remain unsupported.
findings:
- finding_id: F1
  issue_key: gold-6dcf5c1705-clinical-deepsea-citation
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Surface-mine soil notes cite clinical and deep-sea studies
  description: The two selected notes pair a clinical PMID with an unrelated deep-sea
    DOI. Neither supports the defined mine-soil sampling context.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact surface-mine notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact surface-mine definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2444
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: The PMID metadata and DOI primary study-site methods were
    verified separately.
actions:
- action_id: A1
  description: Apply the three-edge incubation graph and replace the two selected
    citation-note cells with matching primary evidence.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact surface-mine notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact surface-mine definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all unrelated table cells, record fields and the reclaimed neighbor.
  - Append native history; inspect a successful forced canary before bulk regeneration.
  - Run affected tests, strict validation, corpus reproduction, ontology, evidence,
    graph/history and site checks.
  - Save an applied scientific follow-up without claiming field transfer, full coverage
    or publication.
limitations:
- Separate same-agent adversarial assessment, not independent peer review. The private
  candidate does not yet increase maintained coverage.
- Twenty-five samples from five plots were pooled into one composite before incubation.
  Three beakers per arm provide laboratory replication, not independent field-site
  replication. Random treatment allocation was not stated.
- Biomass carbon is an operational fumigation-extraction estimate. Table 2 aggregates
  repeated incubation times; no day-90 effect size, organism count or growth rate
  is inferred.
- Chao1 estimates richness from 97% OTUs in endpoint 16S amplicon data. It does not
  establish abundance, gene expression, ecosystem function or restored field diversity.
- The paper describes 90 days in Methods and roughly twelve weeks elsewhere. The graph
  uses the explicit 90-day protocol. The reported biochar dose is 30 g carbon per
  kg soil; no inferred reagent concentration, reconstructed dosage or universal optimum
  is assigned.
- The commercial microbial agent contains living organisms plus an organic carrier
  and nutrients. Its components are not isolated, and no microbial-inoculation mechanism
  is selected. RDA correlations do not establish pH or nutrient mediation.
- Complete main text and parsed main-text tables/captions were inspected through primary
  PMC extraction. Original PDF requests returned invalid HTML or failed; no visual
  inspection of original tables, supplementary tables or raw-data reanalysis is claimed.
- Only the old clinical publication metadata and the deep-sea publication study-sites/sample
  Methods were inspected. Neither old paper received a complete scientific review.
- Ducey et al. 2021 DOI 10.3390/microorganisms9122545 was inspected only through Methods
  2.1–2.3. Its mining-impacted exposed subsoil did not establish the selected open-pit
  or reconstructed-field scope and was not selected.
- The primary CC BY extraction and exact public Valency metadata are verified durable
  library imports with Drive publication pending, exit 2; neither is reported shared.
  The exact Qilian Valency lookup timed out, while primary PMC and public PubMed metadata
  establish its identifiers.
- Ignored-inclusive exact target-ID/label/slug and DOI searches in maintained overlays
  and native reviews found no direct matching overlay or review there. These bounded
  pre-application results do not establish repository-wide absence.
- The two citation notes on reclaimed surface-mine soil remain pending under issue2444.
  The selected experiment does not establish grading, topsoil replacement and revegetation,
  so it must not be propagated mechanically.
- Earlier tag-publication and two unrelated copyrighted-source-upload rejections remain
  in force without retry.
- All inspected authoritative input hashes agree with commit 4f306aa0f46615167921b657e618e433cca3adbe.
- The separately preserved CC BY deep-sea primary-source extraction is also a verified
  durable library import with Drive publication pending, exit 2. Only its study-site/sample
  Methods were scientifically assessed.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2444
```
