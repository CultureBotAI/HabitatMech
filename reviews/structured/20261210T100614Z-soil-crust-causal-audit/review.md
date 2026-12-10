# Soil crust: causal scope and definition citation audit

- Review: 20261210T100614Z-soil-crust-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T10:02:00Z
- Finished UTC: 2026-12-10T10:06:14Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two confirmed major findings: an over-composite molecular/ecological causal chain and two unrelated definition PMIDs. Three experimental studies support narrower, source-specific claims. No correction has yet been applied.

## Scope And Provenance

Entire generated record, maintained overlay, exact identity/definition rows and source hierarchy read. The scientific assessment covers causal support, habitat attachment and reference identity.

Selection: Exact GOLD.b1b5044bde selected in the soil-priority goal to assess an existing graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 40be1d10fd4f4cac4d2ccd00a83f0562f86a7eb1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1b5044bde | data/habitats/terrestrial/soil_crust.yaml | generated | soil crust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current overlay validation | passed | True | habitatmech:GOLD.b1b5044bde | Observed exit 0; structural validation does not establish scientific support. |
| Target closed-schema validation | passed | True | habitatmech:GOLD.b1b5044bde | Observed exit 0; structural validation does not establish scientific support. |
| Full offline QC | unavailable | True | habitatmech:GOLD.b1b5044bde | The already-running corpus check has no terminal result; this partial audit does not assert success. |

## Scientific And Domain Assessments

### Broad soil crust versus biological example

identity: supported. Targets: habitatmech:GOLD.b1b5044bde.

The exact GOLD source and maintained soil genus support the broader crust identity; biocrust experiments need explicit example scope and cannot describe every physical crust.

### Measured responses versus the combined mechanism

graph: concern. Targets: habitatmech:GOLD.b1b5044bde.

There is useful experimental evidence for RNA, growth, migration and inoculation responses, but it is over-combined into an established gene-to-EPS-to-community-to-stability mechanism. The distinct strains, compartments, treatments and measured outcomes must remain explicit.

### Definition reference identifiers

provenance: concern. Targets: habitatmech:GOLD.b1b5044bde.

Two PMIDs in both maintained curation rows identify unrelated papers. The Weber DOI is valid but belongs to PMID:35584903. Crossref returned HTTP 404 for the other legacy DOI; no global nonexistence claim is made.

## Findings

### F1: Composite gene-to-ecosystem edge exceeds measured interventions

major / open / confirmed; issue key: soil-crust-causal-scope.

The terminal catalyzes edge turns a hypothesized uc/ah transfer mechanism and model-based EPS mediation into an established joint pathway for nitrogen transfer, community assembly and soil stabilization. Heredia-Velasquez explicitly requires direct enzyme confirmation, while Guo experimentally varies inocula and uses observational model relationships for mediation. Preserve valid experimental findings with precise condition and organism scope; separate or retire unsupported links. Treat the broad crust habitat as the owner of a biological-crust example, not as evidence that all crusts share this mechanism.

### F2: Two definition PMIDs identify unrelated insect and dental articles

major / open / confirmed; issue key: soil-crust-definition-pmid-mismatch.

Both authoritative curation rows cite PMID:35411705 and PMID:31144322 as soil-crust support. Exact lookups identify unrelated publications. Retain the valid Weber DOI with PMID:35584903, and resolve or replace the other unverified DOI. Correct the maintained rows and regenerate; retain committed history unchanged.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained overlay into source-specific measured claims, correct definition references, regenerate and re-review.

