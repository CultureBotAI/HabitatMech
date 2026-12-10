# Peat soil: causal scope and protein-reference audit

- Review: 20261210T092232Z-peat-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T09:22:32Z
- Finished UTC: 2026-12-10T09:22:32Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing 15-edge graph has one major causal-scope finding and one minor unsupported database-coverage claim. Scoped experimental replacements are available; correction and full QC remain pending.

## Scope And Provenance

Entire generated record and maintained overlay read. Scientific verdict covers all 15 graph edges, exact soil attachment and the two named protein fragment references.

Selection: Exact ENVO:00005774, selected during the soil-priority goal because an existing graph does not by itself establish support.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6a72621ba455c5df39023dbe431bc7690ae8467f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005774 | data/habitats/terrestrial/peat_soil.yaml | generated | peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current overlay validation | passed | True | ENVO:00005774 | Observed exit 0; structural validity does not establish scientific support. |
| Target closed-schema validation | passed | True | ENVO:00005774 | Observed exit 0; structural validity does not establish scientific support. |
| Full offline QC | unavailable | True | ENVO:00005774 | Already-running validation has not returned a terminal result. This partial audit asserts no success for that check. |

## Scientific And Domain Assessments

### Exact soil material and source scope

identity: supported. Targets: ENVO:00005774.

Peat-derived incubation and culture examples fit the peat-soil owner. Preserve source attestations, count units and seeder-derived status. Living moss is a separate experimental compartment, not interchangeable with bulk peat.

### Causal inference from profiles and metabolic potential

graph: concern. Targets: ENVO:00005774.

Six edges exceed the attached evidence: accumulation, waterlogging-caused anoxia, anoxia-driven selection, depth-driven pathway partitioning, Sphagnum-fueled degradation and precursor release. Observed conditions can be retained as explicitly scoped context.

### Continuity across studies

scope: concern. Targets: ENVO:00005774.

A shared node visually connects a peat-derived pure-culture example to a living-moss carbon-transfer experiment. Separate the systems and organism scope; do not imply a single observed consortium or measured fraction of peat methane removed.

### Supported intervention-based mechanism

evidence: supported. Targets: ENVO:00005774.

Horn provides scoped H2/CO2-to-methane and fatty-acid inhibition evidence. This can replace unsupported generic links while retaining stable IDs for claims whose meanings remain valid.

### Exact protein fragments versus coverage

provenance: concern. Targets: ENVO:00005774.

The two fragment accessions are verified positive examples. The overlay says these are the only UniProt representations, a global coverage claim not established by the current exact-accession audit.

## Findings

### F1: Peat-soil causal scope exceeds profile and cross-study evidence

major / open / confirmed; issue key: peat-soil-causal-scope.

The graph turns gene potential and environmental covariance into directed flux and ecological-selection claims. It also connects independent peat microcosms, a peat-derived isolate and living-moss isotope work through shared nodes without distinguishing the experimental systems. These sources support useful scoped observations and interventions, but not the full generic chain currently asserted.

### F2: Exact fragment references are overextended to a catalog-wide absence claim

minor / open / confirmed; issue key: peat-soil-uniprot-coverage-scope.

Q93K59 and Q93K58 are verified active fragment entries. Their existence does not establish that all UniProt representations of the organism are fragments. Remove or separately substantiate the only-by-partial-fragments claim; this review does not assert that a full-length sequence is present or absent.

## Recommended Actions And Acceptance Checks

### R1

Revise the maintained overlay using observed conditions as context and inspected intervention evidence for causal steps. Separate distinct experimental systems; preserve valid IDs and explicitly retire unsupported meanings. Keep the verified fragment citations without an unverified catalog-wide absence claim.

