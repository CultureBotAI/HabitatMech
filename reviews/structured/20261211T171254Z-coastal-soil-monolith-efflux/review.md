# Coastal soil: monolith transfer and carbon dioxide efflux

- Review: 20261211T171254Z-coastal-soil-monolith-efflux
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T17:11:13.624690Z
- Finished UTC: 2026-12-11T17:12:54Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bounded graph records lower surface CO2 efflux after coastal forest soil monoliths were relocated from Upland to Lowland. The graph preserves the complete destination intervention and the measured mixed-source flux, without assigning a salinity-specific or microbial mediator.

## Scope And Provenance

Whole maintained record, exact native inputs, all candidate graph components, original Methods and selected Results/Discussion, and the complete projected record.

Selection: One coastal-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b7fb94216a | data/habitats/terrestrial/coastal_soil.yaml | generated | coastal soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.b7fb94216a | Terminal exit 0; log SHA256 3c848a722b7b59271d5ef069f6d3026ab8296f256ec2086580e70e4d9297e445 |
| baseline-strict | passed | True | habitatmech:GOLD.b7fb94216a | Terminal exit 0; log SHA256 2fbc919425c6cf45bdceeed1cf6ef33fa659fdb419bf2bafd545ddb58db16c0c |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.b7fb94216a | One owner changes only causal_graphs; 3218 other concepts are unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.b7fb94216a | No actual graph event, session history, forced canary or maintained application. Full applied gates remain pending. |

## Scientific And Domain Assessments

### Coastal material and independent source units

identity: supported. Targets: habitatmech:GOLD.b7fb94216a.

The explicitly coastal forest soil is an instance of the broader material owner. The sea-coast landform remains distinct. Source vocabulary nodes, BioSamples and study memberships retain their different meanings.

### Destination intervention and measured endpoint

graph: supported. Targets: habitatmech:GOLD.b7fb94216a.

The intervention changes the receiving environment as a package. The endpoint is measured surface CO2 efflux, without a microbial/root partition or independently resolved gas transport. No environmental or taxonomic mediator is assigned.

### Projection and source limitations

provenance: supported. Targets: habitatmech:GOLD.b7fb94216a.

All non-graph fields, source counts and existing events are preserved. Scientific inputs equal committed 89e2cbdf4 despite unrelated review metadata in the worktree. The original manuscript limitations remain explicit; its captions are not treated as inspected plots.

## Findings

### F1: Coastal soil lacks a bounded field-transplant response graph

minor / open / confirmed; issue key: coastal-soil-monolith-efflux-gap.

Add the observed whole-destination response while preserving source-material identity, control treatment, replication and unpartitioned CO2 efflux.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded graph against the actual later base.

