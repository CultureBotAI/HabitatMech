# Spider web: bounded medium-response assay, citation repair and external term

- Review: 20261213T162324Z-spider-web-medium-response-and-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T16:21:21.643381Z
- Finished UTC: 2026-12-13T16:23:24.060539Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph captures the whole LB-versus-PBS medium response of E. coli-inoculated C. moluccensis web silk. It retains assay and replication limits, repairs mismatched PMID provenance, simplifies the definition and preserves an unvendored ENVO term as an xref. Application and acceptance remain outstanding.

## Scope And Provenance

One generated spider-web habitat and one selected laboratory contrast.

Selection: GOLD.3c9c386c6f from the expanded terrestrial graphless queue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3c9c386c6f | data/habitats/terrestrial/spider_web.yaml | generated | spider web |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.3c9c386c6f | Actual private validation; log SHA256 8f840ae0b10c1afc58e85483bcaa928519e3ad0aad43d8c4954a770fd0e4f6fc. |
| overlay | passed | True | habitatmech:GOLD.3c9c386c6f | Actual private validation; log SHA256 3424ef474b9e06a9643ae16027c228917f7a668a5cc6c433ff56b8b3fd8366ae. |
| projection-strict | passed | True | habitatmech:GOLD.3c9c386c6f | Actual private validation; log SHA256 eafc32a311d1e6abc72228e158f7f76447da4f779e237c702291cd4a35ecf73b. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.3c9c386c6f | No maintained spider-web application. Actual event/history, canary, corpus generation, evidence/ontology checks, rendering and fresh full QC remain. The active gate tests the previous batch. |

## Scientific And Domain Assessments

### Stable material identity and supported structural definition

identity: supported. Targets: habitatmech:GOLD.3c9c386c6f.

The proposal keeps the native minted identity, two parents, terrestrial category, verbatim source path and 12-organism count. The shorter definition states the silk construction core. It does not require the selected microbial culture to occur naturally in every web.

### Controlled whole-medium response

graph: supported. Targets: habitatmech:GOLD.3c9c386c6f.

One material-context edge and one assay-response edge are supported. The graph specifies the sampled spider material, E. coli inoculation, medium pair, overnight 27 C incubation and hemocytometer endpoint.

### Experimental-unit and mediation limits

evidence: supported. Targets: habitatmech:GOLD.3c9c386c6f.

Web and nested piece effects occur in the published mixed model. No exact incubation hours, species-specific viability, CFU, nitrogen-specific mediation, silk-decomposition rate, field response or active protein identifier is inferred.

### Wrong PubMed citation identities

provenance: concern. Targets: habitatmech:GOLD.3c9c386c6f.

Both old PMIDs identify unrelated publications. The proposal replaces the mixed citation list with the inspected experimental DOI; the two old DOI articles were discovery-screened as social-spider nest studies, not rejected as nonexistent or falsely identified.

### Unvendored ontology term and published hierarchy

consistency: supported. Targets: habitatmech:GOLD.3c9c386c6f.

Preserve ENVO:02000175 only as an external xref with the verified canonical label. Its published animal-habitation placement supports retaining the current genus in this bounded review. No raw ontology refresh, identity reassignment or category movement is proposed.

### Private projection is not maintained coverage

completeness: concern. Targets: habitatmech:GOLD.3c9c386c6f.

Application, actual histories, native review persistence and full acceptance remain. The native generated history boilerplate about no fitting term must be read with the explicit inventory-limited notes; it is not a global ontology-absence claim.

## Findings

### F1: Supported medium-response graph remains private

minor / open / confirmed; issue key: spider-web-scoped-medium-response-graph-missing.

The maintained record lacks the inspected, bounded laboratory medium-response graph.

### F2: Two definition PMIDs identify unrelated papers

major / open / confirmed; issue key: spider-web-definition-pmid-citations-mismatched.

The current decision and definition notes cite neuropsychology and epithelial-cell infection papers as spider-web support.

### F3: Verified unvendored spider-web term is not retained

minor / open / confirmed; issue key: spider-web-unvendored-envo-xref-missing.

ENVO:02000175 is absent from the frozen inventory and current xrefs; the native external-xref mechanism can preserve it without changing the habitat identity.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed spider-web graph, citation/definition repair and external xref after preceding batch acceptance.

