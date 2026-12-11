# Thermokarst pond: definition repair and sediment-temperature example

- Review: 20261211T213938Z-thermokarst-pond-citation-sediment-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T21:37:49.355507Z
- Finished UTC: 2026-12-11T21:39:38Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Private preparation repairs the citation, removes unsupported defining conditions, assigns the aquatic category and adds a scoped sediment-assay graph. The maintained finding remains open until application.

## Scope And Provenance

Whole maintained record and exact native rows; primary citation identities; selected original formation, sampling and experimental evidence; complete private rows, graph and generated projection.

Selection: One graphless owner in the frozen soil-route inventory; its curated identity is a water body.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.19733b3f98 | data/habitats/terrestrial/thermokarst_pond.yaml | generated | thermokarst pond |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.19733b3f98 | Terminal exit0; log SHA256 7f8de1f5c2ef1aacaaf8fffa8a1b0eb08b43d7e4822e063422d1185f1108cc90 |
| baseline-strict | passed | True | habitatmech:GOLD.19733b3f98 | Terminal exit0; log SHA256 8ddb62038444b5d6dc7866fa906d19784b15e61fc8c154a9670090b116285ad0 |
| Complete private two-row and graph proof | passed | True | habitatmech:GOLD.19733b3f98 | All 3218 unrelated complete concepts unchanged; target counts, identity, parent and mapping status preserved. |
| Actual application gates | skipped | True | habitatmech:GOLD.19733b3f98 | No maintained application, actual event/history or forced canary yet. |

## Scientific And Domain Assessments

### Formation-based pond identity and citation repair

identity: concern. Targets: habitatmech:GOLD.19733b3f98.

Retain the source-defined minted pond and pond genus. Correct the reference and category; remove unsupported universal chemistry and community requirements.

### Component-specific experimental response

graph: supported. Targets: habitatmech:GOLD.19733b3f98.

The graph confines causal claims to manipulated incubations and measured net gas endpoints. It neither identifies organism-level mediation nor treats the pond identity as causal.

### Bounded changes and conservation

provenance: supported. Targets: habitatmech:GOLD.19733b3f98.

Exactly two row replacements and one new graph affect one concept. Actual regeneration, category-path migration and append-only history remain pending.

## Findings

### F1: Thermokarst pond has mismatched citation and overconstrained definition

major / open / confirmed; issue key: thermokarst-pond-citation-definition-category.

The PMID is unrelated to the intended DOI. The definition makes measured chemistry and microbial guilds universal identity requirements, while the generated category contradicts the already curated water-body identity. A private two-row repair is prepared but remains unapplied.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the two-row repair and scoped graph.

- Preserve identifier, slug, pond parent, source path and seven ORGANISM assertions.
- Append actual history and graph events, inspect a forced canary and regenerate the complete affected products.
- Handle the aquatic category path through the seeder, inspect stale-path pruning, and run post-commit redirect/site generation.
- Pass strict, causal, evidence, history, labels, corpus and full QC checks; save an applied assessment before resolving issue2468.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; curation/term_requests.tsv; Whole record and exact native source rows | supports | Minted pond owner, pond parent and seven ORGANISM assertions; maintained terrestrial category, universal microbial/chemistry clauses and mismatched citation pair. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/25852654/; Europe PMC bibliographic identity | supports | The stored PMID resolves to a fungal expression-system paper, DOI 10.3389/fmicb.2015.00184. The intended pond DOI resolves to PMID 25926816. |
| E3 | https://doi.org/10.3389/fmicb.2015.00192; Original Introduction, Study Sites and Sampling, Table1 | supports | The selected publication supports pond identity in thawing permafrost, with variable materials and properties; those observations do not define necessary microbial guilds. |
| E4 | https://doi.org/10.1093/femsec/fiw117; Indexed publisher PDF: Methods, Table2, gas Results and relevant Discussion | supports | The selected sediment-temperature comparison supports the bounded net headspace responses. Primary text was read; failed PDF download and screenshot are not counted as acquisition or visual inspection. |
| E5 | src/habitatmech/seed.py; Complete private concept and document comparison | supports | Only the target category, definition, their provenance and graph change; 3218 unrelated complete concepts are unchanged. |