- Each edge has direct source support with exact treatment, organism and habitat-example scope.
- Definition reference identifiers resolve to the cited works.
- Generated records/pages reproduce; required native validation and QC pass.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil_crust.yaml; Complete five-node/four-edge graph and entire generated record | supports | The graph merges stress-associated expression, cultured-partner urea physiology, EPS-mediated community assembly and erosion resistance into one gene-to-ecosystem causal chain. Its habitat owner also includes physical crusts. |
| E2 | https://doi.org/10.1093/ismejo/wrae246; Methods; Results, transcriptomic/physiological interrogation; Discussion, partner specificity; Figures 2-7 captions | supports | Heredia-Velasquez et al. measured targeted RNA, extracellular urea, growth and native-bundle migration. Co-culture transcription was compared with monocultures under different C/N provision. The authors explicitly state that direct characterization of the actual Microcoleus enzymes is needed to confirm the proposed uc/ah affinity mechanism. Urea origin in co-culture is inferred rather than unambiguously assigned. These are informative experiments, but do not demonstrate the overlay's entire combined EPS/uc-ah ecological mechanism. |
| E3 | https://doi.org/10.1038/ismej.2013.83; Materials and methods; Results, wet-up/dry-down and gene-expression analysis | supports | Rajeev et al. performed an experimental hydration/drying time course on Moab biocrusts. RNA microarrays used PCC 9802 and FGP-2 reference probes; separate samples measured CO2 flux, oxygen and pH. The source supports condition-specific transcription and physiological responses, not direct enzyme-mediated soil stabilization or a Massilia co-culture mechanism. |
| E4 | https://doi.org/10.3390/microorganisms14030542; Sections 2.1-2.5, 3.1-3.5 and 4; measured endpoints and model interpretation | supports | Guo et al. used six cyanobacterial/leachate treatments with five replicate soil microcosms over 30 days. Measured endpoints include coverage, organic matter, chlorophyll, qPCR gene abundance and 16S community composition. EPS mediation and cooperative interactions are interpreted from inoculation contrasts, co-occurrence, neutral models and SEM, rather than isolated EPS or uc/ah perturbations. The text also distinguishes a 4.21-fold nifH difference from the S control from fivefold cyanobacterial comparisons; these must not become one universal effect. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/35411705/; Exact Valency PubMed title/DOI/abstract lookup | refutes | This PMID identifies a Bombyx mori low-density-lipoprotein-receptor study, DOI:10.1111/1744-7917.13018, not the biocrust-definition review. |
| E6 | https://pubmed.ncbi.nlm.nih.gov/31144322/; Exact Valency PubMed title/DOI/abstract lookup | refutes | This PMID identifies a dental-care article, DOI:10.1111/adj.12670, not soil-crust evidence. |
| E7 | https://doi.org/10.1111/brv.12862; Publication metadata; definition elements; section III.1 Physical crusts | supports | Weber et al. 2022 is the valid cited review, with PMID:35584903 and PMC9545944. It distinguishes physical crusts formed by abiotic forces or salt precipitation from biocrusts that aggregate particles through organisms and their products. It supports retaining a broader soil-crust owner and explicitly scoping microbial examples. |
| E8 | curation/term_requests.tsv; Exact GOLD.b1b5044bde row; matching decisions.tsv row; GOLD source path and PATHS.tsv | supports | Both authoritative rows contain the two unrelated PMIDs. The exact source path is Environmental &gt; Terrestrial &gt; Soil &gt; Soil crust; two GOLD nodes share it, with 26 ORGANISM assertions. Biological and Physical source leaves are distinct. ENVO:01000910 is a related soil-biocrust xref, not the broad record identity. |
| E9 | https://pubmed.ncbi.nlm.nih.gov/42460988/; Primary publication metadata and review abstract via Valency | context_only | Garcia-Pichel 2026, DOI:10.1093/femsre/fuag033, is explicitly an integrative natural-history review. Its pioneer-organism description provides context, not an intervention proving selection by the composite environmental factor. |

## Limits And Additional Notes

- Partial scientific audit, not completed enrichment or corpus-wide support.
- No exhaustive current UniProt/UniParc coverage audit or exact protein reassignment was performed.
- The natural-history review was assessed through its primary abstract; three experimental papers were read in full-text sections relevant to the claims.
- The unresolved legacy DOI is not claimed globally nonexistent.
- All four selected full-text HTML originals were validated and registered locally through the literature CLI. Each publication attempt returned exit 2, so Drive publication remains pending; none is reported shared.
- Self-review; full QC remains running.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T100614Z-soil-crust-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil crust: causal scope and definition citation audit'
started_at: '2026-12-10T10:02:00Z'
finished_at: '2026-12-10T10:06:14Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source-by-source pass by the agent curating this goal;
    no independent human or second-agent approval.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Two confirmed major findings: an over-composite molecular/ecological causal
  chain and two unrelated definition PMIDs. Three experimental studies support narrower,
  source-specific claims. No correction has yet been applied.'
source:
  git_revision: 40be1d10fd4f4cac4d2ccd00a83f0562f86a7eb1
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/causal_graphs/soil_crust.yaml
    sha256: 2db7ab322a4fa007145ee294b2abe45a89e2a3078596180c3e225b89a57d8236
    role: context
  - path: curation/decisions.tsv
    sha256: 4033f14336f3e2be053e0a553bc89331db0a525a9cd2ece6679dbbe2cd00206a
    role: context
  - path: curation/term_requests.tsv
    sha256: 06899933f50e4e11961f2932e3f176b11511c40a3dc984879a7ed48838fc6ebc
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 779e0cf7e829e3ec74b5a898b6ed70d54d930b7da726c1611225902c00915388
    role: context
  - path: data/habitats/terrestrial/soil_crust.yaml
    sha256: 4de0a5b2b9f14a267099c29135614e76a04c596a0ec20a1fbe542f64cf3554a7
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/workflow/mech-goal-sequence-20261019/cycle-000006/stage-06/revision-0001/implementation_plan.md
    sha256: a59c2ddb2104a2e4c9253046d1184cc3c1613614bcda1a4421bf7f6303aca4ec
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b1b5044bde
  path: data/habitats/terrestrial/soil_crust.yaml
  label: soil crust
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: causal mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and source evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition evidence
scope:
  description: Entire generated record, maintained overlay, exact identity/definition
    rows and source hierarchy read. The scientific assessment covers causal support,
    habitat attachment and reference identity.
  selection: Exact GOLD.b1b5044bde selected in the soil-priority goal to assess an
    existing graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1b5044bde
  exclusions:
  - target: Other 3208 records and exhaustive protein coverage
    reason: Outside this per-record observation.
