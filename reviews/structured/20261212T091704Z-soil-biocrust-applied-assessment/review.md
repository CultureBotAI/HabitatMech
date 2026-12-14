# Soil biocrust: applied graph assessment

- Review: 20261212T091704Z-soil-biocrust-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:12:44.744017Z
- Finished UTC: 2026-12-12T09:17:04.565789Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The three pairs of context/response edges are supported within their separate intact-crust and culture-model scopes. A native terminology finding remains: the unqualified GOLD leaf Biological is incorrectly emitted as an exact synonym of soil biocrust. The graph can be retained while this annotation is corrected through authoritative inputs. Full QC and final native persistence remain pending.

## Scope And Provenance

Whole current record and overlay, seven nodes and six edges; both GOLD source concepts, all parent contributions, synonyms, source units and history; relevant primary Methods/Results and original Rajeev Figure 1 and Heredia-Velasquez Figures 2 and 4, visually inspected.

Selection: Exact early soil-graph owner without a saved native assessment in the hidden/ignored-inclusive coverage audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | ENVO:01000910 | Observed terminal exit 0; .temp/soil-causal-20261210/early-biocrust-strict.log; SHA256 3b6e2c79e7f9835ba39b36d87891e5edbd9b93ac77fc64161fd53a52423c698c |
| overlay | passed | True | ENVO:01000910 | Observed terminal exit 0; .temp/soil-causal-20261210/early-biocrust-overlay.log; SHA256 81e3ad96f89fa9b75e7e3f4ee51d74cb8b955eb37e3ca5ed340f7b497fa9a685 |
| Native capture, committed bytes and complete graph projection | passed | True | ENVO:01000910 | All captured native inputs match the current files and declared commit. The complete generated graph equals its overlay. The original article hashes match existing literature ingestion receipts. |
| Complete repository quality gate | skipped | True | ENVO:01000910 | Session 32292 is still active at the frozen base. No final acceptance or completion credit is claimed. |

## Scientific And Domain Assessments

### Soil biocrust identity and native hierarchy

identity: supported. Targets: ENVO:01000910.

The ontology definition and full GOLD paths support soil biocrust, with ITEM decisions for both sources. Each frozen path contributes one ORGANISM assertion; one path collapses two nodes and says so. The later 83/161 BioSample counts and 55/57-sample triads retain different coverage. Soil and the broader biological-or-physical soil-crust parent are coherent. The three ontology superclass rows are reproduced; the unrelated generic-biocrust living-host issue #1382 is not a finding about this owner.

### Wetting response of intact crust

graph: supported. Targets: ENVO:01000910.

The habitat-to-study link and net-CO2-uptake response are supported under the imposed wet-up and coupled light/temperature regime. Four biological flux replicates are distinguished from separate microelectrode measurements. The graph does not isolate temperature, photosynthesis by one taxon or an in situ rain effect.

### Two explicitly bounded culture models

graph: supported. Targets: ENVO:01000910.

The urea-growth pair refers to the axenic PCC 9802 assay and the transcript pair to the joint PCC 9802/METH4 and nitrogen-regime contrast. They do not establish a chain from urea release to uptake to EPS-mediated stabilization. Transcript abundance remains distinct from enzyme abundance/activity, and no strain is asserted to occur in every source attestation.

### Gene identity and model limits

provenance: supported. Targets: ENVO:01000910.

The three gene-function labels remain a scoped transcript endpoint. No accession-specific protein instance is asserted, and legacy genome accessions are not equated to the resequenced genes. No exhaustive current UniProt search or iModulonDB availability check was performed in this assessment; absence of such coverage is not claimed.

### Source leaf exported as an exact synonym

consistency: concern. Targets: ENVO:01000910.

Biological identifies this material only within Soil &gt; Soil crust &gt; Biological. The standalone adjective is not an exact lexical equivalent of soil biocrust. Preserve the original source label/path and revise only the emitted synonym classification.

## Findings

### F1: The contextual GOLD leaf Biological is not an exact synonym of soil biocrust

major / open / confirmed; issue key: envo-01000910-biological-contextual-leaf-synonym.

The native source path supports the habitat identity, but its final adjective is emitted as an unqualified EXACT_SYNONYM. Classify this source-qualified label as related while preserving the exact source attestation and grounded owner.

## Recommended Actions And Acceptance Checks

### A1

Correct the source-qualified synonym after the frozen QC run and saved review.

