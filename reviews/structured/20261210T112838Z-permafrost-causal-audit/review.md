# Permafrost: causal scope and protein-role audit

- Review: 20261210T112838Z-permafrost-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T11:00:45Z
- Finished UTC: 2026-12-10T11:28:38Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One major causal-scope finding and one minor protein-role finding. Exact UniProt identities are verified and should be preserved. No permafrost curation change has yet been applied.

## Scope And Provenance

Entire generated record and maintained overlay read. Scientific assessment covers habitat attachment, all five mechanism edges and all three protein examples, with source-identity and measurement-scope checks.

Selection: Exact ENVO permafrost owner from the frozen soil-priority inventory; distinct minted permafrost variants remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7812dc4708679fe2e360d9137c79415f35ebc84b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000134 | data/habitats/terrestrial/permafrost.yaml | generated | permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record closed-schema validation | passed | True | ENVO:00000134 | Observed one file scanned, zero errors; this target remains byte-identical to the checked record. |
| Full offline QC | unavailable | True | ENVO:00000134 | Fresh expanded-batch QC is running without a terminal result; missing approved review-base tags are a known publication prerequisite. This observation does not claim a full pass. |

## Scientific And Domain Assessments

### Exact habitat owner and source context

identity: supported. Targets: ENVO:00000134.

Retain the ontology material identity, broader parents and source units. Active-layer soil and thawed experimental material need explicit scope when used as permafrost evidence.

### Causal directions and measured endpoints

graph: concern. Targets: ENVO:00000134.

The current composite mechanism exceeds what the inspected experiments and field measurements establish; narrower source-specific treatment responses are available.

### Protein identity and participation

provenance: concern. Targets: ENVO:00000134.

All three exact protein identities are supported, but shared family membership and combined subzero expression/necessity are not established.

## Findings

### F1: Composite permafrost causal chain exceeds the measured endpoints

major / open / confirmed; issue key: permafrost-causal-source-scope.

Separate intact permafrost, active-layer field gradients, thawed incubations and isolate cultures. Replace universal selection, combined protein-expression and guild-driven methanogenesis assertions with source-scoped observations or measured perturbation responses. Do not turn gene inventories or between-site associations into measured flux or microbial mediation.

### F2: Composite protein node uses family membership for different protein classes

minor / open / confirmed; issue key: permafrost-protein-family-role-scope.

The exact accessions, organism, loci, lengths and sequence checksums are correct. AcsA is not a member of the CspA/CapB cold-shock protein family. Split or otherwise scope the nodes and roles without discarding verified identities; retain annotation versus demonstrated functional participation distinctions.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained overlay into separately scoped culture/genomic context and controlled permafrost-incubation examples, preserve correct protein identities, append history and regenerate.

