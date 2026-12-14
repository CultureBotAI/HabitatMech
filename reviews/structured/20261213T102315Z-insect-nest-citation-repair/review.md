# Insect nest: unrelated citations and an unresolved mechanism gap

- Review: 20261213T102315Z-insect-nest-citation-repair
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T10:21:15.931614Z
- Finished UTC: 2026-12-13T10:23:15.510054Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two authoritative notes incorrectly cite unrelated papers. A validated private repair withdraws their support role and supplies a bounded termite-mound example. It changes only derived curation history. No causal graph is selected or applied.

## Scope And Provenance

Whole current insect-nest record, its selected native source and definition rows, and one citation repair; causal evidence screening remains incomplete.

Selection: habitatmech:GOLD.076eb28273 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.076eb28273 | data/habitats/terrestrial/insects_nest.yaml | generated | insect nest |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: current-strict | passed | True | habitatmech:GOLD.076eb28273 | Actual exit zero; log SHA256 7392728b271c40399e2d47853b2121792a9febab99087c017c96f72f77f11836. |
| Native focused validation: projection-strict | passed | True | habitatmech:GOLD.076eb28273 | Actual exit zero; log SHA256 fd0f7fe71beae8ace67e452c2d7b3edbec5058c80d1a23daf2189a03b919e57c. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.076eb28273 | Private two-row projection only. Two native histories, forced canary, maintained regeneration, product inspection and full acceptance are pending. Current running QC covers an earlier committed batch. |

## Scientific And Domain Assessments

### Habitation identity and scope

identity: supported. Targets: habitatmech:GOLD.076eb28273.

The source path denotes an insect-built habitation. The animal-habitation parent is strictly broader. The term is not replaced with termite nest, a host taxon, mound material, honey or another child substrate. The current broad definition is preserved as curator-authored, without claiming that this single termite study validates every property.

### Unrelated definition citations

evidence: concern. Targets: habitatmech:GOLD.076eb28273.

The paired identifiers refer to two different unrelated papers. The private notes explicitly withdraw their supporting role, retain their identities as a correction audit, and cite Chiri only as a bounded example. Historical committed source revisions and session histories remain immutable.

### Mechanistic evidence limit

graph: concern. Targets: habitatmech:GOLD.076eb28273.

The maintained graph gap remains. Chiri computes oxidation rate from a rate coefficient and concentration and discusses mixed gas histories and exposure time. A fitted rate-concentration relationship and taxon associations are not sufficient for the proposed causal interpretation. No graph is fabricated for coverage.

### Preserved native decision

grounding: supported. Targets: habitatmech:GOLD.076eb28273.

No ontology identity or status promotion is introduced. The narrower termite-nest ontology concept cannot be an exact match for all insect nests. This assessment is not an exhaustive current-ontology absence claim.

### Unapplied repair and further evidence work

completeness: concern. Targets: habitatmech:GOLD.076eb28273.

Private projection and focused validation do not constitute maintained curation. Citation repair will not remove this owner from graphless accounting; further primary evidence inspection is required.

## Findings

### F1: Both definition provenance rows cite unrelated publications

major / open / confirmed; issue key: gold-076eb28273-unrelated-citations.

The current authoritative notes present a mismatched mouse-study PMID and marine-eukaryote DOI as support for insect-nest identity. The private exact-row repair withdraws that support role, but application is pending.

### F2: No supported causal graph has yet been selected

minor / open / confirmed; issue key: gold-076eb28273-causal-evidence-gap.

The current record has no graph. The inspected Chiri results are insufficient for the candidate concentration-response interpretation. Other primary studies remain under investigation; this is not proof that no mechanism exists.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, save this proposal and apply only the exact two citation-note repairs.

