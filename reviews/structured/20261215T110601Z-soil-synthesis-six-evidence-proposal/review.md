# Evidence for six soil pore, dispersal and organic matter relationships

- Review: 20261215T110601Z-soil-synthesis-six-evidence-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:03:29Z
- Finished UTC: 2026-12-15T11:06:01Z
- Reviewer: Codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The full reviews substantiate six conditional relationships in the soil synthesis graph. The proposal supplies the evidence design and support for each edge, four section-based paraphrases and two abstract excerpts that state the relationship.

## Scope And Provenance

Six older evidence items on the eight-edge pore and organic matter synthesis graph.

Selection: Edges 0, 1, 2, 5, 6 and 7, selected because their sources and support had yet to be classified.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 05ba4506ecc7375e0c19a0248781ea4fab390a66.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Proposal overlay validation | passed | True | ENVO:00001998 | The complete overlay passed causal graph validation. |
| Projected record validation | passed | True | ENVO:00001998 | The full projected soil record passed strict validation. |
| Native projection | passed | True | ENVO:00001998 | Both complete concept sets had 3,218 members. Only the soil concept changed, at the six assessed evidence locations. |

## Scientific And Domain Assessments

### Soil pore architecture

evidence: supported. Targets: ENVO:00001998.

Tecon and Or (2017), in the section on the complexity of physical pore spaces and surfaces, describe channels, narrow pore throats and closed pores within soil. The geometry of this network helps explain why nearby microbial colonies can remain physically separated. The synthesis supports the existing “has structure” relationship.

### Pore geometry and water configuration

evidence: supported. Targets: ENVO:00001998.

Tecon and Or (2017), in the section on the soil aqueous phase (paragraphs 1 and 4, Figure 2), describe how pore shape, surface properties and soil water potential jointly determine where water remains as soil drains. Capillary water persists in crevices and at grain contacts. The synthesis supports the existing “organizes” relationship.

### Pore-water connectivity and dispersal

evidence: supported. Targets: ENVO:00001998.

Tecon and Or (2017), in the sections on motility and dispersion (Figure 5) and on aqueous-phase dynamics, describe how wetting can reopen routes for bacteria. Drainage fragments these routes, and thinner water films slow flagellated cells. Fungal hyphae can bridge air gaps. The synthesis supports the existing “modulates” relationship.

### Physical protection and substrate access

evidence: supported. Targets: ENVO:00001998.

Schimel and Schaeffer (2012), in the discussion of catabolism and access (paragraphs 1–3 and 6, Figure 1), distinguish organic matter enclosed in aggregates from material sorbed to mineral surfaces. Aggregate disruption can expose enclosed detritus. Sorption can slow the movement of substrates to microbial cells. The synthesis supports the existing “can reduce” relationship.

### Extracellular enzymes and accessible polymers

evidence: supported. Targets: ENVO:00001998.

Schimel and Schaeffer (2012), in the section on extracellular enzymes, describe how detritus decomposers use enzymes to break down polymers. Their discussion of catabolism and access (paragraph 6) distinguishes aggregate disruption from enzymatic processing that may follow exposure of the detritus. The synthesis supports the existing “can contribute to” relationship.

### Physical access and carbon processing

evidence: supported. Targets: ENVO:00001998.

Schimel and Schaeffer (2012), in the discussion of catabolism and access (paragraphs 1–3 and 6) and in the conclusion, identify access to protected organic matter as a potential constraint on its processing in mineral soils. After uptake, microbial allocation also influences the fate of the carbon. The synthesis supports the existing “modulates” relationship.

## Findings

### F1: Six soil synthesis evidence items need explicit source design, support and claim-specific locators

minor / open / confirmed; issue key: soil-pore-synthesis-six-source-qualifications.

All six predicates are supported at their current scope. Four quotations provide too little context for their respective relationships, and two others can be replaced with more informative contiguous abstract passages. Each cited article synthesizes earlier work.

## Recommended Actions And Acceptance Checks

### R1

Apply the six edge-specific evidence assessments and regenerate the soil record.

