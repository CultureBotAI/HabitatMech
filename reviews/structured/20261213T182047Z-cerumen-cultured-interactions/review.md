# Stingless bee cerumen: controlled fungal culture responses

- Review: 20261213T182047Z-cerumen-cultured-interactions
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T18:03:23.661174Z
- Finished UTC: 2026-12-13T18:20:47.482081Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The cerumen material identity and broader environmental-material parent are retained. A private seven-node, six-edge graph represents three controlled laboratory responses involving cerumen isolates. It awaits maintained application and acceptance.

## Scope And Provenance

One cerumen material record and three culture assays from Paludo et al.2019.

Selection: habitatmech:GOLD.a3c5e2adba from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a3c5e2adba | data/habitats/terrestrial/beehive_cerumen.yaml | generated | stingless bee cerumen |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict-v2 | passed | True | habitatmech:GOLD.a3c5e2adba | Actual private validation; log SHA256 9e7f57ed9ebe260d5e8cd126d499fc8cd9ff7462d94835d0cfaa97ad729101ba. |
| overlay-v2 | passed | True | habitatmech:GOLD.a3c5e2adba | Actual private validation; log SHA256 6f1b624be2ad0c91eb5e2acb87b3fedbf0cff96085a4b9ecde2e307630e8e6c4. |
| projection-strict-v2 | passed | True | habitatmech:GOLD.a3c5e2adba | Actual private validation; log SHA256 bb29abdf94a4c32539d125b20677552a0d7b3e4d0b225a21787d98543d58b912. |
| Complete-corpus private isolation | passed | True | habitatmech:GOLD.a3c5e2adba | Only the target causal_graphs field changes. All 3217 other complete concepts remain unchanged; no input-table row was edited. |
| Maintained application and acceptance | unavailable | True | habitatmech:GOLD.a3c5e2adba | The live QC concerns the preceding fixed commit. This proposal still requires an actual graph event, native history, forced canary, full generation, rendered products and fresh QC. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.a3c5e2adba | Frozen ontology labels were inspected. No new ontology grounding is proposed; current applied product validation remains part of acceptance. |

## Scientific And Domain Assessments

### Wax/resin material distinct from earwax and nest structure

identity: supported. Targets: habitatmech:GOLD.a3c5e2adba.

Retain the native material identity, broad genus, source synonym and minted identifier. Source samples corroborate the stingless-bee reading without identifying S. depilis.

### Strictly broader material genus and derived status

grounding: supported. Targets: habitatmech:GOLD.a3c5e2adba.

ENVO:00010483 environmental material is broader. REPLACE excludes the containing nest; ingredient and earwax terms are not exact identities. The single ITEM decision derives REVIEWED while identity remains UNGROUNDED.

### Separate whole-treatment culture responses

graph: supported. Targets: habitatmech:GOLD.a3c5e2adba.

Three independently described assays have distinct treatment and outcome nodes. Context links are explicit; no pigment-to-death or exclusive molecular-mediator chain is constructed.

### Culture, endpoint and organism limits

evidence: supported. Targets: habitatmech:GOLD.a3c5e2adba.

Brazilian isolates remain a scoped example. CFU does not increase; selected size/pigmentation readouts are qualitative. Viability is an authors-reported culture result without a numerical survival fraction or detailed replicate series.

### Attestation units and optional fields

provenance: supported. Targets: habitatmech:GOLD.a3c5e2adba.

The frozen vocabulary attestation, separate BioSample count and triad roles remain distinct. No parent PREGO taxa, model assay strains, chemical MICs or clinical C. albicans identity become native habitat parameters or characteristic taxa.

### Graph remains a private proposal

completeness: concern. Targets: habitatmech:GOLD.a3c5e2adba.

One bounded graph gap remains until application, actual history, generated products, canonical review and fresh acceptance checks are complete. No whole-habitat mechanism completeness is claimed.

## Findings

### F1: Supported cerumen-isolate graph is not maintained

minor / open / confirmed; issue key: cerumen-controlled-culture-graph-missing.

Three inspected laboratory responses involving cerumen isolates remain only a private proposal. The maintained record has no causal graph.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded cerumen-isolate culture graph after preceding batch acceptance.

