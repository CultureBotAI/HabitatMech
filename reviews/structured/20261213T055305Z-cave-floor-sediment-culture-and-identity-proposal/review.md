# Cave floor sediment: culture evidence, citation repair and material identity

- Review: 20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T05:42:29.909781Z
- Finished UTC: 2026-12-13T05:53:05.990254Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two unrelated citations, a location-as-parent error and an overbroad exact synonym are confirmed. A minimal definition and bounded culture graph are privately projected through native inputs. The source-qualified owner and its one ORGANISM assertion are retained. Maintained application and full acceptance remain pending.

## Scope And Provenance

Whole cave floor sediment record, its exact source concept and native input rows, selected primary culture experiment, ontology material/location distinction and complete private projection.

Selection: Graphless soil-adjacent sediment owner identified in the expanded terrestrial routing inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd8cad43b0d172280366445443c49695899b9e1e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5e356e8cab | data/habitats/terrestrial/floor_sediment.yaml | generated | cave floor sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation overlay | passed | True | habitatmech:GOLD.5e356e8cab | Actual exit zero. Log .temp/soil-causal-20261210/cave-floor-johnston2012-overlay.log SHA256 8bd539c2c52dc55fc72ed5843531eb8a3b11a14b75865ddc208a7d0d9b5f7701. |
| Native focused validation current-strict | passed | True | habitatmech:GOLD.5e356e8cab | Actual exit zero. Log .temp/soil-causal-20261210/cave-floor-johnston2012-current-strict.log SHA256 ee1a2e057ff25ee64becf09607e036795a0521bda0159166c2d789154dc11c7f. |
| Native focused validation projection-strict | passed | True | habitatmech:GOLD.5e356e8cab | Actual exit zero. Log .temp/soil-causal-20261210/cave-floor-johnston2012-projection-strict.log SHA256 7e1b16cb8a44ed59be364a6beaf46b6be3e05065dfd02d04f48a6354fe90faf9. |
| Maintained full acceptance | unavailable | True | habitatmech:GOLD.5e356e8cab | The prior committed QC does not include this private proposal. Application requires forced canary, full regeneration, rendering, ontology/evidence checks and full QC. |

## Scientific And Domain Assessments

### Source-qualified material

identity: supported. Targets: habitatmech:GOLD.5e356e8cab.

Retain the minted floor-sediment owner and sediment genus. The current path identifies a material in a cave; neither the cave chamber nor cave soil is substituted. The retained ontology release contains no cave-sediment name/synonym match in the complete term scan, which is not a claim about every ontology or future release.

### Unrelated bibliography and unsupported definition restrictions

evidence: concern. Targets: habitatmech:GOLD.5e356e8cab.

The two former citations are demonstrably mismatched. The inspected replacement supports the floor-sediment material but does not require the old enumeration of origins. The private definition states only the native material and location, retaining the genus rather than expanding to every cave deposit.

### Strictly broader parent

grounding: concern. Targets: habitatmech:GOLD.5e356e8cab.

The source-path Cave parent expresses location context. It is not a broader material class. A guarded gold_parent_exclusions row removes only that contribution while preserving the independent sediment parent.

### Exact synonym scope

consistency: concern. Targets: habitatmech:GOLD.5e356e8cab.

Subterranean cave sediment does not specify the floor and overstates equivalence. Remove this authored exact synonym; preserve the excluded ambiguous bare source label and verbatim GOLD attestation.

### Intervention and chemical endpoint

graph: supported. Targets: habitatmech:GOLD.5e356e8cab.

The four-node proposal separates habitat, sampled material, the inoculation comparison and ammonia as CHEMICAL. Each edge has a primary citation and locator. Only the oxic unamended culture result is selected; no taxon, enzyme, field flux or complete nitrogen pathway is inferred.

### Native counts, optional fields and status

consistency: supported. Targets: habitatmech:GOLD.5e356e8cab.

