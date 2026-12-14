# Dried seaweed: unrelated citations and unresolved Sargassum scope

- Review: 20261213T153613Z-dried-seaweed-citations-and-scope
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T15:31:04.409324Z
- Finished UTC: 2026-12-13T15:36:13.126525Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two private evidence-note corrections withdraw unrelated bibliography. Habitat scope and causal evidence remain open; no graph is added or counted.

## Scope And Provenance

One resolved minted source concept and its citation/causal-fit assessment.

Selection: Exact owner in the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ebf302c7ae | data/habitats/terrestrial/dried_seaweeds.yaml | generated | dried seaweed material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.ebf302c7ae | Actual check of one record; log SHA-256 6848a644b307e2dbb6efce0174eb3657bdee64af94770effaa39d551e57b94b6 |
| projection-strict | passed | True | habitatmech:GOLD.ebf302c7ae | Actual check of one record; log SHA-256 e9daba4e61b099e4ef28bae4440b485aa8be7398915ecb5d54f95b8a4d9bdfb2 |
| private-projection-isolation | passed | True | habitatmech:GOLD.ebf302c7ae | Native seeder comparison: 3217 other complete concepts unchanged; only target curation_history changes. Proof SHA-256 c1ba856093be24f7f87051911bad166cd762489ec034ad1a3884104ac5a9f721 |
| maintained-application-and-full-acceptance | unavailable | True | habitatmech:GOLD.ebf302c7ae | Private proposal only. Forced canary, actual session histories, maintained regeneration, products and fresh full QC remain outstanding. Current frozen53 QC does not accept this proposal. |

## Scientific And Domain Assessments

### Material identity and unresolved breadth

identity: concern. Targets: habitatmech:GOLD.ebf302c7ae.

Organic material is a defensible broad genus for dried macroalgal matter. The Sargassum-specific source path versus the general macroalgal definition remains unresolved; the citation repair does not settle stranded versus processed scope, synonyms or category.

### Unrelated definition bibliography

evidence: concern. Targets: habitatmech:GOLD.ebf302c7ae.

Both notes misuse unrelated publication identifiers. The private correction explicitly withdraws their supporting role; it does not silently substitute unrelated experimental kelp for the original GOLD context.

### Counts, source identity and status

provenance: supported. Targets: habitatmech:GOLD.ebf302c7ae.

Retain one source concept, two vocabulary nodes and eight ORGANISM assertions without treating them as experimental replicates or species occurrence in the new study. Native REVIEWED status follows the existing item decision, not completion of this scientific audit.

### No unsupported transfer or inferred pathway

graph: concern. Targets: habitatmech:GOLD.ebf302c7ae.

No graph selected. The kelp comparison is not demonstrated for Sargassum; the natural tidal study lacks a contemporaneous drying control and predicts functions from taxonomy. No cellular mechanism, community response or water-activity mediation is inferred.

### Private citation correction and remaining work

completeness: concern. Targets: habitatmech:GOLD.ebf302c7ae.

Current and projected strict checks pass, but maintained application and full acceptance are pending. Bounded source screening and ignored-inclusive searches of maintained review/overlay/history/research YAML and Markdown found no prior exact-owner bundle or overlay there; this does not establish exhaustive literature absence.

## Findings

### F1: Definition provenance cites two unrelated publications

major / open / confirmed; issue key: gold-ebf302c7ae-unrelated-definition-citations.

The cited PMID and DOI identify different papers on radiopharmaceuticals and particulate plastics. Both supporting notes need the prepared correction.

### F2: Definition breadth is not established by the Sargassum source path

major / open / provisional; issue key: gold-ebf302c7ae-sargassum-versus-general-material-scope.

The present definition includes all stranded or processed marine macroalgae, while the sole source path is within Sargassum. Resolve whether generalization was intended before assigning kelp experiments; no narrower replacement is assumed in this repair.

### F3: No supported owner-specific graph is selected

minor / open / confirmed; issue key: gold-ebf302c7ae-causal-evidence-gap.

The record remains graphless after bounded screening. Stronger experiment fit and source-scope resolution remain necessary; the shade-drying lead is not yet assessed beyond its abstract.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed citation-only repair after frozen53 acceptance.

- After frozen53 acceptance, refresh current source hashes and finding heads; save the assessed native review against a retained Git base.
- Apply only the two reviewed exact rows while preserving intervening rows. Append two actual native EDIT histories under dried_seaweeds; append no graph event.
- Force and read the whole canary, regenerate through maintained inputs, inspect complete diffs and pass strict, corpus, evidence, ontology, product and full QC gates as applicable.
- Commit accepted work and save an applied follow-up before resolving F1. Keep F2 and F3 open and graphless accounting unchanged.

