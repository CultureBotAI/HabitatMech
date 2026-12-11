# Myriapod feces: source scope, citation repair and pellet methane production

- Review: 20261211T230917Z-myriapod-feces-scope-pellet-methane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T23:01:08Z
- Finished UTC: 2026-12-11T23:09:17Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The minted myriapod-feces identity is retained, but the current definition, narrower millipede exact synonym and two unrelated citations need correction. A private proposal adds only the measured methane-production process and product in experimentally incubated millipede feces. Both findings remain open until applied follow-up.

## Scope And Provenance

Whole maintained target and exact native rows, earlier record review and target-relevant cohort assessments, primary citation identities, taxonomic scope, selected original experimental sections and figure, and complete private projection.

Selection: One unresolved graphless owner in the frozen soil-related source routes; the record is host-associated fecal material.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b72eb9bb96f015426d9653a915ed411143dc3621.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d43c16754a | data/habitats/host_associated/fecal__d12909cd.yaml | generated | myriapod feces |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Candidate closed-schema validation | passed | True | habitatmech:GOLD.d43c16754a | Actual exit 0; log SHA256 9b42dd59f54f499d338607407e3380a6a2a7514a169679f49cbf1d64cfb8fe4b |
| Maintained record and private projection strict validation | passed | True | habitatmech:GOLD.d43c16754a | Actual exit 0; log SHA256 1a03c2eac8f59d1d94680c2010f75ad09392969a3a6b55c3dc5dad7fddd758a6 |
| Complete private projection conservation | passed | True | habitatmech:GOLD.d43c16754a | Two exact guarded row changes and one three-node, two-edge graph; all 3217 unrelated complete concepts unchanged. |
| Applied full repository gates | skipped | True | habitatmech:GOLD.d43c16754a | Private proposal only. The running b72 QC concerns earlier committed work, already has a separately reproduced PMID-scanner failure, and cannot certify this proposal. |

## Scientific And Domain Assessments

### Source-wide definition and synonym scope

identity: concern. Targets: habitatmech:GOLD.d43c16754a.

Retain the minted identity and feces genus. Correct the narrower exact synonym and unsupported universal compositional clauses without changing the two organism assertions.

### Active citation relevance

evidence: concern. Targets: habitatmech:GOLD.d43c16754a.

Both active identifiers resolve to unrelated papers. Correct the maintained owner rows; retain immutable historical observations.

### Measured process-product edge in the millipede subset

graph: supported. Targets: habitatmech:GOLD.d43c16754a.

The pellet assay supports methane production and its measured chemical product. The habitat edge records experimental context; no oxygen contrast, specific causal mediator, field flux or centipede response is inferred.

### Exact guarded input and complete-record conservation

provenance: supported. Targets: habitatmech:GOLD.d43c16754a.

The two-row private correction and graph preserve all source observations, the independent parent and all unrelated concepts. This assessment explicitly disagrees with the earlier clean synonym assessment without claiming a previous finding was resolved.

## Findings

### F1: Myriapod feces is restricted by a narrower synonym and unsupported composition

major / open / confirmed; issue key: myriapod-feces-definition-and-millipede-synonym-scope.

The source is Myriapoda-wide. Remove millipede fecal pellet from exact synonyms and replace the universal soil/litter and microbial-enrichment clauses with feces excreted by a myriapod. Preserve the minted identity, feces genus and same-scope synonym.

### F2: Active definition and decision cite two unrelated studies

major / open / confirmed; issue key: myriapod-feces-unrelated-definition-citations.

The cited DOI concerns broiler processing; the cited PMID concerns Bacillales spore proteins. Replace these active provenance claims with inspected source context and relevant evidence. Historical events and saved reviews remain immutable.

## Recommended Actions And Acceptance Checks

### A1

Apply the two guarded input corrections and scoped overlay after joint projection proof.

