# Pyrite-bearing sediment: repair unrelated evidence and add two bounded assay responses

- Review: 20261213T013529Z-pyrite-sediment-assay-and-citation-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T01:27:41.296640Z
- Finished UTC: 2026-12-13T01:35:29.702484Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The minted sediment identity and broader sediment parent are supported by the source context. The current definition overgeneralizes microbial guild support and cites an unrelated PMID plus an unresolved DOI. A fully read primary study supports a private five-node, four-edge graph covering two laboratory contrasts. Two exact-row repairs and the overlay are validated privately; neither finding is resolved in maintained inputs.

## Scope And Provenance

Whole generated pyrite-bearing terrestrial sediment record; exact owner decision, definition, parent, source-label and source-inventory rows; original Hayakawa et al. 2013 evidence; complete private candidate and projected record.

Selection: One graphless terrestrial sediment owner identified in the physical recursive scan beyond the current soil worklist and queued owners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.01c8f74327 | data/habitats/terrestrial/pyrite_containing.yaml | generated | pyrite-bearing terrestrial sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | habitatmech:GOLD.01c8f74327 | Actual exit zero; log .temp/soil-causal-20261210/pyrite-hayakawa-overlay-validation.log SHA256 ed52d4c6bbda67586e3199dbdf5fcafc9d424345ee5eaff4f6fba867edbb64c6. |
| Native overlay or strict record check 2 | passed | True | habitatmech:GOLD.01c8f74327 | Actual exit zero; log .temp/soil-causal-20261210/pyrite-hayakawa-current-validation.log SHA256 2fab36f68cda8f720695d411eb8475744f86485c542b104300068265fe8c04a2. |
| Native overlay or strict record check 3 | passed | True | habitatmech:GOLD.01c8f74327 | Actual exit zero; log .temp/soil-causal-20261210/pyrite-hayakawa-projection-validation.log SHA256 e4cd170e191b64ba166fa7baafff3771b2600c2cdabdf181491d1dd668f8cb8b. |
| Full maintained-corpus acceptance | unavailable | True | habitatmech:GOLD.01c8f74327 | Session 14218 is still running against frozen clean ed3 and excludes this private candidate. Full corpus reproduction, site rendering and complete QC after eventual application remain required. No completed acceptance is claimed. |

## Scientific And Domain Assessments

### Source-qualified sediment identity and hierarchy

identity: supported. Targets: habitatmech:GOLD.01c8f74327.

The exact GOLD source denotes pyrite-containing sediment in a terrestrial geologic context. The near-surface volcanic deposit provides an applicable natural example. Sediment is a strictly broader genus; preserve the minted identity, parent, synonym and source attestation. No new exact ontology grounding or source-sample equivalence is asserted.

### Current citations and defining microbial guild claim

evidence: concern. Targets: habitatmech:GOLD.01c8f74327.

The active PMID support is wrong and the old DOI remains unresolved through the checked route. The general definition need not require particular microbial guilds. A material-based definition plus corrected evidence notes is proposed in exactly two maintained rows; historical session records will not be rewritten.

### Treatment direction, operational endpoints and scope

graph: supported. Targets: habitatmech:GOLD.01c8f74327.

KNO3 addition increases sulfate concentration change, while autoclaving increases remaining nitrate-N in a separate experiment. Both endpoints are environmental parameters and both interventions experimental factors. Habitat-to-assay links preserve material provenance. No gene, protein, taxon, exclusive donor, microbial mediator or field-rate claim is introduced.

### Source counts, native statuses and generated boundaries

consistency: supported. Targets: habitatmech:GOLD.01c8f74327.

Single-source ITEM review continues to derive REVIEWED mapping status. Source vocabulary, study and BioSample units remain distinct. No taxa, parameters, discussions or datasets are invented to fill optional fields. Seeder-derived history changes follow the two row repairs; the original seeding and label-exclusion events remain identical.

### Supported graph remains unapplied

completeness: concern. Targets: habitatmech:GOLD.01c8f74327.

The inspected study supports the proposed bounded graph, but the maintained record remains graphless. The complete private projection is a preparation artifact. Future implementation, native history, acceptance and a saved applied follow-up are still required.

