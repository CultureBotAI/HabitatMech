# How the thoracic shield closes around a Sicilian pill millipede

- Review: 20261218T090342Z-sicilian-pill-millipede-thoracic-shield-and-volvation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:01:47.463956Z
- Finished UTC: 2026-12-18T09:03:42.639258Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Field photographs and electron micrographs connect the shape of the thoracic cuticle to the position of adjacent body plates during rolling. The animals were collected chiefly in leaf litter or under small stones.

## Scope And Provenance

The anterior shield of Eupeyerimhoffia archimedis from deciduous forests near Ferla and Palazzolo Acreide, Sicily.

Selection: The native path specifies the anterior myriapod cuticle. The authors directly identify the thoracic shield of a forest-floor millipede and distinguish it from the other tergites. The inherited PMID 33055096 is a bacterial genome reconstruction paper and was excluded from this graph. The frozen leaf reports no specimen count.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c3baf2135f | data/habitats/host_associated/thoracic_segments.yaml | generated | myriapod thoracic segment cuticle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c3baf2135f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c3baf2135f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c3baf2135f | The native validation passed. |

## Scientific And Domain Assessments

### Contact surfaces in the thoracic cuticle of a forest-floor millipede

evidence: supported. Targets: habitatmech:GOLD.c3baf2135f.

The authors collected Sicilian pill millipedes during the day, principally in deciduous-forest leaf litter or under stones. They examined the shield separately from other tergites. The marginal furrow widens towards the sides and narrows toward the midline. The authors describe three median striae and fine setae recessed into the cuticle. The ventral lobe had seven depressions along its anterior margin and one at the posterior margin. Figure 4 identifies the imaged specimen as male. The pegs on the underside of the tergites fit into the depressions on the shield. The SEM panels identify the two opposing structures separately. The ends of the tergites lay on top of the shield lobe in the rolled animal. The authors photographed a rolled female in the field. They did not measure the force that closed the animal.

## Findings

### F1: The anterior cuticle record lacks the Sicilian millipede shield observations

minor / open / confirmed; issue key: sicilian-pill-millipede-thoracic-shield-and-volvation.

The authors collected Sicilian pill millipedes during the day, principally in deciduous-forest leaf litter or under stones. They examined the shield separately from other tergites. The marginal furrow widens towards the sides and narrows toward the midline. The authors describe three median striae and fine setae recessed into the cuticle. The ventral lobe had seven depressions along its anterior margin and one at the posterior margin. Figure 4 identifies the imaged specimen as male. The pegs on the underside of the tergites fit into the depressions on the shield. The SEM panels identify the two opposing structures separately. The ends of the tergites lay on top of the shield lobe in the rolled animal. The authors photographed a rolled female in the field. They did not measure the force that closed the animal.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field observation of volvation and the microscopy of its cuticular contact surfaces.

- Locate the shield, underside depressions and opposing tergite pegs in the redescription and Figure 4.
- Keep the in-situ female observation separate from the male SEM and the specimen series from two localities.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/thoracic_segments.yaml; Native identity and source attestation | supports | The native path specifies the anterior myriapod cuticle. The authors directly identify the thoracic shield of a forest-floor millipede and distinguish it from the other tergites. The inherited PMID 33055096 is a bacterial genome reconstruction paper and was excluded from this graph. The frozen leaf reports no specimen count. |
| E2 | https://doi.org/10.3897/zookeys.510.8675; Methods, Material examined, and Ecology | supports | The authors collected Sicilian pill millipedes during the day, principally in deciduous-forest leaf litter or under stones. They examined the shield separately from other tergites. |
| E3 | https://doi.org/10.3897/zookeys.510.8675; Redescription and Figure 4A–C | supports | The marginal furrow widens towards the sides and narrows toward the midline. The authors describe three median striae and fine setae recessed into the cuticle. |
| E4 | https://doi.org/10.3897/zookeys.510.8675; Redescription, Figure 4 and its SEM legend | supports | The ventral lobe had seven depressions along its anterior margin and one at the posterior margin. Figure 4 identifies the imaged specimen as male. |
| E5 | https://doi.org/10.3897/zookeys.510.8675; Volvation and Figure 4B–F | supports | The pegs on the underside of the tergites fit into the depressions on the shield. The SEM panels identify the two opposing structures separately. |
| E6 | https://doi.org/10.3897/zookeys.510.8675; Volvation, Figure 1A and Figure 4 | supports | The ends of the tergites lay on top of the shield lobe in the rolled animal. The authors photographed a rolled female in the field. They did not measure the force that closed the animal. |