- Record REVIEW and SUPPORT on each of the six supported relationships and retain the reviewed section locators and two abstract excerpts.
- Preserve both earlier Tecon evidence cells, the two primary research graphs, the evidence ledger, all stable graph identifiers and earlier events.
- Compare the complete forced canary with the native projection plus the actual event, then run strict evidence, overlay, record and history validation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil.yaml; First graph, eight directed edges. Six evidence items lack source-design and support annotations. | supports | The current graph explicitly qualifies pore-mediated dispersal, access to soil carbon and the contribution of extracellular enzymes. The six older snippets all match text in their respective abstracts. |
| E2 | https://doi.org/10.1093/femsre/fux039; The complexity of physical pore spaces and surfaces, paragraph 1 | supports | The former excerpt identifies a spatial scale. The full paragraph describes the soil pore network, including closed pores and channels too narrow for cells to traverse. |
| E3 | https://doi.org/10.1093/femsre/fux039; The soil aqueous phase, paragraphs 1 and 4, Figure 2 | supports | The former excerpt names the aqueous phase. Pore geometry, surface properties and hydration jointly shape its architecture, including water retained at grain contacts after drainage. |
| E4 | https://doi.org/10.1093/femsre/fux039; The physical environment for motility and dispersion in soil, paragraph 3 and Figure 5; Dynamics of the soil aqueous phase, paragraph 1 | supports | The former excerpt names the outcome. The review links temporary aqueous continuity to greater bacterial dispersal and describes restriction with fragmentation and thinning of water films. Fungal hyphae can cross air gaps. |
| E5 | https://doi.org/10.3389/fmicb.2012.00348; Rate limiting step: catabolism vs. access?, paragraphs 1–3 and 6, Figure 1 | supports | The earlier excerpt identifies access to protected substrates. The full text distinguishes enclosure in aggregates from sorption to mineral surfaces and describes how each can restrict microbial access. |
| E6 | https://doi.org/10.3389/fmicb.2012.00348; Extracellular enzymes, paragraph 1; Rate limiting step: catabolism vs. access?, paragraph 6 | supports | The earlier excerpt lists extracellular products. The enzyme section describes polymer cleavage by detritus decomposers. The access section places possible enzymatic processing after physical exposure of aggregate-bound detritus. |
| E7 | https://doi.org/10.3389/fmicb.2012.00348; Rate limiting step: catabolism vs. access?, paragraphs 1–3 and 6; Conclusion | supports | The former excerpt only labels a rate limitation. The review ties that limitation to access to protected organic matter in mineral soils and distinguishes rates of processing from the later fate of carbon. |
| E8 | reviews/structured/20261215T103557Z-soil-post-seven-proposal/review.yaml; F1, two resource-patchiness excerpts | supports | This separate proposal concerned two Introduction citations and their exact ledger entries. The current source commit already contains that two-item repair. |
| E9 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; F40 and F41, EN76 scope and conditional synthesis predicates | supports | Both prior findings were resolved. The existing calibrated predicates are retained. |
| E10 | curation/causal_graphs/soil.yaml; Scoped proposed overlay after the six assessed evidence changes | supports | The standalone native projection preserves 3,217 other concepts. The two earlier evidence cells, two primary graphs and existing history retain their original bytes. |

## Limits And Additional Notes

- Both articles are research syntheses. The assessed edges describe structural relationships and conditional mechanisms across studies.
- Conditions affecting bacterial swimming differ from those affecting hyphal growth. Research on protected mineral-soil organic matter does not establish uniform control across soils, substrates or decomposer communities.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T110601Z-soil-synthesis-six-evidence-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: Evidence for six soil pore, dispersal and organic matter relationships
started_at: '2026-12-15T11:03:29Z'
finished_at: '2026-12-15T11:06:01Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: self_review
  independence_basis: The curator checked each original full-text review against the
    maintained edge and its abstract snippet. A second agent independently checked
    the three Schimel and Schaeffer relationships and paragraph locators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: The full reviews substantiate six conditional relationships in the soil synthesis
  graph. The proposal supplies the evidence design and support for each edge, four
  section-based paraphrases and two abstract excerpts that state the relationship.
source:
  git_revision: 05ba4506ecc7375e0c19a0248781ea4fab390a66
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/soil.yaml
    sha256: cd50e54a85bf6e8e6b3028be24fd5a466d39c8b0cbbc7127761785976601ae77
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: e65583f72693d7f6b716283af1b055915ddecafd16a5a828d17723d7a17eec8d
    role: context
  - path: data/habitats/terrestrial/soil.yaml
    sha256: 38c5491df199e27db14e40e9624888b10717bd1c5be5b2f0fee214041aaddb46
    role: target
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: references_cache/PMID_23055998.md
    sha256: 8e64ccb3787eb337b076b69dbb9d05472a8c3240d7e6baf8c381219adf112d3e
    role: context
  - path: references_cache/PMID_28961933.md
    sha256: c28d0db546ca007ee068b0b91519b9010052bc1b6e742bcbe1c3a3294ddf684d
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: reviews/structured/20261215T103557Z-soil-post-seven-proposal/review.yaml
    sha256: 8300d9ccc8720e5a526531628494760938fbdc222ac42302cd7d84b8ede54398
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/run_shared_evidence_validator.py
    sha256: a2b2674a6dbea52a6ae256c9e445ff06118bc7565d9054a1587cbf2ddb3cba38
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00001998
  path: data/habitats/terrestrial/soil.yaml
  label: soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Maintained soil causal-graph overlay
