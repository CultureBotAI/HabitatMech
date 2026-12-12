# Pasture soil O horizon: litter experiments and unresolved horizon correspondence

- Review: 20261212T073159Z-pasture-o-horizon-litter-experiment-scope
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T05:09:00Z
- Finished UTC: 2026-12-12T07:31:59.089319Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain the pasture O-horizon identity and its unresolved graph gap. New source witnesses support pasture litter-layer provenance, while a litter-replacement experiment supplies a relevant treatment response. The experimental locus is not established as this pedological horizon; no graph is selected or applied.

## Scope And Provenance

One complete current owner and exact native input rows, with bounded original-source screening. Follow-up reads selected current public GOLD witnesses, original Pena-Pena and Irmler (2016, 2018) methods and results, relevant 2016 discussion, and the original publisher Figure 1 (2016) and Figure 3 (2018).

Selection: One graphless owner in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b220a9866e | data/habitats/terrestrial/o_horizen_organic_layer.yaml | generated | pasture soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current schema validation | passed | True | habitatmech:GOLD.b220a9866e | Actual terminal exit 0; structural validity does not establish causal evidence. |
| Current strict validation | passed | True | habitatmech:GOLD.b220a9866e | Actual terminal exit 0; structural validity does not establish causal evidence. |
| Captured source verification | passed | True | habitatmech:GOLD.b220a9866e | All captured input hashes match the inspected commit and current bytes. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.b220a9866e | The separate full-QC run has no terminal result at assessment time. |

## Scientific And Domain Assessments

### Pasture and horizon specificity

identity: supported. Targets: habitatmech:GOLD.b220a9866e.

The qualified identity preserves the complete source path. Its soil-horizon parent is broader; neither the pasture ecosystem nor undifferentiated topsoil replaces this layer.

### Source counts and controlled labels

provenance: supported. Targets: habitatmech:GOLD.b220a9866e.

The frozen tables contain one ecosystem node and no exact-path study, BioSample or triad rows. The current record omits zero assertion counters, retains the source attestation and suppresses the ambiguous leaf as an exact synonym. The later public export contains ten exact-node pasture litter witnesses; the earlier frozen zero counts do not establish absence of sampling. No upstream inventory refresh is included.

### Sample correspondence and causal support

graph: unknown. Targets: habitatmech:GOLD.b220a9866e.

A within-mesh litter-replacement effect is now supported, but matching the study surface to this designated O horizon remains an inference. Current GOLD litter witnesses establish the owner context, not the experimental sites. Retain the experimental result as a lead without assigning a causal graph to this owner.

## Findings

### F1: Experimental litter evidence lacks confirmed O-horizon correspondence

minor / open / confirmed; issue key: gold-b220a9866e-bounded-microbial-causal-evidence-gap.

The current owner still lacks a selected graph. New original evidence establishes a litter-replacement contrast, but does not establish its exact horizon correspondence. This is a bounded applicability gap, not proof that causal literature for this habitat is absent.

## Recommended Actions And Acceptance Checks

### A1

Retain the gap until suitable original causal evidence is inspected.

