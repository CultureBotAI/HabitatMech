# Bibliographic evidence for the fossilized mammalian remains decision and definition

- Review: 20261217T073428Z-fossil-mammal-parent-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T07:34:14.944236Z
- Finished UTC: 2026-12-17T07:34:28.928733Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Both October notes attribute Pleistocene and fossil mammal paleomicrobiology studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons controls the guidance of thalamocortical projections into the neocortex” (DOI 10.1038/ncomms10232). This article concerns neuronal development. Duval et al. examined three sections of one Equus altidens premolar FN0306 from the Early Pleistocene deposits at Fuente Nueva-3. Calábková et al. examined two discrete Pleistocene metacarpals, one bison and one horse, from the Yana River basin.

## Scope And Provenance

Publication identities in the two October 17 notes on the graphless mammalian remains parent.

Selection: Both keyed notes attribute the same literature to the fossil material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c5640eadf7 | data/habitats/host_associated/fossilized_remains__eec3c6e8.yaml | generated | fossilized mammalian remains |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict validation of the mammalian fossil parent record | passed | True | habitatmech:GOLD.c5640eadf7 | Strict validation passed on the reviewed graphless owner. |

## Scientific And Domain Assessments

### Identity of the October source

evidence: concern. Targets: habitatmech:GOLD.c5640eadf7.

Both October notes attribute Pleistocene and fossil mammal paleomicrobiology studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons controls the guidance of thalamocortical projections into the neocortex” (DOI 10.1038/ncomms10232). This article concerns neuronal development.

### Field-derived Pleistocene mammal bone and tooth examples

evidence: supported. Targets: habitatmech:GOLD.c5640eadf7.

Duval et al. examined three sections of one Equus altidens premolar FN0306 from the Early Pleistocene deposits at Fuente Nueva-3. Calábková et al. examined two discrete Pleistocene metacarpals, one bison and one horse, from the Yana River basin.

## Findings

### F1: Both mammalian fossil source notes cite a paper on neuronal development

major / open / confirmed; issue key: fossil-mammal-parent-source-notes.

Both October notes attribute Pleistocene and fossil mammal paleomicrobiology studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons controls the guidance of thalamocortical projections into the neocortex” (DOI 10.1038/ncomms10232). This article concerns neuronal development.

## Recommended Actions And Acceptance Checks

### ACT1

Replace the incorrect citation in both notes with the documented fossil mammal bone and tooth examples.

- Change only the two keyed notes and the projected history text.
- Preserve the maintained definition, genus, synonym exclusion, source counts and graphless parent state.
- Confirm exact reproduction of the owner and preserve every unrelated row.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.c5640eadf7 notes | supports | Defined fossilized mammalian remains under ENVO:00002164 'fossil material'; supported by Pleistocene and fossil mammal paleomicrobiology studies (PMID 26659141). |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.c5640eadf7 notes | supports | Defined fossilized mammalian remains under ENVO:00002164 'fossil material'; supported by Pleistocene and fossil mammal paleomicrobiology studies (PMID 26659141). |
| E3 | https://pubmed.ncbi.nlm.nih.gov/26659141/; Europe PMC MED record, title and DOI | supports | Both October notes attribute Pleistocene and fossil mammal paleomicrobiology studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons controls the guidance of thalamocortical projections into the neocortex” (DOI 10.1038/ncomms10232). This article concerns neuronal development. |
| E4 | https://doi.org/10.1016/j.quageo.2011.04.002; Material and methods, Table 1 and Fig. 3 | supports | The authors identified the numbered fossil premolar from Assemblage IV and mapped uranium in sections through its mineralized tissues. |
| E5 | https://doi.org/10.1017/qua.2022.28; Material and methods, Figs. 2, 3 and 6 | supports | The authors documented one fossil bison metacarpal and one separately recovered fossil horse metacarpal from the Yana River basin in Siberia. |
| E6 | data/raw/gold_ecosystem_paths.tsv; GOLD ecosystem 6427 and 8086; distinct child paths 6428, 8087, 6429 | supports | The parent path shares two zero-count GOLD ecosystem nodes. The native habitat definition distinguishes fossilized nonhuman mammalian material. Its separate tooth, bone and coprolite children have their own source paths. The papers establish independent field examples of mineralized tooth and bone. |

