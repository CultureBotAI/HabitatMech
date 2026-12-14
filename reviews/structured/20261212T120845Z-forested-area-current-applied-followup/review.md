# Forested area: scoped cellulose tracing and deadwood measurements

- Review: 20261212T120845Z-forested-area-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T12:06:48.547484Z
- Finished UTC: 2026-12-12T12:08:45.270544Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two current graphs preserve sixteen supported, scoped context, tracer, transcript and gas-assay edges. All four earlier findings are resolved locally: the soil-path source no longer feeds the area, and unsupported broad causal chains are explicitly retired. Current full QC and native review persistence remain pending.

## Scope And Provenance

Whole current canonical forested-area record, eighteen nodes and sixteen edges in two graphs, exact native source ownership, history and all four predecessor findings.

Selection: Soil-priority graph-bearing owner whose graph and source integration changed after its saved audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000111 | data/habitats/terrestrial/forested_area.yaml | generated | forested area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | ENVO:00000111 | Observed terminal session 75364 exit 0; log SHA256 4a221aa86064fe75523d03e2c7a8c8e3b7bd63ff7e9693ae4e0c762f0d52fcd0. |
| Current overlay | passed | True | ENVO:00000111 | Observed terminal session 85037 exit 0; log SHA256 87dbbfb96ca4db31a729c57d235c98dc51ab12b4218d9627add98dbc8bf3a6f4. |
| Native current and historical comparison | passed | True | ENVO:00000111 | Observed terminal session 83524 exit 0; log SHA256 5b5b5bee3f24ea84edf9ab22616f62624cb6e25e552c3480f78044496a9f1b28. |
| Complete current quality gate | unavailable | True | ENVO:00000111 | Actual session 32292 remains live at frozen commit 98f7b6. Full-gate completion and native review publication are not claimed. |

## Scientific And Domain Assessments

### Area identity and source-split hierarchy

identity: supported. Targets: ENVO:00000111.

The canonical area retains the broader woodland-area parent. The GOLD Soil &gt; Forest path now denotes forest soil; its old soil-parent exclusion is retired because soil is a legitimate material superclass there. Current source ownership supersedes the earlier proposed exclusion-only repair.

### Source counts, taxa and native status

provenance: supported. Targets: ENVO:00000111.

Both remaining source concepts have ITEM decisions, supporting REVIEWED status. Counts retain STRAIN/TAXON units; PREGO direct assertions differ from its taxon count. Two capped twenty-five-row taxon sets produce fifty current entries. Four BacDive entries retain PREGO corroboration, which does not mean they occur in the displayed PREGO top twenty-five. The blank PREGO label for NCBITaxon:39946 remains explicit.

### Measured cellulose-carbon endpoints

graph: supported. Targets: ENVO:00000111.

Litter and organic soil are separately pooled components, not randomized field treatments. Tracer-derived carbon is measured in CO2 and fungal/bacterial heavy DNA. No unamended incubation comparison establishes cellulose-caused proliferation; cross-feeding and pre-existing heavy DNA limit direct-degrader attribution. Day 22 is excluded from taxonomic sequencing, not from the reported bulk DNA measurements.

### Correct denominator for tracer fractions

quantity: supported. Targets: ENVO:00000111.

At day 22, labelled carbon accounts for 31% and 61% of measured CO2 in litter and organic soil, respectively. The fungal heavy-DNA fractions are 20 plus or minus 1% and 84 plus or minus 2%; bacterial fractions are 32 plus or minus 3% and 17 plus or minus 5%. These have separate DNA-pool denominators and are neither fractions of cellulose decomposed nor guild biomass shares.

### Deadwood RNA and community process measurements

graph: supported. Targets: ENVO:00000111.

The deadwood graph reports a sampled community and measured transcription, not catalytic protein effects. The 91% fungal and 7% bacterial CAZyme assignments and 642:1 lignin/cellulose transcript ratio are RNA-level observations. NifD transcription is separate from the acetylene assay; no fungal-removal, substrate-addition or nutrient intervention establishes cooperation.

