# Wetland salt-marsh soil: measured aldicarb and inhibitor responses

- Review: 20261211T154247Z-wetland-saltmarsh-soil-aldicarb-experiment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T15:40:03.056559Z
- Finished UTC: 2026-12-11T15:42:47Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Original scanned pages support five bounded edges for an anoxic salt-marsh soil slurry experiment. Aldicarb increases methane accumulation and early methylamine amount, while BES cotreatment suppresses methane. The graph preserves unresolved hydrolysis attribution and carbon-source mediation.

## Scope And Provenance

Whole record, exact native input rows, all five graph edges, all five original scanned article pages and the complete private projection.

Selection: Wetland salt-marsh soil owner, separate from the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d17e0fdbe | data/habitats/terrestrial/salt_marsh__657e2c21.yaml | generated | wetland salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.3d17e0fdbe | Terminal exit 0; log SHA256 50456eea211aaa8bb7aab0bc95c42d86c3e800b68fb6b48b8afad40c439b94fe |
| baseline-strict | passed | True | habitatmech:GOLD.3d17e0fdbe | Terminal exit 0; log SHA256 85c02c9b74c73bf1f0816eebb3e5ebc6fcc334c841fb958bffaef3f48eb01238 |
| Complete native conservation proof | passed | True | habitatmech:GOLD.3d17e0fdbe | All 3218 other complete concepts and all other target fields are identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.3d17e0fdbe | Actual events/history, forced canary, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Soil material and setting

identity: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

The original authors explicitly describe soil cores from salt-marsh vegetation, then homogenized sediment-soil slurries. This supports the current general salt-marsh soil identity without substituting an aquatic sediment or transition-zone owner.

### Observed treatment responses

graph: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

Figure 3 supports aldicarb-to-methane, aldicarb-to-early-methylamine and BES-cotreatment-to-lower-methane effects plus two habitat-context edges. The graph uses qualitative plotted contrasts and does not invent significance statistics or digitized effect sizes.

### Mechanistic limits

evidence: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

No methylamine-to-methane causal edge is asserted. An N-methyl carbon tracer was unavailable, methylamine loss continued under BES and killed controls for hydrolysis were confounded by measurement interference. Unique organisms, enzymes, biological hydrolysis and field emissions are not established.

### Replication and preservation

provenance: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

Figure 3 has duplicate laboratory flasks, not replicated independent marshes. Other trials and compounds in Figure 4/Table 1 are not pooled into this experiment. Native source units and all other target fields remain unchanged.

### Source acquisition and rights

evidence: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

Valency and primary PubMed/PMC identify the article. The configured catalog lookup and get were attempted; get failed generically and is not evidence of catalog absence. The apparent PDF response was HTML and was rejected. Five publisher-provided PMC scans were acquired and visually read in full. The source carries ASM copyright without an identified redistribution license; scans remain local and unregistered.

## Findings

### F1: Wetland salt-marsh soil lacks a bounded evidence-backed graph

minor / open / confirmed; issue key: wetland-saltmarsh-soil-evidence-backed-graph-gap.

Add the five-edge slurry experiment with exact doses, controls, duplicate-flask replication and unresolved pathway limits. Preserve the minted soil identity, soil parent and source observation.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the wetland salt-marsh soil graph against the actual later base.

- Preserve soil identity, hierarchy and source observations.
- Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
- Inspect all five edges in the forced canary, preserving treatment-versus-pathway distinctions.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole record and exact native input rows | supports | The minted wetland salt-marsh soil has the broader soil parent, one reviewed GOLD source concept and an uncounted node attestation. The generic Salt marsh leaf remains excluded as an exact synonym. No raw organism, study or BioSample count is promoted into source or experimental replication. |
| E2 | https://doi.org/10.1128/aem.51.6.1247-1251.1986; Original scanned page 1247, sediment source and preparation | supports | The authors collected soil cores from Spartina alterniflora stands at Flax Pond. They distinguish these marsh soil slurries from a separate freshwater aquifer soil experiment. The source supports the general salt-marsh soil target without transferring it to a wetland-upland transition. |
| E3 | https://doi.org/10.1128/aem.51.6.1247-1251.1986; Original scanned page 1248, Methods | supports | Marsh slurries had salinity about 27 g/L and sulfate about 22 mM. Equal acetone controls, N2 flushing, 25 C incubation and gas-chromatographic methane and methylamine methods are specified. Room-temperature evaporation avoids artifactual hydrolysis during analysis; methylamine recovery exceeds 90% and is not corrected. |
| E4 | https://doi.org/10.1128/aem.51.6.1247-1251.1986; Original scanned page 1249, Figure 3 and adjacent Results | supports | Duplicate 50 mL slurries received 42 micromoles aldicarb, 8 mM BES, both, or acetone control. Aldicarb increases methane and causes early methylamine appearance; BES suppresses the methane response. Methylamine loss is not completely blocked. Killed controls for hydrolysis were unusable because they interfered with methylamine measurement. |
| E5 | https://doi.org/10.1128/aem.51.6.1247-1251.1986; Original scanned page 1250, pathway limitations | supports | The authors could not obtain N-methyl-labeled carbamates and could not directly partition carbon flow to methane and carbon dioxide. The proposed methylamine-mediated pathway remains an interpretation. Other compounds, trials and conversion averages are excluded from the selected Figure 3 graph. |
| E6 | src/habitatmech/seed.py; Complete native isolation proof | supports | Only the target causal_graphs field changes; all 3218 other complete concepts and all other target fields remain identical. Candidate/strict gates and closed-schema projected writing pass. |
| E7 | reviews/structured; Ignored-inclusive prior-review search | supports | All 4954 regular files under structured reviews, including hidden and ignored entries, were searched for the exact identifier, label and source path. No match was found. This is not a literature-absence or independent-review claim. |

