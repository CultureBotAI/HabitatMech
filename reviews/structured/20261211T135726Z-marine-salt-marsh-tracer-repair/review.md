# Marine salt marsh: replace inferred sulfur causality with measured tracer fate

- Review: 20261211T135726Z-marine-salt-marsh-tracer-repair
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T13:54:03.516679Z
- Finished UTC: 2026-12-11T13:57:26Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The native marine-biome identity and provenance are retained. The current graph overstates an observational paper. A later root-associated 15N2 assay supports a narrowly scoped tracer-fate replacement, without sulfur mediation, host transfer, taxon assignment or a causal phenotype comparison. The private complete-corpus proof changes only the target graph.

## Scope And Provenance

Whole native record and every current/proposed graph edge; bounded primary-source review.

Selection: Current marine salt-marsh owner encountered during review of the expanded soil cohort and adjacent marsh material records. Separate from the conservative thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000022 | data/habitats/aquatic/marine_salt_marsh_biome.yaml | generated | marine salt marsh biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:01000022 | Observed terminal exit 0; log SHA256 3d2a7b85af133488a7bcf5895bfeb45fd4e01827d24f4a12afb72abc88fab2fd |
| baseline-strict | passed | True | ENVO:01000022 | Observed terminal exit 0; log SHA256 0357834577015be48d35f6c923cdbdcbcb60d40c48af51c5fa0e2bebdd72df36 |
| Complete native private projection | passed | True | ENVO:01000022 | Observed session 86487 exit 0. All 3218 other complete concepts and every other target field remain unchanged. Full native record and changed projection components were inspected. |
| Applied curation gates | skipped | True | ENVO:01000022 | Private preparation only. Actual event/history, forced canary, regeneration, application checks and linked applied review remain pending. The clean-baseline full QC is still active. |

## Scientific And Domain Assessments

### Marine marsh biome and source scope

identity: supported. Targets: ENVO:01000022.

Retain the ontology biome, strictly broader marine parent, close BacDive mapping and related lexical forms. Host-specific experimental roots are an example within this biome, not its identity.

### Counts, scores and taxon associations

provenance: supported. Targets: ENVO:01000022.

Preserve source units, 41 STRAIN and 121 TAXON observations, 50 displayed source-derived taxa and existing corroboration. No organism in the graph becomes a characteristic-taxon assertion. Historical alias maintenance remains open.

### Unsupported sulfur-causal chain

graph: concern. Targets: ENVO:01000022.

The 2022 source reports association and explicitly limits the inferred sulfur/nitrogen coupling. Genomic/transcript support in 2024 does not prove sulfur-dependent fixation or transfer of fixed nitrogen to the host.

### Scoped isotope-tracer replacement

graph: supported. Targets: ENVO:01000022.

Represent exposure of washed live cordgrass root material to 15N2 and measured tracer incorporation after 24 hours. Keep condition, compartment, temporal and replication limits explicit; no exact rates, inferred mediator or oxygen-effect significance.

## Findings

### F1: Proposed sulfur mechanisms are presented as established causes

major / open / confirmed; issue key: marine-salt-marsh-unsupported-sulfur-causal-chain.

Replace the unsupported selection-to-detoxification/host-nutrition chain with the directly measured root-associated tracer fate. Keep the historical graph identifier and habitat-node identifier; document retirement of obsolete nodes and edges in actual event/history when applying. The proposed replacement has three nodes and two cited edges.

### F2: Historical taxonomy identifiers or names need versioned maintenance

minor / open / confirmed; issue key: envo-01000022-taxonomy-alias-maintenance.

The current record still contains unlabelled PREGO taxon 163248. Historical review F1 identified an alias to 996992 Lophiotrema vagabundum. Preserve this open versioned-taxonomy follow-up and its issue 1292; this graph-focused pass does not independently re-establish the current alias or modify source taxa.

## Recommended Actions And Acceptance Checks

### A1

Apply the native graph-only repair after reassessing the actual later base.