## Findings

### F1: Pyrite definition relies on unrelated and unverified citations

major / open / confirmed; issue key: gold-01c8f74327-definition-source-support.

The maintained decision and definition cite an unrelated hemolysin PMID and an AEM DOI unresolved by the checked Crossref route. The definition also makes guild support constitutive without evidence for every instance. Two privately projected row replacements correct the source support and limit the definition to the material; maintained inputs are still unchanged.

### F2: Two supported laboratory contrasts remain unrepresented

minor / open / confirmed; issue key: gold-01c8f74327-supported-assay-graph-missing.

The graphless owner has a source-matched nitrate-addition contrast and a separate sterilization contrast. A five-node, four-edge candidate is validated privately. This is a goal-specific enrichment opportunity, not a claim that an optional graph is schema-required or that all habitat mechanisms are known.

## Recommended Actions And Acceptance Checks

### R1

Apply the two exact-row repairs and the source-scoped overlay after acceptance of frozen work.

- Recheck the accepted execution base, exact owner rows, source hashes and overlay absence; preserve earlier application scopes.
- Replace only the two matching rows; never overwrite current maintained tables with private full-table snapshots.
- Append one actual ADD_CAUSAL_GRAPH event and three native session histories for decision, definition and overlay inputs.
- Inspect the canary and full generated diff, preserve 3217 unrelated concepts, regenerate the term-request artifact and site, and pass all required native checks and QC.
- Save an applied follow-up with actual check results and evidence-backed finding dispositions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pyrite_containing.yaml; Entire generated record | supports | The minted owner has the label pyrite-bearing terrestrial sediment, UNGROUNDED and REVIEWED statuses, sediment parent, pyritic sediment synonym, one GOLD source attestation and four generated historical entries. No graph, taxa or quantitative parameters are emitted. The definition asserts support for iron- and sulfur-oxidizing chemolithoautotrophs. |
| E2 | .temp/soil-causal-20261210/pyrite-current-native-context.json; Decision row 129; term-request row 388; label-exclusion row 173; PATHS row 1261; GOLD path row 1611; BioSample row 897; study row 536; triad rows 878-880; ontology row 7170 | supports | The exact GOLD path is Environmental &gt; Terrestrial &gt; Geologic &gt; Sediment &gt; Pyrite containing, node 5920. Separate inventories contain two BioSamples and one study path; vocabulary counters have different scope. Broad terrestrial biome, local land and medium soil are contextual triad terms. The committed ontology slice supplies ENVO:00002007 sediment, with no deprecated flag and label_only false. Hidden/ignored-inclusive scans found no exact-owner overlay or prior structured review. |
| E3 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19897654%20AND%20SRC%3AMED&amp;format=json; PMID 19897654 metadata and checked Crossref DOI endpoint; curator verification receipt | supports | The direct Europe PMC response identifies a Vibrio vulnificus hemolysin paper, DOI 10.1128/JB.01049-09, unrelated to this habitat. The exact old AEM DOI returned 404 from Crossref and remains unverified. The hash identifies the curator assessment of streamed responses, not a saved original API payload. |
| E4 | https://doi.org/10.1002/jgrg.20060; Methods 2.1-2.3 pages 640-641; Results 3.3 page 644; Figure 7 page 647 | supports | Natural surface sediment from a volcanic sulfide deposit was sampled at 10-20 cm along Yudamata stream and stored cold. X-ray diffraction identifies both pyrite and marcasite. The selected riverbed material exemplifies the habitat but is not established as the same sample population as GOLD. |
| E5 | https://doi.org/10.1002/jgrg.20060; Original Table 2 page 643 visually inspected with Methods 2.2-2.3 | supports | For anoxic riverbed bottles, the KNO3 treatment has greater sulfate concentration change than the deionized-water control: 2.4 +/- 0.66 versus 0.23 +/- 0.53 mmol/L, mean +/- SD, n=3. Distinct Tukey letter groups support P&lt;0.05. This is a treatment contrast on concentration change, not a field flux, daily rate or established exclusive pyrite-oxidation chain. |
| E6 | https://doi.org/10.1002/jgrg.20060; Original Figure 5a page 646 visually inspected; Results 3.1 paragraph 26 page 643; sterilization method page 641 | supports | Autoclaved riverbed sediment has more nitrate-N remaining after 15 days than untreated sediment in a separate assay (P&lt;0.01, t test, n=3 per treatment). This supports a sterilization-sensitive response. Autoclaving does not isolate biological activity from all chemical changes, and nitrate destinations were not fully partitioned. |
| E7 | https://doi.org/10.1002/jgrg.20060; Discussion 4.1-4.5 and Conclusions; Figure 8 community composition | supports | The authors interpret nitrate removal and sulfate accumulation in terms of sulfur-driven denitrification, while discussing possible other nitrate pathways, mineral forms and N2O degassing bias. Taxonomic assignments and a correlation do not independently prove the responsible organisms or every mediator. The candidate retains direct assay contrasts. |
| E8 | .temp/soil-causal-20261210/pyrite-hayakawa-projection-proof.json; Whole-corpus native before/after projection and focused terminal checks | supports | Only this owner changes among 3218 complete concepts; 3217 others are identical. Changed fields are definition, causal_graphs and derived curation_history. Overlay and both strict record checks returned zero. No actual graph event, session history, maintained edit or full candidate QC has occurred. |

