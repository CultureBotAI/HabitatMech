# Temperate forest humus: a bounded water-regime response

- Review: 20261211T181916Z-temperate-humus-water-regime-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T18:17:37.868744Z
- Finished UTC: 2026-12-11T18:19:16Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A separately sampled forest-floor humus preparation supports higher nitrate-N and lower DOC concentrations after a drying-rewetting schedule than after frequent wetting. Original deposited data establish three buckets per arm. The graph retains the complete treatment, its material scope and measured endpoints without inferring a microbial mediator.

## Scope And Provenance

Whole maintained record, exact native rows and prior temperate-humus finding; original study Methods and selected Results/Discussion; rendered Figures 1, 4 and 7; original workbook headers and selected chemistry rows; complete private graph and projection.

Selection: One temperate-humus owner outside the frozen thirty-owner application; a follow-up to prior finding F1.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.415be372cd | data/habitats/terrestrial/humus.yaml | generated | temperate forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.415be372cd | Terminal exit 0; log SHA256 6e1469817f8b67bfefb7c8ed6c0a44c41876c88f32539c39e1e02164c0919dbc |
| baseline-strict | passed | True | habitatmech:GOLD.415be372cd | Terminal exit 0; log SHA256 106f4cb6de0a69044ca5628d95ecbb9d54dac27484c63d19cd1823a09bf70e95 |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.415be372cd | Only target graph changes; all 3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.415be372cd | No maintained application, graph event, session history or forced canary yet. Full applied checks remain pending. |

## Scientific And Domain Assessments

### Humus preparation and climatic setting

identity: supported. Targets: habitatmech:GOLD.415be372cd.

The authors explicitly separate forest-floor humus from mineral soil. Material was composited, screened and mixed with stream water. The temperate assignment is a contextual inference from the Maryland Piedmont deciduous setting, not a direct climate label supplied by the authors. The graph does not claim purified humic material or universal forest-floor responses.

### Measured concentration responses

graph: supported. Targets: habitatmech:GOLD.415be372cd.

Three humus buckets per regime support descriptive day-50 concentration contrasts. Repeated sampling is not independent replication. The complete schedule includes unequal water and solute delivery; separate nitrification, mineralization, cell-lysis or aggregate-disruption causes are not established.

### Original dataset and native conservation

provenance: supported. Targets: habitatmech:GOLD.415be372cd.

The public HydroShare DOI is linked by the original article. The archive CRC and BagIt payload checksums pass, and the original workbook was inspected without modification or recalculation. All target non-graph fields and unrelated complete concepts remain unchanged.

## Findings

### F1: Temperate humus graph is prepared but not applied

minor / open / confirmed; issue key: temperate-humus-causal-evidence-gap.

The Krieg2021 original and deposited data support a bounded water-regime graph for the authors' forest-floor humus preparation. The maintained record still has no graph; application, actual history, forced canary and full applied gates remain pending. Earlier protein-construct questions are not claimed resolved by this separate experiment.

## Recommended Actions And Acceptance Checks

### A1

Apply the prepared temperate-humus graph and reassess the existing gap after actual checks.

