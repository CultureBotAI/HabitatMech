# Pasture mineral soil: carbon-amendment gas responses and citation audit

- Review: 20261211T010835Z-pasture-mineral-soil-carbon-assay-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T01:08:35Z
- Finished UTC: 2026-12-11T01:08:35Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

One private graph contains four scoped edges for two carbon-amendment contrasts in nitrate-supplemented pasture subsoil cores. The two existing citation-note references remain unverified after exact registry checks. The measured gas sum, consecutive treatment batches and one-site scope remain explicit; enzymatic pathways, field mitigation and publication QC remain unresolved.

## Scope And Provenance

Whole pasture mineral soil record, native source routes and all four candidate nodes/four edges.

Selection: Next soil-priority target lacking a maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5a4bb4224c2892014b08287b0f6f51870bf84546.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.debc272058 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml | generated | pasture mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.debc272058 | Whole target: zero structural errors. |
| Private candidate integrity | passed | True | habitatmech:GOLD.debc272058 | One private overlay with one graph, four nodes and four edges validates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.debc272058 | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| Original publication figure inspection | unavailable | False | habitatmech:GOLD.debc272058 | The main text, captions and extracted table text were read. No original PDF or figure image was obtained; selected numerical comparisons are explicitly stated in Results 3.2, not inferred from plotted bars. |

## Scientific And Domain Assessments

### Pasture mineral material and ecosystem context

identity: supported. Targets: habitatmech:GOLD.debc272058.

Retain the source mint, native definition, soil parent, absent exact synonym, source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The ITEM decision covers the sole contributing source concept. REPLACE prevents treating the pasture ecosystem as a strictly broader material. The selected B/C cores are examples below the pasture surface, not exact ontology identities or evidence for characteristic taxa.

### Unverified citation pair in two notes

evidence: concern. Targets: habitatmech:GOLD.debc272058.

The two notes use a DOI that returns Crossref 404 and a PMID absent from the exact Europe PMC and Valency lookups. Replace these unverified references with the independently matched Jahangir pasture-soil study; preserve every other table cell.

### Two carbon-amendment contrasts and measured gas sum

graph: supported. Targets: habitatmech:GOLD.debc272058.

Two context edges and two increases edges distinguish glucose from the mixed topsoil extract while retaining common nitrate supplementation. Results 3.2 explicitly reports higher cumulative N2O-plus-N2 values and experiment-wide multiple comparisons. The graph does not convert those p-values into separate within-horizon tests or interpret repeated gas samples as independent cores.

### Batch effects, gas origins and mechanism limits

completeness: unknown. Targets: habitatmech:GOLD.debc272058.

The treatment sets ran consecutively, so amendment and batch remain coupled. The gases were not isotope-traced to added nitrate. Depth also differs in moisture and native properties. N2-alone and gas-ratio treatment effects were not significant; gene correlations, biochemical explanations and proposed nitrate-leaching mitigation are not encoded as supported pathways.

## Findings

### F1: Pasture mineral soil notes retain an unverified citation pair

major / open / confirmed; issue key: gold-debc272058-unverified-citation-pair.

Two maintained notes cite the same DOI/PMID pair. Exact Crossref, Europe PMC and Valency responses fail to verify it. The references therefore do not currently provide inspectable support for the habitat definition; this finding does not claim that a related paper cannot exist.

## Recommended Actions And Acceptance Checks

### A1

Apply the four-edge pasture-mineral overlay and replace the two selected citation notes with the verified pasture-soil incubation study.

