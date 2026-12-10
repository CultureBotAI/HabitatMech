# Peatland: genomic evidence scope, methane-oxidizer attribution and ecosystem parent

- Review: 20261210T124736Z-peatland-causal-and-parent-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T12:46:29Z
- Finished UTC: 2026-12-10T12:47:36Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three major findings require replacing unsupported ecological/expressional claims and excluding the peat-soil context parent. All four protein identities are supported. A private two-graph/twelve-edge replacement validates but has not been applied.

## Scope And Provenance

Whole maintained peatland overlay and generated owner, contributing source/ontology context, exact four protein identities and relevant primary evidence inspected.

Selection: Existing peatland graph encountered in the soil-priority causal curation goal.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4f349e2731d01843147ba2b9bf3671cd8f5d31e8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000044 | data/habitats/terrestrial/peatland.yaml | generated | peatland |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current owner strict validation | passed | True | ENVO:00000044 | One file scanned; zero error rows. Structural validity does not resolve scientific findings. |
| Private replacement overlay schema | passed | False | ENVO:00000044 | Private two-graph/twelve-edge replacement passes LinkML validation; not applied. |
| Private replacement graph integrity | passed | False | ENVO:00000044 | One private overlay with two graphs validated against the live owner. |
| Final full offline quality gates | unavailable | True | ENVO:00000044 | No full-QC pass exists for the current science batches. The older runs were interrupted; pending retained-base publication approval is a known prerequisite. Final curation and assessment remain pending. |

## Scientific And Domain Assessments

### Ecosystem owner and source units

identity: supported. Targets: ENVO:00000044.

The exact peatland ecosystem identity and source attestations were inspected; native close source mappings are preserved, and no sample medium replaces habitat identity.

### Edge-level evidence strength

graph: concern. Targets: ENVO:00000044.

Genomic, culture, tracer and community-association evidence are conflated in the existing five-edge chain.

### Strictly broader parent contributions

grounding: concern. Targets: ENVO:00000044.

Two exact GOLD paths contribute the peat-soil context parent independently; both require exclusions while the ontology superclass remains.

### Exact protein identity retention

provenance: supported. Targets: ENVO:00000044.

All four exact protein identities are verified and preserved in separate scoped draft nodes.

### Inherited-review disposition

provenance: supported. Targets: ENVO:00000044.

The bog/fen reviews have distinct targets and issue1398 findings; retain them as unresolved context without claiming they assess this graph.

## Findings

### F1: Genome predictions are represented as protein expression and ecological selection

major / open / confirmed; issue key: peatland-genome-prediction-expression-overclaim.

Separate exact genomic encoding from the isolate phenotype. Preserve all four verified protein examples, distinguish AtpA from the AtpC/K inference, retain unresolved MtrE function, and correct the journal attribution.

### F2: Methylocella is incorrectly included in a pmoA-expressing selected guild

major / open / confirmed; issue key: peatland-methylocella-pmoa-and-selection-overclaim.

Replace the overscoped methane-flux-to-guild chain with measured isotope carbon transfer and explicit study scope. Methylocella presence does not establish pmoA expression; the current negative claim about full-length protein availability is not justified by a bounded literature study.

### F3: Peat soil is asserted as a superclass of a wetland ecosystem

major / open / confirmed; issue key: peatland-ecosystem-has-material-parent.

Exclude the two exact GOLD source-path parent contributions through the maintained table, preserving the independent wetland-ecosystem ontology superclass, all source assertions and native review status.

## Recommended Actions And Acceptance Checks

### R1

Revise the authoritative peatland overlay, retain exact protein identities, exclude two guarded GOLD context parents, append native history and regenerate through an inspected forced canary.