- Re-prove against the later actual base, preserving humus identity, parent and separate source units.
- Append actual graph event and append-only session history; inspect a forced canary.
- Retain the three-bucket replication, complete watering-schedule scope and measured-concentration endpoints.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save an applied follow-up linked to F1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole record and exact native input rows | supports | The minted record denotes temperate forest humus with the ENVO humus parent. The organism tally is zero and omitted in generated YAML; a separate snapshot contains 33 BioSamples and one study. These quantities and their units are not substituted for one another. |
| E2 | https://doi.org/10.3390/w13223182; Original Methods 2.1-2.3 and visual Figure 1 | supports | The authors separately sampled forest-floor humus and mineral A-horizon soil. Their prepared humus from a Maryland Piedmont deciduous forest underwent different stream-water addition schedules. Moisture history and water delivery are both part of the intervention. |
| E3 | https://doi.org/10.4211/hs.4478fc64e802496d86badefffe809ab4; Original Dissolved Chem Data sheet rows 2-13 and 82-93; columns A, C-E, M and P | supports | The humus source has three repeatedly sampled bucket IDs per regime. Day-50 nitrate-N concentrations are higher and DOC concentrations lower under the drying-rewetting treatment. These measured-concentration contrasts are separate from estimated porewater masses. |
| E4 | https://doi.org/10.3390/w13223182; Results 3.3, visual Figures 4 and 7, and Discussion 4.1 | supports | The reported porewater mass directions agree with the selected concentration endpoints. Carbon loss through CO2 production and particular microbial mediators are proposed explanations, not directly measured causal intermediates. |
| E5 | src/habitatmech/seed.py; Complete private concept and document comparison | supports | Only target causal_graphs changes. All 3218 other complete concepts and every other target field remain identical; candidate schema, baseline strict schema and closed-schema projection pass. |
| E6 | reviews/structured/20261211T132652Z-forest-humus-evidence-gaps/review.yaml; Prior finding F1 and source-context assessment | supports | The prior temperate-humus enrichment gap remains open until maintained application. This new water-regime experiment avoids the unresolved protein-construct and whole-soil provenance questions of the earlier leads. Tropical and boreal findings are outside this one-owner follow-up. |

## Limits And Additional Notes

- Private preparation only, with no maintained graph application or completion credit. The historical F1 remains open; tropical and boreal F2/F3 are not reassessed or closed.
- Same-agent scientific review, not independent peer review or a full raw-data statistical reanalysis.
- One Maryland watershed and prepared forest-floor humus. The climatic scope is inferred from the deciduous Piedmont setting. The original material is not purified humic compounds and may contain small mineral and organic particles.
- The two schedules differ in drying history and cumulative stream-water delivery. Filtered stream water contains solutes; no equal-solute or equal-total-water control isolates a single moisture mechanism.
- The data show three humus buckets per regime and six storm-deposit buckets. No inference of equal replication across the forty columns is made.
- Original concentration endpoints are used without a new significance test. The article's mass estimates depend on water content and column geometry; only one moisture probe per source-regime was deployed. The graph does not treat derived mass as directly measured cumulative leaching.
- The original extraction contains duplicated hidden text, but rendered Methods and selected figures are legible and were visually inspected. No original was edited.
- All four workbook headers and selected chemistry rows were inspected using read-only ZIP/XML extraction. No workbook was authored, recalculated, exported or reformatted. The spreadsheet authoring runtime is unavailable; it is not required for this source extraction.
- Gene-copy abundances do not establish enzyme activities or nitrification rates. No microbial taxon, protein sequence or mediator-specific intervention is curated.
- The native PMID1912705/DOI10.1007/BF01688652 pair was verified bibliographically; its full Methods remain unavailable from the earlier access attempt and are not used for the new edges.
- The validated article and source data remain local originals. Registration receipts separately record actual Drive publication status; no pending import is called shared.
- Full applied quality gates remain pending after the separately documented baseline TSV repair.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T181916Z-temperate-humus-water-regime-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Temperate forest humus: a bounded water-regime response'
started_at: '2026-12-11T18:17:37.868744Z'
finished_at: '2026-12-11T18:19:16Z'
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
summary: A separately sampled forest-floor humus preparation supports higher nitrate-N
  and lower DOC concentrations after a drying-rewetting schedule than after frequent
  wetting. Original deposited data establish three buckets per arm. The graph retains
  the complete treatment, its material scope and measured endpoints without inferring
  a microbial mediator.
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
  - path: data/habitats/terrestrial/humus.yaml
    sha256: 5ccebc86a37df26bd5bccaeb7ed9bd7347efc6059a104655233a9ea5ed0f125a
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
- target_id: habitatmech:GOLD.415be372cd
  path: data/habitats/terrestrial/humus.yaml
  label: temperate forest humus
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
    path: curation/causal_graphs/humus.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained record, exact native rows and prior temperate-humus
    finding; original study Methods and selected Results/Discussion; rendered Figures
    1, 4 and 7; original workbook headers and selected chemistry rows; complete private
    graph and projection.
  selection: One temperate-humus owner outside the frozen thirty-owner application;
    a follow-up to prior finding F1.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.415be372cd
  exclusions:
  - target: Tropical and boreal humus, field gas fluxes and protein-specific mechanisms
    reason: The source experiment concerns one Maryland deciduous-forest humus preparation
      and measures porewater chemistry.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole record and exact native input rows
  summary: The minted record denotes temperate forest humus with the ENVO humus parent.
    The organism tally is zero and omitted in generated YAML; a separate snapshot
    contains 33 BioSamples and one study. These quantities and their units are not
    substituted for one another.
  accessed_at: '2026-12-11T18:19:16Z'
  support: supports
  snapshot_sha256: 610c40a728a93b752d5a59bfbac840f8197855c682b534914b16216eaa5d077d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/w13223182
  locator: Original Methods 2.1-2.3 and visual Figure 1
  summary: The authors separately sampled forest-floor humus and mineral A-horizon
    soil. Their prepared humus from a Maryland Piedmont deciduous forest underwent
    different stream-water addition schedules. Moisture history and water delivery
    are both part of the intervention.
  accessed_at: '2026-12-11T18:19:16Z'
  support: supports
  snapshot_sha256: 87b5d1338d013a87a0e25c747a94c6486406d32d6671a6c2a6bdbb4fadf04aa5
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4211/hs.4478fc64e802496d86badefffe809ab4
  locator: Original Dissolved Chem Data sheet rows 2-13 and 82-93; columns A, C-E,
    M and P
  summary: The humus source has three repeatedly sampled bucket IDs per regime. Day-50
    nitrate-N concentrations are higher and DOC concentrations lower under the drying-rewetting
    treatment. These measured-concentration contrasts are separate from estimated
    porewater masses.
  accessed_at: '2026-12-11T18:19:16Z'
  support: supports
  snapshot_sha256: bb75b41b5e231a4bde420476bfe5118cab73796ea098d6012763b1d500fba445
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/w13223182
  locator: Results 3.3, visual Figures 4 and 7, and Discussion 4.1
  summary: The reported porewater mass directions agree with the selected concentration
    endpoints. Carbon loss through CO2 production and particular microbial mediators
    are proposed explanations, not directly measured causal intermediates.
  accessed_at: '2026-12-11T18:19:16Z'
  support: supports
  snapshot_sha256: 87b5d1338d013a87a0e25c747a94c6486406d32d6671a6c2a6bdbb4fadf04aa5
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept and document comparison
  summary: Only target causal_graphs changes. All 3218 other complete concepts and
    every other target field remain identical; candidate schema, baseline strict schema
    and closed-schema projection pass.
  accessed_at: '2026-12-11T18:19:16Z'
  support: supports
  snapshot_sha256: 46c71d034375496df52f554e7d746f49cf86c55b84da6ecfe1ed9f6642e7a0ab