- Establish pasture setting and O-horizon designation and boundaries for the experimental sample.
- Confirm the experimental organic horizon or inspect a study with documented O-horizon material; current GOLD litter witnesses cannot supply missing site observations for a different experiment.
- Inspect the intervention or process tracing, comparator, replication and endpoint supporting each proposed edge.
- Distinguish historical associations and assay outcomes from causal treatment effects and microbial mediation.
- Validate an evidence-backed native overlay, append actual history, regenerate and read the owner, and pass applicable quality gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizen_organic_layer.yaml; Whole record and all exact selected native input rows | context_only | The complete GOLD path specifies an O horizon within pasture soil. One ecosystem node is recorded, with zero organism, study and BioSample counts. The current definition and soil-horizon parent retain this scope; the ambiguous source leaf remains in its verbatim attestation. |
| E2 | https://www.nrcs.usda.gov/sites/default/files/2025-05/Field-Book-for-Describing-and-Sampling-Soils-Ver4.pdf; Version 4.0, chapter 2, printed page 2-2: Horizon and Layer Designations | context_only | The O designation denotes organic soil materials, excluding limnic material. The guide requires designation after recording morphology. This supports the horizon meaning, not an experimental microbial mechanism. |
| E3 | https://doi.org/10.1016/j.scitotenv.2013.12.071; ETH institutional original; Introduction final experimental-purpose paragraphs and Methods 2.1-2.6 | context_only | Mills et al. sampled the upper 4 cm of cattle-trampled pasture with a poorly defined immature O horizon. The introduction calls this the uppermost organic layer, but the methods do not establish its O-boundary separation. Five mesocosms per site supplied soil for moisture adjustment and an ascending temperature incubation. Random tube measurement order is distinct from temperature-order randomization. Retain this as a lead; exact horizon correspondence is unresolved. |
| E4 | https://greatplainssoilfertility.org/proceedings/?action=download&amp;item=8472; Adamson and Norton (2022), five-page contribution: complete extracted scientific text; especially Materials and Methods | context_only | Four high-elevation hay-meadow systems were sampled across historical management areas, with random plots within each area. O-horizon samples were separated from A-horizon samples and used in potential mineralization and biomass assays. The authors explicitly describe the design as observational. Grazed-pasture provenance was not established for these samples; no causal management effect is selected. |
| E5 | https://gold.jgi.doe.gov/download?mode=site_excel; 11 December 2026 public export; exact node 8077: ten BioSample/project witnesses and their study description | context_only | Five L-layer and five F-layer pasture-litter samples, PL1-5 and PF1-5, support the organic-layer interpretation. These current witnesses do not replace the frozen source counts and do not establish an experimental intervention or identity with the Pena-Pena study sites. The full export includes unrelated contact data and remains private. |
| E6 | https://doi.org/10.1016/j.apsoil.2016.05.007; Author-associated original article text: Methods 2.1-2.8, Results 3.1-3.6, Discussion 4.1-4.6 and Conclusions; original publisher Figure 1 visually inspected | context_only | The grasslands comprise one grazed pasture and two fallow former pastures. Four plots per farm received equal-mass maize or Brachiaria litter in matched fine-mesh bags beneath surface litter. Results 3.3 and Figure 1 support faster maize mass loss in both seasonal runs. Annualized fitted decay constants are not measured annual fluxes. The original does not designate the experimental locus as an O horizon. Its pooled grassland contrast is not a separately estimated active-pasture response. |
| E7 | https://doi.org/10.1016/j.ejsobi.2018.02.003; Author-associated original article text: Methods 2.1-2.3, Results 3.1-3.6, Table 3 and Figure 3 caption; original publisher Figure 3 visually inspected | context_only | The figure plots coarse-versus-fine bag differences in remaining litter carbon and nitrogen across land uses and regions. It does not establish a pasture-specific significant nitrogen effect against zero. Mesh treatments also differ in material and dimensions. These comparisons do not isolate a pasture O-horizon microbial pathway. |

## Limits And Additional Notes

- This is a private, unsaved assessment of commit 69588b4. Full QC remains active; required repository verification is pending and completion stays partial.
- Identifier, exact label and slug searches in curation/causal_graphs and reviews/structured included hidden and ignored files and found no matching overlay or saved owner review. These are scoped absence checks, not exhaustive literature searches.
- All selected native rows and the whole current record were read. The parent label was checked in the frozen ontology slice, not through a new network ontology audit. No separate soil-horizon corpus record was found by an ignored-inclusive exact-identifier search.
- The NRCS reading was limited to the cited horizon-designation passage and current publication identity. The field book does not supply GOLD-specific field observations.
- Mills reading was limited to the stated passages; no full-paper or visual figure audit is claimed here. Its repository cover states CC BY 3.0 while the embedded publisher article carries an all-rights-reserved notice. No original was acquired or uploaded for this assessment.
- The Adamson and Norton contribution was read as extracted scientific text. Its embedded tables were not visually inspected, no numerical table result is used, and no DOI was verified. No original was downloaded or uploaded.
- Earlier bounded leads remain in private screening notes, but are not represented as fully reassessed sources here. Cached CBORG discovery is retained; no new paid provider call was made.
- User-directed local-only sources remain local. No native curation event, status change, graph addition or goal-completion credit is claimed.
- The 2016 article supports a substrate-level contrast, not an isolated C:N or lignin mechanism, taxon effect, respiration flux or causal seasonal-moisture effect. Supplements S1-S3 were not read. Numerical Table 3 rates are not used because its layout was not visually checked.
- The 2018 figure was visually inspected after the earlier assessment. Pooled effects and interactions are not upgraded to an isolated pasture-specific microbial response. No authoritative withdrawal notice was established by the inspected Crossref record; a third-party search label is not treated as such a notice.
- Only the two original publisher JPEG figures were downloaded for this follow-up. Their JPEG structure, native decoding, dimensions and hashes were checked. The 2016 figure is 678 by 810 pixels; the 2018 figure is 711 by 267 pixels. No complete PDF was acquired and no shared availability is claimed. Registration results are tracked separately.
- The 2016 catalog list returned an empty object with exit 0. Its get session 68859 no longer exists, but its terminal output was lost during context compaction, so no exit code or lookup-miss classification is claimed. The later literature status check succeeded and reported a failed prior Drive get attempt; it does not identify the reason.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T073159Z-pasture-o-horizon-litter-experiment-scope
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pasture soil O horizon: litter experiments and unresolved horizon correspondence'
started_at: '2026-12-12T05:09:00Z'
finished_at: '2026-12-12T07:31:59.089319Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole owner, exact native
    context and specified original-source passages; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Retain the pasture O-horizon identity and its unresolved graph gap. New source
  witnesses support pasture litter-layer provenance, while a litter-replacement experiment
  supplies a relevant treatment response. The experimental locus is not established
  as this pedological horizon; no graph is selected or applied.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
    sha256: b8593ba2fc3e324b7bd59e7dcd1f36a2ac3f4072d5fbbb716ad4745cdea6e3f1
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
- target_id: habitatmech:GOLD.b220a9866e
  path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  label: pasture soil O horizon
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
    path: data/raw/gold_studies.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Proposed owner-specific causal overlay
