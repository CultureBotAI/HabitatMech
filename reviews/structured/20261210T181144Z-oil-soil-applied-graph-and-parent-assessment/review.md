# Oil-contaminated soil: separated observations, washing response and corrected parents

- Review: 20261210T181144Z-oil-soil-applied-graph-and-parent-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T17:56:54Z
- Finished UTC: 2026-12-10T18:11:44Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The three predecessor scientific findings are locally resolved. The applied graph content separates verified isolate/genomic context from a scoped washing response, preserves the exact protein fragment and removes two context-only parents. Full publication QC remains unavailable.

## Scope And Provenance

Complete applied oil-soil correction, original protein example and all target source assertions.

Selection: Exact single target of issue #2402 and its predecessor native audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a70ea23bd5549f0fe65bd60f6706830e18fbab65.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002875 | data/habitats/terrestrial/oil_contaminated_soil.yaml | generated | oil contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Regeneration and affected validation | passed | True | ENVO:00002875 | Forced canary and exact full 3210-record reproduction, strict target validation, all 158 overlays/172 graphs, 1035 history records, final ontology/evidence gates, regression repairs, lint, curation floor, complete semantic map and native generated-site check passed. Initial failed attempts are retained in the private receipts and resolved as documented. The initial affected suite passed 88 tests and failed three: two stale oil expectations were corrected, and a parent-isolation test observed the oil edit between corpus builds. The stable rerun passed all three; both rendering regressions also passed. The initial NCBITaxon primary-grounding error was resolved by using the species xref on the strain node, without changing the correspondence configuration. |
| Complete publication QC | unavailable | True | ENVO:00002875 | The earlier retained-base publication rejection remains unresolved. Full QC is not claimed passed; detailed Stancu/Chen full texts remain unavailable and are not used for new uninspected claims. |
| regression-rerun-final | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 f0422910e9450558d6a31d5e4cadd89d0379d79250636314b61a379d118a97b9. |
| history-final | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 4355ecd4e980124745453a35c5d0103b1810fab04cb10cf3b3c4e4473727fd1f. |
| overlays-final | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 d9897e804d219cbf7409c70d47fc8ebfc1b9171ea6d08daef2170ab31651a0a3. |
| lint | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 640df1f219c146e20d5c6d728ebae0ddba4470762f9a73dc6604c926597bc666. |
| evidence | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 e276a7a46cb40cea3d6c6b5268b390c1ac4a10d6a5662eab17ca064b6a23f1b9. |
| rendering-tests | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 1b69ecbb245749d5bb66cf7dace2b87f71d7a2b122b0823e25f5dcc67983132f. |
| generated-site | passed | True | ENVO:00002875 | Terminal exit 0 verified; command log SHA256 37243827c0ef25bd80df6ff86f36b48c9256437d3de72a9488dcf3de469dee28. |

## Scientific And Domain Assessments

### Evidence placement and assay scope

graph: supported. Targets: ENVO:00002875.

The revised graphs avoid cross-strain and genomic-to-expression conflation. The washing contrast is descriptive because replication and significance were not specified; measured oil recovery is not asserted to be biodegradation.

### Material parent scope and strain identity

grounding: supported. Targets: ENVO:00002875.

The two texture contexts are not universal superclasses and were removed through exact source guards. Strain IBBPo1 references its species without claiming strain/species identity; the exact protein taxon is preserved.

### Scientific and publication boundaries

completeness: unknown. Targets: ENVO:00002875.

The selected current graph claims are supported. Full publication QC and exhaustive ecological mechanisms remain incomplete.

## Findings

### F1: A pig-retina PMID is cited as soil metagenomics

major / resolved / confirmed; issue key: habitatmech.oil-soil-unrelated-metagenomics-pmid.

Predecessor finding: The mixed gene/protein description cites PMID 31546635 for alkB/nidA/pcaG community metagenomic pools. Positive Europe PMC and Valency metadata identify an unrelated retinal study. Remove the unsupported citation; do not infer a replacement identifier without matching the intended claim.