## Limits And Additional Notes

- The live rolled posture is illustrated for a female. Figure 4 shows the male cuticle, and the authors report too few specimens to assess morphological variation.
- This anatomical study examined the surfaces that meet during rolling. Microbial colonization and resistance to predation were outside its measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T090342Z-sicilian-pill-millipede-thoracic-shield-and-volvation
kind: record
repository: CultureBotAI/HabitatMech
title: How the thoracic shield closes around a Sicilian pill millipede
started_at: '2026-12-18T09:01:47.463956Z'
finished_at: '2026-12-18T09:03:42.639258Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the named anatomical surface and raw GOLD path with
    the original study figures and collection design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Field photographs and electron micrographs connect the shape of the thoracic
  cuticle to the position of adjacent body plates during rolling. The animals were
  collected chiefly in leaf litter or under small stones.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/thoracic_segments.yaml
    sha256: 637a9e0d139136db73a346d752d875248d865a858d5e1b9e732753feb836177f
    role: target
targets:
- target_id: habitatmech:GOLD.c3baf2135f
  label: myriapod thoracic segment cuticle
  path: data/habitats/host_associated/thoracic_segments.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/thoracic_segments.yaml
    role: Authoritative study graph
scope:
  description: The anterior shield of Eupeyerimhoffia archimedis from deciduous forests
    near Ferla and Palazzolo Acreide, Sicily.
  selection: The native path specifies the anterior myriapod cuticle. The authors
    directly identify the thoracic shield of a forest-floor millipede and distinguish
    it from the other tergites. The inherited PMID 33055096 is a bacterial genome
    reconstruction paper and was excluded from this graph. The frozen leaf reports
    no specimen count.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c3baf2135f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/thoracic_segments.yaml
  locator: Native identity and source attestation
  summary: The native path specifies the anterior myriapod cuticle. The authors directly
    identify the thoracic shield of a forest-floor millipede and distinguish it from
    the other tergites. The inherited PMID 33055096 is a bacterial genome reconstruction
    paper and was excluded from this graph. The frozen leaf reports no specimen count.
  snapshot_sha256: 637a9e0d139136db73a346d752d875248d865a858d5e1b9e732753feb836177f
  accessed_at: '2026-12-18T09:03:42.639258Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3897/zookeys.510.8675
  locator: Methods, Material examined, and Ecology
  summary: The authors collected Sicilian pill millipedes during the day, principally
    in deciduous-forest leaf litter or under stones. They examined the shield separately
    from other tergites.
  snapshot_sha256: ffde5e6b292b37fd8b311032c7c374cdeee1370bc9ea0f7ea3ee7f52a3f030ac
  accessed_at: '2026-12-18T09:03:42.639258Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3897/zookeys.510.8675
  locator: Redescription and Figure 4A–C
  summary: The marginal furrow widens towards the sides and narrows toward the midline.
    The authors describe three median striae and fine setae recessed into the cuticle.
  snapshot_sha256: ffde5e6b292b37fd8b311032c7c374cdeee1370bc9ea0f7ea3ee7f52a3f030ac
  accessed_at: '2026-12-18T09:03:42.639258Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3897/zookeys.510.8675
  locator: Redescription, Figure 4 and its SEM legend
  summary: The ventral lobe had seven depressions along its anterior margin and one
    at the posterior margin. Figure 4 identifies the imaged specimen as male.
  snapshot_sha256: ffde5e6b292b37fd8b311032c7c374cdeee1370bc9ea0f7ea3ee7f52a3f030ac
  accessed_at: '2026-12-18T09:03:42.639258Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3897/zookeys.510.8675
  locator: Volvation and Figure 4B–F
  summary: The pegs on the underside of the tergites fit into the depressions on the
    shield. The SEM panels identify the two opposing structures separately.
  snapshot_sha256: ffde5e6b292b37fd8b311032c7c374cdeee1370bc9ea0f7ea3ee7f52a3f030ac
  accessed_at: '2026-12-18T09:03:42.639258Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3897/zookeys.510.8675
  locator: Volvation, Figure 1A and Figure 4
  summary: The ends of the tergites lay on top of the shield lobe in the rolled animal.
    The authors photographed a rolled female in the field. They did not measure the
    force that closed the animal.
  snapshot_sha256: ffde5e6b292b37fd8b311032c7c374cdeee1370bc9ea0f7ea3ee7f52a3f030ac
  accessed_at: '2026-12-18T09:03:42.639258Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/thoracic_segments.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c3baf2135f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dhaka-chip-field-c384/.temp/sicilian-pill-millipede-thoracic-shield-and-volvation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c3baf2135f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dhaka-chip-field-c384/.temp/sicilian-pill-millipede-thoracic-shield-and-volvation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dhaka-chip-field-c384/.temp/sicilian-pill-millipede-thoracic-shield-and-volvation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c3baf2135f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Contact surfaces in the thoracic cuticle of a forest-floor millipede
  outcome: supported
  summary: The authors collected Sicilian pill millipedes during the day, principally
    in deciduous-forest leaf litter or under stones. They examined the shield separately
    from other tergites. The marginal furrow widens towards the sides and narrows
    toward the midline. The authors describe three median striae and fine setae recessed
    into the cuticle. The ventral lobe had seven depressions along its anterior margin
    and one at the posterior margin. Figure 4 identifies the imaged specimen as male.
    The pegs on the underside of the tergites fit into the depressions on the shield.
    The SEM panels identify the two opposing structures separately. The ends of the
    tergites lay on top of the shield lobe in the rolled animal. The authors photographed
    a rolled female in the field. They did not measure the force that closed the animal.
  target_ids:
  - habitatmech:GOLD.c3baf2135f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: sicilian-pill-millipede-thoracic-shield-and-volvation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The anterior cuticle record lacks the Sicilian millipede shield observations
  description: The authors collected Sicilian pill millipedes during the day, principally
    in deciduous-forest leaf litter or under stones. They examined the shield separately
    from other tergites. The marginal furrow widens towards the sides and narrows
    toward the midline. The authors describe three median striae and fine setae recessed
    into the cuticle. The ventral lobe had seven depressions along its anterior margin
    and one at the posterior margin. Figure 4 identifies the imaged specimen as male.
    The pegs on the underside of the tergites fit into the depressions on the shield.
    The SEM panels identify the two opposing structures separately. The ends of the
    tergites lay on top of the shield lobe in the rolled animal. The authors photographed
    a rolled female in the field. They did not measure the force that closed the animal.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.c3baf2135f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/thoracic_segments.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field observation of volvation and the microscopy of its cuticular
    contact surfaces.
  finding_ids:
  - F1
  acceptance_checks:
  - Locate the shield, underside depressions and opposing tergite pegs in the redescription
    and Figure 4.
  - Keep the in-situ female observation separate from the male SEM and the specimen
    series from two localities.
  target_ids:
  - habitatmech:GOLD.c3baf2135f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/thoracic_segments.yaml
    role: Authoritative study graph
limitations:
- The live rolled posture is illustrated for a female. Figure 4 shows the male cuticle,
  and the authors report too few specimens to assess morphological variation.
- This anatomical study examined the surfaces that meet during rolling. Microbial
  colonization and resistance to predation were outside its measurements.
related_reviews: []
```