- Preserve unrelated cells and generated fields except mechanisms and derived curation history.
- Append native history and inspect a successful forced canary before bulk regeneration.
- Run affected tests, strict validation, reproduction, ontology, evidence, graph/history and site checks.
- Save an applied follow-up linked to this finding; do not claim whole-corpus completion or publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml; Whole target; decision 1250, term 401, source-label exclusion 186, PATHS 2939, raw GOLD 1675 and native parent routes | supports | One GOLD source path denotes pasture mineral soil. The native REPLACE definition keeps the strictly broader soil parent and suppresses the pasture-ecosystem context parent. One ecosystem node has zero vocabulary organism assertions; counts remain omitted. Exact BioSample, triad and study context rows were not found in the named inputs. No pasture/mineral-soil parameter rows were found in the ignored-inclusive named-table search. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25186907%20AND%20SRC:MED&amp;format=json; Exact HTTP 200 search response; corroborating exact Valency lookup | supports | Europe PMC returns hitCount zero for the exact stored PMID and Valency returns found false. These bounded negative lookups do not prove that no related publication exists. |
| E3 | https://api.crossref.org/works/10.1073/pnas.1411724111; Exact HTTP 404 response, with retained response headers | supports | Crossref returns Resource not found for the stored DOI. Publisher-page retrieval also failed. The citation remains unverified rather than identified as a different publication. |
| E4 | https://doi.org/10.1016/j.agee.2011.04.015; Author-hosted publication main text through Conclusions; Methods 2.1–2.8 and Results 3.1–3.3, printed pages 14–18; table text read, original figure images unavailable | supports | In nitrate-supplemented B and C pasture-soil cores, glucose or a topsoil-water extract increases the measured cumulative N2O-plus-N2 gas sum in the reported treatment contrasts. Treatment sets ran consecutively. Results do not establish a significant treatment effect on N2 alone or on the N2O mole fraction. |
| E5 | https://api.crossref.org/works/10.1016/j.agee.2011.04.015; Exact DOI metadata; independently matched to the University of Galway publication page | supports | Title, nine authors, journal volume 147, pages 13–23 and January 2012 identity agree with the inspected publication text. The Crossref licenses are TDM licenses, not a redistribution grant for the publication text. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2447; Exact OPEN-state issue body read back | supports | Issue 2447 records the two unverified pasture-mineral citation-note occurrences and their bounded lookup evidence. |
| E7 | https://api.datacite.org/dois/10.13025/26335; Repository DOI metadata and official Galway access link | supports | The repository metadata identifies the same title and author list and advertises CC BY. An older cached Galway page advertises CC BY-NC-ND. The repository download was unavailable, so neither notice is assigned to the author-hosted published text. |

## Limits And Additional Notes

- Separate same-agent adversarial scientific assessment, not independent peer review. The candidate remains private and does not yet increase maintained coverage.
- One January 2008 sampling at a single Johnstown Castle dairy pasture supplied cores from three locations. The study used three consecutive treatment runs, not interleaved treatment replication across independent batches. Four cores per treatment and horizon began incubation; one per horizon was removed around the emission peak, leaving three for the final endpoint.
- The graph selects only the 0.45–0.55 m B horizon and 1.20–1.30 m C horizon. Both received nitrate, were adjusted to 85% and 88% water-filled pore space respectively, and were incubated at 15 degrees Celsius for 17 days. The comparison does not isolate soil depth from moisture, density, chemistry or microbial community differences.
- The selected endpoint is the sum of independently detected N2O and N2 fluxes. No isotope tracer assigns these gases solely to the added nitrate. The paper discusses possible nitrification contributions and other nitrogen fates; calculated percentages of added nitrogen are not independently traced losses.
- Results 3.2 states the selected gas-sum values and multiple-comparison results. The overall N2-alone and N2O mole-fraction treatment effects were not significant. Some Discussion wording about carbon-source rankings and percentage increases is inconsistent with Results/Table 2; those statements are not used as additional graph claims.
- The DOC treatment is an aqueous topsoil extract with multiple constituents. The contrast does not identify a particular substrate transporter, reductase, protein accession or microbial taxon. The referenced gene-abundance comparison is an external conference abstract and was not independently assessed as mechanistic evidence.
- The publication main text through Conclusions, selected captions and table text were read through the author-hosted copy. Original figures and PDF were unavailable, and raw data and supplements were not reanalyzed. Bibliographic references and the Murray 2004 abstract lead were not treated as additional inspected experimental sources.
- Ignored-inclusive searches of the named overlay/native-review/legacy-review/research trees found only the frozen inventory/worklist entries for this exact target. No candidate DOI or graph-prefix match was found in the named maintained overlay/native-review/research trees. Exact study/context and pasture/mineral-soil parameter searches found no matching rows in the named tables. These bounded results do not establish repository-wide or literature-wide absence.
- The shared DOI catalog returned an empty result and get failed through the configured transport. The native access ladder found an HTTP repository handle that staging refused; an HTTPS follow-up timed out. The Elsevier key and institution token were not present in this process environment, so its probe did not establish publisher access. No credential or library setup was changed.
- Publisher/PubMed retrieval failures are not evidence of publication nonexistence. The authoritative negative lookup results are preserved with their request and response context.
- The author-hosted publication text carries Elsevier copyright and remains private. The repository metadata advertises a license but its file was not acquired; that metadata is not used to authorize redistribution of another version. Three selected public registry-response artifacts are undergoing library registration; no unfinished import or publication is claimed.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain in force without retry. Full publication QC and whole-corpus scientific completion are not claimed.
- All inspected tracked authoritative input hashes agree with commit 5a4bb4224c2892014b08287b0f6f51870bf84546.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T010835Z-pasture-mineral-soil-carbon-assay-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pasture mineral soil: carbon-amendment gas responses and citation audit'
started_at: '2026-12-11T01:08:35Z'
finished_at: '2026-12-11T01:08:35Z'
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
summary: One private graph contains four scoped edges for two carbon-amendment contrasts
  in nitrate-supplemented pasture subsoil cores. The two existing citation-note references
  remain unverified after exact registry checks. The measured gas sum, consecutive
  treatment batches and one-site scope remain explicit; enzymatic pathways, field
  mitigation and publication QC remain unresolved.
