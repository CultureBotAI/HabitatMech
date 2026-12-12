# Salt-marsh/upland transition soil: bounded nitrate-tracer products

- Review: 20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T03:37:43Z
- Finished UTC: 2026-12-12T03:44:20Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing soil identity, parents and scoped citation are supported. A private four-node, three-edge proposal records nitrate-tracer transfer into dinitrogen and ammonium in three Goodwin Islands boundary-soil cores. The same experiment in the broader parent is not independent replication. Application and repository gates remain pending.

## Scope And Provenance

Whole maintained owner, exact source context, selected experiment and complete private projection.

Selection: One graphless salt-marsh/upland transition-soil owner in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private overlay schema | passed | True | habitatmech:GOLD.0bf8cdd127 | Actual terminal exit 0. An earlier private attempt lacked the required empty curation_history list; the corrected scaffold passes without claiming an actual event. |
| Private projection strict validation | passed | True | habitatmech:GOLD.0bf8cdd127 | Actual terminal exit 0; retained log hash verified. |
| Complete-concept isolation | passed | True | habitatmech:GOLD.0bf8cdd127 | Only this owner gains causal_graphs; all other fields and 3,217 other complete concepts are unchanged. |
| Private evidence-format preflight | passed | True | habitatmech:GOLD.0bf8cdd127 | Four NO_QUOTE evidence items and zero errors. Scientific support was separately assessed from the original study and reserve page. |
| Applied repository gates | skipped | True | habitatmech:GOLD.0bf8cdd127 | No maintained application. The separate frozen-baseline full QC does not validate this private proposal. |

## Scientific And Domain Assessments

### Native soil identity and strictly broader parents

grounding: supported. Targets: habitatmech:GOLD.0bf8cdd127.

Retain the native soil identity, ENVO soil genus and broader transition-soil parent. GOLD supplies the exact ecotone context; the older citation supports the coastal vegetation-gradient setting without claiming an upland experiment.

### Tracer nitrogen transfer

graph: supported. Targets: habitatmech:GOLD.0bf8cdd127.

The original selected cores fit the salt-marsh/upland boundary. Product labeling supports nitrate-derived N2 and ammonium under the assay conditions, without unique biological-pathway attribution or field-rate extrapolation.

### Sample and evidence independence

provenance: supported. Targets: habitatmech:GOLD.0bf8cdd127.

Three independently located cores each supply duplicate analytical subsamples. The parent graph cites these same measurements and cannot be counted as replication or confirmation by a separate experiment.

### Preserved source units, empty fields and application gap

completeness: concern. Targets: habitatmech:GOLD.0bf8cdd127.

The single GOLD attestation, omitted zero counters and existing histories remain unchanged; no taxa or environmental parameters are inferred. The private graph still requires actual native application and validation.

## Findings

### F1: A supported salt-marsh/upland tracer experiment is unrepresented

minor / open / confirmed; issue key: gold-0bf8cdd127-transition-soil-tracer-graph-gap.

The exact Goodwin Islands transition-zone soil supports the bounded graph. This private proposal is not yet maintained or credited as completed curation.

## Recommended Actions And Acceptance Checks

### A1

Save this assessment and apply the reviewed owner-specific overlay with actual native events, then regenerate and validate.

