# Soil microcosm: definition citation audit

- Review: 20261210T104544Z-soil-microcosm-citation-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T10:44:00Z
- Finished UTC: 2026-12-10T10:45:44Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One confirmed major provenance finding: the two maintained definition references identify unrelated works. Valid soil-microcosm intervention evidence is available; no correction or new graph has yet been applied.

## Scope And Provenance

Whole current generated record, exact maintained decision and definition rows, source path and existing genus read. Assessment covers citation identity and fit of the proposed causal-example habitat.

Selection: Exact soil microcosm owner selected from the frozen soil-priority inventory because it has no graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 583ebc9915e28c32e190fdfc59d96bc7463b16f4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.853ee40b1d | data/habitats/engineered/soil_microcosm.yaml | generated | soil microcosm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current record closed-schema validation | passed | True | habitatmech:GOLD.853ee40b1d | Observed exit 0; one file scanned with no errors. Structural validity does not verify citations. |
| Full offline QC | unavailable | True | habitatmech:GOLD.853ee40b1d | The already-running corpus QC has no terminal result; this partial audit does not assert a pass. |

## Scientific And Domain Assessments

### Controlled soil-containing system

identity: supported. Targets: habitatmech:GOLD.853ee40b1d.

Keep the minted engineered-habitat owner and the strictly broader microcosm genus. An incubation example is compatible with this system scope.

### Definition reference correspondence

provenance: concern. Targets: habitatmech:GOLD.853ee40b1d.

The PMID and DOI resolve to separate wastewater and chicken-cecal works; neither is soil-microcosm definition evidence.

### Available primary experimental support

graph: supported. Targets: habitatmech:GOLD.853ee40b1d.

Offre et al. supplies controlled soil-microcosm treatment and measured nitrogen-pool responses. Their availability does not itself mean a graph has been applied.

## Findings

### F1: Soil-microcosm definition cites unrelated wastewater and chicken-cecal publications

major / open / confirmed; issue key: soil-microcosm-definition-reference-mismatch.

The PMID and DOI in both authoritative rows identify different publications and neither supports the claimed soil-microcosm definition. Replace the maintained citation notes with inspected soil-microcosm literature, preserve the habitat identity and existing immutable history, regenerate and verify the projection.

## Recommended Actions And Acceptance Checks

### R1

Correct citation notes in both maintained rows and add a precisely scoped soil-microcosm graph; regenerate, record history and re-review.

- Replacement reference identifiers match inspected soil experiments.
- The graph distinguishes experimental-system identity, treatment and measured endpoints.
- Required regeneration, history, native checks and final scientific assessment are complete.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Exact GOLD.853ee40b1d row and matching decisions.tsv row; full generated record | supports | The 2026-10-22 definition and item decision cite PMID:28626455 together with DOI:10.3389/fmicb.2017.01070 as soil-microcosm evidence. Both identifiers are projected in generated curation history. The September report and October 11 structured review predate these definition rows; their earlier verdicts do not verify these later references. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/28626455/; Exact CBORG Valency PubMed lookup, checked against PubMed page | refutes | The PMID identifies Puyol and Batstone, Editorial: Resource Recovery from Wastewater by Biological Technologies, DOI:10.3389/fmicb.2017.00998. It is not the cited soil-microcosm study. |
| E3 | https://doi.org/10.3389/fmicb.2017.01070; Publisher title, abstract and methods; independent PubMed identifier match | refutes | The DOI identifies Park et al. 2017 on a yeast-derived feed supplement in chicken-cecal anaerobic cultures, PMID:28659891. The experimental material is chicken cecal slurry, not soil. Its DOI and the maintained PMID identify different, unrelated works. |
| E4 | https://doi.org/10.1111/j.1574-6941.2009.00725.x; Materials and methods pp. 100-101; Results and Fig. 1 p. 102 | supports | Offre et al. 2009 constructed controlled incubations of sieved agricultural soil in serum bottles and measured nitrogen pools under acetylene treatment. Its inspected publisher PDF supports the soil-containing experimental-system definition and a condition-scoped graph; it is PMID:19656195. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Exact Engineered &gt; Artificial ecosystem &gt; Soil microcosm row; PATHS.tsv; ENVO:01000621 ontology row | supports | The source is a soil-containing artificial ecosystem, represented by three collapsed GOLD nodes 5847-5849. The existing microcosm genus is a controlled artificial ecosystem, broader than this soil-specific owner. The proposed graph would represent the system rather than identify the system with soil material. |

## Limits And Additional Notes

- Partial audit; this record and the whole corpus are not marked scientifically completed.
- Existing ontology grounding and ITEM review status are retained without claiming a new exhaustive ontology search.
- Offre and Jia licensed PDFs were acquired through authorized Wiley TDM and registered locally; their last Drive publication receipts were pending.
- Earlier saved reviews concern pre-definition input versions and remain immutable.
- Self-review; full QC remains running.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T104544Z-soil-microcosm-citation-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil microcosm: definition citation audit'
started_at: '2026-12-10T10:44:00Z'
finished_at: '2026-12-10T10:45:44Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate citation and habitat-scope assessment by the agent
    curating the goal; no independent reviewer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'One confirmed major provenance finding: the two maintained definition references
  identify unrelated works. Valid soil-microcosm intervention evidence is available;
  no correction or new graph has yet been applied.'
source:
  git_revision: 583ebc9915e28c32e190fdfc59d96bc7463b16f4
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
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
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: e6e4e00b9674f64560dfb401d50cfc12031ab63861d739818448e2a981775b2a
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
  - path: reports/yaml_record_review/20260925T085756Z-soil_microcosm.md
    sha256: 661b84ba1f4a871910e535bdbe62400437c866b1819949bacb6adbb206692d78
    role: context
  - path: reviews/structured/20261011T182926Z-soil_microcosm/review.yaml
    sha256: 15fe7f154b4ac1c875de7a7c3c3bd3a1a14ff891507185008f942fd065261e18
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.853ee40b1d
  path: data/habitats/engineered/soil_microcosm.yaml
  label: soil microcosm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
