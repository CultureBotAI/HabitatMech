# Oil-contaminated soil: citation, assay scope and context-parent audit

- Review: 20261210T175333Z-oil-soil-causal-and-parent-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T17:53:33Z
- Finished UTC: 2026-12-10T17:53:33Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Three confirmed major findings concern an unrelated citation, an overextended mixed causal chain and two texture-context parents. Exact protein sequence identity is verified and must be preserved with predicted-fragment scope. Maintained oil-soil inputs are unchanged; full publication QC and two cited full texts remain unavailable.

## Scope And Provenance

Whole current record, every graph component and exact protein example; all four source-path contributions and selected primary evidence.

Selection: Next existing soil graph requiring scientific improvement in the frozen soil-priority inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 265988241fb04c735bde15a8cf1c3dae206765d6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002875 | data/habitats/terrestrial/oil_contaminated_soil.yaml | generated | oil contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current complete target schema | passed | True | ENVO:00002875 | One record scanned, zero error rows. Structural validity does not resolve scientific defects. |
| Exact current protein identity | passed | True | ENVO:00002875 | Original UniProt record matches accession, sequence length and CRC64; interpretation must be narrowed to predicted genomic fragment. |
| Full cited-source access | unavailable | True | ENVO:00002875 | Pacheco original JATS and Figure 5 obtained and read. Stancu 2014/Chen et al. 2024 native access ladders did not obtain full text; loaded publisher configuration has no active Elsevier key and the TDM probes did not resolve either source. No credentials were changed or disclosed. |
| Complete publication QC | unavailable | True | ENVO:00002875 | Earlier retained-base publication rejection remains unresolved. No full-QC or whole-record scientific completion is declared. |

## Scientific And Domain Assessments

### Canonical material and source attestations

identity: supported. Targets: ENVO:00002875.

Keep the exact oil-soil material identity and all four source attestations; texture-context superclasses require correction.

### Evidence placement and causal direction

graph: concern. Targets: ENVO:00002875.

The current combined chain crosses strain, assay, endpoint and evidence-type boundaries. A narrower washing response is supported as a candidate; no private replacement graph has yet been applied or validated.

### Strictly broader material parents

grounding: concern. Targets: ENVO:00002875.

Both texture contributions require exact guarded exclusions. Soil and contaminated soil remain supported.

### Protein identity and source access

provenance: supported. Targets: ENVO:00002875.

The exact protein example is verified. Original selected evidence has durable local registrations, with Drive publication pending; no shared-copy or full-text-coverage claim is made.

## Findings

### F1: A pig-retina PMID is cited as soil metagenomics

major / open / confirmed; issue key: habitatmech.oil-soil-unrelated-metagenomics-pmid.

The mixed gene/protein description cites PMID 31546635 for alkB/nidA/pcaG community metagenomic pools. Positive Europe PMC and Valency metadata identify an unrelated retinal study. Remove the unsupported citation; do not infer a replacement identifier without matching the intended claim.

### F2: Mixed assay and protein evidence is presented as a causal biodegradation chain

major / open / confirmed; issue key: habitatmech.oil-soil-mixed-assay-causal-overclaim.

The graph promotes isolated-strain genomic presence to expression, conflates IBBPo1 with ATCC 4277 product assays, and connects a mixed oxygenase/efflux/trehalose node to washing and degradation. Original Pacheco Methods show an extracellular polysaccharide product and a 120-minute washing endpoint; the 38 mN/m value belongs to fermentation medium. The preserved OtsA1 example is a predicted fragment, not demonstrated enzyme activity. Separate the exact isolate/sequence observation from an appropriately scoped product-washing response; remove unsupported mediation and community selection claims.

### F3: Sand and clay source contexts become universal oil-soil superclasses

major / open / confirmed; issue key: habitatmech.oil-soil-context-texture-parents.

Two exact GOLD paths add sand and the minted Clay record as parents of the entire canonical oil-soil class. Neither is strictly broader. Add guarded exclusions for GOLD.b689001db7 to ENVO:01000017 and GOLD.1987807a0b to GOLD.ceceb38473, preserving independent soil/contaminated-soil parents, identities, all source paths and counts.

## Recommended Actions And Acceptance Checks

### R1

Repair the maintained graph and two exact source-parent contributions, preserve the exact protein example, append history and regenerate.