## Limits And Additional Notes

- Same-agent review, not independent scientific peer review. One source-matched material and two treatment responses do not establish comprehensive mechanistic coverage.
- All main article prose was read, with Tables 1-2 and all main figure captions. Original PDF pages 641, 643, 646, 647 were visually inspected. Other original figure pixels and the entire bibliography were not audited; no raw-data reanalysis or bar digitization was performed.
- The experiments use triplicate bottles from one riverbed site, not independent river systems. Pyrite and marcasite coexist, and sterilization can alter chemistry. Field rates, exclusive sulfur donors and responsible microbial taxa remain unresolved.
- Taxon community composition is not causal actor evidence. No gene/protein node is proposed, so a gene-expression adapter or protein-instance lookup is not applicable to these selected contrasts.
- The old PMID was checked using a direct Europe PMC response and the old DOI using Crossref. The verification assessment is retained, but raw API response bodies were not downloaded; a 404 from one registry is not universal proof of DOI nonexistence.
- The library catalog returned an empty object and get failed generically; neither establishes authenticated remote absence. The Wiley TDM original was validated locally and carries an all-rights-reserved notice. No shared registration or publication was attempted.
- Haas et al. 2024 was screened as another lead; selected HTML sections were read, but its public PDF returned 403 and no original was acquired. It is not used to support the proposed graph.
- The parent ID and label were checked against the committed ontology slice, not a newly downloaded ontology release. Other habitat records and separate TRIAD sample classifications were not recast as identity claims.
- Frozen ed3 QC is live and excludes this private proposal. Canonical review saving, maintained application, actual history, commits and acceptance are pending. The pre-existing 33-review persistence sequence and 48-owner application queue remain unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T013529Z-pyrite-sediment-assay-and-citation-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pyrite-bearing sediment: repair unrelated evidence and add two bounded assay
  responses'
started_at: '2026-12-13T01:27:41.296640Z'
finished_at: '2026-12-13T01:35:29.702484Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent review of the complete current record, maintained
    rows, original article text and selected figures, candidate and native projection;
    no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/pyrite_containing.yaml
    sha256: 1f44202c60e9296356786b4c0dec0fe6b31fa0d277fc843b4c275ffc28877d14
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.01c8f74327
  path: data/habitats/terrestrial/pyrite_containing.yaml
  label: pyrite-bearing terrestrial sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: ITEM decision and evidence rationale for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition, synonym and parent for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pyrite_containing.yaml
    role: proposed causal overlay; absent in current maintained tree
summary: The minted sediment identity and broader sediment parent are supported by
  the source context. The current definition overgeneralizes microbial guild support
  and cites an unrelated PMID plus an unresolved DOI. A fully read primary study supports
  a private five-node, four-edge graph covering two laboratory contrasts. Two exact-row
  repairs and the overlay are validated privately; neither finding is resolved in
  maintained inputs.