- Add a guarded ENVO:01000910/GOLD/Biological annotation correction from EXACT_SYNONYM to RELATED_SYNONYM.
- Preserve identity, both GOLD source labels and complete paths, their counts/units, all broader parents and the six supported graph edges.
- Append actual curation history, regenerate through the native validated writer, inspect the complete canary and render, and run required corpus/QC gates.
- Keep this correction separate from the already prepared eighteen-owner batch; save and deduplicate the native finding before any issue publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Whole current record, complete overlay and append-only history | supports | The entire generated record and maintained graph were read, including native identity, parents, synonyms, source attestations and curation events. |
| E2 | curation/decisions.tsv; Exact target/source and parent rows, native ontology rows, source counts and paths | supports | Exact rows were read from authoritative curation and frozen inventories. Source counts retain their native units; later BioSample and triad aggregates are not substituted for the original organism counts. |
| E3 | https://doi.org/10.1038/ismej.2013.83; Rajeev et al. 2013, PMID:23739051; sampling, wet-up/dry-down, biogeochemical Methods and Results | supports | Intact upper-centimetre Moab crust was wetted and incubated under a simulated diel light/temperature regime. Four independent crust samples provided CO2 flux at 42-minute resolution. Oxygen/pH were measured on a separate crust, so their replication is not conflated. Net uptake began within the first hour of wetting under light and reversed to efflux at night. |
| E4 | https://doi.org/10.1038/ismej.2013.83; Original Figure 1, visually inspected with its legend and Methods | supports | The CO2 series shows daytime uptake and nighttime efflux; temperature and light vary together. Dry-down measurements are intermittent. The graph preserves whole-community measurement and does not assign the flux to a particular taxon. |
| E5 | https://doi.org/10.1093/ismejo/wrae246; Heredia-Velasquez et al. 2025, PMID:39673195; culture, urea-growth, genome and RT-qPCR Methods, statistics and relevant Results | supports | Nitrogen-starved PCC 9802 was tested in three independent cultures per urea concentration with N-free and nitrate controls, at 23 C and a fourteen-hour light/ten-hour dark cycle. Medium volume varied to hold total N constant. The six-replicate transcript comparison jointly changes partner presence and N supply; rnpB is the cyanobacterial normalizer. |
| E6 | https://doi.org/10.1093/ismejo/wrae246; Original Figure 2, visually inspected with legend | supports | The cyanobacterial urea-carboxylase, allophanate-hydrolase and UrtB boxes denote increased transcripts in the joint co-culture/nutrient contrast. The legend reports six replicates and Wilcoxon P below 0.05. Pathway arrows in this summary figure are not treated as directly measured interspecies N flux or enzyme catalysis. |
| E7 | https://doi.org/10.1093/ismejo/wrae246; Original Figure 4, visually inspected with legend and growth Methods | supports | PCC 9802 grows at 5 micromolar urea among tested concentrations and not at 2 micromolar. The shaded transition preserves uncertainty between those concentrations. This qualitative growth assay does not estimate Km or an ecological concentration threshold. |

## Limits And Additional Notes

- Full QC session 32292 remains active. This private partial assessment is not a saved native bundle, final acceptance or completion credit.
- The synonym correction is identified but not applied. No issue was created during this private preparation.
- Exact owner/source-key and soil-biocrust synonym issue searches returned no matching item. Issue #1382 was read and concerns generic biocrust and a living-host parent, a different owner and defect. This is not an exhaustive all-comment issue census.
- Relevant main Methods/Results and three original figure images were inspected. Other experiments, supplements and raw data were not independently reanalyzed.
- No exact protein accession, exhaustive UniProt coverage or iModulonDB strain availability is asserted. The native node retains its transcript-measurement scope.
- The two article originals have durable local pending-publication receipts. The two selected urea figure receipts record successful publication; the Rajeev figure receipt records pending publication. These historical receipts are not a fresh cloud-availability check.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T091704Z-soil-biocrust-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil biocrust: applied graph assessment'
started_at: '2026-12-12T09:12:44.744017Z'
finished_at: '2026-12-12T09:17:04.565789Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of earlier applied content against current
    native inputs and inspected primary evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'The three pairs of context/response edges are supported within their separate
  intact-crust and culture-model scopes. A native terminology finding remains: the
  unqualified GOLD leaf Biological is incorrectly emitted as an exact synonym of soil
  biocrust. The graph can be retained while this annotation is corrected through authoritative
  inputs. Full QC and final native persistence remain pending.'
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_biocrust.yaml
    sha256: 9e8d5eb2a4f02683b0c002a756a4696c110c7cdb1ba07f3c1f3ca889d29bf0da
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
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: fd5aa32a83858b63a853e3cf7b999854a09e795161f8a592da4dec5c32c3f5bc
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: history/other/soil_biocrust/2026-12-10T111506Z-codex-gpt-6-dffe82.yaml
    sha256: 9c3d8f27e9fa4c610dd7878a677cf091468e96247e3a35dd136d263715d568c2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000910
  path: data/habitats/terrestrial/soil_biocrust.yaml
  label: soil biocrust
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
scope:
  description: Whole current record and overlay, seven nodes and six edges; both GOLD
    source concepts, all parent contributions, synonyms, source units and history;
    relevant primary Methods/Results and original Rajeev Figure 1 and Heredia-Velasquez
    Figures 2 and 4, visually inspected.
  selection: Exact early soil-graph owner without a saved native assessment in the
    hidden/ignored-inclusive coverage audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
  exclusions:
  - target: Other habitat owners, field-effect extrapolation and fresh ontology/taxonomy
      releases
    reason: The assessment concerns the exact current owner and declared experiment/model
      scope.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/soil_biocrust.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-biocrust-strict.log;
    SHA256 3b6e2c79e7f9835ba39b36d87891e5edbd9b93ac77fc64161fd53a52423c698c
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/soil_biocrust.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-biocrust-overlay.log;
    SHA256 81e3ad96f89fa9b75e7e3f4ee51d74cb8b955eb37e3ca5ed340f7b497fa9a685