- After the fixed cohort is repaired and accepted, refresh the exact source and review heads, retain the approved provenance tag and save this native partial assessment.
- Add only the reviewed cerumen overlay. Preserve all decision/definition rows, native identity, parent, category, source counts and derived status.
- Append one actual graph event and one native CREATE history for the overlay, reporting actual access and check outcomes.
- Validate all overlays, force and read the complete native canary, regenerate the corpus and rendered products, and inspect the complete resulting diff.
- Pass evidence, current ontology-label, reproduction and fresh full QC checks; retain the three separate assays and stated limitations.
- Save an applied follow-up against the committed result before resolving F1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/beehive_cerumen.yaml; Whole maintained record | supports | The record denotes a wax/resin material under environmental material, with one GOLD attestation and no causal graph. It has no native parameter or characteristic-taxon assertions. |
| E2 | https://gold.jgi.doe.gov/download?mode=site_excel; BioSamples Gb0315446/Gb0315447/Gb0315448; path7299; EMP500 Gs0154244 | supports | All three source-linked names describe stingless-bee cerumen from La Selva, Costa Rica; they identify no bee species. Six projects refer to three BioSamples. This is identity evidence, not a raw count refresh. |
| E3 | .temp/soil-causal-20261210/cerumen-private/exact-context.json; Decision1686; term request74; PATHS2503; path1618; BioSample lookup843; triads890-892; frozen study3938 recorded separately | supports | The ITEM decision and REPLACE definition derive the existing status and genus. Earwax is a homonym, wax/resin are ingredients, and the containing nest is not a broader material class. Preserve frozen counts, triad roles and short decision-row shape. |
| E4 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0219696; Complete main Introduction, Results/Discussion and Methods; original Figure 1 and Figure 2 inspection derivative | supports | Two strains were isolated from brood-cell cerumen. Separated conditioned headspace affected visible colony size; agar co-culture affected pigmentation; liquid co-culture was reported to abolish Candida viability by day 3. Each is retained with its separate control and endpoint. |
| E5 | .temp/soil-causal-20261210/cerumen-paludo2019-source-reading-v2.json; Original/figure hashes, exact assay conditions and exclusions | supports | The selected effects do not identify a unique molecular mediator or prove in-hive regulation. CFU was unchanged. Figure 2D is morphological evidence; reported viability also relies on the stated culturing check. Supplementary data were not inspected. |
| E6 | https://www.mdpi.com/2304-8158/10/5/997; Introduction; prior primary-web Abstract, Methods, Results, Discussion and tables; original-derived Introduction and end of Discussion/Conclusions | supports | The Tanzanian study identifies cerumen as wax mixed with plant resins used in protective/supporting nest structures and honey pots. Only one cerumen extract underwent biological assays. Those extract tests do not establish intact-material effects on resident microbes. |
| E7 | .temp/soil-causal-20261210/cerumen-projection-proof-v2.json; Native overlay/strict checks and complete-corpus comparison | supports | Only one graph is added in private projection; no maintained input or actual event changed. All 3217 other complete concepts are equal. |
| E8 | .temp/soil-causal-20261210/cerumen-proposal-reading.json; Complete target/projection/overlay/diff and check logs; bounded native search | supports | The final graph has three context links and three response edges. Identifier, label and slug searches included hidden/ignored files in four native trees and found only the legacy report and two mapping histories. |
| E9 | .temp/soil-causal-20261210/cerumen-library-state-v2.json; Actual acquisition and registration receipts | supports | Paludo first retrieval and ingestion failed generically. Popova first ingestion exited2; its local object hash and size match the validated original, but Drive publication remains pending. Neither source is claimed as successfully shared. |

## Limits And Additional Notes