Preserve the one ORGANISM assertion, source path, label and identifier. Parent BioSample/triad metadata is not inherited by the child. Empty optional taxa/parameter fields are not evidence of biological absence. Mapping status remains derived from the item decision; the laboratory sample is not claimed to be the historical GOLD organism.

### Supported local example remains unapplied

completeness: concern. Targets: habitatmech:GOLD.5e356e8cab.

The private projection adds one supported example but does not establish exhaustive cave mechanisms, original GOLD member identity or whole-goal completion.

## Findings

### F1: Supported culture example is missing

minor / open / confirmed; issue key: habitatmech-gold.5e356e8cab-culture-ammonia-example-missing.

The source-backed graph is privately validated but absent from the maintained record.

### F2: Definition bibliography identifies unrelated studies

major / open / confirmed; issue key: habitatmech-gold.5e356e8cab-unrelated-definition-citations.

Replace the mismatched references and unsupported origin enumeration through the decision and definition inputs.

### F3: Cave location is incorrectly represented as a broader material

major / open / confirmed; issue key: habitatmech-gold.5e356e8cab-cave-context-parent.

The exact GOLD parent contribution is contextual; the independent sediment genus remains valid.

### F4: Exact synonym omits the defining floor restriction

major / open / confirmed; issue key: habitatmech-gold.5e356e8cab-floor-unspecific-exact-synonym.

Remove the authored floor-unspecific exact alias without changing raw source labels.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and three exact input-table changes after canonical proposal persistence and preceding acceptance.

- Recheck current owner, relevant inputs, original sources, overlay absence and exact row preconditions.
- Replace only the two reviewed rows and append the exact guarded parent exclusion; never copy stale full tables.
- Append one actual graph event and four native histories covering graph, decision, definition and parent exclusion.
- Inspect forced canary and full diff; pass required schema, evidence, ontology, reproduction, rendering and full QC checks.
- Save an applied scientific follow-up with actual check results and unchanged inference limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/floor_sediment.yaml; Whole native record, including generated history | supports | Minted UNGROUNDED/REVIEWED material with one GOLD ORGANISM assertion; no native graph, taxon list, environmental parameters or BioSamples. |
| E2 | .temp/soil-causal-20261210/cave-floor-current-native-context.json; Exact decision row 600, term row 241, label exclusion row 109, GOLD path row 971 and contextual parent rows | supports | Eleven selected relevant rows were read. The capture also includes 88 other sediment-context rows not assessed. The exact-owner overlay/review absence search included hidden and ignored files. |
| E3 | https://doi.org/10.4311/2011MB0227; Methods sample EC34B; Results; original Figure 5; Discussion | supports | Explicit floor-sediment sampling and the selected culture comparison support the graph. Original Methods and Figure 5 were visually inspected. |
| E4 | .temp/soil-causal-20261210/cave-floor-johnston2012-source-assessment.json; Source interpretation, experimental scope and limits | supports | Separates the sediment enrichment from the water samples, observational gypsum community and separate isolate assays. |
| E5 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Verified MED 26300868 and MED 26283365 bibliographic records | supports | The former DOI identifies atmospheric Actinomycetales research; the former PMID identifies E. coli DcuS signaling. Neither supports the authored cave-sediment claims. |
| E6 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained release 2026-10-23; full cave, sediment and particulate-material stanzas | supports | Cave is a subterranean chamber; sediment is a particulate environmental material. The native sediment genus is retained and the exact GOLD location-parent contribution is excluded. |
| E7 | .temp/soil-causal-20261210/cave-floor-johnston2012-projection-proof.json; Whole-corpus private composition, exact owner changes and strict validation | supports | Only one complete concept changes; all 3217 unrelated concepts remain equal. No maintained input, graph event or session history has been written. |
| E8 | .temp/soil-causal-20261210/johnston2012-publisher-ingest-terminal.json; Actual selected-source registration and verified local object | supports | Original publisher PDF is durably imported; ingestion exited 2 and publication remains pending. Unknown rights are preserved without claiming a permissive license. |

## Limits And Additional Notes