## Limits And Additional Notes

- Private preparation outside frozen thirty-owner/twenty-eight-review plans; no maintained application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw chromatograms were not reanalyzed and plot values were not digitized.
- One salt-marsh sampling context and duplicate flasks do not establish a general field effect or variance among independent wetlands.
- Methylamine mediation and the biological versus chemical hydrolysis fraction remain unresolved. Unshown killed-control methane results are not quantified.
- Original page scans are retained locally; no redistribution, library registration or cloud-publication success is claimed. The invalid PDF response is preserved separately as a rejected HTML response.
- Full clean-baseline QC remains active; actual application checks remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T154247Z-wetland-saltmarsh-soil-aldicarb-experiment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Wetland salt-marsh soil: measured aldicarb and inhibitor responses'
started_at: '2026-12-11T15:40:03.056559Z'
finished_at: '2026-12-11T15:42:47Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Original scanned pages support five bounded edges for an anoxic salt-marsh
  soil slurry experiment. Aldicarb increases methane accumulation and early methylamine
  amount, while BES cotreatment suppresses methane. The graph preserves unresolved
  hydrolysis attribution and carbon-source mediation.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: b0f78e33392da6a84a30cd6ae0f03ace7ec93e452a84be55f17dea755236483e
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: 3d258c419b8d78b1c70c0d3061b87543daca1c6f0b29e8aea7ec7c9a37a8652f
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
    sha256: 6d91de5078d0d9d658240f808aa2f1ae419302cedaa4ce7743e4c3bcc504b645
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.3d17e0fdbe
  path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  label: wetland salt marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input, schema or preserved overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Native causal overlay to create
scope:
  description: Whole record, exact native input rows, all five graph edges, all five
    original scanned article pages and the complete private projection.
  selection: Wetland salt-marsh soil owner, separate from the frozen thirty-owner
    application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  exclusions:
  - target: Wetland-upland transition, intertidal-zone subclass, marine salt-marsh
      habitat and freshwater aquifer soils
    reason: No automatic transfer between these separate owners. The selected source
      explicitly supports the general marsh soil material; finer tidal-zone membership
      and transition position are not established by the inspected sampling description.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole record and exact native input rows
  summary: The minted wetland salt-marsh soil has the broader soil parent, one reviewed
    GOLD source concept and an uncounted node attestation. The generic Salt marsh
    leaf remains excluded as an exact synonym. No raw organism, study or BioSample
    count is promoted into source or experimental replication.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 2507c1c9536485f66189f79facc9194f20a25355dd8472c8b9fc3fb01b3754da
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/aem.51.6.1247-1251.1986
  locator: Original scanned page 1247, sediment source and preparation
  summary: The authors collected soil cores from Spartina alterniflora stands at Flax
    Pond. They distinguish these marsh soil slurries from a separate freshwater aquifer
    soil experiment. The source supports the general salt-marsh soil target without
    transferring it to a wetland-upland transition.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 002a53981bae74e32ca75ba744e842608ee7afa6504a449d703244e9b3729dce
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.51.6.1247-1251.1986
  locator: Original scanned page 1248, Methods
  summary: Marsh slurries had salinity about 27 g/L and sulfate about 22 mM. Equal
    acetone controls, N2 flushing, 25 C incubation and gas-chromatographic methane
    and methylamine methods are specified. Room-temperature evaporation avoids artifactual
    hydrolysis during analysis; methylamine recovery exceeds 90% and is not corrected.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 871a70cb44cc1cdff04186409bf091d57d3faa32414bc8773cb103e09eef3dd1
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/aem.51.6.1247-1251.1986
  locator: Original scanned page 1249, Figure 3 and adjacent Results
  summary: Duplicate 50 mL slurries received 42 micromoles aldicarb, 8 mM BES, both,
    or acetone control. Aldicarb increases methane and causes early methylamine appearance;
    BES suppresses the methane response. Methylamine loss is not completely blocked.
    Killed controls for hydrolysis were unusable because they interfered with methylamine
    measurement.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 0abd78caac5ac1da63daf1c908aa615f22a609d0a18895db01fdb3e3583c2baa
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/aem.51.6.1247-1251.1986
  locator: Original scanned page 1250, pathway limitations
  summary: The authors could not obtain N-methyl-labeled carbamates and could not
    directly partition carbon flow to methane and carbon dioxide. The proposed methylamine-mediated
    pathway remains an interpretation. Other compounds, trials and conversion averages
    are excluded from the selected Figure 3 graph.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 2780ca717ee65a481850743c1f71035acc1610b990f6846162db2d83a9418786
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete native isolation proof
  summary: Only the target causal_graphs field changes; all 3218 other complete concepts
    and all other target fields remain identical. Candidate/strict gates and closed-schema
    projected writing pass.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 6fae38a53df81957f477e9004e67261cde6839a91cf70cef436bb86176a4de10
