# Goethite and amorphous phosphate in soil from two archaeological graves at Hungate

- Review: 20261216T142144Z-hungate-grave-soil-mineralogy
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:19:41.256434Z
- Finished UTC: 2026-12-16T14:21:44.639580Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thin sections from the Roman grave contained goethite in soil pores beside the skull. In the Anglo-Scandinavian grave, amorphous phosphate occurred most frequently in soil from the pelvic area.

## Scope And Provenance

Features observed in thin sections of grave soil from C51364 and C53700 at Hungate, York.

Selection: The GOLD source path is Environmental &gt; Terrestrial &gt; Soil &gt; Gravesite, ecosystem 6162. The two Hungate excavations identify grave fill adjacent to the burials and the sampling positions for the intact soil blocks. They provide external examples for this soil owner, independently of the native source population and the separate gravesite sediment owner.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0a8125a01d | data/habitats/terrestrial/gravesite.yaml | generated | gravesite soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0a8125a01d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0a8125a01d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0a8125a01d | The native validation passed. |

## Scientific And Domain Assessments

### Thin-section mineral observations in two Hungate grave soils

evidence: supported. Targets: habitatmech:GOLD.0a8125a01d.

At Hungate in York, investigators collected undisturbed blocks of grave fill at documented positions beside two burials. Table 1 identifies the skull-area block from Roman grave C51364 and the pelvic-area block from Anglo-Scandinavian grave C53700. The investigators examined thin sections of these intact soil blocks by optical microscopy. In the skull-area soil of Roman grave C51364, the authors identified fan-shaped goethite crystals filling voids. Table 2a reports 8% as the semiquantitative estimate for this feature in thin section. In Anglo-Scandinavian grave C53700, the authors identified amorphous phosphate in all examined grave-soil samples. They reported its highest frequency in pelvic-area soil (5–20% in Table 2b). The phosphate occurred as coatings in voids, nodules and impregnations of the fine soil matrix.

## Findings

### F1: The Hungate excavations provide direct observations of soil mineral features at two documented burials

minor / open / confirmed; issue key: hungate-grave-soil-mineralogy.

At Hungate in York, investigators collected undisturbed blocks of grave fill at documented positions beside two burials. Table 1 identifies the skull-area block from Roman grave C51364 and the pelvic-area block from Anglo-Scandinavian grave C53700. The investigators examined thin sections of these intact soil blocks by optical microscopy. In the skull-area soil of Roman grave C51364, the authors identified fan-shaped goethite crystals filling voids. Table 2a reports 8% as the semiquantitative estimate for this feature in thin section. In Anglo-Scandinavian grave C53700, the authors identified amorphous phosphate in all examined grave-soil samples. They reported its highest frequency in pelvic-area soil (5–20% in Table 2b). The phosphate occurred as coatings in voids, nodules and impregnations of the fine soil matrix.

## Recommended Actions And Acceptance Checks

### ACT1

Append the two locality-specific mineral observations, with the original semiquantitative estimates and distinct sampling positions.

- Match the sample codes in Table 1 to the undisturbed blocks and the respective grave fills.
- Check Table 2a for the localized goethite feature and Table 2b for amorphous phosphate, including their reported semiquantitative frequencies.
- Keep the two graves as individual cases and preserve the prior burial experiment, definition, source membership and earlier F1 disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/gravesite.yaml; Native identity and source attestation | supports | The GOLD source path is Environmental &gt; Terrestrial &gt; Soil &gt; Gravesite, ecosystem 6162. The two Hungate excavations identify grave fill adjacent to the burials and the sampling positions for the intact soil blocks. They provide external examples for this soil owner, independently of the native source population and the separate gravesite sediment owner. |
| E2 | https://doi.org/10.1016/j.jas.2018.08.007; Pickering et al. (2018), §§2.1–2.4 and Table 1. Hungate grave contexts, positions and thin-section analysis. | supports | At Hungate in York, investigators collected undisturbed blocks of grave fill at documented positions beside two burials. Table 1 identifies the skull-area block from Roman grave C51364 and the pelvic-area block from Anglo-Scandinavian grave C53700. The investigators examined thin sections of these intact soil blocks by optical microscopy. |
| E3 | https://doi.org/10.1016/j.jas.2018.08.007; Table 2a, C51364, pedofeatures column, and Results and Discussion (manuscript lines 430–432). | supports | In the skull-area soil of Roman grave C51364, the authors identified fan-shaped goethite crystals filling voids. Table 2a reports 8% as the semiquantitative estimate for this feature in thin section. |
| E4 | https://doi.org/10.1016/j.jas.2018.08.007; Table 2b, C53700, pedofeatures column; text accompanying the two soil mineral descriptions. | supports | In Anglo-Scandinavian grave C53700, the authors identified amorphous phosphate in all examined grave-soil samples. They reported its highest frequency in pelvic-area soil (5–20% in Table 2b). The phosphate occurred as coatings in voids, nodules and impregnations of the fine soil matrix. |