- Every retained edge has matching source, compartment, organism, intervention or observation scope and measured outcome.
- Do not promote gene potential, co-occurrence or cross-study composition to a demonstrated causal chain.
- Record native append-only history; validate overlay, inspect forced canary, regenerate, verify corpus and site, and run full QC.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/peat_soil.yaml; All 15 edges, all nodes, graph description and retained curation history | supports | Read the complete overlay and generated record. Several edges turn profile associations or metabolic potential into causal steps, and the shared methane-oxidation node connects distinct experimental systems. |
| E2 | https://doi.org/10.1128/AEM.00206-14; Methods; Results and Discussion, anaerobic respiration, fermentation, methanogenesis and methanotrophy | partial | Inspected full methods and relevant carbon results. Metagenomic and NMR profiles support depth-associated potential and composition; secondary fermentation fueling methanogenesis is explicitly a hypothesis. This does not directly trace Sphagnum carbohydrates into H2/CO2 flux. Unrelated nutrient results were not exhaustively assessed. |
| E3 | https://doi.org/10.1128/AEM.00205-14; Sampling and chemistry methods; oxygen profiles; Discussion of mesotelm and catotelm | partial | Inspected methods, observed profiles and relevant discussion. Oxygen fell below detection 2-3 cm below the water level in measured profiles. This is valid observational context, but no waterlogging-versus-drainage intervention or depth-caused pathway partition was established by these profiles. The source itself distinguishes inferred metabolic assignments from demonstrated flux. |
| E4 | https://doi.org/10.1128/AEM.69.1.74-83.2003; Methods; Results, Figs. 1 and 3, Table 2; enrichment gas stoichiometry | supports | Read experimental methods, results, Table 2, figure captions and discussion. H2/CO2 addition and peat-derived enrichments support hydrogenotrophic methane production under specified acidic, anoxic laboratory conditions. A 4:1 H2-to-CH4 balance supports the pathway; it does not establish ecological selection by anoxia relative to an oxygen control. Fatty-acid addition provides separate directly measured inhibition examples. |
| E5 | https://doi.org/10.1099/00207713-52-1-251; Publisher abstract; strain B2T substrate use and source | partial | The primary abstract reports a Sphagnum-bog isolate using methane and methanol as sole carbon and energy sources. This supports a scoped strain-growth statement, not the whole peat community. Full methods were not acquired; the library ladder and direct publisher attempts did not supply a validated full-text file. |
| E6 | https://doi.org/10.1038/nature03802; Publisher abstract and accessible figure captions | partial | The primary preview reports 13CH4-derived carbon entering Sphagnum sterols. The experiment concerns living submerged moss and associated methanotrophs; the preview does not identify Dedysh strain B2T as the mediator. Full methods were not acquired through the attempted legal-access routes. |
| E7 | https://rest.uniprot.org/uniprotkb/Q93K59.json; primaryAccession, organism, genes, sequence, proteinDescription, references | supports | Current active unreviewed entry Q93K59 is a 170-residue PmoA fragment for Methylocapsa acidiphila, taxon 133552, with B2 in reference metadata. Exact accession retrieval verifies this fragment; it is not an exhaustive species-wide catalog search. |
| E8 | https://rest.uniprot.org/uniprotkb/Q93K58.json; primaryAccession, organism, genes, sequence, proteinDescription, references | supports | Current active unreviewed entry Q93K58 is a 172-residue MxaF fragment for Methylocapsa acidiphila, taxon 133552. Exact accession retrieval verifies this fragment, not the absence of any full-length sequence. |
| E9 | data/habitats/terrestrial/peat_soil.yaml; Identity, source attestations and units, environmental parameters and complete graph projection | supports | The generated owner is peat soil ENVO:00005774. GOLD, PREGO and Madin contributions and their distinct count units were read; they establish habitat context, not the graph mechanism. No source taxon is promoted to a causal actor. |

## Limits And Additional Notes

- Partial audit: required full QC is still running and authoritative curation has not been applied.
- Dedysh 2002 and Raghoebarsing 2005 were inspected at primary-abstract or preview level only. Cadillo-Quiroz 2006 was inspected only for bibliographic identity; its full evidence was not assessed.
- The exact UniProt accession audit is not an exhaustive search for all proteins, genomes or strains.
- Validated source originals and UniProt JSON are registered locally through the literature CLI; Drive publication remains pending after exit 2.
- No source occurrence or native REVIEWED status is treated as proof of the mechanism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T092232Z-peat-soil-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Peat soil: causal scope and protein-reference audit'
started_at: '2026-12-10T09:22:32Z'
finished_at: '2026-12-10T09:22:32Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate source-by-source review by the agent preparing the
    correction; no independent human or second-agent approval.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The existing 15-edge graph has one major causal-scope finding and one minor
  unsupported database-coverage claim. Scoped experimental replacements are available;
  correction and full QC remain pending.
source:
  git_revision: 6a72621ba455c5df39023dbe431bc7690ae8467f
  state: working_tree
  inputs:
  - path: curation/causal_graphs/peat_soil.yaml
    sha256: c6f8e7fb0726f635dd647896c899ae835f80c7ff41172cd6c635e023ca911c2f
    role: context
  - path: curation/decisions.tsv
    sha256: 4033f14336f3e2be053e0a553bc89331db0a525a9cd2ece6679dbbe2cd00206a
    role: context
  - path: data/habitats/terrestrial/peat_soil.yaml
    sha256: f88b5a2f915c4483be423d550591a18a4fd313bb497d55eef72918d707836a81
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005774
  path: data/habitats/terrestrial/peat_soil.yaml
  label: peat soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: causal mechanism overlay
scope:
  description: Entire generated record and maintained overlay read. Scientific verdict
    covers all 15 graph edges, exact soil attachment and the two named protein fragment
    references.
  selection: Exact ENVO:00005774, selected during the soil-priority goal because an
    existing graph does not by itself establish support.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005774
  exclusions:
  - target: Other 3208 habitat records and exhaustive source taxon associations
    reason: Not scientifically assessed by this graph-focused observation.