- All four protein accessions, strain/locus identity, sequence length and CRC64 retained with accurate evidence scope.
- Culture and isotope measurements remain distinct from genomic predictions and ecological selection.
- Only the two exact GOLD parent contributions are excluded; source counts/units, taxa and native statuses remain unchanged.
- Native schemas, graph integrity, canary, reproduction, history, ontology correspondence, generated site and full QC pass before final scientific completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/peatland.yaml; Whole overlay and generated data/habitats/terrestrial/peatland.yaml, including all source attestations, taxa and history | supports | Five edges form a generalized ecological chain. A composite protein node and expression edge assert stronger evidence than the cited genome study. The methanotroph node includes Methylocella in a pmoA-expressing guild. The generated owner has both wetland-ecosystem and peat-soil parents. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00000044, ENVO:00005774 and ENVO:01001209; exact GOLD rows; native ingest_gold source-parent resolution | supports | The pinned ontology defines peatland as a wetland ecosystem, not soil material. Native source resolution confirms that GOLD.cdd860b392 is Soil &gt; Peat &gt; Bog and GOLD.3839b46c20 is Soil &gt; Peat &gt; Mire; both resolve to peatland and independently contribute peat soil as a source-path parent. The 31 ORGANISM Bog assertion and omitted zero Mire count are distinct from PREGO 1419 TAXON assertions. MIxS local peatland versus medium peat soil corroborates different roles; separate biosample counts of 94 and 251 are not substituted for organism assertions. |
| E3 | https://doi.org/10.1099/mic.0.000117; Brauer et al. 2015, Microbiology; full publisher Methods and Results/Discussion obtained through CBORG Tavily | supports | Genome sequencing, annotation and sequence comparison support predicted proteins, not the graph's combined expression, survival mediation or field-selection assertions. AtpC/K supplies the ion-coupling motif inference, whereas the existing exact AtpA example is another subunit. MtrE sodium/proton/no-pump alternatives remain explicitly unresolved. The current PLoS One journal attribution is incorrect. The raw provider response was validated and registered locally, with Drive publication pending; rejected direct PDF/HTML attempts are not represented as acquired originals. |
| E4 | https://doi.org/10.1099/ijs.0.021782-0; Brauer et al. 2011, full publisher Methods/Results through Tavily; original Figure 2 GIF visually inspected | supports | The McLean-bog isolate produces methane with H2/CO2 in supplemented low-ionic-strength medium; physiological assays were triplicate. The NaCl series lowers methanogenesis-derived growth and the one-week methane endpoint. Original Figure 2 remains nonzero at 50 mM despite stronger abstract wording. Encode direction only, distinguish the growth proxy from independent biomass, and do not isolate sodium from chloride/osmotic effects. |
| E5 | https://doi.org/10.1111/j.1462-2920.2007.01466.x; Chen et al. 2008 original licensed Wiley TDM PDF; Methods, Table 1, Results/Discussion and visually inspected Figure 2 | supports | The paper explicitly states that Methylocella lacks particulate methane monooxygenase. A seven-day 15 C 13CH4 incubation supports methane-carbon recovery in microbial PLFA. For Sphagnum, three laboratory subsamples came from one field core at 10-15 cm; they are not three field replicates. Gene transcripts and community composition are distinct endpoints and do not prove methane-flux-driven guild selection. |
| E6 | https://rest.uniprot.org/uniprotkb/A7I5F0.json; Exact active JSON responses for A7I5F0, A7I822, A7IAU8 and A7I5T0, retrieved 2026-12-10 | supports | All four existing accessions, strain taxon NCBITaxon:456442, loci, lengths and CRC64 values match their original responses. Their identities are supported and must be retained; genomic annotation does not demonstrate expression or experimental causal mediation. All four source responses were registered locally with Drive publication pending. |
| E7 | reviews/structured/20261011T225610Z-bog/review.yaml; Actual targets, findings and dispositions in this review and reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml | supports | The ignored-inclusive search hits are context references to peatland. Their reviewed targets are different aquatic GOLD bog/fen records, with mapping-endpoint findings in issue1398. This peatland graph/parent audit neither supersedes those observations nor closes their issue. |
| E8 | https://pubmed.ncbi.nlm.nih.gov/19719661/; Exact CBORG Valency metadata and PubMed abstract; attempted full-text access | supports | Dedysh 2003 identity is verified. Its abstract reports observed methanotroph population counts, not a methane-selection intervention. Full text was unavailable through the attempted legal routes and was not fully assessed; this limitation does not justify a global absence claim. |

## Limits And Additional Notes