- Retain S5Z076, 151 residues and CRC64 FC5587C204985205 with predicted-fragment/genomic scope.
- Remove the unrelated PMID and unsupported expression, enzyme mediation, community selection and biodegradation conflations.
- Preserve Pacheco strain, product, washing duration and aging distinction; do not assign unreported replication or significance.
- Exclude only the two exact context parents; preserve soil/contaminated-soil parents, all four source paths, 7/96/7/1 ORGANISM assertions and native status.
- Append history; inspect a forced canary; pass overlay, strict, evidence, correspondence, reproduction and generated-site checks; retain full-publication blockers truthfully.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Whole generated record and maintained oil_contaminated_soil.yaml overlay | supports | The exact ontology material is REVIEWED and has four GOLD source paths with 7, 96, 7 and 1 ORGANISM assertions. Its current four-edge graph merges solvent exposure, community selection, genomic presence, expression, surfactant production and hydrocarbon catabolism. The one exact protein example is retained as an identity-bearing curation element; scientific review must preserve it while correcting interpretation. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; EXT_ID:31546635 AND SRC:MED, original core JSON; corroborating CBORG Valency response | supports | The PMID cited in the mixed gene/protein description is a pig-retina ischemia paper, DOI 10.3390/ijms20194685, PMCID PMC6801515. This positive identity evidence establishes a mismatched citation, not a failed-lookup inference. |
| E3 | https://doi.org/10.1590/S1517-83822010000300019; Original PMC3768661 JATS Materials and Methods, Results and Discussion, original Figure 5 | supports | Pacheco et al. 2010 used Rhodococcus erythropolis ATCC 4277. The measured product was precipitated polysaccharide from cell-free spent medium. Prepared oil-contaminated material was washed for 120 minutes; supernatant oil was extracted with hexane and measured at 294 nm. The 97/99 percent values concern one-month-aged material at 0.9/1.8 g/L product, not biodegradation during a month. The 38 mN/m observation belongs to fermentation medium after 35 hours. The figure calls material sandy sediments; collection provenance and washing replication are not specified in the inspected Methods, and no significance claim is assigned. |
| E4 | https://rest.uniprot.org/uniprotkb/S5Z076.json; Original complete UniProtKB JSON, entryVersion 16, sequenceVersion 1 | supports | The exact accession, entry name, otsA1 gene, taxon 1833, IBBPo1 strain reference, 151-residue sequence and CRC64 FC5587C204985205 match the existing example. The record is unreviewed, protein existence 4, Predicted, with Fragment flag and non-terminal residues at both ends. Its citation records nucleotide sequence from genomic DNA KF059973/AGT29728.1; it does not validate expression or hydrocarbon-degrading enzyme activity. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Exact native source-parent resolution, ontology definitions/subclass rows and four maintained identity decisions | supports | The Clay oil-contaminated path from GOLD.1987807a0b adds GOLD.ceceb38473; the Sand path from GOLD.b689001db7 adds ENVO:01000017. Both restrict texture, whereas the canonical oil-soil identity only requires elevated oil concentration. Independent soil and contaminated-soil parents are supported. The two sand-path biosamples and medium-sand triad describe source context, not a universal superclass of all oil-contaminated soil. |
| E6 | https://pubmed.ncbi.nlm.nih.gov/25288551/; Stancu 2014 PMID metadata and abstract via CBORG Valency; no full text acquired | supports | The abstract reports isolation of IBBPo1 from oil-contaminated soil and genomic catabolic/transporter/otsA1 gene presence, with solvent-exposure responses in culture. It does not establish field selection or dominance of the composite community, and genomic presence is not an expression measurement. Detailed Methods remain unavailable through the attempted routes. |
| E7 | https://pubmed.ncbi.nlm.nih.gov/39191326/; Chen et al. 2024 PMID metadata and abstract via CBORG Valency; no full text acquired | supports | This is the sophorolipid-modified-biochar soil-remediation study, DOI 10.1016/j.scitotenv.2024.175772. Its abstract reports community and gene-pool abundances and positive metabolite correlations. Those associations do not identify IBBPo1 expression or direct catalytic mediation. No uninspected treatment details or endpoint mechanisms are asserted here. |

## Limits And Additional Notes