## Limits And Additional Notes

- One grave per archaeological period was selected for this comparison. The sampled positions belong to individual graves and do not replicate the period or a burial treatment.
- Sections 2.3–2.4 describe optical microscopy and semiquantitative estimation of soil features. The percentages express local thin-section estimates. The authors do not give an elemental or mineral mass fraction, counted-pore denominator, uncertainty interval or rate of formation for these entries.
- Table 1 identifies Roman upper and lower fill controls C2 and C3 as thin-section samples. The listed Anglo-Scandinavian C1–C3 controls lack that designation. The two reported soil features do not establish a controlled relative difference between the periods or a geochemical cause.
- Table 2b identifies amorphous phosphate without a named calcium phosphate species. The separately discussed bone-associated vivianite occurrence is outside the selected soil features.
- The Roman grave was cut by a later feature. Mineral origin, changing redox conditions and mineral formation chronology are interpretations beyond the optical observations recorded here.
- The GOLD source path is Environmental &gt; Terrestrial &gt; Soil &gt; Gravesite, ecosystem 6162. The two Hungate excavations identify grave fill adjacent to the burials and the sampling positions for the intact soil blocks. They provide external examples for this soil owner, independently of the native source population and the separate gravesite sediment owner.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T142144Z-hungate-grave-soil-mineralogy
kind: record
repository: CultureBotAI/HabitatMech
title: Goethite and amorphous phosphate in soil from two archaeological graves at
  Hungate
started_at: '2026-12-16T14:19:41.256434Z'
finished_at: '2026-12-16T14:21:44.639580Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original site, sampling and petrographic account and
    both table images. An independent reader confirmed the two mineral observations,
    percentages, material and limits of the controls.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Thin sections from the Roman grave contained goethite in soil pores beside
  the skull. In the Anglo-Scandinavian grave, amorphous phosphate occurred most frequently
  in soil from the pelvic area.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/gravesite.yaml
    sha256: b2eb7b0156341eee953eb33dcb1d496d8b53a3265217757173612fa93a5c28ec
    role: target
  - path: reviews/structured/20261210T225151Z-gravesite-soil-burial-audit/review.yaml
    sha256: d3a9cd06e9d11f92a4005076f5b8c94ccade2fe87ae0f7d506170906a4d909e2
    role: context
  - path: reviews/structured/20261210T230242Z-gravesite-soil-applied-burial/review.yaml
    sha256: 1cd8fee149a728a2bda502d1974adb414d585a688603e849018e7fd0d2581a7b
    role: context
targets:
- target_id: habitatmech:GOLD.0a8125a01d
  label: gravesite soil
  path: data/habitats/terrestrial/gravesite.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gravesite.yaml
    role: Authoritative study graph
