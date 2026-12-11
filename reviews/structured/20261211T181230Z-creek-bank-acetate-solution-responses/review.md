# Creek bank soil: acetate, sulfate and contrasting metal responses

- Review: 20261211T181230Z-creek-bank-acetate-solution-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T18:09:48.534779Z
- Finished UTC: 2026-12-11T18:12:30Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A controlled incubation of soil explicitly sampled from Gessen Creek bank supports four bounded solution-chemistry responses to labelled acetate. The graph retains lower sulfate, nickel and cobalt concentrations alongside increased uranium, without selecting an untested microbial or mineral mediator.

## Scope And Provenance

Whole maintained record and exact native input rows; original experimental Methods and selected Results/Discussion; visual Figure 5 and Table 3; all private graph components and complete projection.

Selection: One creek-bank-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.59cb2c0cce | data/habitats/terrestrial/creek.yaml | generated | creek bank soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.59cb2c0cce | Terminal exit 0; log SHA256 cb7af22343ee2fb696326ce5030ceb7f6fbf8f0b3d4121e880305824ea9419a1 |
| baseline-strict | passed | True | habitatmech:GOLD.59cb2c0cce | Terminal exit 0; log SHA256 a2c3627cecf955eb9ab8c8dedf72e62a5698471d88b81ad487f68b346f158607 |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.59cb2c0cce | Only the target graph changes; all 3218 other complete concepts remain identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.59cb2c0cce | Private preparation has no actual graph event, session history, forced canary or maintained application; final applied gates remain pending. |

## Scientific And Domain Assessments

### Creek bank soil rather than channel sediment

identity: supported. Targets: habitatmech:GOLD.59cb2c0cce.

The native definition and soil parent are retained. The new source explicitly sampled a creek bank, supporting this owner without substituting a reservoir margin or stream-water identity. The unclassified GOLD path does not add an explicit absence-of-classification requirement to the maintained definition.

### Controlled responses with conflicting metal directions

graph: supported. Targets: habitatmech:GOLD.59cb2c0cce.

The selected Br2 SIP experiment separates sulfate depletion, nickel and cobalt decreases, and uranium release. Endpoints are descriptive means from three microcosms per arm. No pairwise P value, field reduction rate, uranium immobilization, precipitation mechanism or taxon-specific cause is invented.

### Original source and complete concept conservation

provenance: supported. Targets: habitatmech:GOLD.59cb2c0cce.

The ten-page original matches PMID20363796, DOI10.1128/AEM.00051-10 and the published title and year. Original selected Methods, Results, Figure 5 and Table 3 were inspected. Only the private target graph field changes; its source units, broader parent and all unrelated complete concepts remain unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the creek-bank graph on the later actual base.

