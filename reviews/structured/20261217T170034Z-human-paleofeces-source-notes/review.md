# Publication evidence for the GOLD human paleofeces habitat definition

- Review: 20261217T170034Z-human-paleofeces-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T17:00:22.608628Z
- Finished UTC: 2026-12-17T17:00:34.180736Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Both notes contain two unrelated PubMed identifiers and one unrelated DOI. Their fourth identifier is the Wibowo DOI, which belongs with PMID 33981035.

## Scope And Provenance

Assess the shared bibliographic citation in the two authoritative source notes for GOLD human paleofeces.

Selection: The decision and definition rows use the same four identifiers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9318b465c9fd8b9ce310b0ec6d721c2868e71730.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.45106d469c | data/habitats/host_associated/paleofeces.yaml | generated | human paleofeces |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict validation of the GOLD human paleofeces record | passed | True | habitatmech:GOLD.45106d469c | The source record passed strict validation. |

## Scientific And Domain Assessments

### Identity of the cited publications

evidence: concern. Targets: habitatmech:GOLD.45106d469c.

Both notes contain two unrelated PubMed identifiers and one unrelated DOI. Their fourth identifier is the Wibowo DOI, which belongs with PMID 33981035.

### Specimen identity and provenance

evidence: supported. Targets: habitatmech:GOLD.45106d469c.

Wibowo et al. identified eight ancient human paleofeces specimens in the southwestern United States and Mexico. The archived GOLD BioSamples document eight specimens in Utah, Arizona and Mexico. The Oregon pair comes from a separate excavation.

## Findings

### F1: Three inherited publication identifiers refer to unrelated papers

major / open / confirmed; issue key: human-paleofeces-source-publication-identity.

Both notes contain two unrelated PubMed identifiers and one unrelated DOI. Their fourth identifier is the Wibowo DOI, which belongs with PMID 33981035.

## Recommended Actions And Acceptance Checks

### ACT1

Cite the verified PubMed and DOI pair for the Wibowo human paleofeces study in both notes.

- Compare the existing and replacement identifiers against their publication metadata.
- Verify that exactly one notes cell changes in each of the two source tables.
- Compare the scientific graph, definition and source counts against the reviewed predecessor after regeneration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.45106d469c notes | supports | ITEM curation: GOLD 'Host-associated &gt; Mammals: Human &gt; Remains &gt; Fossilized remains &gt; Paleofeces' denotes ancient desiccated human feces. Define under UBERON:0001988 (feces) (PMID 22575917; DOI:10.1371/journal.pone.0036407; PMID 34001891; DOI:10.1038/s41586-021-03532-0). Path: Host-associated &gt; Mammals: Human &gt; Remains &gt; Fossilized remains &gt; Paleofeces |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.45106d469c notes | supports | ITEM curation: GOLD 'Host-associated &gt; Mammals: Human &gt; Remains &gt; Fossilized remains &gt; Paleofeces' denotes ancient desiccated human feces. Define under UBERON:0001988 (feces) (PMID 22575917; DOI:10.1371/journal.pone.0036407; PMID 34001891; DOI:10.1038/s41586-021-03532-0). Path: Host-associated &gt; Mammals: Human &gt; Remains &gt; Fossilized remains &gt; Paleofeces |
| E3 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22575917+AND+SRC%3AMED&amp;format=json&amp;resultType=core; old-pmid-1.json | supports | Molecular self-assembly and optical properties. |
| E4 | https://api.crossref.org/works/10.1371/journal.pone.0036407; old-doi.json | supports | Reaction time under varying stimulus intensity. |
| E5 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A34001891+AND+SRC%3AMED&amp;format=json&amp;resultType=core; old-pmid-2.json | supports | Orientation of mechanosensory hair cells. |
| E6 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33981035+AND+SRC%3AMED&amp;format=json&amp;resultType=core; new-pmid.json | supports | Wibowo et al. archaeological sample study. |
| E7 | https://api.crossref.org/works/10.1038/s41586-021-03532-0; new-doi.json | supports | Wibowo DOI already present in the historic notes. |
| E8 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33981035+AND+SRC%3AMED&amp;format=json&amp;resultType=core; wibowo-sample-scope.json | supports | Eight human archaeological specimens, 1,000–2,000 years old, from the southwestern United States and Mexico. |
| E9 | https://gold.jgi.doe.gov/; material-witness-fast.json | supports | Eight separately counted BioSamples Gb0316056–Gb0316063, each identified as human paleofeces. |

