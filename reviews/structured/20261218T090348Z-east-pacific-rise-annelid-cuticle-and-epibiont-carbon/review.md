# Attachment and isotopic composition of Pompeii worm surface communities

- Review: 20261218T090348Z-east-pacific-rise-annelid-cuticle-and-epibiont-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:01:47.511068Z
- Finished UTC: 2026-12-18T09:03:48.341623Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microscopy located bacteria on the worm cuticle and on structures projecting between its segments. A later study measured natural carbon and nitrogen isotope ratios in the external biomass. The carbon data support a carbon-fixation hypothesis for the community.

## Scope And Provenance

Surface epibionts on East Pacific Rise alvinellids, with microscopy and a separate isotope comparison from three Pompeii worms.

Selection: The native path identifies epibionts on an annelid cuticle. Two independent East Pacific Rise studies distinguish external worm material from tube-wall and free-living microorganisms. Neither the inherited calf-behavior PMID 24324609 nor the ecological-network DOI 10.1371/journal.pone.0081694 supports this anatomy. The frozen leaf reports no specimen count.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d0cebee7db | data/habitats/host_associated/epibionts.yaml | generated | annelid cuticle epibiont environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d0cebee7db | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d0cebee7db | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d0cebee7db | The native validation passed. |

## Scientific And Domain Assessments

### Attachment and community isotope measurements on the annelid cuticle

evidence: supported. Targets: habitatmech:GOLD.d0cebee7db.

Gaill and colleagues examined dorsal surfaces from two East Pacific Rise collections in 1979 and 1982 at about 2,600 m depth. Their images distinguish the animal surface from the worm tube. Rods about 1.2 µm long and 0.3–0.6 µm wide were joined to the cuticle by fine filaments. These are morphological identifications. Fibrils and organic material formed axes that projected away from the host between body segments. Microscopy showed rods, coccoid cells and filaments around the axes. Some cells were embedded in matrix. The hirsuta specimens had numerous dorsal epidermal expansions. Gaill and colleagues distinguished these from the modified posterior parapodia in caudata specimens. Bacterial filaments about 100–200 µm long attached to the dorsal projections on the hirsuta material. Worms collected at 9°N in 2002 provided the dorsal epibiont material. The authors analyzed biomass from three different worms, each in duplicate. Community δ¹³C ranged from −9.3 to −8.9‰. These were natural isotope abundances. The same samples had δ¹⁵N values from 2.1 to 2.4‰. The authors compared this range with vent primary producers. The isotope range and independent evidence of expressed metabolic markers supported reductive TCA activity in part of the community. No pathway-specific fixation rate was measured.

## Findings

### F1: The annelid record lacks surface attachment and epibiont isotope measurements

minor / open / confirmed; issue key: east-pacific-rise-annelid-cuticle-and-epibiont-carbon.

Gaill and colleagues examined dorsal surfaces from two East Pacific Rise collections in 1979 and 1982 at about 2,600 m depth. Their images distinguish the animal surface from the worm tube. Rods about 1.2 µm long and 0.3–0.6 µm wide were joined to the cuticle by fine filaments. These are morphological identifications. Fibrils and organic material formed axes that projected away from the host between body segments. Microscopy showed rods, coccoid cells and filaments around the axes. Some cells were embedded in matrix. The hirsuta specimens had numerous dorsal epidermal expansions. Gaill and colleagues distinguished these from the modified posterior parapodia in caudata specimens. Bacterial filaments about 100–200 µm long attached to the dorsal projections on the hirsuta material. Worms collected at 9°N in 2002 provided the dorsal epibiont material. The authors analyzed biomass from three different worms, each in duplicate. Community δ¹³C ranged from −9.3 to −8.9‰. These were natural isotope abundances. The same samples had δ¹⁵N values from 2.1 to 2.4‰. The authors compared this range with vent primary producers. The isotope range and independent evidence of expressed metabolic markers supported reductive TCA activity in part of the community. No pathway-specific fixation rate was measured.

## Recommended Actions And Acceptance Checks

### ACT1

Add surface attachment and independent carbon and nitrogen isotope measurements from East Pacific Rise worms.