- Refresh current row hashes and all finding heads; persist the native assessment before maintained edits.
- Reapply the reviewed two rows to the current tables, preserving all intervening and unrelated rows and surrounding bytes.
- Append two native session histories. Preserve old committed histories; generated decision/definition history follows corrected inputs.
- Force and read the complete canary, regenerate without pruning, inspect the full record and product differences, and run required record, evidence, ontology, corpus, product and full-QC gates.
- Commit accepted work and save an applied follow-up before resolving F1. Keep F2 open and retain the owner in graphless coverage.

### R2

Inspect further original causal evidence for a bounded insect-nest component example.

- Read original methods, controls, endpoints and figures for a selected causal claim; verify habitat and treatment scope.
- Do not convert field associations, calculated rate relationships, cited background or uninspected abstract claims into causal edges.
- If the Nauer 2018 experiment becomes available, inspect its full methods and the 2022 correction before using measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/insects_nest.yaml; Complete maintained record | supports | UNGROUNDED/REVIEWED insect habitation with animal-habitation parent, exact curated synonym and one GOLD ORGANISM assertion; no graph, displayed taxon or measured parameter. |
| E2 | .temp/soil-causal-20261210/insect-nest-native-rows.json; All 13 selected native rows | supports | Two GOLD vocabulary nodes share this source path. Seven descendant material paths are distinct concepts and their counts are not added to the owner. Both authoritative notes contain the same wrong DOI/PMID pair. |
| E3 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Complete original lite JSON for MED24086674 and MED24173457 | supports | PMID24086674 identifies a cerulenin/fatty-acid-synthase mouse study, DOI10.1371/journal.pone.0075980. DOI10.1038/ismej.2013.173 identifies a North Pacific microbial-eukaryote study, PMID24173457. Neither is insect-nest evidence. |
| E4 | https://doi.org/10.1038/s41396-020-0722-3; Original pages 1 and 11, sampling and GPPT methods, kinetic results and cautions | supports | Chiri et al. studies soil-based termite mounds and adjoining soils. Rate calculations and the acknowledged gas-mixing and time effects do not justify a new unqualified methane-concentration causal edge. Community associations do not identify causal microbial mediators. |
| E5 | .temp/soil-causal-20261210/insect-nest-chiri2020-original-validation.json; Identity, selected reading and local-only access receipt | supports | The PDF title, DOI and original figures were inspected. The explicitly CC BY PDF remains local after automatic approval review rejected uploading selected article files; no registration or shared publication occurred. |
| E6 | .temp/soil-causal-20261210/insect-nest-citation-projection-proof.json; Exact two-row change and private complete-corpus comparison | supports | Only curator, date and notes change in each authoritative row. Only this owner’s derived curation history changes in the generated corpus; 3217 other complete concepts are unchanged. No graph, actual event or native session history is added. |

## Limits And Additional Notes

- Same-agent partial scientific review; no independent peer review or exhaustive insect-nest coverage.
- The complete current record, all 13 selected native rows, both exact before/after table rows, projection and generated difference were read.
- The full original factual citation JSON was read. The unrelated publications were checked for identity, not audited for their unrelated scientific methods.
- The selected original Chiri sampling and GPPT methods, kinetics results and cautions, page 1 and Figure 4 pixels were read. The full primary paper, supplementary data and raw measurements were not exhaustively assessed.
- A termite-mound example does not validate all insect groups or the historical GOLD organism assertion. The current definition remains curator-authored and unchanged.
- Nauer 2018 was identified through primary abstract evidence; original full methods were not acquired. The native payload was a rejected CAPTCHA page, the publisher returned 403, and public XML requests failed. The 2022 correction identifies termite-mass units in Table 2. None of these incomplete acquisition steps establishes a supported graph.
- No causal direction is inferred from Chiri community composition, functional-gene abundance, fitted concentration kinetics, reconstructed genomes or cited prior experiments.
- Hidden/ignored-inclusive overlay searches and native loading found no current target graph; recursive native review traversal found no prior exact target review. No broader scientific absence is inferred.
- The Chiri PDF is retained locally after upload rejection. The factual Europe PMC identity artifact has a verified local import but pending Drive publication, not shared status.
- No canonical save, maintained input mutation, actual event/session history, commit or full applied acceptance occurred. The frozen fixed53 batch is unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T102315Z-insect-nest-citation-repair
kind: record
repository: CultureBotAI/HabitatMech
title: 'Insect nest: unrelated citations and an unresolved mechanism gap'
started_at: '2026-12-13T10:21:15.931614Z'
finished_at: '2026-12-13T10:23:15.510054Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    all 13 selected native rows, the exact two-row private repair, complete generated
    projection and difference, original factual citation metadata, and selected original
    Chiri sections and Figure 4. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/insects_nest.yaml
    sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.076eb28273
  path: data/habitats/terrestrial/insects_nest.yaml
  label: insect nest
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item decision and citation provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition evidence notes
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/insects_nest.yaml
    role: Potential future overlay; no graph selected