- Partial same-agent assessment, not final scientific completion. No maintained peatland scientific input changed in this audit.
- Primary publisher text was accessed through retained CBORG responses where direct retrieval failed; selected sources are locally durable with Drive publication pending, not reported as shared.
- Dedysh 2003 full text was unavailable; absence is limited to the attempted routes.
- Three Chen laboratory subsamples from one Sphagnum field core do not establish independent field replication or a vegetation treatment effect.
- The current corpus has uncompleted full-QC and retained review-base publication prerequisites.
- The negative statement about global full-length protein availability is not retained; no exhaustive all-database absence claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T124736Z-peatland-causal-and-parent-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Peatland: genomic evidence scope, methane-oxidizer attribution and ecosystem
  parent'
started_at: '2026-12-10T12:46:29Z'
finished_at: '2026-12-10T12:47:36Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source and edge assessment by the curation agent; no
    independent endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Three major findings require replacing unsupported ecological/expressional
  claims and excluding the peat-soil context parent. All four protein identities are
  supported. A private two-graph/twelve-edge replacement validates but has not been
  applied.
source:
  git_revision: 4f349e2731d01843147ba2b9bf3671cd8f5d31e8
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/peatland.yaml
    sha256: f7051722119c38ebba8dcc8dcfb912f38a5629c60a40522381a3ae1226807771
    role: context
  - path: curation/decisions.tsv
    sha256: d63a8439c9997c2d8352c1e663d4a05191d404d0dfeff5119aa580e0364c9dd3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: e64ad8cb40acda985b7eec499dedd4d5017dc9b269c555eb50cd35322518f35e
    role: context
  - path: curation/term_requests.tsv
    sha256: 4625b92e89c041c0f467e328567f7bcc53f4637b5938ee796abcec362da01cae
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/peatland.yaml
    sha256: 96c96c9f4e22c4d95209a543d156691090eaa52d860ba49f8828a04ba355447e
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
  - path: reviews/structured/20261011T225610Z-bog/review.yaml
    sha256: 4413a1eaa7647ee1950cc6990e97834436a3d71eda0d48a29656913a504675d8
    role: context
  - path: reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml
    sha256: 8614e8265b09596c6cb9e7c40ef19a3ea9471c5003bd42f6aec2bde13b7385e3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00000044
  path: data/habitats/terrestrial/peatland.yaml
  label: peatland
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
scope:
  description: Whole maintained peatland overlay and generated owner, contributing
    source/ontology context, exact four protein identities and relevant primary evidence
    inspected.
  selection: Existing peatland graph encountered in the soil-priority causal curation
    goal.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000044
  exclusions:
  - target: Independent biological verification of all 1419 PREGO taxon associations
    reason: The 25 emitted ranked associations and their provenance were inspected;
      association counts are not interpreted as causal mechanisms.
  - target: Dedysh 2003 full text
    reason: Only exact metadata/abstract available through attempted access routes;
      no complete source assessment claimed.
checks:
- check_id: C1
  name: Current owner strict validation
  command: just validate-strict data/habitats/terrestrial/peatland.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000044
  summary: One file scanned; zero error rows. Structural validity does not resolve
    scientific findings.
- check_id: C2
  name: Private replacement overlay schema
  command: just validate-causal .temp/soil-causal-20261210/peatland-next-drafts/peatland.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000044
  summary: Private two-graph/twelve-edge replacement passes LinkML validation; not
    applied.
- check_id: C3
  name: Private replacement graph integrity
  command: just validate-causal-all --root .temp/soil-causal-20261210/peatland-next-drafts
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00000044
  summary: One private overlay with two graphs validated against the live owner.
