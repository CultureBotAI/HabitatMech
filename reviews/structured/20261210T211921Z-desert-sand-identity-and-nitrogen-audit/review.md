# Desert sand and desert landform: identities, parent roles and nitrogen intervention

- Review: 20261210T211921Z-desert-sand-identity-and-nitrogen-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T21:16:36Z
- Finished UTC: 2026-12-10T21:19:21Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Ground the narrower GOLD sand source to the existing desert-sand identity, retain the distinct desert landform and exclude its context-only biome parent. Two private four-edge graphs represent one laboratory intervention and tracer experiment in Pinto Basin gravelly sand, explicitly without independent replication or exclusive pathway claims. Publication QC and complete source-association reassessment remain incomplete.

## Scope And Provenance

All three declared records and exact contributing GOLD/PREGO concepts, native identity/parent routes, and every proposed causal edge.

Selection: Soil-priority Desert path and its existing exact material and distinct containing-landform counterparts.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base 60f91faf4d00ff653af34c19ce9a4f6406a2b332.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5470920883 | data/habitats/terrestrial/desert__35032b19.yaml | generated | Desert |
| ENVO:00005800 | data/habitats/other/desert_sand.yaml | generated | desert sand |
| ENVO:01001357 | data/habitats/terrestrial/desert.yaml | generated | desert |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Whole current records | passed | True | habitatmech:GOLD.5470920883, ENVO:00005800, ENVO:01001357 | Three whole current records, zero structural errors. |
| Private overlays | passed | True | ENVO:00005800, ENVO:01001357 | Two four-edge candidates validate. All nodes and edges assessed; initial private evidence-source enum corrected before successful validation. |
| Exact ontology labels | passed | True | habitatmech:GOLD.5470920883, ENVO:00005800, ENVO:01001357 | Six OAK labels agree with the committed slice. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.5470920883, ENVO:00005800, ENVO:01001357 | Retained-base publication prerequisite remains blocked. No full-QC or corpus-wide scientific pass. |

## Scientific And Domain Assessments

### Separate material from landform

identity: concern. Targets: habitatmech:GOLD.5470920883, ENVO:00005800, ENVO:01001357.

Merge only the full-path GOLD desert-sand source into ENVO:00005800. Retain ENVO:01001357 separately. A native grounding decision, not a blanket parent exclusion or hand-renaming, corrects the ambiguous-leaf route. Native retirement and post-commit redirects must preserve the old identifier and URL.

### Bounded intervention and tracer conversion

graph: supported. Targets: ENVO:00005800, ENVO:01001357.

Two context edges and two experimental result edges per view preserve the eight-pair, single-site laboratory scope. Chloroform-associated emission reduction supports a sensitive contribution consistent with microbial activity, not an exact microbial fraction. Tracer transfer does not establish every intervening reaction.

### Attestations and microbial assignments

evidence: unknown. Targets: habitatmech:GOLD.5470920883, ENVO:00005800, ENVO:01001357.

Preserve source counts, units, channels, taxon ranks and scores. The source study does not identify responsible soil taxa; its narG/napA assay standards are not protein examples. Underlying GOLD organisms, biosamples and PREGO environmental observations have not been individually reanalyzed.

## Findings

### F1: Desert sand is duplicated and treated as a landform subtype

major / open / confirmed; issue key: gold-5470920883-desert-sand-duplicate-landform-parent.

The GOLD Soil &gt; Sand &gt; Desert path has a minted identity and desert-landform parent although the precise desert-sand ontology identity already exists. The ambiguous-leaf route supplies the false landform parent; a GOLD parent exclusion on this material path would not address that route.

### F2: Desert landform inherits a context-only biome parent

major / open / confirmed; issue key: envo-01001357-desert-landform-biome-parent.

The general GOLD desert path contributes terrestrial biome as a parent of a landform. Its independent ontology surface-landform parent is appropriate.

## Recommended Actions And Acceptance Checks

### A1

Apply item-level identity decisions, exact parent exclusion and two overlays, then regenerate and verify the retirement.