summary: Two authoritative notes incorrectly cite unrelated papers. A validated private
  repair withdraws their support role and supplies a bounded termite-mound example.
  It changes only derived curation history. No causal graph is selected or applied.
scope:
  description: Whole current insect-nest record, its selected native source and definition
    rows, and one citation repair; causal evidence screening remains incomplete.
  selection: habitatmech:GOLD.076eb28273 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.076eb28273
  exclusions:
  - target: Universal insect-nest properties, historical GOLD sample identity and
      all possible causal mechanisms
    reason: A termite-mound study does not establish every insect group, the identity
      of the source organism assertion, or exhaustive causal coverage.
checks:
- check_id: C1
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/insects_nest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.076eb28273
  summary: Actual exit zero; log SHA256 7392728b271c40399e2d47853b2121792a9febab99087c017c96f72f77f11836.
- check_id: C2
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/insect-nest-citation-private/projection-insects-nest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.076eb28273
  summary: Actual exit zero; log SHA256 fd0f7fe71beae8ace67e452c2d7b3edbec5058c80d1a23daf2189a03b919e57c.
- check_id: C3
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.076eb28273
  summary: Private two-row projection only. Two native histories, forced canary, maintained
    regeneration, product inspection and full acceptance are pending. Current running
    QC covers an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/insects_nest.yaml
  locator: Complete maintained record
  summary: UNGROUNDED/REVIEWED insect habitation with animal-habitation parent, exact
    curated synonym and one GOLD ORGANISM assertion; no graph, displayed taxon or
    measured parameter.
  accessed_at: '2026-12-13T10:23:15.510054Z'
  support: supports
  snapshot_sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/insect-nest-native-rows.json
  locator: All 13 selected native rows
  summary: Two GOLD vocabulary nodes share this source path. Seven descendant material
    paths are distinct concepts and their counts are not added to the owner. Both
    authoritative notes contain the same wrong DOI/PMID pair.
  accessed_at: '2026-12-13T10:23:15.510054Z'
  support: supports
  snapshot_sha256: 5a37a457bac700d53d94f50782294f461b4e64e0016bbc641adc034fb0242997
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Complete original lite JSON for MED24086674 and MED24173457
  summary: PMID24086674 identifies a cerulenin/fatty-acid-synthase mouse study, DOI10.1371/journal.pone.0075980.
    DOI10.1038/ismej.2013.173 identifies a North Pacific microbial-eukaryote study,
    PMID24173457. Neither is insect-nest evidence.
  accessed_at: '2026-12-13T10:23:15.510054Z'
  support: supports
  snapshot_sha256: c3209b172efb66ffe8e8100c9c8864d0943a8e5b8c9114d93b97db547fe96e40
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-020-0722-3
  locator: Original pages 1 and 11, sampling and GPPT methods, kinetic results and
    cautions
  summary: Chiri et al. studies soil-based termite mounds and adjoining soils. Rate
    calculations and the acknowledged gas-mixing and time effects do not justify a
    new unqualified methane-concentration causal edge. Community associations do not
    identify causal microbial mediators.
  accessed_at: '2026-12-13T10:23:15.510054Z'
  support: supports
  snapshot_sha256: 673ef43a10d6654160287b0583532497ed4ab35f46fd2688df1508ba413defdb
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/insect-nest-chiri2020-original-validation.json
  locator: Identity, selected reading and local-only access receipt
  summary: The PDF title, DOI and original figures were inspected. The explicitly
    CC BY PDF remains local after automatic approval review rejected uploading selected
    article files; no registration or shared publication occurred.
  accessed_at: '2026-12-13T10:23:15.510054Z'
  support: supports
  snapshot_sha256: a0275535b63f3d70577914c1ae4ca362afd43d06d121cadce6c50a2ab1e3d060
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/insect-nest-citation-projection-proof.json
  locator: Exact two-row change and private complete-corpus comparison
  summary: Only curator, date and notes change in each authoritative row. Only this
    owner’s derived curation history changes in the generated corpus; 3217 other complete
    concepts are unchanged. No graph, actual event or native session history is added.
  accessed_at: '2026-12-13T10:23:15.510054Z'
  support: supports
  snapshot_sha256: e03bdf9cc97cde90d25defa6325473c6ef0c4c50c1b16a800d730dac389d4de0