scope:
  description: Six older evidence items on the eight-edge pore and organic matter
    synthesis graph.
  selection: Edges 0, 1, 2, 5, 6 and 7, selected because their sources and support
    had yet to be classified.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
checks:
- check_id: C1
  name: Proposal overlay validation
  command: just validate-causal .temp/synthesis-six/proposal/causal_graphs/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The complete overlay passed causal graph validation.
- check_id: C2
  name: Projected record validation
  command: just validate-strict .temp/synthesis-six/proposal/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The full projected soil record passed strict validation.
- check_id: C3
  name: Native projection
  command: seed.build_corpus with the single reviewed overlay replacement
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: Both complete concept sets had 3,218 members. Only the soil concept changed,
    at the six assessed evidence locations.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil.yaml
  locator: First graph, eight directed edges. Six evidence items lack source-design
    and support annotations.
  summary: The current graph explicitly qualifies pore-mediated dispersal, access
    to soil carbon and the contribution of extracellular enzymes. The six older snippets
    all match text in their respective abstracts.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: cd50e54a85bf6e8e6b3028be24fd5a466d39c8b0cbbc7127761785976601ae77
- evidence_id: E2
  kind: authority
  reference: https://doi.org/10.1093/femsre/fux039
  locator: The complexity of physical pore spaces and surfaces, paragraph 1
  summary: The former excerpt identifies a spatial scale. The full paragraph describes
    the soil pore network, including closed pores and channels too narrow for cells
    to traverse.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 7770abcec1a4eb7b86e63cd0c60a3815d9690a303c9ed0188bf0070f2545b5e6
- evidence_id: E3
  kind: authority
  reference: https://doi.org/10.1093/femsre/fux039
  locator: The soil aqueous phase, paragraphs 1 and 4, Figure 2
  summary: The former excerpt names the aqueous phase. Pore geometry, surface properties
    and hydration jointly shape its architecture, including water retained at grain
    contacts after drainage.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 7770abcec1a4eb7b86e63cd0c60a3815d9690a303c9ed0188bf0070f2545b5e6
- evidence_id: E4
  kind: authority
  reference: https://doi.org/10.1093/femsre/fux039
  locator: The physical environment for motility and dispersion in soil, paragraph
    3 and Figure 5; Dynamics of the soil aqueous phase, paragraph 1
  summary: The former excerpt names the outcome. The review links temporary aqueous
    continuity to greater bacterial dispersal and describes restriction with fragmentation
    and thinning of water films. Fungal hyphae can cross air gaps.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 7770abcec1a4eb7b86e63cd0c60a3815d9690a303c9ed0188bf0070f2545b5e6
- evidence_id: E5
  kind: authority
  reference: https://doi.org/10.3389/fmicb.2012.00348
  locator: 'Rate limiting step: catabolism vs. access?, paragraphs 1–3 and 6, Figure
    1'
  summary: The earlier excerpt identifies access to protected substrates. The full
    text distinguishes enclosure in aggregates from sorption to mineral surfaces and
    describes how each can restrict microbial access.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 89c923b73f00409acd56415d94345c8eda63df9453b9a00dc416c47c463c3e85
- evidence_id: E6
  kind: authority
  reference: https://doi.org/10.3389/fmicb.2012.00348
  locator: 'Extracellular enzymes, paragraph 1; Rate limiting step: catabolism vs.
    access?, paragraph 6'
  summary: The earlier excerpt lists extracellular products. The enzyme section describes
    polymer cleavage by detritus decomposers. The access section places possible enzymatic
    processing after physical exposure of aggregate-bound detritus.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 89c923b73f00409acd56415d94345c8eda63df9453b9a00dc416c47c463c3e85
- evidence_id: E7
  kind: authority
  reference: https://doi.org/10.3389/fmicb.2012.00348
  locator: 'Rate limiting step: catabolism vs. access?, paragraphs 1–3 and 6; Conclusion'
  summary: The former excerpt only labels a rate limitation. The review ties that
    limitation to access to protected organic matter in mineral soils and distinguishes
    rates of processing from the later fate of carbon.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 89c923b73f00409acd56415d94345c8eda63df9453b9a00dc416c47c463c3e85
- evidence_id: E8
  kind: prior_review
  reference: reviews/structured/20261215T103557Z-soil-post-seven-proposal/review.yaml
  locator: F1, two resource-patchiness excerpts
  summary: This separate proposal concerned two Introduction citations and their exact
    ledger entries. The current source commit already contains that two-item repair.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: 8300d9ccc8720e5a526531628494760938fbdc222ac42302cd7d84b8ede54398
- evidence_id: E9
  kind: prior_review
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: F40 and F41, EN76 scope and conditional synthesis predicates
  summary: Both prior findings were resolved. The existing calibrated predicates are
    retained.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
