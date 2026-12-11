# Pasture, grassland area and agricultural ecosystem: bounded field compost responses

- Review: 20261211T141738Z-rangeland-field-compost-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T14:15:22.830100Z
- Finished UTC: 2026-12-11T14:17:38Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One randomized-block field study supports separate growing-season soil-CO2 and aboveground-production responses in three compatible ecosystem/area contexts. Private graph-only projections preserve every existing native field. The agricultural-ecosystem definition gap and unresolved legacy metadata remain explicit.

## Scope And Provenance

Three whole native records and all nine proposed edges, with original field Methods, Results and Figures 1, 2 and 4 assessed.

Selection: Current pasture, grassland-area and agricultural-ecosystem owners; outside the conservative thirty-owner application.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000266 | data/habitats/terrestrial/pasture.yaml | generated | pasture |
| ENVO:00000106 | data/habitats/terrestrial/grassland_area.yaml | generated | grassland area |
| ENVO:00000077 | data/habitats/terrestrial/agricultural_ecosystem.yaml | generated | agricultural ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema ENVO:00000266 | passed | True | ENVO:00000266 | Terminal exit 0; log SHA256 fa01b1d5718588470d14755e5117b55b42cd86a5830fc7f89313b4d8954826c6 |
| baseline-strict ENVO:00000266 | passed | True | ENVO:00000266 | Terminal exit 0; log SHA256 867472a3d79d75dfd2343335099a8a9b2ff534ec8ba9f71f7b8fc50f2041abdf |
| candidate-schema ENVO:00000106 | passed | True | ENVO:00000106 | Terminal exit 0; log SHA256 a8c63313f4c0d1b350307f3e02c778fdb15d592e70b6da02e246d561e03b3d04 |
| baseline-strict ENVO:00000106 | passed | True | ENVO:00000106 | Terminal exit 0; log SHA256 c640fe9c4b670c93ad67aad304c0c6803660557e030c0c6025e6c2d2720174ab |
| candidate-schema ENVO:00000077 | passed | True | ENVO:00000077 | Terminal exit 0; log SHA256 dfc939bf3a1c04408621f8c08d63d7025ddc6faa8b9dcef823bc4cc5ea8ad998 |
| baseline-strict ENVO:00000077 | passed | True | ENVO:00000077 | Terminal exit 0; log SHA256 503f9ef24ce7837280ccbeef7132a340522cf14649a92a94a32e3ffd363c3ab7 |
| Three-owner complete native projection proof | passed | True | ENVO:00000266, ENVO:00000106, ENVO:00000077 | Observed terminal exit 0; graph-only changes in three owners, all 3216 other complete concepts unchanged. |
| Actual application and publication gates | skipped | True | ENVO:00000266, ENVO:00000106, ENVO:00000077 | Private preparation only. Actual events/history, forced canaries, regeneration, applied checks and linked scientific assessment remain pending. |

## Scientific And Domain Assessments

### Distinct ecosystem and area identities

identity: supported. Targets: ENVO:00000266, ENVO:00000106, ENVO:00000077.

The cattle-grazed annual grasslands fit bounded pasture, grassland-area and agricultural-ecosystem contexts. Pasture remains distinct from pasture soil, and agricultural ecosystem remains distinct from agricultural soil. No grounding, parent, definition or category is changed.

### Native association counts and lexical history

provenance: supported. Targets: ENVO:00000266, ENVO:00000106, ENVO:00000077.

Preserve PREGO counts of 2, 1305 and 31 TAXON observations for pasture, grassland area and agricultural ecosystem, respectively. Displayed taxon subsets, scores and evidence channels are not independent experiments or characteristic-taxon assertions. Historical review notes do not override current one-source ownership.

### Parallel measured field responses

graph: supported. Targets: ENVO:00000266, ENVO:00000106, ENVO:00000077.

Compost treatment supports separate increases in growing-season total soil CO2 efflux and aboveground production. Preserve the statistical endpoint distinction and avoid microbial-only, mediation, priming, belowground-generalization and net-carbon-storage claims.