- Preserve graph/habitat IDs and existing curation history; document three retired nodes/edges.
- Append one actual graph-update event and one append-only history.
- Re-prove against the post-batch base, inspect a forced canary and preserve all other fields.
- Pass causal, strict, evidence, history, reproduction, site and full-QC checks.
- Save a linked applied review; keep broader scientific completion and issue 1398 open.

### A2

Retain the existing versioned taxonomy follow-up without changing raw PREGO identity in this graph repair.

- Resolve current taxonomy aliases through the separately maintained versioned normalization workflow.
- Preserve original source identifiers, ranks, scores, counts and corroboration; test deduplication before regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/marine_salt_marsh_biome.yaml; Whole current record and exact native source/decision/ontology rows | supports | The marine biome identity, broader marine-biome parent, BacDive CLOSE mapping and RELATED synonyms remain intact. Keep 41 STRAIN and 121 TAXON observations distinct, the PREGO score definition and all 50 displayed associations. Current source row 163248 remains unlabelled; this repair does not change it. |
| E2 | curation/causal_graphs/marine_salt_marsh_biome.yaml; All four nodes, three edges and existing ADD_CAUSAL_GRAPH event | supports | The existing graph turns observational enrichment and proposed mechanisms into a directed chain that claims guild selection, sulfide detoxification, coupled carbon/nitrogen fixation and host nutrition. The selected text does not establish those causal links. |
| E3 | https://doi.org/10.1186/s40168-021-01187-7; Original Discussion and selected Materials and methods; PMID 35227326, PMC 8886783 | supports | The authors measured field associations in two Georgia salt marshes and explicitly cautioned that sulfur-oxidation/nitrogen-fixation coupling was inferred from gene homology or taxonomy. Direct process rates and contributions to plant growth were unresolved. This contradicts the maintained claim that the paper established detoxification and plant support. |
| E4 | https://doi.org/10.1038/s41467-024-47646-1; Original Study site, field sampling, and sample processing; Nitrogen fixation rates; selected genome-centric Results; PMID 38684658, PMC 11059160 | supports | A 24-hour 15N2 assay measured incorporation in twice-washed live root material from the top 5 cm at one Sapelo transect in July 2020. Approximately 1 g wet root received 4 mL sterilized artificial seawater in a 14 mL vial, with 2.8 mL of 98%-enriched tracer replacing headspace. Elemental analysis and isotope-ratio mass spectrometry compared dried bulk material against pre-incubation samples. The assay does not partition host and microbial cells or assign incorporation to a specific sulfur guild. |
| E5 | https://doi.org/10.1038/s41467-024-47646-1; Original Figure 4 visually inspected and original caption/Results | supports | Root-compartment tracer incorporation is positive under the reported oxic and anoxic headspaces. Tall/short phenotypes were observed in the field, not assigned treatments. Figure 4a reports n = 4 per compartment/phenotype while Methods sampled five plants; this does not imply four independent marshes. Plotted significance contrasts phenotypes. Transcript and genome associations in 4b/c do not establish sulfur mediation, detoxification or host transfer. |
| E6 | src/habitatmech/seed.py; Isolated native complete-concept comparison and closed-schema projection | supports | Only the target causal_graphs field changes. All 3218 other complete concepts and every other target field remain identical. Existing graph/habitat IDs and the original curation event are preserved. Three unsupported nodes and three edges are retired in the proposed graph; two scoped tracer-context/fate edges replace them. |
| E7 | reviews/structured/20261012T054255Z-marine_salt_marsh_biome/review.yaml; Historical whole-record assessment and finding F1 | supports | The October 12 review predates the October 25 graph addition and cannot certify it. Its taxonomy-alias maintenance finding remains relevant to current unlabelled PREGO 163248. GitHub issue 1292 was checked and remains OPEN; current taxonomy resolution was not independently refreshed. |
| E8 | data/raw/isolation_source_groundings.tsv; Exact Salt-marsh row, together with ontology_subclass_edges ENVO:01000022 row | supports | The frozen BacDive mapping is closeMatch to marine salt marsh biome; the ontology parent is ENVO:00000447 marine biome. The repair changes neither identity, parent, lexical scope nor source observations. These additional inputs are hashed in the current native review inspection. |

