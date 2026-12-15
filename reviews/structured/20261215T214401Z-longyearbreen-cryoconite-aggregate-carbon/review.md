# Carbon exchange in field-collected Longyearbreen cryoconite aggregates

- Review: 20261215T214401Z-longyearbreen-cryoconite-aggregate-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:39:39Z
- Finished UTC: 2026-12-15T21:44:01.518001Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Illumination reduced mean net inorganic carbon release across the four Cryoplot measurements. One illuminated mean indicated uptake and the other three indicated net release. Gross primary production was estimated from light and dark incubations.

## Scope And Provenance

The light and dark enclosure comparison conducted with collected cryoconite aggregates beside the Longyearbreen Cryoplot.

Selection: One existing terrestrial cryoconite deposit record and its culture graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 43519285f83fb0fa98ac67810e02a0e192b64c96.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000038 | data/habitats/terrestrial/cryoconite_deposit.yaml | generated | cryoconite deposit |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed schema | passed | True | ENVO:03000038 | Original terrestrial record passed. |
| Baseline strict validation | passed | True | ENVO:03000038 | Original terrestrial record passed strict validation. |
| Native overlay validation | passed | True | ENVO:03000038 | Original culture graph and proposed aggregate graph passed. |
| Strict projected record | passed | True | ENVO:03000038 | The native projection preserved all other owners and all prior graph and event bytes. |

## Scientific And Domain Assessments

### Particulate material and collection provenance

identity: supported. Targets: ENVO:03000038.

Cryoconite aggregates collected from a glacier ablation area are a direct material example of the reviewed deposit. The independent aquatic microhabitat and isotope or culture identities are outside this comparison.

### Light and dark exchange in actual aggregates

evidence: supported. Targets: ENVO:03000038.

Light flasks had lower estimated mean net inorganic carbon release at each Cryoplot date. Corrected carbon changes directly constrain that comparison. Photosynthetic carbon fixation is inferred by difference, and the original does not establish individual taxon or whole-glacier fluxes.

### Previous culture and material findings

graph: supported. Targets: ENVO:03000038.

The field enclosure design and measured aggregate response are separate from the existing six-month isolate experiment. Its current native study type, joint finding targets, nodes, edges and events are preserved.

## Findings

### F1: Actual glacier cryoconite aggregates show lower mean net inorganic carbon release in illuminated flasks

minor / open / confirmed; issue key: longyearbreen-cryoconite-aggregate-light-dark-carbon-exchange.

Four signed Cryoplot carbon contrasts support an aggregate-material graph independent of the existing isolate-based mineral granulation graph.

## Recommended Actions And Acceptance Checks

### A1

Append the four Cryoplot comparisons and identify gross production as derived. Retain all existing culture evidence.

- Check the TDIC means for the Cryoplot, the dates, sign and units against Table 3 and equations 2–4.
- Verify preservation of the original overlay bytes, prior finding scopes and source units, then force the canary and run the evidence and strict checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cryoconite_deposit.yaml; Complete terrestrial generated record and authoritative culture graph | supports | The exact ENVO deposit record carries particulate glacial material from GOLD path 8081 and a mineral granulation response in isolates. Retain the culture graph and all prior events. |
| E2 | https://doi.org/10.3189/002214310791968403; Hodson et al., site and light/dark incubation methods, pp. 350–352 | supports | Aggregates from the ablation area were incubated under ambient light or in darkness beside the Cryoplot. On-ice enclosures retained an aggregate layer and approximated neighboring hole depth. |
| E3 | https://doi.org/10.3189/002214310791968403; Equations 2–4 on p. 351 and original Table 3, four Cryoplot rows on p. 357 | supports | Carbonate-corrected dissolved inorganic carbon gave light and dark rates. July 26 light and dark means were −2.13 and +23.6 µg C per gram of dry cryoconite per day. All three August light means were positive and below their dark means. The authors calculated gross primary production by difference. |
| E4 | reviews/structured/20261215T105501Z-cryoconite-study-designs/review.yaml; Joint Wejnerowski study-design assessment, F1 | supports | The established response involves cultures derived from cryoconite. The outdoor aggregate comparison adds independent source evidence while preserving its prior three-owner finding. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Terrestrial &gt; Soil &gt; Glacier &gt; Cryoconite | supports | The frozen row lists just the historical node 8081 and zero organism assertions. No crosswalk links the Svalbard field samples to that node. |

## Limits And Additional Notes