scope:
  description: Whole current generated record, exact maintained decision and definition
    rows, source path and existing genus read. Assessment covers citation identity
    and fit of the proposed causal-example habitat.
  selection: Exact soil microcosm owner selected from the frozen soil-priority inventory
    because it has no graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.853ee40b1d
  exclusions:
  - target: Other 3208 records and an exhaustive new ontology search
    reason: Outside this per-record observation.
checks:
- check_id: C1
  name: Current record closed-schema validation
  command: just validate-strict data/habitats/engineered/soil_microcosm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: Observed exit 0; one file scanned with no errors. Structural validity does
    not verify citations.
- check_id: C2
  name: Full offline QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The already-running corpus QC has no terminal result; this partial audit
    does not assert a pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact GOLD.853ee40b1d row and matching decisions.tsv row; full generated
    record
  accessed_at: '2026-12-10T10:45:44Z'
  support: supports
  summary: The 2026-10-22 definition and item decision cite PMID:28626455 together
    with DOI:10.3389/fmicb.2017.01070 as soil-microcosm evidence. Both identifiers
    are projected in generated curation history. The September report and October
    11 structured review predate these definition rows; their earlier verdicts do
    not verify these later references.
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28626455/
  locator: Exact CBORG Valency PubMed lookup, checked against PubMed page
  accessed_at: '2026-12-10T10:45:44Z'
  support: refutes
  summary: 'The PMID identifies Puyol and Batstone, Editorial: Resource Recovery from
    Wastewater by Biological Technologies, DOI:10.3389/fmicb.2017.00998. It is not
    the cited soil-microcosm study.'
  snapshot_sha256: 0f6c3f0436bf67d23dca14b8f4834fc6ba4b59ed830c08a707f552221258df95
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.01070
  locator: Publisher title, abstract and methods; independent PubMed identifier match
  accessed_at: '2026-12-10T10:45:44Z'
  support: refutes
  summary: The DOI identifies Park et al. 2017 on a yeast-derived feed supplement
    in chicken-cecal anaerobic cultures, PMID:28659891. The experimental material
    is chicken cecal slurry, not soil. Its DOI and the maintained PMID identify different,
    unrelated works.
  snapshot_sha256: 0f6c3f0436bf67d23dca14b8f4834fc6ba4b59ed830c08a707f552221258df95
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2009.00725.x
  locator: Materials and methods pp. 100-101; Results and Fig. 1 p. 102
  accessed_at: '2026-12-10T10:45:44Z'
  support: supports
  summary: Offre et al. 2009 constructed controlled incubations of sieved agricultural
    soil in serum bottles and measured nitrogen pools under acetylene treatment. Its
    inspected publisher PDF supports the soil-containing experimental-system definition
    and a condition-scoped graph; it is PMID:19656195.
  snapshot_sha256: e2f445b0c9764a4d746f7127b635c60b321294145c59f31ef3029053bfcdfbf6
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact Engineered > Artificial ecosystem > Soil microcosm row; PATHS.tsv;
    ENVO:01000621 ontology row
  accessed_at: '2026-12-10T10:45:44Z'
  support: supports
  summary: The source is a soil-containing artificial ecosystem, represented by three
    collapsed GOLD nodes 5847-5849. The existing microcosm genus is a controlled artificial
    ecosystem, broader than this soil-specific owner. The proposed graph would represent
    the system rather than identify the system with soil material.
assessments:
- assessment_id: A1
  area: identity
  topic: Controlled soil-containing system
  outcome: supported
  summary: Keep the minted engineered-habitat owner and the strictly broader microcosm
    genus. An incubation example is compatible with this system scope.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E4
  - E5
- assessment_id: A2
  area: provenance
  topic: Definition reference correspondence
  outcome: concern
  summary: The PMID and DOI resolve to separate wastewater and chicken-cecal works;
    neither is soil-microcosm definition evidence.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A3
  area: graph
  topic: Available primary experimental support
  outcome: supported
  summary: Offre et al. supplies controlled soil-microcosm treatment and measured
    nitrogen-pool responses. Their availability does not itself mean a graph has been
    applied.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E4
findings:
- finding_id: F1
  issue_key: soil-microcosm-definition-reference-mismatch
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: Soil-microcosm definition cites unrelated wastewater and chicken-cecal publications
  description: The PMID and DOI in both authoritative rows identify different publications
    and neither supports the claimed soil-microcosm definition. Replace the maintained
    citation notes with inspected soil-microcosm literature, preserve the habitat
    identity and existing immutable history, regenerate and verify the projection.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
actions:
- action_id: R1
  description: Correct citation notes in both maintained rows and add a precisely
    scoped soil-microcosm graph; regenerate, record history and re-review.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source identity and citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Replacement reference identifiers match inspected soil experiments.
  - The graph distinguishes experimental-system identity, treatment and measured endpoints.
  - Required regeneration, history, native checks and final scientific assessment
    are complete.
limitations:
- Partial audit; this record and the whole corpus are not marked scientifically completed.
- Existing ontology grounding and ITEM review status are retained without claiming
  a new exhaustive ontology search.
- Offre and Jia licensed PDFs were acquired through authorized Wiley TDM and registered
  locally; their last Drive publication receipts were pending.
- Earlier saved reviews concern pre-definition input versions and remain immutable.
- Self-review; full QC remains running.
```