## Limits And Additional Notes

- Private partial assessment only. No maintained overlay edit, new event/history, saved review or scientific-completion credit; the unchanged thirty-owner application and twenty-eight-review save plan are separate.
- Same-agent review, not independent peer review.
- Whole generated record and current input rows were inspected. All fifty displayed taxa were read as source-derived associations; their ecological claims and every raw source member were not independently re-audited.
- Selected original 2022 Discussion/Methods and 2024 field/rate Methods, selected Results and original Figure 4 were inspected. The complete supplemental data, raw isotope data and all genomic annotations were not reanalyzed.
- Five plants per phenotype were sampled according to Methods; Figure 4 reports four measurements per compartment/phenotype. The graph retains this discrepancy and does not infer replication across independent marshes.
- The bulk assay has a pre-incubation baseline; it does not identify tracer-incorporating cells, distinguish endosphere from rhizoplane, partition host and microbial nitrogen, or provide a killed-process comparison.
- The selected observation does not validate the retired sulfur-cycling chain, a phenotype effect, an oxygen-effect significance test, a named protein or a universal salt-marsh soil response.
- Original 2022/2024 CC BY 4.0 XML and publisher Figure 4 are registered and hash-verified locally. All three authorized registration attempts returned exit 2: Drive publication is pending and no file is reported shared. The earlier default-sandbox attempt returned exit 1; that failure and the subsequent successful local registrations are retained separately.
- Historical review F1/issue 1292 remains open. Its original taxonomy-resolution evidence is preserved as historical lineage; this pass did not perform a fresh taxonomic service lookup.
- Baseline full QC remains active. Exact applied validation and scientific disposition must be recorded after maintained application.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T135726Z-marine-salt-marsh-tracer-repair
kind: record
repository: CultureBotAI/HabitatMech
title: 'Marine salt marsh: replace inferred sulfur causality with measured tracer
  fate'
started_at: '2026-12-11T13:54:03.516679Z'
finished_at: '2026-12-11T13:57:26Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The native marine-biome identity and provenance are retained. The current
  graph overstates an observational paper. A later root-associated 15N2 assay supports
  a narrowly scoped tracer-fate replacement, without sulfur mediation, host transfer,
  taxon assignment or a causal phenotype comparison. The private complete-corpus proof
  changes only the target graph.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/marine_salt_marsh_biome.yaml
    sha256: 1821bc4403dca36708445d714f6c797714524dd91e640c389ecf0f7bbd95b940
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/aquatic/marine_salt_marsh_biome.yaml
    sha256: 8cd33ebe3094c6816b079e434b0346b5417a0410cdb510dbac5516070276048f
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: reviews/structured/20261012T054255Z-marine_salt_marsh_biome/review.yaml
    sha256: a270dfe0b2caf32d7d813aaffdeb290c52ec81f7ab54e5d61402eaea83c9fd5d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000022
  path: data/habitats/aquatic/marine_salt_marsh_biome.yaml
  label: marine salt marsh biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_isolation_sources.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_source_taxa.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_salt_marsh_biome.yaml
    role: Native input or reviewed provenance
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261012T054255Z-marine_salt_marsh_biome/review.yaml
    role: Native input or reviewed provenance