- evidence_id: E6
  kind: record_content
  reference: reviews/structured/20261211T132652Z-forest-humus-evidence-gaps/review.yaml
  locator: Prior finding F1 and source-context assessment
  summary: The prior temperate-humus enrichment gap remains open until maintained
    application. This new water-regime experiment avoids the unresolved protein-construct
    and whole-soil provenance questions of the earlier leads. Tropical and boreal
    findings are outside this one-owner follow-up.
  accessed_at: '2026-12-11T18:19:16Z'
  support: supports
  snapshot_sha256: 5699429485dfe57e553c4f833a657dd6afa20f4e44f7a388988665e06a19292e
findings:
- finding_id: F1
  issue_key: temperate-humus-causal-evidence-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Temperate humus graph is prepared but not applied
  description: The Krieg2021 original and deposited data support a bounded water-regime
    graph for the authors' forest-floor humus preparation. The maintained record still
    has no graph; application, actual history, forced canary and full applied gates
    remain pending. Earlier protein-construct questions are not claimed resolved by
    this separate experiment.
  target_ids:
  - habitatmech:GOLD.415be372cd
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Future native overlay, only after source support is established
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Open enrichment gap under the active goal; an absent optional
    graph is not a schema defect, and bounded access/search failures do not prove
    no relevant experiment exists.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261211T132652Z-forest-humus-evidence-gaps
    finding_id: F1
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/temperate-humus-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: Terminal exit 0; log SHA256 6e1469817f8b67bfefb7c8ed6c0a44c41876c88f32539c39e1e02164c0919dbc
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/humus.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: Terminal exit 0; log SHA256 106f4cb6de0a69044ca5628d95ecbb9d54dac27484c63d19cd1823a09bf70e95
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_temperate_humus.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: Only target graph changes; all 3218 other complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.415be372cd
  summary: No maintained application, graph event, session history or forced canary
    yet. Full applied checks remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Humus preparation and climatic setting
  outcome: supported
  target_ids:
  - habitatmech:GOLD.415be372cd
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The authors explicitly separate forest-floor humus from mineral soil. Material
    was composited, screened and mixed with stream water. The temperate assignment
    is a contextual inference from the Maryland Piedmont deciduous setting, not a
    direct climate label supplied by the authors. The graph does not claim purified
    humic material or universal forest-floor responses.