- Append actual native histories and inspect both forced canaries.
- Full seed only with prune: preserve stable slugs, exact source units and taxa, and reduce the population by one duplicate.
- Run affected identity, parent, overlay, write, retirement and source-preservation checks, strict validation, reproduction, ontology and evidence checks.
- Commit the corpus retirement before rebuilding and checking redirect outputs.
- Save applied scientific dispositions and keep publication and source-evidence limits explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__35032b19.yaml; data/habitats/other/desert_sand.yaml; data/habitats/terrestrial/desert.yaml; All three whole records; exact GOLD/PREGO source resolution and committed ontology | supports | GOLD soil/sand/desert is material with 86 ORGANISM assertions; the separate existing desert-sand identity has 50 PREGO TAXON assertions. The general desert path has 62 ORGANISM assertions and denotes the landform. Counts remain separate. |
| E2 | http://purl.obolibrary.org/obo/ENVO_00005800; Exact OAK labels; ontology_terms.tsv and ontology_subclass_edges.tsv | supports | ENVO:00005800 is desert sand, defined as sand which is part of a desert, with sand and astronomical body part parents. ENVO:01001357 is desert, a landform with surface landform parent. Terrestrial biome is a different class; its contribution is from GOLD path context. |
| E3 | https://doi.org/10.1126/sciadv.adj1989; PMID 38055826, original XML Methods, Results, Discussion, Tables 1-2 | supports | Eight site-D samples were split into paired control/chloroform microcosms. Ten-day pretreatment preceded nitrate-tracer wetting, 40 C incubation and repeated gas sampling. Cumulative N2O decreased 59 percent, paired t7=4.14, P=.004; tracer nitrogen appeared in both groups within 25 minutes. |
| E4 | https://doi.org/10.1126/sciadv.adj1989; Original Figure 4 visually inspected; supplementary PDF pages 1-5 read and Table S1 page 4 visually inspected | supports | Pinto Basin site D is explicitly gravelly sand. Figure 4 supports lower control-versus-treatment flux trajectory and tracer enrichment in both treatments. Methods describe isotope correction but the plotted isotope axis retains an asterisk; absolute isotope values are not used. |
| E5 | data/raw/gold_path_biosamples.tsv; data/raw/gold_path_triads.tsv; data/raw/prego_habitats.tsv; data/raw/prego_habitat_taxa.tsv; Biosample rows 135/978; triad rows 1130-1132; PREGO habitat row 224 and all retained taxon rows 7048-7072 | supports | The sand source has 216 separately tallied biosamples and 154 samples across 11 studies in triad aggregates. Broad desert biome, local desert and medium soil describe different roles, not competing exact identities. PREGO environmental_samples channel, score 4, synonyms and 25 ranked taxa are source associations, not experimentally identified denitrifiers. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2417; Issue #2417, full body and OPEN-state readback | supports | Records the duplicate material identity and false landform-to-biome parent, with maintained-owner and regeneration acceptance criteria. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- Private graph candidates do not yet change corpus coverage.
- One site-D soil experiment is reused for two habitat contexts, not two independent replications. It does not describe every desert compartment or all sand material.
- Gravelly sand texture is source-reported; independent particle-size measurements were not reconstructed.
- Eight source samples were split into paired treatment/control aliquots. Chloroform can affect chemistry and did not establish complete sterilization. Do not report 59 percent as a precise microbial fraction.
- Water and nitrate were added together. No isolated moisture effect, exclusive bacterial pathway, N2 production rate, organism identity or protein instance is inferred.
- Field dose gradients, qPCR and natural-abundance incubation are separate experiments. Transcripts do not prove translated enzyme activity or gene necessity.
- Methods and Discussion, original results and tables, Figure 4 and supplementary pages 1-5 were inspected. Remaining supplementary results, cited references and underlying raw measurements were not comprehensively reviewed.
- The Figure 4 isotope axis uses an asterisk despite closed-system correction in Methods; the selected graph uses tracer presence and no absolute isotope values. Natural-abundance incubation duration differs between text and Figure 5 caption, so that experiment is excluded from graph edges.
- Original XML, supplementary PDF, Figure 4 and OAK labels are verified durable library imports, with Drive publication pending, exit 2. Exact Valency metadata are saved privately; its registration has not yet returned a terminal result. No shared status is claimed.
- No preceding target overlay or native review was found by bounded searches including ignored files across curation, reports, reviews and history; inventory entries and an unrelated desert-springs lexical candidate were found.
- Full underlying organism, biosample and PREGO observations were not reanalyzed. Reviewed mapping status, if produced, will mean item-level identity assessment, not experimental confirmation of all taxon associations.
- Earlier publication/tag refusal remains in force without retry. Full native QC remains unavailable.
- Historical input hashes verified at 60f91faf4d00ff653af34c19ce9a4f6406a2b332.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T211921Z-desert-sand-identity-and-nitrogen-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Desert sand and desert landform: identities, parent roles and nitrogen intervention'
started_at: '2026-12-10T21:16:36Z'
finished_at: '2026-12-10T21:19:21Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial assessment by the curation agent, not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Ground the narrower GOLD sand source to the existing desert-sand identity,
  retain the distinct desert landform and exclude its context-only biome parent. Two
  private four-edge graphs represent one laboratory intervention and tracer experiment
  in Pinto Basin gravelly sand, explicitly without independent replication or exclusive
  pathway claims. Publication QC and complete source-association reassessment remain
  incomplete.