- check_id: C3
  name: Native capture, committed bytes and complete graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: All captured native inputs match the current files and declared commit.
    The complete generated graph equals its overlay. The original article hashes match
    existing literature ingestion receipts.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:01000910
  summary: Session 32292 is still active at the frozen base. No final acceptance or
    completion credit is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Whole current record, complete overlay and append-only history
  summary: The entire generated record and maintained graph were read, including native
    identity, parents, synonyms, source attestations and curation events.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: fd5aa32a83858b63a853e3cf7b999854a09e795161f8a592da4dec5c32c3f5bc
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact target/source and parent rows, native ontology rows, source counts
    and paths
  summary: Exact rows were read from authoritative curation and frozen inventories.
    Source counts retain their native units; later BioSample and triad aggregates
    are not substituted for the original organism counts.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: 5e9bcbc4d9d1e20afbe64f6fa65791e40f55f39456450f29ac5a14bccd6e52e1
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2013.83
  locator: Rajeev et al. 2013, PMID:23739051; sampling, wet-up/dry-down, biogeochemical
    Methods and Results
  summary: Intact upper-centimetre Moab crust was wetted and incubated under a simulated
    diel light/temperature regime. Four independent crust samples provided CO2 flux
    at 42-minute resolution. Oxygen/pH were measured on a separate crust, so their
    replication is not conflated. Net uptake began within the first hour of wetting
    under light and reversed to efflux at night.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: f67584a8402c547992e592d94ca38a7921d9ca7b236400eb119c0d8973ddf536
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2013.83
  locator: Original Figure 1, visually inspected with its legend and Methods
  summary: The CO2 series shows daytime uptake and nighttime efflux; temperature and
    light vary together. Dry-down measurements are intermittent. The graph preserves
    whole-community measurement and does not assign the flux to a particular taxon.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: 641fa49ccde9bd02dc8e7407d6b27535bd29eeaa895faf602861b1b7b56aa441
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae246
  locator: Heredia-Velasquez et al. 2025, PMID:39673195; culture, urea-growth, genome
    and RT-qPCR Methods, statistics and relevant Results
  summary: Nitrogen-starved PCC 9802 was tested in three independent cultures per
    urea concentration with N-free and nitrate controls, at 23 C and a fourteen-hour
    light/ten-hour dark cycle. Medium volume varied to hold total N constant. The
    six-replicate transcript comparison jointly changes partner presence and N supply;
    rnpB is the cyanobacterial normalizer.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: 4050e1aae226d1927701b3fe97f4f7d0a45dc7118b5dd1562dd386f76803a0e8
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae246
  locator: Original Figure 2, visually inspected with legend
  summary: The cyanobacterial urea-carboxylase, allophanate-hydrolase and UrtB boxes
    denote increased transcripts in the joint co-culture/nutrient contrast. The legend
    reports six replicates and Wilcoxon P below 0.05. Pathway arrows in this summary
    figure are not treated as directly measured interspecies N flux or enzyme catalysis.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: 35753a07985f7b529d797f1a530fde4e93b4c5a0fcfa09dac41ba42866c04e7f
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae246
  locator: Original Figure 4, visually inspected with legend and growth Methods
  summary: PCC 9802 grows at 5 micromolar urea among tested concentrations and not
    at 2 micromolar. The shaded transition preserves uncertainty between those concentrations.
    This qualitative growth assay does not estimate Km or an ecological concentration
    threshold.
  accessed_at: '2026-12-12T09:17:04.565789Z'
  support: supports
  snapshot_sha256: c644d73a1c6f2ae36fb90ce1c6c363cf79d0e27922111b22cba490170f1e4b2d