scope:
  description: One complete current owner and exact native input rows, with bounded
    original-source screening. Follow-up reads selected current public GOLD witnesses,
    original Pena-Pena and Irmler (2016, 2018) methods and results, relevant 2016
    discussion, and the original publisher Figure 1 (2016) and Figure 3 (2018).
  selection: One graphless owner in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b220a9866e
  exclusions:
  - target: Other organic horizons, hay-meadow soils and pasture topsoil owners
    reason: Neighboring habitat evidence does not establish the exact sampled horizon
      and land-use correspondence required here.
checks:
- check_id: C1
  name: Current schema validation
  command: just validate data/habitats/terrestrial/o_horizen_organic_layer.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: Actual terminal exit 0; structural validity does not establish causal evidence.
- check_id: C2
  name: Current strict validation
  command: just validate-strict data/habitats/terrestrial/o_horizen_organic_layer.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: Actual terminal exit 0; structural validity does not establish causal evidence.
- check_id: C3
  name: Captured source verification
  command: Native inspect and assert_current_source against the exact committed snapshot
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: All captured input hashes match the inspected commit and current bytes.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.b220a9866e
  summary: The separate full-QC run has no terminal result at assessment time.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  locator: Whole record and all exact selected native input rows
  summary: The complete GOLD path specifies an O horizon within pasture soil. One
    ecosystem node is recorded, with zero organism, study and BioSample counts. The
    current definition and soil-horizon parent retain this scope; the ambiguous source
    leaf remains in its verbatim attestation.
  accessed_at: '2026-12-12T05:14:20Z'
  support: context_only
  snapshot_sha256: 5ea08a389016fda8a9bf5acafdc0d9c6d87f3752542bc0ced5ea75baece611d8
- evidence_id: E2
  kind: primary_source
  reference: https://www.nrcs.usda.gov/sites/default/files/2025-05/Field-Book-for-Describing-and-Sampling-Soils-Ver4.pdf
  locator: 'Version 4.0, chapter 2, printed page 2-2: Horizon and Layer Designations'
  summary: The O designation denotes organic soil materials, excluding limnic material.
    The guide requires designation after recording morphology. This supports the horizon
    meaning, not an experimental microbial mechanism.
  accessed_at: '2026-12-12T05:14:20Z'
  support: context_only
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2013.12.071
  locator: ETH institutional original; Introduction final experimental-purpose paragraphs
    and Methods 2.1-2.6
  summary: Mills et al. sampled the upper 4 cm of cattle-trampled pasture with a poorly
    defined immature O horizon. The introduction calls this the uppermost organic
    layer, but the methods do not establish its O-boundary separation. Five mesocosms
    per site supplied soil for moisture adjustment and an ascending temperature incubation.
    Random tube measurement order is distinct from temperature-order randomization.
    Retain this as a lead; exact horizon correspondence is unresolved.
  accessed_at: '2026-12-12T05:14:20Z'
  support: context_only