### R2

Resolve Sargassum source scope and assess a matching controlled experiment.

- Verify intended material breadth from exact source context before transferring experiments.
- Inspect matching primary Methods, controls, replication and measured endpoints; reject unsupported mediation and counts inferred from relative abundance.
- Regenerate and run all native acceptance checks before claiming accepted enrichment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/dried_seaweeds.yaml; Whole current YAML | supports | Minted UNGROUNDED/REVIEWED terrestrial material, broad dried-macroalgal definition, two exact synonyms, organic-material parent, one GOLD source path, eight ORGANISM assertions and no graph. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Exact path row 567; paired decision row 1321 and definition row 181 | supports | One source concept represents two vocabulary nodes, 7121 and 7122. The path includes Sargassum. Both maintained provenance notes cite the unrelated PMID/DOI pair. ENVO:01000155 in the ontology slice defines organism-derived biomacromolecular environmental material. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/34153939/; Title, identifiers and abstract | supports | This PMID identifies a radiopharmaceutical molar-activity study with DOI 10.1016/j.jpba.2021.114212, not a seaweed study. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/34465040/; Title, identifiers and selected abstract | supports | DOI 10.1016/j.scitotenv.2021.148337 identifies a particulate-plastics/plant review with PMID 34465040. It is a different publication and does not supply the asserted habitat support. |
| E5 | https://doi.org/10.1007/s10811-023-02937-w; Original Methods, Table 1, drying results and Figure 4F; detailed reading receipt | supports | Controlled processing comparison on harvested sugar kelp and rockweed. It supplies a bounded CFU response but does not establish a Sargassum result or resolve the owner boundary. |
| E6 | https://doi.org/10.1128/spectrum.01948-25; Sample collection/processing Methods and Discussion limitations | supports | Natural tidal time-series sampling of Sargassum thunbergii, with inferred functions; not a controlled drying intervention or proof of a processed-material mechanism. |
| E7 | .temp/soil-causal-20261210/dried-seaweed-citation-projection-proof.json; Two exact row replacements and full private concept comparison | supports | Only curator/date/notes change in two rows; the projected target changes only derived history. No graph is proposed or counted. |
| E8 | .temp/soil-causal-20261210/dried-seaweed-source-assessment.json; Agent reading receipt and actual library state | supports | Preserves bounded source reading, selected figure inspection, rejected transfer, unassessed shade-drying lead, and verified local original with publication pending. |

## Limits And Additional Notes

- The two-row proposal is unapplied and canonical review persistence is deferred while the existing commit is under QC.
- Current REVIEWED status and private schema validation do not establish scientific completion.
- The original Vorse PDF is verified locally; literature ingestion exited 2 with publication pending, not shared.
- Only selected source sections and one original figure page were inspected; supplementary material and the shade-drying Methods were not read.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T153613Z-dried-seaweed-citations-and-scope
kind: record
repository: CultureBotAI/HabitatMech
title: 'Dried seaweed: unrelated citations and unresolved Sargassum scope'
started_at: '2026-12-13T15:31:04.409324Z'
finished_at: '2026-12-13T15:36:13.126525Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent review of complete current/projection records, exact
    native rows, primary publication identities, selected original Methods/results
    and Figure 4. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/dried_seaweeds.yaml
    sha256: d8001d90c20ba7f3e257ffb51ded6a1a8dc03d32a2aafc2bd07994e24960938f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
- target_id: habitatmech:GOLD.ebf302c7ae
  path: data/habitats/terrestrial/dried_seaweeds.yaml
  label: dried seaweed material
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained definition and decision input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained definition and decision input
summary: Two private evidence-note corrections withdraw unrelated bibliography. Habitat
  scope and causal evidence remain open; no graph is added or counted.
scope:
  description: One resolved minted source concept and its citation/causal-fit assessment.
  selection: Exact owner in the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ebf302c7ae
  exclusions:
  - target: Other seaweed habitats and historical GOLD specimen identities
    reason: Not equated to the selected laboratory kelp study.
  - target: Complete literature, ontology, taxon and protein coverage
    reason: No exhaustive scientific completion claim; this is a bounded citation
      and scope review.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/dried_seaweeds.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  summary: Actual check of one record; log SHA-256 6848a644b307e2dbb6efce0174eb3657bdee64af94770effaa39d551e57b94b6