source:
  git_revision: 60f91faf4d00ff653af34c19ce9a4f6406a2b332
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 1d6977fd6d9ecc0a6dbe341b6c9fc6db6a5e80110d345716a37b035458b5806a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: cace29dd3a3d8d95b17090f325332444dd3bdf5d582a36fb93cba08c431cec3a
    role: context
  - path: curation/term_requests.tsv
    sha256: bcc54eb61ecbbf475e115540a1a4291ea0121226679464faef0fdc7407b476a6
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: 92cd8d7302ce35e450018d94c3c7ff123d6a2863998d383cb6eefd85bfb53f6b
    role: context
  - path: data/habitats/other/desert_sand.yaml
    sha256: c5f06a64b3518548d9b5ad100869187ef0d24c00bd1d78a72907900ca36d0033
    role: target
  - path: data/habitats/terrestrial/desert.yaml
    sha256: c89c0c53670ad08a4344347d2b09f21cfdcbc72f1023a4e65e32e098c8f3d70e
    role: target
  - path: data/habitats/terrestrial/desert__35032b19.yaml
    sha256: 09652689439a9b0dfb082fd9ab97fcc538d2570755e926f8320ea15f9a671623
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: scripts/build_redirects.py
    sha256: 4b15f3417fe03ae3cc8e884adcbc331281f8ee62999e7520b2761c976a0aa3b7
    role: context
  - path: src/habitatmech/curate/decisions.py
    sha256: f33d3e9dc95bb428e63e640d48d4074cf15e90ea666603fb16fb651d591e3f02
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.5470920883
  path: data/habitats/terrestrial/desert__35032b19.yaml
  label: Desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/RETIRED.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/decisions.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: scripts/build_redirects.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Prospective mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Prospective mechanism overlay
- target_id: ENVO:00005800
  path: data/habitats/other/desert_sand.yaml
  label: desert sand
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/RETIRED.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/decisions.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: scripts/build_redirects.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Prospective mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Prospective mechanism overlay
- target_id: ENVO:01001357
  path: data/habitats/terrestrial/desert.yaml
  label: desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/RETIRED.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/decisions.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: scripts/build_redirects.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Prospective mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Prospective mechanism overlay
scope:
  description: All three declared records and exact contributing GOLD/PREGO concepts,
    native identity/parent routes, and every proposed causal edge.
  selection: Soil-priority Desert path and its existing exact material and distinct
    containing-landform counterparts.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  exclusions:
  - target: Generic ENVO:01000017 sand record
    reason: Read as parent context; its wider multi-source associations and independent
      parent audit are outside this three-record batch.
checks:
- check_id: C1
  name: Whole current records
  command: just validate-strict data/habitats/terrestrial/desert__35032b19.yaml data/habitats/other/desert_sand.yaml
    data/habitats/terrestrial/desert.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  summary: Three whole current records, zero structural errors.
- check_id: C2
  name: Private overlays
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/desert-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005800
  - ENVO:01001357
  summary: Two four-edge candidates validate. All nodes and edges assessed; initial
    private evidence-source enum corrected before successful validation.
- check_id: C3
  name: Exact ontology labels
  command: uv run runoak -i sqlite:obo:envo labels ENVO:00005800 ENVO:01000017 ENVO:01000813
    ENVO:01001357 ENVO:00000446 ENVO:01001884 -O json
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  summary: Six OAK labels agree with the committed slice.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  summary: Retained-base publication prerequisite remains blocked. No full-QC or corpus-wide
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__35032b19.yaml; data/habitats/other/desert_sand.yaml;
    data/habitats/terrestrial/desert.yaml
  locator: All three whole records; exact GOLD/PREGO source resolution and committed
    ontology
  summary: GOLD soil/sand/desert is material with 86 ORGANISM assertions; the separate
    existing desert-sand identity has 50 PREGO TAXON assertions. The general desert
    path has 62 ORGANISM assertions and denotes the landform. Counts remain separate.
  accessed_at: '2026-12-10T21:19:21Z'
  support: supports
  snapshot_sha256: fd3b78ec6c36cce4309f21c3cde411d5d04155bf6ae4b9184f9b863b31cf7648