- Refresh the exact source hashes and prior finding heads; save the scientific review against a retained Git base.
- Apply the three reviewed input rows and overlay; preserve identifier, source path/count/unit, two parents, category and native status derivation.
- Append one actual graph event and four native histories for decision, definition, external label and overlay changes, naming the actual agent and local source state.
- Validate overlay, force and read the complete canary, regenerate the full corpus, inspect every changed record, render products and run evidence, ontology, reproduction and full QC checks.
- Keep the whole-medium and hemocytometer limitations; do not substitute a nitrogen, viability, field or silk-decomposition mechanism.
- Commit accepted changes and save an applied follow-up before resolving any finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/spider_web.yaml; Whole record and exact owner rows | supports | Minted UNGROUNDED, ITEM-derived REVIEWED spider-web concept. One GOLD path, node 7271, count 12 ORGANISM; two habitation parents. No native graph, xref, taxa or environmental parameter claims. |
| E2 | https://doi.org/10.1242/jeb.214981; Methods pages 2-3, original Figures 1 and 3, Table S1 | supports | Fresh C. moluccensis web silk received E. coli suspended in LB or PBS. After overnight incubation at 27 C, recovered suspension was counted with a hemocytometer. Figure 3 and disjoint Table S1 comparison letters support the higher reported LB rate. |
| E3 | .temp/soil-causal-20261210/spider-zhang2019-source-reading.json; Selected experimental details, source access and limitations | supports | Three spiders per species supplied five pieces per web; Table S1 N=9 per selected medium is not independent-spider replication. Counts may include background bacteria. Exact overnight duration and E. coli accession are unspecified. The original copyright-asserted PDF remains local and unshared. |
| E4 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Exact MED 34464853 and 32983005 metadata in the preserved response | supports | PMID 34464853 is a neuropsychology meta-analysis, DOI 10.1016/j.cortex.2021.07.011. PMID 32983005 is an epithelial-cell phage/antibiotic experiment, DOI 10.3389/fmicb.2020.01947. Neither supports the spider-web definition. |
| E5 | https://purl.obolibrary.org/obo/ENVO_02000175; ENVO release 2026-10-23, exact spider-web and animal-habitation stanzas | supports | The inspected release has active spider web ENVO:02000175 beneath animal habitation ENVO:00005803. The local inventory lacks this term; exact ignored-inclusive inventory and allow-list searches were empty. The native external-xref route preserves it without assigning a new identity. |
| E6 | .temp/soil-causal-20261210/spider-web-projection-proof.json; Complete private projection, overlay, source rows and generated diff | supports | Three exact table edits and one new graph change only definition, xrefs, causal graphs and derived history. All 3217 other complete concepts are unchanged. Strict current/projection and overlay validation pass; no maintained application is claimed. |
| E7 | .temp/soil-causal-20261210/spider-web-proposal-reading.json; Whole content reading and scoped absence checks | supports | Complete current/projection, overlay, diff, capture and changed input rows read. Exact owner searches included hidden and ignored files in native review, overlay, history and research directories; no previous match was found in that bounded scope. |

## Limits And Additional Notes

- Same-agent partial review; no independent peer review or exhaustive mechanism coverage.
- Canonical persistence and application remain pending while prior QC holds the maintained tree fixed.
- Copyright-asserted original PDF remains private and unshared; public bibliographic metadata registration is tracked separately.
- The new xref uses the inspected 2026-10-23 ontology release. The attempted current OLS web lookup was inaccessible.
- The 2024 force-reeled-silk study was partially read but is not graph evidence; social-spider nest DOI studies remain discovery context.
- Parent chelicerate-nest citation defects are visible but not repaired by this single-owner proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T162324Z-spider-web-medium-response-and-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Spider web: bounded medium-response assay, citation repair and external term'
started_at: '2026-12-13T16:21:21.643381Z'
finished_at: '2026-12-13T16:23:24.060539Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent review of the complete current and projected record,
    exact input rows, original experiment and figures. Not independent peer review.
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
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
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
  - path: data/habitats/terrestrial/chelicerates_nest.yaml
    sha256: 8381d680a881dfacea7a071bb4787391aa437d6704c8b9cbbaa14e1fe5dba10b
    role: context
  - path: data/habitats/terrestrial/spider_web.yaml
    sha256: f520479b06dde6e90a12fa39550395fd7286d34a2572a1b8da009aee629d176b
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.3c9c386c6f
  path: data/habitats/terrestrial/spider_web.yaml
  label: spider web
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target definition
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained GOLD context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spider_web.yaml
    role: Prospective maintained mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/external_xrefs.tsv
    role: Maintained unvendored term label
summary: A private graph captures the whole LB-versus-PBS medium response of E. coli-inoculated
  C. moluccensis web silk. It retains assay and replication limits, repairs mismatched
  PMID provenance, simplifies the definition and preserves an unvendored ENVO term
  as an xref. Application and acceptance remain outstanding.