- Keep identifier, source path, two ORGANISM assertions, feces genus, REPLACE policy and bare-label exclusion unchanged.
- Remove only the narrower exact synonym; replace unsupported composition and active unrelated citations.
- Append actual curation/history events and inspect the generated canary and complete diff.
- Pass applicable native schema, evidence, reproduction, label and full QC gates and save an applied assessment before resolving the findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/fecal__d12909cd.yaml; Whole maintained record; exact decision, definition and GOLD path rows | supports | The source denotes myriapod feces, retains the feces genus with REPLACE policy and two ORGANISM assertions, and excludes bare Fecal. Its definition imposes soil/litter composition and enrichment, while a millipede pellet is declared an exact synonym. |
| E2 | https://www.millibase.org/; Introduction and scope; NCBI Taxonomy Myriapoda node 61985 independently inspected | supports | Diplopoda is one class within Myriapoda; Chilopoda, Symphyla and Pauropoda also belong to the broader group. A millipede pellet is therefore narrower than unrestricted myriapod feces. |
| E3 | https://journals.asm.org/doi/10.1128/aem.02419-10; Primary title and abstract | supports | The cited DOI resolves to a Campylobacter study of broiler processing, not myriapod feces. |
| E4 | https://journals.asm.org/doi/10.1128/jb.00018-11; Primary title/abstract and Information section with PubMed 21317325 | supports | The cited PMID resolves to a study of gamma-type small acid-soluble spore proteins in Bacillales, not the myriapod definition. |
| E5 | https://doi.org/10.1371/journal.pone.0102659; Original Methods page 3, Results page 6 and visually inspected Figure 5 on page 8; original page 3 visually checked for units | supports | Moist millipede fecal pellets incubated under argon at 20 degrees C produce methane measured by gas chromatography. The experiment supports a bounded measured process and product; it does not compare oxygen treatments or establish a necessary microbial taxon or gene. |
| E6 | src/habitatmech/seed.py; Private two-row and one-overlay complete-concept projection | supports | Definition, exact synonyms, generated input history and causal_graphs change only in the target. All 3217 unrelated complete concepts, the target source observations and independent feces genus remain unchanged. |
| E7 | reviews/structured/20261108T114916Z-fecal__d12909cd-record/review.yaml; Earlier identity/synonym assessment, summary and source-count evidence | supports | The previous qualified pass positively assessed the narrower synonym and definition and has no findings. Its one-organism summary conflicts with its own two-organism evidence. This new observation preserves the earlier review and explicitly records the current disagreement. |

## Limits And Additional Notes

- Private proposal only; maintained corrections, actual curation events and application gates remain pending.
- Same-agent selected-source assessment, not independent peer review, exhaustive literature review or raw-data reanalysis.
- The pellet assay is a measured production example, not a perturbation proving the effect of oxygen removal, water addition or a specific microbial gene/taxon.
- The study measures millipede fecal pellets; it does not test every myriapod group, including centipedes. Its experimental animals are not substituted for the two GOLD organism assertions.
- Figure 5 has no error bars and the inspected pellet Methods paragraph does not specify replicate counts. No numerical effect size, precision or field-emission estimate is encoded.
- Molecular profiles indicate marker presence, not causal necessity or universal characteristic taxa. No gene/protein node or iModulon/UniProt example is applicable.
- Original PDF page 3 was visually checked: the water volume is 100 microlitres, despite the text extractor rendering ml.
- The validated CC-BY-4.0 original is retained in durable session staging. Its library registration exited 1, the selected hash object was absent on inspection, and no durable library import or Drive publication is claimed. Library status subsequently reported ok; the generic import failure remains unresolved.
- Earlier record and category reviews are preserved. This observation does not reassess the other 23 members of that historical cohort or close any issue.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T230917Z-myriapod-feces-scope-pellet-methane
kind: record
repository: CultureBotAI/HabitatMech
title: 'Myriapod feces: source scope, citation repair and pellet methane production'
started_at: '2026-12-11T23:01:08Z'
finished_at: '2026-12-11T23:09:17Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-record, original-source and private-projection
    review; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The minted myriapod-feces identity is retained, but the current definition,
  narrower millipede exact synonym and two unrelated citations need correction. A
  private proposal adds only the measured methane-production process and product in
  experimentally incubated millipede feces. Both findings remain open until applied
  follow-up.
source:
  git_revision: b72eb9bb96f015426d9653a915ed411143dc3621
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 27ceb623659c465cf5d03d2340d91ef04ce212bde559e8d885716fec652fa93b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: b520f36558a8f6de1e589d29b682b701cf1cf3e9a4af36eef59685d5e1ba113e
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: fa95313c8cfb01f7d6e8f527b16105585723ee261820d0a956024633472df8b4
    role: context
  - path: curation/term_requests.tsv
    sha256: 97ad861617bf3f1f0da3caf08b5ac0229990535c8119f08adf90eda23123b87d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/host_associated/fecal__d12909cd.yaml
    sha256: b40aeb69f9d74e8b0c47dc7aef1e75b5dca1170cb93573e5e08340620cf65a4e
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261108T114916Z-fecal__d12909cd-record/review.yaml
    sha256: afa6f97687571b3012791aff138a56bdc49567715faee459069d1744c5358d0c
    role: context
  - path: reviews/structured/20261108T115000Z-fecal__0d8696a2_to_fin-category/review.yaml
    sha256: 2d346576097ed09476a93c0a9c7fa7ca3aaccbdb91046ec771f2b449f6376643
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.d43c16754a
  path: data/habitats/host_associated/fecal__d12909cd.yaml
  label: myriapod feces
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native source or definition owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__d12909cd.yaml
    role: Native graph overlay to create