- Every retained edge matches the source habitat, intervention and measured endpoint.
- Protein roles preserve exact identities without inferring shared family or demonstrated subzero necessity.
- History, forced canary, generated projection and required native checks pass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/permafrost.yaml; Entire graph: six nodes, five edges, three protein examples and append-only history | supports | The graph combines Siberian isolate genome/culture evidence, Arctic incubations and Tibetan field gradients into one freezing/thaw-to-guild-to-methanogenesis mechanism. Its protein edge says expresses, and the three unrelated protein examples all have family_member roles. |
| E2 | https://doi.org/10.1128/AEM.02101-09; Ayala-del-Rio et al. 2010: genome analysis; cold-shock discussion; defined-medium Methods and Table 1 | refutes | The paper reports genomic cold-adaptation interpretations and measured culture growth. It cites earlier thesis work for constitutive cspA expression regardless of temperature, not simultaneous expression or necessity of all three example proteins in subzero soil. Table 1 distinguishes growth at 22 and 4 C; neither is a subzero experiment. The annotation-supported encoded proteins can be retained without an enzyme-to-survival causal assertion. |
| E3 | https://doi.org/10.1128/msphere.00259-24; Li et al. 2024: incubation and metagenome Methods; carbon-cycling Results | refutes | All thaw incubations were held at 4 C under anoxia for 60 days, with pre-incubation references rather than a concurrent frozen control. Triplicate incubation samples were pooled for each soil-core/layer DNA sample. Relative community composition and functional gene inventories do not directly measure guild-specific activities. Increased mcr genes accompanied minimal methane; iron-reducer competition is an interpretation supported by geochemistry/modeling, not an isolated guild perturbation. |
| E4 | https://doi.org/10.1093/femsec/fiad117; Tang et al. 2023: publisher PDF pp. 2-4, site/sampling and molecular methods; functional-gene Results | refutes | The study sampled active-layer soils along a natural elevation/thaw gradient at four Tibetan alpine-meadow sites. Same-depth samples from three pits were pooled; 57 composite samples were analyzed by DNA sequencing and high-throughput qPCR. These are community and functional-potential observations, not a controlled warming or methane-flux experiment. The source does not establish the asserted fermentative/iron/sulfate-reducing guild as a causal driver of methanogenesis. |
| E5 | https://doi.org/10.1021/acs.est.0c07267; Song et al. 2021: publisher abstract and exact PubMed metadata | supports | The inspected abstract reports 12 swamp-meadow sites, methane-production potential and associations with marker OTUs and soil properties. Full methods were not obtained. No assertion about uninspected full-text passages is made; the abstract does not independently establish the composite guild intervention encoded by the overlay. |
| E6 | https://doi.org/10.1038/nature14238; Hultman et al. 2015: publisher abstract and figure captions | supports | This is a genuine multi-omics study, including metatranscriptomic and metaproteomic measurements. The corrected first-author attribution is already present and is not a new finding. Full methods were not obtained; the audit does not dismiss all evidence in this study as DNA detection. |
| E7 | https://rest.uniprot.org/uniprotkb/Q4FVA1.json; Active entry version 119; accession, organism, acsA/Psyc_0184, length and CRC64 | supports | Q4FVA1 is the reviewed 653-aa acetyl-coenzyme A synthetase ACSA_PSYA2 of Psychrobacter arcticus strain 273-4, NCBITaxon:259536; CRC64 66ADF5B698220AE0. Exact identity is supported. This is not evidence that it forms a protein family with CspA and CapB or is essential to subzero survival. |
| E8 | https://rest.uniprot.org/uniprotkb/Q4FUB4.json; Active entry; cspA/Psyc_0531, organism, length and CRC64 | supports | Q4FUB4 is the unreviewed 70-aa cold-shock DNA-binding family protein in the same strain, CRC64 6A0236259F6BE72D. The stored example identity matches the active entry. |
| E9 | https://rest.uniprot.org/uniprotkb/Q4FT63.json; Active entry; capB/Psyc_0942, organism, length and CRC64 | supports | Q4FT63 is the unreviewed 71-aa cold-shock DNA-binding family protein in the same strain, CRC64 77621286B1CF7609. The stored example identity matches the active entry. |
| E10 | src/habitatmech/schema/habitatmech.yaml; ProteinExampleRoleEnum.family_member and strain_exemplar | supports | family_member denotes a member or paralog of a broader protein class; it does not express membership in an arbitrary collection of cold-shock and acetate-metabolism proteins. Exact strain exemplars can be represented with separate appropriately scoped nodes. |
| E11 | https://doi.org/10.1111/gcb.12762; Roy Chowdhury et al. 2015: Methods pp. 724-726, CO2 Results pp. 729-730 and Fig. 1c on p. 727 | supports | The inspected original distinguishes permafrost from active-layer horizons in a controlled -2/+4/+8 C anoxic incubation. The permafrost CO2 time course supplies a narrower treatment-response example; methane from that horizon was only trace. Figure 1c was visually inspected. Conflicting depth/carbon-percentage details in the source are not adopted as quantitative habitat attributes. |
| E12 | data/habitats/terrestrial/permafrost.yaml; Complete generated record and exact GOLD, MADIN, PREGO, ontology and PATHS rows | supports | Retain ENVO:00000134, its material identity, two broader parents and existing SEEDED mapping status. GOLD has one organism assertion across two source-node IDs, MADIN 25 taxa, and PREGO 135 taxa with score 4. These source-specific counts and the forty displayed taxon associations are not mechanism measurements or summed coverage. |