- evidence_id: E2
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00005800
  locator: Exact OAK labels; ontology_terms.tsv and ontology_subclass_edges.tsv
  summary: ENVO:00005800 is desert sand, defined as sand which is part of a desert,
    with sand and astronomical body part parents. ENVO:01001357 is desert, a landform
    with surface landform parent. Terrestrial biome is a different class; its contribution
    is from GOLD path context.
  accessed_at: '2026-12-10T21:19:21Z'
  support: supports
  snapshot_sha256: fb943e62479ecf75094c7d605b24ef7a4aa9d4898b911bcfe936a16e3c5af829
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.adj1989
  locator: PMID 38055826, original XML Methods, Results, Discussion, Tables 1-2
  summary: Eight site-D samples were split into paired control/chloroform microcosms.
    Ten-day pretreatment preceded nitrate-tracer wetting, 40 C incubation and repeated
    gas sampling. Cumulative N2O decreased 59 percent, paired t7=4.14, P=.004; tracer
    nitrogen appeared in both groups within 25 minutes.
  accessed_at: '2026-12-10T21:19:21Z'
  support: supports
  snapshot_sha256: 76af19bc4538c80c52b68cf4706423ed145b498ca0de531a0a2bf7e519d85862
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1126/sciadv.adj1989
  locator: Original Figure 4 visually inspected; supplementary PDF pages 1-5 read
    and Table S1 page 4 visually inspected
  summary: Pinto Basin site D is explicitly gravelly sand. Figure 4 supports lower
    control-versus-treatment flux trajectory and tracer enrichment in both treatments.
    Methods describe isotope correction but the plotted isotope axis retains an asterisk;
    absolute isotope values are not used.
  accessed_at: '2026-12-10T21:19:21Z'
  support: supports
  snapshot_sha256: 804f6fa42bd98fad9fd8cb449958851155a203166ff7a9879d106549464f6cb4
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_path_biosamples.tsv; data/raw/gold_path_triads.tsv; data/raw/prego_habitats.tsv;
    data/raw/prego_habitat_taxa.tsv
  locator: Biosample rows 135/978; triad rows 1130-1132; PREGO habitat row 224 and
    all retained taxon rows 7048-7072
  summary: The sand source has 216 separately tallied biosamples and 154 samples across
    11 studies in triad aggregates. Broad desert biome, local desert and medium soil
    describe different roles, not competing exact identities. PREGO environmental_samples
    channel, score 4, synonyms and 25 ranked taxa are source associations, not experimentally
    identified denitrifiers.
  accessed_at: '2026-12-10T21:19:21Z'
  support: supports
  snapshot_sha256: fd3b78ec6c36cce4309f21c3cde411d5d04155bf6ae4b9184f9b863b31cf7648
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2417
  locator: 'Issue #2417, full body and OPEN-state readback'
  summary: Records the duplicate material identity and false landform-to-biome parent,
    with maintained-owner and regeneration acceptance criteria.
  accessed_at: '2026-12-10T21:19:21Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Separate material from landform
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: Merge only the full-path GOLD desert-sand source into ENVO:00005800. Retain
    ENVO:01001357 separately. A native grounding decision, not a blanket parent exclusion
    or hand-renaming, corrects the ambiguous-leaf route. Native retirement and post-commit
    redirects must preserve the old identifier and URL.
- assessment_id: A2
  area: graph
  topic: Bounded intervention and tracer conversion
  outcome: supported
  target_ids:
  - ENVO:00005800
  - ENVO:01001357
  evidence_ids:
  - E3
  - E4
  summary: Two context edges and two experimental result edges per view preserve the
    eight-pair, single-site laboratory scope. Chloroform-associated emission reduction
    supports a sensitive contribution consistent with microbial activity, not an exact
    microbial fraction. Tracer transfer does not establish every intervening reaction.