### Shared study and actual experimental units

evidence: supported. Targets: ENVO:00000266, ENVO:00000106, ENVO:00000077.

Each site had three randomized complete blocks. Flux collars and harvest areas are subsamples. The three owner graphs reuse one study and do not establish different treatment responses among database labels.

## Findings

### F1: Three compatible field-context records lack scoped compost-response graphs

minor / open / confirmed; issue key: rangeland-field-context-compost-response-graph-gap.

Add a field-context edge and separate measured soil-CO2 and aboveground-production response edges to each target. These are three habitat views of one study, not three independent replications. Retain the two-site, three-block-per-site design and the endpoint-specific statistical limits.

### F2: Agricultural ecosystem lacks an explicit native definition

minor / open / confirmed; issue key: agricultural-ecosystem-native-definition-gap.

The generated record and its ontology_terms row have no definition. The maintained pasture subclass and anthropised-ecosystem parent support the bounded livestock-managed field example, but a graph addition does not supply or resolve the broader class definition. Research a definition through the authoritative ontology/input workflow without inventing text or editing generated YAML.

## Recommended Actions And Acceptance Checks

### A1

Apply three graph-only additions after reassessing the actual later base.

- Re-prove all three candidates on the actual post-batch base.
- Append three actual ADD_CAUSAL_GRAPH events and three append-only histories.
- Inspect three forced canaries and preserve every other native field.
- Retain shared-study provenance, field replication and endpoint-specific limitations.
- Pass causal, strict, evidence, history, reproduction, site and full-QC gates; save a linked applied assessment.

### A2

Investigate and resolve the agricultural-ecosystem definition through authoritative inputs.

- Check an authoritative ontology source for a class-appropriate definition and provenance.
- Use the supported native ontology/definition-input workflow, not a direct generated-record edit.
- Keep the graph assessment partial until its independent definition follow-up is explicitly resolved or dispositioned.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/PATHS.tsv; Three whole current records; exact PREGO decisions, attestations, ontology terms and subclass rows | supports | Pasture is a livestock-grazed grassland ecosystem, grassland area is a vegetated geographic area, and agricultural ecosystem is a broader human-managed ecosystem context. Preserve their distinct identities, categories, native parents, synonyms and PREGO associations. The agricultural-ecosystem definition is absent in both the generated record and native ontology slice. |
| E2 | https://doi.org/10.1890/12-0620.1; Ryals and Silver 2013 original PDF: Study sites, Experimental design, soil-gas and plant-production Methods | supports | Two cattle-grazed annual grasslands in California each had three randomized complete blocks. A single December 2008 surface compost application was compared with untreated controls through August 2011. Five flux collars and nine vegetation harvest areas per plot are subsamples. Aboveground production includes peak biomass and estimated cattle removal; coastal timing may underestimate production. |
| E3 | https://doi.org/10.1890/12-0620.1; Original Figure 1g-h and adjacent Results, printed page 50, visually inspected | supports | The growing-season total-soil-respiration response was positive at both sites, with reported P &lt; 0.0001. Total efflux includes root and microbial sources. No direct source partition, mediation test, microbial taxon or protein supports a narrower mechanistic attribution. |
| E4 | https://doi.org/10.1890/12-0620.1; Original Figure 2 and Results, printed page 51, visually inspected | supports | Annual cumulative soil CO2 differences were not significant in the second water year at either site. Three-year cumulative contrasts were P=0.06 and P=0.10. These integrated annual endpoints must not be substituted for the growing-season response or described as uniformly significant at P &lt; 0.05. |
| E5 | https://doi.org/10.1890/12-0620.1; Original Figure 4a and caption, printed page 53, visually inspected, with Results on page 51 | supports | Aboveground production increased at each site in all three water years, with reported P &lt; 0.05. The separate belowground results are more variable. Graphs preserve parallel CO2 and aboveground-production responses without a causal arrow between them or a net-carbon-storage conclusion. |
| E6 | src/habitatmech/seed.py; Isolated complete-corpus proof and closed-schema projections | supports | Three target concepts change only in causal_graphs. All 3216 other complete concepts and all other target fields are identical. Six candidate and strict-record checks passed. Each candidate has four nodes and three cited edges. |
| E7 | reviews/structured; Exact-target search including hidden and ignored review files | supports | All 2477 maintained structured-review files were examined for these target IDs. Nine references were contextual; none targeted these three records. This finding is restricted to the maintained review tree and does not establish absence from literature or external issues. |

