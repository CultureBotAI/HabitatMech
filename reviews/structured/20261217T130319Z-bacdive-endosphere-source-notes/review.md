# Publication evidence for the BacDive Endosphere habitat definition

- Review: 20261217T130319Z-bacdive-endosphere-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:03:01.281738Z
- Finished UTC: 2026-12-17T13:03:19.014603Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The decision and definition notes pair a PubMed identifier for amyloid precursor trafficking with an unrelated DOI for an oral microbiome commentary. Hardoim and colleagues reviewed the internal plant habitat, including intercellular and vascular locations, in PMID 26136581, DOI 10.1128/MMBR.00050-14.

## Scope And Provenance

Assess the shared bibliographic citation in the two authoritative source notes for BacDive Endosphere.

Selection: The decision and definition rows use the same publication pair.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b0843c57893c91bab05969a41684f0c9a979b53.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.3e4680f074 | data/habitats/host_associated/endosphere.yaml | generated | endosphere environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict validation of the BacDive Endosphere record | passed | True | habitatmech:BACDIVE.3e4680f074 | The source record passed strict validation. |

## Scientific And Domain Assessments

### Identity of the cited publications

evidence: concern. Targets: habitatmech:BACDIVE.3e4680f074.

The decision and definition notes pair a PubMed identifier for amyloid precursor trafficking with an unrelated DOI for an oral microbiome commentary. Hardoim and colleagues reviewed the internal plant habitat, including intercellular and vascular locations, in PMID 26136581, DOI 10.1128/MMBR.00050-14.

### Anatomical scope and provenance of strain counts

evidence: supported. Targets: habitatmech:BACDIVE.3e4680f074.

Hardoim et al. describe endophytes in the interior of plants. The two counted BacDive strains come from the frozen inventory. The separately reviewed Noccaea experiment supports the community-diversity graph.

## Findings

### F1: The two inherited publication identifiers refer to unrelated papers

major / open / confirmed; issue key: bacdive-endosphere-source-publication-identity.

The decision and definition notes pair a PubMed identifier for amyloid precursor trafficking with an unrelated DOI for an oral microbiome commentary. Hardoim and colleagues reviewed the internal plant habitat, including intercellular and vascular locations, in PMID 26136581, DOI 10.1128/MMBR.00050-14.

## Recommended Actions And Acceptance Checks

### ACT1

Cite the verified PubMed and DOI pair for Hardoim et al. in both notes.

- Compare the existing and replacement identifiers against their publication metadata.
- Verify that exactly one notes cell changes in each of the two source tables.
- Compare the scientific graph, definition and source counts against the reviewed predecessor after regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:BACDIVE.3e4680f074 notes | supports | ITEM curation: BacDive 'Endosphere' denotes the internal tissue habitat of plants colonized by endophytes. Define under ENVO:01001001 (plant-associated environment) (PMID 26213366; DOI:10.1016/j.tim.2015.07.004). Path: Endosphere |
| E2 | curation/term_requests.tsv; habitatmech:BACDIVE.3e4680f074 notes | supports | ITEM curation: BacDive 'Endosphere' denotes the internal tissue habitat of plants colonized by endophytes. Define under ENVO:01001001 (plant-associated environment) (PMID 26213366; DOI:10.1016/j.tim.2015.07.004). Path: Endosphere |
| E3 | https://pubmed.ncbi.nlm.nih.gov/26213366/; PubMed record 26213366 | supports | Kimura and colleagues studied intracellular trafficking of amyloid precursor and Alcadein proteins. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/26215711/; PubMed record 26215711 and the DOI printed in the maintained notes | supports | Frias-Lopez wrote about specific bacteria of the oral microbiome. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/26136581/; PubMed record 26136581 for Hardoim et al. | supports | Hardoim and colleagues reviewed the ecology of microbial endophytes within plants. The PubMed and DOI registrations identify the same publication. |
| E6 | https://doi.org/10.1128/MMBR.00050-14; Hardoim et al., printed pp. 294–295 and 299, including the section on colonization behavior of bacterial endophytes. | supports | The review locates endophytes in internal tissues, including intercellular spaces and the xylem. |
| E7 | data/raw/bacdive_isolation_sources.tsv; BacDive Endosphere isolation source | supports | The inventory counts two strains under Endosphere. Each of the two ranked taxon assertions has one source strain. |

## Limits And Additional Notes

- Hardoim et al. supply general plant anatomical context. The identity and relative abundance of individual community members in the Noccaea experiment require their own evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T130319Z-bacdive-endosphere-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Publication evidence for the BacDive Endosphere habitat definition
started_at: '2026-12-17T13:03:01.281738Z'
finished_at: '2026-12-17T13:03:19.014603Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently resolved the three publications. I
    checked the anatomical scope in the endophyte review and verified the two BacDive
    source rows.
skill: .claude/skills/curate-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 0b0843c57893c91bab05969a41684f0c9a979b53
  state: git_commit
  inputs:
  - path: curation/causal_graphs/endosphere.yaml
    sha256: 553618fc1ceed8a666fdddfa7a56073b946a649c85e767543dd30e919e51bbc4
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/endosphere.yaml
    sha256: b760d0b8e3d77c96fb284031eed74ff283832de9841d7e70122c216de24174b7
    role: target
  - path: data/habitats/host_associated/endosphere__005f8afe.yaml
    sha256: 8958ecb8345f86f8b99b7950ef97d55b26125769e199e3b8e94d26c1f2d90e7e
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: reviews/structured/20261217T125745Z-chenavari-largentiere-plant-endosphere/review.yaml
    sha256: e9bb055b61fd15a46973358445f509ef1bfb1672bb51c3e0fe6f975a8b397840
    role: context
