# Chelicerate nest: bounded fungal shared-headspace response and citation repair

- Review: 20261213T163309Z-chelicerate-nest-headspace-response-and-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T16:31:17.374320Z
- Finished UTC: 2026-12-13T16:33:09.575859Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph represents the controlled shared-headspace culture effect of a nest-derived Aureobasidium isolate on five-day fungal growth area. The proposal also repairs two unrelated PMID citations. Application, canonical persistence and full acceptance remain.

## Scope And Provenance

One chelicerate-nest record and one nest-isolate laboratory intervention.

Selection: GOLD.00a390bd33 from the expanded terrestrial graphless queue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.00a390bd33 | data/habitats/terrestrial/chelicerates_nest.yaml | generated | chelicerate nest |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.00a390bd33 | Actual private validation; log SHA256 17c1e51db98ce66184c2882d9cbcad3479e98fb8da3ecb7292b5ac611183eb95. |
| overlay | passed | True | habitatmech:GOLD.00a390bd33 | Actual private validation; log SHA256 e7e8fc8c93b77d050182796ec891a5d8d97046cdd754acea8063799d7808a93b. |
| projection-strict | passed | True | habitatmech:GOLD.00a390bd33 | Actual private validation; log SHA256 cd43e23619c5bbcc100e522a5e2ca1a10d767e8d6af54de501f32c3263140931. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.00a390bd33 | No maintained application. Actual event/histories, forced canary, full generation, rendering, evidence/ontology checks and fresh full QC remain. The ongoing QC tests the preceding batch. |

## Scientific And Domain Assessments

### Nest material and retained native identity

identity: supported. Targets: habitatmech:GOLD.00a390bd33.

Retain identifier, structural definition, animal-habitation parent, category, source path and assertion count/unit. The assay material is a culture obtained from a particular spider nest, not a whole nest manipulation.

### Directed shared-headspace response

graph: supported. Targets: habitatmech:GOLD.00a390bd33.

One isolate-provenance edge supplies context and one experimental-response edge records lower target-fungus growth area. The intervention, comparator, duration, temperature, organism scope and six assay replicates are explicit.

### Experimental unit and causal bounds

evidence: supported. Targets: habitatmech:GOLD.00a390bd33.

Do not call six assay replicates six nests. Target CE_55 is not the ATCC sequence-similarity reference; CE_32 is not promoted to the best-match species. The response does not establish active compounds, viability loss or in-nest protection.

### Incorrect PubMed references

provenance: concern. Targets: habitatmech:GOLD.00a390bd33.

Two PMIDs in the maintained definition/decision notes identify unrelated papers. The proposal uses the two inspected nest studies. The original DOI 10.3389/fmicb.2020.01845 is a real social-spider nest article and is not characterized as nonexistent or misidentified.

### Private projection is not accepted coverage

completeness: concern. Targets: habitatmech:GOLD.00a390bd33.

The supported graph and citation repairs remain private. No actual histories, canonical bundle or accepted maintained enrichment exists for this proposal.

## Findings

### F1: Supported shared-headspace response graph remains private

minor / open / confirmed; issue key: chelicerate-nest-scoped-headspace-graph-missing.

The maintained nest record lacks the inspected, bounded culture-response graph.

### F2: Two definition PMIDs identify unrelated papers

major / open / confirmed; issue key: chelicerate-nest-definition-pmid-citations-mismatched.

The maintained notes attribute support to unrelated neuropsychology and epithelial-cell publications.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed nest graph and citation repair after prior batch acceptance.

