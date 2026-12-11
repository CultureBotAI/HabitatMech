# Loam grassland soil: bounded pH-treatment effect on the assay N2O ratio

- Review: 20261211T144458Z-loam-grassland-ph-assay
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T14:42:42.242837Z
- Finished UTC: 2026-12-11T14:44:58Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Original Methods and Figures 1-2 support a lower operational N2O ratio at pH 8 versus pH 5 in two grassland loams. The graph retains strong-acid/base treatment, pooled-site laboratory replication and indirect denitrification-potential measurement. It does not claim a field emission or enzyme mechanism.

## Scope And Provenance

Whole maintained qualified loam-grassland record, authoritative native rows, both proposed edges and original Methods/Results/figures.

Selection: Current qualified loam-grassland owner, outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7e1f0d46a2 | data/habitats/terrestrial/loam_grassland_soil.yaml | generated | loam grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.7e1f0d46a2 | Terminal exit 0; log SHA256 fdf9eb282be70987a1b941170c6773955cd015d55df5a12078188cac83a5bf34 |
| baseline-strict | passed | True | habitatmech:GOLD.7e1f0d46a2 | Terminal exit 0; log SHA256 d9d1419054f664f33354b8a2c5cea8a4580d838aa95d35eb86269a02ea1689fb |
| Complete native projection comparison | passed | True | habitatmech:GOLD.7e1f0d46a2 | One graph-only change; 3218 other complete concepts unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.7e1f0d46a2 | Private preparation only; actual history, canary, regeneration and applied checks remain pending. |

## Scientific And Domain Assessments

### Qualified soil identity and actual study texture

identity: supported. Targets: habitatmech:GOLD.7e1f0d46a2.

Both selected natural-grassland soils are measured loams, compatible with the native texture and land-use combination. The original GOLD observations are not identified with these experimental samples.

### Treatment contrast and operational endpoint

graph: supported. Targets: habitatmech:GOLD.7e1f0d46a2.

The two selected sites support the pH 8 versus pH 5 contrast under the stated assay conditions. An acetylene-based potential ratio is distinct from direct N2 measurement, field N2O flux and a demonstrated nitrous-oxide-reductase mechanism.

### Counts, replication and extrapolation

provenance: supported. Targets: habitatmech:GOLD.7e1f0d46a2.

Preserve native counts and labels. Laboratory triplicates are subsamples of mixed site material. Clay percentage differences between sampled soils were observational and are not given causal edges.

## Findings

### F1: Loam grassland soil lacks a scoped pH-assay response graph

minor / open / confirmed; issue key: loam-grassland-ph-assay-causal-graph-gap.

Add the experimentally scoped context and lower-assay-ratio edges. Retain the particular pH contrast, indirect endpoint and treatment-chemistry limits. The prepared graph is not yet in the maintained corpus.

## Recommended Actions And Acceptance Checks

### A1

Apply the graph after re-proving the actual later base.

- Re-prove on the actual post-batch base and preserve every unrelated record field.
- Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
- Inspect the forced canary; retain assay, pH-contrast, texture and replication limits.
- Pass causal, strict, evidence, history, reproduction, render and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/loam_grassland_soil.yaml; Whole native record and exact authoritative input rows | supports | The qualified minted soil-material identity retains loam and grassland-soil parents, a qualified exact synonym and two GOLD ORGANISM observations. The separate raw BioSample count is 18 and is not added to the attestation count. Bare Grasslands remains excluded as an exact synonym. |
| E2 | https://doi.org/10.3389/fsoil.2024.1342986; Original publisher HTML: Methods and Table 1 | supports | Two natural-grassland soils were analytically classified as loam, with natural pH 7.7 and 7.8. Cores were mixed within sites. Nutrient-amended slurries were adjusted with strong acid/base; triplicate bottles are laboratory subsamples. Acetylene inhibition estimates total denitrification potential from N2O accumulation, while separate bottles estimate N2O production potential. |
| E3 | https://doi.org/10.3389/fsoil.2024.1342986; Original Figure 1, visually inspected with Methods and Results | supports | The two loam panels distinguish total denitrification potential and its N2O component across assay pH. Colored N2 portions are derived by the assay method; N2 was not directly measured. The two soils have different response shapes and total potentials, precluding a universal magnitude or texture-only causal attribution. |
| E4 | https://doi.org/10.3389/fsoil.2024.1342986; Original Figure 2, visually inspected with Results | supports | Both loam series show lower operational N2O ratios at pH 8 than at pH 5. This selected contrast is not a strictly monotonic response over the complete pH range. The figure does not supply a separate pairwise significance claim for this selected contrast. |
| E5 | src/habitatmech/seed.py; One-owner isolated complete-corpus proof | supports | The candidate passes causal-schema validation and the maintained target passes strict validation. Only causal_graphs changes in the projection; 3218 other complete concepts and all other target fields are preserved. |
| E6 | reviews/structured; Ignored-inclusive exact-target search | supports | All 4954 files in the maintained structured-review tree were traversed, including hidden and ignored files. No exact target or contextual identifier match was found. This search is limited to that tree and that identifier. |