- Verify the site of attachment and dimensions in the original micrographs and distinguish the historical forms.
- Read the isotope results and methods in Campbell et al. and distinguish community-scale inference from a measured carbon flux.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/epibionts.yaml; Native identity and source attestation | supports | The native path identifies epibionts on an annelid cuticle. Two independent East Pacific Rise studies distinguish external worm material from tube-wall and free-living microorganisms. Neither the inherited calf-behavior PMID 24324609 nor the ecological-network DOI 10.1371/journal.pone.0081694 supports this anatomy. The frozen leaf reports no specimen count. |
| E2 | https://doi.org/10.1007/BF02011249; Material and Methods, Figures 1–2 | supports | Gaill and colleagues examined dorsal surfaces from two East Pacific Rise collections in 1979 and 1982 at about 2,600 m depth. Their images distinguish the animal surface from the worm tube. |
| E3 | https://doi.org/10.1007/BF02011249; Tegument bacteria, p. 133 and Figure 2B–F | supports | Rods about 1.2 µm long and 0.3–0.6 µm wide were joined to the cuticle by fine filaments. These are morphological identifications. |
| E4 | https://doi.org/10.1007/BF02011249; Clumplike bacteria, pp. 133–134 and Figure 3A–B | supports | Fibrils and organic material formed axes that projected away from the host between body segments. |
| E5 | https://doi.org/10.1007/BF02011249; Figure 3A–G and accompanying Results | supports | Microscopy showed rods, coccoid cells and filaments around the axes. Some cells were embedded in matrix. |
| E6 | https://doi.org/10.1007/BF02011249; Figures 1A and 4A–B | supports | The hirsuta specimens had numerous dorsal epidermal expansions. Gaill and colleagues distinguished these from the modified posterior parapodia in caudata specimens. |
| E7 | https://doi.org/10.1007/BF02011249; Bacteria associated with dorsal expansions, pp. 133–135 and Figure 4 | supports | Bacterial filaments about 100–200 µm long attached to the dorsal projections on the hirsuta material. |
| E8 | https://doi.org/10.1128/AEM.69.9.5070-5078.2003; Campbell et al., Stable isotope analysis and determination of eukaryotic contamination | supports | Worms collected at 9°N in 2002 provided the dorsal epibiont material. The authors analyzed biomass from three different worms, each in duplicate. |
| E9 | https://doi.org/10.1128/AEM.69.9.5070-5078.2003; Campbell et al., stable isotope Results | supports | Community δ¹³C ranged from −9.3 to −8.9‰. These were natural isotope abundances. |
| E10 | https://doi.org/10.1128/AEM.69.9.5070-5078.2003; Campbell et al., stable isotope Results | supports | The same samples had δ¹⁵N values from 2.1 to 2.4‰. The authors compared this range with vent primary producers. |
| E11 | https://doi.org/10.1128/AEM.69.9.5070-5078.2003; Campbell et al., isotope Results and Discussion | supports | The isotope range and independent evidence of expressed metabolic markers supported reductive TCA activity in part of the community. No pathway-specific fixation rate was measured. |
| E12 | https://doi.org/10.1128/AEM.69.9.5070-5078.2003; NLM bibliographic record and authors’ abstract | supports | The authors report a metabolic interpretation for the dorsal epibiont community. The isotope ranges in the full-text Results were checked separately. |

## Limits And Additional Notes

- Gaill and colleagues used the historical forms hirsuta and caudata. Lengths of filaments from the dorsal projections refer to their hirsuta material.
- Campbell and colleagues analyzed three worms in duplicate. Community isotope ratios cannot identify the pathway in a single cell or quantify carbon transfer to the host.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T090348Z-east-pacific-rise-annelid-cuticle-and-epibiont-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Attachment and isotopic composition of Pompeii worm surface communities
started_at: '2026-12-18T09:01:47.511068Z'
finished_at: '2026-12-18T09:03:48.341623Z'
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
summary: Microscopy located bacteria on the worm cuticle and on structures projecting
  between its segments. A later study measured natural carbon and nitrogen isotope
  ratios in the external biomass. The carbon data support a carbon-fixation hypothesis
  for the community.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/epibionts.yaml
    sha256: db529ba843e2544f2002d86800370d0e65f330102739973daf60abb789b2f62f
    role: target
  - path: reviews/structured/20261101T061233Z-epibionts-record/review.yaml
    sha256: ae8f0c7f99318921583a410419076c71b0a1fc54ad3c06b21dd572031011e9dc
    role: context
targets:
- target_id: habitatmech:GOLD.d0cebee7db
  label: annelid cuticle epibiont environment
  path: data/habitats/host_associated/epibionts.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/epibionts.yaml
    role: Authoritative study graph