- Refresh source hashes and prior finding heads; persist a scientific review against a retained Git base.
- Apply the two exact citation-note rows and the overlay while preserving definition, identity, parent, category, source path/count/unit and native status derivation.
- Append one actual graph event and three native histories: overlay CREATE, decision EDIT and definition-notes EDIT, identifying the actual agent and source access outcomes.
- Validate the overlay, force and read the complete canary, regenerate the full corpus, inspect every changed record, render products and pass evidence, ontology, reproduction and full QC checks.
- Preserve isolate-level shared-headspace and growth-area limits; infer neither a particular chemical nor host defense.
- Commit accepted changes and save an applied follow-up before resolving findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/chelicerates_nest.yaml; Whole current record and exact owner rows | supports | Minted UNGROUNDED, ITEM-derived REVIEWED chelicerate-nest habitat; animal-habitation parent, terrestrial category and 13 ORGANISM assertions. No native causal graph, taxa or parameter claims. |
| E2 | https://doi.org/10.1016/j.syapm.2021.126222; Sampling/cultivation Methods and original Table 4 | supports | Namibian S. dumicola nests supplied cultures. Table 4 identifies Aureobasidium sp. CE_32 from nest K169b; no protective in-nest function is demonstrated. Original page 1 explicitly carries CC BY 4.0. |
| E3 | https://doi.org/10.1093/femsle/fnac088; Original Methods, Table 1, Results, Discussion and visually inspected Figure 1J | supports | The separate-chamber CE_32 culture reduced CE_55 photographed growth area versus a pathogen-only control after five days at 30 C. Figure 1J marks P &lt;= 0.05, n=6 and SD error bars. Table 1 links CE_32 to Nazipi 2021. |
| E4 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Preserved exact MED 34464853 and 32983005 metadata | supports | The old PMIDs identify a neuropsychology meta-analysis and an epithelial-cell phage/antibiotic paper, respectively. Neither supports the native chelicerate-nest definition. |
| E5 | .temp/soil-causal-20261210/chelicerate-nest-projection-proof.json; Private complete corpus projection and three actual validation logs | supports | Only this owner changes: causal graphs and derived history. Current and projected strict validation plus overlay validation pass; all 3217 other complete concepts remain unchanged. |
| E6 | .temp/soil-causal-20261210/chelicerate-nest-source-reading.json; Selected evidence and explicit inference limits | supports | Nest isolate CE_32 remains genus-level; target CE_55 came from a spider surface. No specific chemical, gene/protein, fungal-killing or ecological-defense mechanism is inferred. Supplements and active sequence database records are not independently verified. |
| E7 | .temp/soil-causal-20261210/chelicerate-nest-proposal-reading.json; Complete content reading and bounded local discovery | supports | Whole current/projected record, graph, exact rows, diff and source capture were read. Prior ignored-inclusive native owner searches found no existing overlay/review/history, but historical chelicerate research was found and retained as context. |
| E8 | .temp/soil-causal-20261210/chelicerate-nest-library-state.json; Validated original file and library outcomes | supports | Both originals are validated locally. Lammers 2022 stays private under its rights notice; no upload attempted. Nazipi 2021 registration returned generic exit 1, so no successful import/publication is claimed and no retry was made. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent or exhaustive mechanism coverage.
- No maintained application or canonical persistence while the previous full QC holds the tree fixed.
- The 2022 original is local and unshared; 2021 registration failed without a verified import/publication.
- No independent active sequence-accession verification or supplementary-figure examination; neither is used for new graph grounding or mediation claims.
- The reviewed broad definition is retained; this one spider-isolate experiment does not cover all chelicerate habitation types.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T163309Z-chelicerate-nest-headspace-response-and-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Chelicerate nest: bounded fungal shared-headspace response and citation repair'
started_at: '2026-12-13T16:31:17.374320Z'
finished_at: '2026-12-13T16:33:09.575859Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent review of whole current/projected record, exact input
    rows, original Methods and experimental figure. Not independent peer review.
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
  - path: data/habitats/terrestrial/chelicerates_nest.yaml
    sha256: 8381d680a881dfacea7a071bb4787391aa437d6704c8b9cbbaa14e1fe5dba10b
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
- target_id: habitatmech:GOLD.00a390bd33
  path: data/habitats/terrestrial/chelicerates_nest.yaml
  label: chelicerate nest
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chelicerates_nest.yaml
    role: Maintained target input
summary: A private graph represents the controlled shared-headspace culture effect
  of a nest-derived Aureobasidium isolate on five-day fungal growth area. The proposal
  also repairs two unrelated PMID citations. Application, canonical persistence and
  full acceptance remain.