checks:
- check_id: C1
  name: Current overlay validation
  command: just validate-causal curation/causal_graphs/soil_crust.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: Observed exit 0; structural validation does not establish scientific support.
- check_id: C2
  name: Target closed-schema validation
  command: just validate-strict data/habitats/terrestrial/soil_crust.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: Observed exit 0; structural validation does not establish scientific support.
- check_id: C3
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  summary: The already-running corpus check has no terminal result; this partial audit
    does not assert success.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil_crust.yaml
  locator: Complete five-node/four-edge graph and entire generated record
  accessed_at: '2026-12-10T10:06:14Z'
  support: supports
  summary: The graph merges stress-associated expression, cultured-partner urea physiology,
    EPS-mediated community assembly and erosion resistance into one gene-to-ecosystem
    causal chain. Its habitat owner also includes physical crusts.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/ismejo/wrae246
  locator: Methods; Results, transcriptomic/physiological interrogation; Discussion,
    partner specificity; Figures 2-7 captions
  accessed_at: '2026-12-10T10:06:14Z'
  support: supports
  summary: Heredia-Velasquez et al. measured targeted RNA, extracellular urea, growth
    and native-bundle migration. Co-culture transcription was compared with monocultures
    under different C/N provision. The authors explicitly state that direct characterization
    of the actual Microcoleus enzymes is needed to confirm the proposed uc/ah affinity
    mechanism. Urea origin in co-culture is inferred rather than unambiguously assigned.
    These are informative experiments, but do not demonstrate the overlay's entire
    combined EPS/uc-ah ecological mechanism.
  snapshot_sha256: 4050e1aae226d1927701b3fe97f4f7d0a45dc7118b5dd1562dd386f76803a0e8
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2013.83
  locator: Materials and methods; Results, wet-up/dry-down and gene-expression analysis
  accessed_at: '2026-12-10T10:06:14Z'
  support: supports
  summary: Rajeev et al. performed an experimental hydration/drying time course on
    Moab biocrusts. RNA microarrays used PCC 9802 and FGP-2 reference probes; separate
    samples measured CO2 flux, oxygen and pH. The source supports condition-specific
    transcription and physiological responses, not direct enzyme-mediated soil stabilization
    or a Massilia co-culture mechanism.
  snapshot_sha256: f67584a8402c547992e592d94ca38a7921d9ca7b236400eb119c0d8973ddf536
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms14030542
  locator: Sections 2.1-2.5, 3.1-3.5 and 4; measured endpoints and model interpretation
  accessed_at: '2026-12-10T10:06:14Z'
  support: supports
  summary: Guo et al. used six cyanobacterial/leachate treatments with five replicate
    soil microcosms over 30 days. Measured endpoints include coverage, organic matter,
    chlorophyll, qPCR gene abundance and 16S community composition. EPS mediation
    and cooperative interactions are interpreted from inoculation contrasts, co-occurrence,
    neutral models and SEM, rather than isolated EPS or uc/ah perturbations. The text
    also distinguishes a 4.21-fold nifH difference from the S control from fivefold
    cyanobacterial comparisons; these must not become one universal effect.
  snapshot_sha256: bd460203b825e5ae6f926868a7c19315dc0ce47abd284fc39dc9bfb56efe388e
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/35411705/
  locator: Exact Valency PubMed title/DOI/abstract lookup
  accessed_at: '2026-12-10T10:06:14Z'
  support: refutes
  summary: This PMID identifies a Bombyx mori low-density-lipoprotein-receptor study,
    DOI:10.1111/1744-7917.13018, not the biocrust-definition review.
- evidence_id: E6
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/31144322/
  locator: Exact Valency PubMed title/DOI/abstract lookup
  accessed_at: '2026-12-10T10:06:14Z'
  support: refutes
  summary: This PMID identifies a dental-care article, DOI:10.1111/adj.12670, not
    soil-crust evidence.