assessments:
- assessment_id: A1
  area: identity
  topic: Habitation identity and scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.076eb28273
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The source path denotes an insect-built habitation. The animal-habitation
    parent is strictly broader. The term is not replaced with termite nest, a host
    taxon, mound material, honey or another child substrate. The current broad definition
    is preserved as curator-authored, without claiming that this single termite study
    validates every property.
- assessment_id: A2
  area: evidence
  topic: Unrelated definition citations
  outcome: concern
  target_ids:
  - habitatmech:GOLD.076eb28273
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The paired identifiers refer to two different unrelated papers. The private
    notes explicitly withdraw their supporting role, retain their identities as a
    correction audit, and cite Chiri only as a bounded example. Historical committed
    source revisions and session histories remain immutable.
- assessment_id: A3
  area: graph
  topic: Mechanistic evidence limit
  outcome: concern
  target_ids:
  - habitatmech:GOLD.076eb28273
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The maintained graph gap remains. Chiri computes oxidation rate from a
    rate coefficient and concentration and discusses mixed gas histories and exposure
    time. A fitted rate-concentration relationship and taxon associations are not
    sufficient for the proposed causal interpretation. No graph is fabricated for
    coverage.
- assessment_id: A4
  area: grounding
  topic: Preserved native decision
  outcome: supported
  target_ids:
  - habitatmech:GOLD.076eb28273
  evidence_ids:
  - E1
  - E2
  - E6
  summary: No ontology identity or status promotion is introduced. The narrower termite-nest
    ontology concept cannot be an exact match for all insect nests. This assessment
    is not an exhaustive current-ontology absence claim.
- assessment_id: A5
  area: completeness
  topic: Unapplied repair and further evidence work
  outcome: concern
  target_ids:
  - habitatmech:GOLD.076eb28273
  evidence_ids:
  - E1
  - E6
  summary: Private projection and focused validation do not constitute maintained
    curation. Citation repair will not remove this owner from graphless accounting;
    further primary evidence inspection is required.
findings:
- finding_id: F1
  issue_key: gold-076eb28273-unrelated-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Both definition provenance rows cite unrelated publications
  description: The current authoritative notes present a mismatched mouse-study PMID
    and marine-eukaryote DOI as support for insect-nest identity. The private exact-row
    repair withdraws that support role, but application is pending.
  target_ids:
  - habitatmech:GOLD.076eb28273
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item decision and citation provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition evidence notes
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: Original bibliographic identities contradict the attributed
    evidence role; correcting input notes regenerates derived history without editing
    immutable session-history files.