- Same-agent assessment; no independent scientific review or exhaustive search for cave-sediment mechanisms.
- Whole current record, the eleven relevant native rows, complete candidate/projection and diff were read. Eighty-eight additional context rows in the capture were not assessed.
- Selected primary body was read through Acknowledgements. Original Methods and Figure 5 were visually inspected; raw experimental data and cited literature were not independently reanalysed.
- The source cannot establish identity of the historical GOLD organism. Exact-child BioSample and triad rows were not found in the scanned frozen tables; parent rows were not transferred.
- Primary enrichment and subculture select organisms; the graph records a laboratory response, not the original environmental community or a field flux.
- The original PDF and bibliographic-only artifact were imported with actual exit 2. Both remain pending publication; no retry or successful sharing is claimed.
- The Iker 2010 lead was read through the public publisher service but native retrieval yielded no validated local original and a direct publisher request returned 403. It is not used for the proposed graph.
- Canonical persistence, actual curation events/history, maintained regeneration, commit and full QC remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Cave floor sediment: culture evidence, citation repair and material identity'
started_at: '2026-12-13T05:42:29.909781Z'
finished_at: '2026-12-13T05:53:05.990254Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate full-record assessment, primary article
    reading, original Methods/Figure 5 inspection and complete native-projection review.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: cd8cad43b0d172280366445443c49695899b9e1e
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/cave__4b02055a.yaml
    sha256: 44552bd4e5fdfac0c67a4b90183032f8866406c0e26401b1f56986e57ce66ac0
    role: context
  - path: data/habitats/terrestrial/floor_sediment.yaml
    sha256: b930997b26cab72256465ab12c1520d1637be6bc5e32e82320e9cfec5422a20b
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.5e356e8cab
  path: data/habitats/terrestrial/floor_sediment.yaml
  label: cave floor sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floor_sediment.yaml
    role: Conditional future causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
summary: Two unrelated citations, a location-as-parent error and an overbroad exact
  synonym are confirmed. A minimal definition and bounded culture graph are privately
  projected through native inputs. The source-qualified owner and its one ORGANISM
  assertion are retained. Maintained application and full acceptance remain pending.
scope:
  description: Whole cave floor sediment record, its exact source concept and native
    input rows, selected primary culture experiment, ontology material/location distinction
    and complete private projection.
  selection: Graphless soil-adjacent sediment owner identified in the expanded terrestrial
    routing inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5e356e8cab
  exclusions:
  - target: Cave wall surface, cave soil, water, gypsum patina and other cave owners
    reason: Distinct materials and source concepts; their records are not reviewed
      or edited in this assessment.
checks:
- check_id: C1
  name: Native focused validation overlay
  command: just validate-causal .temp/soil-causal-20261210/cave-floor-johnston2012-private/floor_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  summary: Actual exit zero. Log .temp/soil-causal-20261210/cave-floor-johnston2012-overlay.log
    SHA256 8bd539c2c52dc55fc72ed5843531eb8a3b11a14b75865ddc208a7d0d9b5f7701.
- check_id: C2
  name: Native focused validation current-strict
  command: just validate-strict data/habitats/terrestrial/floor_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  summary: Actual exit zero. Log .temp/soil-causal-20261210/cave-floor-johnston2012-current-strict.log
    SHA256 ee1a2e057ff25ee64becf09607e036795a0521bda0159166c2d789154dc11c7f.