scope:
  description: One chelicerate-nest record and one nest-isolate laboratory intervention.
  selection: GOLD.00a390bd33 from the expanded terrestrial graphless queue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.00a390bd33
  exclusions:
  - target: All chelicerate nests and historical GOLD specimens
    reason: The selected culture came from one named S. dumicola nest; six assay replicates
      do not establish independent-nest replication.
  - target: Specific volatile or protein mediation, fungal killing and host protection
    reason: The selected comparison is a whole shared-headspace culture effect with
      a growth-area endpoint.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/chelicerates_nest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.00a390bd33
  summary: Actual private validation; log SHA256 17c1e51db98ce66184c2882d9cbcad3479e98fb8da3ecb7292b5ac611183eb95.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/chelicerate-nest-private/chelicerates_nest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.00a390bd33
  summary: Actual private validation; log SHA256 e7e8fc8c93b77d050182796ec891a5d8d97046cdd754acea8063799d7808a93b.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/chelicerate-nest-private/projection-chelicerates_nest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.00a390bd33
  summary: Actual private validation; log SHA256 cd43e23619c5bbcc100e522a5e2ca1a10d767e8d6af54de501f32c3263140931.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.00a390bd33
  summary: No maintained application. Actual event/histories, forced canary, full
    generation, rendering, evidence/ontology checks and fresh full QC remain. The
    ongoing QC tests the preceding batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/chelicerates_nest.yaml
  locator: Whole current record and exact owner rows
  summary: Minted UNGROUNDED, ITEM-derived REVIEWED chelicerate-nest habitat; animal-habitation
    parent, terrestrial category and 13 ORGANISM assertions. No native causal graph,
    taxa or parameter claims.
  snapshot_sha256: 8381d680a881dfacea7a071bb4787391aa437d6704c8b9cbbaa14e1fe5dba10b
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.syapm.2021.126222
  locator: Sampling/cultivation Methods and original Table 4
  summary: Namibian S. dumicola nests supplied cultures. Table 4 identifies Aureobasidium
    sp. CE_32 from nest K169b; no protective in-nest function is demonstrated. Original
    page 1 explicitly carries CC BY 4.0.
  snapshot_sha256: bb1a900277da100890af28bcc84faa968b11e6307287fb206167c2f07cf3110f
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/femsle/fnac088
  locator: Original Methods, Table 1, Results, Discussion and visually inspected Figure
    1J
  summary: The separate-chamber CE_32 culture reduced CE_55 photographed growth area
    versus a pathogen-only control after five days at 30 C. Figure 1J marks P <= 0.05,
    n=6 and SD error bars. Table 1 links CE_32 to Nazipi 2021.
  snapshot_sha256: 95bf4c0404b86d2652fed13af15a59c5edb03a3fe20fe387cb23422d77b5d72d
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Preserved exact MED 34464853 and 32983005 metadata
  summary: The old PMIDs identify a neuropsychology meta-analysis and an epithelial-cell
    phage/antibiotic paper, respectively. Neither supports the native chelicerate-nest
    definition.
  snapshot_sha256: 3663024d20aebee487a4c254d44e5bc40112f29689b52ef9596402de91389a59
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/chelicerate-nest-projection-proof.json
  locator: Private complete corpus projection and three actual validation logs
  summary: 'Only this owner changes: causal graphs and derived history. Current and
    projected strict validation plus overlay validation pass; all 3217 other complete
    concepts remain unchanged.'
  snapshot_sha256: ccc2bc9dd706d01394b324588620b1ff646218c7de2066c3ced3e70f27138dcd
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/chelicerate-nest-source-reading.json
  locator: Selected evidence and explicit inference limits
  summary: Nest isolate CE_32 remains genus-level; target CE_55 came from a spider
    surface. No specific chemical, gene/protein, fungal-killing or ecological-defense
    mechanism is inferred. Supplements and active sequence database records are not
    independently verified.
  snapshot_sha256: c7e3549d744cbfcb08c2b292ba962cf042bbc0255da8f9722a6c1e509ac42ab9
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/chelicerate-nest-proposal-reading.json
  locator: Complete content reading and bounded local discovery
  summary: Whole current/projected record, graph, exact rows, diff and source capture
    were read. Prior ignored-inclusive native owner searches found no existing overlay/review/history,
    but historical chelicerate research was found and retained as context.
  snapshot_sha256: de54c47f83c4de07148340eae757d14095c9fcdde188a4b623973f3b93ebb128
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/chelicerate-nest-library-state.json
  locator: Validated original file and library outcomes
  summary: Both originals are validated locally. Lammers 2022 stays private under
    its rights notice; no upload attempted. Nazipi 2021 registration returned generic
    exit 1, so no successful import/publication is claimed and no retry was made.
  snapshot_sha256: f952272856caa13bf4dc2ee7e0c5bf58bd04de497c5b0e89d6f32496857e7d9f
  accessed_at: '2026-12-13T16:33:09.575859Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Nest material and retained native identity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.00a390bd33
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain identifier, structural definition, animal-habitation parent, category,
    source path and assertion count/unit. The assay material is a culture obtained
    from a particular spider nest, not a whole nest manipulation.