- Same-agent partial scientific assessment, not independent peer review or exhaustive mechanism coverage.
- The Costa Rican source samples identify stingless-bee cerumen but no species. Brazilian S. depilis culture responses are not assigned to those specimens.
- Main Paludo article and Figures1/2 support the selected graph. Figure 2 was read through a scaled inspection derivative; originals are unchanged. Supplementary data, movie, raw NMR and Figure 3 pixels were not inspected.
- No unique ethanol, isoamyl-alcohol or monascin mediation, pigment-to-death chain, in-hive regulation or bee-survival effect is established. Commercial lovastatin and model-strain extract assays are excluded.
- The viability result is reported in the source with microscopy and culturing, without a numerical survival fraction or detailed biological replication for that series.
- The detailed kneading process and every enumerated nest structure in the retained definition were not newly established by direct behavioral evidence. Material composition, broad construction use and source identity were checked.
- The frozen source inventories are preserved; the daily GOLD export supplies identity evidence only. The legacy report remains historical research and does not override source-specific sample metadata.
- Paludo first library retrieval and ingestion failed; its validated original remains local. Popova was durably imported with verified bytes, but Drive publication is pending. No failed call was retried.
- Maintained application, actual history, canonical save and full acceptance await completion and repair of the preceding fixed-cohort QC.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T182047Z-cerumen-cultured-interactions
kind: record
repository: CultureBotAI/HabitatMech
title: 'Stingless bee cerumen: controlled fungal culture responses'
started_at: '2026-12-13T18:03:23.661174Z'
finished_at: '2026-12-13T18:20:47.482081Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of primary sample metadata, original
    main article and selected figures, complete current/projected record and input
    rows; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/other/environmental_material.yaml
    sha256: f3916c9c17060dbb92c026d8e340be9478c37409361279bbb639642cdae29fe7
    role: context
  - path: data/habitats/terrestrial/beehive_brood_combs.yaml
    sha256: b6778033eb3e78be02f66916e713df18a38730729810486cff213f5c1a6ec3f4
    role: context
  - path: data/habitats/terrestrial/beehive_cerumen.yaml
    sha256: 019677b1333fb3f28a1c9acc99f1070321f1a918b9cd4dcb9528f65524cb3ce9
    role: target
  - path: data/habitats/terrestrial/insects_nest.yaml
    sha256: ab4f204bacd7014ebba0f2f93e9dd133e3f7227fc5f7ee07eec24a47feee0c9a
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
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
  - path: history/mappings/beehive_cerumen/2026-09-09T030501Z-claude-code-c9a3e4.yaml
    sha256: f3310b7f3dc89576e5750688f003445349df165c76c924bdbd679bd244970dc7
    role: context
  - path: history/mappings/beehive_cerumen/2026-09-09T030502Z-claude-code-5df071.yaml
    sha256: 63ce067e013bce84a95d9b7f7dfda3d99ece40cd19b5c01ab885e04cf2840994
    role: context
  - path: research/habitats/terrestrial/beehive-cerumen-habitatmech-gold-a3c5e2adba-deep-research-claude_code.md
    sha256: 68f7452b14862c8366b83861c9e328840b119b17a2c57660ae952c92449f9d2f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.a3c5e2adba
  path: data/habitats/terrestrial/beehive_cerumen.yaml
  label: stingless bee cerumen
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/beehive_cerumen.yaml
    role: Maintained target input
summary: The cerumen material identity and broader environmental-material parent are
  retained. A private seven-node, six-edge graph represents three controlled laboratory
  responses involving cerumen isolates. It awaits maintained application and acceptance.
scope:
  description: One cerumen material record and three culture assays from Paludo et
    al.2019.
  selection: habitatmech:GOLD.a3c5e2adba from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a3c5e2adba
  exclusions:
  - target: Universal nest mechanisms or exact Costa Rican specimen mechanism
    reason: The experiments used Brazilian S. depilis isolates; the source-linked
      Costa Rican sample names identify no bee species.
  - target: Fresh behavioral validation of every retained definition detail
    reason: Composition and material identity were checked. The kneading process and
      every enumerated structure were not newly tested through direct behavioral evidence.
checks:
- check_id: C1
  name: current-strict-v2
  command: just validate-strict data/habitats/terrestrial/beehive_cerumen.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  summary: Actual private validation; log SHA256 9e7f57ed9ebe260d5e8cd126d499fc8cd9ff7462d94835d0cfaa97ad729101ba.
- check_id: C2
  name: overlay-v2
  command: just validate-causal .temp/soil-causal-20261210/cerumen-private/beehive_cerumen-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  summary: Actual private validation; log SHA256 6f1b624be2ad0c91eb5e2acb87b3fedbf0cff96085a4b9ecde2e307630e8e6c4.
- check_id: C3
  name: projection-strict-v2
  command: just validate-strict .temp/soil-causal-20261210/cerumen-private/projection-beehive_cerumen-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  summary: Actual private validation; log SHA256 bb29abdf94a4c32539d125b20677552a0d7b3e4d0b225a21787d98543d58b912.
- check_id: C4
  name: Complete-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/prepare_cerumen_proposal_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  summary: Only the target causal_graphs field changes. All 3217 other complete concepts
    remain unchanged; no input-table row was edited.
- check_id: C5
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  summary: The live QC concerns the preceding fixed commit. This proposal still requires
    an actual graph event, native history, forced canary, full generation, rendered
    products and fresh QC.