- evidence_id: E7
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review search
  summary: All 4954 regular files under structured reviews, including hidden and ignored
    entries, were searched for the exact identifier, label and source path. No match
    was found. This is not a literature-absence or independent-review claim.
  accessed_at: '2026-12-11T15:42:47Z'
  support: supports
  snapshot_sha256: 874655d505d0d5895fb260566fd77724418bc1138539ebdaf72410d189fc1277
findings:
- finding_id: F1
  issue_key: wetland-saltmarsh-soil-evidence-backed-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Wetland salt-marsh soil lacks a bounded evidence-backed graph
  description: Add the five-edge slurry experiment with exact doses, controls, duplicate-flask
    replication and unresolved pathway limits. Preserve the minted soil identity,
    soil parent and source observation.
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/wetland-saltmarsh-soil-drafts/salt_marsh__657e2c21.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: Terminal exit 0; log SHA256 50456eea211aaa8bb7aab0bc95c42d86c3e800b68fb6b48b8afad40c439b94fe
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: Terminal exit 0; log SHA256 85c02c9b74c73bf1f0816eebb3e5ebc6fcc334c841fb958bffaef3f48eb01238
- check_id: C3
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_wetland_saltmarsh_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: All 3218 other complete concepts and all other target fields are identical.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: Actual events/history, forced canary, regeneration and applied gates remain
    pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material and setting
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E1
  - E2
  summary: The original authors explicitly describe soil cores from salt-marsh vegetation,
    then homogenized sediment-soil slurries. This supports the current general salt-marsh
    soil identity without substituting an aquatic sediment or transition-zone owner.
- assessment_id: A2
  area: graph
  topic: Observed treatment responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E3
  - E4
  summary: Figure 3 supports aldicarb-to-methane, aldicarb-to-early-methylamine and
    BES-cotreatment-to-lower-methane effects plus two habitat-context edges. The graph
    uses qualitative plotted contrasts and does not invent significance statistics
    or digitized effect sizes.
- assessment_id: A3
  area: evidence
  topic: Mechanistic limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E4
  - E5
  summary: No methylamine-to-methane causal edge is asserted. An N-methyl carbon tracer
    was unavailable, methylamine loss continued under BES and killed controls for
    hydrolysis were confounded by measurement interference. Unique organisms, enzymes,
    biological hydrolysis and field emissions are not established.
- assessment_id: A4
  area: provenance
  topic: Replication and preservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E1
  - E4
  - E6
  summary: Figure 3 has duplicate laboratory flasks, not replicated independent marshes.
    Other trials and compounds in Figure 4/Table 1 are not pooled into this experiment.
    Native source units and all other target fields remain unchanged.
- assessment_id: A5
  area: evidence
  topic: Source acquisition and rights
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: Valency and primary PubMed/PMC identify the article. The configured catalog
    lookup and get were attempted; get failed generically and is not evidence of catalog
    absence. The apparent PDF response was HTML and was rejected. Five publisher-provided
    PMC scans were acquired and visually read in full. The source carries ASM copyright
    without an identified redistribution license; scans remain local and unregistered.
actions:
- action_id: A1
  description: Re-prove and apply the wetland salt-marsh soil graph against the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve soil identity, hierarchy and source observations.
  - Append one actual ADD_CAUSAL_GRAPH event and one append-only history.
  - Inspect all five edges in the forced canary, preserving treatment-versus-pathway
    distinctions.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates, then save a linked applied assessment.
limitations:
- Private preparation outside frozen thirty-owner/twenty-eight-review plans; no maintained
  application, actual history or completion credit.
- Same-agent assessment, not independent peer review. Raw chromatograms were not reanalyzed
  and plot values were not digitized.
- One salt-marsh sampling context and duplicate flasks do not establish a general
  field effect or variance among independent wetlands.
- Methylamine mediation and the biological versus chemical hydrolysis fraction remain
  unresolved. Unshown killed-control methane results are not quantified.
- Original page scans are retained locally; no redistribution, library registration
  or cloud-publication success is claimed. The invalid PDF response is preserved separately
  as a rejected HTML response.
- Full clean-baseline QC remains active; actual application checks remain pending.
links:
- https://doi.org/10.1128/aem.51.6.1247-1251.1986
- https://pubmed.ncbi.nlm.nih.gov/16347082/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC239053/
```