scope:
  description: One generated spider-web habitat and one selected laboratory contrast.
  selection: GOLD.3c9c386c6f from the expanded terrestrial graphless queue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3c9c386c6f
  exclusions:
  - target: All spider/bacterial species, natural field communities and historical
      GOLD specimens
    reason: The chosen assay concerns one named spider material and one unspecified
      E. coli culture.
  - target: Nitrogen mediation, silk decomposition and active antimicrobial/protein
      mechanisms
    reason: The whole-medium contrast and concentration counts do not establish them.
  - target: Whole ontology refresh and exact grounding to unvendored ENVO:02000175
    reason: Native policy permits only an external xref for a term absent from the
      frozen inventory.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/spider_web.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  summary: Actual private validation; log SHA256 8f840ae0b10c1afc58e85483bcaa928519e3ad0aad43d8c4954a770fd0e4f6fc.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/spider-web-private/spider_web.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  summary: Actual private validation; log SHA256 3424ef474b9e06a9643ae16027c228917f7a668a5cc6c433ff56b8b3fd8366ae.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/spider-web-private/projection-spider_web.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  summary: Actual private validation; log SHA256 eafc32a311d1e6abc72228e158f7f76447da4f779e237c702291cd4a35ecf73b.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  summary: No maintained spider-web application. Actual event/history, canary, corpus
    generation, evidence/ontology checks, rendering and fresh full QC remain. The
    active gate tests the previous batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/spider_web.yaml
  locator: Whole record and exact owner rows
  summary: Minted UNGROUNDED, ITEM-derived REVIEWED spider-web concept. One GOLD path,
    node 7271, count 12 ORGANISM; two habitation parents. No native graph, xref, taxa
    or environmental parameter claims.
  snapshot_sha256: f520479b06dde6e90a12fa39550395fd7286d34a2572a1b8da009aee629d176b
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1242/jeb.214981
  locator: Methods pages 2-3, original Figures 1 and 3, Table S1
  summary: Fresh C. moluccensis web silk received E. coli suspended in LB or PBS.
    After overnight incubation at 27 C, recovered suspension was counted with a hemocytometer.
    Figure 3 and disjoint Table S1 comparison letters support the higher reported
    LB rate.
  snapshot_sha256: 82d07b87d325aab123c952f8fe9b2489ec7d7bf41d1a0d9fd982f88176fe7125
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/spider-zhang2019-source-reading.json
  locator: Selected experimental details, source access and limitations
  summary: Three spiders per species supplied five pieces per web; Table S1 N=9 per
    selected medium is not independent-spider replication. Counts may include background
    bacteria. Exact overnight duration and E. coli accession are unspecified. The
    original copyright-asserted PDF remains local and unshared.
  snapshot_sha256: 997243accfbbd621eb8a3927b3780c35f9b6c129ba09f38b7c478ac2a658d1dc
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Exact MED 34464853 and 32983005 metadata in the preserved response
  summary: PMID 34464853 is a neuropsychology meta-analysis, DOI 10.1016/j.cortex.2021.07.011.
    PMID 32983005 is an epithelial-cell phage/antibiotic experiment, DOI 10.3389/fmicb.2020.01947.
    Neither supports the spider-web definition.
  snapshot_sha256: 3663024d20aebee487a4c254d44e5bc40112f29689b52ef9596402de91389a59
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/ENVO_02000175
  locator: ENVO release 2026-10-23, exact spider-web and animal-habitation stanzas
  summary: The inspected release has active spider web ENVO:02000175 beneath animal
    habitation ENVO:00005803. The local inventory lacks this term; exact ignored-inclusive
    inventory and allow-list searches were empty. The native external-xref route preserves
    it without assigning a new identity.
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/spider-web-projection-proof.json
  locator: Complete private projection, overlay, source rows and generated diff
  summary: Three exact table edits and one new graph change only definition, xrefs,
    causal graphs and derived history. All 3217 other complete concepts are unchanged.
    Strict current/projection and overlay validation pass; no maintained application
    is claimed.
  snapshot_sha256: 27b00f2a85f3f4d8f8f77fa3e35db4a9a4e14e1c79b80397321c6ccc4ba82bcf
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/spider-web-proposal-reading.json
  locator: Whole content reading and scoped absence checks
  summary: Complete current/projection, overlay, diff, capture and changed input rows
    read. Exact owner searches included hidden and ignored files in native review,
    overlay, history and research directories; no previous match was found in that
    bounded scope.
  snapshot_sha256: ea5b8f1fb05fd35842892ef3a470fca73bf0de04c5bdc4dea2156eaf753ba110
  accessed_at: '2026-12-13T16:23:24.060539Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Stable material identity and supported structural definition
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The proposal keeps the native minted identity, two parents, terrestrial
    category, verbatim source path and 12-organism count. The shorter definition states
    the silk construction core. It does not require the selected microbial culture
    to occur naturally in every web.
- assessment_id: A2
  area: graph
  topic: Controlled whole-medium response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  evidence_ids:
  - E2
  - E3
  - E6
  summary: One material-context edge and one assay-response edge are supported. The
    graph specifies the sampled spider material, E. coli inoculation, medium pair,
    overnight 27 C incubation and hemocytometer endpoint.
