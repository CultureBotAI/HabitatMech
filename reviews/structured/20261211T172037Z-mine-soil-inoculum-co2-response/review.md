# Mine soil: commercial inoculum and laboratory carbon dioxide response

- Review: 20261211T172037Z-mine-soil-inoculum-co2-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T17:19:27.280006Z
- Finished UTC: 2026-12-11T17:20:37Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bounded graph records increased CO2 release in a soil rewetting assay following commercial inoculum treatment in planted mine-soil pots. It represents the whole preparation and operational endpoint without assigning a taxon-specific mechanism or claiming successful field restoration.

## Scope And Provenance

Whole maintained owner, exact native inputs, every candidate graph component, original Methods, selected Results and Discussion, Figure 3A and the complete generated projection.

Selection: One mine-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.17a7055549 | data/habitats/terrestrial/mine__d26624ca.yaml | generated | mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.17a7055549 | Terminal exit 0; log SHA256 a01f216e79e111a2c7503ece56a1692b393cb715d7668e3188221192b8ccf6b6 |
| baseline-strict | passed | True | habitatmech:GOLD.17a7055549 | Terminal exit 0; log SHA256 364a0f58903a8f77c6809a1dcb13f32127c4e39053fb1b6c49fc29ca7d3500fa |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.17a7055549 | One graph-only target change; all 3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.17a7055549 | No actual graph event, session history, forced canary or maintained application. Final applied gates remain pending. |

## Scientific And Domain Assessments

### Mine-site soil and independent source units

identity: supported. Targets: habitatmech:GOLD.17a7055549.

The experimental stockpiled topsoil is an instance of the broader mine-soil material. Nine ORGANISM assertions and twenty separately inventoried BioSamples remain distinct. The mine facility and neighboring mine-drainage path are not substituted.

### Whole preparation and operational response

graph: supported. Targets: habitatmech:GOLD.17a7055549.

The directed effect follows a manipulated inoculum contrast and the measured rewetting assay. Carrier chemistry, plant effects and microbial contributions are not partitioned. The Results and inspected figure support an increase despite the contradictory Discussion sentence.

### Native conservation and study limitations

provenance: supported. Targets: habitatmech:GOLD.17a7055549.

All non-graph fields and existing history remain unchanged in the private projection. Three analyzed pot replicates do not constitute independent field-site replication. No biochemical mediator, numerical effect size or rehabilitation benefit is added.

## Findings

### F1: Mine soil lacks the supported commercial-inoculum assay graph

minor / open / confirmed; issue key: mine-soil-commercial-inoculum-response-gap.

Add the observed whole-preparation response with the planted-pot treatment, endpoint sampling, assay conditions and causal limitations preserved.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded mine-soil graph on the actual later base.