scope:
  description: Whole maintained target and exact native rows, earlier record review
    and target-relevant cohort assessments, primary citation identities, taxonomic
    scope, selected original experimental sections and figure, and complete private
    projection.
  selection: One unresolved graphless owner in the frozen soil-related source routes;
    the record is host-associated fecal material.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d43c16754a
  exclusions:
  - target: Other myriapod habitats, centipede assays and gene/protein mechanisms
    reason: The selected millipede fecal-pellet study does not establish their causal
      behavior.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/fecal__d12909cd.yaml
  locator: Whole maintained record; exact decision, definition and GOLD path rows
  summary: The source denotes myriapod feces, retains the feces genus with REPLACE
    policy and two ORGANISM assertions, and excludes bare Fecal. Its definition imposes
    soil/litter composition and enrichment, while a millipede pellet is declared an
    exact synonym.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
  snapshot_sha256: 19e09ae8dd75ceb41f4e7526d5575dee4abb29417202784f865569653212184d
- evidence_id: E2
  kind: authority
  reference: https://www.millibase.org/
  locator: Introduction and scope; NCBI Taxonomy Myriapoda node 61985 independently
    inspected
  summary: Diplopoda is one class within Myriapoda; Chilopoda, Symphyla and Pauropoda
    also belong to the broader group. A millipede pellet is therefore narrower than
    unrestricted myriapod feces.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://journals.asm.org/doi/10.1128/aem.02419-10
  locator: Primary title and abstract
  summary: The cited DOI resolves to a Campylobacter study of broiler processing,
    not myriapod feces.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://journals.asm.org/doi/10.1128/jb.00018-11
  locator: Primary title/abstract and Information section with PubMed 21317325
  summary: The cited PMID resolves to a study of gamma-type small acid-soluble spore
    proteins in Bacillales, not the myriapod definition.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0102659
  locator: Original Methods page 3, Results page 6 and visually inspected Figure 5
    on page 8; original page 3 visually checked for units
  summary: Moist millipede fecal pellets incubated under argon at 20 degrees C produce
    methane measured by gas chromatography. The experiment supports a bounded measured
    process and product; it does not compare oxygen treatments or establish a necessary
    microbial taxon or gene.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
  snapshot_sha256: f4f955e945bf7ee52cb5c264730bd0beaae3960ea7a91ce215925930255b4715
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Private two-row and one-overlay complete-concept projection
  summary: Definition, exact synonyms, generated input history and causal_graphs change
    only in the target. All 3217 unrelated complete concepts, the target source observations
    and independent feces genus remain unchanged.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
  snapshot_sha256: 7db8f6bd390c5cc06317d0873a043fdb7f4b8137be64d7b3b01b45f4d36ae201
- evidence_id: E7
  kind: record_content
  reference: reviews/structured/20261108T114916Z-fecal__d12909cd-record/review.yaml
  locator: Earlier identity/synonym assessment, summary and source-count evidence
  summary: The previous qualified pass positively assessed the narrower synonym and
    definition and has no findings. Its one-organism summary conflicts with its own
    two-organism evidence. This new observation preserves the earlier review and explicitly
    records the current disagreement.
  accessed_at: '2026-12-11T23:09:17Z'
  support: supports
  snapshot_sha256: afa6f97687571b3012791aff138a56bdc49567715faee459069d1744c5358d0c
checks:
- check_id: C1
  name: Candidate closed-schema validation
  command: just validate-causal .temp/soil-causal-20261210/myriapod-feces-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: Actual exit 0; log SHA256 9b42dd59f54f499d338607407e3380a6a2a7514a169679f49cbf1d64cfb8fe4b
- check_id: C2
  name: Maintained record and private projection strict validation
  command: just validate-strict data/habitats/host_associated/fecal__d12909cd.yaml
    .temp/soil-causal-20261210/myriapod-feces-proof/fecal__d12909cd.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: Actual exit 0; log SHA256 1a03c2eac8f59d1d94680c2010f75ad09392969a3a6b55c3dc5dad7fddd758a6
- check_id: C3
  name: Complete private projection conservation
  command: uv run python .temp/soil-causal-20261210/prepare_and_prove_myriapod_feces.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: Two exact guarded row changes and one three-node, two-edge graph; all 3217
    unrelated complete concepts unchanged.
- check_id: C4
  name: Applied full repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.d43c16754a
  summary: Private proposal only. The running b72 QC concerns earlier committed work,
    already has a separately reproduced PMID-scanner failure, and cannot certify this
    proposal.