- Whole target read, but this is a partial same-agent scientific review with confirmed defects and unavailable required prerequisites.
- The original Pacheco Methods repeatedly use soil while Figure 5 says sandy sediments; collection provenance, initial oil loading and washing replicate counts are not specified in the inspected text. Any future graph must retain this material qualification.
- Stancu 2014 and Chen et al. 2024 detailed full texts remain unavailable through the attempted routes; their abstracts are used only for the stated scope distinctions.
- All selected originals and provider artifacts retain individual durable-import receipts with pending Drive publication, not successful shared status.
- The bounded all-state issue searches found only unrelated closed issue 38 and no 31546635 issue; ignored-inclusive native-review search found no prior bundle for the exact target/citation set.
- No maintained oil graph, identity decision or generated record changed in this observation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T175333Z-oil-soil-causal-and-parent-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oil-contaminated soil: citation, assay scope and context-parent audit'
started_at: '2026-12-10T17:53:33Z'
finished_at: '2026-12-10T17:53:33Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source assessment by the curation agent;
    no independent peer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Three confirmed major findings concern an unrelated citation, an overextended
  mixed causal chain and two texture-context parents. Exact protein sequence identity
  is verified and must be preserved with predicted-fragment scope. Maintained oil-soil
  inputs are unchanged; full publication QC and two cited full texts remain unavailable.
source:
  git_revision: 265988241fb04c735bde15a8cf1c3dae206765d6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/oil_contaminated_soil.yaml
    sha256: f7008fe8560f2de1b8f42474a85644db74932ba7058d5e975604de25e0a1b552
    role: context
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 247428838d1bf9bf8b3ab17d947097854e6ff3cd1866c7ceb9370b547f3abab6
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: c0e6193b4f2873e1fd4b5b8f1723f3d1dfab65b7e85e464ecd994fc8362a058b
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00002875
  path: data/habitats/terrestrial/oil_contaminated_soil.yaml
  kind: generated
  label: oil contaminated soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Maintained graph, grounding or source-context owner
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained graph, grounding or source-context owner
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained graph, grounding or source-context owner
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained graph, grounding or source-context owner
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained graph, grounding or source-context owner
scope:
  description: Whole current record, every graph component and exact protein example;
    all four source-path contributions and selected primary evidence.
  selection: Next existing soil graph requiring scientific improvement in the frozen
    soil-priority inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
  exclusions:
  - target: Uninspected detailed Stancu 2014 and Chen et al. 2024 full-text claims
    reason: Only source metadata/abstracts and an exact UniProt primary record were
      available; absence of access is not evidence those papers are false.
  - target: Independent source-occurrence reconstruction
    reason: The four committed source attestations and supplemental units are preserved;
      no replacement of their counts is attempted.
checks:
- check_id: C1
  name: Current complete target schema
  command: just validate-strict data/habitats/terrestrial/oil_contaminated_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: One record scanned, zero error rows. Structural validity does not resolve
    scientific defects.
- check_id: C2
  name: Exact current protein identity
  status: passed
  required: true
  target_ids:
  - ENVO:00002875
  summary: Original UniProt record matches accession, sequence length and CRC64; interpretation
    must be narrowed to predicted genomic fragment.
- check_id: C3
  name: Full cited-source access
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002875
  summary: Pacheco original JATS and Figure 5 obtained and read. Stancu 2014/Chen
    et al. 2024 native access ladders did not obtain full text; loaded publisher configuration
    has no active Elsevier key and the TDM probes did not resolve either source. No
    credentials were changed or disclosed.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002875
  summary: Earlier retained-base publication rejection remains unresolved. No full-QC
    or whole-record scientific completion is declared.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Whole generated record and maintained oil_contaminated_soil.yaml overlay
  summary: The exact ontology material is REVIEWED and has four GOLD source paths
    with 7, 96, 7 and 1 ORGANISM assertions. Its current four-edge graph merges solvent
    exposure, community selection, genomic presence, expression, surfactant production
    and hydrocarbon catabolism. The one exact protein example is retained as an identity-bearing
    curation element; scientific review must preserve it while correcting interpretation.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: 8c0072eece6ce06c2c969debf7b163dc5e22b4ea3723ee031e8f5332f6ce139f
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: EXT_ID:31546635 AND SRC:MED, original core JSON; corroborating CBORG Valency
    response
  summary: The PMID cited in the mixed gene/protein description is a pig-retina ischemia
    paper, DOI 10.3390/ijms20194685, PMCID PMC6801515. This positive identity evidence
    establishes a mismatched citation, not a failed-lookup inference.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: 0f628f1777d0faf2b9ea2a6db48df89c5569239b7145c030ba659936c069bd5a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1590/S1517-83822010000300019
  locator: Original PMC3768661 JATS Materials and Methods, Results and Discussion,
    original Figure 5
  summary: Pacheco et al. 2010 used Rhodococcus erythropolis ATCC 4277. The measured
    product was precipitated polysaccharide from cell-free spent medium. Prepared
    oil-contaminated material was washed for 120 minutes; supernatant oil was extracted
    with hexane and measured at 294 nm. The 97/99 percent values concern one-month-aged
    material at 0.9/1.8 g/L product, not biodegradation during a month. The 38 mN/m
    observation belongs to fermentation medium after 35 hours. The figure calls material
    sandy sediments; collection provenance and washing replication are not specified
    in the inspected Methods, and no significance claim is assigned.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: ae8d8dc4d586047a69fd02df1219ea3539d3b61d68a07a7748e4085c4e749b1e