## Limits And Additional Notes

- This finding concerns two source notes. The definition’s retained-DNA and parasite qualifications require separate assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T170034Z-human-paleofeces-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Publication evidence for the GOLD human paleofeces habitat definition
started_at: '2026-12-17T17:00:22.608628Z'
finished_at: '2026-12-17T17:00:34.180736Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the four printed identifiers and the original authors’
    sample description against the MED, Crossref and GOLD records.
skill: .claude/skills/curate-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 9318b465c9fd8b9ce310b0ec6d721c2868e71730
  state: git_commit
  inputs:
  - path: curation/causal_graphs/paleofeces.yaml
    sha256: 33eaeafa18f5bd4610c708d154ba5d151f252c809feee2112282368f951b5067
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
  - path: data/habitats/host_associated/coprolite.yaml
    sha256: e494197fb75c909cec9a6355102beeba1805847e5d6f63b26810364b836ae6df
    role: context
  - path: data/habitats/host_associated/paleofeces.yaml
    sha256: 1b770c1a8da3e09a1e49c7b7c1cc94344f794095aa6a6a601a69f44da40ccf2f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T165554Z-paisley-cave-paleofeces-and-burial-sediment/review.yaml
    sha256: f6cfcf3065374a30c29f0cdaf131195d1ae174319ad6d7794224c93054eef3e0
    role: context
targets:
- target_id: habitatmech:GOLD.45106d469c
  kind: generated
  path: data/habitats/host_associated/paleofeces.yaml
  label: human paleofeces
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
scope:
  description: Assess the shared bibliographic citation in the two authoritative source
    notes for GOLD human paleofeces.
  selection: The decision and definition rows use the same four identifiers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.45106d469c
summary: Both notes contain two unrelated PubMed identifiers and one unrelated DOI.
  Their fourth identifier is the Wibowo DOI, which belongs with PMID 33981035.
