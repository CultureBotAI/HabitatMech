# Manure-fertilized soil: management-response graph and citation audit

- Review: 20261210T193609Z-manure-fertilized-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:34:45Z
- Finished UTC: 2026-12-10T19:36:09Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The private three-edge graph has primary support for community-structure responses to an integrated manure/mineral management regime. A mismatched citation PMID requires correction in two maintained notes. No graph or note repair has yet been applied; full publication QC remains unavailable.

## Scope And Provenance

Whole manure-fertilized soil record, native source/parent projection, existing citation identities and every edge of the prospective DOK management graph.

Selection: One additional graphless record from the frozen soil-priority inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 129cfe47dc079d71690b6342d06d0fb113ab9b89.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f4b3e65e7c | data/habitats/terrestrial/manure_fertilized.yaml | generated | manure-fertilized soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete current target strict validation | passed | True | habitatmech:GOLD.f4b3e65e7c | The complete current record scanned with zero structural errors. |
| Private management graph validation | passed | True | habitatmech:GOLD.f4b3e65e7c | One private three-edge graph validated and fully read. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.f4b3e65e7c | Earlier retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Manure-amended soil material

identity: supported. Targets: habitatmech:GOLD.f4b3e65e7c.

Maintain the minted soil identity, definition, soil parent, source count and adjective exclusion. The supporting sources describe manure-amended soils; no grounding or parent repair is warranted in this bounded assessment.

### PMID and DOI correspondence

evidence: concern. Targets: habitatmech:GOLD.f4b3e65e7c.

Correct PMID 25537048 to PMID 25350160 in each maintained note; preserve the intended DOI and all other cells.

### Integrated management and community structure

graph: supported. Targets: habitatmech:GOLD.f4b3e65e7c.

The candidate represents CONFYM versus CONMIN and its bacterial and fungal structural endpoints. Unequal nutrient inputs, repeated plots and possible dispersion effects are explicit. No taxon, gene, microbial introduction or isolated nutrient mechanism is inferred.

## Findings

### F1: Manure-fertilized soil notes pair an unrelated PMID with the intended soil-study DOI

major / open / confirmed; issue key: gold-f4b3e65e7c-manure-note-pmid-doi-mismatch.

The decision and definition notes pair PMID 25537048 with DOI 10.1038/ismej.2014.210. The PMID resolves to an unrelated microscopy article; the intended Hartmann soil study is PMID 25350160. The mismatch propagates into generated history and published products.

## Recommended Actions And Acceptance Checks

### A1

Correct the single PMID occurrence in each maintained note and apply the assessed three-edge overlay, then regenerate.