scope:
  description: Whole generated pyrite-bearing terrestrial sediment record; exact owner
    decision, definition, parent, source-label and source-inventory rows; original
    Hayakawa et al. 2013 evidence; complete private candidate and projected record.
  selection: One graphless terrestrial sediment owner identified in the physical recursive
    scan beyond the current soil worklist and queued owners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.01c8f74327
  exclusions:
  - target: Other habitats, taxa and treatment contrasts in the source paper
    reason: The proposed graph selects riverbed nitrate addition and a separate autoclaving
      contrast. Mud-pool results, glucose, carbonate, oxygen treatments, taxon responsibility
      and model stoichiometry are not encoded.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/pyrite-hayakawa-candidate/pyrite_containing.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.01c8f74327
  summary: Actual exit zero; log .temp/soil-causal-20261210/pyrite-hayakawa-overlay-validation.log
    SHA256 ed52d4c6bbda67586e3199dbdf5fcafc9d424345ee5eaff4f6fba867edbb64c6.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/pyrite_containing.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.01c8f74327
  summary: Actual exit zero; log .temp/soil-causal-20261210/pyrite-hayakawa-current-validation.log
    SHA256 2fab36f68cda8f720695d411eb8475744f86485c542b104300068265fe8c04a2.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/pyrite-hayakawa-projection/pyrite_containing.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.01c8f74327
  summary: Actual exit zero; log .temp/soil-causal-20261210/pyrite-hayakawa-projection-validation.log
    SHA256 e4cd170e191b64ba166fa7baafff3771b2600c2cdabdf181491d1dd668f8cb8b.
- check_id: C4
  name: Full maintained-corpus acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.01c8f74327
  summary: Session 14218 is still running against frozen clean ed3 and excludes this
    private candidate. Full corpus reproduction, site rendering and complete QC after
    eventual application remain required. No completed acceptance is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pyrite_containing.yaml
  locator: Entire generated record
  summary: The minted owner has the label pyrite-bearing terrestrial sediment, UNGROUNDED
    and REVIEWED statuses, sediment parent, pyritic sediment synonym, one GOLD source
    attestation and four generated historical entries. No graph, taxa or quantitative
    parameters are emitted. The definition asserts support for iron- and sulfur-oxidizing
    chemolithoautotrophs.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 1f44202c60e9296356786b4c0dec0fe6b31fa0d277fc843b4c275ffc28877d14
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/pyrite-current-native-context.json
  locator: Decision row 129; term-request row 388; label-exclusion row 173; PATHS
    row 1261; GOLD path row 1611; BioSample row 897; study row 536; triad rows 878-880;
    ontology row 7170
  summary: The exact GOLD path is Environmental > Terrestrial > Geologic > Sediment
    > Pyrite containing, node 5920. Separate inventories contain two BioSamples and
    one study path; vocabulary counters have different scope. Broad terrestrial biome,
    local land and medium soil are contextual triad terms. The committed ontology
    slice supplies ENVO:00002007 sediment, with no deprecated flag and label_only
    false. Hidden/ignored-inclusive scans found no exact-owner overlay or prior structured
    review.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 65741e8af36fb0c6fe3fec0c88acdc337f5bfdd248c47164e61afdc07600b8c1
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19897654%20AND%20SRC%3AMED&format=json
  locator: PMID 19897654 metadata and checked Crossref DOI endpoint; curator verification
    receipt
  summary: The direct Europe PMC response identifies a Vibrio vulnificus hemolysin
    paper, DOI 10.1128/JB.01049-09, unrelated to this habitat. The exact old AEM DOI
    returned 404 from Crossref and remains unverified. The hash identifies the curator
    assessment of streamed responses, not a saved original API payload.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 287f4622ded701fac189a971cbc09721a1e5d359c39cb8ac26ebba9e6b70a9bf
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Methods 2.1-2.3 pages 640-641; Results 3.3 page 644; Figure 7 page 647
  summary: Natural surface sediment from a volcanic sulfide deposit was sampled at
    10-20 cm along Yudamata stream and stored cold. X-ray diffraction identifies both
    pyrite and marcasite. The selected riverbed material exemplifies the habitat but
    is not established as the same sample population as GOLD.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Original Table 2 page 643 visually inspected with Methods 2.2-2.3
  summary: 'For anoxic riverbed bottles, the KNO3 treatment has greater sulfate concentration
    change than the deionized-water control: 2.4 +/- 0.66 versus 0.23 +/- 0.53 mmol/L,
    mean +/- SD, n=3. Distinct Tukey letter groups support P<0.05. This is a treatment
    contrast on concentration change, not a field flux, daily rate or established
    exclusive pyrite-oxidation chain.'
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Original Figure 5a page 646 visually inspected; Results 3.1 paragraph 26
    page 643; sterilization method page 641
  summary: Autoclaved riverbed sediment has more nitrate-N remaining after 15 days
    than untreated sediment in a separate assay (P<0.01, t test, n=3 per treatment).
    This supports a sterilization-sensitive response. Autoclaving does not isolate
    biological activity from all chemical changes, and nitrate destinations were not
    fully partitioned.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Discussion 4.1-4.5 and Conclusions; Figure 8 community composition
  summary: The authors interpret nitrate removal and sulfate accumulation in terms
    of sulfur-driven denitrification, while discussing possible other nitrate pathways,
    mineral forms and N2O degassing bias. Taxonomic assignments and a correlation
    do not independently prove the responsible organisms or every mediator. The candidate
    retains direct assay contrasts.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/pyrite-hayakawa-projection-proof.json
  locator: Whole-corpus native before/after projection and focused terminal checks
  summary: Only this owner changes among 3218 complete concepts; 3217 others are identical.
    Changed fields are definition, causal_graphs and derived curation_history. Overlay
    and both strict record checks returned zero. No actual graph event, session history,
    maintained edit or full candidate QC has occurred.
  accessed_at: '2026-12-13T01:35:29.702484Z'
  support: supports
  snapshot_sha256: f771bdddf0e158155f40702b8c00842c88a52a649dda29befecefdb097ceaf9c
