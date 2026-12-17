# Publication identities in the source notes for optical instrument surface

- Review: 20261217T120337Z-optical-instruments-source-citation-identities
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:03:31.797968Z
- Finished UTC: 2026-12-17T12:03:37.608561Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The PMID in both notes identifies a paper on quinolone resistance. The supplied DOI identifies a separate paper on a fungal cell-cycle response. Neither publication studied the optical instrument surface habitat.

## Scope And Provenance

The evidence notes attached to this manufactured surface.

Selection: habitatmech:GOLD.123d347b7f carries the same two identifiers in its decision and definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.123d347b7f | data/habitats/engineered/optical_instruments.yaml | generated | optical instrument surface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Check the source row, both notes and the PubMed records | passed | True | habitatmech:GOLD.123d347b7f | Both source notes and both PubMed title and DOI pairs were checked against their exact identifiers. |

## Scientific And Domain Assessments

### Publication identity and source scope

evidence: concern. Targets: habitatmech:GOLD.123d347b7f.

The PMID in both notes identifies a paper on quinolone resistance. The supplied DOI identifies a separate paper on a fungal cell-cycle response. Neither publication studied the optical instrument surface habitat. Museum binocular eyepieces provide a published example of a sampled optical instrument surface (DOI:10.3390/app11125351).

## Findings

### F1: The decision and definition cite unrelated articles

major / open / confirmed; issue key: optical-instruments-unrelated-pmid-and-doi-in-source-notes.

The PMID in both notes identifies a paper on quinolone resistance. The supplied DOI identifies a separate paper on a fungal cell-cycle response. Neither publication studied the optical instrument surface habitat.

## Recommended Actions And Acceptance Checks

### ACT1

Replace the two notes with the source-bounded account for optical instrument surface.

- Read back both notes and verify all other fields of the two keyed rows.
- Regenerate the habitat and compare all record fields outside the two derived event descriptions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.123d347b7f, notes column | supports | The keyed note cites PMID 28119674 together with DOI 10.3389/fmicb.2016.02133. |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.123d347b7f, notes column | supports | The keyed note cites PMID 28119674 together with DOI 10.3389/fmicb.2016.02133. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/28119674/; NCBI PubMed summary, title and DOI fields | supports | Characteristics of Quinolone Resistance in Escherichia coli Isolates from Humans, Animals, and the Environment in the Czech Republic. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/28111572/; NCBI PubMed summary, title and DOI fields | supports | The Hog1 MAP Kinase Promotes the Recovery from Cell Cycle Arrest Induced by Hydrogen Peroxide in Candida albicans. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Engineered &gt; Industrial production &gt; Engineered product &gt; Optical Instruments | supports | The frozen row contains gold.ecosystem:8311&#124;gold.ecosystem:8312 and reports zero counts for all three assertion units. |
| E6 | reviews/structured/20261009T185455Z-optical_instruments/review.yaml; Native identity and scope review | supports | Qualified pass: manufactured optical instruments are plausible physical habitats and retain a conservative ungrounded source identity. Direct fungal sampling of binocular eyepieces supports habitat plausibility, not every instrument, manufacturing context or class-wide biological trait. |
| E7 | reviews/structured/20261009T185455Z-optical_instruments/review.yaml; Primary-source assessment S1 | supports | The study removed fungal-contaminated eyepieces from used museum binoculars in northern Vietnam and sampled their surfaces for culture. Supports a particular manufactured optical habitat; no genus abundance, growth condition or corrosion mechanism is generalized. |

## Limits And Additional Notes

- The frozen source identifies a class and its context. The source row records no specimens.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T120337Z-optical-instruments-source-citation-identities
kind: record
repository: CultureBotAI/HabitatMech
title: Publication identities in the source notes for optical instrument surface
started_at: '2026-12-17T12:03:31.797968Z'
finished_at: '2026-12-17T12:03:37.608561Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the identifiers separately in PubMed and inspected
    the native source row, both curation tables and the earlier record review.
skill: .claude/skills/curate-yaml-record/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The PMID in both notes identifies a paper on quinolone resistance. The supplied
  DOI identifies a separate paper on a fungal cell-cycle response. Neither publication
  studied the optical instrument surface habitat.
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
  - path: data/habitats/engineered/optical_instruments.yaml
    sha256: a7d72b6990f716e15e8071ecbdc9ce81897c950046e86ae6d7471456f50f393a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261009T185455Z-optical_instruments/review.yaml
    sha256: 6c2bf93d7b67386e8d970a8841ce347a94db4db0f49cd6654a8bb67363192b8d
    role: context