## Limits And Additional Notes

- Private partial preparation outside the frozen thirty-owner application and twenty-eight-review save plan; no maintained edit or completion credit.
- Same-agent review, not independent peer review. Original Methods, Results, Discussion and Figures 1-2 were inspected; raw data and supplementary modeling were not reanalyzed.
- This is a nutrient-amended slurry assay using strong acid/base additions. Effects on properties besides pH cannot be separated from the treatment.
- N2 production was not directly measured. The operational ratio uses separate N2O-production and acetylene-inhibition assays, with their methodological assumptions.
- The selected pH contrast is qualitative. No universal monotonic response, extrapolation to all grassland loams, field-emission reduction, independent enzyme mechanism or pairwise significance is assigned.
- The six-site study includes loam, sand and sandy loam, not clay-texture soil. Its clay-fraction association does not support a causal clay-soil mechanism.
- The original CC-BY-4.0 HTML was registered with verified local bytes and exit 2, meaning Drive publication pending. Original figures are retained with their publisher URLs and license; their separate registration receipts record actual status.
- The full clean-baseline quality gate remains active. Applied events, history, regeneration and quality gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T144458Z-loam-grassland-ph-assay
kind: record
repository: CultureBotAI/HabitatMech
title: 'Loam grassland soil: bounded pH-treatment effect on the assay N2O ratio'
started_at: '2026-12-11T14:42:42.242837Z'
finished_at: '2026-12-11T14:44:58Z'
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
summary: Original Methods and Figures 1-2 support a lower operational N2O ratio at
  pH 8 versus pH 5 in two grassland loams. The graph retains strong-acid/base treatment,
  pooled-site laboratory replication and indirect denitrification-potential measurement.
  It does not claim a field emission or enzyme mechanism.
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
  - path: data/habitats/terrestrial/loam_grassland_soil.yaml
    sha256: a920b12c368f72ff5c7224702c85e415beecf4ac659e0bb7dce584cc5963db62
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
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
- target_id: habitatmech:GOLD.7e1f0d46a2
  path: data/habitats/terrestrial/loam_grassland_soil.yaml
  label: loam grassland soil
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
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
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
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained qualified loam-grassland record, authoritative native
    rows, both proposed edges and original Methods/Results/figures.
  selection: Current qualified loam-grassland owner, outside the frozen thirty-owner
    application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  exclusions:
  - target: Generic loam, clay soil, sand and sandy-loam records
    reason: This assessment selects the two loams as a bounded qualified grassland
      example. Other owners and study textures require their own review.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/loam_grassland_soil.yaml
  locator: Whole native record and exact authoritative input rows
  summary: The qualified minted soil-material identity retains loam and grassland-soil
    parents, a qualified exact synonym and two GOLD ORGANISM observations. The separate
    raw BioSample count is 18 and is not added to the attestation count. Bare Grasslands
    remains excluded as an exact synonym.
  accessed_at: '2026-12-11T14:44:58Z'
  support: supports
  snapshot_sha256: bf3086e601dc9ff9d8caa7f4e1335ae4244ba0b27a4004835a57443b83e7a474
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: 'Original publisher HTML: Methods and Table 1'
  summary: Two natural-grassland soils were analytically classified as loam, with
    natural pH 7.7 and 7.8. Cores were mixed within sites. Nutrient-amended slurries
    were adjusted with strong acid/base; triplicate bottles are laboratory subsamples.
    Acetylene inhibition estimates total denitrification potential from N2O accumulation,
    while separate bottles estimate N2O production potential.
  accessed_at: '2026-12-11T14:44:58Z'
  support: supports
  snapshot_sha256: a1a7500132e630770545d058ca18ca2eca5d1f4e8390e6c85dc2a963b2a91863
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Original Figure 1, visually inspected with Methods and Results
  summary: The two loam panels distinguish total denitrification potential and its
    N2O component across assay pH. Colored N2 portions are derived by the assay method;
    N2 was not directly measured. The two soils have different response shapes and
    total potentials, precluding a universal magnitude or texture-only causal attribution.
  accessed_at: '2026-12-11T14:44:58Z'
  support: supports
  snapshot_sha256: 4a3cd5f5860b8c248de3e9c1731167b5ed2fd6e73721455cae9d5020c8a99b82
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fsoil.2024.1342986
  locator: Original Figure 2, visually inspected with Results
  summary: Both loam series show lower operational N2O ratios at pH 8 than at pH 5.
    This selected contrast is not a strictly monotonic response over the complete
    pH range. The figure does not supply a separate pairwise significance claim for
    this selected contrast.
  accessed_at: '2026-12-11T14:44:58Z'
  support: supports
  snapshot_sha256: 70a06a550f11e81b9bbf0acdcda6bb158067e36f3783c35fea70eb06f5bdb125
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: One-owner isolated complete-corpus proof
  summary: The candidate passes causal-schema validation and the maintained target
    passes strict validation. Only causal_graphs changes in the projection; 3218 other
    complete concepts and all other target fields are preserved.
  accessed_at: '2026-12-11T14:44:58Z'
  support: supports
  snapshot_sha256: 89c719c325d480801b779f2aa6a80853954db0910127bae0029e5bc9d2dab1e2