## Limits And Additional Notes

- Private partial batch. These three graphs are outside the frozen thirty-owner application and twenty-eight-review save plan. No maintained edit, actual event/history or completion credit is claimed.
- Same-agent assessment, not independent peer review.
- All three whole maintained records and native input rows were read. The selected original field Methods, Results, and Figures 1, 2 and 4 were inspected; raw data and supplementary model analyses were not reanalyzed.
- Habitat assignments are bounded interpretations of the actual cattle-grazed annual-grassland setting. They do not claim all subtypes respond similarly or identify the original PREGO samples.
- The paper reports total soil respiration. Microbial versus root contributions and compost versus native-soil carbon were not directly partitioned for these graph endpoints.
- Higher plant production and soil CO2 efflux are parallel responses, not a demonstrated causal sequence. Soil moisture correlations do not establish mediation.
- Annual integrated soil CO2 contrasts differ from the growing-season response and were not significant in every year. No uniform annual P &lt; 0.05 claim is made.
- The agricultural-ecosystem definition is absent in the native slice and record. No replacement definition is invented. A broader semantic assessment remains incomplete.
- NCBITaxon:1298859 in grassland area and NCBITaxon:36987 in agricultural ecosystem lack display labels. Their current taxonomic identities were not freshly resolved and no repair is claimed.
- Some inherited exact-synonym scopes warrant an authoritative source check. The flat native synonym list does not resolve that question, so no confirmed synonym-error finding or correction is asserted.
- The licensed original PDF and rendered inspection pages remain local and unregistered. They are not reported shared. The separately restricted Eichorst, Romani and Nuccio sources remain local without upload retries.
- An ignored-inclusive maintained review-tree search found no exact-target assessments for these three owners. This does not establish absence of external issues or literature.
- The clean-baseline full quality gate remains active; actual application checks are pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T141738Z-rangeland-field-compost-responses
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Pasture, grassland area and agricultural ecosystem: bounded field compost
  responses'
started_at: '2026-12-11T14:15:22.830100Z'
finished_at: '2026-12-11T14:17:38Z'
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
summary: One randomized-block field study supports separate growing-season soil-CO2
  and aboveground-production responses in three compatible ecosystem/area contexts.
  Private graph-only projections preserve every existing native field. The agricultural-ecosystem
  definition gap and unresolved legacy metadata remain explicit.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/agricultural_ecosystem.yaml
    sha256: 40b3eba88c4f06b3bf77e0206d5b38400659a712ff71d31deba1529664c44e4e
    role: target
  - path: data/habitats/terrestrial/grassland_area.yaml
    sha256: 207f62884f24c029893b86ace7fcf26027a215c81bbcca2ba2f33b0a4647eb5a
    role: target
  - path: data/habitats/terrestrial/pasture.yaml
    sha256: ff549a5dbe3a94f9ad96a944d3a98fc9c77d9a6a405032e0ba546c374538a9d6
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000266
  path: data/habitats/terrestrial/pasture.yaml
  label: pasture
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Native causal overlay to create
- target_id: ENVO:00000106
  path: data/habitats/terrestrial/grassland_area.yaml
  label: grassland area
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_area.yaml
    role: Native causal overlay to create