- check_id: C6
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  summary: Frozen ontology labels were inspected. No new ontology grounding is proposed;
    current applied product validation remains part of acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/beehive_cerumen.yaml
  locator: Whole maintained record
  summary: The record denotes a wax/resin material under environmental material, with
    one GOLD attestation and no causal graph. It has no native parameter or characteristic-taxon
    assertions.
  snapshot_sha256: 019677b1333fb3f28a1c9acc99f1070321f1a918b9cd4dcb9528f65524cb3ce9
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: BioSamples Gb0315446/Gb0315447/Gb0315448; path7299; EMP500 Gs0154244
  summary: All three source-linked names describe stingless-bee cerumen from La Selva,
    Costa Rica; they identify no bee species. Six projects refer to three BioSamples.
    This is identity evidence, not a raw count refresh.
  snapshot_sha256: 2aad593f3d47687db839940e1449f6faa3f15cd5b3df18bda84a7b6a2621ca64
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/cerumen-private/exact-context.json
  locator: Decision1686; term request74; PATHS2503; path1618; BioSample lookup843;
    triads890-892; frozen study3938 recorded separately
  summary: The ITEM decision and REPLACE definition derive the existing status and
    genus. Earwax is a homonym, wax/resin are ingredients, and the containing nest
    is not a broader material class. Preserve frozen counts, triad roles and short
    decision-row shape.
  snapshot_sha256: e1f693017580c7a172192d76770befa5a0785a12c43ef874f3022bb3a2c839c4
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0219696
  locator: Complete main Introduction, Results/Discussion and Methods; original Figure
    1 and Figure 2 inspection derivative
  summary: Two strains were isolated from brood-cell cerumen. Separated conditioned
    headspace affected visible colony size; agar co-culture affected pigmentation;
    liquid co-culture was reported to abolish Candida viability by day 3. Each is
    retained with its separate control and endpoint.
  snapshot_sha256: 77da9e3645ccf5559ed3aa693c603b7cf0d692bd9fa173b428cc6f3a17bacc6f
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/cerumen-paludo2019-source-reading-v2.json
  locator: Original/figure hashes, exact assay conditions and exclusions
  summary: The selected effects do not identify a unique molecular mediator or prove
    in-hive regulation. CFU was unchanged. Figure 2D is morphological evidence; reported
    viability also relies on the stated culturing check. Supplementary data were not
    inspected.
  snapshot_sha256: 48b332e198280e2ea05d9ef1c42d6166c72586d1fa66681eb4dfcd6ec682c031
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.mdpi.com/2304-8158/10/5/997
  locator: Introduction; prior primary-web Abstract, Methods, Results, Discussion
    and tables; original-derived Introduction and end of Discussion/Conclusions
  summary: The Tanzanian study identifies cerumen as wax mixed with plant resins used
    in protective/supporting nest structures and honey pots. Only one cerumen extract
    underwent biological assays. Those extract tests do not establish intact-material
    effects on resident microbes.
  snapshot_sha256: a69a7d99b131d58cefa5a615c1536934596b307d0bc2a317cca9fd3bbff7adc8
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/cerumen-projection-proof-v2.json
  locator: Native overlay/strict checks and complete-corpus comparison
  summary: Only one graph is added in private projection; no maintained input or actual
    event changed. All 3217 other complete concepts are equal.
  snapshot_sha256: 0ece2c8958f5876cc03604409f467f10c36f776c9d7f96b8246a087fe00cf730
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/cerumen-proposal-reading.json
  locator: Complete target/projection/overlay/diff and check logs; bounded native
    search
  summary: The final graph has three context links and three response edges. Identifier,
    label and slug searches included hidden/ignored files in four native trees and
    found only the legacy report and two mapping histories.
  snapshot_sha256: 26d7a13e0b983579922022e0b4d9a99e183471c06dd5ec228768e5016273a877
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/cerumen-library-state-v2.json
  locator: Actual acquisition and registration receipts
  summary: Paludo first retrieval and ingestion failed generically. Popova first ingestion
    exited2; its local object hash and size match the validated original, but Drive
    publication remains pending. Neither source is claimed as successfully shared.
  snapshot_sha256: 68f0eb52ba38c4002f1c8a818b6d27f5800bcbc257ae79b92a6c47395d9d1e5a
  accessed_at: '2026-12-13T18:20:47.482081Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Wax/resin material distinct from earwax and nest structure
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Retain the native material identity, broad genus, source synonym and minted
    identifier. Source samples corroborate the stingless-bee reading without identifying
    S. depilis.