## Limits And Additional Notes

- The parent path shares two zero-count GOLD ecosystem nodes. The native habitat definition distinguishes fossilized nonhuman mammalian material. Its separate tooth, bone and coprolite children have their own source paths. The papers establish independent field examples of mineralized tooth and bone.
- The two publications concern bone and tooth specimens of known provenance. Their data do not identify the source organisms behind the broad GOLD category or resolve fossil soft tissues.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T073428Z-fossil-mammal-parent-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Bibliographic evidence for the fossilized mammalian remains decision and definition
started_at: '2026-12-17T07:34:14.944236Z'
finished_at: '2026-12-17T07:34:28.928733Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The two published reports and the bibliographic identity of
    the old PMID were checked independently. A second reader checked the original
    specimen-specific measurements for each child study.
skill: .claude/skills/curate-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/fossilized_remains__eec3c6e8.yaml
    sha256: 00fbe0798c954aea8f29e0a9d20d933a249ebb54ecef519fbb8ed89c840014f6
    role: target
  - path: data/habitats/host_associated/tooth__6bf2724a.yaml
    sha256: 5bf3768c2da64a3e4851ab9a53e11e942f1cbd7127be402334ab68d2cf3a0e9f
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261109T181030Z-fossilized_remains__eec3c6e8-record/review.yaml
    sha256: d2c837e78b393493ce8b996a0258267a4b59e5d869c9d68437b3a0c77fb1c024
    role: context
targets:
- target_id: habitatmech:GOLD.c5640eadf7
  kind: generated
  path: data/habitats/host_associated/fossilized_remains__eec3c6e8.yaml
  label: fossilized mammalian remains
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
scope:
  description: Publication identities in the two October 17 notes on the graphless
    mammalian remains parent.
  selection: Both keyed notes attribute the same literature to the fossil material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c5640eadf7
summary: Both October notes attribute Pleistocene and fossil mammal paleomicrobiology
  studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons
  controls the guidance of thalamocortical projections into the neocortex” (DOI 10.1038/ncomms10232).
  This article concerns neuronal development. Duval et al. examined three sections
  of one Equus altidens premolar FN0306 from the Early Pleistocene deposits at Fuente
  Nueva-3. Calábková et al. examined two discrete Pleistocene metacarpals, one bison
  and one horse, from the Yana River basin.
checks:
- check_id: C1
  name: Strict validation of the mammalian fossil parent record
  command: just validate-strict data/habitats/host_associated/fossilized_remains__eec3c6e8.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/fossil-mammal-parent-source-notes/base-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5640eadf7
  summary: Strict validation passed on the reviewed graphless owner.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.c5640eadf7 notes
  summary: Defined fossilized mammalian remains under ENVO:00002164 'fossil material';
    supported by Pleistocene and fossil mammal paleomicrobiology studies (PMID 26659141).
  snapshot_sha256: 543609da84376fc6717e904e635d02aa9ad6c2e1f5c222dd349b98490caa4e64
  support: supports
  accessed_at: '2026-12-17T07:34:14.944236Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.c5640eadf7 notes
  summary: Defined fossilized mammalian remains under ENVO:00002164 'fossil material';
    supported by Pleistocene and fossil mammal paleomicrobiology studies (PMID 26659141).
  snapshot_sha256: 2868004ffe7573e154c3893f1f731b9bb71cc48086358e84b98e84ed7dd3fd99
  support: supports
  accessed_at: '2026-12-17T07:34:14.944236Z'
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26659141/
  locator: Europe PMC MED record, title and DOI
  summary: Both October notes attribute Pleistocene and fossil mammal paleomicrobiology
    studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons
    controls the guidance of thalamocortical projections into the neocortex” (DOI
    10.1038/ncomms10232). This article concerns neuronal development.
  snapshot_sha256: ed2cc824f886ea12be5cb969697fbc96e2a7e3e538b6c3ac13800ae6dac683b6
  support: supports
  accessed_at: '2026-12-17T07:34:14.944236Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.quageo.2011.04.002
  locator: Material and methods, Table 1 and Fig. 3
  summary: The authors identified the numbered fossil premolar from Assemblage IV
    and mapped uranium in sections through its mineralized tissues.
  snapshot_sha256: de60c9a6eb47623a7571fd152e5a0e67fcb681f7f019fd06259af0541881b388
  support: supports
  accessed_at: '2026-12-17T07:34:14.944236Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1017/qua.2022.28
  locator: Material and methods, Figs. 2, 3 and 6
  summary: The authors documented one fossil bison metacarpal and one separately recovered
    fossil horse metacarpal from the Yana River basin in Siberia.
  snapshot_sha256: 1ef22c69ad84ccf8c6599aa56159e2a593c421ed1db52f9283cd7b49516db14f
  support: supports
  accessed_at: '2026-12-17T07:34:14.944236Z'
