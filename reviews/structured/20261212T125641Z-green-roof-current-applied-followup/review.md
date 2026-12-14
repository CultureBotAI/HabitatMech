# Green-roof soil: current soil-only identity and whole-soil inoculation graph

- Review: 20261212T125641Z-green-roof-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T12:52:42.160001Z
- Finished UTC: 2026-12-12T12:56:41.116199Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The narrower soil-only definition retains the two-edge rooftop whole-soil inoculation example and excludes the garden-soil context parent. No new confirmed scientific defect is identified in this scope. Full QC, native persistence and exhaustive mechanism coverage remain incomplete.

## Scope And Provenance

Whole current target records, every graph component, changed identity and source fields, native parent routes, and all affected targets of findings disposed here.

Selection: Metadata/identity changes since saved graph reviews; exact graph equality independently established.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict current records | passed | True | habitatmech:GOLD.5d6193a7b8 | Observed session 44670 exit 0: six files and zero errors. Log SHA256 857c1c1f5f662916ad5929ad6e21294067ae08cc9d9c543d53bc5c5ddc96639a. |
| Current overlay schemas | passed | True | habitatmech:GOLD.5d6193a7b8 | All six native linkml-validate commands exited 0; exact commands and log hashes are in .temp/soil-causal-20261210/identity-six-current-overlay-checks.json with SHA256 4caf1660c8227f4d623ffd55ab56e7e2a94ab1f5493a153e98f16bbcde61a5d6. |
| Native projection and historical graph equality | passed | True | habitatmech:GOLD.5d6193a7b8 | Observed session 79780 exit 0. Six native validated projections match maintained bytes; all six graphs equal their earlier reviewed graphs. Log SHA256 4413eed1b9e3ec511062ceb843b596aa74f9efc960ae13ae91cac6d26eea76e2. |
| Complete current quality gate | unavailable | True | habitatmech:GOLD.5d6193a7b8 | Session 32292 remains live at frozen HEAD 98f7b6; no completed full-QC result or enrichment credit is claimed. |

## Scientific And Domain Assessments

### Narrowed rooftop soil definition

identity: supported. Targets: habitatmech:GOLD.5d6193a7b8.

The current definition requires soil used for rooftop vegetation, and retains vegetated roof soil as an exact synonym. The broader green roof substrate synonym and disjunctive engineered-medium wording are removed. Metzler explicitly identifies its medium as engineered commercial green-roof soil, so that scoped example remains applicable. Bare experimental controls are stated explicitly; no all-substrate equivalence or all-roof effect is asserted.

### Current guarded garden-soil exclusion

grounding: supported. Targets: habitatmech:GOLD.5d6193a7b8.

The exact GOLD path now resolves to garden soil ENVO:00002263, replacing the earlier garden enclosure class. The updated guarded exclusion removes that context contribution because rooftop vegetation does not entail a garden-soil identity. Independent ENVO:00001998 soil remains the sole parent. This current rationale does not misdescribe garden soil as an enclosure.

### Source identity and corrected definition references

provenance: supported. Targets: habitatmech:GOLD.5d6193a7b8.

GOLD node 7135 and the complete path remain unchanged. Zero ORGANISM assertions remain omitted; the distinct BioSample and triad summaries do not inflate them. The current definition note cites matched McGuire identifiers for rooftop context. The decision note documents reconciliation. Neither active note retains the unrelated podocyte/manure pair.

### Whole-soil treatment and fungal DNA community structure

graph: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Both current edges preserve forty trays at one rooftop, twenty live and twenty sterilized inocula, four cover conditions and two sampling years. Targeted SSU DNA composition is the measured endpoint. Unequal dispersion qualifies PERMANOVA interpretation; no isolated centroid shift, AM-only effect, root colonization, plant benefit, activity or exact protein mechanism is inferred. Sampling-year and aerial-source timing differ; the latter is not a contemporaneous manipulated control.

### Bounded review and pending gates

completeness: unknown. Targets: habitatmech:GOLD.5d6193a7b8.

No new confirmed defect is identified in the assessed representations. Full current QC, native review persistence, exhaustive mechanisms and exact protein coverage remain incomplete. Prior source figures and supplements were not all freshly reassessed.

## Findings

### F1: Green-roof soil notes cite unrelated studies

major / resolved / confirmed; issue key: gold-5d6193a7b8-green-roof-unrelated-citations.

The current decision and definition notes contain no unrelated podocyte/manure reference pair. McGuire is a matched green-roof study and supports habitat context; the separate maintained graph still cites Metzler.