scope:
  description: Whole native record and every current/proposed graph edge; bounded
    primary-source review.
  selection: Current marine salt-marsh owner encountered during review of the expanded
    soil cohort and adjacent marsh material records. Separate from the conservative
    thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000022
  exclusions:
  - target: Separate salt-marsh soil, intertidal-soil and wetland-upland-transition
      records
    reason: The selected root assay is a within-biome example and does not establish
      a whole-soil or transition-specific treatment response.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/marine_salt_marsh_biome.yaml
  locator: Whole current record and exact native source/decision/ontology rows
  summary: The marine biome identity, broader marine-biome parent, BacDive CLOSE mapping
    and RELATED synonyms remain intact. Keep 41 STRAIN and 121 TAXON observations
    distinct, the PREGO score definition and all 50 displayed associations. Current
    source row 163248 remains unlabelled; this repair does not change it.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: 6f30b5a2e9b8d7f371c3d678a797ebee193f511a3e9d9f4e0e4d88e623651269
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/marine_salt_marsh_biome.yaml
  locator: All four nodes, three edges and existing ADD_CAUSAL_GRAPH event
  summary: The existing graph turns observational enrichment and proposed mechanisms
    into a directed chain that claims guild selection, sulfide detoxification, coupled
    carbon/nitrogen fixation and host nutrition. The selected text does not establish
    those causal links.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: 1821bc4403dca36708445d714f6c797714524dd91e640c389ecf0f7bbd95b940
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1186/s40168-021-01187-7
  locator: Original Discussion and selected Materials and methods; PMID 35227326,
    PMC 8886783
  summary: The authors measured field associations in two Georgia salt marshes and
    explicitly cautioned that sulfur-oxidation/nitrogen-fixation coupling was inferred
    from gene homology or taxonomy. Direct process rates and contributions to plant
    growth were unresolved. This contradicts the maintained claim that the paper established
    detoxification and plant support.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: 678507daa90e940cc3446de18c93c0ca9c62c3afecebd84a4d7a98865e959217
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-47646-1
  locator: Original Study site, field sampling, and sample processing; Nitrogen fixation
    rates; selected genome-centric Results; PMID 38684658, PMC 11059160
  summary: A 24-hour 15N2 assay measured incorporation in twice-washed live root material
    from the top 5 cm at one Sapelo transect in July 2020. Approximately 1 g wet root
    received 4 mL sterilized artificial seawater in a 14 mL vial, with 2.8 mL of 98%-enriched
    tracer replacing headspace. Elemental analysis and isotope-ratio mass spectrometry
    compared dried bulk material against pre-incubation samples. The assay does not
    partition host and microbial cells or assign incorporation to a specific sulfur
    guild.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: b53d26608bb3731d71ca9445abe880185fe0619f24bb30fbc760319a3e105722
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-024-47646-1
  locator: Original Figure 4 visually inspected and original caption/Results
  summary: Root-compartment tracer incorporation is positive under the reported oxic
    and anoxic headspaces. Tall/short phenotypes were observed in the field, not assigned
    treatments. Figure 4a reports n = 4 per compartment/phenotype while Methods sampled
    five plants; this does not imply four independent marshes. Plotted significance
    contrasts phenotypes. Transcript and genome associations in 4b/c do not establish
    sulfur mediation, detoxification or host transfer.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: 1335e27856ea9c87299b49afb0d7a34e497f697f45d377306a0eab91d48662fc
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Isolated native complete-concept comparison and closed-schema projection
  summary: Only the target causal_graphs field changes. All 3218 other complete concepts
    and every other target field remain identical. Existing graph/habitat IDs and
    the original curation event are preserved. Three unsupported nodes and three edges
    are retired in the proposed graph; two scoped tracer-context/fate edges replace
    them.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: 26d1bb5ebb469597e15d14274091f9b0c88b844eaf7d7cc8b28d3be6d1095044
- evidence_id: E7
  kind: record_content
  reference: reviews/structured/20261012T054255Z-marine_salt_marsh_biome/review.yaml
  locator: Historical whole-record assessment and finding F1
  summary: The October 12 review predates the October 25 graph addition and cannot
    certify it. Its taxonomy-alias maintenance finding remains relevant to current
    unlabelled PREGO 163248. GitHub issue 1292 was checked and remains OPEN; current
    taxonomy resolution was not independently refreshed.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: a270dfe0b2caf32d7d813aaffdeb290c52ec81f7ab54e5d61402eaea83c9fd5d