- Preserve material identity, native source units and all non-graph fields.
- Append an actual graph event and append-only session history.
- Inspect the forced canary with the whole-preparation contrast and one-day assay limits.
- Pass native causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Exact owner and normalized GOLD paths | supports | Mine soil is a soil material at a mining site, distinct from the mine excavation. One GOLD node attests nine ORGANISM assertions. The separate normalized API path has twenty BioSamples. No exact-path study or environmental-triad row is present; mine drainage is a different path. |
| E2 | https://doi.org/10.3389/fmicb.2019.01617; Original pages 2-3, Experimental Design and Methods | supports | A randomized block glasshouse experiment planted Acacia ancistrocarpa in stockpiled mine topsoil. The selected Microbes versus Control contrast adds a commercial inoculum at 0.2 g per 100 g soil without separate ammonium sulfate. Ten pots per treatment were established; three selected pots supplied endpoint soil after twelve weeks. |
| E3 | https://doi.org/10.3389/fmicb.2019.01617; Original page 3 assay and statistics; page 5 Soil Microbial Activity; Figure 3A page 6 | supports | The one-day Solvita assay measures CO2 release after moistening dry soil and incubating at 25 degrees Celsius for 24 hours. Results and the visually inspected Figure 3A show higher values with Microbes than Control, with distinct significance letters. The stated analysis uses ANOVA and Tukey comparisons. |
| E4 | https://doi.org/10.3389/fmicb.2019.01617; Original pages 4 and 8, Results and Discussion; page 13 disclosure | supports | Carrier compounds change soil chemistry and were not separately controlled for the respiratory endpoint. One Discussion sentence says activity decreased, contrary to the Results and Figure 3A. No specific live-cell, taxon, plant or biochemical mediation is established. One coauthor directs R&amp;D for the company selling the inoculum. |
| E5 | src/habitatmech/seed.py; Complete isolated native corpus comparison | supports | Only causal_graphs changes for the target; all other target fields and all 3218 other complete concepts remain unchanged. Candidate validation, baseline strict validation and closed-schema projection pass. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner batch; no maintained application or completion credit.
- Same-agent scientific assessment, not independent peer review or experimental reanalysis.
- One mine source material and three sampled pot replicates per treatment; the graph is not a replicated field restoration result.
- The inoculum includes carrier compounds; the experiment does not isolate live-cell effects, a named organism, plant-mediated effects, carbon-source priming or a biochemical pathway.
- One Discussion sentence conflicts with the explicit Results and Figure 3A; only the qualitative direction supported by those two is retained.
- The analyzed endpoint is an operational rewetting assay, not an in situ respiration flux or demonstrated restoration success.
- One coauthor reports an R&amp;D directorship at the company selling the inoculum; the disclosed relationship is retained as study context.
- The original publisher PDF is CC BY 4.0 and registered with a verified local object; Drive publication is pending, not confirmed.
- An ignored-inclusive exact-owner search found no existing structured review. Existing surface-mine and reclaimed-soil work concerns distinct owners and is not counted here.
- Baseline full QC failed a TSV representation assertion; the exact repair and focused regressions passed. Full applied QC remains pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T172037Z-mine-soil-inoculum-co2-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mine soil: commercial inoculum and laboratory carbon dioxide response'
started_at: '2026-12-11T17:19:27.280006Z'
finished_at: '2026-12-11T17:20:37Z'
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
summary: A bounded graph records increased CO2 release in a soil rewetting assay following
  commercial inoculum treatment in planted mine-soil pots. It represents the whole
  preparation and operational endpoint without assigning a taxon-specific mechanism
  or claiming successful field restoration.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 874b9e5a42f6760873d80d63306096e9930f10e79d5be3b4b0bba6ed2a7c80c8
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
  - path: data/habitats/terrestrial/mine__d26624ca.yaml
    sha256: e0e0e55949d65a1fe2429a87e8e4d310e14ef16fe386cae4a645949e284ea4a6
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.17a7055549
  path: data/habitats/terrestrial/mine__d26624ca.yaml
  label: mine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained owner, exact native inputs, every candidate graph
    component, original Methods, selected Results and Discussion, Figure 3A and the
    complete generated projection.
  selection: One mine-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.17a7055549
  exclusions:
  - target: Plant-emergence, amplicon-diversity, nitrogen-coamendment and field-restoration
      claims
    reason: The selected graph represents only the Microbes versus Control rewetting
      CO2 response; no additional causal paths are inferred.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact owner and normalized GOLD paths
  summary: Mine soil is a soil material at a mining site, distinct from the mine excavation.
    One GOLD node attests nine ORGANISM assertions. The separate normalized API path
    has twenty BioSamples. No exact-path study or environmental-triad row is present;
    mine drainage is a different path.
  accessed_at: '2026-12-11T17:20:37Z'
  support: supports
  snapshot_sha256: 5256050d8ed2e86ff638ac76dedbbec1255740aa71cdd87807053d354ad12e36
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01617
  locator: Original pages 2-3, Experimental Design and Methods
  summary: A randomized block glasshouse experiment planted Acacia ancistrocarpa in
    stockpiled mine topsoil. The selected Microbes versus Control contrast adds a
    commercial inoculum at 0.2 g per 100 g soil without separate ammonium sulfate.
    Ten pots per treatment were established; three selected pots supplied endpoint
    soil after twelve weeks.
  accessed_at: '2026-12-11T17:20:37Z'
  support: supports
  snapshot_sha256: cc20036c3f1046dbe459a1c5e5067042f920f808f3eb92da060d3a041968205e
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01617
  locator: Original page 3 assay and statistics; page 5 Soil Microbial Activity; Figure
    3A page 6
  summary: The one-day Solvita assay measures CO2 release after moistening dry soil
    and incubating at 25 degrees Celsius for 24 hours. Results and the visually inspected
    Figure 3A show higher values with Microbes than Control, with distinct significance
    letters. The stated analysis uses ANOVA and Tukey comparisons.
  accessed_at: '2026-12-11T17:20:37Z'
  support: supports
  snapshot_sha256: cc20036c3f1046dbe459a1c5e5067042f920f808f3eb92da060d3a041968205e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.01617
  locator: Original pages 4 and 8, Results and Discussion; page 13 disclosure
  summary: Carrier compounds change soil chemistry and were not separately controlled
    for the respiratory endpoint. One Discussion sentence says activity decreased,
    contrary to the Results and Figure 3A. No specific live-cell, taxon, plant or
    biochemical mediation is established. One coauthor directs R&D for the company
    selling the inoculum.
  accessed_at: '2026-12-11T17:20:37Z'
  support: supports
  snapshot_sha256: cc20036c3f1046dbe459a1c5e5067042f920f808f3eb92da060d3a041968205e
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete isolated native corpus comparison
  summary: Only causal_graphs changes for the target; all other target fields and
    all 3218 other complete concepts remain unchanged. Candidate validation, baseline
    strict validation and closed-schema projection pass.
  accessed_at: '2026-12-11T17:20:37Z'
  support: supports
  snapshot_sha256: ad924a2e991bbe732b3cdd9d618f60bb552e3e451d235b5ede6e0fe6567f0a67