Disposition: The current decision and definition notes contain no unrelated podocyte/manure reference pair. McGuire is a matched green-roof study and supports habitat context; the separate maintained graph still cites Metzler. This scoped current observation retains every affected predecessor target and does not close an external issue.

### F2: Garden enclosure is not a broader soil-material class

major / resolved / confirmed; issue key: gold-5d6193a7b8-green-roof-garden-context-parent.

The sole emitted parent remains soil. The current native guarded exclusion names garden soil ENVO:00002263 rather than the historical enclosure, and explains why the rooftop path does not entail that material subclass.

Disposition: The sole emitted parent remains soil. The current native guarded exclusion names garden soil ENVO:00002263 rather than the historical enclosure, and explains why the rooftop path does not entail that material subclass. This scoped current observation retains every affected predecessor target and does not close an external issue.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/green-roof-current-bridge-98f7b6.json; Whole current record, native rows, validated private projection and exact historical comparison | supports | Current document matches native generation in the 3218-owner corpus, current graph equals its historical reviewed graph, and all other changed fields are enumerated. |
| E2 | .temp/soil-causal-20261210/identity-six-current-source-reading-98f7b6.json; Fresh Methods/context reading, primary metadata checks, parent rows and source-object continuity | supports | Records the exact scope read now and reused earlier. Local originals match their retained library objects; no new publication or cloud-status verification is implied. |
| E3 | reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml; Human scientific assessment, structured findings and retained original-source locators | supports | Earlier endpoint support and visual checks are reused for unchanged graph claims, with current habitat fit independently reassessed. |
| E4 | https://doi.org/10.1111/nph.19526; Private original PDF derivative pages 1-3, study design and sampling freshly read; original Figure 2 and statistical Results reused from predecessor | supports | The study explicitly uses engineered commercial green-roof soil in rooftop trays and compares equal-volume live versus sterilized whole prairie-soil inoculum. |
| E5 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0058020; Publisher abstract, study-site section and substrate discussion; PubMed matching PMID 23469260 | supports | McGuire sampled ten roofs; the growing media included inorganic expanded shale and compost. This supports rooftop microbial-material context without making every engineered medium soil or supplying the inoculation graph. |

## Limits And Additional Notes

- Same-agent partial follow-up. Source compatibility was freshly checked; unchanged endpoint support relies in part on the explicitly cited prior scientific reviews. This is not independent peer review.
- Fresh reading is limited to the Methods/context sections and primary metadata/abstracts recorded in the source-reading receipt. Endpoint visuals, supplements, original reporting summary and published correction were not all re-opened in this follow-up.
- The primary context-source identifier pairs were checked on PubMed, PMC, USDA ARS or the publisher. No new causal edges are inferred from title/abstract, community association or structural-equation-model wording.
- Four retained graph-source originals have pending publication receipts, including the deferred Nottingham manuscript. Metzler remains a private licensed Wiley original. No transfer, retry, blanket sharing or fresh cloud-status claim occurred.
- Earlier external issue states are not freshly checked or changed. The finding dispositions concern exact local scientific representations only.
- The validated private draft is not a saved native review and earns no completed-enrichment credit. Full QC remains unfinished; the mandatory three-review-before-any-commit and exact eighteen-owner application order remain unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T125641Z-green-roof-current-applied-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Green-roof soil: current soil-only identity and whole-soil inoculation graph'
started_at: '2026-12-12T12:52:42.160001Z'
finished_at: '2026-12-12T12:56:41.116199Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent current-record assessment with fresh native identity
    and sample-context checks; prior endpoint and figure assessments explicitly reused.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The narrower soil-only definition retains the two-edge rooftop whole-soil
  inoculation example and excludes the garden-soil context parent. No new confirmed
  scientific defect is identified in this scope. Full QC, native persistence and exhaustive
  mechanism coverage remain incomplete.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/green_roof.yaml
    sha256: 8f4c1814c52436b32470c3298407bf6f817a63315565e329618bc84653478fa9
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
  - path: data/habitats/terrestrial/garden.yaml
    sha256: 2fa33e7f648db3a3ebbeed79f4107fde2562ba4178694d53c88c788f50996702
    role: context
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: 079f04ea5075aa7e33bcaed94fc4d8754a7518c7ee117d8f434be42bdefa1fde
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261210T205406Z-green-roof-soil-inoculation-and-owner-audit/review.yaml
    sha256: 8dab1a910be7dd3f3650d37c0e9879df37f918283ebdd6ba6777976dd383fdc5
    role: context
  - path: reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml
    sha256: 15e7ea78e6e45f3f461bfa57deceba1bff8795aedfe0e9c37221789ef149eacd
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.5d6193a7b8
  path: data/habitats/terrestrial/green_roof.yaml
  label: green roof soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/evidence_known_findings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained identity, graph, source or routing input