- evidence_id: E10
  kind: validation
  reference: curation/causal_graphs/soil.yaml
  locator: Scoped proposed overlay after the six assessed evidence changes
  summary: The standalone native projection preserves 3,217 other concepts. The two
    earlier evidence cells, two primary graphs and existing history retain their original
    bytes.
  accessed_at: '2026-12-15T11:06:01Z'
  support: supports
  snapshot_sha256: f85b3050c0a066e194fed642683f72a66d007865426817e324b36468ba5182be
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil pore architecture
  outcome: supported
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  summary: Tecon and Or (2017), in the section on the complexity of physical pore
    spaces and surfaces, describe channels, narrow pore throats and closed pores within
    soil. The geometry of this network helps explain why nearby microbial colonies
    can remain physically separated. The synthesis supports the existing “has structure”
    relationship.
- assessment_id: A2
  area: evidence
  topic: Pore geometry and water configuration
  outcome: supported
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E3
  summary: Tecon and Or (2017), in the section on the soil aqueous phase (paragraphs
    1 and 4, Figure 2), describe how pore shape, surface properties and soil water
    potential jointly determine where water remains as soil drains. Capillary water
    persists in crevices and at grain contacts. The synthesis supports the existing
    “organizes” relationship.
- assessment_id: A3
  area: evidence
  topic: Pore-water connectivity and dispersal
  outcome: supported
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E4
  summary: Tecon and Or (2017), in the sections on motility and dispersion (Figure
    5) and on aqueous-phase dynamics, describe how wetting can reopen routes for bacteria.
    Drainage fragments these routes, and thinner water films slow flagellated cells.
    Fungal hyphae can bridge air gaps. The synthesis supports the existing “modulates”
    relationship.
- assessment_id: A4
  area: evidence
  topic: Physical protection and substrate access
  outcome: supported
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E5
  summary: Schimel and Schaeffer (2012), in the discussion of catabolism and access
    (paragraphs 1–3 and 6, Figure 1), distinguish organic matter enclosed in aggregates
    from material sorbed to mineral surfaces. Aggregate disruption can expose enclosed
    detritus. Sorption can slow the movement of substrates to microbial cells. The
    synthesis supports the existing “can reduce” relationship.
- assessment_id: A5
  area: evidence
  topic: Extracellular enzymes and accessible polymers
  outcome: supported
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E6
  summary: Schimel and Schaeffer (2012), in the section on extracellular enzymes,
    describe how detritus decomposers use enzymes to break down polymers. Their discussion
    of catabolism and access (paragraph 6) distinguishes aggregate disruption from
    enzymatic processing that may follow exposure of the detritus. The synthesis supports
    the existing “can contribute to” relationship.
- assessment_id: A6
  area: evidence
  topic: Physical access and carbon processing
  outcome: supported
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E7
  summary: Schimel and Schaeffer (2012), in the discussion of catabolism and access
    (paragraphs 1–3 and 6) and in the conclusion, identify access to protected organic
    matter as a potential constraint on its processing in mineral soils. After uptake,
    microbial allocation also influences the fate of the carbon. The synthesis supports
    the existing “modulates” relationship.
findings:
- finding_id: F1
  issue_key: soil-pore-synthesis-six-source-qualifications
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Six soil synthesis evidence items need explicit source design, support and
    claim-specific locators
  description: All six predicates are supported at their current scope. Four quotations
    provide too little context for their respective relationships, and two others
    can be replaced with more informative contiguous abstract passages. Each cited
    article synthesizes earlier work.
  target_ids:
  - ENVO:00001998
  field_paths:
  - causal_graphs[0].edges[0].evidence[0]
  - causal_graphs[0].edges[1].evidence[0]
  - causal_graphs[0].edges[2].evidence[0]
  - causal_graphs[0].edges[5].evidence[0]
  - causal_graphs[0].edges[6].evidence[0]
  - causal_graphs[0].edges[7].evidence[0]
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Maintained soil causal-graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
actions:
- action_id: R1
  description: Apply the six edge-specific evidence assessments and regenerate the
    soil record.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Maintained soil causal-graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Record REVIEW and SUPPORT on each of the six supported relationships and retain
    the reviewed section locators and two abstract excerpts.
  - Preserve both earlier Tecon evidence cells, the two primary research graphs, the
    evidence ledger, all stable graph identifiers and earlier events.
  - Compare the complete forced canary with the native projection plus the actual
    event, then run strict evidence, overlay, record and history validation.
limitations:
- Both articles are research syntheses. The assessed edges describe structural relationships
  and conditional mechanisms across studies.
- Conditions affecting bacterial swimming differ from those affecting hyphal growth.
  Research on protected mineral-soil organic matter does not establish uniform control
  across soils, substrates or decomposer communities.
links:
- https://doi.org/10.1093/femsre/fux039
- https://doi.org/10.3389/fmicb.2012.00348
```