### Gas assay conditions and limits

quantity: supported. Targets: ENVO:00000111.

CO2 was measured over ten minutes in a 2.2-L chamber using the final five-minute slope and adjusted to 6.2 C. Acetylene assays used 10% gas, 25.2 C, 24 hours and a factor-four conversion. The paper gives conflicting 4-cubic-centimetre, 10-cubic-centimetre and 4-mL descriptions; the current graph does not invent a reconciled sample volume or annual field rate.

### Retired overclaims and quotation context

evidence: supported. Targets: ENVO:00000111.

The unsupported combined nitrogen/phosphorus endpoint is removed with explicit history. Old canopy and root-carbon claims are retired without declaring them false. The current citation explanations contain no quotations; removing prior quote exceptions is not a full scientific or repository-wide quote-gate certificate.

### Scoped resolutions and remaining gates

completeness: unknown. Targets: ENVO:00000111.

All four previous findings are resolved in inspected local bytes. This does not complete forest biology, validate every upstream association or establish exact protein coverage. Current full QC and native review persistence remain pending.

## Findings

### F1: A GOLD context path makes soil a superclass of forested area

major / resolved / confirmed; issue key: forested-area-material-parent.

The current area has only woodland-area ancestry. Native grounding moved GOLD.d7f0578b0b to forest soil, with hash-guarded retirement of the stale area-era exclusion. The area no longer receives a soil material superclass. Source assertions moved with their source identity rather than remaining conflated.

Disposition: The current area has only woodland-area ancestry. Native grounding moved GOLD.d7f0578b0b to forest soil, with hash-guarded retirement of the stale area-era exclusion. The area no longer receives a soil material superclass. Source assertions moved with their source identity rather than remaining conflated. Local scoped disposition only; full gates and external issue disposition remain pending.

### F2: Cellulose tracing is generalized to lignocellulose selection and direct decomposition

major / resolved / confirmed; issue key: forested-area-cellulose-tracing-overclaim.

The current cellulose graph names the actual tracer, pooled litter/organic-horizon materials, incubation conditions, replication and separate CO2/DNA endpoints. It explicitly limits cross-feeding and heavy-DNA attribution and makes no lignin or unamended-control proliferation claim.

Disposition: The current cellulose graph names the actual tracer, pooled litter/organic-horizon materials, incubation conditions, replication and separate CO2/DNA endpoints. It explicitly limits cross-feeding and heavy-DNA attribution and makes no lignin or unamended-control proliferation claim. Local scoped disposition only; full gates and external issue disposition remain pending.

### F3: Observational nitrogen profiles are extended to causal nitrogen and phosphorus mobilization

major / resolved / confirmed; issue key: forested-area-nutrient-profile-overclaim.

The unsupported nitrogen/phosphorus mobilization endpoint and its incoming edges are explicitly retired. Lindahl observational profiles are no longer used as causal evidence in the current graph. The distinct deadwood nitrogenase transcript and acetylene assay are not substituted for a phosphorus or isolated nitrogen-transfer mechanism.

Disposition: The unsupported nitrogen/phosphorus mobilization endpoint and its incoming edges are explicitly retired. Lindahl observational profiles are no longer used as causal evidence in the current graph. The distinct deadwood nitrogenase transcript and acetylene assay are not substituted for a phosphorus or isolated nitrogen-transfer mechanism. Local scoped disposition only; full gates and external issue disposition remain pending.

### F4: Deadwood transcript and community assays are extended to an isolated fungal-bacterial causal chain

major / resolved / confirmed; issue key: forested-area-deadwood-cooperation-overclaim.

The deadwood graph separates functional transcript annotation from whole-community gas measurements. No isolated fungal-bacterial causal chain, protein-specific catalytic rate or age/pH intervention is asserted. Observational design and conflicting sample-volume descriptions are explicit.