- assessment_id: A2
  area: grounding
  topic: Strictly broader material genus and derived status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  evidence_ids:
  - E1
  - E3
  summary: ENVO:00010483 environmental material is broader. REPLACE excludes the containing
    nest; ingredient and earwax terms are not exact identities. The single ITEM decision
    derives REVIEWED while identity remains UNGROUNDED.
- assessment_id: A3
  area: graph
  topic: Separate whole-treatment culture responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  evidence_ids:
  - E4
  - E5
  - E7
  - E8
  summary: Three independently described assays have distinct treatment and outcome
    nodes. Context links are explicit; no pigment-to-death or exclusive molecular-mediator
    chain is constructed.
- assessment_id: A4
  area: evidence
  topic: Culture, endpoint and organism limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  evidence_ids:
  - E2
  - E4
  - E5
  summary: Brazilian isolates remain a scoped example. CFU does not increase; selected
    size/pigmentation readouts are qualitative. Viability is an authors-reported culture
    result without a numerical survival fraction or detailed replicate series.
- assessment_id: A5
  area: provenance
  topic: Attestation units and optional fields
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  - E9
  summary: The frozen vocabulary attestation, separate BioSample count and triad roles
    remain distinct. No parent PREGO taxa, model assay strains, chemical MICs or clinical
    C. albicans identity become native habitat parameters or characteristic taxa.
- assessment_id: A6
  area: completeness
  topic: Graph remains a private proposal
  outcome: concern
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  evidence_ids:
  - E7
  - E8
  summary: One bounded graph gap remains until application, actual history, generated
    products, canonical review and fresh acceptance checks are complete. No whole-habitat
    mechanism completeness is claimed.
findings:
- finding_id: F1
  issue_key: cerumen-controlled-culture-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported cerumen-isolate graph is not maintained
  description: Three inspected laboratory responses involving cerumen isolates remain
    only a private proposal. The maintained record has no causal graph.
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/beehive_cerumen.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A bounded evidence-backed graph gap, not a claim of universal
    habitat mechanism coverage. Private validation does not resolve a maintained finding.
actions:
- action_id: R1
  description: Apply the bounded cerumen-isolate culture graph after preceding batch
    acceptance.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.a3c5e2adba
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/beehive_cerumen.yaml
    role: Maintained target input
  generator: Native overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - After the fixed cohort is repaired and accepted, refresh the exact source and
    review heads, retain the approved provenance tag and save this native partial
    assessment.
  - Add only the reviewed cerumen overlay. Preserve all decision/definition rows,
    native identity, parent, category, source counts and derived status.
  - Append one actual graph event and one native CREATE history for the overlay, reporting
    actual access and check outcomes.
  - Validate all overlays, force and read the complete native canary, regenerate the
    corpus and rendered products, and inspect the complete resulting diff.
  - Pass evidence, current ontology-label, reproduction and fresh full QC checks;
    retain the three separate assays and stated limitations.
  - Save an applied follow-up against the committed result before resolving F1.
limitations:
- Same-agent partial scientific assessment, not independent peer review or exhaustive
  mechanism coverage.
- The Costa Rican source samples identify stingless-bee cerumen but no species. Brazilian
  S. depilis culture responses are not assigned to those specimens.
- Main Paludo article and Figures1/2 support the selected graph. Figure 2 was read
  through a scaled inspection derivative; originals are unchanged. Supplementary data,
  movie, raw NMR and Figure 3 pixels were not inspected.
- No unique ethanol, isoamyl-alcohol or monascin mediation, pigment-to-death chain,
  in-hive regulation or bee-survival effect is established. Commercial lovastatin
  and model-strain extract assays are excluded.
- The viability result is reported in the source with microscopy and culturing, without
  a numerical survival fraction or detailed biological replication for that series.
- The detailed kneading process and every enumerated nest structure in the retained
  definition were not newly established by direct behavioral evidence. Material composition,
  broad construction use and source identity were checked.
- The frozen source inventories are preserved; the daily GOLD export supplies identity
  evidence only. The legacy report remains historical research and does not override
  source-specific sample metadata.
- Paludo first library retrieval and ingestion failed; its validated original remains
  local. Popova was durably imported with verified bytes, but Drive publication is
  pending. No failed call was retried.
- Maintained application, actual history, canonical save and full acceptance await
  completion and repair of the preceding fixed-cohort QC.
links:
- .temp/soil-causal-20261210/cerumen-projection-proof-v2.json
- .temp/soil-causal-20261210/cerumen-proposal-reading.json
- https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0219696
- https://www.mdpi.com/2304-8158/10/5/997
```