- Preserve identity, both parents, source attestation, existing citation notes and history.
- Append actual curation and session-history events; force a canary and inspect its complete record.
- Retain three-core replication, anaerobic potential-assay scope, aggregate N2 and analytical ammonium distinction, and shared parent-experiment provenance.
- Pass causal, strict, evidence, history, reproduction, products and full QC gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh.yaml; Whole owner; exact GOLD path, maintained decision/definition/exclusion, PATHS and soil-ontology rows | supports | The native owner denotes soil at a salt-marsh/upland boundary. Its soil and broader transition-soil parents are strictly broader. One node 8254 is attested; frozen counts are zero and no later exact-path BioSample or triad rows were found. |
| E2 | https://doi.org/10.1016/j.soilbio.2025.109904; Original Methods 2.1, 2.4-2.5, Results 3.2, Figures 3c and 6c, Table 2 | supports | Three Goodwin Islands transition-zone cores yielded nitrate-derived dinitrogen and ammonium under anaerobic, nitrate-amended potential-assay conditions. Analytical duplicates are nested within each core. The measured gas includes the estimated anammox contribution; hypobromite gas is a separate analytical readout of extracted ammonium. |
| E3 | https://www.vims.edu/cbnerr/about/reserve_components/goodwin/; Reserve description and Representative Coastal Habitats paragraphs, read directly | supports | The reserve identifies salt-marsh islands and maritime upland forest. Together with the paper's explicit sampled transition zone, this supports the narrower habitat fit; the reserve page does not establish experimental outcomes. |
| E4 | https://europepmc.org/article/MED/34793796; One exact Europe PMC core metadata record and indexed author abstract | supports | PMID 34793796 resolves to DOI 10.1016/j.scitotenv.2021.151673 and the named coastal salt-marsh vegetation-gradient study. The abstract describes mudflat, Scirpus and Phragmites zones and associations with soil functions. Existing notes correctly distinguish this setting from the GOLD-provided ecotone identity. |
| E5 | src/habitatmech/seed.py; Complete private projection and all-concept comparison | supports | Only the selected owner gains a graph; all other fields, existing history and all 3,217 other complete concepts remain unchanged. |
| E6 | curation/causal_graphs/wetland_upland_transition.yaml; Whole broader-parent overlay and generated parent record; prior review scope exclusion only | supports | The broader parent uses the same three Goodwin cores. Retaining this experiment for the narrower owner adds no independent replication. The prior parent assessment explicitly excluded salt-marsh and freshwater-marsh children; it is not adopted as an assessment of this target. |

## Limits And Additional Notes

- Private proposal only; no maintained event, saved review, applied graph or completion credit.
- Hidden/ignored-inclusive exact-owner searches of maintained overlays and saved structured reviews returned no matches. These searches do not establish literature absence.
- The original Wilson PDF was reused and rehashed. Full Methods/Results and original figures were re-read; the prior full article-text inspection remains recorded. Supplementary tables and raw measurements were not audited.
- The exact site-specific laboratory temperature is in an uninspected supplement; no number is inferred from the study-wide range. Adjacent-estuary salinity is not a soil or assay measurement.
- No causal salinity, flooding, sulfide or organic-matter effect, uniquely microbial fraction, taxon, enzyme, gene requirement or in situ field flux is established.
- The existing citation was verified through exact indexed metadata and author abstract; its full text was not acquired or reassessed. Its correlational analyses are not used as causal graph evidence.
- Selected bibliographic facts were imported durably but publication remains pending. No abstract or full text was submitted. The reused Wilson PDF remains local; no redistribution licence or shared availability is claimed.
- CBORG paid allocation is exhausted. Previously obtained discovery results and public primary-source access support this continuation; no new paid call was made.
- The prior parent review was consulted for its target/exclusion scope only, not reassessed in full or superseded.
- The separate full QC evaluates the committed baseline and cannot validate this private proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers
kind: record
repository: CultureBotAI/HabitatMech
title: 'Salt-marsh/upland transition soil: bounded nitrate-tracer products'
started_at: '2026-12-12T03:37:43Z'
finished_at: '2026-12-12T03:44:20Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole target, native source
    inputs, original experimental Methods and figures, and complete private projection;
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The existing soil identity, parents and scoped citation are supported. A
  private four-node, three-edge proposal records nitrate-tracer transfer into dinitrogen
  and ammonium in three Goodwin Islands boundary-soil cores. The same experiment in
  the broader parent is not independent replication. Application and repository gates
  remain pending.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/causal_graphs/wetland_upland_transition.yaml
    sha256: d6a844bd97505933a86164286cd84ef0e18f40a7e006e9db56c36ff35e038bf0
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: c649e232847b76a0e0b95dff9b5fc05a291f6654f46e388e54181a30c8c691b7
    role: target
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 69ef184919554d5583c2891040fea114bcf2caa1f02bfffaeb0798424d9dcbab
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
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.0bf8cdd127
  path: data/habitats/terrestrial/salt_marsh.yaml
  label: wetland-upland transition salt marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Proposed owner-specific causal overlay