checks:
- check_id: C1
  name: Strict validation of the GOLD human paleofeces record
  command: just validate-strict data/habitats/host_associated/paleofeces.yaml --out
    /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/human-paleofeces-source-notes/base-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.45106d469c
  summary: The source record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.45106d469c notes
  summary: 'ITEM curation: GOLD ''Host-associated > Mammals: Human > Remains > Fossilized
    remains > Paleofeces'' denotes ancient desiccated human feces. Define under UBERON:0001988
    (feces) (PMID 22575917; DOI:10.1371/journal.pone.0036407; PMID 34001891; DOI:10.1038/s41586-021-03532-0).
    Path: Host-associated > Mammals: Human > Remains > Fossilized remains > Paleofeces'
  snapshot_sha256: 86b5fdc4f5f29a37b01e815f4312a54910fef31dfce85a1e71e4389755e814c9
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.45106d469c notes
  summary: 'ITEM curation: GOLD ''Host-associated > Mammals: Human > Remains > Fossilized
    remains > Paleofeces'' denotes ancient desiccated human feces. Define under UBERON:0001988
    (feces) (PMID 22575917; DOI:10.1371/journal.pone.0036407; PMID 34001891; DOI:10.1038/s41586-021-03532-0).
    Path: Host-associated > Mammals: Human > Remains > Fossilized remains > Paleofeces'
  snapshot_sha256: 5096a41f239b686cf9fc44368e2014380601c05ee44bddced045746f3dcc1f74
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E3
  kind: database
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22575917+AND+SRC%3AMED&format=json&resultType=core
  locator: old-pmid-1.json
  summary: Molecular self-assembly and optical properties.
  snapshot_sha256: b969bcfdc34049d11a5d808c63e2dab905e322dd0a9d1ec81ae624a9b4b6f211
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E4
  kind: database
  reference: https://api.crossref.org/works/10.1371/journal.pone.0036407
  locator: old-doi.json
  summary: Reaction time under varying stimulus intensity.
  snapshot_sha256: a99b6265ef837b6c4617fea95b23940f022868f57af9230899fca21a5c3644c5
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E5
  kind: database
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A34001891+AND+SRC%3AMED&format=json&resultType=core
  locator: old-pmid-2.json
  summary: Orientation of mechanosensory hair cells.
  snapshot_sha256: 4b144cc3c7685cee49fdd9bd56b8f8f66930bb62597cde1bb875ff4459d68bde
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E6
  kind: database
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33981035+AND+SRC%3AMED&format=json&resultType=core
  locator: new-pmid.json
  summary: Wibowo et al. archaeological sample study.
  snapshot_sha256: c506a9cdbf041c4cd75c5dd097eb090055f38a0d115a0dbc4eda08814c57c529
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E7
  kind: database
  reference: https://api.crossref.org/works/10.1038/s41586-021-03532-0
  locator: new-doi.json
  summary: Wibowo DOI already present in the historic notes.
  snapshot_sha256: 9144c3b7205ccc92986b44a0aa04381950cee427eb43f477d4c8225ef630892a
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E8
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33981035+AND+SRC%3AMED&format=json&resultType=core
  locator: wibowo-sample-scope.json
  summary: Eight human archaeological specimens, 1,000–2,000 years old, from the southwestern
    United States and Mexico.
  snapshot_sha256: 6b94f7889054c08ea717be3d69a084ef7bdf37a867c1b6dc95562a5a0d38f8fe
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
- evidence_id: E9
  kind: database
  reference: https://gold.jgi.doe.gov/
  locator: material-witness-fast.json
  summary: Eight separately counted BioSamples Gb0316056–Gb0316063, each identified
    as human paleofeces.
  snapshot_sha256: aa01810a6828899328883abdba9206d97e665f44dfc8c4869344a06d3f7d60ca
  support: supports
  accessed_at: '2026-12-17T17:00:22.608628Z'
assessments:
- assessment_id: A1
  area: evidence
  topic: Identity of the cited publications
  outcome: concern
  summary: Both notes contain two unrelated PubMed identifiers and one unrelated DOI.
    Their fourth identifier is the Wibowo DOI, which belongs with PMID 33981035.
  target_ids:
  - habitatmech:GOLD.45106d469c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
- assessment_id: A2
  area: evidence
  topic: Specimen identity and provenance
  outcome: supported
  summary: Wibowo et al. identified eight ancient human paleofeces specimens in the
    southwestern United States and Mexico. The archived GOLD BioSamples document eight
    specimens in Utah, Arizona and Mexico. The Oregon pair comes from a separate excavation.
  target_ids:
  - habitatmech:GOLD.45106d469c
  evidence_ids:
  - E8
  - E9
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T165554Z-paisley-cave-paleofeces-and-burial-sediment
  relationship: follows_up
limitations:
- This finding concerns two source notes. The definition’s retained-DNA and parasite
  qualifications require separate assessment.
findings:
- severity: major
  certainty: confirmed
  category: evidence
  status: open
  target_ids:
  - habitatmech:GOLD.45106d469c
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
  issue_key: human-paleofeces-source-publication-identity
  title: Three inherited publication identifiers refer to unrelated papers
  description: Both notes contain two unrelated PubMed identifiers and one unrelated
    DOI. Their fourth identifier is the Wibowo DOI, which belongs with PMID 33981035.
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
actions:
- action_id: ACT1
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.45106d469c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
  description: Cite the verified PubMed and DOI pair for the Wibowo human paleofeces
    study in both notes.
  acceptance_checks:
  - Compare the existing and replacement identifiers against their publication metadata.
  - Verify that exactly one notes cell changes in each of the two source tables.
  - Compare the scientific graph, definition and source counts against the reviewed
    predecessor after regeneration.
```