- assessment_id: A3
  area: evidence
  topic: Experimental-unit and mediation limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  evidence_ids:
  - E2
  - E3
  summary: Web and nested piece effects occur in the published mixed model. No exact
    incubation hours, species-specific viability, CFU, nitrogen-specific mediation,
    silk-decomposition rate, field response or active protein identifier is inferred.
- assessment_id: A4
  area: provenance
  topic: Wrong PubMed citation identities
  outcome: concern
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  evidence_ids:
  - E1
  - E4
  - E6
  summary: Both old PMIDs identify unrelated publications. The proposal replaces the
    mixed citation list with the inspected experimental DOI; the two old DOI articles
    were discovery-screened as social-spider nest studies, not rejected as nonexistent
    or falsely identified.
- assessment_id: A5
  area: consistency
  topic: Unvendored ontology term and published hierarchy
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  evidence_ids:
  - E1
  - E5
  - E6
  summary: Preserve ENVO:02000175 only as an external xref with the verified canonical
    label. Its published animal-habitation placement supports retaining the current
    genus in this bounded review. No raw ontology refresh, identity reassignment or
    category movement is proposed.
- assessment_id: A6
  area: completeness
  topic: Private projection is not maintained coverage
  outcome: concern
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  evidence_ids:
  - E6
  - E7
  summary: Application, actual histories, native review persistence and full acceptance
    remain. The native generated history boilerplate about no fitting term must be
    read with the explicit inventory-limited notes; it is not a global ontology-absence
    claim.
findings:
- finding_id: F1
  issue_key: spider-web-scoped-medium-response-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported medium-response graph remains private
  description: The maintained record lacks the inspected, bounded laboratory medium-response
    graph.
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spider_web.yaml
    role: Prospective maintained mechanism overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Mismatched claimed support is major; bounded optional graph
    and external-reference gaps are minor. Private validation does not resolve maintained
    findings.
- finding_id: F2
  issue_key: spider-web-definition-pmid-citations-mismatched
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Two definition PMIDs identify unrelated papers
  description: The current decision and definition notes cite neuropsychology and
    epithelial-cell infection papers as spider-web support.
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  field_paths:
  - curation_history
  - definition
  evidence_ids:
  - E1
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target definition
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Mismatched claimed support is major; bounded optional graph
    and external-reference gaps are minor. Private validation does not resolve maintained
    findings.
- finding_id: F3
  issue_key: spider-web-unvendored-envo-xref-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Verified unvendored spider-web term is not retained
  description: ENVO:02000175 is absent from the frozen inventory and current xrefs;
    the native external-xref mechanism can preserve it without changing the habitat
    identity.
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  field_paths:
  - xrefs
  evidence_ids:
  - E1
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target decision
  - repository: CultureBotAI/HabitatMech
    path: curation/external_xrefs.tsv
    role: Maintained unvendored term label
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Mismatched claimed support is major; bounded optional graph
    and external-reference gaps are minor. Private validation does not resolve maintained
    findings.
actions:
- action_id: R1
  description: Apply the reviewed spider-web graph, citation/definition repair and
    external xref after preceding batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.3c9c386c6f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target definition
  - repository: CultureBotAI/HabitatMech
    path: curation/external_xrefs.tsv
    role: Maintained unvendored term label
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spider_web.yaml
    role: Prospective maintained mechanism overlay
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh the exact source hashes and prior finding heads; save the scientific review
    against a retained Git base.
  - Apply the three reviewed input rows and overlay; preserve identifier, source path/count/unit,
    two parents, category and native status derivation.
  - Append one actual graph event and four native histories for decision, definition,
    external label and overlay changes, naming the actual agent and local source state.
  - Validate overlay, force and read the complete canary, regenerate the full corpus,
    inspect every changed record, render products and run evidence, ontology, reproduction
    and full QC checks.
  - Keep the whole-medium and hemocytometer limitations; do not substitute a nitrogen,
    viability, field or silk-decomposition mechanism.
  - Commit accepted changes and save an applied follow-up before resolving any finding.
limitations:
- Same-agent partial review; no independent peer review or exhaustive mechanism coverage.
- Canonical persistence and application remain pending while prior QC holds the maintained
  tree fixed.
- Copyright-asserted original PDF remains private and unshared; public bibliographic
  metadata registration is tracked separately.
- The new xref uses the inspected 2026-10-23 ontology release. The attempted current
  OLS web lookup was inaccessible.
- The 2024 force-reeled-silk study was partially read but is not graph evidence; social-spider
  nest DOI studies remain discovery context.
- Parent chelicerate-nest citation defects are visible but not repaired by this single-owner
  proposal.
links:
- .temp/soil-causal-20261210/spider-web-projection-proof.json
- .temp/soil-causal-20261210/spider-web-proposal-reading.json
- https://doi.org/10.1242/jeb.214981
```