- Preserve current material identity and all non-graph fields.
- Append an actual graph event and append-only session history.
- Inspect the forced canary and retain the complete-destination treatment and unpartitioned endpoint.
- Pass native causal, strict, evidence, history, reproduction, rendering and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole owner and exact native rows | supports | The owner denotes soil bordering the sea, with soil as its broader parent. Two GOLD nodes share the exact path; their frozen zero organism count is omitted. Eighteen API BioSamples and one study are separate inventories, and the study has eight path memberships, not eight independent studies. No exact-path triad row is present. A descendant acid-sulfate-soil retirement is contextual, not an owner attestation. |
| E2 | https://doi.org/10.1016/j.soilbio.2022.108675; Original Methods 2.1-2.3 | supports | Coastal forest soil monoliths at SERC were transplanted from the Downstream Upland plot to its adjacent Lowland plot, with within-Upland resettled controls. Four monoliths per combination, root-ingrowth barriers, clipped collar vegetation and repeated closed-chamber measurements define the experiment. |
| E3 | https://doi.org/10.1016/j.soilbio.2022.108675; Original Methods 2.5.2 and Results 3.2.4 | supports | The manuscript reports lower CO2 efflux after Upland-to-Lowland transfer than after within-Upland resettling. Repeated collar sampling is addressed by a mixed model. Only the qualitative whole-destination treatment response is retained; inconsistent percentage statements are excluded. |
| E4 | https://doi.org/10.1016/j.soilbio.2022.108675; Original Discussion 4.1-4.3 and page 17 | supports | Osmotic, redox, nutrient and disturbance-legacy mediation are hypotheses. One watershed and one selected plot pair limit extrapolation. Page 17 contains captions without the plots and its first Figure 3 sentence conflicts with the remaining treatment description; no Figure 3 visual confirmation is claimed. |
| E5 | src/habitatmech/seed.py; Complete isolated native-corpus proof | supports | The candidate changes only causal_graphs for coastal soil. All other target fields and all 3218 other complete concepts remain identical. Candidate schema validation, baseline strict validation and the closed-schema projected write pass. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner batch; no maintained application or completion credit.
- Same-agent scientific assessment, not independent peer review or reanalysis of the original flux data.
- Four monolith replicates per treatment within one selected origin-destination plot pair; no independent coastal landscape replication.
- The source manuscript has inconsistent percentage language and a conflicting first Figure 3 caption sentence. Only the explicit qualitative Results comparison is represented.
- Actual figure plots are unavailable in the inspected manuscript. Page 17 captions were visually read; Figure 3 itself was not.
- The observed efflux is not partitioned into microbial and remaining-root contributions; no isolated salinity, water, nutrient, osmotic or redox mediation is inferred.
- The original OSTI PDF and Crossref metadata have verified local registrations with publication pending; no shared-copy claim is made.
- Hidden/ignored-inclusive native review searches found no matching owner/path or former sea-coast target ID. The repository-wide filename search found only the two maintained records; contextual references outside these scoped searches are not ruled out.
- Baseline full QC failed one TSV representation assertion; the exact repair and three regression tests passed. Full applied QC is still pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T171254Z-coastal-soil-monolith-efflux
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coastal soil: monolith transfer and carbon dioxide efflux'
started_at: '2026-12-11T17:11:13.624690Z'
finished_at: '2026-12-11T17:12:54Z'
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
summary: A bounded graph records lower surface CO2 efflux after coastal forest soil
  monoliths were relocated from Upland to Lowland. The graph preserves the complete
  destination intervention and the measured mixed-source flux, without assigning a
  salinity-specific or microbial mediator.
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
  - path: data/habitats/terrestrial/coastal_soil.yaml
    sha256: 0d6795a3bb48308ba1960abde34d24d14f56b50ebd288f5b9dd18696e1ce2abd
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
- target_id: habitatmech:GOLD.b7fb94216a
  path: data/habitats/terrestrial/coastal_soil.yaml
  label: coastal soil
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
    path: curation/causal_graphs/coastal_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained record, exact native inputs, all candidate graph components,
    original Methods and selected Results/Discussion, and the complete projected record.
  selection: One coastal-soil owner outside the frozen thirty-owner application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b7fb94216a
  exclusions:
  - target: Other transplant comparisons, soil-chemistry responses and mechanistic
      hypotheses
    reason: Only the Upland-to-Lowland versus within-Upland efflux comparison is represented.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole owner and exact native rows
  summary: The owner denotes soil bordering the sea, with soil as its broader parent.
    Two GOLD nodes share the exact path; their frozen zero organism count is omitted.
    Eighteen API BioSamples and one study are separate inventories, and the study
    has eight path memberships, not eight independent studies. No exact-path triad
    row is present. A descendant acid-sulfate-soil retirement is contextual, not an
    owner attestation.
  accessed_at: '2026-12-11T17:12:54Z'
  support: supports
  snapshot_sha256: 39c2a534c7b517952e3b40108691919c9a3bca91f5400ebf4ccf9686dee09cff
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108675
  locator: Original Methods 2.1-2.3
  summary: Coastal forest soil monoliths at SERC were transplanted from the Downstream
    Upland plot to its adjacent Lowland plot, with within-Upland resettled controls.
    Four monoliths per combination, root-ingrowth barriers, clipped collar vegetation
    and repeated closed-chamber measurements define the experiment.
  accessed_at: '2026-12-11T17:12:54Z'
  support: supports
  snapshot_sha256: 96e779bbf6d81f70985cea36829e7effb228f2260dbb112e9a91f5e88a60bbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108675
  locator: Original Methods 2.5.2 and Results 3.2.4
  summary: The manuscript reports lower CO2 efflux after Upland-to-Lowland transfer
    than after within-Upland resettling. Repeated collar sampling is addressed by
    a mixed model. Only the qualitative whole-destination treatment response is retained;
    inconsistent percentage statements are excluded.
  accessed_at: '2026-12-11T17:12:54Z'
  support: supports
  snapshot_sha256: 96e779bbf6d81f70985cea36829e7effb228f2260dbb112e9a91f5e88a60bbd2
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108675
  locator: Original Discussion 4.1-4.3 and page 17
  summary: Osmotic, redox, nutrient and disturbance-legacy mediation are hypotheses.
    One watershed and one selected plot pair limit extrapolation. Page 17 contains
    captions without the plots and its first Figure 3 sentence conflicts with the
    remaining treatment description; no Figure 3 visual confirmation is claimed.
  accessed_at: '2026-12-11T17:12:54Z'
  support: supports
  snapshot_sha256: 96e779bbf6d81f70985cea36829e7effb228f2260dbb112e9a91f5e88a60bbd2
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete isolated native-corpus proof
  summary: The candidate changes only causal_graphs for coastal soil. All other target
    fields and all 3218 other complete concepts remain identical. Candidate schema
    validation, baseline strict validation and the closed-schema projected write pass.
  accessed_at: '2026-12-11T17:12:54Z'
  support: supports
  snapshot_sha256: cd42c815cd162d1cb4abf338b3ad5b38cb06f01d22fcfc67a21c27790b73a58d