Disposition: The deadwood graph separates functional transcript annotation from whole-community gas measurements. No isolated fungal-bacterial causal chain, protein-specific catalytic rate or age/pH intervention is asserted. Observational design and conflicting sample-volume descriptions are explicit. Local scoped disposition only; full gates and external issue disposition remain pending.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forested_area.yaml; Whole record, both complete graphs, all sixteen edges, fifty projected taxa and all history | supports | The current owner is an EXACT/REVIEWED area with only woodland-area ancestry. The graphs separate forest components, tracer incorporation, functional transcripts and community gas measurements. Eighteen earlier edges and thirteen unused nodes are explicitly retired in history. |
| E2 | https://doi.org/10.1111/j.1574-6941.2012.01343.x; Stursova 2012 original PDF; selected sampling, SIP and isotope/DNA Methods, Results and cross-feeding Discussion reread; original Figures 1 and 2 visually reinspected | supports | Pooled spruce litter and organic-horizon soil received 100 mg of 97 atom-percent carbon-13 cellulose per 5 g wet material. Three laboratory microcosms per material/time were incubated at 11 C. The study measures labelled CO2 and heavy DNA, not an isolated lignin effect or universal direct-degrader activity. |
| E3 | https://doi.org/10.1128/mSystems.01078-20; Tlaskal 2021 original JATS, verified PMID 33436515/PMC7901482; site, design, chemistry/gas assays, metatranscriptomics and statistics Methods plus selected Results reread | supports | Ten beech logs in one mixed forest supplied RNA and gas assays; fifteen additional logs expanded the metagenome annotation source. Functional RNA fractions, model-adjusted CO2 measurements and acetylene-reduction estimates are different endpoints. Log age and pH are observational; the study does not isolate fungal opening of wood to bacteria. |
| E4 | .temp/soil-causal-20261210/forested-area-current-native-rows-98f7b6.json; Exact decisions, native input retirement, source hierarchy, ontology rows and PREGO summary | supports | GOLD.d7f0578b0b now grounds to forest soil. Its old area-era soil-parent exclusion is hash-retired. Canonical forested area retains the independently reviewed BacDive and PREGO sources, with 420 STRAIN and 2798 TAXON assertions kept separate. |
| E5 | .temp/soil-causal-20261210/forested-area-current-extra-source-rows-98f7b6.json; All twenty-five committed BacDive forest taxa and exact GOLD organism/BioSample/triad rows | supports | BacDive pool size is 336, with twenty-five committed ranked rows. PREGO has twenty-five committed rows from a 2798-taxon summary and 2831 direct assertions. The old 433 GOLD organism assertions, later 591 BioSamples and 567 triad samples are distinct counts and now concern the forest-soil source owner. |
| E6 | .temp/soil-causal-20261210/forested-area-current-bridge-98f7b6.json; Complete native 3218-record construction, target projection and historical field comparison | supports | The current target is byte-identical to native generation. Only graphs, history, parent, source attestations and synonyms changed since the exact prior base. All fifty projected taxa remain unchanged. |
| E7 | reviews/structured/20261210T140517Z-forested-area-causal-and-parent-audit/review.yaml; Whole prior review, findings F1-F4, source-access limits and remaining unassessed claims | supports | Earlier cellulose, nutrient-profile and deadwood interpretations were too broad. The prior Lindahl analysis and unassessed canopy/root-carbon evidence remain historical context, not reinstated current support. |
| E8 | .temp/soil-causal-20261210/forested-area-current-retirement-and-quote-audit.json; Explicit graph retirements and bounded current quotation-ledger inspection | supports | All eighteen retired edge IDs and thirteen node IDs occur in native history. Sixteen current evidence items have no snippet. A gitignore-independent search finds no matching forested_area or owner-ID row in the current known-findings ledger. This does not establish a global quote-gate pass. |
| E9 | https://github.com/CultureBotAI/HabitatMech/issues/2284; Current open issue body read | supports | The global quotation issue remains open. Its guidance distinguishes citation explanations without quotes from validated quotations. This record follow-up neither closes that issue nor claims all repository quote findings are repaired. |