- Preserve the exact source mint, soil parent, excluded water-body synonym and one ORGANISM observation.
- Append an actual graph event and append-only session history.
- Inspect a forced canary retaining the Br2 SIP scope and opposite uranium response.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target and exact native input rows | supports | The record denotes soil on a creek bank, with a soil parent and one GOLD ORGANISM observation. The displaced water-body label is excluded as an exact synonym. Exact-path BioSample, study and environmental-triad rows are absent from the complete committed input tables. |
| E2 | https://doi.org/10.1128/AEM.00051-10; Original Methods, page 3144 | supports | The source explicitly sampled reduced Br2 soil from the bank of Gessen Creek. The selected stable-isotope-probing experiment compares three acetate-amended bottles with three unamended bottles under common anoxic incubation conditions. |
| E3 | https://doi.org/10.1128/AEM.00051-10; Original Results page 3147 and visually inspected Figure 5A, page 3149 | supports | Late-incubation sulfate concentration was lower in the labelled-acetate treatment than in the unamended control. This is net solution chemistry, distinct from the separate radiotracer assay on field soil. The figure supplies means and standard deviations rather than an exact pairwise significance test. |
| E4 | https://doi.org/10.1128/AEM.00051-10; Original Results pages 3149-3150 and visually inspected Table 3, Br2 SIP rows | supports | The selected controlled microcosms have lower endpoint soluble nickel and cobalt means but a higher uranium mean with acetate. Uranium release is preserved rather than generalized into metal immobilization. No specific precipitated mineral or molecular mediator is demonstrated by these measurements. |
| E5 | src/habitatmech/seed.py; Complete private concept and document comparison | supports | Only the target causal_graphs changes. Every non-graph target field and all 3218 other complete concepts remain identical. Candidate schema, baseline strict validation and closed-schema projection pass. |
| E6 | https://doi.org/10.3389/fmicb.2023.1108025; PubMed identity and publisher abstract | supports | The native PMID and DOI identify the reservoir riparian-soil study stated in the curation notes. This contextual observational source is not transferred as experimental evidence for the new creek-bank graph. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner application; no maintained application or completion credit.
- Same-agent scientific assessment, not independent peer review or raw-data reanalysis.
- One contaminated creek-bank site and three laboratory microcosms per arm; site-level replication, random assignment and blinding were not reported in the inspected Methods.
- The selected experiment is the labelled-acetate Br2 SIP treatment. Results from Br1, unlabelled Br2, field radiotracer measurements and lactate treatments are not combined into this intervention.
- No sterile or inhibitor comparison isolates microbial mediation. Sulfate concentrations include net desorption and consumption; metal concentrations do not distinguish precipitation, adsorption or cellular binding. Initial pH was adjusted, but pH was not held constant during incubation.
- No exact pairwise statistical test is supplied for the selected endpoint contrasts. The graph reports observed treatment directions without manufacturing significance.
- Only the source sections and figures listed in scope were assessed. Taxon phylogenies, gene sequences, all supplementary data and the full bibliography were not reviewed.
- The publisher original is marked All Rights Reserved and remains in private local staging. It was not registered for Drive publication or called shared. Catalog list returned empty; the get command failed generically, which is not treated as a verified catalog miss.
- Krieg2021 was screened as a separate lead but supplies no edge in this graph. Its original page 3 has overlapping extracted text requiring visual verification before use.
- Baseline full QC failed an unrelated TSV representation assertion; its exact repair and focused regressions passed. Full applied QC remains pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T181230Z-creek-bank-acetate-solution-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Creek bank soil: acetate, sulfate and contrasting metal responses'
started_at: '2026-12-11T18:09:48.534779Z'
finished_at: '2026-12-11T18:12:30Z'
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
summary: A controlled incubation of soil explicitly sampled from Gessen Creek bank
  supports four bounded solution-chemistry responses to labelled acetate. The graph
  retains lower sulfate, nickel and cobalt concentrations alongside increased uranium,
  without selecting an untested microbial or mineral mediator.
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
  - path: data/habitats/terrestrial/creek.yaml
    sha256: a03e4b775b933f484a96e23c4e4c768168a75050e0303718e812e573ade57bdb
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
- target_id: habitatmech:GOLD.59cb2c0cce
  path: data/habitats/terrestrial/creek.yaml
  label: creek bank soil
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
    path: curation/causal_graphs/creek.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained record and exact native input rows; original experimental
    Methods and selected Results/Discussion; visual Figure 5 and Table 3; all private
    graph components and complete projection.
  selection: One creek-bank-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.59cb2c0cce
  exclusions:
  - target: Specific microbial taxa, proteins, precipitated metal phases and field
      remediation efficacy
    reason: The selected controlled experiment does not isolate those mediators or
      establish general field responses across creek banks.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target and exact native input rows
  summary: The record denotes soil on a creek bank, with a soil parent and one GOLD
    ORGANISM observation. The displaced water-body label is excluded as an exact synonym.
    Exact-path BioSample, study and environmental-triad rows are absent from the complete
    committed input tables.
  accessed_at: '2026-12-11T18:12:30Z'
  support: supports
  snapshot_sha256: e77647d5e32fb248d0af1c627af38908c3487a135f0fc36b980729ec81107a6c
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00051-10
  locator: Original Methods, page 3144
  summary: The source explicitly sampled reduced Br2 soil from the bank of Gessen
    Creek. The selected stable-isotope-probing experiment compares three acetate-amended
    bottles with three unamended bottles under common anoxic incubation conditions.
  accessed_at: '2026-12-11T18:12:30Z'
  support: supports
  snapshot_sha256: 00e0a76802818fd4fdd703f7920a83dcac2affed19bef74cb0a73ae73c6ef89f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00051-10
  locator: Original Results page 3147 and visually inspected Figure 5A, page 3149
  summary: Late-incubation sulfate concentration was lower in the labelled-acetate
    treatment than in the unamended control. This is net solution chemistry, distinct
    from the separate radiotracer assay on field soil. The figure supplies means and
    standard deviations rather than an exact pairwise significance test.
  accessed_at: '2026-12-11T18:12:30Z'
  support: supports
  snapshot_sha256: 00e0a76802818fd4fdd703f7920a83dcac2affed19bef74cb0a73ae73c6ef89f
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00051-10
  locator: Original Results pages 3149-3150 and visually inspected Table 3, Br2 SIP
    rows
  summary: The selected controlled microcosms have lower endpoint soluble nickel and
    cobalt means but a higher uranium mean with acetate. Uranium release is preserved
    rather than generalized into metal immobilization. No specific precipitated mineral
    or molecular mediator is demonstrated by these measurements.
  accessed_at: '2026-12-11T18:12:30Z'
  support: supports
  snapshot_sha256: 00e0a76802818fd4fdd703f7920a83dcac2affed19bef74cb0a73ae73c6ef89f
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept and document comparison
  summary: Only the target causal_graphs changes. Every non-graph target field and
    all 3218 other complete concepts remain identical. Candidate schema, baseline
    strict validation and closed-schema projection pass.
  accessed_at: '2026-12-11T18:12:30Z'
  support: supports
  snapshot_sha256: 6d70eb729357cbf143ede9bb9f55dd7d77ee2e45b88388b4fb3d9ce74627635b
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1108025
  locator: PubMed identity and publisher abstract
  summary: The native PMID and DOI identify the reservoir riparian-soil study stated
    in the curation notes. This contextual observational source is not transferred
    as experimental evidence for the new creek-bank graph.
  accessed_at: '2026-12-11T18:12:30Z'
  support: supports
  snapshot_sha256: 4b447f6b7617d61c6560a6a6327ed1051be9b60e27ed4ce60fe0e9b6c983d462
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/creek-bank-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: Terminal exit 0; log SHA256 cb7af22343ee2fb696326ce5030ceb7f6fbf8f0b3d4121e880305824ea9419a1
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/creek.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: Terminal exit 0; log SHA256 a2c3627cecf955eb9ab8c8dedf72e62a5698471d88b81ad487f68b346f158607
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_creek_bank_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: Only the target graph changes; all 3218 other complete concepts remain
    identical.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: Private preparation has no actual graph event, session history, forced
    canary or maintained application; final applied gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Creek bank soil rather than channel sediment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The native definition and soil parent are retained. The new source explicitly
    sampled a creek bank, supporting this owner without substituting a reservoir margin
    or stream-water identity. The unclassified GOLD path does not add an explicit
    absence-of-classification requirement to the maintained definition.