scope:
  description: Whole current target records, every graph component, changed identity
    and source fields, native parent routes, and all affected targets of findings
    disposed here.
  selection: Metadata/identity changes since saved graph reviews; exact graph equality
    independently established.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
  exclusions:
  - target: Exhaustive mechanism literature, exact protein coverage and raw-data reanalysis
    reason: This is a bounded current-record scientific follow-up, not exhaustive
      biological coverage.
checks:
- check_id: C1
  name: Strict current records
  command: just validate-strict [six exact identity-follow-up targets]
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: 'Observed session 44670 exit 0: six files and zero errors. Log SHA256 857c1c1f5f662916ad5929ad6e21294067ae08cc9d9c543d53bc5c5ddc96639a.'
- check_id: C2
  name: Current overlay schemas
  command: uv run python .temp/soil-causal-20261210/validate_identity_six_overlays_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: All six native linkml-validate commands exited 0; exact commands and log
    hashes are in .temp/soil-causal-20261210/identity-six-current-overlay-checks.json
    with SHA256 4caf1660c8227f4d623ffd55ab56e7e2a94ab1f5493a153e98f16bbcde61a5d6.
- check_id: C3
  name: Native projection and historical graph equality
  command: uv run python .temp/soil-causal-20261210/bridge_identity_six_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: Observed session 79780 exit 0. Six native validated projections match maintained
    bytes; all six graphs equal their earlier reviewed graphs. Log SHA256 4413eed1b9e3ec511062ceb843b596aa74f9efc960ae13ae91cac6d26eea76e2.
- check_id: C4
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: Session 32292 remains live at frozen HEAD 98f7b6; no completed full-QC
    result or enrichment credit is claimed.
evidence:
- evidence_id: E1
  kind: validation
  reference: .temp/soil-causal-20261210/green-roof-current-bridge-98f7b6.json
  locator: Whole current record, native rows, validated private projection and exact
    historical comparison
  summary: Current document matches native generation in the 3218-owner corpus, current
    graph equals its historical reviewed graph, and all other changed fields are enumerated.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 3ffd5b0de0204c256242858e750dfb5948076b8852fafa35b275e365a1ec20d3
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/identity-six-current-source-reading-98f7b6.json
  locator: Fresh Methods/context reading, primary metadata checks, parent rows and
    source-object continuity
  summary: Records the exact scope read now and reused earlier. Local originals match
    their retained library objects; no new publication or cloud-status verification
    is implied.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: fcc96d988edefb1a682ae54c39f30c4a9311dc04c93c622ab909be10f64d1ae6
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml
  locator: Human scientific assessment, structured findings and retained original-source
    locators
  summary: Earlier endpoint support and visual checks are reused for unchanged graph
    claims, with current habitat fit independently reassessed.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: 15e7ea78e6e45f3f461bfa57deceba1bff8795aedfe0e9c37221789ef149eacd
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/nph.19526
  locator: Private original PDF derivative pages 1-3, study design and sampling freshly
    read; original Figure 2 and statistical Results reused from predecessor
  summary: The study explicitly uses engineered commercial green-roof soil in rooftop
    trays and compares equal-volume live versus sterilized whole prairie-soil inoculum.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
  snapshot_sha256: fc45e9964a7782d10821b91022b6a461a2fb5883a19e057975534aa56893a21b
- evidence_id: E5
  kind: primary_source
  reference: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0058020
  locator: Publisher abstract, study-site section and substrate discussion; PubMed
    matching PMID 23469260
  summary: McGuire sampled ten roofs; the growing media included inorganic expanded
    shale and compost. This supports rooftop microbial-material context without making
    every engineered medium soil or supplying the inoculation graph.
  accessed_at: '2026-12-12T12:56:41.116199Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Narrowed rooftop soil definition
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The current definition requires soil used for rooftop vegetation, and retains
    vegetated roof soil as an exact synonym. The broader green roof substrate synonym
    and disjunctive engineered-medium wording are removed. Metzler explicitly identifies
    its medium as engineered commercial green-roof soil, so that scoped example remains
    applicable. Bare experimental controls are stated explicitly; no all-substrate
    equivalence or all-roof effect is asserted.