scope:
  description: Whole maintained owner, exact source context, selected experiment and
    complete private projection.
  selection: One graphless salt-marsh/upland transition-soil owner in the frozen soil-related
    inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0bf8cdd127
  exclusions:
  - target: Freshwater-marsh transition soil, marsh interiors, other sites and broader
      parent as a review target
    reason: These are distinct owners or sample zones; only Goodwin transition cores
      are selected. The broader parent is read as provenance context.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh.yaml
  locator: Whole owner; exact GOLD path, maintained decision/definition/exclusion,
    PATHS and soil-ontology rows
  summary: The native owner denotes soil at a salt-marsh/upland boundary. Its soil
    and broader transition-soil parents are strictly broader. One node 8254 is attested;
    frozen counts are zero and no later exact-path BioSample or triad rows were found.
  accessed_at: '2026-12-12T03:44:20Z'
  support: supports
  snapshot_sha256: ff53462aaa82a9975215e394aae10ac7ebe71c355d6587147411fde3481597f2
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2025.109904
  locator: Original Methods 2.1, 2.4-2.5, Results 3.2, Figures 3c and 6c, Table 2
  summary: Three Goodwin Islands transition-zone cores yielded nitrate-derived dinitrogen
    and ammonium under anaerobic, nitrate-amended potential-assay conditions. Analytical
    duplicates are nested within each core. The measured gas includes the estimated
    anammox contribution; hypobromite gas is a separate analytical readout of extracted
    ammonium.
  accessed_at: '2026-12-12T03:44:20Z'
  support: supports
  snapshot_sha256: 35ff4ee9eba0068ea80c1962f42bec69467dd505e882152883ee858244b63dd6
- evidence_id: E3
  kind: primary_source
  reference: https://www.vims.edu/cbnerr/about/reserve_components/goodwin/
  locator: Reserve description and Representative Coastal Habitats paragraphs, read
    directly
  summary: The reserve identifies salt-marsh islands and maritime upland forest. Together
    with the paper's explicit sampled transition zone, this supports the narrower
    habitat fit; the reserve page does not establish experimental outcomes.
  accessed_at: '2026-12-12T03:44:20Z'
  support: supports
  snapshot_sha256: 27470964292606cf70db552ae95cb9f47d206f4193d301b30e69160848e6698d
- evidence_id: E4
  kind: primary_source
  reference: https://europepmc.org/article/MED/34793796
  locator: One exact Europe PMC core metadata record and indexed author abstract
  summary: PMID 34793796 resolves to DOI 10.1016/j.scitotenv.2021.151673 and the named
    coastal salt-marsh vegetation-gradient study. The abstract describes mudflat,
    Scirpus and Phragmites zones and associations with soil functions. Existing notes
    correctly distinguish this setting from the GOLD-provided ecotone identity.
  accessed_at: '2026-12-12T03:44:20Z'
  support: supports
  snapshot_sha256: fd9decb2556bb5b0e9416673a9f4af8725ec699b7b74fd748498ce3ea4567c28
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private projection and all-concept comparison
  summary: Only the selected owner gains a graph; all other fields, existing history
    and all 3,217 other complete concepts remain unchanged.
  accessed_at: '2026-12-12T03:44:20Z'
  support: supports
  snapshot_sha256: 6220a9e3c10e81551ef3854e3cb8eeb294ff765ecd348c999dd8c67c36b185a0
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/wetland_upland_transition.yaml
  locator: Whole broader-parent overlay and generated parent record; prior review
    scope exclusion only
  summary: The broader parent uses the same three Goodwin cores. Retaining this experiment
    for the narrower owner adds no independent replication. The prior parent assessment
    explicitly excluded salt-marsh and freshwater-marsh children; it is not adopted
    as an assessment of this target.
  accessed_at: '2026-12-12T03:44:20Z'
  support: supports
  snapshot_sha256: d6a844bd97505933a86164286cd84ef0e18f40a7e006e9db56c36ff35e038bf0
checks:
- check_id: C1
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/saltmarsh-transition-wilson2025-candidate-v3.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Actual terminal exit 0. An earlier private attempt lacked the required
    empty curation_history list; the corrected scaffold passes without claiming an
    actual event.
- check_id: C2
  name: Private projection strict validation
  command: just validate-strict .temp/soil-causal-20261210/saltmarsh-transition-wilson2025-proof/salt_marsh.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Actual terminal exit 0; retained log hash verified.
