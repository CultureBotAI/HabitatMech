# Coal slurry: enrichment methane response, suspension hierarchy and citation repair

- Review: 20261213T164707Z-coal-slurry-assay-hierarchy-and-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T16:45:06.318410Z
- Finished UTC: 2026-12-13T16:47:07.663491Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph represents the coal-versus-glass-bead methane response of a slurry-derived enrichment. The proposal also places the suspension under slurry, excludes its containing-well parent, and repairs citation support. Application and full acceptance remain.

## Scope And Provenance

One deep-subsurface coal-slurry record and a bounded slurry-derived laboratory substrate experiment.

Selection: GOLD.2ffc007bf2 from the expanded terrestrial graphless queue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2ffc007bf2 | data/habitats/terrestrial/coal_slurry.yaml | generated | coalbed methane well coal slurry |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.2ffc007bf2 | Actual private validation; log SHA256 62cf1fdd7aad6a1043c17e4845df2b0b826ae57913b822ef3b6a34242d9b60db. |
| overlay | passed | True | habitatmech:GOLD.2ffc007bf2 | Actual private validation; log SHA256 b466594de5051de0564b865046782d257ea58aae768018c0e490f9b6905e550f. |
| projection-strict | passed | True | habitatmech:GOLD.2ffc007bf2 | Actual private validation; log SHA256 fe733b82a8ff1840822e80de6b30388233f7c44aca315980fa66ca297528ca0d. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.2ffc007bf2 | No maintained application. Actual event/histories, forced canary, full generation, rendering, evidence/ontology checks and fresh full QC remain. The running QC tests the preceding batch. |

## Scientific And Domain Assessments

### Suspension identity and material genus

identity: supported. Targets: habitatmech:GOLD.2ffc007bf2.

Preserve the minted coalbed-well slurry identity and qualified synonym. A generic slurry ontology term is broader, not an exact identity. Coal remains a component in the definition and raw medium evidence.

### Coal component and containing well are not broader classes

grounding: concern. Targets: habitatmech:GOLD.2ffc007bf2.

Replace the rock genus with slurry and exclude only the exact GOLD well-parent contribution. Retain ADD parent mode, path provenance and terrestrial category.

### Directed whole-substrate methane response

graph: supported. Targets: habitatmech:GOLD.2ffc007bf2.

One provenance edge connects slurry to the enriched inoculum experiment; one response edge represents greater measured methane with SubC coal than GB. Whole-substrate, duration, temperature, comparator and replication limits are explicit.

### Assay scope and unsupported transfers

evidence: supported. Targets: habitatmech:GOLD.2ffc007bf2.

The reported headspace endpoint is not fresh field flux, a total dissolved/adsorbed gas balance or a specific metabolic mediator. Within-coal algae-versus-control final yield was nonsignificant and is not represented as increased.

### Misplaced citation support and distinct source units

provenance: concern. Targets: habitatmech:GOLD.2ffc007bf2.

Withdraw the unrelated dentistry PMID. Do not call the real coal-geochemistry DOI nonexistent; its habitat support is unverified. Raw 143 BioSamples and triad sample counts are not promoted into source-node assertion counts.

### Private proposal remains unaccepted

completeness: concern. Targets: habitatmech:GOLD.2ffc007bf2.

The supported graph and input repairs are private. Actual histories, canonical scientific review persistence and maintained acceptance remain.

## Findings

### F1: Supported slurry-derived assay graph remains private

minor / open / confirmed; issue key: coal-slurry-scoped-methane-response-graph-missing.

The maintained record lacks the inspected bounded enrichment response graph.

### F2: Suspension is typed under its component and containing well

major / open / confirmed; issue key: coal-slurry-component-and-context-parents.

A suspended mixture is not a subtype of the coal rock or of the borehole from which it is collected.

### F3: Definition support includes an unrelated PMID

major / open / confirmed; issue key: coal-slurry-definition-citation-support.

The maintained notes cite a preventive-dentistry publication and an unverified coal-statistics support claim.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed coal-slurry graph and exact hierarchy/citation repair after preceding batch acceptance.

