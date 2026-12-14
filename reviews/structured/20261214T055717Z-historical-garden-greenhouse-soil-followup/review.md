# Garden and greenhouse soils: current source transfers and retained experimental scope (historical commit 3c42fa4)

- Review: 20261214T055717Z-historical-garden-greenhouse-soil-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T05:57:17Z
- Finished UTC: 2026-12-14T05:57:17Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

This review preserves the scientific assessment of commit 3c42fa4 from 12 December 2026. Two maintained graphs retain seven scoped edges across current garden and greenhouse soil owners. The added GOLD soil observations preserve counts and units, while site labels have related synonym scope and PREGO projections stay unchanged. No new finding, graph or completed-enrichment credit is claimed. The matching complete quality run subsequently passed and its full log has now been inspected. No result from the later d44 run is substituted.

## Scope And Provenance

Historical observation of commit 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7. Two complete current soil records, source/status/history/synonym changes, their maintained graphs and former-owner provenance.

Selection: Two metadata-changed soil owners whose older graph assessment remains scientifically relevant.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |
| ENVO:00005780 | data/habitats/terrestrial/greenhouse_soil.yaml | generated | greenhouse soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current capture and source conservation | passed | True | ENVO:00002263, ENVO:00005780 | Observed session 60924 exited zero. Complete current target/input capture, exact historical bytes, unchanged graph/PREGO content and unique source transfers verified. Initial private capture assumption about a surviving greenhouse structure was corrected without changing maintained files. |
| Complete corpus reproduction | passed | True | ENVO:00002263, ENVO:00005780 | Actual current applied lane passed; all log hashes verified. |
| Complete committed QC | passed | True | ENVO:00002263, ENVO:00005780 | Historical run at 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7 finished 2026-12-12T18:30:39.755367+00:00 with exit 0: 1303 tests passed, 27 skipped, 1463 histories valid, 3218 records valid and exact corpus/site reproduction. Complete log SHA256 929c0e83180b07eb8cddb1ae5ee74680754c12a7cf23de892927a092bcd7d514 and terminal SHA256 48893bc418c9f427cca0d5455ba0c434fe8698abebc2b1866c897d85a306192e verified. This is the matching historical technical gate, not a fresh biological experiment or current d44 validation. |
| Context citation library retrieval | unavailable | False | ENVO:00002263, ENVO:00005780 | Historical access observation at the original assessment time (2026-12-12T13:59:29Z): Both exact DOI list calls exited zero with empty local results; both get calls exited one with a generic failure. Drive absence, acquisition and sharing are not confirmed. Existing experimental PDFs remain validated locally. No fresh retrieval or current shared availability is asserted in this persistence update. |

## Scientific And Domain Assessments

### Soil material and source migration

identity: supported. Targets: ENVO:00002263, ENVO:00005780.

Current material definitions fit the soil-branch source context. Source transfer preserves distinct assertion units and the surviving site record. Related site labels do not become soil synonyms of exact scope. The former greenhouse record is historical, not a current target.

### Garden field-treatment directions

graph: supported. Targets: ENVO:00002263.

One contextual edge and two parallel soil-property responses retain the randomized horticultural trial, full-rate treatment and measurement limits. No microbial or yield-mediation pathway is introduced.

### Greenhouse combined intervention

graph: supported. Targets: ENVO:00005780.

One contextual edge and three immediate endpoints preserve the combined intervention, plot replication, unspecified random allocation and DNA-marker interpretation. The graph does not extend its effect to later crops or particular taxa.

### Taxa and sample roles

evidence: supported. Targets: ENVO:00002263, ENVO:00005780.

The one-TAXON PREGO observations, scores and strain projections remain unchanged. They are not experimental mediators or independently validated habitat residents. MIxS sampled-medium summaries do not imply that every organism count came from the displayed sample subset.

### Scope and ongoing full QC

completeness: unknown. Targets: ENVO:00002263, ENVO:00005780.