assessments:
- assessment_id: A1
  area: identity
  topic: Source-qualified sediment identity and hierarchy
  outcome: supported
  target_ids:
  - habitatmech:GOLD.01c8f74327
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The exact GOLD source denotes pyrite-containing sediment in a terrestrial
    geologic context. The near-surface volcanic deposit provides an applicable natural
    example. Sediment is a strictly broader genus; preserve the minted identity, parent,
    synonym and source attestation. No new exact ontology grounding or source-sample
    equivalence is asserted.
- assessment_id: A2
  area: evidence
  topic: Current citations and defining microbial guild claim
  outcome: concern
  target_ids:
  - habitatmech:GOLD.01c8f74327
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  summary: The active PMID support is wrong and the old DOI remains unresolved through
    the checked route. The general definition need not require particular microbial
    guilds. A material-based definition plus corrected evidence notes is proposed
    in exactly two maintained rows; historical session records will not be rewritten.
- assessment_id: A3
  area: graph
  topic: Treatment direction, operational endpoints and scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.01c8f74327
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: KNO3 addition increases sulfate concentration change, while autoclaving
    increases remaining nitrate-N in a separate experiment. Both endpoints are environmental
    parameters and both interventions experimental factors. Habitat-to-assay links
    preserve material provenance. No gene, protein, taxon, exclusive donor, microbial
    mediator or field-rate claim is introduced.
- assessment_id: A4
  area: consistency
  topic: Source counts, native statuses and generated boundaries
  outcome: supported
  target_ids:
  - habitatmech:GOLD.01c8f74327
  evidence_ids:
  - E1
  - E2
  - E8
  summary: Single-source ITEM review continues to derive REVIEWED mapping status.
    Source vocabulary, study and BioSample units remain distinct. No taxa, parameters,
    discussions or datasets are invented to fill optional fields. Seeder-derived history
    changes follow the two row repairs; the original seeding and label-exclusion events
    remain identical.
- assessment_id: A5
  area: completeness
  topic: Supported graph remains unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.01c8f74327
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E8
  summary: The inspected study supports the proposed bounded graph, but the maintained
    record remains graphless. The complete private projection is a preparation artifact.
    Future implementation, native history, acceptance and a saved applied follow-up
    are still required.
