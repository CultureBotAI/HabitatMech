# Cave soil: experimental graph on the reconciled material identity

- Review: 20261211T123551Z-cave-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:35:51Z
- Finished UTC: 2026-12-11T12:35:51Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The qualified material identity and soil superclass are already supported. Add the previously inspected bounded experimental graph while preserving every current non-graph field.

## Scope And Provenance

Whole current material record, retained source semantics and the previously inspected primary experiment.

Selection: One of the eight existing soil-material owners receiving graph-only additions in the thirty-record projection.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5aba47d0e6 | data/habitats/terrestrial/soil__adaa5f28.yaml | generated | cave soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.5aba47d0e6 | Observed terminal exit 0; this target changes only in causal_graphs and its entire private projection validates. |
| Committed baseline full quality gate | unavailable | True | habitatmech:GOLD.5aba47d0e6 | Running at the captured commit, without an observed terminal result. Fresh applied gates remain necessary. |

## Scientific And Domain Assessments

### Qualified material and containing landform

identity: supported. Targets: habitatmech:GOLD.5aba47d0e6.

Retain the existing qualified soil identity, current native definition, soil superclass, source attribution and category. Only the experimental graph is added.

### Context versus measured dose-response causation

graph: supported. Targets: habitatmech:GOLD.5aba47d0e6.

Two contextual edges record isolation and assay selection. Only the purified-compound comparison is a causal intervention edge; natural chemical exposure and bacterial mediation remain unresolved.

### Original source assertion

provenance: supported. Targets: habitatmech:GOLD.5aba47d0e6.

Retain the original one ORGANISM assertion, source wording/path and two-node provenance note. No source count is replaced with experimental samples or isolates.

## Findings

### F3: An inspected isolate-guided dose response is unrepresented

minor / open / confirmed; issue key: cave-soil-isolate-guided-assay.

Add isolation and chemical-lead context plus the measured purified-benzaldehyde dose response. No direct bacteria-to-fungus inhibition, biosynthesis, chemical mediation in soil, causal omics chain or bat-protection claim is supported by the selected graph.

## Recommended Actions And Acceptance Checks

### A1

Add the inspected experimental graph to the current material owner.

- Preserve all current non-graph content and complete source observations.
- Record one actual ADD_CAUSAL_GRAPH event and one append-only session history; inspect the entire forced canary.
- Retain every intervention, endpoint and inference limitation from the inspected primary sources.
- Complete strict, causal, ontology, evidence, history, reproduction, site and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__adaa5f28.yaml; Whole current record and frozen source attestation | supports | Upstream has already defined cave soil with soil ENVO:00001998 as its sole broader parent. The bare Soil exact alias is absent, and the source has an ITEM review. No experimental graph is present. Complete original source observations remain [{"source": "GOLD", "source_id": "gold.ecosystem:8514", "source_label": "Soil", "source_path": "Environmental &gt; Terrestrial &gt; Cave &gt; Soil", "assertion_count": 1, "assertion_unit": "ORGANISM", "notes": "2 GOLD ecosystem node ids share this path; first shown. See data/raw/gold_ecosystem_paths.tsv."}]. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=cave%20soil&amp;ontology=envo&amp;rows=100; Whole bounded ENVO response; pinned soil and cave ontology rows | supports | The earlier bounded search returned zero results, which is not exhaustive ontology absence. Soil supplies the material genus and cave the containing landform. The current committed definition already retains that soil genus while replacing the source-derived context parent. No further definition or parent-guard change is proposed. |
| E3 | https://doi.org/10.3390/microorganisms14071478; Huang et al. 2026, Methods 2.1-2.5 and Results 3.1 | supports | The authors collected 30 cave-soil samples at 5-10 cm, avoiding guano. The selected pure-benzaldehyde dose assay was motivated by the cultured isolates, but tested commercial chemical in separate sealed plates. It used P. destructans JH15CN0111a, 13 C, 85-percent RH, 14 days and three biological replicates. Nominal dose is liquid compound volume per calculated headspace volume, not a measured gas concentration. |
| E4 | https://doi.org/10.3390/microorganisms14071478; Original supplementary Table S2 and S3, page 4 | supports | Table S2 identifies Di Cave strain DC0321 as Pseudomonas putida by the reported 16S assay. Table S3 gives a benzaldehyde-matching headspace peak absent from the LB blank; its pudita spelling is a discrepancy, not another organism. No exact live sequence identity, field abundance or natural exposure concentration is inferred. |
| E5 | https://doi.org/10.3390/microorganisms14071478; Original Figure 1B, visually inspected, and its caption | supports | Benzaldehyde nominal doses 0.07 and 0.02 microliters per milliliter headspace have distinct Tukey groups a and f, P &lt; 0.05. The higher dose prevents visible growth after 14 days; this is not proof of killing. The graph compares these two neat-compound doses. The inspected bacterial screening methods and Figure 1A do not supply an explicit screening-control description or panel, so a causal bacterial inhibition edge is not selected. |
| E6 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Graph-only current-record rebase and complete joint native projection | supports | The current private proof adds only causal_graphs to this record. Every current non-graph field remains exact, including identity, definition, category, source observations and prior history. The complete thirty-record projection also passes. The former five-operation identity-and-graph plan is superseded; this target now requires one graph addition and one session history. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier private identity changes are obsolete after compatible upstream curation. No maintained mutation or completion credit is claimed.
- Same-agent assessment, not independent peer review.
- Original main-paper selected Methods and Results, original Figure 1, and supplementary Tables S2-S3 were inspected. Later omics evidence and supplementary Tables S4-S9 were not fully reviewed and supply no graph claim.
- The two compounds were identified from culture-headspace profiles. The selected assay used commercial benzaldehyde, so it cannot establish the emitted dose, chemical mediation or a biosynthetic pathway in the source isolate.
- DC0321 is retained under its reported 16S name without a live taxonomic or sequence-accession claim.
- Three biological assay replicates do not multiply the 30 source samples into independent replications of the selected strain experiment.
- The nominal liquid-volume/headspace ratio is not an atmospheric concentration. Inhibition of visible growth is not fungicidality.
- No cave-community, field exposure, bat infection or WNS-protection result is inferred.
- The bounded OLS search and ignored-inclusive structured-review YAML search do not establish whole-literature or whole-ontology absence.
- Selected CC BY 4.0 originals are registered through the configured literature workflow; actual receipts determine pending versus shared status.
- Previously inspected primary-source science and its original acquisition times and hashes are retained. Upstream publication notes were not freshly re-reviewed. The committed baseline quality gate remains running; actual application, one graph event, one session history and fresh applied gates remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123551Z-cave-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Cave soil: experimental graph on the reconciled material identity'
started_at: '2026-12-11T12:35:51Z'
finished_at: '2026-12-11T12:35:51Z'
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
summary: The qualified material identity and soil superclass are already supported.
  Add the previously inspected bounded experimental graph while preserving every current
  non-graph field.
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
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/soil__adaa5f28.yaml
    sha256: e092a1017966e8bbd7f1bc6bf2b909b00619b979c56c5216c8c0504e05299ceb
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.5aba47d0e6
  path: data/habitats/terrestrial/soil__adaa5f28.yaml
  label: cave soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Proposed bounded experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Current qualified material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Reviewed source identity