- check_id: C2
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/dried-seaweed-vorse2023-private/projection-dried_seaweeds.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  summary: Actual check of one record; log SHA-256 e9daba4e61b099e4ef28bae4440b485aa8be7398915ecb5d54f95b8a4d9bdfb2
- check_id: C3
  name: private-projection-isolation
  command: uv run python .temp/soil-causal-20261210/prepare_dried_seaweed_citation_repair.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  summary: 'Native seeder comparison: 3217 other complete concepts unchanged; only
    target curation_history changes. Proof SHA-256 c1ba856093be24f7f87051911bad166cd762489ec034ad1a3884104ac5a9f721'
- check_id: C4
  name: maintained-application-and-full-acceptance
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  summary: Private proposal only. Forced canary, actual session histories, maintained
    regeneration, products and fresh full QC remain outstanding. Current frozen53
    QC does not accept this proposal.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/dried_seaweeds.yaml
  locator: Whole current YAML
  summary: Minted UNGROUNDED/REVIEWED terrestrial material, broad dried-macroalgal
    definition, two exact synonyms, organic-material parent, one GOLD source path,
    eight ORGANISM assertions and no graph.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
  snapshot_sha256: d8001d90c20ba7f3e257ffb51ded6a1a8dc03d32a2aafc2bd07994e24960938f
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact path row 567; paired decision row 1321 and definition row 181
  summary: One source concept represents two vocabulary nodes, 7121 and 7122. The
    path includes Sargassum. Both maintained provenance notes cite the unrelated PMID/DOI
    pair. ENVO:01000155 in the ontology slice defines organism-derived biomacromolecular
    environmental material.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/34153939/
  locator: Title, identifiers and abstract
  summary: This PMID identifies a radiopharmaceutical molar-activity study with DOI
    10.1016/j.jpba.2021.114212, not a seaweed study.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/34465040/
  locator: Title, identifiers and selected abstract
  summary: DOI 10.1016/j.scitotenv.2021.148337 identifies a particulate-plastics/plant
    review with PMID 34465040. It is a different publication and does not supply the
    asserted habitat support.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10811-023-02937-w
  locator: Original Methods, Table 1, drying results and Figure 4F; detailed reading
    receipt
  summary: Controlled processing comparison on harvested sugar kelp and rockweed.
    It supplies a bounded CFU response but does not establish a Sargassum result or
    resolve the owner boundary.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
  snapshot_sha256: ccf67281ea45daa124afd087ace987a55e16269936f8b8910456893333f8af6f
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1128/spectrum.01948-25
  locator: Sample collection/processing Methods and Discussion limitations
  summary: Natural tidal time-series sampling of Sargassum thunbergii, with inferred
    functions; not a controlled drying intervention or proof of a processed-material
    mechanism.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/dried-seaweed-citation-projection-proof.json
  locator: Two exact row replacements and full private concept comparison
  summary: Only curator/date/notes change in two rows; the projected target changes
    only derived history. No graph is proposed or counted.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
  snapshot_sha256: c1ba856093be24f7f87051911bad166cd762489ec034ad1a3884104ac5a9f721
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/dried-seaweed-source-assessment.json
  locator: Agent reading receipt and actual library state
  summary: Preserves bounded source reading, selected figure inspection, rejected
    transfer, unassessed shade-drying lead, and verified local original with publication
    pending.
  accessed_at: '2026-12-13T15:36:13.126525Z'
  support: supports
  snapshot_sha256: 5c1dc0291f8b0b8c0ebe52e7a8811f65902d860250c9a7ec8af3e22d42f130d6
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and unresolved breadth
  outcome: concern
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Organic material is a defensible broad genus for dried macroalgal matter.
    The Sargassum-specific source path versus the general macroalgal definition remains
    unresolved; the citation repair does not settle stranded versus processed scope,
    synonyms or category.
- assessment_id: A2
  area: evidence
  topic: Unrelated definition bibliography
  outcome: concern
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  evidence_ids:
  - E2
  - E3
  - E4
  - E7
  summary: Both notes misuse unrelated publication identifiers. The private correction
    explicitly withdraws their supporting role; it does not silently substitute unrelated
    experimental kelp for the original GOLD context.
- assessment_id: A3
  area: provenance
  topic: Counts, source identity and status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Retain one source concept, two vocabulary nodes and eight ORGANISM assertions
    without treating them as experimental replicates or species occurrence in the
    new study. Native REVIEWED status follows the existing item decision, not completion
    of this scientific audit.