Disposition: The unrelated PMID is removed from current scientific graph content; no guessed replacement is inserted. Historical audit text remains append-only. Native regeneration and affected checks passed. This local resolution does not close issue #2402 or waive publication prerequisites.

### F2: Mixed assay and protein evidence is presented as a causal biodegradation chain

major / resolved / confirmed; issue key: habitatmech.oil-soil-mixed-assay-causal-overclaim.

Predecessor finding: The graph promotes isolated-strain genomic presence to expression, conflates IBBPo1 with ATCC 4277 product assays, and connects a mixed oxygenase/efflux/trehalose node to washing and degradation. Original Pacheco Methods show an extracellular polysaccharide product and a 120-minute washing endpoint; the 38 mN/m value belongs to fermentation medium. The preserved OtsA1 example is a predicted fragment, not demonstrated enzyme activity. Separate the exact isolate/sequence observation from an appropriately scoped product-washing response; remove unsupported mediation and community selection claims.

Disposition: The mixed causal chain is retired with stable-ID history. IBBPo1 genomic observations and the distinct ATCC 4277 washing experiment are separated, with predicted-fragment scope and no expression, catalytic, community-selection or biodegradation inference. Native regeneration and affected checks passed. This local resolution does not close issue #2402 or waive publication prerequisites.

### F3: Sand and clay source contexts become universal oil-soil superclasses

major / resolved / confirmed; issue key: habitatmech.oil-soil-context-texture-parents.

Predecessor finding: Two exact GOLD paths add sand and the minted Clay record as parents of the entire canonical oil-soil class. Neither is strictly broader. Add guarded exclusions for GOLD.b689001db7 to ENVO:01000017 and GOLD.1987807a0b to GOLD.ceceb38473, preserving independent soil/contaminated-soil parents, identities, all source paths and counts.

Disposition: Exactly the guarded Sand and Clay source contributions are excluded. Independent soil/contaminated-soil parents, all attestations, identity and native status are preserved. Native regeneration and affected checks passed. This local resolution does not close issue #2402 or waive publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_soil.yaml; Complete forced canary, maintained overlay, two exact parent-exclusion rows, native history and generated site | supports | Both graphs and all four edges were inspected after regeneration. The isolate is represented at strain scope with a species xref; S5Z076 retains its eight exact identity fields, 151 residues and CRC64 FC5587C204985205. Only graph content, two context parents and derived history changed. All four source paths, 7/96/7/1 ORGANISM assertions and EXACT/REVIEWED status are preserved. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/search; EXT_ID:31546635 AND SRC:MED, original core JSON; corroborating CBORG Valency response | supports | The PMID cited in the mixed gene/protein description is a pig-retina ischemia paper, DOI 10.3390/ijms20194685, PMCID PMC6801515. This positive identity evidence establishes a mismatched citation, not a failed-lookup inference. |
| E3 | https://doi.org/10.1590/S1517-83822010000300019; Original PMC3768661 JATS Materials and Methods, Results and Discussion, original Figure 5 | supports | Pacheco et al. 2010 used Rhodococcus erythropolis ATCC 4277. The measured product was precipitated polysaccharide from cell-free spent medium. Prepared oil-contaminated material was washed for 120 minutes; supernatant oil was extracted with hexane and measured at 294 nm. The 97/99 percent values concern one-month-aged material at 0.9/1.8 g/L product, not biodegradation during a month. The 38 mN/m observation belongs to fermentation medium after 35 hours. The figure calls material sandy sediments; collection provenance and washing replication are not specified in the inspected Methods, and no significance claim is assigned. |
| E4 | https://rest.uniprot.org/uniprotkb/S5Z076.json; Original complete UniProtKB JSON, entryVersion 16, sequenceVersion 1 | supports | The exact accession, entry name, otsA1 gene, taxon 1833, IBBPo1 strain reference, 151-residue sequence and CRC64 FC5587C204985205 match the existing example. The record is unreviewed, protein existence 4, Predicted, with Fragment flag and non-terminal residues at both ends. Its citation records nucleotide sequence from genomic DNA KF059973/AGT29728.1; it does not validate expression or hydrocarbon-degrading enzyme activity. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Exact native source-parent resolution, ontology definitions/subclass rows and four maintained identity decisions | supports | At the predecessor observation: The Clay oil-contaminated path from GOLD.1987807a0b adds GOLD.ceceb38473; the Sand path from GOLD.b689001db7 adds ENVO:01000017. Both restrict texture, whereas the canonical oil-soil identity only requires elevated oil concentration. Independent soil and contaminated-soil parents are supported. The two sand-path biosamples and medium-sand triad describe source context, not a universal superclass of all oil-contaminated soil. |
| E6 | https://pubmed.ncbi.nlm.nih.gov/25288551/; Stancu 2014 PMID metadata and abstract via CBORG Valency; no full text acquired | supports | The abstract reports isolation of IBBPo1 from oil-contaminated soil and genomic catabolic/transporter/otsA1 gene presence, with solvent-exposure responses in culture. It does not establish field selection or dominance of the composite community, and genomic presence is not an expression measurement. Detailed Methods remain unavailable through the attempted routes. |
| E7 | https://pubmed.ncbi.nlm.nih.gov/39191326/; Chen et al. 2024 PMID metadata and abstract via CBORG Valency; no full text acquired | supports | This is the sophorolipid-modified-biochar soil-remediation study, DOI 10.1016/j.scitotenv.2024.175772. Its abstract reports community and gene-pool abundances and positive metabolite correlations. Those associations do not identify IBBPo1 expression or direct catalytic mediation. No uninspected treatment details or endpoint mechanisms are asserted here. |

