# Floodplain aquatic biofilm: seasonal accumulation and citation repair

- Review: 20261213T172217Z-floodplain-aquatic-biofilm-seasonal-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T17:20:34.970945Z
- Finished UTC: 2026-12-13T17:22:17.629808Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph records two seasonal accumulation responses in floodplain wood-surface biofilms. Two input rows repair unrelated/unverified citations and place the submerged habitat in AQUATIC. Maintained application and acceptance remain.

## Scope And Provenance

One minted floodplain aquatic biofilm and one controlled seasonal-flood experiment.

Selection: GOLD.3c48e28c4c from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3c48e28c4c | data/habitats/terrestrial/aquatic_biofilm.yaml | generated | floodplain aquatic biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.3c48e28c4c | Actual private validation; log SHA256 3a7087f7e6a146df799e9e7c6accb91d6fa3c86857dc1f98a2a30eabd636326d. |
| overlay | passed | True | habitatmech:GOLD.3c48e28c4c | Actual private validation; log SHA256 3f7d9f725fea7551fdee15b92fed0d54fdc52df88f503da15402b7a7020a69f6. |
| projection-strict | passed | True | habitatmech:GOLD.3c48e28c4c | Actual private validation; log SHA256 3368ebbcfae7760420bf8cea905de3c243a53c942035addca08289bcb8f644ef. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.3c48e28c4c | Actual graph event, histories, forced canary, full regeneration, category relocation, rendering and fresh QC remain. Running QC concerns the preceding committed batch. |

## Scientific And Domain Assessments

### Floodplain aquatic biofilm and broader parent

identity: supported. Targets: habitatmech:GOLD.3c48e28c4c.

The minted floodplain-specific identity remains distinct from generic biofilm and floodplain soil. The existing definition and biofilm parent remain defensible; no narrower exact ontology identity is assigned.

### Measured seasonal accumulation response

graph: supported. Targets: habitatmech:GOLD.3c48e28c4c.

One context edge and two measured response edges are bounded to the experimental wood surfaces and combined seasonal contrast.

### Endpoint and mediator limits

evidence: supported. Targets: habitatmech:GOLD.3c48e28c4c.

Chlorophyll accumulation is not production; total attached dry mass is not pure microbial biomass. No temperature, light, DOC, allelopathy, specific taxon or gene mechanism is inferred.

### Unrelated citation and source units

provenance: concern. Targets: habitatmech:GOLD.3c48e28c4c.

Replace unrelated DOI support and withdraw the unverified paired PMID. Keep vocabulary-node and BioSample counts separate, without adding an assertion count.

### Aquatic category within floodplain geography

grounding: concern. Targets: habitatmech:GOLD.3c48e28c4c.

The current land bucket reflects containing geography. Explicitly submerged biofilm supports an AQUATIC override; provenance and identifier remain.

### Private work awaiting application

completeness: concern. Targets: habitatmech:GOLD.3c48e28c4c.

The graph, input repairs, actual history, canonical review and fresh acceptance remain to be applied. Whole-corpus scientific completeness is not claimed.

## Findings

### F1: Supported seasonal graph is not maintained

minor / open / confirmed; issue key: floodplain-aquatic-biofilm-seasonal-graph-missing.

The four-node/three-edge proposal remains private.

### F2: Definition support points to unrelated literature

minor / open / confirmed; issue key: floodplain-aquatic-biofilm-unrelated-definition-citation.

Both input notes cite an unrelated norovirus DOI and an unresolved paired PMID. The habitat identity is supported by replacement evidence.

### F3: Aquatic biofilm is filed in the land category

minor / open / confirmed; issue key: floodplain-aquatic-biofilm-realm-category.

The containing floodplain source branch does not determine the realm of an explicitly submerged biofilm.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped aquatic-biofilm graph, citation repair and category correction after preceding batch acceptance.