- Append actual native histories for the two note repairs and overlay.
- Inspect a forced canary before complete regeneration; preserve source, identity, definition and parent semantics.
- Pass affected tests, strict target, overlay/history, evidence, ontology, reproduction and site checks; record unavailable publication gates and preserved TSV formatting diagnostics.
- Save a linked finding disposition based on the applied bytes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/manure_fertilized.yaml; Whole record; GOLD row 414, decision 1371, definition 130, source-label exclusion 51, PATHS 3115; exact native source-parent resolver | supports | The minted manure-amended soil identity is UNGROUNDED/REVIEWED and retains the strictly broader soil parent. Twenty ORGANISM assertions derive from two GOLD nodes sharing one canonical path. No biosample-context or triad row, characteristic-taxon projection or graph is present. The definition ADD parent agrees with the native GOLD soil parent. Bounded ignored-inclusive overlay and directly targeted native-review searches found no preceding owner or review. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4409162/fullTextXML; Hartmann et al., DOI 10.1038/ismej.2014.210, PMID 25350160; original JATS DOK Methods, sequencing Methods, selected Statistics, Results diversity paragraphs, Tables 1 and 2 | supports | The randomized DOK field experiment compares whole farming regimes. The selected CONFYM-versus-CONMIN comparison differs in organic inputs and nutrient quantities while using the same conventional plant-protection scheme. Table 2 supports bacterial and fungal community-structure differences. Four replicate plots per system and crop were sampled twice; pooled cores and repeated samples are not independent additional field replicates. The private graph does not isolate manure, nutrients, introduced microorganisms or individual taxa as causal mediators. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/25537048/; https://pubmed.ncbi.nlm.nih.gov/25350160/; CBORG Valency direct PMID lookups, original JATS PMID/DOI fields and publisher article identity | supports | Stored PMID 25537048 identifies an unrelated microscopy/Nobel Prize article with DOI 10.1051/medsci/20143012021. The intended soil study is PMID 25350160, paired explicitly with DOI 10.1038/ismej.2014.210 in the original JATS and confirmed by Valency and the publisher. |
| E4 | https://www.sciencedirect.com/science/article/pii/S0038071715001777; Sun et al., DOI 10.1016/j.soilbio.2015.05.007; publisher bibliographic identity and abstract | supports | The second DOI in the maintained notes identifies the intended livestock-manure and long-term fertilization study. This limited inspection confirms its identity and habitat context; its full experimental methods and quantitative outcomes are not used to construct graph edges. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2407; New issue body and OPEN-state readback after open/closed record-ID and PMID searches | supports | The exact citation mismatch is recorded as issue #2407. Correct one PMID occurrence in each of two maintained notes, retaining the intended DOI and every other table cell. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The private candidate does not yet increase maintained coverage.
- Four plots per system and crop, sampled twice, are not eight independent field replicates. The whole experiment uses 40 plots and 80 repeated samples; only two of the five systems supply the selected comparison.
- The selected contrast is a combined management intervention with unequal nutrient inputs. Manure-only, nutrient-specific and introduced-microorganism mediation are untested.
- Between-regime multivariate differences can include dispersion; the graph does not assert a pure centroid shift, increased richness, absolute biomass or metabolic activity.
- The article describes 16S V1-V3 in Methods and V1-V2 in the processed Results; the graph uses the unambiguous broader 16S-marker description.
- The original JATS carries CC BY-NC-SA 3.0. Shared-library ingest is durable locally but Drive publication is pending (exit 2); the article is not reported shared. Metadata registration has separate receipts.
- Publisher identity and abstract were inspected for the second cited Sun study; its quantitative results and full methods are not relied on.
- The full underlying GOLD genome/sample inventory was not reanalyzed; source counts retain their native unit.
- Trusted-base whitespace checks report preserved empty terminal fields in earlier citation-repair rows. No clean branch-wide result or complete publication QC is claimed.
- Exact historical input bytes verified at 129cfe47dc079d71690b6342d06d0fb113ab9b89.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T193609Z-manure-fertilized-soil-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Manure-fertilized soil: management-response graph and citation audit'
started_at: '2026-12-10T19:34:45Z'
finished_at: '2026-12-10T19:36:09Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial scientific assessment by the curation agent,
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The private three-edge graph has primary support for community-structure
  responses to an integrated manure/mineral management regime. A mismatched citation
  PMID requires correction in two maintained notes. No graph or note repair has yet
  been applied; full publication QC remains unavailable.
source:
  git_revision: 129cfe47dc079d71690b6342d06d0fb113ab9b89
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 269771e2e1014aa99f9ebdf00b27d2f4abd74e61f6d1aad9846494611a3e7f4e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 02e7cf5aa0c6421897e623e2d6775a780bd9876f4b51c638e27865a57b282a19
    role: context
  - path: curation/term_requests.tsv
    sha256: 34fa9d897e878e356ceae38bbefa4f697303b4dbaeb1a1aca0041952e62aa102
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/manure_fertilized.yaml
    sha256: d99e06f9f52d126d12f0dab3c6fb2e6249ecb03a4c3c76161b017c48e83d46dc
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.f4b3e65e7c
  path: data/habitats/terrestrial/manure_fertilized.yaml
  label: manure-fertilized soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Prospective mechanism overlay