- check_id: C3
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/prove_saltmarsh_transition_wilson2025.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Only this owner gains causal_graphs; all other fields and 3,217 other complete
    concepts are unchanged.
- check_id: C4
  name: Private evidence-format preflight
  command: Pinned CLAW evidence validator on private projection without exception
    waivers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: Four NO_QUOTE evidence items and zero errors. Scientific support was separately
    assessed from the original study and reserve page.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: No maintained application. The separate frozen-baseline full QC does not
    validate this private proposal.
findings:
- finding_id: F1
  issue_key: gold-0bf8cdd127-transition-soil-tracer-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported salt-marsh/upland tracer experiment is unrepresented
  description: The exact Goodwin Islands transition-zone soil supports the bounded
    graph. This private proposal is not yet maintained or credited as completed curation.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  field_paths:
  - causal_graphs
  evidence_ids:
  - E2
  - E3
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Proposed owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment opportunity, not a schema requirement
    that every soil carry a generic mechanism.
assessments:
- assessment_id: A1
  area: grounding
  topic: Native soil identity and strictly broader parents
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E4
  summary: Retain the native soil identity, ENVO soil genus and broader transition-soil
    parent. GOLD supplies the exact ecotone context; the older citation supports the
    coastal vegetation-gradient setting without claiming an upland experiment.
- assessment_id: A2
  area: graph
  topic: Tracer nitrogen transfer
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E2
  - E3
  summary: The original selected cores fit the salt-marsh/upland boundary. Product
    labeling supports nitrate-derived N2 and ammonium under the assay conditions,
    without unique biological-pathway attribution or field-rate extrapolation.
- assessment_id: A3
  area: provenance
  topic: Sample and evidence independence
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E2
  - E6
  summary: Three independently located cores each supply duplicate analytical subsamples.
    The parent graph cites these same measurements and cannot be counted as replication
    or confirmation by a separate experiment.
- assessment_id: A4
  area: completeness
  topic: Preserved source units, empty fields and application gap
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E5
  summary: The single GOLD attestation, omitted zero counters and existing histories
    remain unchanged; no taxa or environmental parameters are inferred. The private
    graph still requires actual native application and validation.
actions:
- action_id: A1
  description: Save this assessment and apply the reviewed owner-specific overlay
    with actual native events, then regenerate and validate.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Proposed owner-specific causal overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve identity, both parents, source attestation, existing citation notes and
    history.
  - Append actual curation and session-history events; force a canary and inspect
    its complete record.
  - Retain three-core replication, anaerobic potential-assay scope, aggregate N2 and
    analytical ammonium distinction, and shared parent-experiment provenance.
  - Pass causal, strict, evidence, history, reproduction, products and full QC gates;
    save a linked applied assessment.
limitations:
- Private proposal only; no maintained event, saved review, applied graph or completion
  credit.
- Hidden/ignored-inclusive exact-owner searches of maintained overlays and saved structured
  reviews returned no matches. These searches do not establish literature absence.
- The original Wilson PDF was reused and rehashed. Full Methods/Results and original
  figures were re-read; the prior full article-text inspection remains recorded. Supplementary
  tables and raw measurements were not audited.
- The exact site-specific laboratory temperature is in an uninspected supplement;
  no number is inferred from the study-wide range. Adjacent-estuary salinity is not
  a soil or assay measurement.
- No causal salinity, flooding, sulfide or organic-matter effect, uniquely microbial
  fraction, taxon, enzyme, gene requirement or in situ field flux is established.
- The existing citation was verified through exact indexed metadata and author abstract;
  its full text was not acquired or reassessed. Its correlational analyses are not
  used as causal graph evidence.
- Selected bibliographic facts were imported durably but publication remains pending.
  No abstract or full text was submitted. The reused Wilson PDF remains local; no
  redistribution licence or shared availability is claimed.
- CBORG paid allocation is exhausted. Previously obtained discovery results and public
  primary-source access support this continuation; no new paid call was made.
- The prior parent review was consulted for its target/exclusion scope only, not reassessed
  in full or superseded.
- The separate full QC evaluates the committed baseline and cannot validate this private
  proposal.
links:
- https://doi.org/10.1016/j.soilbio.2025.109904
- https://www.vims.edu/cbnerr/about/reserve_components/goodwin/
- https://europepmc.org/article/MED/34793796
```