## Limits And Additional Notes

- Private preparation only; no actual curation events, history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- Original GOLD organism memberships are not reconstructed; experimental observations are not a replacement for the seven source assertions.
- Only the selected trough-pond sediment comparison is represented. Net headspace accumulation does not establish field emissions, gross production or a specific microbial mechanism.
- The original experimental paper was read as indexed publisher PDF text. Direct PDF retrieval returned HTTP403 and the screenshot failed; no successful local acquisition or visual table inspection is claimed.
- Absolute rates and a Results-versus-Table2 ranking inconsistency are not used. No separate significance test for the selected trough subset is asserted.
- The publisher corrigendum, DOI10.1093/femsec/fiw202, concerns affiliations and correspondence. It is not treated as an experimental correction.
- The CC BY4.0 definition source was acquired and verified as original XML; registration status is tracked separately.
- A private aquatic-category projection does not prove actual stale-path removal or published URL continuity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T213938Z-thermokarst-pond-citation-sediment-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Thermokarst pond: definition repair and sediment-temperature example'
started_at: '2026-12-11T21:37:49.355507Z'
finished_at: '2026-12-11T21:39:38Z'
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
summary: Private preparation repairs the citation, removes unsupported defining conditions,
  assigns the aquatic category and adds a scoped sediment-assay graph. The maintained
  finding remains open until application.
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
  - path: data/habitats/terrestrial/thermokarst_pond.yaml
    sha256: ef7560de5cf7d43a0cb5dae20fbac27dfd9812ba3f429b79c5958c1223783040
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
- target_id: habitatmech:GOLD.19733b3f98
  path: data/habitats/terrestrial/thermokarst_pond.yaml
  label: thermokarst pond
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
    path: curation/causal_graphs/thermokarst_pond.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained record and exact native rows; primary citation identities;
    selected original formation, sampling and experimental evidence; complete private
    rows, graph and generated projection.
  selection: One graphless owner in the frozen soil-route inventory; its curated identity
    is a water body.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.19733b3f98
  exclusions:
  - target: Polygonal ponds, peat-soil owners and all other habitats
    reason: Distinct contexts are not changed by this preparation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv; curation/term_requests.tsv
  locator: Whole record and exact native source rows
  summary: Minted pond owner, pond parent and seven ORGANISM assertions; maintained
    terrestrial category, universal microbial/chemistry clauses and mismatched citation
    pair.
  accessed_at: '2026-12-11T21:39:38Z'
  support: supports
  snapshot_sha256: 1e250456de2d268817af12a3995e1cd966326728e446e4667f3b0c7ad3d4e056
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/25852654/
  locator: Europe PMC bibliographic identity
  summary: The stored PMID resolves to a fungal expression-system paper, DOI 10.3389/fmicb.2015.00184.
    The intended pond DOI resolves to PMID 25926816.
  accessed_at: '2026-12-11T21:39:38Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2015.00192
  locator: Original Introduction, Study Sites and Sampling, Table1
  summary: The selected publication supports pond identity in thawing permafrost,
    with variable materials and properties; those observations do not define necessary
    microbial guilds.
  accessed_at: '2026-12-11T21:39:38Z'
  support: supports
  snapshot_sha256: c2f27172635fe14dde13e3a1002321dce4efaa1bfc07e463acfa69e9c679786f
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiw117
  locator: 'Indexed publisher PDF: Methods, Table2, gas Results and relevant Discussion'
  summary: The selected sediment-temperature comparison supports the bounded net headspace
    responses. Primary text was read; failed PDF download and screenshot are not counted
    as acquisition or visual inspection.
  accessed_at: '2026-12-11T21:39:38Z'
  support: supports
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept and document comparison
  summary: Only the target category, definition, their provenance and graph change;
    3218 unrelated complete concepts are unchanged.
  accessed_at: '2026-12-11T21:39:38Z'
  support: supports
  snapshot_sha256: 1582987420cb37a56e5bfea0f2e8ccd3bc3964998ac28d3d8d483beecec57612