- assessment_id: A2
  area: graph
  topic: Measured concentration responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.415be372cd
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Three humus buckets per regime support descriptive day-50 concentration
    contrasts. Repeated sampling is not independent replication. The complete schedule
    includes unequal water and solute delivery; separate nitrification, mineralization,
    cell-lysis or aggregate-disruption causes are not established.
- assessment_id: A3
  area: provenance
  topic: Original dataset and native conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.415be372cd
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  summary: The public HydroShare DOI is linked by the original article. The archive
    CRC and BagIt payload checksums pass, and the original workbook was inspected
    without modification or recalculation. All target non-graph fields and unrelated
    complete concepts remain unchanged.
actions:
- action_id: A1
  description: Apply the prepared temperate-humus graph and reassess the existing
    gap after actual checks.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.415be372cd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove against the later actual base, preserving humus identity, parent and
    separate source units.
  - Append actual graph event and append-only session history; inspect a forced canary.
  - Retain the three-bucket replication, complete watering-schedule scope and measured-concentration
    endpoints.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save an applied follow-up linked to F1.
limitations:
- Private preparation only, with no maintained graph application or completion credit.
  The historical F1 remains open; tropical and boreal F2/F3 are not reassessed or
  closed.
- Same-agent scientific review, not independent peer review or a full raw-data statistical
  reanalysis.
- One Maryland watershed and prepared forest-floor humus. The climatic scope is inferred
  from the deciduous Piedmont setting. The original material is not purified humic
  compounds and may contain small mineral and organic particles.
- The two schedules differ in drying history and cumulative stream-water delivery.
  Filtered stream water contains solutes; no equal-solute or equal-total-water control
  isolates a single moisture mechanism.
- The data show three humus buckets per regime and six storm-deposit buckets. No inference
  of equal replication across the forty columns is made.
- Original concentration endpoints are used without a new significance test. The article's
  mass estimates depend on water content and column geometry; only one moisture probe
  per source-regime was deployed. The graph does not treat derived mass as directly
  measured cumulative leaching.
- The original extraction contains duplicated hidden text, but rendered Methods and
  selected figures are legible and were visually inspected. No original was edited.
- All four workbook headers and selected chemistry rows were inspected using read-only
  ZIP/XML extraction. No workbook was authored, recalculated, exported or reformatted.
  The spreadsheet authoring runtime is unavailable; it is not required for this source
  extraction.
- Gene-copy abundances do not establish enzyme activities or nitrification rates.
  No microbial taxon, protein sequence or mediator-specific intervention is curated.
- The native PMID1912705/DOI10.1007/BF01688652 pair was verified bibliographically;
  its full Methods remain unavailable from the earlier access attempt and are not
  used for the new edges.
- The validated article and source data remain local originals. Registration receipts
  separately record actual Drive publication status; no pending import is called shared.
- Full applied quality gates remain pending after the separately documented baseline
  TSV repair.
links:
- https://doi.org/10.3390/w13223182
- https://doi.org/10.4211/hs.4478fc64e802496d86badefffe809ab4
- https://pubmed.ncbi.nlm.nih.gov/1912705/
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T132652Z-forest-humus-evidence-gaps
  relationship: One-target follow-up to F1; maintained application pending. F2 and
    F3 remain outside scope.
```