The maintained examples retain bounded support, but exhaustive mechanism coverage and the current complete QC outcome are not established by this private follow-up.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/; Complete two current records and semantic deltas | supports | Both complete current records, their seven directed edges and full evidence notes were read. Their graphs, PREGO observations and projected strains remain identical to the inspected predecessor; only source/status/synonym/history fields differ. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Exact historical-to-current source conservation | supports | The 5014-organism Garden path and 698-organism Greenhouse path each occur once on the current soil-material owner, preserving labels, source IDs, paths, counts and units. The separate garden site keeps its two-TAXON PREGO observation. The old greenhouse construction record is retired; its historical URL maps to the soil owner without asserting ontology equivalence. |
| E3 | data/raw/gold_path_triads.tsv; Current decisions, ontology rows, typed synonyms and MIxS roles | supports | The GOLD paths explicitly identify Soil. Garden medium summaries cover three samples from two studies and identify garden soil; greenhouse summaries cover nine samples from two studies, with greenhouse soil the leading medium at share 0.89. These small sample sets corroborate material context rather than replace the organism inventory. Garden and Greenhouse are related aliases. The soil genus and separate PREGO units remain intact. |
| E4 | reviews/structured/20261210T184552Z-garden-greenhouse-applied-soil-graphs/review.yaml; Complete immutable predecessor review read | supports | The earlier source assessment supports two scoped experimental graphs and reports no finding to retire. Its unavailable full publication QC and TSV diagnostic are historical observations; they are not silently rewritten as current results. |
| E5 | https://doi.org/10.3390/horticulturae7100371; Retained original PDF; Figure 2 on page 8 re-inspected | supports | Full-rate garden-compost filled circles versus control triangles retain higher extractable P and lower bulk density. The figure gives SE bars and eight replicates without selected pairwise significance labels. Earlier complete Methods assessment supplies the randomized blocks and annual amendment. Soil-property responses do not isolate microbial mineralization or a phosphorus-mediated yield mechanism. |
| E6 | https://doi.org/10.3390/horticulturae8060476; Retained original PDF; page 4 Results and Figure 1 re-inspected | supports | Immediate combined-treatment NH4-N and bacterial DNA-marker increases and fungal DNA-marker decrease retain reported P&lt;0.05. Later crop samplings do not retain significant marker contrasts. The inconsistent bacterial percentage remains excluded. Earlier Methods reading supplies the three plot replicates, compound treatment and DNA assay; no component effect, viable-cell change, expression or pathogen mediation is inferred. |
| E7 | https://pubmed.ncbi.nlm.nih.gov/37032858/; PubMed search rendering and corresponding publisher header/abstract | supports | PMID 37032858 matches DOI 10.3389/fmicb.2023.1121199 and the tea-garden soil study. This confirms contextual citation identity, not membership of the frozen GOLD organism set. Direct PubMed opening returned a browser check. No new full-paper assessment or durable source download is claimed. |
| E8 | https://pubmed.ncbi.nlm.nih.gov/42654952/; PubMed metadata and abstract | supports | PMID 42654952 matches DOI 10.3390/microorganisms14081605, a separate greenhouse-soil fertilization study. Its material context is consistent with the cited definition note, without establishing a GOLD sample crosswalk. None of its treatment or predicted-function claims is added to the graph. |
| E9 | src/habitatmech/seed.py; Actual current full-corpus reproduction | supports | The applied records lane passed complete-corpus reproduction with no missing, extra or differing records. These two owners are among the 3200 records unchanged by the latest eighteen-owner application. This proves generation fidelity, not ecological truth. |

## Limits And Additional Notes

- Same-agent partial follow-up, not independent peer review or comprehensive mechanism coverage.
- Earlier original Methods and full source assessments are reused. Renewed reading covers the selected garden figure and greenhouse page 4, not a fresh complete-paper analysis.
- One site per experiment; greenhouse random allocation is unspecified. Technical measures, DNA markers and source-associated taxa do not establish viable populations or causal mediators.
- The two contextual definition citations were checked through public metadata/publisher views only; no complete source acquisition or GOLD sample crosswalk is claimed.
- The retained experimental PDFs keep their earlier validated local import and pending-publication observation. No fresh shared-availability check or publication occurred.
- The context-citation library get failures are generic and do not establish catalog absence. Diagnostic status was pending during preparation.
- The historical complete QC run at 3c42fa4 passed after the original assessment. The later d44 run is separate. This remains a scoped partial scientific review, without whole-goal completion or external issue mutation.
- All uses of current records or input ownership in the retained scientific assessment refer to the captured historical commit 3c42fa4. Later record changes and current library publication states are outside this update.
- The original private assessment 20261212T135929Z-garden-greenhouse-current-source-followup is retained unchanged locally (SHA256 ba076d1157df2417d083ad7343b456469a9e34a8a32860712556129ed1b754b8). The new document updates only identity/timing, historical framing, the matching QC result and access-status scope. Findings, predecessor identities, evidence access dates, scientific assessments, actions and boundary decisions are unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T055717Z-historical-garden-greenhouse-soil-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Garden and greenhouse soils: current source transfers and retained experimental
  scope (historical commit 3c42fa4)'