- evidence_id: E8
  kind: database
  reference: data/raw/isolation_source_groundings.tsv
  locator: Exact Salt-marsh row, together with ontology_subclass_edges ENVO:01000022
    row
  summary: The frozen BacDive mapping is closeMatch to marine salt marsh biome; the
    ontology parent is ENVO:00000447 marine biome. The repair changes neither identity,
    parent, lexical scope nor source observations. These additional inputs are hashed
    in the current native review inspection.
  accessed_at: '2026-12-11T13:57:26Z'
  support: supports
  snapshot_sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
findings:
- finding_id: F1
  issue_key: marine-salt-marsh-unsupported-sulfur-causal-chain
  category: graph
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Proposed sulfur mechanisms are presented as established causes
  description: Replace the unsupported selection-to-detoxification/host-nutrition
    chain with the directly measured root-associated tracer fate. Keep the historical
    graph identifier and habitat-node identifier; document retirement of obsolete
    nodes and edges in actual event/history when applying. The proposed replacement
    has three nodes and two cited edges.
  target_ids:
  - ENVO:01000022
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_salt_marsh_biome.yaml
    role: Native graph correction
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: The current directed mechanism overstates what the cited study
    measured; this is a scientific-support defect, not a mere graph-coverage gap.
- finding_id: F2
  issue_key: envo-01000022-taxonomy-alias-maintenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Historical taxonomy identifiers or names need versioned maintenance
  description: The current record still contains unlabelled PREGO taxon 163248. Historical
    review F1 identified an alias to 996992 Lophiotrema vagabundum. Preserve this
    open versioned-taxonomy follow-up and its issue 1292; this graph-focused pass
    does not independently re-establish the current alias or modify source taxa.
  target_ids:
  - ENVO:01000022
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Actual source taxon-row owner
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Versioned taxon normalization
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: minor
  normalization_reason: Bounded lexical, candidate-assessment or versioned taxonomy
    maintenance concern.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1292
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T054255Z-marine_salt_marsh_biome
    finding_id: F1
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/saltmarsh-repair-draft.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000022
  summary: Observed terminal exit 0; log SHA256 3d2a7b85af133488a7bcf5895bfeb45fd4e01827d24f4a12afb72abc88fab2fd
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/aquatic/marine_salt_marsh_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000022
  summary: Observed terminal exit 0; log SHA256 0357834577015be48d35f6c923cdbdcbcb60d40c48af51c5fa0e2bebdd72df36
- check_id: C3
  name: Complete native private projection
  command: uv run python .temp/soil-causal-20261210/prove_saltmarsh_repair.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000022
  summary: Observed session 86487 exit 0. All 3218 other complete concepts and every
    other target field remain unchanged. Full native record and changed projection
    components were inspected.
- check_id: C4
  name: Applied curation gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:01000022
  summary: Private preparation only. Actual event/history, forced canary, regeneration,
    application checks and linked applied review remain pending. The clean-baseline
    full QC is still active.
assessments:
- assessment_id: A1
  area: identity
  topic: Marine marsh biome and source scope
  outcome: supported
  target_ids:
  - ENVO:01000022
  evidence_ids:
  - E1
  - E7
  - E8
  summary: Retain the ontology biome, strictly broader marine parent, close BacDive
    mapping and related lexical forms. Host-specific experimental roots are an example
    within this biome, not its identity.
- assessment_id: A2
  area: provenance
  topic: Counts, scores and taxon associations
  outcome: supported
  target_ids:
  - ENVO:01000022
  evidence_ids:
  - E1
  - E6
  - E7
  summary: Preserve source units, 41 STRAIN and 121 TAXON observations, 50 displayed
    source-derived taxa and existing corroboration. No organism in the graph becomes
    a characteristic-taxon assertion. Historical alias maintenance remains open.