- assessment_id: A2
  area: graph
  topic: Controlled responses with conflicting metal directions
  outcome: supported
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The selected Br2 SIP experiment separates sulfate depletion, nickel and
    cobalt decreases, and uranium release. Endpoints are descriptive means from three
    microcosms per arm. No pairwise P value, field reduction rate, uranium immobilization,
    precipitation mechanism or taxon-specific cause is invented.
- assessment_id: A3
  area: provenance
  topic: Original source and complete concept conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The ten-page original matches PMID20363796, DOI10.1128/AEM.00051-10 and
    the published title and year. Original selected Methods, Results, Figure 5 and
    Table 3 were inspected. Only the private target graph field changes; its source
    units, broader parent and all unrelated complete concepts remain unchanged.
actions:
- action_id: A1
  description: Re-prove and apply the creek-bank graph on the later actual base.
  finding_ids: []
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve the exact source mint, soil parent, excluded water-body synonym and one
    ORGANISM observation.
  - Append an actual graph event and append-only session history.
  - Inspect a forced canary retaining the Br2 SIP scope and opposite uranium response.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner application; no maintained application
  or completion credit.
- Same-agent scientific assessment, not independent peer review or raw-data reanalysis.
- One contaminated creek-bank site and three laboratory microcosms per arm; site-level
  replication, random assignment and blinding were not reported in the inspected Methods.
- The selected experiment is the labelled-acetate Br2 SIP treatment. Results from
  Br1, unlabelled Br2, field radiotracer measurements and lactate treatments are not
  combined into this intervention.
- No sterile or inhibitor comparison isolates microbial mediation. Sulfate concentrations
  include net desorption and consumption; metal concentrations do not distinguish
  precipitation, adsorption or cellular binding. Initial pH was adjusted, but pH was
  not held constant during incubation.
- No exact pairwise statistical test is supplied for the selected endpoint contrasts.
  The graph reports observed treatment directions without manufacturing significance.
- Only the source sections and figures listed in scope were assessed. Taxon phylogenies,
  gene sequences, all supplementary data and the full bibliography were not reviewed.
- The publisher original is marked All Rights Reserved and remains in private local
  staging. It was not registered for Drive publication or called shared. Catalog list
  returned empty; the get command failed generically, which is not treated as a verified
  catalog miss.
- Krieg2021 was screened as a separate lead but supplies no edge in this graph. Its
  original page 3 has overlapping extracted text requiring visual verification before
  use.
- Baseline full QC failed an unrelated TSV representation assertion; its exact repair
  and focused regressions passed. Full applied QC remains pending.
links:
- https://doi.org/10.1128/AEM.00051-10
- https://pubmed.ncbi.nlm.nih.gov/20363796/
- https://doi.org/10.3389/fmicb.2023.1108025
related_reviews: []
```