- check_id: C4
  name: Final full offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000044
  summary: No full-QC pass exists for the current science batches. The older runs
    were interrupted; pending retained-base publication approval is a known prerequisite.
    Final curation and assessment remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/peatland.yaml
  locator: Whole overlay and generated data/habitats/terrestrial/peatland.yaml, including
    all source attestations, taxa and history
  summary: Five edges form a generalized ecological chain. A composite protein node
    and expression edge assert stronger evidence than the cited genome study. The
    methanotroph node includes Methylocella in a pmoA-expressing guild. The generated
    owner has both wetland-ecosystem and peat-soil parents.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000044, ENVO:00005774 and ENVO:01001209; exact GOLD rows; native
    ingest_gold source-parent resolution
  summary: The pinned ontology defines peatland as a wetland ecosystem, not soil material.
    Native source resolution confirms that GOLD.cdd860b392 is Soil > Peat > Bog and
    GOLD.3839b46c20 is Soil > Peat > Mire; both resolve to peatland and independently
    contribute peat soil as a source-path parent. The 31 ORGANISM Bog assertion and
    omitted zero Mire count are distinct from PREGO 1419 TAXON assertions. MIxS local
    peatland versus medium peat soil corroborates different roles; separate biosample
    counts of 94 and 251 are not substituted for organism assertions.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1099/mic.0.000117
  locator: Brauer et al. 2015, Microbiology; full publisher Methods and Results/Discussion
    obtained through CBORG Tavily
  summary: Genome sequencing, annotation and sequence comparison support predicted
    proteins, not the graph's combined expression, survival mediation or field-selection
    assertions. AtpC/K supplies the ion-coupling motif inference, whereas the existing
    exact AtpA example is another subunit. MtrE sodium/proton/no-pump alternatives
    remain explicitly unresolved. The current PLoS One journal attribution is incorrect.
    The raw provider response was validated and registered locally, with Drive publication
    pending; rejected direct PDF/HTML attempts are not represented as acquired originals.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
  snapshot_sha256: 0606be90d8f79e8bd5b695aba2f7cb169de02b492087ea36405007ba724df227
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1099/ijs.0.021782-0
  locator: Brauer et al. 2011, full publisher Methods/Results through Tavily; original
    Figure 2 GIF visually inspected
  summary: The McLean-bog isolate produces methane with H2/CO2 in supplemented low-ionic-strength
    medium; physiological assays were triplicate. The NaCl series lowers methanogenesis-derived
    growth and the one-week methane endpoint. Original Figure 2 remains nonzero at
    50 mM despite stronger abstract wording. Encode direction only, distinguish the
    growth proxy from independent biomass, and do not isolate sodium from chloride/osmotic
    effects.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
  snapshot_sha256: 07e016df2c073dcf939221f3a44e2c79a31adc4821d0f2f17e7c55f644fc21f4
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2007.01466.x
  locator: Chen et al. 2008 original licensed Wiley TDM PDF; Methods, Table 1, Results/Discussion
    and visually inspected Figure 2
  summary: The paper explicitly states that Methylocella lacks particulate methane
    monooxygenase. A seven-day 15 C 13CH4 incubation supports methane-carbon recovery
    in microbial PLFA. For Sphagnum, three laboratory subsamples came from one field
    core at 10-15 cm; they are not three field replicates. Gene transcripts and community
    composition are distinct endpoints and do not prove methane-flux-driven guild
    selection.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
  snapshot_sha256: 59e2f01b7ec1814819d7eae6dd2e302ef3affd7251b4cf3ccb317ba5f234c816
- evidence_id: E6
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/A7I5F0.json
  locator: Exact active JSON responses for A7I5F0, A7I822, A7IAU8 and A7I5T0, retrieved
    2026-12-10
  summary: All four existing accessions, strain taxon NCBITaxon:456442, loci, lengths
    and CRC64 values match their original responses. Their identities are supported
    and must be retained; genomic annotation does not demonstrate expression or experimental
    causal mediation. All four source responses were registered locally with Drive
    publication pending.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: reviews/structured/20261011T225610Z-bog/review.yaml
  locator: Actual targets, findings and dispositions in this review and reviews/structured/20261012T015137Z-fen__a3c5fc09/review.yaml
  summary: The ignored-inclusive search hits are context references to peatland. Their
    reviewed targets are different aquatic GOLD bog/fen records, with mapping-endpoint
    findings in issue1398. This peatland graph/parent audit neither supersedes those
    observations nor closes their issue.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
- evidence_id: E8
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/19719661/
  locator: Exact CBORG Valency metadata and PubMed abstract; attempted full-text access
  summary: Dedysh 2003 identity is verified. Its abstract reports observed methanotroph
    population counts, not a methane-selection intervention. Full text was unavailable
    through the attempted legal routes and was not fully assessed; this limitation
    does not justify a global absence claim.
  accessed_at: '2026-12-10T12:47:36Z'
  support: supports
  snapshot_sha256: bb3b474ecd89ffc22cd2a8771ba16387e78dd9f4da49a5c49b14d453169a99ae