- Refresh source hashes and finding heads; persist the scientific review against a retained Git base.
- Apply the overlay and three exact input rows: decision notes, definition/genus and containing-well parent exclusion. Preserve identifier, native status derivation, source provenance and counts.
- Append one actual graph event and four native histories: overlay CREATE, decision EDIT, definition EDIT and parent exclusion EDIT, with actual agent and access outcomes.
- Validate overlays, force and read the whole canary, regenerate and inspect the full corpus, render products, and pass evidence, ontology, reproduction and fresh full QC checks.
- Retain enrichment, assay and replication limits; do not infer specific mediation, field flux or a positive algal final-yield effect.
- Commit accepted changes and save an applied follow-up before resolving findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coal_slurry.yaml; Whole current record and exact owner rows | supports | Minted UNGROUNDED, ITEM-derived REVIEWED coal-fines suspension; currently has coal and containing-well parents, no graph or asserted source-node count. |
| E2 | https://doi.org/10.3389/fmicb.2023.1097500; Original XML Methods, main methane Results, Discussion and Figure 1 caption | supports | Down-well sampler slurries were enriched for 361 days. Unamended SubC coal treatment then produced greater reported methane than glass-bead control in a 116-day, three-bottle-per-condition experiment. Main Results reports P&lt;0.05. |
| E3 | https://www.frontiersin.org/files/Articles/1097500/xml-images/fmicb-14-1097500-g001.webp; Original Figure 1, visually inspected panel A | supports | Red SubC curve exceeds the black GB control in the unamended experiment; caption defines SD error bars from triplicate microcosms. No numerical effect digitized. |
| E4 | data/raw/ontology_terms.tsv; Exact active ENVO:03600017 and ENVO:02000091 rows, cross-checked with original 2026-10-23 ENVO OBO | supports | Slurry is insoluble particles suspended in liquid; coal is a sedimentary rock. The suspension belongs under slurry. Parent well record is a constructed borehole context, not a broader material class. |
| E5 | .temp/soil-causal-20261210/coal-core-initial-source-screening.json; Preserved PubMed and Crossref source-identity screening | supports | PMID 20581832 is Nanomaterials in preventive dentistry. The old DOI is a real coal-geochemistry statistics paper whose original full text was unavailable; its support for this habitat remains unestablished. |
| E6 | .temp/soil-causal-20261210/coal-slurry-projection-proof.json; Private complete-corpus projection and actual validation logs | supports | Only this owner changes: graph, definition genus, parents and derived history. Current/projection strict validation and overlay validation pass; 3217 other complete concepts unchanged. |
| E7 | .temp/soil-causal-20261210/coal-slurry-source-reading.json; Source assessment and causal limits | supports | Retain the 361-day enrichment and three-bottle experimental unit. No fresh field response, chemical/genetic mediator, independent well replication, total methane balance or positive within-coal algae final-yield edge. |
| E8 | .temp/soil-causal-20261210/coal-slurry-proposal-reading.json; Whole current/projected content, exact row and diff reading | supports | Whole projected record, candidate overlay, derived history, exact edited rows and diff read. Source attestation, category, synonym and status derivation preserved. |
| E9 | .temp/soil-causal-20261210/coal-slurry-library-state.json; Validated originals and registration outcomes | supports | Original XML and figure validated locally; CC BY 4.0. Both registrations returned generic exit 1; no verified import/publication and no retry. Lookup overlap is recorded truthfully. |

## Limits And Additional Notes

- Same-agent partial review, not independent or exhaustive mechanism coverage.
- No maintained application or canonical persistence while the preceding full QC holds the tree fixed.
- Three experimental bottles share a pre-enriched inoculum; this is not independent field replication or a direct fresh-slurry response.
- Supplementary statistical tables were not inspected; main Results supports the reported qualitative comparison without an exact pairwise P value.
- Both selected CC BY originals remain locally validated after generic registration failure; no successful shared copy is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T164707Z-coal-slurry-assay-hierarchy-and-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coal slurry: enrichment methane response, suspension hierarchy and citation
  repair'
started_at: '2026-12-13T16:45:06.318410Z'
finished_at: '2026-12-13T16:47:07.663491Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent review of complete current/projected record, exact
    input rows, original Methods and Figure 1. Not independent peer review.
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
  - path: data/habitats/terrestrial/coal_slurry.yaml
    sha256: 50ea6b1808875ee54fc8b9e9934691adce035557967a0edd06c471d0e07f3d50
    role: target
  - path: data/habitats/terrestrial/coalbed_methane_well.yaml
    sha256: f06a18a53f643d71d579143a2a1923b1b70d809a388e97e2304909d65136ea28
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
- target_id: habitatmech:GOLD.2ffc007bf2
  path: data/habitats/terrestrial/coal_slurry.yaml
  label: coalbed methane well coal slurry
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_slurry.yaml
    role: Maintained target input
summary: A private graph represents the coal-versus-glass-bead methane response of
  a slurry-derived enrichment. The proposal also places the suspension under slurry,
  excludes its containing-well parent, and repairs citation support. Application and
  full acceptance remain.