findings:
- finding_id: F1
  issue_key: thermokarst-pond-citation-definition-category
  category: provenance
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Thermokarst pond has mismatched citation and overconstrained definition
  description: The PMID is unrelated to the intended DOI. The definition makes measured
    chemistry and microbial guilds universal identity requirements, while the generated
    category contradicts the already curated water-body identity. A private two-row
    repair is prepared but remains unapplied.
  target_ids:
  - habitatmech:GOLD.19733b3f98
  field_paths:
  - definition
  - habitat_category
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  evidence_ids:
  - E1
  - E2
  - E3
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed bibliographic provenance defect; insufficient inspected
    support for the specific definition is kept separate from a claim that the habitat
    cannot exist.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2468
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/thermokarst-pond-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.19733b3f98
  summary: Terminal exit0; log SHA256 7f8de1f5c2ef1aacaaf8fffa8a1b0eb08b43d7e4822e063422d1185f1108cc90
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/thermokarst_pond.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.19733b3f98
  summary: Terminal exit0; log SHA256 8ddb62038444b5d6dc7866fa906d19784b15e61fc8c154a9670090b116285ad0
- check_id: C3
  name: Complete private two-row and graph proof
  command: uv run python .temp/soil-causal-20261210/prepare_and_prove_thermokarst_pond.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.19733b3f98
  summary: All 3218 unrelated complete concepts unchanged; target counts, identity,
    parent and mapping status preserved.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.19733b3f98
  summary: No maintained application, actual event/history or forced canary yet.
assessments:
- assessment_id: A1
  area: identity
  topic: Formation-based pond identity and citation repair
  outcome: concern
  target_ids:
  - habitatmech:GOLD.19733b3f98
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Retain the source-defined minted pond and pond genus. Correct the reference
    and category; remove unsupported universal chemistry and community requirements.
- assessment_id: A2
  area: graph
  topic: Component-specific experimental response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.19733b3f98
  evidence_ids:
  - E4
  summary: The graph confines causal claims to manipulated incubations and measured
    net gas endpoints. It neither identifies organism-level mediation nor treats the
    pond identity as causal.
- assessment_id: A3
  area: provenance
  topic: Bounded changes and conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.19733b3f98
  evidence_ids:
  - E1
  - E5
  summary: Exactly two row replacements and one new graph affect one concept. Actual
    regeneration, category-path migration and append-only history remain pending.
actions:
- action_id: A1
  description: Re-prove and apply the two-row repair and scoped graph.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.19733b3f98
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition or citation owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/thermokarst_pond.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve identifier, slug, pond parent, source path and seven ORGANISM assertions.
  - Append actual history and graph events, inspect a forced canary and regenerate
    the complete affected products.
  - Handle the aquatic category path through the seeder, inspect stale-path pruning,
    and run post-commit redirect/site generation.
  - Pass strict, causal, evidence, history, labels, corpus and full QC checks; save
    an applied assessment before resolving issue2468.
limitations:
- Private preparation only; no actual curation events, history or completion credit.
- Same-agent assessment, not independent peer review or raw-data reanalysis.
- Original GOLD organism memberships are not reconstructed; experimental observations
  are not a replacement for the seven source assertions.
- Only the selected trough-pond sediment comparison is represented. Net headspace
  accumulation does not establish field emissions, gross production or a specific
  microbial mechanism.
- The original experimental paper was read as indexed publisher PDF text. Direct PDF
  retrieval returned HTTP403 and the screenshot failed; no successful local acquisition
  or visual table inspection is claimed.
- Absolute rates and a Results-versus-Table2 ranking inconsistency are not used. No
  separate significance test for the selected trough subset is asserted.
- The publisher corrigendum, DOI10.1093/femsec/fiw202, concerns affiliations and correspondence.
  It is not treated as an experimental correction.
- The CC BY4.0 definition source was acquired and verified as original XML; registration
  status is tracked separately.
- A private aquatic-category projection does not prove actual stale-path removal or
  published URL continuity.
links:
- https://doi.org/10.3389/fmicb.2015.00192
- https://pubmed.ncbi.nlm.nih.gov/25852654/
- https://pubmed.ncbi.nlm.nih.gov/25926816/
- https://doi.org/10.1093/femsec/fiw117
- https://doi.org/10.1093/femsec/fiw202
- https://github.com/CultureBotAI/HabitatMech/issues/2468
related_reviews: []
```