- assessment_id: A2
  area: grounding
  topic: Current guarded garden-soil exclusion
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  summary: The exact GOLD path now resolves to garden soil ENVO:00002263, replacing
    the earlier garden enclosure class. The updated guarded exclusion removes that
    context contribution because rooftop vegetation does not entail a garden-soil
    identity. Independent ENVO:00001998 soil remains the sole parent. This current
    rationale does not misdescribe garden soil as an enclosure.
- assessment_id: A3
  area: provenance
  topic: Source identity and corrected definition references
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E5
  summary: GOLD node 7135 and the complete path remain unchanged. Zero ORGANISM assertions
    remain omitted; the distinct BioSample and triad summaries do not inflate them.
    The current definition note cites matched McGuire identifiers for rooftop context.
    The decision note documents reconciliation. Neither active note retains the unrelated
    podocyte/manure pair.
- assessment_id: A4
  area: graph
  topic: Whole-soil treatment and fungal DNA community structure
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E4
  - E3
  summary: Both current edges preserve forty trays at one rooftop, twenty live and
    twenty sterilized inocula, four cover conditions and two sampling years. Targeted
    SSU DNA composition is the measured endpoint. Unequal dispersion qualifies PERMANOVA
    interpretation; no isolated centroid shift, AM-only effect, root colonization,
    plant benefit, activity or exact protein mechanism is inferred. Sampling-year
    and aerial-source timing differ; the latter is not a contemporaneous manipulated
    control.
- assessment_id: A5
  area: completeness
  topic: Bounded review and pending gates
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E3
  summary: No new confirmed defect is identified in the assessed representations.
    Full current QC, native review persistence, exhaustive mechanisms and exact protein
    coverage remain incomplete. Prior source figures and supplements were not all
    freshly reassessed.
findings:
- finding_id: F1
  issue_key: gold-5d6193a7b8-green-roof-unrelated-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Green-roof soil notes cite unrelated studies
  description: The current decision and definition notes contain no unrelated podocyte/manure
    reference pair. McGuire is a matched green-roof study and supports habitat context;
    the separate maintained graph still cites Metzler.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: Neither identifier supports green-roof soil context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2414
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs
    finding_id: F1
  disposition_reason: The current decision and definition notes contain no unrelated
    podocyte/manure reference pair. McGuire is a matched green-roof study and supports
    habitat context; the separate maintained graph still cites Metzler. This scoped
    current observation retains every affected predecessor target and does not close
    an external issue.
- finding_id: F2
  issue_key: gold-5d6193a7b8-green-roof-garden-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Garden enclosure is not a broader soil-material class
  description: The sole emitted parent remains soil. The current native guarded exclusion
    names garden soil ENVO:00002263 rather than the historical enclosure, and explains
    why the rooftop path does not entail that material subclass.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded GOLD context-parent exclusion
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: Containing spatial context cannot supply a strictly broader
    material parent.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2415
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs
    finding_id: F2
  disposition_reason: The sole emitted parent remains soil. The current native guarded
    exclusion names garden soil ENVO:00002263 rather than the historical enclosure,
    and explains why the rooftop path does not entail that material subclass. This
    scoped current observation retains every affected predecessor target and does
    not close an external issue.
actions: []
limitations:
- Same-agent partial follow-up. Source compatibility was freshly checked; unchanged
  endpoint support relies in part on the explicitly cited prior scientific reviews.
  This is not independent peer review.
- Fresh reading is limited to the Methods/context sections and primary metadata/abstracts
  recorded in the source-reading receipt. Endpoint visuals, supplements, original
  reporting summary and published correction were not all re-opened in this follow-up.
- The primary context-source identifier pairs were checked on PubMed, PMC, USDA ARS
  or the publisher. No new causal edges are inferred from title/abstract, community
  association or structural-equation-model wording.
- Four retained graph-source originals have pending publication receipts, including
  the deferred Nottingham manuscript. Metzler remains a private licensed Wiley original.
  No transfer, retry, blanket sharing or fresh cloud-status claim occurred.
- Earlier external issue states are not freshly checked or changed. The finding dispositions
  concern exact local scientific representations only.
- The validated private draft is not a saved native review and earns no completed-enrichment
  credit. Full QC remains unfinished; the mandatory three-review-before-any-commit
  and exact eighteen-owner application order remain unchanged.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs
  relationship: Current applied follow-up; prior endpoint/figure evidence reused with
    explicit fresh-reading limits.
```