assessments:
- assessment_id: A1
  area: identity
  topic: Soil biocrust identity and native hierarchy
  outcome: supported
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E2
  summary: 'The ontology definition and full GOLD paths support soil biocrust, with
    ITEM decisions for both sources. Each frozen path contributes one ORGANISM assertion;
    one path collapses two nodes and says so. The later 83/161 BioSample counts and
    55/57-sample triads retain different coverage. Soil and the broader biological-or-physical
    soil-crust parent are coherent. The three ontology superclass rows are reproduced;
    the unrelated generic-biocrust living-host issue #1382 is not a finding about
    this owner.'
- assessment_id: A2
  area: graph
  topic: Wetting response of intact crust
  outcome: supported
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The habitat-to-study link and net-CO2-uptake response are supported under
    the imposed wet-up and coupled light/temperature regime. Four biological flux
    replicates are distinguished from separate microelectrode measurements. The graph
    does not isolate temperature, photosynthesis by one taxon or an in situ rain effect.
- assessment_id: A3
  area: graph
  topic: Two explicitly bounded culture models
  outcome: supported
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E5
  - E6
  - E7
  summary: The urea-growth pair refers to the axenic PCC 9802 assay and the transcript
    pair to the joint PCC 9802/METH4 and nitrogen-regime contrast. They do not establish
    a chain from urea release to uptake to EPS-mediated stabilization. Transcript
    abundance remains distinct from enzyme abundance/activity, and no strain is asserted
    to occur in every source attestation.
- assessment_id: A4
  area: provenance
  topic: Gene identity and model limits
  outcome: supported
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The three gene-function labels remain a scoped transcript endpoint. No
    accession-specific protein instance is asserted, and legacy genome accessions
    are not equated to the resequenced genes. No exhaustive current UniProt search
    or iModulonDB availability check was performed in this assessment; absence of
    such coverage is not claimed.
- assessment_id: A5
  area: consistency
  topic: Source leaf exported as an exact synonym
  outcome: concern
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E2
  summary: Biological identifies this material only within Soil > Soil crust > Biological.
    The standalone adjective is not an exact lexical equivalent of soil biocrust.
    Preserve the original source label/path and revise only the emitted synonym classification.
findings:
- finding_id: F1
  issue_key: envo-01000910-biological-contextual-leaf-synonym
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: The contextual GOLD leaf Biological is not an exact synonym of soil biocrust
  description: The native source path supports the habitat identity, but its final
    adjective is emitted as an unqualified EXACT_SYNONYM. Classify this source-qualified
    label as related while preserving the exact source attestation and grounded owner.
  target_ids:
  - ENVO:01000910
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded source-qualified synonym classification correction
  rule_id: docs/CURATION.md and .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: The source path establishes the entity; a context-dependent
    adjective is not a standalone lexical equivalent of that entity.
actions:
- action_id: A1
  description: Correct the source-qualified synonym after the frozen QC run and saved
    review.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded source-qualified synonym classification correction
  acceptance_checks:
  - Add a guarded ENVO:01000910/GOLD/Biological annotation correction from EXACT_SYNONYM
    to RELATED_SYNONYM.
  - Preserve identity, both GOLD source labels and complete paths, their counts/units,
    all broader parents and the six supported graph edges.
  - Append actual curation history, regenerate through the native validated writer,
    inspect the complete canary and render, and run required corpus/QC gates.
  - Keep this correction separate from the already prepared eighteen-owner batch;
    save and deduplicate the native finding before any issue publication.
limitations:
- Full QC session 32292 remains active. This private partial assessment is not a saved
  native bundle, final acceptance or completion credit.
- The synonym correction is identified but not applied. No issue was created during
  this private preparation.
- 'Exact owner/source-key and soil-biocrust synonym issue searches returned no matching
  item. Issue #1382 was read and concerns generic biocrust and a living-host parent,
  a different owner and defect. This is not an exhaustive all-comment issue census.'
- Relevant main Methods/Results and three original figure images were inspected. Other
  experiments, supplements and raw data were not independently reanalyzed.
- No exact protein accession, exhaustive UniProt coverage or iModulonDB strain availability
  is asserted. The native node retains its transcript-measurement scope.
- The two article originals have durable local pending-publication receipts. The two
  selected urea figure receipts record successful publication; the Rajeev figure receipt
  records pending publication. These historical receipts are not a fresh cloud-availability
  check.
links:
- https://doi.org/10.1038/ismej.2013.83
- https://doi.org/10.1093/ismejo/wrae246
related_reviews: []
```