- Refresh exact inputs and finding heads, preserve the review base and save the native assessment.
- Apply the overlay and two exact row replacements; preserve definition, parent, identifier, source path, counts, slug and native status derivation.
- Append one actual graph event and three native histories: overlay CREATE, decision EDIT and definition-notes EDIT, with truthful access/check outcomes.
- Validate overlays, force and read the whole canary, regenerate the full corpus, and remove only the proven stale terrestrial category path.
- Commit the category relocation before regenerating redirects and rendered products; inspect and commit those products separately.
- Pass evidence, ontology-label, reproduction and fresh full QC gates. Preserve accumulation, replication and combined-season limits.
- Save an applied follow-up before resolving F1-F3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/aquatic_biofilm.yaml; Whole maintained target | supports | Minted UNGROUNDED/REVIEWED aquatic biofilm with biofilm parent, one GOLD path, no graph, terrestrial bucket and unrelated citation notes. |
| E2 | https://besjournals.onlinelibrary.wiley.com/doi/full/10.1046/j.1365-2664.2001.00568.x; Experimental design; Biofilms Methods; Biofilm accumulation Results; Table 4; Figure 6 caption; Discussion | supports | The eight-week spring-versus-summer contrast produced greater accumulated chlorophyll a and total attached dry mass in spring. Three blocks were averaged within sites; biofilm observations cover one year. Frequency effects were not detected; production and seasonal mediators were not resolved. |
| E3 | https://www.nature.com/articles/nrmicro.2016.48; Publisher title, authors and abstract | supports | The stored DOI identifies Human norovirus transmission and evolution in a changing world, unrelated to the floodplain biofilm habitat. The paired PMID remains unverified; no alternative identity is assigned. |
| E4 | .temp/soil-causal-20261210/aquatic-biofilm-private/exact-context.json; Decision logical row 444; term request row 397; PATHS row 1728; GOLD ecosystem row 1606; BioSamples row 208; ontology row 7178; exact-owner search | supports | Biofilm is strictly broader. Two vocabulary nodes with zero frozen organism/study/sample counts differ from the separate lookup of 118 BioSamples. No exact triads or literal owner matches in the four named native trees including ignored/hidden files were found. |
| E5 | src/habitatmech/schema/habitatmech.yaml; HabitatCategoryEnum, AQUATIC and TERRESTRIAL | supports | The coarse category distinguishes aquatic environments from land settings. A submerged floodplain biofilm belongs in AQUATIC while its historical GOLD path remains provenance. |
| E6 | .temp/soil-causal-20261210/aquatic-biofilm-projection-proof.json; Whole private projection, two row replacements, generated diff and three check logs | supports | Only graph, category and derived history change for this owner. All 3217 other complete concepts remain unchanged; slug, definition, parent, source provenance and native status derivation remain. |
| E7 | .temp/soil-causal-20261210/aquatic-biofilm-proposal-reading.json; Separate content assessment of whole current/projection/overlay/diff and input rows | supports | Supports a four-node/three-edge proposal and bounded citation/category repairs; no maintained finding is resolved by private validation. |
| E8 | .temp/soil-causal-20261210/aquatic-biofilm-library-state.json; Actual library/native-access terminal receipts and timing correction | supports | Library requests exited 1; the native ladder exited 2 without an original. Browser-inspected publisher content supports the reading. No acquired original or shared copy, and no author contact. |

## Limits And Additional Notes

- Same-agent partial assessment; not independent peer review or comprehensive mechanism coverage.
- One year of biofilm observations on experimental wood blocks. Figure pixels, raw data and active sequence identities were not inspected. No production or isolated-mediator claim.
- The source compares seasons under controlled flood scheduling; intervening seasonal conditions remain combined. No dry no-flood biofilm contrast is adopted.
- Ryder (2006) was screened only through the author-institution abstract and supplies no graph edge. The generic parent graph is not adopted or newly reviewed.
- No downloaded original or shared copy. Both library gets failed and the native ladder returned no original. Earlier catalog outcomes were lost and remain unknown.
- Maintained application, actual events/histories and canonical save await the preceding QC.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T172217Z-floodplain-aquatic-biofilm-seasonal-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Floodplain aquatic biofilm: seasonal accumulation and citation repair'
started_at: '2026-12-13T17:20:34.970945Z'
finished_at: '2026-12-13T17:22:17.629808Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of exact inputs, complete current/projected
    records and original publisher Methods, Results and Discussion; not independent
    peer review.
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
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/biofilm__cc6fe05a.yaml
    sha256: 79267bbdfe7511475a0bc65a4293e15ba10019c24cf637ff267041a7d4640ff2
    role: context
  - path: data/habitats/terrestrial/aquatic_biofilm.yaml
    sha256: cdb328d6f8a49f786e5ef94e55d35a1378d85f2d5465c2619edb03412b356935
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
- target_id: habitatmech:GOLD.3c48e28c4c
  path: data/habitats/terrestrial/aquatic_biofilm.yaml
  label: floodplain aquatic biofilm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/aquatic_biofilm.yaml
    role: Maintained target input
summary: A private graph records two seasonal accumulation responses in floodplain
  wood-surface biofilms. Two input rows repair unrelated/unverified citations and
  place the submerged habitat in AQUATIC. Maintained application and acceptance remain.