scope:
  description: Whole current material record, retained source semantics and the previously
    inspected primary experiment.
  selection: One of the eight existing soil-material owners receiving graph-only additions
    in the thirty-record projection.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5aba47d0e6
  exclusions:
  - target: Other records and upstream publication notes
    reason: The structural joint proof is not a fresh scientific review of their full
      content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__adaa5f28.yaml
  locator: Whole current record and frozen source attestation
  summary: 'Upstream has already defined cave soil with soil ENVO:00001998 as its
    sole broader parent. The bare Soil exact alias is absent, and the source has an
    ITEM review. No experimental graph is present. Complete original source observations
    remain [{"source": "GOLD", "source_id": "gold.ecosystem:8514", "source_label":
    "Soil", "source_path": "Environmental > Terrestrial > Cave > Soil", "assertion_count":
    1, "assertion_unit": "ORGANISM", "notes": "2 GOLD ecosystem node ids share this
    path; first shown. See data/raw/gold_ecosystem_paths.tsv."}].'
  accessed_at: '2026-12-11T12:35:51Z'
  support: supports
  snapshot_sha256: e092a1017966e8bbd7f1bc6bf2b909b00619b979c56c5216c8c0504e05299ceb
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=cave%20soil&ontology=envo&rows=100
  locator: Whole bounded ENVO response; pinned soil and cave ontology rows
  summary: The earlier bounded search returned zero results, which is not exhaustive
    ontology absence. Soil supplies the material genus and cave the containing landform.
    The current committed definition already retains that soil genus while replacing
    the source-derived context parent. No further definition or parent-guard change
    is proposed.
  accessed_at: '2026-12-11T10:10:43Z'
  support: supports
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms14071478
  locator: Huang et al. 2026, Methods 2.1-2.5 and Results 3.1
  summary: The authors collected 30 cave-soil samples at 5-10 cm, avoiding guano.
    The selected pure-benzaldehyde dose assay was motivated by the cultured isolates,
    but tested commercial chemical in separate sealed plates. It used P. destructans
    JH15CN0111a, 13 C, 85-percent RH, 14 days and three biological replicates. Nominal
    dose is liquid compound volume per calculated headspace volume, not a measured
    gas concentration.
  accessed_at: '2026-12-11T10:10:43Z'
  support: supports
  snapshot_sha256: f876634baae49f78e732f3949cdc138ab1ef1dc06919361baa9fd26ea24b1e42
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms14071478
  locator: Original supplementary Table S2 and S3, page 4
  summary: Table S2 identifies Di Cave strain DC0321 as Pseudomonas putida by the
    reported 16S assay. Table S3 gives a benzaldehyde-matching headspace peak absent
    from the LB blank; its pudita spelling is a discrepancy, not another organism.
    No exact live sequence identity, field abundance or natural exposure concentration
    is inferred.
  accessed_at: '2026-12-11T10:10:43Z'
  support: supports
  snapshot_sha256: bad5d813f3c73d878ca066f93c51191bcca5659ca8b945de9b2a053403e5e8e7
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms14071478
  locator: Original Figure 1B, visually inspected, and its caption
  summary: Benzaldehyde nominal doses 0.07 and 0.02 microliters per milliliter headspace
    have distinct Tukey groups a and f, P < 0.05. The higher dose prevents visible
    growth after 14 days; this is not proof of killing. The graph compares these two
    neat-compound doses. The inspected bacterial screening methods and Figure 1A do
    not supply an explicit screening-control description or panel, so a causal bacterial
    inhibition edge is not selected.
  accessed_at: '2026-12-11T10:10:43Z'
  support: supports
  snapshot_sha256: 28a979c4c04912e6a8b524bac78bcf6d1f9198d296c1bec708f8320a9386f016
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Graph-only current-record rebase and complete joint native projection
  summary: The current private proof adds only causal_graphs to this record. Every
    current non-graph field remains exact, including identity, definition, category,
    source observations and prior history. The complete thirty-record projection also
    passes. The former five-operation identity-and-graph plan is superseded; this
    target now requires one graph addition and one session history.
  accessed_at: '2026-12-11T12:35:51Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: cave-soil-isolate-guided-assay
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: An inspected isolate-guided dose response is unrepresented
  description: Add isolation and chemical-lead context plus the measured purified-benzaldehyde
    dose response. No direct bacteria-to-fungus inhibition, biosynthesis, chemical
    mediation in soil, causal omics chain or bat-protection claim is supported by
    the selected graph.
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Scoped isolate-guided assay overlay
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The bounded experimental graph is enrichment under the active
    goal, not a universal schema requirement. Current identity and parent relationships
    are already supplied by compatible upstream curation.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: Observed terminal exit 0; this target changes only in causal_graphs and
    its entire private projection validates.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: Running at the captured commit, without an observed terminal result. Fresh
    applied gates remain necessary.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified material and containing landform
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Retain the existing qualified soil identity, current native definition,
    soil superclass, source attribution and category. Only the experimental graph
    is added.
- assessment_id: A2
  area: graph
  topic: Context versus measured dose-response causation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: Two contextual edges record isolation and assay selection. Only the purified-compound
    comparison is a causal intervention edge; natural chemical exposure and bacterial
    mediation remain unresolved.
- assessment_id: A3
  area: provenance
  topic: Original source assertion
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  evidence_ids:
  - E1
  - E6
  summary: Retain the original one ORGANISM assertion, source wording/path and two-node
    provenance note. No source count is replaced with experimental samples or isolates.
actions:
- action_id: A1
  description: Add the inspected experimental graph to the current material owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Bounded experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all current non-graph content and complete source observations.
  - Record one actual ADD_CAUSAL_GRAPH event and one append-only session history;
    inspect the entire forced canary.
  - Retain every intervention, endpoint and inference limitation from the inspected
    primary sources.
  - Complete strict, causal, ontology, evidence, history, reproduction, site and full
    quality gates; save a linked applied assessment.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier
  private identity changes are obsolete after compatible upstream curation. No maintained
  mutation or completion credit is claimed.
- Same-agent assessment, not independent peer review.
- Original main-paper selected Methods and Results, original Figure 1, and supplementary
  Tables S2-S3 were inspected. Later omics evidence and supplementary Tables S4-S9
  were not fully reviewed and supply no graph claim.
- The two compounds were identified from culture-headspace profiles. The selected
  assay used commercial benzaldehyde, so it cannot establish the emitted dose, chemical
  mediation or a biosynthetic pathway in the source isolate.
- DC0321 is retained under its reported 16S name without a live taxonomic or sequence-accession
  claim.
- Three biological assay replicates do not multiply the 30 source samples into independent
  replications of the selected strain experiment.
- The nominal liquid-volume/headspace ratio is not an atmospheric concentration. Inhibition
  of visible growth is not fungicidality.
- No cave-community, field exposure, bat infection or WNS-protection result is inferred.
- The bounded OLS search and ignored-inclusive structured-review YAML search do not
  establish whole-literature or whole-ontology absence.
- Selected CC BY 4.0 originals are registered through the configured literature workflow;
  actual receipts determine pending versus shared status.
- Previously inspected primary-source science and its original acquisition times and
  hashes are retained. Upstream publication notes were not freshly re-reviewed. The
  committed baseline quality gate remains running; actual application, one graph event,
  one session history and fresh applied gates remain required.
links:
- https://doi.org/10.3390/microorganisms14071478
```