- target_id: ENVO:00000077
  path: data/habitats/terrestrial/agricultural_ecosystem.yaml
  label: agricultural ecosystem
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Native causal overlay to create
scope:
  description: Three whole native records and all nine proposed edges, with original
    field Methods, Results and Figures 1, 2 and 4 assessed.
  selection: Current pasture, grassland-area and agricultural-ecosystem owners; outside
    the conservative thirty-owner application.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  exclusions:
  - target: Soil-material records, other grassland subtypes and the laboratory wetting
      experiment
    reason: These field graphs retain ecosystem/area scope. Material and compartment
      records require their own assessment; laboratory wetting is a separate experiment
      and separate private batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/PATHS.tsv
  locator: Three whole current records; exact PREGO decisions, attestations, ontology
    terms and subclass rows
  summary: Pasture is a livestock-grazed grassland ecosystem, grassland area is a
    vegetated geographic area, and agricultural ecosystem is a broader human-managed
    ecosystem context. Preserve their distinct identities, categories, native parents,
    synonyms and PREGO associations. The agricultural-ecosystem definition is absent
    in both the generated record and native ontology slice.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: 3cfba25dfa9190c874cc544788f37e841b43c8b9b475ca8a49efff0874fbf39e
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1890/12-0620.1
  locator: 'Ryals and Silver 2013 original PDF: Study sites, Experimental design,
    soil-gas and plant-production Methods'
  summary: Two cattle-grazed annual grasslands in California each had three randomized
    complete blocks. A single December 2008 surface compost application was compared
    with untreated controls through August 2011. Five flux collars and nine vegetation
    harvest areas per plot are subsamples. Aboveground production includes peak biomass
    and estimated cattle removal; coastal timing may underestimate production.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: 589912e3a98dacc8aa25524699d27f36a9e0d3f7328247652ae8ed790530a3e6
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1890/12-0620.1
  locator: Original Figure 1g-h and adjacent Results, printed page 50, visually inspected
  summary: The growing-season total-soil-respiration response was positive at both
    sites, with reported P < 0.0001. Total efflux includes root and microbial sources.
    No direct source partition, mediation test, microbial taxon or protein supports
    a narrower mechanistic attribution.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: f828a2516e2f66e27ff47888025eb7b34e072f51191c2b88a135d562ea7a098c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1890/12-0620.1
  locator: Original Figure 2 and Results, printed page 51, visually inspected
  summary: Annual cumulative soil CO2 differences were not significant in the second
    water year at either site. Three-year cumulative contrasts were P=0.06 and P=0.10.
    These integrated annual endpoints must not be substituted for the growing-season
    response or described as uniformly significant at P < 0.05.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: d84af6a57e1b33855ca15408443b71df313b51bb4b781ad3a6438bde39c6efe5
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1890/12-0620.1
  locator: Original Figure 4a and caption, printed page 53, visually inspected, with
    Results on page 51
  summary: Aboveground production increased at each site in all three water years,
    with reported P < 0.05. The separate belowground results are more variable. Graphs
    preserve parallel CO2 and aboveground-production responses without a causal arrow
    between them or a net-carbon-storage conclusion.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: 36d4207e7c734d81ed202e3f2c567a2378d8d29877463c7d5f860b9f38caad0e
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Isolated complete-corpus proof and closed-schema projections
  summary: Three target concepts change only in causal_graphs. All 3216 other complete
    concepts and all other target fields are identical. Six candidate and strict-record
    checks passed. Each candidate has four nodes and three cited edges.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: 51688db792f687e18f227e959bae04b327492643a936c4660897545f4a532f00
- evidence_id: E7
  kind: validation
  reference: reviews/structured
  locator: Exact-target search including hidden and ignored review files
  summary: All 2477 maintained structured-review files were examined for these target
    IDs. Nine references were contextual; none targeted these three records. This
    finding is restricted to the maintained review tree and does not establish absence
    from literature or external issues.
  accessed_at: '2026-12-11T14:17:38Z'
  support: supports
  snapshot_sha256: c0ba91baad2a20c5c6d3405a7c53144aa7fc6e19c9ad12fa8d7dcdf067fe06e5