- assessment_id: A3
  area: evidence
  topic: Attestations and microbial assignments
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  evidence_ids:
  - E1
  - E3
  - E5
  summary: Preserve source counts, units, channels, taxon ranks and scores. The source
    study does not identify responsible soil taxa; its narG/napA assay standards are
    not protein examples. Underlying GOLD organisms, biosamples and PREGO environmental
    observations have not been individually reanalyzed.
findings:
- finding_id: F1
  issue_key: gold-5470920883-desert-sand-duplicate-landform-parent
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Desert sand is duplicated and treated as a landform subtype
  description: The GOLD Soil > Sand > Desert path has a minted identity and desert-landform
    parent although the precise desert-sand ontology identity already exists. The
    ambiguous-leaf route supplies the false landform parent; a GOLD parent exclusion
    on this material path would not address that route.
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  field_paths:
  - identifier
  - parent_habitats
  - source_attestations
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item-level GOLD grounding and PREGO mapping review
  rule_id: 'docs/CURATION.md: exact identity and strictly broader parent'
  native_severity: major
  normalization_reason: A material is not a subtype of its containing landform; an
    existing exact material identity should absorb the duplicate source.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2417
- finding_id: F2
  issue_key: envo-01001357-desert-landform-biome-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Desert landform inherits a context-only biome parent
  description: The general GOLD desert path contributes terrestrial biome as a parent
    of a landform. Its independent ontology surface-landform parent is appropriate.
  target_ids:
  - ENVO:01001357
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-path contribution
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: Biome context is not an is-a superclass of the landform.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2417
actions:
- action_id: A1
  description: Apply item-level identity decisions, exact parent exclusion and two
    overlays, then regenerate and verify the retirement.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.5470920883
  - ENVO:00005800
  - ENVO:01001357
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained curation surface
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained curation surface
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Maintained curation surface
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Maintained curation surface
  generator: src/habitatmech/seed.py; scripts/build_redirects.py; scripts/render_pages.py
  acceptance_checks:
  - Append actual native histories and inspect both forced canaries.
  - 'Full seed only with prune: preserve stable slugs, exact source units and taxa,
    and reduce the population by one duplicate.'
  - Run affected identity, parent, overlay, write, retirement and source-preservation
    checks, strict validation, reproduction, ontology and evidence checks.
  - Commit the corpus retirement before rebuilding and checking redirect outputs.
  - Save applied scientific dispositions and keep publication and source-evidence
    limits explicit.
limitations:
- Same-agent review, not independent peer review.
- Private graph candidates do not yet change corpus coverage.
- One site-D soil experiment is reused for two habitat contexts, not two independent
  replications. It does not describe every desert compartment or all sand material.
- Gravelly sand texture is source-reported; independent particle-size measurements
  were not reconstructed.
- Eight source samples were split into paired treatment/control aliquots. Chloroform
  can affect chemistry and did not establish complete sterilization. Do not report
  59 percent as a precise microbial fraction.
- Water and nitrate were added together. No isolated moisture effect, exclusive bacterial
  pathway, N2 production rate, organism identity or protein instance is inferred.
- Field dose gradients, qPCR and natural-abundance incubation are separate experiments.
  Transcripts do not prove translated enzyme activity or gene necessity.
- Methods and Discussion, original results and tables, Figure 4 and supplementary
  pages 1-5 were inspected. Remaining supplementary results, cited references and
  underlying raw measurements were not comprehensively reviewed.
- The Figure 4 isotope axis uses an asterisk despite closed-system correction in Methods;
  the selected graph uses tracer presence and no absolute isotope values. Natural-abundance
  incubation duration differs between text and Figure 5 caption, so that experiment
  is excluded from graph edges.
- Original XML, supplementary PDF, Figure 4 and OAK labels are verified durable library
  imports, with Drive publication pending, exit 2. Exact Valency metadata are saved
  privately; its registration has not yet returned a terminal result. No shared status
  is claimed.
- No preceding target overlay or native review was found by bounded searches including
  ignored files across curation, reports, reviews and history; inventory entries and
  an unrelated desert-springs lexical candidate were found.
- Full underlying organism, biosample and PREGO observations were not reanalyzed.
  Reviewed mapping status, if produced, will mean item-level identity assessment,
  not experimental confirmation of all taxon associations.
- Earlier publication/tag refusal remains in force without retry. Full native QC remains
  unavailable.
- Historical input hashes verified at 60f91faf4d00ff653af34c19ce9a4f6406a2b332.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2417
```