- finding_id: F2
  issue_key: gold-076eb28273-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: No supported causal graph has yet been selected
  description: The current record has no graph. The inspected Chiri results are insufficient
    for the candidate concentration-response interpretation. Other primary studies
    remain under investigation; this is not proof that no mechanism exists.
  target_ids:
  - habitatmech:GOLD.076eb28273
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/insects_nest.yaml
    role: Potential future overlay; no graph selected
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific unresolved evidence gap, not a fabricated causal
    claim or an exhaustive scientific absence conclusion.
actions:
- action_id: R1
  description: After fixed53 acceptance, save this proposal and apply only the exact
    two citation-note repairs.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.076eb28273
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item decision and citation provenance
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition evidence notes
  generator: Native decision and definition loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current row hashes and all finding heads; persist the native assessment
    before maintained edits.
  - Reapply the reviewed two rows to the current tables, preserving all intervening
    and unrelated rows and surrounding bytes.
  - Append two native session histories. Preserve old committed histories; generated
    decision/definition history follows corrected inputs.
  - Force and read the complete canary, regenerate without pruning, inspect the full
    record and product differences, and run required record, evidence, ontology, corpus,
    product and full-QC gates.
  - Commit accepted work and save an applied follow-up before resolving F1. Keep F2
    open and retain the owner in graphless coverage.
- action_id: R2
  description: Inspect further original causal evidence for a bounded insect-nest
    component example.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.076eb28273
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/insects_nest.yaml
    role: Potential future overlay; no graph selected
  generator: Native causal overlay workflow, only after evidence supports an edge
  acceptance_checks:
  - Read original methods, controls, endpoints and figures for a selected causal claim;
    verify habitat and treatment scope.
  - Do not convert field associations, calculated rate relationships, cited background
    or uninspected abstract claims into causal edges.
  - If the Nauer 2018 experiment becomes available, inspect its full methods and the
    2022 correction before using measurements.
limitations:
- Same-agent partial scientific review; no independent peer review or exhaustive insect-nest
  coverage.
- The complete current record, all 13 selected native rows, both exact before/after
  table rows, projection and generated difference were read.
- The full original factual citation JSON was read. The unrelated publications were
  checked for identity, not audited for their unrelated scientific methods.
- The selected original Chiri sampling and GPPT methods, kinetics results and cautions,
  page 1 and Figure 4 pixels were read. The full primary paper, supplementary data
  and raw measurements were not exhaustively assessed.
- A termite-mound example does not validate all insect groups or the historical GOLD
  organism assertion. The current definition remains curator-authored and unchanged.
- Nauer 2018 was identified through primary abstract evidence; original full methods
  were not acquired. The native payload was a rejected CAPTCHA page, the publisher
  returned 403, and public XML requests failed. The 2022 correction identifies termite-mass
  units in Table 2. None of these incomplete acquisition steps establishes a supported
  graph.
- No causal direction is inferred from Chiri community composition, functional-gene
  abundance, fitted concentration kinetics, reconstructed genomes or cited prior experiments.
- Hidden/ignored-inclusive overlay searches and native loading found no current target
  graph; recursive native review traversal found no prior exact target review. No
  broader scientific absence is inferred.
- The Chiri PDF is retained locally after upload rejection. The factual Europe PMC
  identity artifact has a verified local import but pending Drive publication, not
  shared status.
- No canonical save, maintained input mutation, actual event/session history, commit
  or full applied acceptance occurred. The frozen fixed53 batch is unchanged.
links:
- https://doi.org/10.1038/s41396-020-0722-3
- https://pubmed.ncbi.nlm.nih.gov/24086674/
- https://pubmed.ncbi.nlm.nih.gov/24173457/
- https://doi.org/10.1073/pnas.1809790115
- https://doi.org/10.1073/pnas.2203332119
- .temp/soil-causal-20261210/insect-nest-citation-projection-proof.json
```