checks:
- check_id: C1
  name: Current overlay validation
  command: just validate-causal curation/causal_graphs/peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: Observed exit 0; structural validity does not establish scientific support.
- check_id: C2
  name: Target closed-schema validation
  command: just validate-strict data/habitats/terrestrial/peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: Observed exit 0; structural validity does not establish scientific support.
- check_id: C3
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005774
  summary: Already-running validation has not returned a terminal result. This partial
    audit asserts no success for that check.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/peat_soil.yaml
  locator: All 15 edges, all nodes, graph description and retained curation history
  accessed_at: '2026-12-10T09:22:32Z'
  support: supports
  summary: Read the complete overlay and generated record. Several edges turn profile
    associations or metabolic potential into causal steps, and the shared methane-oxidation
    node connects distinct experimental systems.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00206-14
  locator: Methods; Results and Discussion, anaerobic respiration, fermentation, methanogenesis
    and methanotrophy
  accessed_at: '2026-12-10T09:22:32Z'
  support: partial
  summary: Inspected full methods and relevant carbon results. Metagenomic and NMR
    profiles support depth-associated potential and composition; secondary fermentation
    fueling methanogenesis is explicitly a hypothesis. This does not directly trace
    Sphagnum carbohydrates into H2/CO2 flux. Unrelated nutrient results were not exhaustively
    assessed.
  snapshot_sha256: eef73a01946c69c0db3760b1cd1e54231433585324659cd950634d8c0ff3d59f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.00205-14
  locator: Sampling and chemistry methods; oxygen profiles; Discussion of mesotelm
    and catotelm
  accessed_at: '2026-12-10T09:22:32Z'
  support: partial
  summary: Inspected methods, observed profiles and relevant discussion. Oxygen fell
    below detection 2-3 cm below the water level in measured profiles. This is valid
    observational context, but no waterlogging-versus-drainage intervention or depth-caused
    pathway partition was established by these profiles. The source itself distinguishes
    inferred metabolic assignments from demonstrated flux.
  snapshot_sha256: a1c4e2033f1b6d33307b6c4befa75547da4eaf55d52051f4abbc4fe6fb4924ba
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.1.74-83.2003
  locator: Methods; Results, Figs. 1 and 3, Table 2; enrichment gas stoichiometry
  accessed_at: '2026-12-10T09:22:32Z'
  support: supports
  summary: Read experimental methods, results, Table 2, figure captions and discussion.
    H2/CO2 addition and peat-derived enrichments support hydrogenotrophic methane
    production under specified acidic, anoxic laboratory conditions. A 4:1 H2-to-CH4
    balance supports the pathway; it does not establish ecological selection by anoxia
    relative to an oxygen control. Fatty-acid addition provides separate directly
    measured inhibition examples.
  snapshot_sha256: 6df4d05ba0add8a441deeaa22041a2e773ca071aa709676a89d349bd038d1bfc
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1099/00207713-52-1-251
  locator: Publisher abstract; strain B2T substrate use and source
  accessed_at: '2026-12-10T09:22:32Z'
  support: partial
  summary: The primary abstract reports a Sphagnum-bog isolate using methane and methanol
    as sole carbon and energy sources. This supports a scoped strain-growth statement,
    not the whole peat community. Full methods were not acquired; the library ladder
    and direct publisher attempts did not supply a validated full-text file.
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/nature03802
  locator: Publisher abstract and accessible figure captions
  accessed_at: '2026-12-10T09:22:32Z'
  support: partial
  summary: The primary preview reports 13CH4-derived carbon entering Sphagnum sterols.
    The experiment concerns living submerged moss and associated methanotrophs; the
    preview does not identify Dedysh strain B2T as the mediator. Full methods were
    not acquired through the attempted legal-access routes.
- evidence_id: E7
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q93K59.json
  locator: primaryAccession, organism, genes, sequence, proteinDescription, references
  accessed_at: '2026-12-10T09:22:32Z'
  support: supports
  summary: Current active unreviewed entry Q93K59 is a 170-residue PmoA fragment for
    Methylocapsa acidiphila, taxon 133552, with B2 in reference metadata. Exact accession
    retrieval verifies this fragment; it is not an exhaustive species-wide catalog
    search.
  snapshot_sha256: eaad2f27641e35fb3b457853d766b438eab79ea8a68d65721659cbc868e8698c
- evidence_id: E8
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q93K58.json
  locator: primaryAccession, organism, genes, sequence, proteinDescription, references
  accessed_at: '2026-12-10T09:22:32Z'
  support: supports
  summary: Current active unreviewed entry Q93K58 is a 172-residue MxaF fragment for
    Methylocapsa acidiphila, taxon 133552. Exact accession retrieval verifies this
    fragment, not the absence of any full-length sequence.
  snapshot_sha256: 413a8f0cb6d0a1d5617155ae4aa0f0efb1b9bd8a04767cec482b61d98c4d6da3