- evidence_id: E6
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD ecosystem 6427 and 8086; distinct child paths 6428, 8087, 6429
  summary: The parent path shares two zero-count GOLD ecosystem nodes. The native
    habitat definition distinguishes fossilized nonhuman mammalian material. Its separate
    tooth, bone and coprolite children have their own source paths. The papers establish
    independent field examples of mineralized tooth and bone.
  snapshot_sha256: 9fbcaad3ec71b451aa2f39970abce5acd37d2cc71ff30b94cdb8d84a144730d8
  support: supports
  accessed_at: '2026-12-17T07:34:14.944236Z'
assessments:
- assessment_id: A1
  area: evidence
  topic: Identity of the October source
  outcome: concern
  summary: Both October notes attribute Pleistocene and fossil mammal paleomicrobiology
    studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons
    controls the guidance of thalamocortical projections into the neocortex” (DOI
    10.1038/ncomms10232). This article concerns neuronal development.
  target_ids:
  - habitatmech:GOLD.c5640eadf7
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A2
  area: evidence
  topic: Field-derived Pleistocene mammal bone and tooth examples
  outcome: supported
  summary: Duval et al. examined three sections of one Equus altidens premolar FN0306
    from the Early Pleistocene deposits at Fuente Nueva-3. Calábková et al. examined
    two discrete Pleistocene metacarpals, one bison and one horse, from the Yana River
    basin.
  target_ids:
  - habitatmech:GOLD.c5640eadf7
  evidence_ids:
  - E4
  - E5
  - E6
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261109T181030Z-fossilized_remains__eec3c6e8-record
  relationship: follows_up
limitations:
- The parent path shares two zero-count GOLD ecosystem nodes. The native habitat definition
  distinguishes fossilized nonhuman mammalian material. Its separate tooth, bone and
  coprolite children have their own source paths. The papers establish independent
  field examples of mineralized tooth and bone.
- The two publications concern bone and tooth specimens of known provenance. Their
  data do not identify the source organisms behind the broad GOLD category or resolve
  fossil soft tissues.
findings:
- finding_id: F1
  issue_key: fossil-mammal-parent-source-notes
  severity: major
  certainty: confirmed
  category: evidence
  status: open
  title: Both mammalian fossil source notes cite a paper on neuronal development
  description: Both October notes attribute Pleistocene and fossil mammal paleomicrobiology
    studies to PMID 26659141. The indexed title is “Draxin from neocortical neurons
    controls the guidance of thalamocortical projections into the neocortex” (DOI
    10.1038/ncomms10232). This article concerns neuronal development.
  target_ids:
  - habitatmech:GOLD.c5640eadf7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
  field_paths:
  - curation_history[1].changes
  - curation_history[2].changes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
actions:
- action_id: ACT1
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.c5640eadf7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
  description: Replace the incorrect citation in both notes with the documented fossil
    mammal bone and tooth examples.
  acceptance_checks:
  - Change only the two keyed notes and the projected history text.
  - Preserve the maintained definition, genus, synonym exclusion, source counts and
    graphless parent state.
  - Confirm exact reproduction of the owner and preserve every unrelated row.
```