scope:
  description: One deep-subsurface coal-slurry record and a bounded slurry-derived
    laboratory substrate experiment.
  selection: GOLD.2ffc007bf2 from the expanded terrestrial graphless queue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2ffc007bf2
  exclusions:
  - target: Fresh slurry field flux and historical GOLD BioSamples
    reason: The experiment used a 361-day enrichment; no equivalence to the GOLD specimens
      is established.
  - target: Specific taxon, protein or chemical mediation and total gas balance
    reason: The whole-substrate comparison measures headspace gases and does not isolate
      those mechanisms.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/coal_slurry.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  summary: Actual private validation; log SHA256 62cf1fdd7aad6a1043c17e4845df2b0b826ae57913b822ef3b6a34242d9b60db.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/coal-slurry-private/coal_slurry.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  summary: Actual private validation; log SHA256 b466594de5051de0564b865046782d257ea58aae768018c0e490f9b6905e550f.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/coal-slurry-private/projection-coal_slurry.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  summary: Actual private validation; log SHA256 fe733b82a8ff1840822e80de6b30388233f7c44aca315980fa66ca297528ca0d.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  summary: No maintained application. Actual event/histories, forced canary, full
    generation, rendering, evidence/ontology checks and fresh full QC remain. The
    running QC tests the preceding batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coal_slurry.yaml
  locator: Whole current record and exact owner rows
  summary: Minted UNGROUNDED, ITEM-derived REVIEWED coal-fines suspension; currently
    has coal and containing-well parents, no graph or asserted source-node count.
  snapshot_sha256: 50ea6b1808875ee54fc8b9e9934691adce035557967a0edd06c471d0e07f3d50
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2023.1097500
  locator: Original XML Methods, main methane Results, Discussion and Figure 1 caption
  summary: Down-well sampler slurries were enriched for 361 days. Unamended SubC coal
    treatment then produced greater reported methane than glass-bead control in a
    116-day, three-bottle-per-condition experiment. Main Results reports P<0.05.
  snapshot_sha256: 4e97b4f04ee5ade327ab5b9ed2b7c5719d69175562d541555c18154019889c7a
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/1097500/xml-images/fmicb-14-1097500-g001.webp
  locator: Original Figure 1, visually inspected panel A
  summary: Red SubC curve exceeds the black GB control in the unamended experiment;
    caption defines SD error bars from triplicate microcosms. No numerical effect
    digitized.
  snapshot_sha256: 7274e628c08b90ccf952bde084aba52456cb21b2f2072ceccb136d2792eba8c1
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Exact active ENVO:03600017 and ENVO:02000091 rows, cross-checked with original
    2026-10-23 ENVO OBO
  summary: Slurry is insoluble particles suspended in liquid; coal is a sedimentary
    rock. The suspension belongs under slurry. Parent well record is a constructed
    borehole context, not a broader material class.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-core-initial-source-screening.json
  locator: Preserved PubMed and Crossref source-identity screening
  summary: PMID 20581832 is Nanomaterials in preventive dentistry. The old DOI is
    a real coal-geochemistry statistics paper whose original full text was unavailable;
    its support for this habitat remains unestablished.
  snapshot_sha256: cee3acd1c66d796fa6a809d30910a4d6317616e6b9844186774b3ec57db31778
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/coal-slurry-projection-proof.json
  locator: Private complete-corpus projection and actual validation logs
  summary: 'Only this owner changes: graph, definition genus, parents and derived
    history. Current/projection strict validation and overlay validation pass; 3217
    other complete concepts unchanged.'
  snapshot_sha256: d2b93526bb6361f01237881e1e6cb2e386c8a8043ab87bb032badb92688b2ba7
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-slurry-source-reading.json
  locator: Source assessment and causal limits
  summary: Retain the 361-day enrichment and three-bottle experimental unit. No fresh
    field response, chemical/genetic mediator, independent well replication, total
    methane balance or positive within-coal algae final-yield edge.
  snapshot_sha256: 24fa0a1a6b1980bb257242740d3e98f2124ba6933c8b2cd7208794b7051f3825
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-slurry-proposal-reading.json
  locator: Whole current/projected content, exact row and diff reading
  summary: Whole projected record, candidate overlay, derived history, exact edited
    rows and diff read. Source attestation, category, synonym and status derivation
    preserved.
  snapshot_sha256: ba0a64229148f67ec633854694abae25212a6ed976223e789eae27288b2b2277
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-slurry-library-state.json
  locator: Validated originals and registration outcomes
  summary: Original XML and figure validated locally; CC BY 4.0. Both registrations
    returned generic exit 1; no verified import/publication and no retry. Lookup overlap
    is recorded truthfully.
  snapshot_sha256: 3b7dfbffc5fa1f99c745b5051ba95c3c0703106c173c488b9fcd606047c9efce
  accessed_at: '2026-12-13T16:47:07.663491Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Suspension identity and material genus
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: Preserve the minted coalbed-well slurry identity and qualified synonym.
    A generic slurry ontology term is broader, not an exact identity. Coal remains
    a component in the definition and raw medium evidence.