scope:
  description: Features observed in thin sections of grave soil from C51364 and C53700
    at Hungate, York.
  selection: The GOLD source path is Environmental > Terrestrial > Soil > Gravesite,
    ecosystem 6162. The two Hungate excavations identify grave fill adjacent to the
    burials and the sampling positions for the intact soil blocks. They provide external
    examples for this soil owner, independently of the native source population and
    the separate gravesite sediment owner.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0a8125a01d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/gravesite.yaml
  locator: Native identity and source attestation
  summary: The GOLD source path is Environmental > Terrestrial > Soil > Gravesite,
    ecosystem 6162. The two Hungate excavations identify grave fill adjacent to the
    burials and the sampling positions for the intact soil blocks. They provide external
    examples for this soil owner, independently of the native source population and
    the separate gravesite sediment owner.
  snapshot_sha256: b2eb7b0156341eee953eb33dcb1d496d8b53a3265217757173612fa93a5c28ec
  accessed_at: '2026-12-16T14:21:44.639580Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jas.2018.08.007
  locator: Pickering et al. (2018), §§2.1–2.4 and Table 1. Hungate grave contexts,
    positions and thin-section analysis.
  summary: At Hungate in York, investigators collected undisturbed blocks of grave
    fill at documented positions beside two burials. Table 1 identifies the skull-area
    block from Roman grave C51364 and the pelvic-area block from Anglo-Scandinavian
    grave C53700. The investigators examined thin sections of these intact soil blocks
    by optical microscopy.
  snapshot_sha256: e6943dbe78fb5eca300c15b784503ad288a1fed8759eb24f5b587d3cadffcae3
  accessed_at: '2026-12-16T14:21:44.639580Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jas.2018.08.007
  locator: Table 2a, C51364, pedofeatures column, and Results and Discussion (manuscript
    lines 430–432).
  summary: In the skull-area soil of Roman grave C51364, the authors identified fan-shaped
    goethite crystals filling voids. Table 2a reports 8% as the semiquantitative estimate
    for this feature in thin section.
  snapshot_sha256: c9762dec8981de2e8ed412095b59a8086c2b67ab4e067f77a04ff0788f068d26
  accessed_at: '2026-12-16T14:21:44.639580Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.jas.2018.08.007
  locator: Table 2b, C53700, pedofeatures column; text accompanying the two soil mineral
    descriptions.
  summary: In Anglo-Scandinavian grave C53700, the authors identified amorphous phosphate
    in all examined grave-soil samples. They reported its highest frequency in pelvic-area
    soil (5–20% in Table 2b). The phosphate occurred as coatings in voids, nodules
    and impregnations of the fine soil matrix.
  snapshot_sha256: 503da9a1af034633939ff70baf160a861a3a7768fc204084cb24a929504dff07
  accessed_at: '2026-12-16T14:21:44.639580Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/gravesite.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hungate-grave-soil-mineralogy/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hungate-grave-soil-mineralogy/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hungate-grave-soil-mineralogy/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Thin-section mineral observations in two Hungate grave soils
  outcome: supported
  summary: At Hungate in York, investigators collected undisturbed blocks of grave
    fill at documented positions beside two burials. Table 1 identifies the skull-area
    block from Roman grave C51364 and the pelvic-area block from Anglo-Scandinavian
    grave C53700. The investigators examined thin sections of these intact soil blocks
    by optical microscopy. In the skull-area soil of Roman grave C51364, the authors
    identified fan-shaped goethite crystals filling voids. Table 2a reports 8% as
    the semiquantitative estimate for this feature in thin section. In Anglo-Scandinavian
    grave C53700, the authors identified amorphous phosphate in all examined grave-soil
    samples. They reported its highest frequency in pelvic-area soil (5–20% in Table
    2b). The phosphate occurred as coatings in voids, nodules and impregnations of
    the fine soil matrix.
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hungate-grave-soil-mineralogy
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Hungate excavations provide direct observations of soil mineral features
    at two documented burials
  description: At Hungate in York, investigators collected undisturbed blocks of grave
    fill at documented positions beside two burials. Table 1 identifies the skull-area
    block from Roman grave C51364 and the pelvic-area block from Anglo-Scandinavian
    grave C53700. The investigators examined thin sections of these intact soil blocks
    by optical microscopy. In the skull-area soil of Roman grave C51364, the authors
    identified fan-shaped goethite crystals filling voids. Table 2a reports 8% as
    the semiquantitative estimate for this feature in thin section. In Anglo-Scandinavian
    grave C53700, the authors identified amorphous phosphate in all examined grave-soil
    samples. They reported its highest frequency in pelvic-area soil (5–20% in Table
    2b). The phosphate occurred as coatings in voids, nodules and impregnations of
    the fine soil matrix.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gravesite.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the two locality-specific mineral observations, with the original
    semiquantitative estimates and distinct sampling positions.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the sample codes in Table 1 to the undisturbed blocks and the respective
    grave fills.
  - Check Table 2a for the localized goethite feature and Table 2b for amorphous phosphate,
    including their reported semiquantitative frequencies.
  - Keep the two graves as individual cases and preserve the prior burial experiment,
    definition, source membership and earlier F1 disposition.
  target_ids:
  - habitatmech:GOLD.0a8125a01d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gravesite.yaml
    role: Authoritative study graph
limitations:
- One grave per archaeological period was selected for this comparison. The sampled
  positions belong to individual graves and do not replicate the period or a burial
  treatment.
- Sections 2.3–2.4 describe optical microscopy and semiquantitative estimation of
  soil features. The percentages express local thin-section estimates. The authors
  do not give an elemental or mineral mass fraction, counted-pore denominator, uncertainty
  interval or rate of formation for these entries.
- Table 1 identifies Roman upper and lower fill controls C2 and C3 as thin-section
  samples. The listed Anglo-Scandinavian C1–C3 controls lack that designation. The
  two reported soil features do not establish a controlled relative difference between
  the periods or a geochemical cause.
- Table 2b identifies amorphous phosphate without a named calcium phosphate species.
  The separately discussed bone-associated vivianite occurrence is outside the selected
  soil features.
- The Roman grave was cut by a later feature. Mineral origin, changing redox conditions
  and mineral formation chronology are interpretations beyond the optical observations
  recorded here.
- The GOLD source path is Environmental > Terrestrial > Soil > Gravesite, ecosystem
  6162. The two Hungate excavations identify grave fill adjacent to the burials and
  the sampling positions for the intact soil blocks. They provide external examples
  for this soil owner, independently of the native source population and the separate
  gravesite sediment owner.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T230242Z-gravesite-soil-applied-burial
  relationship: The earlier follow-up resolved F1 on two native citation notes and
    recorded the Carter burial experiment. The Hungate field study adds soil micromorphology
    from two individual historic graves.
```