- check_id: C3
  name: Native focused validation projection-strict
  command: just validate-strict .temp/soil-causal-20261210/cave-floor-johnston2012-private/projection-floor_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  summary: Actual exit zero. Log .temp/soil-causal-20261210/cave-floor-johnston2012-projection-strict.log
    SHA256 7e1b16cb8a44ed59be364a6beaf46b6be3e05065dfd02d04f48a6354fe90faf9.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  summary: The prior committed QC does not include this private proposal. Application
    requires forced canary, full regeneration, rendering, ontology/evidence checks
    and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/floor_sediment.yaml
  locator: Whole native record, including generated history
  summary: Minted UNGROUNDED/REVIEWED material with one GOLD ORGANISM assertion; no
    native graph, taxon list, environmental parameters or BioSamples.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: b930997b26cab72256465ab12c1520d1637be6bc5e32e82320e9cfec5422a20b
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-floor-current-native-context.json
  locator: Exact decision row 600, term row 241, label exclusion row 109, GOLD path
    row 971 and contextual parent rows
  summary: Eleven selected relevant rows were read. The capture also includes 88 other
    sediment-context rows not assessed. The exact-owner overlay/review absence search
    included hidden and ignored files.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 9ae8fc712db85574fa85c4c4cc5c7a8f7fd3bd61420d99c011a6b800f03eb320
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4311/2011MB0227
  locator: Methods sample EC34B; Results; original Figure 5; Discussion
  summary: Explicit floor-sediment sampling and the selected culture comparison support
    the graph. Original Methods and Figure 5 were visually inspected.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 166db36c7245f98ce2f7904af6475ebe4af851e47506501a52b8de4572ade05a
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-floor-johnston2012-source-assessment.json
  locator: Source interpretation, experimental scope and limits
  summary: Separates the sediment enrichment from the water samples, observational
    gypsum community and separate isolate assays.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 4520ceec8a13936d13735870ca9603905bf9fbdce9a5261503186da4649b77da
- evidence_id: E5
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Verified MED 26300868 and MED 26283365 bibliographic records
  summary: The former DOI identifies atmospheric Actinomycetales research; the former
    PMID identifies E. coli DcuS signaling. Neither supports the authored cave-sediment
    claims.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 6e07a42f1af3524b8e09f8177dfb57f292a59f151bb4957b8867fdbfbf283a67
- evidence_id: E6
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Retained release 2026-10-23; full cave, sediment and particulate-material
    stanzas
  summary: Cave is a subterranean chamber; sediment is a particulate environmental
    material. The native sediment genus is retained and the exact GOLD location-parent
    contribution is excluded.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/cave-floor-johnston2012-projection-proof.json
  locator: Whole-corpus private composition, exact owner changes and strict validation
  summary: Only one complete concept changes; all 3217 unrelated concepts remain equal.
    No maintained input, graph event or session history has been written.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 7b770413705f6b1ea86a61d90ef0c4032e4f43efce9d575e02142e8390b9c002
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/johnston2012-publisher-ingest-terminal.json
  locator: Actual selected-source registration and verified local object
  summary: Original publisher PDF is durably imported; ingestion exited 2 and publication
    remains pending. Unknown rights are preserved without claiming a permissive license.
  accessed_at: '2026-12-13T05:53:05.990254Z'
  support: supports
  snapshot_sha256: 8c508b33c2cc926a87ff322993306d08a75e3ab13029c45773f3be7e473797d8
assessments:
- assessment_id: A1
  area: identity
  topic: Source-qualified material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Retain the minted floor-sediment owner and sediment genus. The current
    path identifies a material in a cave; neither the cave chamber nor cave soil is
    substituted. The retained ontology release contains no cave-sediment name/synonym
    match in the complete term scan, which is not a claim about every ontology or
    future release.
- assessment_id: A2
  area: evidence
  topic: Unrelated bibliography and unsupported definition restrictions
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E7
  summary: The two former citations are demonstrably mismatched. The inspected replacement
    supports the floor-sediment material but does not require the old enumeration
    of origins. The private definition states only the native material and location,
    retaining the genus rather than expanding to every cave deposit.
- assessment_id: A3
  area: grounding
  topic: Strictly broader parent
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: The source-path Cave parent expresses location context. It is not a broader
    material class. A guarded gold_parent_exclusions row removes only that contribution
    while preserving the independent sediment parent.
- assessment_id: A4
  area: consistency
  topic: Exact synonym scope
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Subterranean cave sediment does not specify the floor and overstates equivalence.
    Remove this authored exact synonym; preserve the excluded ambiguous bare source
    label and verbatim GOLD attestation.