## Limits And Additional Notes

- Partial same-agent follow-up. Full current QC remains running; this private native-valid draft is unsaved and earns no completed-enrichment credit.
- Selected Stursova Methods, Results and Discussion plus original Figures 1 and 2 were reinspected. Selected Tlaskal original Methods and Results were reread. Earlier complete-source assessments are reused; no new raw-data reanalysis is claimed.
- Pooled field material and laboratory replication limit field generalization. Tracer assimilation does not establish every direct cellulose degrader, and separate RNA and gas assays do not establish protein-specific causal mediation.
- The earlier Lindahl source interpretation remains historical because its overscoped endpoint was removed. Retired canopy, root-exudate and root-carbon mechanisms remain unassessed rather than disproved.
- Source taxon sets are capped at twenty-five each. The 336 and 2798 pool counts and all taxa were not independently biologically verified. NCBITaxon:39946 lacks a source label; no unsupported relabeling or deletion was made.
- No fresh typed-ontology lookup was performed for the unchanged forest/wood synonyms. This review does not independently establish their ontology scope or solve the global synonym-extraction issue.
- The current known-quote ledger was searched including ignored files, but the complete quote gate was not rerun in this follow-up. The global #2284 issue remains open.
- The Stursova original has a retained verified shared receipt from December 10 and its local object hash matches. The retained Tlaskal registration remains locally durable with publication pending; no new transfer or retry occurred. All user-designated local-only papers remain local.
- The initial native row capture missed BacDive taxon rows because their source key includes a prefix; all twenty-five exact-key rows were separately captured and read. A diagnostic search named a nonexistent scripts/qc.py; it did not run a validation gate.
- No maintained edit, saved review, commit, push, provenance tag, issue mutation, merge or change to the exact eighteen-owner application sequence occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T120845Z-forested-area-current-applied-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forested area: scoped cellulose tracing and deadwood measurements'
started_at: '2026-12-12T12:06:48.547484Z'
finished_at: '2026-12-12T12:08:45.270544Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source-by-source follow-up of the earlier scientific
    audit and implemented correction; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: 'The two current graphs preserve sixteen supported, scoped context, tracer,
  transcript and gas-assay edges. All four earlier findings are resolved locally:
  the soil-path source no longer feeds the area, and unsupported broad causal chains
  are explicitly retired. Current full QC and native review persistence remain pending.'
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/forested_area.yaml
    sha256: d75fa524c5828e23787cf0ad4c2bbaf577383350beec268264377aef1579d575
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/forested_area.yaml
    sha256: 28a625a8e4360b744f399e3febaeb2a3b6494fab794f767bf054495eec32dd92
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: references_cache/PMID_17244056.md
    sha256: ba475f26f0011f97b9037fa76ce55cc315b6779ab74e3d0d7c403366d5fc3d10
    role: context
  - path: references_cache/PMID_33436515.md
    sha256: c90b994887385c3ad856e1fbc353ea06fd73f8eeba8acc6798ac4b426a9dd364
    role: context
  - path: reviews/structured/20261210T140517Z-forested-area-causal-and-parent-audit/review.yaml
    sha256: 8ec69025f3827662642159552ba1278c9c02c66a35f3b3a91aba877e43aad49b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000111
  path: data/habitats/terrestrial/forested_area.yaml
  label: forested area
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_isolation_sources.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_source_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or graph input
scope:
  description: Whole current canonical forested-area record, eighteen nodes and sixteen
    edges in two graphs, exact native source ownership, history and all four predecessor
    findings.
  selection: Soil-priority graph-bearing owner whose graph and source integration
    changed after its saved audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000111
  exclusions:
  - target: Separate forest-soil and forest-bulk-soil owners, retired canopy/root-carbon
      claims and exhaustive taxon or protein coverage
    reason: These are contextual or unassessed mechanisms; narrowing the current graph
      does not declare them false or complete their reviews.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/forested_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000111
  summary: Observed terminal session 75364 exit 0; log SHA256 4a221aa86064fe75523d03e2c7a8c8e3b7bd63ff7e9693ae4e0c762f0d52fcd0.