targets:
- target_id: habitatmech:GOLD.123d347b7f
  path: data/habitats/engineered/optical_instruments.yaml
  label: optical instrument surface
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition note
scope:
  description: The evidence notes attached to this manufactured surface.
  selection: habitatmech:GOLD.123d347b7f carries the same two identifiers in its decision
    and definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.123d347b7f
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.123d347b7f, notes column
  summary: The keyed note cites PMID 28119674 together with DOI 10.3389/fmicb.2016.02133.
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: 5152ba1e92c215268ef0bea4402ff5a483de1f6b71c6411752837539202d1a3b
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.123d347b7f, notes column
  summary: The keyed note cites PMID 28119674 together with DOI 10.3389/fmicb.2016.02133.
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: 07fb0610c62151ee72ee506b1f79168933120aacb188483ce29e7ec05c49cbb5
  support: supports
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28119674/
  locator: NCBI PubMed summary, title and DOI fields
  summary: Characteristics of Quinolone Resistance in Escherichia coli Isolates from
    Humans, Animals, and the Environment in the Czech Republic.
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: e782f494b83f1909f24569ca1fcdcdbff91fde749611024b2dced49efd915e3c
  support: supports
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/28111572/
  locator: NCBI PubMed summary, title and DOI fields
  summary: The Hog1 MAP Kinase Promotes the Recovery from Cell Cycle Arrest Induced
    by Hydrogen Peroxide in Candida albicans.
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: e782f494b83f1909f24569ca1fcdcdbff91fde749611024b2dced49efd915e3c
  support: supports
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Engineered > Industrial production > Engineered product > Optical Instruments
  summary: The frozen row contains gold.ecosystem:8311|gold.ecosystem:8312 and reports
    zero counts for all three assertion units.
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: 77b83a55f46c782b538b7f05e0ef9bf0c94952f1e8eadb973c9459bbb758b71c
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261009T185455Z-optical_instruments/review.yaml
  locator: Native identity and scope review
  summary: 'Qualified pass: manufactured optical instruments are plausible physical
    habitats and retain a conservative ungrounded source identity. Direct fungal sampling
    of binocular eyepieces supports habitat plausibility, not every instrument, manufacturing
    context or class-wide biological trait.'
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: 6c2bf93d7b67386e8d970a8841ce347a94db4db0f49cd6654a8bb67363192b8d
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261009T185455Z-optical_instruments/review.yaml
  locator: Primary-source assessment S1
  summary: The study removed fungal-contaminated eyepieces from used museum binoculars
    in northern Vietnam and sampled their surfaces for culture. Supports a particular
    manufactured optical habitat; no genus abundance, growth condition or corrosion
    mechanism is generalized.
  accessed_at: '2026-12-17T12:03:31.797968Z'
  snapshot_sha256: 6c2bf93d7b67386e8d970a8841ce347a94db4db0f49cd6654a8bb67363192b8d
  support: supports
checks:
- check_id: C1
  name: Check the source row, both notes and the PubMed records
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.123d347b7f
  summary: Both source notes and both PubMed title and DOI pairs were checked against
    their exact identifiers.
assessments:
- assessment_id: A1
  area: evidence
  topic: Publication identity and source scope
  outcome: concern
  summary: The PMID in both notes identifies a paper on quinolone resistance. The
    supplied DOI identifies a separate paper on a fungal cell-cycle response. Neither
    publication studied the optical instrument surface habitat. Museum binocular eyepieces
    provide a published example of a sampled optical instrument surface (DOI:10.3390/app11125351).
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.123d347b7f
findings:
- finding_id: F1
  issue_key: optical-instruments-unrelated-pmid-and-doi-in-source-notes
  severity: major
  status: open
  certainty: confirmed
  category: evidence
  title: The decision and definition cite unrelated articles
  description: The PMID in both notes identifies a paper on quinolone resistance.
    The supplied DOI identifies a separate paper on a fungal cell-cycle response.
    Neither publication studied the optical instrument surface habitat.
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.123d347b7f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition note
actions:
- action_id: ACT1
  description: Replace the two notes with the source-bounded account for optical instrument
    surface.
  acceptance_checks:
  - Read back both notes and verify all other fields of the two keyed rows.
  - Regenerate the habitat and compare all record fields outside the two derived event
    descriptions.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.123d347b7f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition note
limitations:
- The frozen source identifies a class and its context. The source row records no
  specimens.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261009T185455Z-optical_instruments
  relationship: follows_up
```