- evidence_id: E4
  kind: primary_source
  reference: https://greatplainssoilfertility.org/proceedings/?action=download&item=8472
  locator: 'Adamson and Norton (2022), five-page contribution: complete extracted
    scientific text; especially Materials and Methods'
  summary: Four high-elevation hay-meadow systems were sampled across historical management
    areas, with random plots within each area. O-horizon samples were separated from
    A-horizon samples and used in potential mineralization and biomass assays. The
    authors explicitly describe the design as observational. Grazed-pasture provenance
    was not established for these samples; no causal management effect is selected.
  accessed_at: '2026-12-12T05:14:20Z'
  support: context_only
- evidence_id: E5
  kind: primary_source
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: '11 December 2026 public export; exact node 8077: ten BioSample/project
    witnesses and their study description'
  summary: Five L-layer and five F-layer pasture-litter samples, PL1-5 and PF1-5,
    support the organic-layer interpretation. These current witnesses do not replace
    the frozen source counts and do not establish an experimental intervention or
    identity with the Pena-Pena study sites. The full export includes unrelated contact
    data and remains private.
  accessed_at: '2026-12-12T07:31:59.089319Z'
  support: context_only
  snapshot_sha256: 798323864efe5dc512d7fd22a3d82f5c59fac92c2389ce93a3771244c08e2d71
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.apsoil.2016.05.007
  locator: 'Author-associated original article text: Methods 2.1-2.8, Results 3.1-3.6,
    Discussion 4.1-4.6 and Conclusions; original publisher Figure 1 visually inspected'
  summary: The grasslands comprise one grazed pasture and two fallow former pastures.
    Four plots per farm received equal-mass maize or Brachiaria litter in matched
    fine-mesh bags beneath surface litter. Results 3.3 and Figure 1 support faster
    maize mass loss in both seasonal runs. Annualized fitted decay constants are not
    measured annual fluxes. The original does not designate the experimental locus
    as an O horizon. Its pooled grassland contrast is not a separately estimated active-pasture
    response.
  accessed_at: '2026-12-12T07:31:59.089319Z'
  support: context_only
  snapshot_sha256: 82a449d404f703b433c7bbc263ff1b7671f1fbcfb5230a3087615936c629c4c7
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.ejsobi.2018.02.003
  locator: 'Author-associated original article text: Methods 2.1-2.3, Results 3.1-3.6,
    Table 3 and Figure 3 caption; original publisher Figure 3 visually inspected'
  summary: The figure plots coarse-versus-fine bag differences in remaining litter
    carbon and nitrogen across land uses and regions. It does not establish a pasture-specific
    significant nitrogen effect against zero. Mesh treatments also differ in material
    and dimensions. These comparisons do not isolate a pasture O-horizon microbial
    pathway.
  accessed_at: '2026-12-12T07:31:59.089319Z'
  support: context_only
  snapshot_sha256: 2b94f8d7e8913d119de7cec56e56e84d864112e6a494afaf0051d9e621597867
assessments:
- assessment_id: A1
  area: identity
  topic: Pasture and horizon specificity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E2
  summary: The qualified identity preserves the complete source path. Its soil-horizon
    parent is broader; neither the pasture ecosystem nor undifferentiated topsoil
    replaces this layer.
- assessment_id: A2
  area: provenance
  topic: Source counts and controlled labels
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E5
  summary: The frozen tables contain one ecosystem node and no exact-path study, BioSample
    or triad rows. The current record omits zero assertion counters, retains the source
    attestation and suppresses the ambiguous leaf as an exact synonym. The later public
    export contains ten exact-node pasture litter witnesses; the earlier frozen zero
    counts do not establish absence of sampling. No upstream inventory refresh is
    included.
- assessment_id: A3
  area: graph
  topic: Sample correspondence and causal support
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E7
  summary: A within-mesh litter-replacement effect is now supported, but matching
    the study surface to this designated O horizon remains an inference. Current GOLD
    litter witnesses establish the owner context, not the experimental sites. Retain
    the experimental result as a lead without assigning a causal graph to this owner.
findings:
- finding_id: F1
  issue_key: gold-b220a9866e-bounded-microbial-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Experimental litter evidence lacks confirmed O-horizon correspondence
  description: The current owner still lacks a selected graph. New original evidence
    establishes a litter-replacement contrast, but does not establish its exact horizon
    correspondence. This is a bounded applicability gap, not proof that causal literature
    for this habitat is absent.
  target_ids:
  - habitatmech:GOLD.b220a9866e
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Future owner-specific causal overlay; absent at assessment
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not an invalid identity or schema
    violation.