scope:
  description: Whole manure-fertilized soil record, native source/parent projection,
    existing citation identities and every edge of the prospective DOK management
    graph.
  selection: One additional graphless record from the frozen soil-priority inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  exclusions:
  - target: Agricultural bulk-soil record, universal manure responses, microbial introduction,
      individual taxa and enzyme mediation
    reason: These are not established by the selected combined management comparison.
      The bulk-soil record was only screened and is not counted as scientifically
      assessed.
checks:
- check_id: C1
  name: Complete current target strict validation
  command: just validate-strict data/habitats/terrestrial/manure_fertilized.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The complete current record scanned with zero structural errors.
- check_id: C2
  name: Private management graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/manure-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: One private three-edge graph validated and fully read.
- check_id: C3
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: Earlier retained-base publication block remains unresolved; no full-QC
    or whole-corpus scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/manure_fertilized.yaml
  locator: Whole record; GOLD row 414, decision 1371, definition 130, source-label
    exclusion 51, PATHS 3115; exact native source-parent resolver
  summary: The minted manure-amended soil identity is UNGROUNDED/REVIEWED and retains
    the strictly broader soil parent. Twenty ORGANISM assertions derive from two GOLD
    nodes sharing one canonical path. No biosample-context or triad row, characteristic-taxon
    projection or graph is present. The definition ADD parent agrees with the native
    GOLD soil parent. Bounded ignored-inclusive overlay and directly targeted native-review
    searches found no preceding owner or review.
  accessed_at: '2026-12-10T19:36:09Z'
  support: supports
  snapshot_sha256: 4323a7dff8cdd9000d29e1604ff750ab684dcc4f3d42458ef13cc6e57af49cfd
- evidence_id: E2
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4409162/fullTextXML
  locator: Hartmann et al., DOI 10.1038/ismej.2014.210, PMID 25350160; original JATS
    DOK Methods, sequencing Methods, selected Statistics, Results diversity paragraphs,
    Tables 1 and 2
  summary: The randomized DOK field experiment compares whole farming regimes. The
    selected CONFYM-versus-CONMIN comparison differs in organic inputs and nutrient
    quantities while using the same conventional plant-protection scheme. Table 2
    supports bacterial and fungal community-structure differences. Four replicate
    plots per system and crop were sampled twice; pooled cores and repeated samples
    are not independent additional field replicates. The private graph does not isolate
    manure, nutrients, introduced microorganisms or individual taxa as causal mediators.
  accessed_at: '2026-12-10T19:36:09Z'
  support: supports
  snapshot_sha256: 463d87ac78beaf1c317c81094d250ff384c8c28fe91c4fb0bb2cd7834cf345ce
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/25537048/; https://pubmed.ncbi.nlm.nih.gov/25350160/
  locator: CBORG Valency direct PMID lookups, original JATS PMID/DOI fields and publisher
    article identity
  summary: Stored PMID 25537048 identifies an unrelated microscopy/Nobel Prize article
    with DOI 10.1051/medsci/20143012021. The intended soil study is PMID 25350160,
    paired explicitly with DOI 10.1038/ismej.2014.210 in the original JATS and confirmed
    by Valency and the publisher.
  accessed_at: '2026-12-10T19:36:09Z'
  support: supports
  snapshot_sha256: 9db80a4055bc1f26a496c196803f73e63b0411d8423e8e9f6a4767d0683d8920