started_at: '2026-12-14T05:57:17Z'
finished_at: '2026-12-14T05:57:17Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent current-record and source-conservation follow-up,
    reusing original source assessment and renewing selected original figure/results
    reading. Not independent peer review. Historical scientific reading is reused
    through exact draft and preview hashes. This update inspects the matching completed
    quality log and corrects persistence wording; it is not a new primary-source or
    current-d44 scientific review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: This review preserves the scientific assessment of commit 3c42fa4 from 12
  December 2026. Two maintained graphs retain seven scoped edges across current garden
  and greenhouse soil owners. The added GOLD soil observations preserve counts and
  units, while site labels have related synonym scope and PREGO projections stay unchanged.
  No new finding, graph or completed-enrichment credit is claimed. The matching complete
  quality run subsequently passed and its full log has now been inspected. No result
  from the later d44 run is substituted.
source:
  git_revision: 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/garden_soil.yaml
    sha256: 32cdcdeaba33224882c28199973ab52bdf2f6b3ea33781b99156b502c165e07a
    role: context
  - path: curation/causal_graphs/greenhouse_soil.yaml
    sha256: 82301d0d6c8190b67ba537d0b8c432b86222d5dec2bf1a33950dabd9f27baa97
    role: context
  - path: curation/decisions.tsv
    sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1234e5d330315081e7e5c6c3bad2971292b7aff64666fe432103086bdb4809a1
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/terrestrial/garden.yaml
    sha256: 2fa33e7f648db3a3ebbeed79f4107fde2562ba4178694d53c88c788f50996702
    role: context
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: e9ab12c5c6a7011e79b7777edc5bddbd616bc492419f0e2f8fb21dd571685c2e
    role: target
  - path: data/habitats/terrestrial/greenhouse_soil.yaml
    sha256: 19c1fe0a4de4e2a37d74eed0c7732b5f09206ebc4fdabd970e7dc6eb71f50ebd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T184552Z-garden-greenhouse-applied-soil-graphs/review.yaml
    sha256: 6a63fe64a80aa81eb284282a005ac92fee295173d43cfedcb95fefbd391ff70e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002263
  path: data/habitats/terrestrial/garden_soil.yaml
  label: garden soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Unchanged maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific grounding and review
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Site-label synonym scope
- target_id: ENVO:00005780
  path: data/habitats/terrestrial/greenhouse_soil.yaml
  label: greenhouse soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/greenhouse_soil.yaml
    role: Unchanged maintained causal graph
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific grounding and review
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Site-label synonym scope
scope:
  description: Historical observation of commit 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
    Two complete current soil records, source/status/history/synonym changes, their
    maintained graphs and former-owner provenance.
  selection: Two metadata-changed soil owners whose older graph assessment remains
    scientifically relevant.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - ENVO:00002263
  - ENVO:00005780
  exclusions:
  - target: Other site and child-record graphs
    reason: Garden site and related child rows are context for source routing only.
  - target: Exhaustive mechanism, raw taxon and new context-paper experimental review
    reason: The unchanged scoped graph evidence is the subject; separate citations
      are checked only for identity and material context.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/
  locator: Complete two current records and semantic deltas
  summary: Both complete current records, their seven directed edges and full evidence
    notes were read. Their graphs, PREGO observations and projected strains remain
    identical to the inspected predecessor; only source/status/synonym/history fields
    differ.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: cff66ced278c33807f508e331b211204b5bfa5377346507943e0252f0f6e2774
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact historical-to-current source conservation
  summary: The 5014-organism Garden path and 698-organism Greenhouse path each occur
    once on the current soil-material owner, preserving labels, source IDs, paths,
    counts and units. The separate garden site keeps its two-TAXON PREGO observation.
    The old greenhouse construction record is retired; its historical URL maps to
    the soil owner without asserting ontology equivalence.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: 293775bb7879f9a24b0b31cff2a247f4c497e686fec3885be1773109374dd6fc