findings:
- finding_id: F1
  issue_key: rangeland-field-context-compost-response-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Three compatible field-context records lack scoped compost-response graphs
  description: Add a field-context edge and separate measured soil-CO2 and aboveground-production
    response edges to each target. These are three habitat views of one study, not
    three independent replications. Retain the two-site, three-block-per-site design
    and the endpoint-specific statistical limits.
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_area.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Native overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; graph absence
    alone is not a schema defect.
- finding_id: F2
  issue_key: agricultural-ecosystem-native-definition-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Agricultural ecosystem lacks an explicit native definition
  description: The generated record and its ontology_terms row have no definition.
    The maintained pasture subclass and anthropised-ecosystem parent support the bounded
    livestock-managed field example, but a graph addition does not supply or resolve
    the broader class definition. Research a definition through the authoritative
    ontology/input workflow without inventing text or editing generated YAML.
  target_ids:
  - ENVO:00000077
  field_paths:
  - definition
  - definition_source
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native ontology definition input
  evidence_ids:
  - E1
  rule_id: .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: Confirmed semantic-completeness gap, not a closed-schema validation
    failure or a reason to conflate ecosystem and soil identities.
checks:
- check_id: C1
  name: candidate-schema ENVO:00000266
  command: just validate-causal .temp/soil-causal-20261210/rangeland-field-drafts/pasture.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: Terminal exit 0; log SHA256 fa01b1d5718588470d14755e5117b55b42cd86a5830fc7f89313b4d8954826c6
- check_id: C2
  name: baseline-strict ENVO:00000266
  command: just validate-strict data/habitats/terrestrial/pasture.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000266
  summary: Terminal exit 0; log SHA256 867472a3d79d75dfd2343335099a8a9b2ff534ec8ba9f71f7b8fc50f2041abdf
- check_id: C3
  name: candidate-schema ENVO:00000106
  command: just validate-causal .temp/soil-causal-20261210/rangeland-field-drafts/grassland_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000106
  summary: Terminal exit 0; log SHA256 a8c63313f4c0d1b350307f3e02c778fdb15d592e70b6da02e246d561e03b3d04
- check_id: C4
  name: baseline-strict ENVO:00000106
  command: just validate-strict data/habitats/terrestrial/grassland_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000106
  summary: Terminal exit 0; log SHA256 c640fe9c4b670c93ad67aad304c0c6803660557e030c0c6025e6c2d2720174ab
- check_id: C5
  name: candidate-schema ENVO:00000077
  command: just validate-causal .temp/soil-causal-20261210/rangeland-field-drafts/agricultural_ecosystem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: Terminal exit 0; log SHA256 dfc939bf3a1c04408621f8c08d63d7025ddc6faa8b9dcef823bc4cc5ea8ad998
- check_id: C6
  name: baseline-strict ENVO:00000077
  command: just validate-strict data/habitats/terrestrial/agricultural_ecosystem.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: Terminal exit 0; log SHA256 503f9ef24ce7837280ccbeef7132a340522cf14649a92a94a32e3ffd363c3ab7
- check_id: C7
  name: Three-owner complete native projection proof
  command: uv run python .temp/soil-causal-20261210/prove_rangeland_field_graphs.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  summary: Observed terminal exit 0; graph-only changes in three owners, all 3216
    other complete concepts unchanged.
- check_id: C8
  name: Actual application and publication gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  summary: Private preparation only. Actual events/history, forced canaries, regeneration,
    applied checks and linked scientific assessment remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Distinct ecosystem and area identities
  outcome: supported
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  evidence_ids:
  - E1
  - E2
  summary: The cattle-grazed annual grasslands fit bounded pasture, grassland-area
    and agricultural-ecosystem contexts. Pasture remains distinct from pasture soil,
    and agricultural ecosystem remains distinct from agricultural soil. No grounding,
    parent, definition or category is changed.