## Limits And Additional Notes

- Same-agent scientific assessment, not independent peer review.
- Pacheco Methods use soil while Figure 5 says sandy sediments; field provenance, initial oil loading, washing replication and significance are not inferred.
- The exact S5Z076 record is a predicted fragment. Detailed Stancu 2014 and Chen 2024 full texts remain unavailable; no full-text claim is fabricated.
- Selected source originals retain individual durable-import receipts with Drive publication pending; no blanket shared-copy claim is made.
- Issue #2402 remains open. Resolution is local and append-only; full publication validation remains blocked by the prior retained-base prerequisite.
- Working-tree hashes attest exact inspected bytes before committing this new assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T181144Z-oil-soil-applied-graph-and-parent-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oil-contaminated soil: separated observations, washing response and corrected
  parents'
started_at: '2026-12-10T17:56:54Z'
finished_at: '2026-12-10T18:11:44Z'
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
summary: The three predecessor scientific findings are locally resolved. The applied
  graph content separates verified isolate/genomic context from a scoped washing response,
  preserves the exact protein fragment and removes two context-only parents. Full
  publication QC remains unavailable.
source:
  git_revision: a70ea23bd5549f0fe65bd60f6706830e18fbab65
  state: working_tree
  inputs:
  - path: curation/causal_graphs/oil_contaminated_soil.yaml
    sha256: 87e8daad8e3114291e4b59504d0c0741b6134b8f31e9e9dbbdd36be6096f8677
    role: context
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: e05318a5759f0a392d74894bbad3ba44361c58875951467cb12dd343a12de09c
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/oil_contaminated_soil.yaml
    sha256: cddb99d33d542836b2bd472779085348c39d78f0bafe5f31fa3ecb75316ebaaf
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
  - path: tests/test_stage2_causal_graph_curation.py
    sha256: 749148c48954db8c3114c862a98befc9d9b535c951c842ccf4f232a2711dd066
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
  description: Complete applied oil-soil correction, original protein example and
    all target source assertions.
  selection: 'Exact single target of issue #2402 and its predecessor native audit.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002875
  exclusions:
  - target: Exhaustive hydrocarbon catabolism and uninspected full-text detail
    reason: The graphs retain only directly inspected experimental or abstract/database-supported
      observations.