source:
  git_revision: 5a4bb4224c2892014b08287b0f6f51870bf84546
  state: git_commit
  inputs:
  - path: curation/causal_graphs/grassland_soil.yaml
    sha256: 6436b982c6dd32930117c5f6412a367be429c87f33f9217e8826c1d260dc3304
    role: context
  - path: curation/decisions.tsv
    sha256: 5ef4def70433c2f99d01f1383d7474a4fda8c295f1796195aad6225df9e32bff
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: curation/term_requests.tsv
    sha256: 9a6b0a920fe8f3aa18f172001c38fcffa728b609787f0c99363b467b796f36b8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
    sha256: ae2049d1099d32fdc2b91071fe6a01b20578252038db4e3f329fbe18be669f08
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
- target_id: habitatmech:GOLD.debc272058
  path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  label: pasture mineral soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Inspected source, curation, related overlay or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole pasture mineral soil record, native source routes and all four
    candidate nodes/four edges.
  selection: Next soil-priority target lacking a maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.debc272058
  exclusions:
  - target: Surface-horizon effects, individual enzymes, field leaching and other
      grassland records
    reason: The selected graph concerns B/C mineral-soil incubation contrasts. Correlations,
      hypotheses and related habitat evidence do not prove those additional causal
      claims.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: 'Whole target: zero structural errors.'
- check_id: C2
  name: Private candidate integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/pasture-mineral-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: One private overlay with one graph, four nodes and four edges validates.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C4
  name: Original publication figure inspection
  status: unavailable
  required: false
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The main text, captions and extracted table text were read. No original
    PDF or figure image was obtained; selected numerical comparisons are explicitly
    stated in Results 3.2, not inferred from plotted bars.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  locator: Whole target; decision 1250, term 401, source-label exclusion 186, PATHS
    2939, raw GOLD 1675 and native parent routes
  summary: One GOLD source path denotes pasture mineral soil. The native REPLACE definition
    keeps the strictly broader soil parent and suppresses the pasture-ecosystem context
    parent. One ecosystem node has zero vocabulary organism assertions; counts remain
    omitted. Exact BioSample, triad and study context rows were not found in the named
    inputs. No pasture/mineral-soil parameter rows were found in the ignored-inclusive
    named-table search.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
  snapshot_sha256: 5b14a2c4353cc73111710c0ac4845ef108aaf3b33fe392b0daefb35b403926b7
- evidence_id: E2
  kind: database
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25186907%20AND%20SRC:MED&format=json
  locator: Exact HTTP 200 search response; corroborating exact Valency lookup
  summary: Europe PMC returns hitCount zero for the exact stored PMID and Valency
    returns found false. These bounded negative lookups do not prove that no related
    publication exists.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
  snapshot_sha256: ffbb3f9d9294eb3cfca694aaaf8240855fb2a4028c981810de98ffd07f2c49d0