- check_id: C2
  name: Current overlay
  command: just validate-causal curation/causal_graphs/forested_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000111
  summary: Observed terminal session 85037 exit 0; log SHA256 87dbbfb96ca4db31a729c57d235c98dc51ab12b4218d9627add98dbc8bf3a6f4.
- check_id: C3
  name: Native current and historical comparison
  command: uv run python .temp/soil-causal-20261210/bridge_forested_area_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000111
  summary: Observed terminal session 83524 exit 0; log SHA256 5b5b5bee3f24ea84edf9ab22616f62624cb6e25e552c3480f78044496a9f1b28.
- check_id: C4
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000111
  summary: Actual session 32292 remains live at frozen commit 98f7b6. Full-gate completion
    and native review publication are not claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forested_area.yaml
  locator: Whole record, both complete graphs, all sixteen edges, fifty projected
    taxa and all history
  summary: The current owner is an EXACT/REVIEWED area with only woodland-area ancestry.
    The graphs separate forest components, tracer incorporation, functional transcripts
    and community gas measurements. Eighteen earlier edges and thirteen unused nodes
    are explicitly retired in history.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: 28a625a8e4360b744f399e3febaeb2a3b6494fab794f767bf054495eec32dd92
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01343.x
  locator: Stursova 2012 original PDF; selected sampling, SIP and isotope/DNA Methods,
    Results and cross-feeding Discussion reread; original Figures 1 and 2 visually
    reinspected
  summary: Pooled spruce litter and organic-horizon soil received 100 mg of 97 atom-percent
    carbon-13 cellulose per 5 g wet material. Three laboratory microcosms per material/time
    were incubated at 11 C. The study measures labelled CO2 and heavy DNA, not an
    isolated lignin effect or universal direct-degrader activity.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: f23570fd4c21362f6d0574400080d2273673f53247d160f89cbef34363ada32d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/mSystems.01078-20
  locator: Tlaskal 2021 original JATS, verified PMID 33436515/PMC7901482; site, design,
    chemistry/gas assays, metatranscriptomics and statistics Methods plus selected
    Results reread
  summary: Ten beech logs in one mixed forest supplied RNA and gas assays; fifteen
    additional logs expanded the metagenome annotation source. Functional RNA fractions,
    model-adjusted CO2 measurements and acetylene-reduction estimates are different
    endpoints. Log age and pH are observational; the study does not isolate fungal
    opening of wood to bacteria.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: b142087cc0404c859438a32fe78cafbd8bbd7494fda93011a42ad663029d5f4b
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/forested-area-current-native-rows-98f7b6.json
  locator: Exact decisions, native input retirement, source hierarchy, ontology rows
    and PREGO summary
  summary: GOLD.d7f0578b0b now grounds to forest soil. Its old area-era soil-parent
    exclusion is hash-retired. Canonical forested area retains the independently reviewed
    BacDive and PREGO sources, with 420 STRAIN and 2798 TAXON assertions kept separate.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: 9d8cc9bde60bc35dc3310ac39344cd2acb734f5cf70ec62f4cd60e6290b6c4bf
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/forested-area-current-extra-source-rows-98f7b6.json
  locator: All twenty-five committed BacDive forest taxa and exact GOLD organism/BioSample/triad
    rows
  summary: BacDive pool size is 336, with twenty-five committed ranked rows. PREGO
    has twenty-five committed rows from a 2798-taxon summary and 2831 direct assertions.
    The old 433 GOLD organism assertions, later 591 BioSamples and 567 triad samples
    are distinct counts and now concern the forest-soil source owner.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: 952678bcef9ff6062e9a16ef0b770768623a409ed441b94526eac1b4bc432ab8
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/forested-area-current-bridge-98f7b6.json
  locator: Complete native 3218-record construction, target projection and historical
    field comparison
  summary: The current target is byte-identical to native generation. Only graphs,
    history, parent, source attestations and synonyms changed since the exact prior
    base. All fifty projected taxa remain unchanged.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: 8ca740ceec10a0cb5c969c52e453a9ff5030deca1288ecee9a6c40242c7df20c
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261210T140517Z-forested-area-causal-and-parent-audit/review.yaml
  locator: Whole prior review, findings F1-F4, source-access limits and remaining
    unassessed claims
  summary: Earlier cellulose, nutrient-profile and deadwood interpretations were too
    broad. The prior Lindahl analysis and unassessed canopy/root-carbon evidence remain
    historical context, not reinstated current support.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: 8ec69025f3827662642159552ba1278c9c02c66a35f3b3a91aba877e43aad49b
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/forested-area-current-retirement-and-quote-audit.json
  locator: Explicit graph retirements and bounded current quotation-ledger inspection
  summary: All eighteen retired edge IDs and thirteen node IDs occur in native history.
    Sixteen current evidence items have no snippet. A gitignore-independent search
    finds no matching forested_area or owner-ID row in the current known-findings
    ledger. This does not establish a global quote-gate pass.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
  snapshot_sha256: 21785ade39863833286878f939a7df4487a2e72d0c19a77bd640980eab078130