findings:
- finding_id: F1
  issue_key: coastal-soil-monolith-efflux-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Coastal soil lacks a bounded field-transplant response graph
  description: Add the observed whole-destination response while preserving source-material
    identity, control treatment, replication and unpartitioned CO2 efflux.
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; not a schema
    or habitat-identity defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/coastal-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Terminal exit 0; log SHA256 3c848a722b7b59271d5ef069f6d3026ab8296f256ec2086580e70e4d9297e445
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/coastal_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: Terminal exit 0; log SHA256 2fbc919425c6cf45bdceeed1cf6ef33fa659fdb419bf2bafd545ddb58db16c0c
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_coastal_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: One owner changes only causal_graphs; 3218 other concepts are unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: No actual graph event, session history, forced canary or maintained application.
    Full applied gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Coastal material and independent source units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E2
  summary: The explicitly coastal forest soil is an instance of the broader material
    owner. The sea-coast landform remains distinct. Source vocabulary nodes, BioSamples
    and study memberships retain their different meanings.
- assessment_id: A2
  area: graph
  topic: Destination intervention and measured endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The intervention changes the receiving environment as a package. The endpoint
    is measured surface CO2 efflux, without a microbial/root partition or independently
    resolved gas transport. No environmental or taxonomic mediator is assigned.
- assessment_id: A3
  area: provenance
  topic: Projection and source limitations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E4
  - E5
  summary: All non-graph fields, source counts and existing events are preserved.
    Scientific inputs equal committed 89e2cbdf4 despite unrelated review metadata
    in the worktree. The original manuscript limitations remain explicit; its captions
    are not treated as inspected plots.
actions:
- action_id: A1
  description: Re-prove and apply the bounded graph against the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve current material identity and all non-graph fields.
  - Append an actual graph event and append-only session history.
  - Inspect the forced canary and retain the complete-destination treatment and unpartitioned
    endpoint.
  - Pass native causal, strict, evidence, history, reproduction, rendering and full
    quality gates, then save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner batch; no maintained application
  or completion credit.
- Same-agent scientific assessment, not independent peer review or reanalysis of the
  original flux data.
- Four monolith replicates per treatment within one selected origin-destination plot
  pair; no independent coastal landscape replication.
- The source manuscript has inconsistent percentage language and a conflicting first
  Figure 3 caption sentence. Only the explicit qualitative Results comparison is represented.
- Actual figure plots are unavailable in the inspected manuscript. Page 17 captions
  were visually read; Figure 3 itself was not.
- The observed efflux is not partitioned into microbial and remaining-root contributions;
  no isolated salinity, water, nutrient, osmotic or redox mediation is inferred.
- The original OSTI PDF and Crossref metadata have verified local registrations with
  publication pending; no shared-copy claim is made.
- Hidden/ignored-inclusive native review searches found no matching owner/path or
  former sea-coast target ID. The repository-wide filename search found only the two
  maintained records; contextual references outside these scoped searches are not
  ruled out.
- Baseline full QC failed one TSV representation assertion; the exact repair and three
  regression tests passed. Full applied QC is still pending.
links:
- https://doi.org/10.1016/j.soilbio.2022.108675
- https://www.osti.gov/pages/servlets/purl/2282110
- https://pubmed.ncbi.nlm.nih.gov/35893548/
```