findings:
- finding_id: F1
  issue_key: mine-soil-commercial-inoculum-response-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Mine soil lacks the supported commercial-inoculum assay graph
  description: Add the observed whole-preparation response with the planted-pot treatment,
    endpoint sampling, assay conditions and causal limitations preserved.
  target_ids:
  - habitatmech:GOLD.17a7055549
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal, not a habitat-identity
    or schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/mine-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: Terminal exit 0; log SHA256 a01f216e79e111a2c7503ece56a1692b393cb715d7668e3188221192b8ccf6b6
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/mine__d26624ca.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: Terminal exit 0; log SHA256 364a0f58903a8f77c6809a1dcb13f32127c4e39053fb1b6c49fc29ca7d3500fa
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_mine_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: One graph-only target change; all 3218 other complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: No actual graph event, session history, forced canary or maintained application.
    Final applied gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Mine-site soil and independent source units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.17a7055549
  evidence_ids:
  - E1
  - E2
  summary: The experimental stockpiled topsoil is an instance of the broader mine-soil
    material. Nine ORGANISM assertions and twenty separately inventoried BioSamples
    remain distinct. The mine facility and neighboring mine-drainage path are not
    substituted.
- assessment_id: A2
  area: graph
  topic: Whole preparation and operational response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.17a7055549
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The directed effect follows a manipulated inoculum contrast and the measured
    rewetting assay. Carrier chemistry, plant effects and microbial contributions
    are not partitioned. The Results and inspected figure support an increase despite
    the contradictory Discussion sentence.
- assessment_id: A3
  area: provenance
  topic: Native conservation and study limitations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.17a7055549
  evidence_ids:
  - E1
  - E4
  - E5
  summary: All non-graph fields and existing history remain unchanged in the private
    projection. Three analyzed pot replicates do not constitute independent field-site
    replication. No biochemical mediator, numerical effect size or rehabilitation
    benefit is added.
actions:
- action_id: A1
  description: Re-prove and apply the bounded mine-soil graph on the actual later
    base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve material identity, native source units and all non-graph fields.
  - Append an actual graph event and append-only session history.
  - Inspect the forced canary with the whole-preparation contrast and one-day assay
    limits.
  - Pass native causal, strict, evidence, history, reproduction, rendering and full
    quality gates; save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner batch; no maintained application
  or completion credit.
- Same-agent scientific assessment, not independent peer review or experimental reanalysis.
- One mine source material and three sampled pot replicates per treatment; the graph
  is not a replicated field restoration result.
- The inoculum includes carrier compounds; the experiment does not isolate live-cell
  effects, a named organism, plant-mediated effects, carbon-source priming or a biochemical
  pathway.
- One Discussion sentence conflicts with the explicit Results and Figure 3A; only
  the qualitative direction supported by those two is retained.
- The analyzed endpoint is an operational rewetting assay, not an in situ respiration
  flux or demonstrated restoration success.
- One coauthor reports an R&D directorship at the company selling the inoculum; the
  disclosed relationship is retained as study context.
- The original publisher PDF is CC BY 4.0 and registered with a verified local object;
  Drive publication is pending, not confirmed.
- An ignored-inclusive exact-owner search found no existing structured review. Existing
  surface-mine and reclaimed-soil work concerns distinct owners and is not counted
  here.
- Baseline full QC failed a TSV representation assertion; the exact repair and focused
  regressions passed. Full applied QC remains pending.
links:
- https://doi.org/10.3389/fmicb.2019.01617
- https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2019.01617/full
- https://pubmed.ncbi.nlm.nih.gov/42564380/
```