- evidence_id: E9
  kind: record_content
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2284
  locator: Current open issue body read
  summary: The global quotation issue remains open. Its guidance distinguishes citation
    explanations without quotes from validated quotations. This record follow-up neither
    closes that issue nor claims all repository quote findings are repaired.
  accessed_at: '2026-12-12T12:08:45.270544Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Area identity and source-split hierarchy
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  summary: The canonical area retains the broader woodland-area parent. The GOLD Soil
    > Forest path now denotes forest soil; its old soil-parent exclusion is retired
    because soil is a legitimate material superclass there. Current source ownership
    supersedes the earlier proposed exclusion-only repair.
- assessment_id: A2
  area: provenance
  topic: Source counts, taxa and native status
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  summary: Both remaining source concepts have ITEM decisions, supporting REVIEWED
    status. Counts retain STRAIN/TAXON units; PREGO direct assertions differ from
    its taxon count. Two capped twenty-five-row taxon sets produce fifty current entries.
    Four BacDive entries retain PREGO corroboration, which does not mean they occur
    in the displayed PREGO top twenty-five. The blank PREGO label for NCBITaxon:39946
    remains explicit.
- assessment_id: A3
  area: graph
  topic: Measured cellulose-carbon endpoints
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Litter and organic soil are separately pooled components, not randomized
    field treatments. Tracer-derived carbon is measured in CO2 and fungal/bacterial
    heavy DNA. No unamended incubation comparison establishes cellulose-caused proliferation;
    cross-feeding and pre-existing heavy DNA limit direct-degrader attribution. Day
    22 is excluded from taxonomic sequencing, not from the reported bulk DNA measurements.
- assessment_id: A4
  area: quantity
  topic: Correct denominator for tracer fractions
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E2
  summary: At day 22, labelled carbon accounts for 31% and 61% of measured CO2 in
    litter and organic soil, respectively. The fungal heavy-DNA fractions are 20 plus
    or minus 1% and 84 plus or minus 2%; bacterial fractions are 32 plus or minus
    3% and 17 plus or minus 5%. These have separate DNA-pool denominators and are
    neither fractions of cellulose decomposed nor guild biomass shares.