- evidence_id: E4
  kind: authority
  reference: https://rest.uniprot.org/uniprotkb/S5Z076.json
  locator: Original complete UniProtKB JSON, entryVersion 16, sequenceVersion 1
  summary: The exact accession, entry name, otsA1 gene, taxon 1833, IBBPo1 strain
    reference, 151-residue sequence and CRC64 FC5587C204985205 match the existing
    example. The record is unreviewed, protein existence 4, Predicted, with Fragment
    flag and non-terminal residues at both ends. Its citation records nucleotide sequence
    from genomic DNA KF059973/AGT29728.1; it does not validate expression or hydrocarbon-degrading
    enzyme activity.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: ab582a8f45195cd4e61f4e0e3bcf3a633f9a80185d6219188dc058238e166d83
- evidence_id: E5
  kind: authority
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact native source-parent resolution, ontology definitions/subclass rows
    and four maintained identity decisions
  summary: The Clay oil-contaminated path from GOLD.1987807a0b adds GOLD.ceceb38473;
    the Sand path from GOLD.b689001db7 adds ENVO:01000017. Both restrict texture,
    whereas the canonical oil-soil identity only requires elevated oil concentration.
    Independent soil and contaminated-soil parents are supported. The two sand-path
    biosamples and medium-sand triad describe source context, not a universal superclass
    of all oil-contaminated soil.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: 4197d5c62c9758a05592687719a75a7d9c6e18bebaf3cb1f3fa29943c927a03e
- evidence_id: E6
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/25288551/
  locator: Stancu 2014 PMID metadata and abstract via CBORG Valency; no full text
    acquired
  summary: The abstract reports isolation of IBBPo1 from oil-contaminated soil and
    genomic catabolic/transporter/otsA1 gene presence, with solvent-exposure responses
    in culture. It does not establish field selection or dominance of the composite
    community, and genomic presence is not an expression measurement. Detailed Methods
    remain unavailable through the attempted routes.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: d448a6822b2f8daa9925c2a4c515184aac5cc58914f5de62c0561a23114f4079
- evidence_id: E7
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/39191326/
  locator: Chen et al. 2024 PMID metadata and abstract via CBORG Valency; no full
    text acquired
  summary: This is the sophorolipid-modified-biochar soil-remediation study, DOI 10.1016/j.scitotenv.2024.175772.
    Its abstract reports community and gene-pool abundances and positive metabolite
    correlations. Those associations do not identify IBBPo1 expression or direct catalytic
    mediation. No uninspected treatment details or endpoint mechanisms are asserted
    here.
  accessed_at: '2026-12-10T17:53:33Z'
  support: supports
  snapshot_sha256: ad72af0590ef0089a99f942e46e641dd1beec35d26705889b193058e4145276b
assessments:
- assessment_id: A1
  area: identity
  topic: Canonical material and source attestations
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E5
  summary: Keep the exact oil-soil material identity and all four source attestations;
    texture-context superclasses require correction.
- assessment_id: A2
  area: graph
  topic: Evidence placement and causal direction
  outcome: concern
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E2
  - E3
  - E4
  - E6
  - E7
  summary: The current combined chain crosses strain, assay, endpoint and evidence-type
    boundaries. A narrower washing response is supported as a candidate; no private
    replacement graph has yet been applied or validated.