assessments:
- assessment_id: A1
  area: identity
  topic: Ecosystem owner and source units
  outcome: supported
  summary: The exact peatland ecosystem identity and source attestations were inspected;
    native close source mappings are preserved, and no sample medium replaces habitat
    identity.
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E2
- assessment_id: A2
  area: graph
  topic: Edge-level evidence strength
  outcome: concern
  summary: Genomic, culture, tracer and community-association evidence are conflated
    in the existing five-edge chain.
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E3
  - E4
  - E5
  - E8
- assessment_id: A3
  area: grounding
  topic: Strictly broader parent contributions
  outcome: concern
  summary: Two exact GOLD paths contribute the peat-soil context parent independently;
    both require exclusions while the ontology superclass remains.
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E2
- assessment_id: A4
  area: provenance
  topic: Exact protein identity retention
  outcome: supported
  summary: All four exact protein identities are verified and preserved in separate
    scoped draft nodes.
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E6
- assessment_id: A5
  area: provenance
  topic: Inherited-review disposition
  outcome: supported
  summary: The bog/fen reviews have distinct targets and issue1398 findings; retain
    them as unresolved context without claiming they assess this graph.
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E7
findings:
- finding_id: F1
  issue_key: peatland-genome-prediction-expression-overclaim
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Genome predictions are represented as protein expression and ecological selection
  description: Separate exact genomic encoding from the isolate phenotype. Preserve
    all four verified protein examples, distinguish AtpA from the AtpC/K inference,
    retain unresolved MtrE function, and correct the journal attribution.
  target_ids:
  - ENVO:00000044
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2390
- finding_id: F2
  issue_key: peatland-methylocella-pmoa-and-selection-overclaim
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Methylocella is incorrectly included in a pmoA-expressing selected guild
  description: Replace the overscoped methane-flux-to-guild chain with measured isotope
    carbon transfer and explicit study scope. Methylocella presence does not establish
    pmoA expression; the current negative claim about full-length protein availability
    is not justified by a bounded literature study.
  target_ids:
  - ENVO:00000044
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2390
- finding_id: F3
  issue_key: peatland-ecosystem-has-material-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Peat soil is asserted as a superclass of a wetland ecosystem
  description: Exclude the two exact GOLD source-path parent contributions through
    the maintained table, preserving the independent wetland-ecosystem ontology superclass,
    all source assertions and native review status.
  target_ids:
  - ENVO:00000044
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2390
actions:
- action_id: R1
  description: Revise the authoritative peatland overlay, retain exact protein identities,
    exclude two guarded GOLD context parents, append native history and regenerate
    through an inspected forced canary.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:00000044
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Authoritative mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Per-source identity decisions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source harmonization and parent contributions
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - All four protein accessions, strain/locus identity, sequence length and CRC64
    retained with accurate evidence scope.
  - Culture and isotope measurements remain distinct from genomic predictions and
    ecological selection.
  - Only the two exact GOLD parent contributions are excluded; source counts/units,
    taxa and native statuses remain unchanged.
  - Native schemas, graph integrity, canary, reproduction, history, ontology correspondence,
    generated site and full QC pass before final scientific completion.
limitations:
- Partial same-agent assessment, not final scientific completion. No maintained peatland
  scientific input changed in this audit.
- Primary publisher text was accessed through retained CBORG responses where direct
  retrieval failed; selected sources are locally durable with Drive publication pending,
  not reported as shared.
- Dedysh 2003 full text was unavailable; absence is limited to the attempted routes.
- Three Chen laboratory subsamples from one Sphagnum field core do not establish independent
  field replication or a vegetation treatment effect.
- The current corpus has uncompleted full-QC and retained review-base publication
  prerequisites.
- The negative statement about global full-length protein availability is not retained;
  no exhaustive all-database absence claim is made.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2390
- https://github.com/CultureBotAI/HabitatMech/issues/1398
```