- assessment_id: A2
  area: provenance
  topic: Native association counts and lexical history
  outcome: supported
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  evidence_ids:
  - E1
  - E6
  summary: Preserve PREGO counts of 2, 1305 and 31 TAXON observations for pasture,
    grassland area and agricultural ecosystem, respectively. Displayed taxon subsets,
    scores and evidence channels are not independent experiments or characteristic-taxon
    assertions. Historical review notes do not override current one-source ownership.
- assessment_id: A3
  area: graph
  topic: Parallel measured field responses
  outcome: supported
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: Compost treatment supports separate increases in growing-season total soil
    CO2 efflux and aboveground production. Preserve the statistical endpoint distinction
    and avoid microbial-only, mediation, priming, belowground-generalization and net-carbon-storage
    claims.
- assessment_id: A4
  area: evidence
  topic: Shared study and actual experimental units
  outcome: supported
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  evidence_ids:
  - E2
  - E6
  summary: Each site had three randomized complete blocks. Flux collars and harvest
    areas are subsamples. The three owner graphs reuse one study and do not establish
    different treatment responses among database labels.
actions:
- action_id: A1
  description: Apply three graph-only additions after reassessing the actual later
    base.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000266
  - ENVO:00000106
  - ENVO:00000077
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_area.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove all three candidates on the actual post-batch base.
  - Append three actual ADD_CAUSAL_GRAPH events and three append-only histories.
  - Inspect three forced canaries and preserve every other native field.
  - Retain shared-study provenance, field replication and endpoint-specific limitations.
  - Pass causal, strict, evidence, history, reproduction, site and full-QC gates;
    save a linked applied assessment.
- action_id: A2
  description: Investigate and resolve the agricultural-ecosystem definition through
    authoritative inputs.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000077
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native ontology definition input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check an authoritative ontology source for a class-appropriate definition and
    provenance.
  - Use the supported native ontology/definition-input workflow, not a direct generated-record
    edit.
  - Keep the graph assessment partial until its independent definition follow-up is
    explicitly resolved or dispositioned.
limitations:
- Private partial batch. These three graphs are outside the frozen thirty-owner application
  and twenty-eight-review save plan. No maintained edit, actual event/history or completion
  credit is claimed.
- Same-agent assessment, not independent peer review.
- All three whole maintained records and native input rows were read. The selected
  original field Methods, Results, and Figures 1, 2 and 4 were inspected; raw data
  and supplementary model analyses were not reanalyzed.
- Habitat assignments are bounded interpretations of the actual cattle-grazed annual-grassland
  setting. They do not claim all subtypes respond similarly or identify the original
  PREGO samples.
- The paper reports total soil respiration. Microbial versus root contributions and
  compost versus native-soil carbon were not directly partitioned for these graph
  endpoints.
- Higher plant production and soil CO2 efflux are parallel responses, not a demonstrated
  causal sequence. Soil moisture correlations do not establish mediation.
- Annual integrated soil CO2 contrasts differ from the growing-season response and
  were not significant in every year. No uniform annual P < 0.05 claim is made.
- The agricultural-ecosystem definition is absent in the native slice and record.
  No replacement definition is invented. A broader semantic assessment remains incomplete.
- NCBITaxon:1298859 in grassland area and NCBITaxon:36987 in agricultural ecosystem
  lack display labels. Their current taxonomic identities were not freshly resolved
  and no repair is claimed.
- Some inherited exact-synonym scopes warrant an authoritative source check. The flat
  native synonym list does not resolve that question, so no confirmed synonym-error
  finding or correction is asserted.
- The licensed original PDF and rendered inspection pages remain local and unregistered.
  They are not reported shared. The separately restricted Eichorst, Romani and Nuccio
  sources remain local without upload retries.
- An ignored-inclusive maintained review-tree search found no exact-target assessments
  for these three owners. This does not establish absence of external issues or literature.
- The clean-baseline full quality gate remains active; actual application checks are
  pending.
links:
- https://doi.org/10.1890/12-0620.1
- https://pubmed.ncbi.nlm.nih.gov/23495635/
```