- assessment_id: A2
  area: grounding
  topic: Coal component and containing well are not broader classes
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  evidence_ids:
  - E1
  - E4
  - E6
  summary: Replace the rock genus with slurry and exclude only the exact GOLD well-parent
    contribution. Retain ADD parent mode, path provenance and terrestrial category.
- assessment_id: A3
  area: graph
  topic: Directed whole-substrate methane response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  evidence_ids:
  - E2
  - E3
  - E6
  - E7
  summary: One provenance edge connects slurry to the enriched inoculum experiment;
    one response edge represents greater measured methane with SubC coal than GB.
    Whole-substrate, duration, temperature, comparator and replication limits are
    explicit.
- assessment_id: A4
  area: evidence
  topic: Assay scope and unsupported transfers
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  evidence_ids:
  - E2
  - E3
  - E7
  summary: The reported headspace endpoint is not fresh field flux, a total dissolved/adsorbed
    gas balance or a specific metabolic mediator. Within-coal algae-versus-control
    final yield was nonsignificant and is not represented as increased.
- assessment_id: A5
  area: provenance
  topic: Misplaced citation support and distinct source units
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  evidence_ids:
  - E1
  - E5
  - E6
  summary: Withdraw the unrelated dentistry PMID. Do not call the real coal-geochemistry
    DOI nonexistent; its habitat support is unverified. Raw 143 BioSamples and triad
    sample counts are not promoted into source-node assertion counts.
- assessment_id: A6
  area: completeness
  topic: Private proposal remains unaccepted
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  evidence_ids:
  - E6
  - E8
  - E9
  summary: The supported graph and input repairs are private. Actual histories, canonical
    scientific review persistence and maintained acceptance remain.
findings:
- finding_id: F1
  issue_key: coal-slurry-scoped-methane-response-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported slurry-derived assay graph remains private
  description: The maintained record lacks the inspected bounded enrichment response
    graph.
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_slurry.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Incorrect parent semantics and claimed source support are
    major; the optional bounded graph gap is minor. Private validation does not resolve
    maintained findings.
- finding_id: F2
  issue_key: coal-slurry-component-and-context-parents
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Suspension is typed under its component and containing well
  description: A suspended mixture is not a subtype of the coal rock or of the borehole
    from which it is collected.
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  field_paths:
  - definition
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Incorrect parent semantics and claimed source support are
    major; the optional bounded graph gap is minor. Private validation does not resolve
    maintained findings.
- finding_id: F3
  issue_key: coal-slurry-definition-citation-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Definition support includes an unrelated PMID
  description: The maintained notes cite a preventive-dentistry publication and an
    unverified coal-statistics support claim.
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Incorrect parent semantics and claimed source support are
    major; the optional bounded graph gap is minor. Private validation does not resolve
    maintained findings.
actions:
- action_id: R1
  description: Apply the reviewed coal-slurry graph and exact hierarchy/citation repair
    after preceding batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.2ffc007bf2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_slurry.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh source hashes and finding heads; persist the scientific review against
    a retained Git base.
  - 'Apply the overlay and three exact input rows: decision notes, definition/genus
    and containing-well parent exclusion. Preserve identifier, native status derivation,
    source provenance and counts.'
  - 'Append one actual graph event and four native histories: overlay CREATE, decision
    EDIT, definition EDIT and parent exclusion EDIT, with actual agent and access
    outcomes.'
  - Validate overlays, force and read the whole canary, regenerate and inspect the
    full corpus, render products, and pass evidence, ontology, reproduction and fresh
    full QC checks.
  - Retain enrichment, assay and replication limits; do not infer specific mediation,
    field flux or a positive algal final-yield effect.
  - Commit accepted changes and save an applied follow-up before resolving findings.
limitations:
- Same-agent partial review, not independent or exhaustive mechanism coverage.
- No maintained application or canonical persistence while the preceding full QC holds
  the tree fixed.
- Three experimental bottles share a pre-enriched inoculum; this is not independent
  field replication or a direct fresh-slurry response.
- Supplementary statistical tables were not inspected; main Results supports the reported
  qualitative comparison without an exact pairwise P value.
- Both selected CC BY originals remain locally validated after generic registration
  failure; no successful shared copy is claimed.
links:
- .temp/soil-causal-20261210/coal-slurry-projection-proof.json
- .temp/soil-causal-20261210/coal-slurry-proposal-reading.json
- https://doi.org/10.3389/fmicb.2023.1097500
```