- evidence_id: E3
  kind: database
  reference: https://api.crossref.org/works/10.1073/pnas.1411724111
  locator: Exact HTTP 404 response, with retained response headers
  summary: Crossref returns Resource not found for the stored DOI. Publisher-page
    retrieval also failed. The citation remains unverified rather than identified
    as a different publication.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
  snapshot_sha256: ae8462e3af85ca7577aaa97ff22a194f9dfd7fada58cf4944b53d2fdfa7b1f92
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.agee.2011.04.015
  locator: Author-hosted publication main text through Conclusions; Methods 2.1–2.8
    and Results 3.1–3.3, printed pages 14–18; table text read, original figure images
    unavailable
  summary: In nitrate-supplemented B and C pasture-soil cores, glucose or a topsoil-water
    extract increases the measured cumulative N2O-plus-N2 gas sum in the reported
    treatment contrasts. Treatment sets ran consecutively. Results do not establish
    a significant treatment effect on N2 alone or on the N2O mole fraction.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
  snapshot_sha256: bf4974d6bd84d037dd179b51ca67b751436d489c0f84dc8472874533ef98f286
- evidence_id: E5
  kind: database
  reference: https://api.crossref.org/works/10.1016/j.agee.2011.04.015
  locator: Exact DOI metadata; independently matched to the University of Galway publication
    page
  summary: Title, nine authors, journal volume 147, pages 13–23 and January 2012 identity
    agree with the inspected publication text. The Crossref licenses are TDM licenses,
    not a redistribution grant for the publication text.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
  snapshot_sha256: 3bb3d47d5de2c87d97361d69ebcce641b00c9bd5f1e1018f98c45a8ffee2ea14
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2447
  locator: Exact OPEN-state issue body read back
  summary: Issue 2447 records the two unverified pasture-mineral citation-note occurrences
    and their bounded lookup evidence.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
- evidence_id: E7
  kind: database
  reference: https://api.datacite.org/dois/10.13025/26335
  locator: Repository DOI metadata and official Galway access link
  summary: The repository metadata identifies the same title and author list and advertises
    CC BY. An older cached Galway page advertises CC BY-NC-ND. The repository download
    was unavailable, so neither notice is assigned to the author-hosted published
    text.
  accessed_at: '2026-12-11T01:08:35Z'
  support: supports
  snapshot_sha256: 9c659099f0186f3438f2b564abe176944b1d3a7715f857ee4430f9270eb0a07c
assessments:
- assessment_id: A1
  area: identity
  topic: Pasture mineral material and ecosystem context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E1
  - E4
  summary: Retain the source mint, native definition, soil parent, absent exact synonym,
    source-label exclusion and UNGROUNDED/REVIEWED lifecycle. The ITEM decision covers
    the sole contributing source concept. REPLACE prevents treating the pasture ecosystem
    as a strictly broader material. The selected B/C cores are examples below the
    pasture surface, not exact ontology identities or evidence for characteristic
    taxa.
- assessment_id: A2
  area: evidence
  topic: Unverified citation pair in two notes
  outcome: concern
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E6
  summary: The two notes use a DOI that returns Crossref 404 and a PMID absent from
    the exact Europe PMC and Valency lookups. Replace these unverified references
    with the independently matched Jahangir pasture-soil study; preserve every other
    table cell.
- assessment_id: A3
  area: graph
  topic: Two carbon-amendment contrasts and measured gas sum
  outcome: supported
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E4
  - E5
  summary: Two context edges and two increases edges distinguish glucose from the
    mixed topsoil extract while retaining common nitrate supplementation. Results
    3.2 explicitly reports higher cumulative N2O-plus-N2 values and experiment-wide
    multiple comparisons. The graph does not convert those p-values into separate
    within-horizon tests or interpret repeated gas samples as independent cores.
- assessment_id: A4
  area: completeness
  topic: Batch effects, gas origins and mechanism limits
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E4
  summary: The treatment sets ran consecutively, so amendment and batch remain coupled.
    The gases were not isotope-traced to added nitrate. Depth also differs in moisture
    and native properties. N2-alone and gas-ratio treatment effects were not significant;
    gene correlations, biochemical explanations and proposed nitrate-leaching mitigation
    are not encoded as supported pathways.
findings:
- finding_id: F1
  issue_key: gold-debc272058-unverified-citation-pair
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Pasture mineral soil notes retain an unverified citation pair
  description: Two maintained notes cite the same DOI/PMID pair. Exact Crossref, Europe
    PMC and Valency responses fail to verify it. The references therefore do not currently
    provide inspectable support for the habitat definition; this finding does not
    claim that a related paper cannot exist.
  target_ids:
  - habitatmech:GOLD.debc272058
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact pasture-mineral notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact pasture-mineral definition notes cell
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2447
  rule_id: 'docs/CURATION.md: real cited evidence'
  normalization_reason: Confirmed defect is lack of verifiable support in the recorded
    identifiers, based on the exact retained registry responses, not a general nonexistence
    claim.