## Limits And Additional Notes

- Partial audit; permafrost and the corpus remain scientifically incomplete.
- Hultman and Song full methods were not acquired; their unread passages are not asserted to lack a result.
- Tang full methods were inspected through the publisher PDF in the web tool; no local original PDF has been acquired.
- Selected Ayala, Li, Roy Chowdhury and UniProt originals are locally registered; their latest receipts remain pending Drive publication.
- Self-review; fresh full QC and required review-base publication remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T112838Z-permafrost-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Permafrost: causal scope and protein-role audit'
started_at: '2026-12-10T11:00:45Z'
finished_at: '2026-12-10T11:28:38Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and claim review by the agent curating this
    goal; no independent reviewer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: One major causal-scope finding and one minor protein-role finding. Exact
  UniProt identities are verified and should be preserved. No permafrost curation
  change has yet been applied.
source:
  git_revision: 7812dc4708679fe2e360d9137c79415f35ebc84b
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 1e3b4c9c7d6b0c399500d8a11c8c74593621a3a53b7a6e9b14b59869477457e3
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/permafrost.yaml
    sha256: 0d1d8b717f2192d5bc13d3d41f0782ab0715b2d89316d911260117a117e27c87
    role: context
  - path: curation/decisions.tsv
    sha256: 087e894682b751e1ef88e476388ef5d15227feb048081c72958ea35805fb6fe9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/permafrost.yaml
    sha256: eee225c00321f17e99e9668bd3c4789840418278d8ba73aa0c9a0a92bc6fa7ba
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
- target_id: ENVO:00000134
  path: data/habitats/terrestrial/permafrost.yaml
  label: permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: causal claims, scope and protein examples
scope:
  description: Entire generated record and maintained overlay read. Scientific assessment
    covers habitat attachment, all five mechanism edges and all three protein examples,
    with source-identity and measurement-scope checks.
  selection: Exact ENVO permafrost owner from the frozen soil-priority inventory;
    distinct minted permafrost variants remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000134
  exclusions:
  - target: Other 3208 records and exhaustive re-curation of all taxon associations
    reason: Outside this exact mechanism/protein assessment.
checks:
- check_id: C1
  name: Current record closed-schema validation
  command: just validate-strict data/habitats/terrestrial/permafrost.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000134
  summary: Observed one file scanned, zero errors; this target remains byte-identical
    to the checked record.