- assessment_id: A4
  area: graph
  topic: No unsupported transfer or inferred pathway
  outcome: concern
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  evidence_ids:
  - E5
  - E6
  - E8
  summary: No graph selected. The kelp comparison is not demonstrated for Sargassum;
    the natural tidal study lacks a contemporaneous drying control and predicts functions
    from taxonomy. No cellular mechanism, community response or water-activity mediation
    is inferred.
- assessment_id: A5
  area: completeness
  topic: Private citation correction and remaining work
  outcome: concern
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  evidence_ids:
  - E7
  - E8
  summary: Current and projected strict checks pass, but maintained application and
    full acceptance are pending. Bounded source screening and ignored-inclusive searches
    of maintained review/overlay/history/research YAML and Markdown found no prior
    exact-owner bundle or overlay there; this does not establish exhaustive literature
    absence.
findings:
- finding_id: F1
  issue_key: gold-ebf302c7ae-unrelated-definition-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Definition provenance cites two unrelated publications
  description: The cited PMID and DOI identify different papers on radiopharmaceuticals
    and particulate plastics. Both supporting notes need the prepared correction.
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  field_paths:
  - curation_history
  evidence_ids:
  - E2
  - E3
  - E4
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained definition and decision input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained definition and decision input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Materially misleading support and unresolved transfer scope
    are major; graph absence is a bounded completeness finding, not proof that no
    evidence exists.
- finding_id: F2
  issue_key: gold-ebf302c7ae-sargassum-versus-general-material-scope
  category: identity
  severity: major
  status: open
  certainty: provisional
  title: Definition breadth is not established by the Sargassum source path
  description: The present definition includes all stranded or processed marine macroalgae,
    while the sole source path is within Sargassum. Resolve whether generalization
    was intended before assigning kelp experiments; no narrower replacement is assumed
    in this repair.
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  field_paths:
  - definition
  - synonyms
  - habitat_category
  evidence_ids:
  - E1
  - E2
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained definition and decision input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained definition and decision input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Materially misleading support and unresolved transfer scope
    are major; graph absence is a bounded completeness finding, not proof that no
    evidence exists.
- finding_id: F3
  issue_key: gold-ebf302c7ae-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: No supported owner-specific graph is selected
  description: The record remains graphless after bounded screening. Stronger experiment
    fit and source-scope resolution remain necessary; the shade-drying lead is not
    yet assessed beyond its abstract.
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dried_seaweeds.yaml
    role: Possible future overlay; none selected
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Materially misleading support and unresolved transfer scope
    are major; graph absence is a bounded completeness finding, not proof that no
    evidence exists.
actions:
- action_id: R1
  description: Apply the reviewed citation-only repair after frozen53 acceptance.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained definition and decision input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained definition and decision input
  acceptance_checks:
  - After frozen53 acceptance, refresh current source hashes and finding heads; save
    the assessed native review against a retained Git base.
  - Apply only the two reviewed exact rows while preserving intervening rows. Append
    two actual native EDIT histories under dried_seaweeds; append no graph event.
  - Force and read the whole canary, regenerate through maintained inputs, inspect
    complete diffs and pass strict, corpus, evidence, ontology, product and full QC
    gates as applicable.
  - Commit accepted work and save an applied follow-up before resolving F1. Keep F2
    and F3 open and graphless accounting unchanged.
  generator: Native decision/definition loaders, seeder and write_validated_habitat
- action_id: R2
  description: Resolve Sargassum source scope and assess a matching controlled experiment.
  finding_ids:
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.ebf302c7ae
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained definition and decision input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained definition and decision input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dried_seaweeds.yaml
    role: Possible future overlay; none selected
  acceptance_checks:
  - Verify intended material breadth from exact source context before transferring
    experiments.
  - Inspect matching primary Methods, controls, replication and measured endpoints;
    reject unsupported mediation and counts inferred from relative abundance.
  - Regenerate and run all native acceptance checks before claiming accepted enrichment.
limitations:
- The two-row proposal is unapplied and canonical review persistence is deferred while
  the existing commit is under QC.
- Current REVIEWED status and private schema validation do not establish scientific
  completion.
- The original Vorse PDF is verified locally; literature ingestion exited 2 with publication
  pending, not shared.
- Only selected source sections and one original figure page were inspected; supplementary
  material and the shade-drying Methods were not read.
```