- assessment_id: A5
  area: graph
  topic: Deadwood RNA and community process measurements
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E3
  - E7
  summary: The deadwood graph reports a sampled community and measured transcription,
    not catalytic protein effects. The 91% fungal and 7% bacterial CAZyme assignments
    and 642:1 lignin/cellulose transcript ratio are RNA-level observations. NifD transcription
    is separate from the acetylene assay; no fungal-removal, substrate-addition or
    nutrient intervention establishes cooperation.
- assessment_id: A6
  area: quantity
  topic: Gas assay conditions and limits
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E3
  summary: CO2 was measured over ten minutes in a 2.2-L chamber using the final five-minute
    slope and adjusted to 6.2 C. Acetylene assays used 10% gas, 25.2 C, 24 hours and
    a factor-four conversion. The paper gives conflicting 4-cubic-centimetre, 10-cubic-centimetre
    and 4-mL descriptions; the current graph does not invent a reconciled sample volume
    or annual field rate.
- assessment_id: A7
  area: evidence
  topic: Retired overclaims and quotation context
  outcome: supported
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E1
  - E7
  - E8
  - E9
  summary: The unsupported combined nitrogen/phosphorus endpoint is removed with explicit
    history. Old canopy and root-carbon claims are retired without declaring them
    false. The current citation explanations contain no quotations; removing prior
    quote exceptions is not a full scientific or repository-wide quote-gate certificate.
- assessment_id: A8
  area: completeness
  topic: Scoped resolutions and remaining gates
  outcome: unknown
  target_ids:
  - ENVO:00000111
  evidence_ids:
  - E6
  - E7
  - E8
  summary: All four previous findings are resolved in inspected local bytes. This
    does not complete forest biology, validate every upstream association or establish
    exact protein coverage. Current full QC and native review persistence remain pending.
findings:
- finding_id: F1
  issue_key: forested-area-material-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: A GOLD context path makes soil a superclass of forested area
  description: The current area has only woodland-area ancestry. Native grounding
    moved GOLD.d7f0578b0b to forest soil, with hash-guarded retirement of the stale
    area-era exclusion. The area no longer receives a soil material superclass. Source
    assertions moved with their source identity rather than remaining conflated.
  target_ids:
  - ENVO:00000111
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-path context-parent decisions
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T140517Z-forested-area-causal-and-parent-audit
    finding_id: F1
  disposition_reason: The current area has only woodland-area ancestry. Native grounding
    moved GOLD.d7f0578b0b to forest soil, with hash-guarded retirement of the stale
    area-era exclusion. The area no longer receives a soil material superclass. Source
    assertions moved with their source identity rather than remaining conflated. Local
    scoped disposition only; full gates and external issue disposition remain pending.
- finding_id: F2
  issue_key: forested-area-cellulose-tracing-overclaim
  category: graph
  severity: major
  status: resolved
  certainty: confirmed
  title: Cellulose tracing is generalized to lignocellulose selection and direct decomposition
  description: The current cellulose graph names the actual tracer, pooled litter/organic-horizon
    materials, incubation conditions, replication and separate CO2/DNA endpoints.
    It explicitly limits cross-feeding and heavy-DNA attribution and makes no lignin
    or unamended-control proliferation claim.
  target_ids:
  - ENVO:00000111
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T140517Z-forested-area-causal-and-parent-audit
    finding_id: F2
  disposition_reason: The current cellulose graph names the actual tracer, pooled
    litter/organic-horizon materials, incubation conditions, replication and separate
    CO2/DNA endpoints. It explicitly limits cross-feeding and heavy-DNA attribution
    and makes no lignin or unamended-control proliferation claim. Local scoped disposition
    only; full gates and external issue disposition remain pending.