findings:
- finding_id: F1
  issue_key: gold-01c8f74327-definition-source-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Pyrite definition relies on unrelated and unverified citations
  description: The maintained decision and definition cite an unrelated hemolysin
    PMID and an AEM DOI unresolved by the checked Crossref route. The definition also
    makes guild support constitutive without evidence for every instance. Two privately
    projected row replacements correct the source support and limit the definition
    to the material; maintained inputs are still unchanged.
  target_ids:
  - habitatmech:GOLD.01c8f74327
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: ITEM decision and evidence rationale for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition, synonym and parent for exact minted owner
  rule_id: .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: One source-support repair spans the exact owner decision and
    definition rows; avoid separate duplicate findings for the same defective citation
    rationale.
- finding_id: F2
  issue_key: gold-01c8f74327-supported-assay-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two supported laboratory contrasts remain unrepresented
  description: The graphless owner has a source-matched nitrate-addition contrast
    and a separate sterilization contrast. A five-node, four-edge candidate is validated
    privately. This is a goal-specific enrichment opportunity, not a claim that an
    optional graph is schema-required or that all habitat mechanisms are known.
  target_ids:
  - habitatmech:GOLD.01c8f74327
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pyrite_containing.yaml
    role: proposed causal overlay; absent in current maintained tree
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Track the goal-specific graph addition separately from the
    existing unsupported definition and evidence.
actions:
- action_id: R1
  description: Apply the two exact-row repairs and the source-scoped overlay after
    acceptance of frozen work.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.01c8f74327
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: ITEM decision and evidence rationale for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition, synonym and parent for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pyrite_containing.yaml
    role: proposed causal overlay; absent in current maintained tree
  generator: Native curation tables, causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the accepted execution base, exact owner rows, source hashes and overlay
    absence; preserve earlier application scopes.
  - Replace only the two matching rows; never overwrite current maintained tables
    with private full-table snapshots.
  - Append one actual ADD_CAUSAL_GRAPH event and three native session histories for
    decision, definition and overlay inputs.
  - Inspect the canary and full generated diff, preserve 3217 unrelated concepts,
    regenerate the term-request artifact and site, and pass all required native checks
    and QC.
  - Save an applied follow-up with actual check results and evidence-backed finding
    dispositions.
limitations:
- Same-agent review, not independent scientific peer review. One source-matched material
  and two treatment responses do not establish comprehensive mechanistic coverage.
- All main article prose was read, with Tables 1-2 and all main figure captions. Original
  PDF pages 641, 643, 646, 647 were visually inspected. Other original figure pixels
  and the entire bibliography were not audited; no raw-data reanalysis or bar digitization
  was performed.
- The experiments use triplicate bottles from one riverbed site, not independent river
  systems. Pyrite and marcasite coexist, and sterilization can alter chemistry. Field
  rates, exclusive sulfur donors and responsible microbial taxa remain unresolved.
- Taxon community composition is not causal actor evidence. No gene/protein node is
  proposed, so a gene-expression adapter or protein-instance lookup is not applicable
  to these selected contrasts.
- The old PMID was checked using a direct Europe PMC response and the old DOI using
  Crossref. The verification assessment is retained, but raw API response bodies were
  not downloaded; a 404 from one registry is not universal proof of DOI nonexistence.
- The library catalog returned an empty object and get failed generically; neither
  establishes authenticated remote absence. The Wiley TDM original was validated locally
  and carries an all-rights-reserved notice. No shared registration or publication
  was attempted.
- Haas et al. 2024 was screened as another lead; selected HTML sections were read,
  but its public PDF returned 403 and no original was acquired. It is not used to
  support the proposed graph.
- The parent ID and label were checked against the committed ontology slice, not a
  newly downloaded ontology release. Other habitat records and separate TRIAD sample
  classifications were not recast as identity claims.
- Frozen ed3 QC is live and excludes this private proposal. Canonical review saving,
  maintained application, actual history, commits and acceptance are pending. The
  pre-existing 33-review persistence sequence and 48-owner application queue remain
  unchanged.
links:
- https://doi.org/10.1002/jgrg.20060
- https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/jgrg.20060
```