- check_id: C2
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000134
  summary: Fresh expanded-batch QC is running without a terminal result; missing approved
    review-base tags are a known publication prerequisite. This observation does not
    claim a full pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/permafrost.yaml
  locator: 'Entire graph: six nodes, five edges, three protein examples and append-only
    history'
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: The graph combines Siberian isolate genome/culture evidence, Arctic incubations
    and Tibetan field gradients into one freezing/thaw-to-guild-to-methanogenesis
    mechanism. Its protein edge says expresses, and the three unrelated protein examples
    all have family_member roles.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.02101-09
  locator: 'Ayala-del-Rio et al. 2010: genome analysis; cold-shock discussion; defined-medium
    Methods and Table 1'
  accessed_at: '2026-12-10T11:28:38Z'
  support: refutes
  summary: The paper reports genomic cold-adaptation interpretations and measured
    culture growth. It cites earlier thesis work for constitutive cspA expression
    regardless of temperature, not simultaneous expression or necessity of all three
    example proteins in subzero soil. Table 1 distinguishes growth at 22 and 4 C;
    neither is a subzero experiment. The annotation-supported encoded proteins can
    be retained without an enzyme-to-survival causal assertion.
  snapshot_sha256: 30fd6718a3c24978514035056de29caf1b21837371b3687bb6fd715097fbb056
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/msphere.00259-24
  locator: 'Li et al. 2024: incubation and metagenome Methods; carbon-cycling Results'
  accessed_at: '2026-12-10T11:28:38Z'
  support: refutes
  summary: All thaw incubations were held at 4 C under anoxia for 60 days, with pre-incubation
    references rather than a concurrent frozen control. Triplicate incubation samples
    were pooled for each soil-core/layer DNA sample. Relative community composition
    and functional gene inventories do not directly measure guild-specific activities.
    Increased mcr genes accompanied minimal methane; iron-reducer competition is an
    interpretation supported by geochemistry/modeling, not an isolated guild perturbation.
  snapshot_sha256: eaf9231f30092e068c63430b2fcb091a5f252f48e1b4891de0ae4fe510d0bb2f
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiad117
  locator: 'Tang et al. 2023: publisher PDF pp. 2-4, site/sampling and molecular methods;
    functional-gene Results'
  accessed_at: '2026-12-10T11:28:38Z'
  support: refutes
  summary: The study sampled active-layer soils along a natural elevation/thaw gradient
    at four Tibetan alpine-meadow sites. Same-depth samples from three pits were pooled;
    57 composite samples were analyzed by DNA sequencing and high-throughput qPCR.
    These are community and functional-potential observations, not a controlled warming
    or methane-flux experiment. The source does not establish the asserted fermentative/iron/sulfate-reducing
    guild as a causal driver of methanogenesis.
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1021/acs.est.0c07267
  locator: 'Song et al. 2021: publisher abstract and exact PubMed metadata'
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: The inspected abstract reports 12 swamp-meadow sites, methane-production
    potential and associations with marker OTUs and soil properties. Full methods
    were not obtained. No assertion about uninspected full-text passages is made;
    the abstract does not independently establish the composite guild intervention
    encoded by the overlay.
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/nature14238
  locator: 'Hultman et al. 2015: publisher abstract and figure captions'
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: This is a genuine multi-omics study, including metatranscriptomic and metaproteomic
    measurements. The corrected first-author attribution is already present and is
    not a new finding. Full methods were not obtained; the audit does not dismiss
    all evidence in this study as DNA detection.
- evidence_id: E7
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q4FVA1.json
  locator: Active entry version 119; accession, organism, acsA/Psyc_0184, length and
    CRC64
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: Q4FVA1 is the reviewed 653-aa acetyl-coenzyme A synthetase ACSA_PSYA2 of
    Psychrobacter arcticus strain 273-4, NCBITaxon:259536; CRC64 66ADF5B698220AE0.
    Exact identity is supported. This is not evidence that it forms a protein family
    with CspA and CapB or is essential to subzero survival.
  snapshot_sha256: 90125a8920fefc1bd2be9d72894983bfa3d035420bfed370cb7eb37d6467ef9f
- evidence_id: E8
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q4FUB4.json
  locator: Active entry; cspA/Psyc_0531, organism, length and CRC64
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: Q4FUB4 is the unreviewed 70-aa cold-shock DNA-binding family protein in
    the same strain, CRC64 6A0236259F6BE72D. The stored example identity matches the
    active entry.
  snapshot_sha256: 8684fc375e9a1c684bc272d5bcb118b16749d8bf2bcc3a9b6454698c3521af92
- evidence_id: E9
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q4FT63.json
  locator: Active entry; capB/Psyc_0942, organism, length and CRC64
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: Q4FT63 is the unreviewed 71-aa cold-shock DNA-binding family protein in
    the same strain, CRC64 77621286B1CF7609. The stored example identity matches the
    active entry.
  snapshot_sha256: d572e0e3f8b45f3853e4c17aa2b1f7e999632512900373762f2f264dbf86c29d
- evidence_id: E10
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: ProteinExampleRoleEnum.family_member and strain_exemplar
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: family_member denotes a member or paralog of a broader protein class; it
    does not express membership in an arbitrary collection of cold-shock and acetate-metabolism
    proteins. Exact strain exemplars can be represented with separate appropriately
    scoped nodes.