- assessment_id: A5
  area: graph
  topic: Intervention and chemical endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E3
  - E4
  - E7
  summary: The four-node proposal separates habitat, sampled material, the inoculation
    comparison and ammonia as CHEMICAL. Each edge has a primary citation and locator.
    Only the oxic unamended culture result is selected; no taxon, enzyme, field flux
    or complete nitrogen pathway is inferred.
- assessment_id: A6
  area: consistency
  topic: Native counts, optional fields and status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Preserve the one ORGANISM assertion, source path, label and identifier.
    Parent BioSample/triad metadata is not inherited by the child. Empty optional
    taxa/parameter fields are not evidence of biological absence. Mapping status remains
    derived from the item decision; the laboratory sample is not claimed to be the
    historical GOLD organism.
- assessment_id: A7
  area: completeness
  topic: Supported local example remains unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E3
  - E7
  summary: The private projection adds one supported example but does not establish
    exhaustive cave mechanisms, original GOLD member identity or whole-goal completion.
findings:
- finding_id: F1
  issue_key: habitatmech-gold.5e356e8cab-culture-ammonia-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported culture example is missing
  description: The source-backed graph is privately validated but absent from the
    maintained record.
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floor_sediment.yaml
    role: Conditional future causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
- finding_id: F2
  issue_key: habitatmech-gold.5e356e8cab-unrelated-definition-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Definition bibliography identifies unrelated studies
  description: Replace the mismatched references and unsupported origin enumeration
    through the decision and definition inputs.
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
- finding_id: F3
  issue_key: habitatmech-gold.5e356e8cab-cave-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Cave location is incorrectly represented as a broader material
  description: The exact GOLD parent contribution is contextual; the independent sediment
    genus remains valid.
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
- finding_id: F4
  issue_key: habitatmech-gold.5e356e8cab-floor-unspecific-exact-synonym
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Exact synonym omits the defining floor restriction
  description: Remove the authored floor-unspecific exact alias without changing raw
    source labels.
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the reviewed graph and three exact input-table changes after
    canonical proposal persistence and preceding acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  - F4
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floor_sediment.yaml
    role: Conditional future causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
  generator: Native decision/definition/parent-exclusion loaders, causal overlay,
    seeder and write_validated_habitat
  acceptance_checks:
  - Recheck current owner, relevant inputs, original sources, overlay absence and
    exact row preconditions.
  - Replace only the two reviewed rows and append the exact guarded parent exclusion;
    never copy stale full tables.
  - Append one actual graph event and four native histories covering graph, decision,
    definition and parent exclusion.
  - Inspect forced canary and full diff; pass required schema, evidence, ontology,
    reproduction, rendering and full QC checks.
  - Save an applied scientific follow-up with actual check results and unchanged inference
    limits.
limitations:
- Same-agent assessment; no independent scientific review or exhaustive search for
  cave-sediment mechanisms.
- Whole current record, the eleven relevant native rows, complete candidate/projection
  and diff were read. Eighty-eight additional context rows in the capture were not
  assessed.
- Selected primary body was read through Acknowledgements. Original Methods and Figure
  5 were visually inspected; raw experimental data and cited literature were not independently
  reanalysed.
- The source cannot establish identity of the historical GOLD organism. Exact-child
  BioSample and triad rows were not found in the scanned frozen tables; parent rows
  were not transferred.
- Primary enrichment and subculture select organisms; the graph records a laboratory
  response, not the original environmental community or a field flux.
- The original PDF and bibliographic-only artifact were imported with actual exit
  2. Both remain pending publication; no retry or successful sharing is claimed.
- The Iker 2010 lead was read through the public publisher service but native retrieval
  yielded no validated local original and a direct publisher request returned 403.
  It is not used for the proposed graph.
- Canonical persistence, actual curation events/history, maintained regeneration,
  commit and full QC remain pending.
links:
- https://doi.org/10.4311/2011MB0227
- https://doi.org/10.3389/fmicb.2015.00802
- https://pubmed.ncbi.nlm.nih.gov/26283365/
```