checks:
- check_id: C1
  name: Regeneration and affected validation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: 'Forced canary and exact full 3210-record reproduction, strict target validation,
    all 158 overlays/172 graphs, 1035 history records, final ontology/evidence gates,
    regression repairs, lint, curation floor, complete semantic map and native generated-site
    check passed. Initial failed attempts are retained in the private receipts and
    resolved as documented. The initial affected suite passed 88 tests and failed
    three: two stale oil expectations were corrected, and a parent-isolation test
    observed the oil edit between corpus builds. The stable rerun passed all three;
    both rendering regressions also passed. The initial NCBITaxon primary-grounding
    error was resolved by using the species xref on the strain node, without changing
    the correspondence configuration.'
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002875
  summary: The earlier retained-base publication rejection remains unresolved. Full
    QC is not claimed passed; detailed Stancu/Chen full texts remain unavailable and
    are not used for new uninspected claims.
- check_id: C3
  name: regression-rerun-final
  command: uv run pytest -q tests/test_stage2_causal_graph_curation.py::test_cycle5_stage2_ten_new_causal_graph_overlays_are_present_and_grounded
    tests/test_stage2_causal_graph_curation.py::test_cycle5_stage3_protein_examples_and_source_limited_notes_are_present
    'tests/test_gold_parent_exclusions.py::test_metal_exclusions_change_only_target_context_parent_and_audit[habitatmech:GOLD.2082ed6ba7-habitatmech:GOLD.2082ed6ba7-Engineered
    > Built environment > City > Subway > Metal surface-habitatmech:GOLD.961229841c-None]'
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 f0422910e9450558d6a31d5e4cadd89d0379d79250636314b61a379d118a97b9.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 4355ecd4e980124745453a35c5d0103b1810fab04cb10cf3b3c4e4473727fd1f.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 d9897e804d219cbf7409c70d47fc8ebfc1b9171ea6d08daef2170ab31651a0a3.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 640df1f219c146e20d5c6d728ebae0ddba4470762f9a73dc6604c926597bc666.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/oil-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 e276a7a46cb40cea3d6c6b5268b390c1ac4a10d6a5662eab17ca064b6a23f1b9.
- check_id: C10
  name: rendering-tests
  command: uv run pytest -q tests/test_render_pages.py::test_record_pages_render_curated_causal_graphs
    tests/test_render_pages.py::test_protein_examples_render_on_causal_graph_pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 1b69ecbb245749d5bb66cf7dace2b87f71d7a2b122b0823e25f5dcc67983132f.
- check_id: C11
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002875
  summary: Terminal exit 0 verified; command log SHA256 37243827c0ef25bd80df6ff86f36b48c9256437d3de72a9488dcf3de469dee28.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_soil.yaml
  locator: Complete forced canary, maintained overlay, two exact parent-exclusion
    rows, native history and generated site
  summary: Both graphs and all four edges were inspected after regeneration. The isolate
    is represented at strain scope with a species xref; S5Z076 retains its eight exact
    identity fields, 151 residues and CRC64 FC5587C204985205. Only graph content,
    two context parents and derived history changed. All four source paths, 7/96/7/1
    ORGANISM assertions and EXACT/REVIEWED status are preserved.
  accessed_at: '2026-12-10T18:11:44Z'
  support: supports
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
  summary: 'At the predecessor observation: The Clay oil-contaminated path from GOLD.1987807a0b
    adds GOLD.ceceb38473; the Sand path from GOLD.b689001db7 adds ENVO:01000017. Both
    restrict texture, whereas the canonical oil-soil identity only requires elevated
    oil concentration. Independent soil and contaminated-soil parents are supported.
    The two sand-path biosamples and medium-sand triad describe source context, not
    a universal superclass of all oil-contaminated soil.'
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
  area: graph
  topic: Evidence placement and assay scope
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - E7
  summary: The revised graphs avoid cross-strain and genomic-to-expression conflation.
    The washing contrast is descriptive because replication and significance were
    not specified; measured oil recovery is not asserted to be biodegradation.
- assessment_id: A2
  area: grounding
  topic: Material parent scope and strain identity
  outcome: supported
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The two texture contexts are not universal superclasses and were removed
    through exact source guards. Strain IBBPo1 references its species without claiming
    strain/species identity; the exact protein taxon is preserved.