- evidence_id: E7
  kind: authority
  reference: https://doi.org/10.1111/brv.12862
  locator: Publication metadata; definition elements; section III.1 Physical crusts
  accessed_at: '2026-12-10T10:06:14Z'
  support: supports
  summary: Weber et al. 2022 is the valid cited review, with PMID:35584903 and PMC9545944.
    It distinguishes physical crusts formed by abiotic forces or salt precipitation
    from biocrusts that aggregate particles through organisms and their products.
    It supports retaining a broader soil-crust owner and explicitly scoping microbial
    examples.
  snapshot_sha256: 0a7397db9f3dc03d559db51ab50ba428e6d81b076b46d72f3aaf52bba9cafd37
- evidence_id: E8
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact GOLD.b1b5044bde row; matching decisions.tsv row; GOLD source path
    and PATHS.tsv
  accessed_at: '2026-12-10T10:06:14Z'
  support: supports
  summary: Both authoritative rows contain the two unrelated PMIDs. The exact source
    path is Environmental > Terrestrial > Soil > Soil crust; two GOLD nodes share
    it, with 26 ORGANISM assertions. Biological and Physical source leaves are distinct.
    ENVO:01000910 is a related soil-biocrust xref, not the broad record identity.
- evidence_id: E9
  kind: authority
  reference: https://pubmed.ncbi.nlm.nih.gov/42460988/
  locator: Primary publication metadata and review abstract via Valency
  accessed_at: '2026-12-10T10:06:14Z'
  support: context_only
  summary: Garcia-Pichel 2026, DOI:10.1093/femsre/fuag033, is explicitly an integrative
    natural-history review. Its pioneer-organism description provides context, not
    an intervention proving selection by the composite environmental factor.
assessments:
- assessment_id: A1
  area: identity
  topic: Broad soil crust versus biological example
  outcome: supported
  summary: The exact GOLD source and maintained soil genus support the broader crust
    identity; biocrust experiments need explicit example scope and cannot describe
    every physical crust.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E7
  - E8
- assessment_id: A2
  area: graph
  topic: Measured responses versus the combined mechanism
  outcome: concern
  summary: There is useful experimental evidence for RNA, growth, migration and inoculation
    responses, but it is over-combined into an established gene-to-EPS-to-community-to-stability
    mechanism. The distinct strains, compartments, treatments and measured outcomes
    must remain explicit.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E9
- assessment_id: A3
  area: provenance
  topic: Definition reference identifiers
  outcome: concern
  summary: Two PMIDs in both maintained curation rows identify unrelated papers. The
    Weber DOI is valid but belongs to PMID:35584903. Crossref returned HTTP 404 for
    the other legacy DOI; no global nonexistence claim is made.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: soil-crust-causal-scope
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Composite gene-to-ecosystem edge exceeds measured interventions
  description: The terminal catalyzes edge turns a hypothesized uc/ah transfer mechanism
    and model-based EPS mediation into an established joint pathway for nitrogen transfer,
    community assembly and soil stabilization. Heredia-Velasquez explicitly requires
    direct enzyme confirmation, while Guo experimentally varies inocula and uses observational
    model relationships for mediation. Preserve valid experimental findings with precise
    condition and organism scope; separate or retire unsupported links. Treat the
    broad crust habitat as the owner of a biological-crust example, not as evidence
    that all crusts share this mechanism.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].nodes
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2380
- finding_id: F2
  issue_key: soil-crust-definition-pmid-mismatch
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Two definition PMIDs identify unrelated insect and dental articles
  description: Both authoritative curation rows cite PMID:35411705 and PMID:31144322
    as soil-crust support. Exact lookups identify unrelated publications. Retain the
    valid Weber DOI with PMID:35584903, and resolve or replace the other unverified
    DOI. Correct the maintained rows and regenerate; retain committed history unchanged.
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and source evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition evidence
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2380
actions:
- action_id: R1
  description: Revise the maintained overlay into source-specific measured claims,
    correct definition references, regenerate and re-review.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.b1b5044bde
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_crust.yaml
    role: causal mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and source evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition evidence
  acceptance_checks:
  - Each edge has direct source support with exact treatment, organism and habitat-example
    scope.
  - Definition reference identifiers resolve to the cited works.
  - Generated records/pages reproduce; required native validation and QC pass.
  generator: src/habitatmech/seed.py via write_validated_habitat
limitations:
- Partial scientific audit, not completed enrichment or corpus-wide support.
- No exhaustive current UniProt/UniParc coverage audit or exact protein reassignment
  was performed.
- The natural-history review was assessed through its primary abstract; three experimental
  papers were read in full-text sections relevant to the claims.
- The unresolved legacy DOI is not claimed globally nonexistent.
- All four selected full-text HTML originals were validated and registered locally
  through the literature CLI. Each publication attempt returned exit 2, so Drive publication
  remains pending; none is reported shared.
- Self-review; full QC remains running.
```