- evidence_id: E3
  kind: authority
  reference: data/raw/gold_path_triads.tsv
  locator: Current decisions, ontology rows, typed synonyms and MIxS roles
  summary: The GOLD paths explicitly identify Soil. Garden medium summaries cover
    three samples from two studies and identify garden soil; greenhouse summaries
    cover nine samples from two studies, with greenhouse soil the leading medium at
    share 0.89. These small sample sets corroborate material context rather than replace
    the organism inventory. Garden and Greenhouse are related aliases. The soil genus
    and separate PREGO units remain intact.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: 29379c901e714ac79262396428eb07cd1a0b92ec637e0fafe077d1c784468752
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261210T184552Z-garden-greenhouse-applied-soil-graphs/review.yaml
  locator: Complete immutable predecessor review read
  summary: The earlier source assessment supports two scoped experimental graphs and
    reports no finding to retire. Its unavailable full publication QC and TSV diagnostic
    are historical observations; they are not silently rewritten as current results.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: 6a63fe64a80aa81eb284282a005ac92fee295173d43cfedcb95fefbd391ff70e
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae7100371
  locator: Retained original PDF; Figure 2 on page 8 re-inspected
  summary: Full-rate garden-compost filled circles versus control triangles retain
    higher extractable P and lower bulk density. The figure gives SE bars and eight
    replicates without selected pairwise significance labels. Earlier complete Methods
    assessment supplies the randomized blocks and annual amendment. Soil-property
    responses do not isolate microbial mineralization or a phosphorus-mediated yield
    mechanism.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: 0e1589053431b2f14c6448f8cf68c935b0ac8a4923972da0d86936e6e92e5315
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae8060476
  locator: Retained original PDF; page 4 Results and Figure 1 re-inspected
  summary: Immediate combined-treatment NH4-N and bacterial DNA-marker increases and
    fungal DNA-marker decrease retain reported P<0.05. Later crop samplings do not
    retain significant marker contrasts. The inconsistent bacterial percentage remains
    excluded. Earlier Methods reading supplies the three plot replicates, compound
    treatment and DNA assay; no component effect, viable-cell change, expression or
    pathogen mediation is inferred.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: ce31fadc51e72b9ae9462f73c134b4e7b7632bcc1a57f3a43abd17944a6422d0
- evidence_id: E7
  kind: authority
  reference: https://pubmed.ncbi.nlm.nih.gov/37032858/
  locator: PubMed search rendering and corresponding publisher header/abstract
  summary: PMID 37032858 matches DOI 10.3389/fmicb.2023.1121199 and the tea-garden
    soil study. This confirms contextual citation identity, not membership of the
    frozen GOLD organism set. Direct PubMed opening returned a browser check. No new
    full-paper assessment or durable source download is claimed.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
- evidence_id: E8
  kind: authority
  reference: https://pubmed.ncbi.nlm.nih.gov/42654952/
  locator: PubMed metadata and abstract
  summary: PMID 42654952 matches DOI 10.3390/microorganisms14081605, a separate greenhouse-soil
    fertilization study. Its material context is consistent with the cited definition
    note, without establishing a GOLD sample crosswalk. None of its treatment or predicted-function
    claims is added to the graph.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
- evidence_id: E9
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Actual current full-corpus reproduction
  summary: The applied records lane passed complete-corpus reproduction with no missing,
    extra or differing records. These two owners are among the 3200 records unchanged
    by the latest eighteen-owner application. This proves generation fidelity, not
    ecological truth.
  accessed_at: '2026-12-12T13:59:29Z'
  support: supports
  snapshot_sha256: ec98a4437387b4bebe6aa3de13913aaf8ce031674e4a4b417b3108030e53dce0
checks:
- check_id: C1
  name: Current capture and source conservation
  command: uv run python .temp/soil-causal-20261210/capture_garden_greenhouse_followup_3c42fa4_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: Observed session 60924 exited zero. Complete current target/input capture,
    exact historical bytes, unchanged graph/PREGO content and unique source transfers
    verified. Initial private capture assumption about a surviving greenhouse structure
    was corrected without changing maintained files.
- check_id: C2
  name: Complete corpus reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: Actual current applied lane passed; all log hashes verified.