- The four Cryoplot dates represent incubations on a single glacier. Table 3 gives means and standard deviations without a per-date independent flask count or a light–dark significance test. Triplicate oxygen readings were instrument measurements per flask.
- Carbon release and uptake are estimates from the changes in measured total dissolved inorganic carbon after correction for carbonate dissolution. The authors use positive numbers for release and negative numbers for fixation. Gross primary production is calculated by difference.
- These results describe collected aggregates in sealed flasks on the ice. Their dry-mass-specific rates do not establish a glacier-wide exchange, taxon-specific physiology or the ice-melting response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214401Z-longyearbreen-cryoconite-aggregate-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon exchange in field-collected Longyearbreen cryoconite aggregates
started_at: '2026-12-15T21:39:39Z'
finished_at: '2026-12-15T21:44:01.518001Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator separately read the primary published PDF, equations
    and Table 3, and a second reader independently checked all four matched rows and
    the design limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 43519285f83fb0fa98ac67810e02a0e192b64c96
  state: git_commit
  inputs:
  - path: curation/causal_graphs/cryoconite_deposit.yaml
    sha256: 683f4cf4c0348a219c7942b81fb85dc5498c68838673a0ed2a139bb70c406d41
    role: context
  - path: data/habitats/terrestrial/cryoconite_deposit.yaml
    sha256: d16f0c69b8e61e28c442289ab46d6be4c8d95c823bb659e88827058014676c1d
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261012T001658Z-cryoconite__08651766/review.yaml
    sha256: 7467126fefe85392bbb4a2f7891cec5c75f86c66ef90dfd7cff0b8ef8e25b613
    role: context
  - path: reviews/structured/20261012T001701Z-cryoconite__af2a9806/review.yaml
    sha256: 24bcc571642086d8dde4895e1411e4fde83bfd0dee184a475093b52eb877c91c
    role: context
  - path: reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml
    sha256: b8ea050004c8bc3ea3b175c9338b042280a039888ac86f1dfd98784c7603c6d3
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal/review.yaml
    sha256: 8ff1db87d38828202369b7aeaa2223285f5b093e876453196a0ee8260d550376
    role: context
  - path: reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml
    sha256: 3aa3c5514474a46a6ca78329f8061007eb476d7c9f11b391f143abb74395ed65
    role: context
  - path: reviews/structured/20261213T082136Z-glacier-cryoconite-granulation-repair-proposal/review.yaml
    sha256: 192013ac95cef5bae0f7938f2473a19c088b8c1e58c9299c8c606bd1c7b283ef
    role: context
  - path: reviews/structured/20261214T011145Z-fifty-three-owners-corrected-applied-followup/review.yaml
    sha256: 932276131faf005b73ca66d7e93f4be222944a39d5eae29c3df073b1f1f0e1bc
    role: context
  - path: reviews/structured/20261215T105501Z-cryoconite-study-designs/review.yaml
    sha256: 44dd4a3e6b25c434a69eb2ffa24767b9f20a83022e6c19039b6db8d890294f49
    role: context
targets:
- target_id: ENVO:03000038
  path: data/habitats/terrestrial/cryoconite_deposit.yaml
  kind: generated
  label: cryoconite deposit
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Authoritative cryoconite deposit graph overlay
scope:
  description: The light and dark enclosure comparison conducted with collected cryoconite
    aggregates beside the Longyearbreen Cryoplot.
  selection: One existing terrestrial cryoconite deposit record and its culture graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000038
summary: Illumination reduced mean net inorganic carbon release across the four Cryoplot
  measurements. One illuminated mean indicated uptake and the other three indicated
  net release. Gross primary production was estimated from light and dark incubations.
checks:
- check_id: C1
  name: Baseline closed schema
  command: just validate data/habitats/terrestrial/cryoconite_deposit.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000038
  summary: Original terrestrial record passed.
- check_id: C2
  name: Baseline strict validation
  command: just validate-strict data/habitats/terrestrial/cryoconite_deposit.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000038
  summary: Original terrestrial record passed strict validation.
- check_id: C3
  name: Native overlay validation
  command: just validate-causal .temp/longyearbreen-cryoconite/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000038
  summary: Original culture graph and proposed aggregate graph passed.