- evidence_id: E9
  kind: record_content
  reference: data/habitats/terrestrial/peat_soil.yaml
  locator: Identity, source attestations and units, environmental parameters and complete
    graph projection
  accessed_at: '2026-12-10T09:22:32Z'
  support: supports
  summary: The generated owner is peat soil ENVO:00005774. GOLD, PREGO and Madin contributions
    and their distinct count units were read; they establish habitat context, not
    the graph mechanism. No source taxon is promoted to a causal actor.
assessments:
- assessment_id: A1
  area: identity
  topic: Exact soil material and source scope
  outcome: supported
  summary: Peat-derived incubation and culture examples fit the peat-soil owner. Preserve
    source attestations, count units and seeder-derived status. Living moss is a separate
    experimental compartment, not interchangeable with bulk peat.
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E4
  - E5
  - E6
  - E9
- assessment_id: A2
  area: graph
  topic: Causal inference from profiles and metabolic potential
  outcome: concern
  summary: 'Six edges exceed the attached evidence: accumulation, waterlogging-caused
    anoxia, anoxia-driven selection, depth-driven pathway partitioning, Sphagnum-fueled
    degradation and precursor release. Observed conditions can be retained as explicitly
    scoped context.'
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
- assessment_id: A3
  area: scope
  topic: Continuity across studies
  outcome: concern
  summary: A shared node visually connects a peat-derived pure-culture example to
    a living-moss carbon-transfer experiment. Separate the systems and organism scope;
    do not imply a single observed consortium or measured fraction of peat methane
    removed.
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E1
  - E5
  - E6
- assessment_id: A4
  area: evidence
  topic: Supported intervention-based mechanism
  outcome: supported
  summary: Horn provides scoped H2/CO2-to-methane and fatty-acid inhibition evidence.
    This can replace unsupported generic links while retaining stable IDs for claims
    whose meanings remain valid.
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E4
- assessment_id: A5
  area: provenance
  topic: Exact protein fragments versus coverage
  outcome: concern
  summary: The two fragment accessions are verified positive examples. The overlay
    says these are the only UniProt representations, a global coverage claim not established
    by the current exact-accession audit.
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E1
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: peat-soil-causal-scope
  category: graph
  severity: major
  status: open
  certainty: confirmed
  title: Peat-soil causal scope exceeds profile and cross-study evidence
  description: The graph turns gene potential and environmental covariance into directed
    flux and ecological-selection claims. It also connects independent peat microcosms,
    a peat-derived isolate and living-moss isotope work through shared nodes without
    distinguishing the experimental systems. These sources support useful scoped observations
    and interventions, but not the full generic chain currently asserted.
  target_ids:
  - ENVO:00005774
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].edges
  - causal_graphs[0].nodes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2378
- finding_id: F2
  issue_key: peat-soil-uniprot-coverage-scope
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Exact fragment references are overextended to a catalog-wide absence claim
  description: Q93K59 and Q93K58 are verified active fragment entries. Their existence
    does not establish that all UniProt representations of the organism are fragments.
    Remove or separately substantiate the only-by-partial-fragments claim; this review
    does not assert that a full-length sequence is present or absent.
  target_ids:
  - ENVO:00005774
  field_paths:
  - causal_graphs[0].nodes[methane_oxidation].description
  evidence_ids:
  - E1
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2378
actions:
- action_id: R1
  description: Revise the maintained overlay using observed conditions as context
    and inspected intervention evidence for causal steps. Separate distinct experimental
    systems; preserve valid IDs and explicitly retire unsupported meanings. Keep the
    verified fragment citations without an unverified catalog-wide absence claim.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00005774
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: causal mechanism overlay
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Every retained edge has matching source, compartment, organism, intervention or
    observation scope and measured outcome.
  - Do not promote gene potential, co-occurrence or cross-study composition to a demonstrated
    causal chain.
  - Record native append-only history; validate overlay, inspect forced canary, regenerate,
    verify corpus and site, and run full QC.
limitations:
- 'Partial audit: required full QC is still running and authoritative curation has
  not been applied.'
- Dedysh 2002 and Raghoebarsing 2005 were inspected at primary-abstract or preview
  level only. Cadillo-Quiroz 2006 was inspected only for bibliographic identity; its
  full evidence was not assessed.
- The exact UniProt accession audit is not an exhaustive search for all proteins,
  genomes or strains.
- Validated source originals and UniProt JSON are registered locally through the literature
  CLI; Drive publication remains pending after exit 2.
- No source occurrence or native REVIEWED status is treated as proof of the mechanism.
```