- assessment_id: A2
  area: graph
  topic: Directed shared-headspace response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.00a390bd33
  evidence_ids:
  - E2
  - E3
  - E5
  - E6
  summary: One isolate-provenance edge supplies context and one experimental-response
    edge records lower target-fungus growth area. The intervention, comparator, duration,
    temperature, organism scope and six assay replicates are explicit.
- assessment_id: A3
  area: evidence
  topic: Experimental unit and causal bounds
  outcome: supported
  target_ids:
  - habitatmech:GOLD.00a390bd33
  evidence_ids:
  - E3
  - E6
  summary: Do not call six assay replicates six nests. Target CE_55 is not the ATCC
    sequence-similarity reference; CE_32 is not promoted to the best-match species.
    The response does not establish active compounds, viability loss or in-nest protection.
- assessment_id: A4
  area: provenance
  topic: Incorrect PubMed references
  outcome: concern
  target_ids:
  - habitatmech:GOLD.00a390bd33
  evidence_ids:
  - E1
  - E4
  - E5
  summary: Two PMIDs in the maintained definition/decision notes identify unrelated
    papers. The proposal uses the two inspected nest studies. The original DOI 10.3389/fmicb.2020.01845
    is a real social-spider nest article and is not characterized as nonexistent or
    misidentified.
- assessment_id: A5
  area: completeness
  topic: Private projection is not accepted coverage
  outcome: concern
  target_ids:
  - habitatmech:GOLD.00a390bd33
  evidence_ids:
  - E5
  - E7
  - E8
  summary: The supported graph and citation repairs remain private. No actual histories,
    canonical bundle or accepted maintained enrichment exists for this proposal.
findings:
- finding_id: F1
  issue_key: chelicerate-nest-scoped-headspace-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported shared-headspace response graph remains private
  description: The maintained nest record lacks the inspected, bounded culture-response
    graph.
  target_ids:
  - habitatmech:GOLD.00a390bd33
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chelicerates_nest.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Incorrect claimed source support is major; missing optional
    bounded graph is minor. Private validation does not resolve maintained findings.
- finding_id: F2
  issue_key: chelicerate-nest-definition-pmid-citations-mismatched
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Two definition PMIDs identify unrelated papers
  description: The maintained notes attribute support to unrelated neuropsychology
    and epithelial-cell publications.
  target_ids:
  - habitatmech:GOLD.00a390bd33
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Incorrect claimed source support is major; missing optional
    bounded graph is minor. Private validation does not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the reviewed nest graph and citation repair after prior batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.00a390bd33
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chelicerates_nest.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh source hashes and prior finding heads; persist a scientific review against
    a retained Git base.
  - Apply the two exact citation-note rows and the overlay while preserving definition,
    identity, parent, category, source path/count/unit and native status derivation.
  - 'Append one actual graph event and three native histories: overlay CREATE, decision
    EDIT and definition-notes EDIT, identifying the actual agent and source access
    outcomes.'
  - Validate the overlay, force and read the complete canary, regenerate the full
    corpus, inspect every changed record, render products and pass evidence, ontology,
    reproduction and full QC checks.
  - Preserve isolate-level shared-headspace and growth-area limits; infer neither
    a particular chemical nor host defense.
  - Commit accepted changes and save an applied follow-up before resolving findings.
limitations:
- Same-agent partial scientific review, not independent or exhaustive mechanism coverage.
- No maintained application or canonical persistence while the previous full QC holds
  the tree fixed.
- The 2022 original is local and unshared; 2021 registration failed without a verified
  import/publication.
- No independent active sequence-accession verification or supplementary-figure examination;
  neither is used for new graph grounding or mediation claims.
- The reviewed broad definition is retained; this one spider-isolate experiment does
  not cover all chelicerate habitation types.
links:
- .temp/soil-causal-20261210/chelicerate-nest-projection-proof.json
- .temp/soil-causal-20261210/chelicerate-nest-proposal-reading.json
- https://doi.org/10.1093/femsle/fnac088
- https://doi.org/10.1016/j.syapm.2021.126222
```