scope:
  description: Surface epibionts on East Pacific Rise alvinellids, with microscopy
    and a separate isotope comparison from three Pompeii worms.
  selection: The native path identifies epibionts on an annelid cuticle. Two independent
    East Pacific Rise studies distinguish external worm material from tube-wall and
    free-living microorganisms. Neither the inherited calf-behavior PMID 24324609
    nor the ecological-network DOI 10.1371/journal.pone.0081694 supports this anatomy.
    The frozen leaf reports no specimen count.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d0cebee7db
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/epibionts.yaml
  locator: Native identity and source attestation
  summary: The native path identifies epibionts on an annelid cuticle. Two independent
    East Pacific Rise studies distinguish external worm material from tube-wall and
    free-living microorganisms. Neither the inherited calf-behavior PMID 24324609
    nor the ecological-network DOI 10.1371/journal.pone.0081694 supports this anatomy.
    The frozen leaf reports no specimen count.
  snapshot_sha256: db529ba843e2544f2002d86800370d0e65f330102739973daf60abb789b2f62f
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/BF02011249
  locator: Material and Methods, Figures 1–2
  summary: Gaill and colleagues examined dorsal surfaces from two East Pacific Rise
    collections in 1979 and 1982 at about 2,600 m depth. Their images distinguish
    the animal surface from the worm tube.
  snapshot_sha256: ae021a02dfec9fb2e5e347df9b5f91183f268917aff4f4e305deeb8771d3b75e
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/BF02011249
  locator: Tegument bacteria, p. 133 and Figure 2B–F
  summary: Rods about 1.2 µm long and 0.3–0.6 µm wide were joined to the cuticle by
    fine filaments. These are morphological identifications.
  snapshot_sha256: ae021a02dfec9fb2e5e347df9b5f91183f268917aff4f4e305deeb8771d3b75e
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/BF02011249
  locator: Clumplike bacteria, pp. 133–134 and Figure 3A–B
  summary: Fibrils and organic material formed axes that projected away from the host
    between body segments.
  snapshot_sha256: ae021a02dfec9fb2e5e347df9b5f91183f268917aff4f4e305deeb8771d3b75e
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/BF02011249
  locator: Figure 3A–G and accompanying Results
  summary: Microscopy showed rods, coccoid cells and filaments around the axes. Some
    cells were embedded in matrix.
  snapshot_sha256: ae021a02dfec9fb2e5e347df9b5f91183f268917aff4f4e305deeb8771d3b75e
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/BF02011249
  locator: Figures 1A and 4A–B
  summary: The hirsuta specimens had numerous dorsal epidermal expansions. Gaill and
    colleagues distinguished these from the modified posterior parapodia in caudata
    specimens.
  snapshot_sha256: ae021a02dfec9fb2e5e347df9b5f91183f268917aff4f4e305deeb8771d3b75e
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1007/BF02011249
  locator: Bacteria associated with dorsal expansions, pp. 133–135 and Figure 4
  summary: Bacterial filaments about 100–200 µm long attached to the dorsal projections
    on the hirsuta material.
  snapshot_sha256: ae021a02dfec9fb2e5e347df9b5f91183f268917aff4f4e305deeb8771d3b75e
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.9.5070-5078.2003
  locator: Campbell et al., Stable isotope analysis and determination of eukaryotic
    contamination
  summary: Worms collected at 9°N in 2002 provided the dorsal epibiont material. The
    authors analyzed biomass from three different worms, each in duplicate.
  snapshot_sha256: d8c18e8e989f23e73545c9e0d844419ff469ba8280052121e23932be02b3b6fb
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.9.5070-5078.2003
  locator: Campbell et al., stable isotope Results
  summary: Community δ¹³C ranged from −9.3 to −8.9‰. These were natural isotope abundances.
  snapshot_sha256: d8c18e8e989f23e73545c9e0d844419ff469ba8280052121e23932be02b3b6fb
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.9.5070-5078.2003
  locator: Campbell et al., stable isotope Results
  summary: The same samples had δ¹⁵N values from 2.1 to 2.4‰. The authors compared
    this range with vent primary producers.
  snapshot_sha256: d8c18e8e989f23e73545c9e0d844419ff469ba8280052121e23932be02b3b6fb
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E11
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.9.5070-5078.2003
  locator: Campbell et al., isotope Results and Discussion
  summary: The isotope range and independent evidence of expressed metabolic markers
    supported reductive TCA activity in part of the community. No pathway-specific
    fixation rate was measured.
  snapshot_sha256: d8c18e8e989f23e73545c9e0d844419ff469ba8280052121e23932be02b3b6fb
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
- evidence_id: E12
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.9.5070-5078.2003
  locator: NLM bibliographic record and authors’ abstract
  summary: The authors report a metabolic interpretation for the dorsal epibiont community.
    The isotope ranges in the full-text Results were checked separately.
  snapshot_sha256: 5eaa45302a6ca584761aba975e0b9b48ad374b0a454134433bc52d54c94204c6
  accessed_at: '2026-12-18T09:03:48.341623Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/epibionts.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0cebee7db
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-intertidal-mangrove-salinity-c384/.temp/east-pacific-rise-annelid-cuticle-and-epibiont-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0cebee7db
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-intertidal-mangrove-salinity-c384/.temp/east-pacific-rise-annelid-cuticle-and-epibiont-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-intertidal-mangrove-salinity-c384/.temp/east-pacific-rise-annelid-cuticle-and-epibiont-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d0cebee7db
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Attachment and community isotope measurements on the annelid cuticle
  outcome: supported
  summary: Gaill and colleagues examined dorsal surfaces from two East Pacific Rise
    collections in 1979 and 1982 at about 2,600 m depth. Their images distinguish
    the animal surface from the worm tube. Rods about 1.2 µm long and 0.3–0.6 µm wide
    were joined to the cuticle by fine filaments. These are morphological identifications.
    Fibrils and organic material formed axes that projected away from the host between
    body segments. Microscopy showed rods, coccoid cells and filaments around the
    axes. Some cells were embedded in matrix. The hirsuta specimens had numerous dorsal
    epidermal expansions. Gaill and colleagues distinguished these from the modified
    posterior parapodia in caudata specimens. Bacterial filaments about 100–200 µm
    long attached to the dorsal projections on the hirsuta material. Worms collected
    at 9°N in 2002 provided the dorsal epibiont material. The authors analyzed biomass
    from three different worms, each in duplicate. Community δ¹³C ranged from −9.3
    to −8.9‰. These were natural isotope abundances. The same samples had δ¹⁵N values
    from 2.1 to 2.4‰. The authors compared this range with vent primary producers.
    The isotope range and independent evidence of expressed metabolic markers supported
    reductive TCA activity in part of the community. No pathway-specific fixation
    rate was measured.
  target_ids:
  - habitatmech:GOLD.d0cebee7db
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
  - E10
  - E11
  - E12