- assessment_id: A3
  area: completeness
  topic: Scientific and publication boundaries
  outcome: unknown
  target_ids:
  - ENVO:00002875
  evidence_ids:
  - E1
  summary: The selected current graph claims are supported. Full publication QC and
    exhaustive ecological mechanisms remain incomplete.
findings:
- finding_id: F1
  issue_key: habitatmech.oil-soil-unrelated-metagenomics-pmid
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: A pig-retina PMID is cited as soil metagenomics
  description: 'Predecessor finding: The mixed gene/protein description cites PMID
    31546635 for alkB/nidA/pcaG community metagenomic pools. Positive Europe PMC and
    Valency metadata identify an unrelated retinal study. Remove the unsupported citation;
    do not infer a replacement identifier without matching the intended claim.'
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T175333Z-oil-soil-causal-and-parent-audit
    finding_id: F1
  disposition_reason: 'The unrelated PMID is removed from current scientific graph
    content; no guessed replacement is inserted. Historical audit text remains append-only.
    Native regeneration and affected checks passed. This local resolution does not
    close issue #2402 or waive publication prerequisites.'
- finding_id: F2
  issue_key: habitatmech.oil-soil-mixed-assay-causal-overclaim
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Mixed assay and protein evidence is presented as a causal biodegradation
    chain
  description: 'Predecessor finding: The graph promotes isolated-strain genomic presence
    to expression, conflates IBBPo1 with ATCC 4277 product assays, and connects a
    mixed oxygenase/efflux/trehalose node to washing and degradation. Original Pacheco
    Methods show an extracellular polysaccharide product and a 120-minute washing
    endpoint; the 38 mN/m value belongs to fermentation medium. The preserved OtsA1
    example is a predicted fragment, not demonstrated enzyme activity. Separate the
    exact isolate/sequence observation from an appropriately scoped product-washing
    response; remove unsupported mediation and community selection claims.'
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T175333Z-oil-soil-causal-and-parent-audit
    finding_id: F2
  disposition_reason: 'The mixed causal chain is retired with stable-ID history. IBBPo1
    genomic observations and the distinct ATCC 4277 washing experiment are separated,
    with predicted-fragment scope and no expression, catalytic, community-selection
    or biodegradation inference. Native regeneration and affected checks passed. This
    local resolution does not close issue #2402 or waive publication prerequisites.'
- finding_id: F3
  issue_key: habitatmech.oil-soil-context-texture-parents
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Sand and clay source contexts become universal oil-soil superclasses
  description: 'Predecessor finding: Two exact GOLD paths add sand and the minted
    Clay record as parents of the entire canonical oil-soil class. Neither is strictly
    broader. Add guarded exclusions for GOLD.b689001db7 to ENVO:01000017 and GOLD.1987807a0b
    to GOLD.ceceb38473, preserving independent soil/contaminated-soil parents, identities,
    all source paths and counts.'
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T175333Z-oil-soil-causal-and-parent-audit
    finding_id: F3
  disposition_reason: 'Exactly the guarded Sand and Clay source contributions are
    excluded. Independent soil/contaminated-soil parents, all attestations, identity
    and native status are preserved. Native regeneration and affected checks passed.
    This local resolution does not close issue #2402 or waive publication prerequisites.'
actions: []
limitations:
- Same-agent scientific assessment, not independent peer review.
- Pacheco Methods use soil while Figure 5 says sandy sediments; field provenance,
  initial oil loading, washing replication and significance are not inferred.
- The exact S5Z076 record is a predicted fragment. Detailed Stancu 2014 and Chen 2024
  full texts remain unavailable; no full-text claim is fabricated.
- Selected source originals retain individual durable-import receipts with Drive publication
  pending; no blanket shared-copy claim is made.
- 'Issue #2402 remains open. Resolution is local and append-only; full publication
  validation remains blocked by the prior retained-base prerequisite.'
- Working-tree hashes attest exact inspected bytes before committing this new assessment.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2402
```