findings:
- finding_id: F1
  issue_key: myriapod-feces-definition-and-millipede-synonym-scope
  category: identity
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Myriapod feces is restricted by a narrower synonym and unsupported composition
  description: The source is Myriapoda-wide. Remove millipede fecal pellet from exact
    synonyms and replace the universal soil/litter and microbial-enrichment clauses
    with feces excreted by a myriapod. Preserve the minted identity, feces genus and
    same-scope synonym.
  target_ids:
  - habitatmech:GOLD.d43c16754a
  field_paths:
  - definition
  - synonyms
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact myriapod definition and synonym row
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E7
  rule_id: 'docs/CURATION.md: source identity and exact synonym scope'
  normalization_reason: The definition and equivalence claim materially narrow the
    source-defined habitat.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2473
- finding_id: F2
  issue_key: myriapod-feces-unrelated-definition-citations
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Active definition and decision cite two unrelated studies
  description: The cited DOI concerns broiler processing; the cited PMID concerns
    Bacillales spore proteins. Replace these active provenance claims with inspected
    source context and relevant evidence. Historical events and saved reviews remain
    immutable.
  target_ids:
  - habitatmech:GOLD.d43c16754a
  field_paths:
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact myriapod definition and synonym row
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept decision notes
  evidence_ids:
  - E1
  - E3
  - E4
  rule_id: 'docs/CURATION.md: evidence-backed item curation'
  normalization_reason: Unrelated identifiers do not support the asserted biological
    definition.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2473
assessments:
- assessment_id: A1
  area: identity
  topic: Source-wide definition and synonym scope
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d43c16754a
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Retain the minted identity and feces genus. Correct the narrower exact
    synonym and unsupported universal compositional clauses without changing the two
    organism assertions.
- assessment_id: A2
  area: evidence
  topic: Active citation relevance
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d43c16754a
  evidence_ids:
  - E3
  - E4
  summary: Both active identifiers resolve to unrelated papers. Correct the maintained
    owner rows; retain immutable historical observations.
- assessment_id: A3
  area: graph
  topic: Measured process-product edge in the millipede subset
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d43c16754a
  evidence_ids:
  - E5
  summary: The pellet assay supports methane production and its measured chemical
    product. The habitat edge records experimental context; no oxygen contrast, specific
    causal mediator, field flux or centipede response is inferred.
- assessment_id: A4
  area: provenance
  topic: Exact guarded input and complete-record conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d43c16754a
  evidence_ids:
  - E1
  - E6
  - E7
  summary: The two-row private correction and graph preserve all source observations,
    the independent parent and all unrelated concepts. This assessment explicitly
    disagrees with the earlier clean synonym assessment without claiming a previous
    finding was resolved.
actions:
- action_id: A1
  description: Apply the two guarded input corrections and scoped overlay after joint
    projection proof.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.d43c16754a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact myriapod definition and synonym row
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept decision notes
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fecal__d12909cd.yaml
    role: Native graph overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Keep identifier, source path, two ORGANISM assertions, feces genus, REPLACE policy
    and bare-label exclusion unchanged.
  - Remove only the narrower exact synonym; replace unsupported composition and active
    unrelated citations.
  - Append actual curation/history events and inspect the generated canary and complete
    diff.
  - Pass applicable native schema, evidence, reproduction, label and full QC gates
    and save an applied assessment before resolving the findings.
limitations:
- Private proposal only; maintained corrections, actual curation events and application
  gates remain pending.
- Same-agent selected-source assessment, not independent peer review, exhaustive literature
  review or raw-data reanalysis.
- The pellet assay is a measured production example, not a perturbation proving the
  effect of oxygen removal, water addition or a specific microbial gene/taxon.
- The study measures millipede fecal pellets; it does not test every myriapod group,
  including centipedes. Its experimental animals are not substituted for the two GOLD
  organism assertions.
- Figure 5 has no error bars and the inspected pellet Methods paragraph does not specify
  replicate counts. No numerical effect size, precision or field-emission estimate
  is encoded.
- Molecular profiles indicate marker presence, not causal necessity or universal characteristic
  taxa. No gene/protein node or iModulon/UniProt example is applicable.
- 'Original PDF page 3 was visually checked: the water volume is 100 microlitres,
  despite the text extractor rendering ml.'
- The validated CC-BY-4.0 original is retained in durable session staging. Its library
  registration exited 1, the selected hash object was absent on inspection, and no
  durable library import or Drive publication is claimed. Library status subsequently
  reported ok; the generic import failure remains unresolved.
- Earlier record and category reviews are preserved. This observation does not reassess
  the other 23 members of that historical cohort or close any issue.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2473
- https://doi.org/10.1371/journal.pone.0102659
- https://www.millibase.org/
- https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=61985
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261108T114916Z-fecal__d12909cd-record
  relationship: New observation disagrees with the earlier positive definition/synonym
    assessment; no earlier finding exists to supersede.
- repository: CultureBotAI/HabitatMech
  review_id: 20261108T115000Z-fecal__0d8696a2_to_fin-category
  relationship: Target-relevant historical cohort context only; other members are
    not reviewed here.
```