scope:
  description: One minted floodplain aquatic biofilm and one controlled seasonal-flood
    experiment.
  selection: GOLD.3c48e28c4c from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3c48e28c4c
  exclusions:
  - target: Generic biofilm graph and taxa
    reason: The broader parent was read for identity and hierarchy; its mechanisms
      and taxa are not transferred.
  - target: Isolated seasonal mediators and all floodplain substrates
    reason: The study measured wood-block accumulation under combined seasonal conditions,
      not individual drivers or every substrate.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/aquatic_biofilm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  summary: Actual private validation; log SHA256 3a7087f7e6a146df799e9e7c6accb91d6fa3c86857dc1f98a2a30eabd636326d.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/aquatic-biofilm-private/aquatic_biofilm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  summary: Actual private validation; log SHA256 3f7d9f725fea7551fdee15b92fed0d54fdc52df88f503da15402b7a7020a69f6.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/aquatic-biofilm-private/projection-aquatic_biofilm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  summary: Actual private validation; log SHA256 3368ebbcfae7760420bf8cea905de3c243a53c942035addca08289bcb8f644ef.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  summary: Actual graph event, histories, forced canary, full regeneration, category
    relocation, rendering and fresh QC remain. Running QC concerns the preceding committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/aquatic_biofilm.yaml
  locator: Whole maintained target
  summary: Minted UNGROUNDED/REVIEWED aquatic biofilm with biofilm parent, one GOLD
    path, no graph, terrestrial bucket and unrelated citation notes.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
  snapshot_sha256: cdb328d6f8a49f786e5ef94e55d35a1378d85f2d5465c2619edb03412b356935
- evidence_id: E2
  kind: primary_source
  reference: https://besjournals.onlinelibrary.wiley.com/doi/full/10.1046/j.1365-2664.2001.00568.x
  locator: Experimental design; Biofilms Methods; Biofilm accumulation Results; Table
    4; Figure 6 caption; Discussion
  summary: The eight-week spring-versus-summer contrast produced greater accumulated
    chlorophyll a and total attached dry mass in spring. Three blocks were averaged
    within sites; biofilm observations cover one year. Frequency effects were not
    detected; production and seasonal mediators were not resolved.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.nature.com/articles/nrmicro.2016.48
  locator: Publisher title, authors and abstract
  summary: The stored DOI identifies Human norovirus transmission and evolution in
    a changing world, unrelated to the floodplain biofilm habitat. The paired PMID
    remains unverified; no alternative identity is assigned.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/aquatic-biofilm-private/exact-context.json
  locator: Decision logical row 444; term request row 397; PATHS row 1728; GOLD ecosystem
    row 1606; BioSamples row 208; ontology row 7178; exact-owner search
  summary: Biofilm is strictly broader. Two vocabulary nodes with zero frozen organism/study/sample
    counts differ from the separate lookup of 118 BioSamples. No exact triads or literal
    owner matches in the four named native trees including ignored/hidden files were
    found.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
  snapshot_sha256: 8e0d0cfdb9f559773112f457eebee834c8e4702ed6ebc3f5f437999cfb6c4156
- evidence_id: E5
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: HabitatCategoryEnum, AQUATIC and TERRESTRIAL
  summary: The coarse category distinguishes aquatic environments from land settings.
    A submerged floodplain biofilm belongs in AQUATIC while its historical GOLD path
    remains provenance.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/aquatic-biofilm-projection-proof.json
  locator: Whole private projection, two row replacements, generated diff and three
    check logs
  summary: Only graph, category and derived history change for this owner. All 3217
    other complete concepts remain unchanged; slug, definition, parent, source provenance
    and native status derivation remain.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
  snapshot_sha256: 5021225987927e67f24f18ea61a8ed5a672db781032127b80f6f38e78a3db27b
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/aquatic-biofilm-proposal-reading.json
  locator: Separate content assessment of whole current/projection/overlay/diff and
    input rows
  summary: Supports a four-node/three-edge proposal and bounded citation/category
    repairs; no maintained finding is resolved by private validation.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
  snapshot_sha256: 33b30125aa68018b48f8e69e6ba031d99bdf99a960e17b3ca2904f6520dfdf5b
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/aquatic-biofilm-library-state.json
  locator: Actual library/native-access terminal receipts and timing correction
  summary: Library requests exited 1; the native ladder exited 2 without an original.
    Browser-inspected publisher content supports the reading. No acquired original
    or shared copy, and no author contact.
  accessed_at: '2026-12-13T17:22:17.629808Z'
  support: supports
  snapshot_sha256: 3f579462d436a14812eb476b5cf2ee82ed5d9c0890e68a09a66e63e10cbda53b
assessments:
- assessment_id: A1
  area: identity
  topic: Floodplain aquatic biofilm and broader parent
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The minted floodplain-specific identity remains distinct from generic biofilm
    and floodplain soil. The existing definition and biofilm parent remain defensible;
    no narrower exact ontology identity is assigned.