- assessment_id: A3
  area: grounding
  topic: Strictly broader material parents
  outcome: concern
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E5
  summary: Both texture contributions require exact guarded exclusions. Soil and contaminated
    soil remain supported.
- assessment_id: A4
  area: provenance
  topic: Protein identity and source access
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E3
  - E4
  summary: The exact protein example is verified. Original selected evidence has durable
    local registrations, with Drive publication pending; no shared-copy or full-text-coverage
    claim is made.
findings:
- finding_id: F1
  issue_key: habitatmech.oil-soil-unrelated-metagenomics-pmid
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: A pig-retina PMID is cited as soil metagenomics
  description: The mixed gene/protein description cites PMID 31546635 for alkB/nidA/pcaG
    community metagenomic pools. Positive Europe PMC and Valency metadata identify
    an unrelated retinal study. Remove the unsupported citation; do not infer a replacement
    identifier without matching the intended claim.
  target_ids:
  - ENVO:00002875
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Maintained graph, grounding or source-context owner
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2402
- finding_id: F2
  issue_key: habitatmech.oil-soil-mixed-assay-causal-overclaim
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Mixed assay and protein evidence is presented as a causal biodegradation
    chain
  description: The graph promotes isolated-strain genomic presence to expression,
    conflates IBBPo1 with ATCC 4277 product assays, and connects a mixed oxygenase/efflux/trehalose
    node to washing and degradation. Original Pacheco Methods show an extracellular
    polysaccharide product and a 120-minute washing endpoint; the 38 mN/m value belongs
    to fermentation medium. The preserved OtsA1 example is a predicted fragment, not
    demonstrated enzyme activity. Separate the exact isolate/sequence observation
    from an appropriately scoped product-washing response; remove unsupported mediation
    and community selection claims.
  target_ids:
  - ENVO:00002875
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Maintained graph, grounding or source-context owner
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2402
- finding_id: F3
  issue_key: habitatmech.oil-soil-context-texture-parents
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Sand and clay source contexts become universal oil-soil superclasses
  description: Two exact GOLD paths add sand and the minted Clay record as parents
    of the entire canonical oil-soil class. Neither is strictly broader. Add guarded
    exclusions for GOLD.b689001db7 to ENVO:01000017 and GOLD.1987807a0b to GOLD.ceceb38473,
    preserving independent soil/contaminated-soil parents, identities, all source
    paths and counts.
  target_ids:
  - ENVO:00002875
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained graph, grounding or source-context owner
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2402
actions:
- action_id: R1
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:00002875
  description: Repair the maintained graph and two exact source-parent contributions,
    preserve the exact protein example, append history and regenerate.
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_soil.yaml
    role: Maintained graph, grounding or source-context owner
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained graph, grounding or source-context owner
  acceptance_checks:
  - Retain S5Z076, 151 residues and CRC64 FC5587C204985205 with predicted-fragment/genomic
    scope.
  - Remove the unrelated PMID and unsupported expression, enzyme mediation, community
    selection and biodegradation conflations.
  - Preserve Pacheco strain, product, washing duration and aging distinction; do not
    assign unreported replication or significance.
  - Exclude only the two exact context parents; preserve soil/contaminated-soil parents,
    all four source paths, 7/96/7/1 ORGANISM assertions and native status.
  - Append history; inspect a forced canary; pass overlay, strict, evidence, correspondence,
    reproduction and generated-site checks; retain full-publication blockers truthfully.
limitations:
- Whole target read, but this is a partial same-agent scientific review with confirmed
  defects and unavailable required prerequisites.
- The original Pacheco Methods repeatedly use soil while Figure 5 says sandy sediments;
  collection provenance, initial oil loading and washing replicate counts are not
  specified in the inspected text. Any future graph must retain this material qualification.
- Stancu 2014 and Chen et al. 2024 detailed full texts remain unavailable through
  the attempted routes; their abstracts are used only for the stated scope distinctions.
- All selected originals and provider artifacts retain individual durable-import receipts
  with pending Drive publication, not successful shared status.
- The bounded all-state issue searches found only unrelated closed issue 38 and no
  31546635 issue; ignored-inclusive native-review search found no prior bundle for
  the exact target/citation set.
- No maintained oil graph, identity decision or generated record changed in this observation.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2402
```