actions:
- action_id: A1
  description: Retain the gap until suitable original causal evidence is inspected.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.b220a9866e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Future owner-specific causal overlay; absent at assessment
  acceptance_checks:
  - Establish pasture setting and O-horizon designation and boundaries for the experimental
    sample.
  - Confirm the experimental organic horizon or inspect a study with documented O-horizon
    material; current GOLD litter witnesses cannot supply missing site observations
    for a different experiment.
  - Inspect the intervention or process tracing, comparator, replication and endpoint
    supporting each proposed edge.
  - Distinguish historical associations and assay outcomes from causal treatment effects
    and microbial mediation.
  - Validate an evidence-backed native overlay, append actual history, regenerate
    and read the owner, and pass applicable quality gates.
limitations:
- This is a private, unsaved assessment of commit 69588b4. Full QC remains active;
  required repository verification is pending and completion stays partial.
- Identifier, exact label and slug searches in curation/causal_graphs and reviews/structured
  included hidden and ignored files and found no matching overlay or saved owner review.
  These are scoped absence checks, not exhaustive literature searches.
- All selected native rows and the whole current record were read. The parent label
  was checked in the frozen ontology slice, not through a new network ontology audit.
  No separate soil-horizon corpus record was found by an ignored-inclusive exact-identifier
  search.
- The NRCS reading was limited to the cited horizon-designation passage and current
  publication identity. The field book does not supply GOLD-specific field observations.
- Mills reading was limited to the stated passages; no full-paper or visual figure
  audit is claimed here. Its repository cover states CC BY 3.0 while the embedded
  publisher article carries an all-rights-reserved notice. No original was acquired
  or uploaded for this assessment.
- The Adamson and Norton contribution was read as extracted scientific text. Its embedded
  tables were not visually inspected, no numerical table result is used, and no DOI
  was verified. No original was downloaded or uploaded.
- Earlier bounded leads remain in private screening notes, but are not represented
  as fully reassessed sources here. Cached CBORG discovery is retained; no new paid
  provider call was made.
- User-directed local-only sources remain local. No native curation event, status
  change, graph addition or goal-completion credit is claimed.
- The 2016 article supports a substrate-level contrast, not an isolated C:N or lignin
  mechanism, taxon effect, respiration flux or causal seasonal-moisture effect. Supplements
  S1-S3 were not read. Numerical Table 3 rates are not used because its layout was
  not visually checked.
- The 2018 figure was visually inspected after the earlier assessment. Pooled effects
  and interactions are not upgraded to an isolated pasture-specific microbial response.
  No authoritative withdrawal notice was established by the inspected Crossref record;
  a third-party search label is not treated as such a notice.
- Only the two original publisher JPEG figures were downloaded for this follow-up.
  Their JPEG structure, native decoding, dimensions and hashes were checked. The 2016
  figure is 678 by 810 pixels; the 2018 figure is 711 by 267 pixels. No complete PDF
  was acquired and no shared availability is claimed. Registration results are tracked
  separately.
- The 2016 catalog list returned an empty object with exit 0. Its get session 68859
  no longer exists, but its terminal output was lost during context compaction, so
  no exit code or lookup-miss classification is claimed. The later literature status
  check succeeded and reported a failed prior Drive get attempt; it does not identify
  the reason.
links:
- https://www.nrcs.usda.gov/sites/default/files/2025-05/Field-Book-for-Describing-and-Sampling-Soils-Ver4.pdf
- https://doi.org/10.1016/j.scitotenv.2013.12.071
- https://greatplainssoilfertility.org/proceedings/?action=download&item=8472
- https://www.research-collection.ethz.ch/server/api/core/bitstreams/3bac9279-0707-452f-8c16-2a722e5f06d1/content
- https://gold.jgi.doe.gov/download?mode=site_excel
- https://doi.org/10.1016/j.apsoil.2016.05.007
- https://doi.org/10.1016/j.ejsobi.2018.02.003
- https://www.academia.edu/120276923/Moisture_seasonality_soil_fauna_litter_quality_and_land_use_as_drivers_of_decomposition_in_Cerrado_soils_in_SE_Mato_Grosso_Brazil
- https://www.academia.edu/120276934/Nitrogen_and_carbon_losses_from_decomposing_litter_in_natural_and_agroecosystems_of_two_different_climate_regions_of_Brazil
- https://ars.els-cdn.com/content/image/1-s2.0-S0929139316301585-gr1.jpg
- https://ars.els-cdn.com/content/image/1-s2.0-S1164556317303199-gr3.jpg
```