- assessment_id: A2
  area: graph
  topic: Measured seasonal accumulation response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  evidence_ids:
  - E2
  - E6
  - E7
  summary: One context edge and two measured response edges are bounded to the experimental
    wood surfaces and combined seasonal contrast.
- assessment_id: A3
  area: evidence
  topic: Endpoint and mediator limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  evidence_ids:
  - E2
  - E7
  summary: Chlorophyll accumulation is not production; total attached dry mass is
    not pure microbial biomass. No temperature, light, DOC, allelopathy, specific
    taxon or gene mechanism is inferred.
- assessment_id: A4
  area: provenance
  topic: Unrelated citation and source units
  outcome: concern
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  summary: Replace unrelated DOI support and withdraw the unverified paired PMID.
    Keep vocabulary-node and BioSample counts separate, without adding an assertion
    count.
- assessment_id: A5
  area: grounding
  topic: Aquatic category within floodplain geography
  outcome: concern
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The current land bucket reflects containing geography. Explicitly submerged
    biofilm supports an AQUATIC override; provenance and identifier remain.
- assessment_id: A6
  area: completeness
  topic: Private work awaiting application
  outcome: concern
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  evidence_ids:
  - E6
  - E7
  - E8
  summary: The graph, input repairs, actual history, canonical review and fresh acceptance
    remain to be applied. Whole-corpus scientific completeness is not claimed.
findings:
- finding_id: F1
  issue_key: floodplain-aquatic-biofilm-seasonal-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported seasonal graph is not maintained
  description: The four-node/three-edge proposal remains private.
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/aquatic_biofilm.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded graph, provenance and coarse category corrections
    preserve the exact habitat identity; private validation does not resolve maintained
    findings.
- finding_id: F2
  issue_key: floodplain-aquatic-biofilm-unrelated-definition-citation
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Definition support points to unrelated literature
  description: Both input notes cite an unrelated norovirus DOI and an unresolved
    paired PMID. The habitat identity is supported by replacement evidence.
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded graph, provenance and coarse category corrections
    preserve the exact habitat identity; private validation does not resolve maintained
    findings.
- finding_id: F3
  issue_key: floodplain-aquatic-biofilm-realm-category
  category: grounding
  severity: minor
  status: open
  certainty: confirmed
  title: Aquatic biofilm is filed in the land category
  description: The containing floodplain source branch does not determine the realm
    of an explicitly submerged biofilm.
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  field_paths:
  - habitat_category
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded graph, provenance and coarse category corrections
    preserve the exact habitat identity; private validation does not resolve maintained
    findings.
actions:
- action_id: R1
  description: Apply the scoped aquatic-biofilm graph, citation repair and category
    correction after preceding batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.3c48e28c4c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/aquatic_biofilm.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh exact inputs and finding heads, preserve the review base and save the
    native assessment.
  - Apply the overlay and two exact row replacements; preserve definition, parent,
    identifier, source path, counts, slug and native status derivation.
  - 'Append one actual graph event and three native histories: overlay CREATE, decision
    EDIT and definition-notes EDIT, with truthful access/check outcomes.'
  - Validate overlays, force and read the whole canary, regenerate the full corpus,
    and remove only the proven stale terrestrial category path.
  - Commit the category relocation before regenerating redirects and rendered products;
    inspect and commit those products separately.
  - Pass evidence, ontology-label, reproduction and fresh full QC gates. Preserve
    accumulation, replication and combined-season limits.
  - Save an applied follow-up before resolving F1-F3.
limitations:
- Same-agent partial assessment; not independent peer review or comprehensive mechanism
  coverage.
- One year of biofilm observations on experimental wood blocks. Figure pixels, raw
  data and active sequence identities were not inspected. No production or isolated-mediator
  claim.
- The source compares seasons under controlled flood scheduling; intervening seasonal
  conditions remain combined. No dry no-flood biofilm contrast is adopted.
- Ryder (2006) was screened only through the author-institution abstract and supplies
  no graph edge. The generic parent graph is not adopted or newly reviewed.
- No downloaded original or shared copy. Both library gets failed and the native ladder
  returned no original. Earlier catalog outcomes were lost and remain unknown.
- Maintained application, actual events/histories and canonical save await the preceding
  QC.
links:
- .temp/soil-causal-20261210/aquatic-biofilm-projection-proof.json
- .temp/soil-causal-20261210/aquatic-biofilm-proposal-reading.json
- .temp/soil-causal-20261210/aquatic-biofilm-library-state.json
- https://doi.org/10.1046/j.1365-2664.2001.00568.x
```