- evidence_id: E4
  kind: primary_source
  reference: https://www.sciencedirect.com/science/article/pii/S0038071715001777
  locator: Sun et al., DOI 10.1016/j.soilbio.2015.05.007; publisher bibliographic
    identity and abstract
  summary: The second DOI in the maintained notes identifies the intended livestock-manure
    and long-term fertilization study. This limited inspection confirms its identity
    and habitat context; its full experimental methods and quantitative outcomes are
    not used to construct graph edges.
  accessed_at: '2026-12-10T19:36:09Z'
  support: supports
  snapshot_sha256: 8b9d8a4f88b5ca2158261f14a0f638712158ee6eeafb916e9613e84157363e0f
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2407
  locator: New issue body and OPEN-state readback after open/closed record-ID and
    PMID searches
  summary: 'The exact citation mismatch is recorded as issue #2407. Correct one PMID
    occurrence in each of two maintained notes, retaining the intended DOI and every
    other table cell.'
  accessed_at: '2026-12-10T19:36:09Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Manure-amended soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Maintain the minted soil identity, definition, soil parent, source count
    and adjective exclusion. The supporting sources describe manure-amended soils;
    no grounding or parent repair is warranted in this bounded assessment.
- assessment_id: A2
  area: evidence
  topic: PMID and DOI correspondence
  outcome: concern
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Correct PMID 25537048 to PMID 25350160 in each maintained note; preserve
    the intended DOI and all other cells.
- assessment_id: A3
  area: graph
  topic: Integrated management and community structure
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  evidence_ids:
  - E2
  summary: The candidate represents CONFYM versus CONMIN and its bacterial and fungal
    structural endpoints. Unequal nutrient inputs, repeated plots and possible dispersion
    effects are explicit. No taxon, gene, microbial introduction or isolated nutrient
    mechanism is inferred.
findings:
- finding_id: F1
  issue_key: gold-f4b3e65e7c-manure-note-pmid-doi-mismatch
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Manure-fertilized soil notes pair an unrelated PMID with the intended soil-study
    DOI
  description: The decision and definition notes pair PMID 25537048 with DOI 10.1038/ismej.2014.210.
    The PMID resolves to an unrelated microscopy article; the intended Hartmann soil
    study is PMID 25350160. The mismatch propagates into generated history and published
    products.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: The incorrect study identifier misdirects the evidence supporting
    native curation.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2407
actions:
- action_id: A1
  description: Correct the single PMID occurrence in each maintained note and apply
    the assessed three-edge overlay, then regenerate.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained citation or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained citation or mechanism input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Maintained citation or mechanism input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Append actual native histories for the two note repairs and overlay.
  - Inspect a forced canary before complete regeneration; preserve source, identity,
    definition and parent semantics.
  - Pass affected tests, strict target, overlay/history, evidence, ontology, reproduction
    and site checks; record unavailable publication gates and preserved TSV formatting
    diagnostics.
  - Save a linked finding disposition based on the applied bytes.
limitations:
- Same-agent assessment, not independent peer review.
- The private candidate does not yet increase maintained coverage.
- Four plots per system and crop, sampled twice, are not eight independent field replicates.
  The whole experiment uses 40 plots and 80 repeated samples; only two of the five
  systems supply the selected comparison.
- The selected contrast is a combined management intervention with unequal nutrient
  inputs. Manure-only, nutrient-specific and introduced-microorganism mediation are
  untested.
- Between-regime multivariate differences can include dispersion; the graph does not
  assert a pure centroid shift, increased richness, absolute biomass or metabolic
  activity.
- The article describes 16S V1-V3 in Methods and V1-V2 in the processed Results; the
  graph uses the unambiguous broader 16S-marker description.
- The original JATS carries CC BY-NC-SA 3.0. Shared-library ingest is durable locally
  but Drive publication is pending (exit 2); the article is not reported shared. Metadata
  registration has separate receipts.
- Publisher identity and abstract were inspected for the second cited Sun study; its
  quantitative results and full methods are not relied on.
- The full underlying GOLD genome/sample inventory was not reanalyzed; source counts
  retain their native unit.
- Trusted-base whitespace checks report preserved empty terminal fields in earlier
  citation-repair rows. No clean branch-wide result or complete publication QC is
  claimed.
- Exact historical input bytes verified at 129cfe47dc079d71690b6342d06d0fb113ab9b89.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2407
```