- check_id: C4
  name: Strict projected record
  command: just validate-strict .temp/longyearbreen-cryoconite/cryoconite_deposit.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000038
  summary: The native projection preserved all other owners and all prior graph and
    event bytes.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cryoconite_deposit.yaml
  locator: Complete terrestrial generated record and authoritative culture graph
  summary: The exact ENVO deposit record carries particulate glacial material from
    GOLD path 8081 and a mineral granulation response in isolates. Retain the culture
    graph and all prior events.
  support: supports
  accessed_at: '2026-12-15T21:44:01.505072Z'
  snapshot_sha256: d16f0c69b8e61e28c442289ab46d6be4c8d95c823bb659e88827058014676c1d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3189/002214310791968403
  locator: Hodson et al., site and light/dark incubation methods, pp. 350–352
  summary: Aggregates from the ablation area were incubated under ambient light or
    in darkness beside the Cryoplot. On-ice enclosures retained an aggregate layer
    and approximated neighboring hole depth.
  support: supports
  accessed_at: '2026-12-15T21:44:01.505072Z'
  snapshot_sha256: 4158bde88eb50320c10f7fc54d16da381c8d30ccf6089258bcd8c26de90bd32a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3189/002214310791968403
  locator: Equations 2–4 on p. 351 and original Table 3, four Cryoplot rows on p.
    357
  summary: Carbonate-corrected dissolved inorganic carbon gave light and dark rates.
    July 26 light and dark means were −2.13 and +23.6 µg C per gram of dry cryoconite
    per day. All three August light means were positive and below their dark means.
    The authors calculated gross primary production by difference.
  support: supports
  accessed_at: '2026-12-15T21:44:01.505072Z'
  snapshot_sha256: 4158bde88eb50320c10f7fc54d16da381c8d30ccf6089258bcd8c26de90bd32a
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261215T105501Z-cryoconite-study-designs/review.yaml
  locator: Joint Wejnerowski study-design assessment, F1
  summary: The established response involves cultures derived from cryoconite. The
    outdoor aggregate comparison adds independent source evidence while preserving
    its prior three-owner finding.
  support: supports
  accessed_at: '2026-12-15T21:44:01.505072Z'
  snapshot_sha256: 44dd4a3e6b25c434a69eb2ffa24767b9f20a83022e6c19039b6db8d890294f49
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Terrestrial > Soil > Glacier > Cryoconite
  summary: The frozen row lists just the historical node 8081 and zero organism assertions.
    No crosswalk links the Svalbard field samples to that node.
  support: supports
  accessed_at: '2026-12-15T21:44:01.505072Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
assessments:
- assessment_id: A1
  area: identity
  topic: Particulate material and collection provenance
  outcome: supported
  target_ids:
  - ENVO:03000038
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Cryoconite aggregates collected from a glacier ablation area are a direct
    material example of the reviewed deposit. The independent aquatic microhabitat
    and isotope or culture identities are outside this comparison.
- assessment_id: A2
  area: evidence
  topic: Light and dark exchange in actual aggregates
  outcome: supported
  target_ids:
  - ENVO:03000038
  evidence_ids:
  - E2
  - E3
  summary: Light flasks had lower estimated mean net inorganic carbon release at each
    Cryoplot date. Corrected carbon changes directly constrain that comparison. Photosynthetic
    carbon fixation is inferred by difference, and the original does not establish
    individual taxon or whole-glacier fluxes.
- assessment_id: A3
  area: graph
  topic: Previous culture and material findings
  outcome: supported
  target_ids:
  - ENVO:03000038
  evidence_ids:
  - E1
  - E4
  summary: The field enclosure design and measured aggregate response are separate
    from the existing six-month isolate experiment. Its current native study type,
    joint finding targets, nodes, edges and events are preserved.
findings:
- finding_id: F1
  issue_key: longyearbreen-cryoconite-aggregate-light-dark-carbon-exchange
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Actual glacier cryoconite aggregates show lower mean net inorganic carbon
    release in illuminated flasks
  description: Four signed Cryoplot carbon contrasts support an aggregate-material
    graph independent of the existing isolate-based mineral granulation graph.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:03000038
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Authoritative cryoconite deposit graph overlay
actions:
- action_id: A1
  description: Append the four Cryoplot comparisons and identify gross production
    as derived. Retain all existing culture evidence.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03000038
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Authoritative cryoconite deposit graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Check the TDIC means for the Cryoplot, the dates, sign and units against Table
    3 and equations 2–4.
  - Verify preservation of the original overlay bytes, prior finding scopes and source
    units, then force the canary and run the evidence and strict checks.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T105501Z-cryoconite-study-designs
  relationship: Preserves the joint Wejnerowski study-design finding and the previously
    applied culture evidence assessment.
limitations:
- The four Cryoplot dates represent incubations on a single glacier. Table 3 gives
  means and standard deviations without a per-date independent flask count or a light–dark
  significance test. Triplicate oxygen readings were instrument measurements per flask.
- Carbon release and uptake are estimates from the changes in measured total dissolved
  inorganic carbon after correction for carbonate dissolution. The authors use positive
  numbers for release and negative numbers for fixation. Gross primary production
  is calculated by difference.
- These results describe collected aggregates in sealed flasks on the ice. Their dry-mass-specific
  rates do not establish a glacier-wide exchange, taxon-specific physiology or the
  ice-melting response.
```