- evidence_id: E11
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12762
  locator: 'Roy Chowdhury et al. 2015: Methods pp. 724-726, CO2 Results pp. 729-730
    and Fig. 1c on p. 727'
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: The inspected original distinguishes permafrost from active-layer horizons
    in a controlled -2/+4/+8 C anoxic incubation. The permafrost CO2 time course supplies
    a narrower treatment-response example; methane from that horizon was only trace.
    Figure 1c was visually inspected. Conflicting depth/carbon-percentage details
    in the source are not adopted as quantitative habitat attributes.
  snapshot_sha256: fdb70642cd34b23df7bc8785fa7f840b91d1cb890d4c89b99dcda545273df5ce
- evidence_id: E12
  kind: record_content
  reference: data/habitats/terrestrial/permafrost.yaml
  locator: Complete generated record and exact GOLD, MADIN, PREGO, ontology and PATHS
    rows
  accessed_at: '2026-12-10T11:28:38Z'
  support: supports
  summary: Retain ENVO:00000134, its material identity, two broader parents and existing
    SEEDED mapping status. GOLD has one organism assertion across two source-node
    IDs, MADIN 25 taxa, and PREGO 135 taxa with score 4. These source-specific counts
    and the forty displayed taxon associations are not mechanism measurements or summed
    coverage.
assessments:
- assessment_id: A1
  area: identity
  topic: Exact habitat owner and source context
  outcome: supported
  summary: Retain the ontology material identity, broader parents and source units.
    Active-layer soil and thawed experimental material need explicit scope when used
    as permafrost evidence.
  target_ids:
  - ENVO:00000134
  evidence_ids:
  - E4
  - E11
  - E12
- assessment_id: A2
  area: graph
  topic: Causal directions and measured endpoints
  outcome: concern
  summary: The current composite mechanism exceeds what the inspected experiments
    and field measurements establish; narrower source-specific treatment responses
    are available.
  target_ids:
  - ENVO:00000134
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E11
- assessment_id: A3
  area: provenance
  topic: Protein identity and participation
  outcome: concern
  summary: All three exact protein identities are supported, but shared family membership
    and combined subzero expression/necessity are not established.
  target_ids:
  - ENVO:00000134
  evidence_ids:
  - E2
  - E7
  - E8
  - E9
  - E10
findings:
- finding_id: F1
  issue_key: permafrost-causal-source-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Composite permafrost causal chain exceeds the measured endpoints
  description: Separate intact permafrost, active-layer field gradients, thawed incubations
    and isolate cultures. Replace universal selection, combined protein-expression
    and guild-driven methanogenesis assertions with source-scoped observations or
    measured perturbation responses. Do not turn gene inventories or between-site
    associations into measured flux or microbial mediation.
  target_ids:
  - ENVO:00000134
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: causal claims, scope and protein examples
- finding_id: F2
  issue_key: permafrost-protein-family-role-scope
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Composite protein node uses family membership for different protein classes
  description: The exact accessions, organism, loci, lengths and sequence checksums
    are correct. AcsA is not a member of the CspA/CapB cold-shock protein family.
    Split or otherwise scope the nodes and roles without discarding verified identities;
    retain annotation versus demonstrated functional participation distinctions.
  target_ids:
  - ENVO:00000134
  field_paths:
  - causal_graphs[0].nodes[3].protein_examples
  - causal_graphs[0].nodes[3].description
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  - E9
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: causal claims, scope and protein examples
actions:
- action_id: R1
  description: Revise the maintained overlay into separately scoped culture/genomic
    context and controlled permafrost-incubation examples, preserve correct protein
    identities, append history and regenerate.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000134
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: causal claims, scope and protein examples
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Every retained edge matches the source habitat, intervention and measured endpoint.
  - Protein roles preserve exact identities without inferring shared family or demonstrated
    subzero necessity.
  - History, forced canary, generated projection and required native checks pass.
limitations:
- Partial audit; permafrost and the corpus remain scientifically incomplete.
- Hultman and Song full methods were not acquired; their unread passages are not asserted
  to lack a result.
- Tang full methods were inspected through the publisher PDF in the web tool; no local
  original PDF has been acquired.
- Selected Ayala, Li, Roy Chowdhury and UniProt originals are locally registered;
  their latest receipts remain pending Drive publication.
- Self-review; fresh full QC and required review-base publication remain pending.
```