- assessment_id: A3
  area: graph
  topic: Unsupported sulfur-causal chain
  outcome: concern
  target_ids:
  - ENVO:01000022
  evidence_ids:
  - E2
  - E3
  - E5
  summary: The 2022 source reports association and explicitly limits the inferred
    sulfur/nitrogen coupling. Genomic/transcript support in 2024 does not prove sulfur-dependent
    fixation or transfer of fixed nitrogen to the host.
- assessment_id: A4
  area: graph
  topic: Scoped isotope-tracer replacement
  outcome: supported
  target_ids:
  - ENVO:01000022
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Represent exposure of washed live cordgrass root material to 15N2 and measured
    tracer incorporation after 24 hours. Keep condition, compartment, temporal and
    replication limits explicit; no exact rates, inferred mediator or oxygen-effect
    significance.
actions:
- action_id: A1
  description: Apply the native graph-only repair after reassessing the actual later
    base.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000022
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_salt_marsh_biome.yaml
    role: Native graph overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve graph/habitat IDs and existing curation history; document three retired
    nodes/edges.
  - Append one actual graph-update event and one append-only history.
  - Re-prove against the post-batch base, inspect a forced canary and preserve all
    other fields.
  - Pass causal, strict, evidence, history, reproduction, site and full-QC checks.
  - Save a linked applied review; keep broader scientific completion and issue 1398
    open.
- action_id: A2
  description: Retain the existing versioned taxonomy follow-up without changing raw
    PREGO identity in this graph repair.
  finding_ids:
  - F2
  target_ids:
  - ENVO:01000022
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Actual source taxon-row owner
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Versioned taxon normalization
  acceptance_checks:
  - Resolve current taxonomy aliases through the separately maintained versioned normalization
    workflow.
  - Preserve original source identifiers, ranks, scores, counts and corroboration;
    test deduplication before regeneration.
limitations:
- Private partial assessment only. No maintained overlay edit, new event/history,
  saved review or scientific-completion credit; the unchanged thirty-owner application
  and twenty-eight-review save plan are separate.
- Same-agent review, not independent peer review.
- Whole generated record and current input rows were inspected. All fifty displayed
  taxa were read as source-derived associations; their ecological claims and every
  raw source member were not independently re-audited.
- Selected original 2022 Discussion/Methods and 2024 field/rate Methods, selected
  Results and original Figure 4 were inspected. The complete supplemental data, raw
  isotope data and all genomic annotations were not reanalyzed.
- Five plants per phenotype were sampled according to Methods; Figure 4 reports four
  measurements per compartment/phenotype. The graph retains this discrepancy and does
  not infer replication across independent marshes.
- The bulk assay has a pre-incubation baseline; it does not identify tracer-incorporating
  cells, distinguish endosphere from rhizoplane, partition host and microbial nitrogen,
  or provide a killed-process comparison.
- The selected observation does not validate the retired sulfur-cycling chain, a phenotype
  effect, an oxygen-effect significance test, a named protein or a universal salt-marsh
  soil response.
- 'Original 2022/2024 CC BY 4.0 XML and publisher Figure 4 are registered and hash-verified
  locally. All three authorized registration attempts returned exit 2: Drive publication
  is pending and no file is reported shared. The earlier default-sandbox attempt returned
  exit 1; that failure and the subsequent successful local registrations are retained
  separately.'
- Historical review F1/issue 1292 remains open. Its original taxonomy-resolution evidence
  is preserved as historical lineage; this pass did not perform a fresh taxonomic
  service lookup.
- Baseline full QC remains active. Exact applied validation and scientific disposition
  must be recorded after maintained application.
links:
- https://doi.org/10.1186/s40168-021-01187-7
- https://doi.org/10.1038/s41467-024-47646-1
- https://github.com/CultureBotAI/HabitatMech/issues/1292
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T054255Z-marine_salt_marsh_biome
  relationship: Carries forward taxonomy finding F1; predecessor predates current
    graph and does not certify it.
```