findings:
- finding_id: F1
  issue_key: east-pacific-rise-annelid-cuticle-and-epibiont-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The annelid record lacks surface attachment and epibiont isotope measurements
  description: Gaill and colleagues examined dorsal surfaces from two East Pacific
    Rise collections in 1979 and 1982 at about 2,600 m depth. Their images distinguish
    the animal surface from the worm tube. Rods about 1.2 µm long and 0.3–0.6 µm wide
    were joined to the cuticle by fine filaments. These are morphological identifications.
    Fibrils and organic material formed axes that projected away from the host between
    body segments. Microscopy showed rods, coccoid cells and filaments around the
    axes. Some cells were embedded in matrix. The hirsuta specimens had numerous dorsal
    epidermal expansions. Gaill and colleagues distinguished these from the modified
    posterior parapodia in caudata specimens. Bacterial filaments about 100–200 µm
    long attached to the dorsal projections on the hirsuta material. Worms collected
    at 9°N in 2002 provided the dorsal epibiont material. The authors analyzed biomass
    from three different worms, each in duplicate. Community δ¹³C ranged from −9.3
    to −8.9‰. These were natural isotope abundances. The same samples had δ¹⁵N values
    from 2.1 to 2.4‰. The authors compared this range with vent primary producers.
    The isotope range and independent evidence of expressed metabolic markers supported
    reductive TCA activity in part of the community. No pathway-specific fixation
    rate was measured.
  field_paths:
  - causal_graphs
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
  - E10
  - E11
  - E12
  target_ids:
  - habitatmech:GOLD.d0cebee7db
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/epibionts.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add surface attachment and independent carbon and nitrogen isotope
    measurements from East Pacific Rise worms.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the site of attachment and dimensions in the original micrographs and distinguish
    the historical forms.
  - Read the isotope results and methods in Campbell et al. and distinguish community-scale
    inference from a measured carbon flux.
  target_ids:
  - habitatmech:GOLD.d0cebee7db
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/epibionts.yaml
    role: Authoritative study graph
limitations:
- Gaill and colleagues used the historical forms hirsuta and caudata. Lengths of filaments
  from the dorsal projections refer to their hirsuta material.
- Campbell and colleagues analyzed three worms in duplicate. Community isotope ratios
  cannot identify the pathway in a single cell or quantify carbon transfer to the
  host.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261101T061233Z-epibionts-record
  relationship: follows_up
```