- evidence_id: E6
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive exact-target search
  summary: All 4954 files in the maintained structured-review tree were traversed,
    including hidden and ignored files. No exact target or contextual identifier match
    was found. This search is limited to that tree and that identifier.
  accessed_at: '2026-12-11T14:44:58Z'
  support: supports
  snapshot_sha256: 1f53ec30ffc9d529e2af4173675df8ab24d283b14d3d14b33a1d52ba0d360904
findings:
- finding_id: F1
  issue_key: loam-grassland-ph-assay-causal-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Loam grassland soil lacks a scoped pH-assay response graph
  description: Add the experimentally scoped context and lower-assay-ratio edges.
    Retain the particular pH contrast, indirect endpoint and treatment-chemistry limits.
    The prepared graph is not yet in the maintained corpus.
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal, not a schema
    error.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/loam-grassland-ph-drafts/loam_grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: Terminal exit 0; log SHA256 fdf9eb282be70987a1b941170c6773955cd015d55df5a12078188cac83a5bf34
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/loam_grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: Terminal exit 0; log SHA256 d9d1419054f664f33354b8a2c5cea8a4580d838aa95d35eb86269a02ea1689fb
- check_id: C3
  name: Complete native projection comparison
  command: uv run python .temp/soil-causal-20261210/prove_loam_grassland_ph_graph.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: One graph-only change; 3218 other complete concepts unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  summary: Private preparation only; actual history, canary, regeneration and applied
    checks remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified soil identity and actual study texture
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  evidence_ids:
  - E1
  - E2
  summary: Both selected natural-grassland soils are measured loams, compatible with
    the native texture and land-use combination. The original GOLD observations are
    not identified with these experimental samples.
- assessment_id: A2
  area: graph
  topic: Treatment contrast and operational endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The two selected sites support the pH 8 versus pH 5 contrast under the
    stated assay conditions. An acetylene-based potential ratio is distinct from direct
    N2 measurement, field N2O flux and a demonstrated nitrous-oxide-reductase mechanism.
- assessment_id: A3
  area: provenance
  topic: Counts, replication and extrapolation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Preserve native counts and labels. Laboratory triplicates are subsamples
    of mixed site material. Clay percentage differences between sampled soils were
    observational and are not given causal edges.
actions:
- action_id: A1
  description: Apply the graph after re-proving the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.7e1f0d46a2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam_grassland_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove on the actual post-batch base and preserve every unrelated record field.
  - Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
  - Inspect the forced canary; retain assay, pH-contrast, texture and replication
    limits.
  - Pass causal, strict, evidence, history, reproduction, render and full quality
    gates; save a linked applied assessment.
limitations:
- Private partial preparation outside the frozen thirty-owner application and twenty-eight-review
  save plan; no maintained edit or completion credit.
- Same-agent review, not independent peer review. Original Methods, Results, Discussion
  and Figures 1-2 were inspected; raw data and supplementary modeling were not reanalyzed.
- This is a nutrient-amended slurry assay using strong acid/base additions. Effects
  on properties besides pH cannot be separated from the treatment.
- N2 production was not directly measured. The operational ratio uses separate N2O-production
  and acetylene-inhibition assays, with their methodological assumptions.
- The selected pH contrast is qualitative. No universal monotonic response, extrapolation
  to all grassland loams, field-emission reduction, independent enzyme mechanism or
  pairwise significance is assigned.
- The six-site study includes loam, sand and sandy loam, not clay-texture soil. Its
  clay-fraction association does not support a causal clay-soil mechanism.
- The original CC-BY-4.0 HTML was registered with verified local bytes and exit 2,
  meaning Drive publication pending. Original figures are retained with their publisher
  URLs and license; their separate registration receipts record actual status.
- The full clean-baseline quality gate remains active. Applied events, history, regeneration
  and quality gates remain pending.
links:
- https://doi.org/10.3389/fsoil.2024.1342986
- https://www.frontiersin.org/journals/soil-science/articles/10.3389/fsoil.2024.1342986/full
```