- finding_id: F3
  issue_key: forested-area-nutrient-profile-overclaim
  category: graph
  severity: major
  status: resolved
  certainty: confirmed
  title: Observational nitrogen profiles are extended to causal nitrogen and phosphorus
    mobilization
  description: The unsupported nitrogen/phosphorus mobilization endpoint and its incoming
    edges are explicitly retired. Lindahl observational profiles are no longer used
    as causal evidence in the current graph. The distinct deadwood nitrogenase transcript
    and acetylene assay are not substituted for a phosphorus or isolated nitrogen-transfer
    mechanism.
  target_ids:
  - ENVO:00000111
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T140517Z-forested-area-causal-and-parent-audit
    finding_id: F3
  disposition_reason: The unsupported nitrogen/phosphorus mobilization endpoint and
    its incoming edges are explicitly retired. Lindahl observational profiles are
    no longer used as causal evidence in the current graph. The distinct deadwood
    nitrogenase transcript and acetylene assay are not substituted for a phosphorus
    or isolated nitrogen-transfer mechanism. Local scoped disposition only; full gates
    and external issue disposition remain pending.
- finding_id: F4
  issue_key: forested-area-deadwood-cooperation-overclaim
  category: graph
  severity: major
  status: resolved
  certainty: confirmed
  title: Deadwood transcript and community assays are extended to an isolated fungal-bacterial
    causal chain
  description: The deadwood graph separates functional transcript annotation from
    whole-community gas measurements. No isolated fungal-bacterial causal chain, protein-specific
    catalytic rate or age/pH intervention is asserted. Observational design and conflicting
    sample-volume descriptions are explicit.
  target_ids:
  - ENVO:00000111
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forested_area.yaml
    role: Authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2395
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T140517Z-forested-area-causal-and-parent-audit
    finding_id: F4
  disposition_reason: The deadwood graph separates functional transcript annotation
    from whole-community gas measurements. No isolated fungal-bacterial causal chain,
    protein-specific catalytic rate or age/pH intervention is asserted. Observational
    design and conflicting sample-volume descriptions are explicit. Local scoped disposition
    only; full gates and external issue disposition remain pending.
actions: []
limitations:
- Partial same-agent follow-up. Full current QC remains running; this private native-valid
  draft is unsaved and earns no completed-enrichment credit.
- Selected Stursova Methods, Results and Discussion plus original Figures 1 and 2
  were reinspected. Selected Tlaskal original Methods and Results were reread. Earlier
  complete-source assessments are reused; no new raw-data reanalysis is claimed.
- Pooled field material and laboratory replication limit field generalization. Tracer
  assimilation does not establish every direct cellulose degrader, and separate RNA
  and gas assays do not establish protein-specific causal mediation.
- The earlier Lindahl source interpretation remains historical because its overscoped
  endpoint was removed. Retired canopy, root-exudate and root-carbon mechanisms remain
  unassessed rather than disproved.
- Source taxon sets are capped at twenty-five each. The 336 and 2798 pool counts and
  all taxa were not independently biologically verified. NCBITaxon:39946 lacks a source
  label; no unsupported relabeling or deletion was made.
- No fresh typed-ontology lookup was performed for the unchanged forest/wood synonyms.
  This review does not independently establish their ontology scope or solve the global
  synonym-extraction issue.
- 'The current known-quote ledger was searched including ignored files, but the complete
  quote gate was not rerun in this follow-up. The global #2284 issue remains open.'
- The Stursova original has a retained verified shared receipt from December 10 and
  its local object hash matches. The retained Tlaskal registration remains locally
  durable with publication pending; no new transfer or retry occurred. All user-designated
  local-only papers remain local.
- The initial native row capture missed BacDive taxon rows because their source key
  includes a prefix; all twenty-five exact-key rows were separately captured and read.
  A diagnostic search named a nonexistent scripts/qc.py; it did not run a validation
  gate.
- No maintained edit, saved review, commit, push, provenance tag, issue mutation,
  merge or change to the exact eighteen-owner application sequence occurred.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T140517Z-forested-area-causal-and-parent-audit
  relationship: Current applied follow-up of all four exact scientific findings, with
    explicit source-split and retired-claim evidence.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2395
- https://github.com/CultureBotAI/HabitatMech/issues/2284
```