- check_id: C3
  name: Complete committed QC
  command: just qc
  status: passed
  required: true
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: 'Historical run at 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7 finished 2026-12-12T18:30:39.755367+00:00
    with exit 0: 1303 tests passed, 27 skipped, 1463 histories valid, 3218 records
    valid and exact corpus/site reproduction. Complete log SHA256 929c0e83180b07eb8cddb1ae5ee74680754c12a7cf23de892927a092bcd7d514
    and terminal SHA256 48893bc418c9f427cca0d5455ba0c434fe8698abebc2b1866c897d85a306192e
    verified. This is the matching historical technical gate, not a fresh biological
    experiment or current d44 validation.'
  exit_code: 0
- check_id: C4
  name: Context citation library retrieval
  status: unavailable
  required: false
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: 'Historical access observation at the original assessment time (2026-12-12T13:59:29Z):
    Both exact DOI list calls exited zero with empty local results; both get calls
    exited one with a generic failure. Drive absence, acquisition and sharing are
    not confirmed. Existing experimental PDFs remain validated locally. No fresh retrieval
    or current shared availability is asserted in this persistence update.'
findings: []
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material and source migration
  outcome: supported
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  - E8
  summary: Current material definitions fit the soil-branch source context. Source
    transfer preserves distinct assertion units and the surviving site record. Related
    site labels do not become soil synonyms of exact scope. The former greenhouse
    record is historical, not a current target.
- assessment_id: A2
  area: graph
  topic: Garden field-treatment directions
  outcome: supported
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E1
  - E4
  - E5
  summary: One contextual edge and two parallel soil-property responses retain the
    randomized horticultural trial, full-rate treatment and measurement limits. No
    microbial or yield-mediation pathway is introduced.
- assessment_id: A3
  area: graph
  topic: Greenhouse combined intervention
  outcome: supported
  target_ids:
  - ENVO:00005780
  evidence_ids:
  - E1
  - E4
  - E6
  summary: One contextual edge and three immediate endpoints preserve the combined
    intervention, plot replication, unspecified random allocation and DNA-marker interpretation.
    The graph does not extend its effect to later crops or particular taxa.
- assessment_id: A4
  area: evidence
  topic: Taxa and sample roles
  outcome: supported
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The one-TAXON PREGO observations, scores and strain projections remain
    unchanged. They are not experimental mediators or independently validated habitat
    residents. MIxS sampled-medium summaries do not imply that every organism count
    came from the displayed sample subset.
- assessment_id: A5
  area: completeness
  topic: Scope and ongoing full QC
  outcome: unknown
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  evidence_ids:
  - E4
  - E9
  summary: The maintained examples retain bounded support, but exhaustive mechanism
    coverage and the current complete QC outcome are not established by this private
    follow-up.
actions: []
limitations:
- Same-agent partial follow-up, not independent peer review or comprehensive mechanism
  coverage.
- Earlier original Methods and full source assessments are reused. Renewed reading
  covers the selected garden figure and greenhouse page 4, not a fresh complete-paper
  analysis.
- One site per experiment; greenhouse random allocation is unspecified. Technical
  measures, DNA markers and source-associated taxa do not establish viable populations
  or causal mediators.
- The two contextual definition citations were checked through public metadata/publisher
  views only; no complete source acquisition or GOLD sample crosswalk is claimed.
- The retained experimental PDFs keep their earlier validated local import and pending-publication
  observation. No fresh shared-availability check or publication occurred.
- The context-citation library get failures are generic and do not establish catalog
  absence. Diagnostic status was pending during preparation.
- The historical complete QC run at 3c42fa4 passed after the original assessment.
  The later d44 run is separate. This remains a scoped partial scientific review,
  without whole-goal completion or external issue mutation.
- All uses of current records or input ownership in the retained scientific assessment
  refer to the captured historical commit 3c42fa4. Later record changes and current
  library publication states are outside this update.
links:
- reviews/structured/20261210T184552Z-garden-greenhouse-applied-soil-graphs/review.yaml
- https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1121199/full
notes:
- The original private assessment 20261212T135929Z-garden-greenhouse-current-source-followup
  is retained unchanged locally (SHA256 ba076d1157df2417d083ad7343b456469a9e34a8a32860712556129ed1b754b8).
  The new document updates only identity/timing, historical framing, the matching
  QC result and access-status scope. Findings, predecessor identities, evidence access
  dates, scientific assessments, actions and boundary decisions are unchanged.
```