targets:
- target_id: habitatmech:BACDIVE.3e4680f074
  kind: generated
  path: data/habitats/host_associated/endosphere.yaml
  label: endosphere environment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
scope:
  description: Assess the shared bibliographic citation in the two authoritative source
    notes for BacDive Endosphere.
  selection: The decision and definition rows use the same publication pair.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.3e4680f074
summary: The decision and definition notes pair a PubMed identifier for amyloid precursor
  trafficking with an unrelated DOI for an oral microbiome commentary. Hardoim and
  colleagues reviewed the internal plant habitat, including intercellular and vascular
  locations, in PMID 26136581, DOI 10.1128/MMBR.00050-14.
checks:
- check_id: C1
  name: Strict validation of the BacDive Endosphere record
  command: just validate-strict data/habitats/host_associated/endosphere.yaml --out
    /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/bacdive-endosphere-source-notes/base-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  summary: The source record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:BACDIVE.3e4680f074 notes
  summary: 'ITEM curation: BacDive ''Endosphere'' denotes the internal tissue habitat
    of plants colonized by endophytes. Define under ENVO:01001001 (plant-associated
    environment) (PMID 26213366; DOI:10.1016/j.tim.2015.07.004). Path: Endosphere'
  snapshot_sha256: c3f7aa17fc9e7be870295643ba9dce0b7da1d7875b5de2375a5573ca50a355f5
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:BACDIVE.3e4680f074 notes
  summary: 'ITEM curation: BacDive ''Endosphere'' denotes the internal tissue habitat
    of plants colonized by endophytes. Define under ENVO:01001001 (plant-associated
    environment) (PMID 26213366; DOI:10.1016/j.tim.2015.07.004). Path: Endosphere'
  snapshot_sha256: 25765f7fe1f37f8b197314eeebef9e7dad76ac3715170528a671ea77253800e0
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26213366/
  locator: PubMed record 26213366
  summary: Kimura and colleagues studied intracellular trafficking of amyloid precursor
    and Alcadein proteins.
  snapshot_sha256: 771f0f2451ab17a36190afd6eb2299220948f284c18bce88e86dca9358ea7759
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26215711/
  locator: PubMed record 26215711 and the DOI printed in the maintained notes
  summary: Frias-Lopez wrote about specific bacteria of the oral microbiome.
  snapshot_sha256: e7f14833f26aebccbc7cf09e3174947da34a676aad367cd610fe9687765aae45
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/26136581/
  locator: PubMed record 26136581 for Hardoim et al.
  summary: Hardoim and colleagues reviewed the ecology of microbial endophytes within
    plants. The PubMed and DOI registrations identify the same publication.
  snapshot_sha256: f4196708febfc58573133ab339628ff9c5e2ec87be7984737dc61a6f6f2172b9
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1128/MMBR.00050-14
  locator: Hardoim et al., printed pp. 294–295 and 299, including the section on colonization
    behavior of bacterial endophytes.
  summary: The review locates endophytes in internal tissues, including intercellular
    spaces and the xylem.
  snapshot_sha256: 75ae415adf59d65817a86e64039ff3ad332185b7cee22d0f12bd9ed72f707ba9
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
- evidence_id: E7
  kind: record_content
  reference: data/raw/bacdive_isolation_sources.tsv
  locator: BacDive Endosphere isolation source
  summary: The inventory counts two strains under Endosphere. Each of the two ranked
    taxon assertions has one source strain.
  snapshot_sha256: e1c6acfc720cc8ea0e3c317f15a691c7aa3a80b2f34652373f45c9008299d5f4
  support: supports
  accessed_at: '2026-12-17T13:03:01.281738Z'
assessments:
- assessment_id: A1
  area: evidence
  topic: Identity of the cited publications
  outcome: concern
  summary: The decision and definition notes pair a PubMed identifier for amyloid
    precursor trafficking with an unrelated DOI for an oral microbiome commentary.
    Hardoim and colleagues reviewed the internal plant habitat, including intercellular
    and vascular locations, in PMID 26136581, DOI 10.1128/MMBR.00050-14.
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
- assessment_id: A2
  area: evidence
  topic: Anatomical scope and provenance of strain counts
  outcome: supported
  summary: Hardoim et al. describe endophytes in the interior of plants. The two counted
    BacDive strains come from the frozen inventory. The separately reviewed Noccaea
    experiment supports the community-diversity graph.
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
  evidence_ids:
  - E6
  - E7
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T125745Z-chenavari-largentiere-plant-endosphere
  relationship: follows_up
limitations:
- Hardoim et al. supply general plant anatomical context. The identity and relative
  abundance of individual community members in the Noccaea experiment require their
  own evidence.
findings:
- severity: major
  certainty: confirmed
  category: evidence
  status: open
  target_ids:
  - habitatmech:BACDIVE.3e4680f074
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
  finding_id: F1
  issue_key: bacdive-endosphere-source-publication-identity
  title: The two inherited publication identifiers refer to unrelated papers
  description: The decision and definition notes pair a PubMed identifier for amyloid
    precursor trafficking with an unrelated DOI for an oral microbiome commentary.
    Hardoim and colleagues reviewed the internal plant habitat, including intercellular
    and vascular locations, in PMID 26136581, DOI 10.1128/MMBR.00050-14.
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
  - habitatmech:BACDIVE.3e4680f074
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
  description: Cite the verified PubMed and DOI pair for Hardoim et al. in both notes.
  acceptance_checks:
  - Compare the existing and replacement identifiers against their publication metadata.
  - Verify that exactly one notes cell changes in each of the two source tables.
  - Compare the scientific graph, definition and source counts against the reviewed
    predecessor after regeneration.
```