actions:
- action_id: A1
  description: Apply the four-edge pasture-mineral overlay and replace the two selected
    citation notes with the verified pasture-soil incubation study.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.debc272058
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact pasture-mineral notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact pasture-mineral definition notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Mechanism overlay
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve unrelated cells and generated fields except mechanisms and derived curation
    history.
  - Append native history and inspect a successful forced canary before bulk regeneration.
  - Run affected tests, strict validation, reproduction, ontology, evidence, graph/history
    and site checks.
  - Save an applied follow-up linked to this finding; do not claim whole-corpus completion
    or publication.
limitations:
- Separate same-agent adversarial scientific assessment, not independent peer review.
  The candidate remains private and does not yet increase maintained coverage.
- One January 2008 sampling at a single Johnstown Castle dairy pasture supplied cores
  from three locations. The study used three consecutive treatment runs, not interleaved
  treatment replication across independent batches. Four cores per treatment and horizon
  began incubation; one per horizon was removed around the emission peak, leaving
  three for the final endpoint.
- The graph selects only the 0.45–0.55 m B horizon and 1.20–1.30 m C horizon. Both
  received nitrate, were adjusted to 85% and 88% water-filled pore space respectively,
  and were incubated at 15 degrees Celsius for 17 days. The comparison does not isolate
  soil depth from moisture, density, chemistry or microbial community differences.
- The selected endpoint is the sum of independently detected N2O and N2 fluxes. No
  isotope tracer assigns these gases solely to the added nitrate. The paper discusses
  possible nitrification contributions and other nitrogen fates; calculated percentages
  of added nitrogen are not independently traced losses.
- Results 3.2 states the selected gas-sum values and multiple-comparison results.
  The overall N2-alone and N2O mole-fraction treatment effects were not significant.
  Some Discussion wording about carbon-source rankings and percentage increases is
  inconsistent with Results/Table 2; those statements are not used as additional graph
  claims.
- The DOC treatment is an aqueous topsoil extract with multiple constituents. The
  contrast does not identify a particular substrate transporter, reductase, protein
  accession or microbial taxon. The referenced gene-abundance comparison is an external
  conference abstract and was not independently assessed as mechanistic evidence.
- The publication main text through Conclusions, selected captions and table text
  were read through the author-hosted copy. Original figures and PDF were unavailable,
  and raw data and supplements were not reanalyzed. Bibliographic references and the
  Murray 2004 abstract lead were not treated as additional inspected experimental
  sources.
- Ignored-inclusive searches of the named overlay/native-review/legacy-review/research
  trees found only the frozen inventory/worklist entries for this exact target. No
  candidate DOI or graph-prefix match was found in the named maintained overlay/native-review/research
  trees. Exact study/context and pasture/mineral-soil parameter searches found no
  matching rows in the named tables. These bounded results do not establish repository-wide
  or literature-wide absence.
- The shared DOI catalog returned an empty result and get failed through the configured
  transport. The native access ladder found an HTTP repository handle that staging
  refused; an HTTPS follow-up timed out. The Elsevier key and institution token were
  not present in this process environment, so its probe did not establish publisher
  access. No credential or library setup was changed.
- Publisher/PubMed retrieval failures are not evidence of publication nonexistence.
  The authoritative negative lookup results are preserved with their request and response
  context.
- The author-hosted publication text carries Elsevier copyright and remains private.
  The repository metadata advertises a license but its file was not acquired; that
  metadata is not used to authorize redistribution of another version. Three selected
  public registry-response artifacts are undergoing library registration; no unfinished
  import or publication is claimed.
- Earlier tag-publication and unrelated copyrighted-source-upload rejections remain
  in force without retry. Full publication QC and whole-corpus scientific completion
  are not claimed.
- All inspected tracked authoritative input hashes agree with commit 5a4bb4224c2892014b08287b0f6f51870bf84546.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2447
- https://doi.org/10.1016/j.agee.2011.04.015
- https://research.universityofgalway.ie/en/publications/denitrification-potential-in-subsoils-a-mechanism-to-reduce-nitra-6/
```
