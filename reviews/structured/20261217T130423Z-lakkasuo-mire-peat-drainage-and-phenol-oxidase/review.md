# Review drainage history, soil oxidase activity and extractable phenolics at Lakkasuo mire

- Review: 20261217T130423Z-lakkasuo-mire-peat-drainage-and-phenol-oxidase
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:58:15.337903Z
- Finished UTC: 2026-12-17T13:04:23.093359Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At a mesotrophic fen, an oligotrophic fen and an ombrotrophic bog, drained surface peat had lower potential phenol oxidase activity and more water-extractable phenolics than the adjacent undrained surface peat. A pH difference was detected in the two fens only.

## Scope And Provenance

Assess the surface-peat field comparison at three mire types, the laboratory measurements and the spatial sampling units.

Selection: The GOLD path ends in Peat &gt; Mire, node 5809, with no count attached to the source attestation. Toberman and colleagues sampled peat from a peat-forming wetland complex at Lakkasuo in central Finland. They removed the overlying litter before separating the upper 0–4 cm of peat. This comparison concerns the sampled surface material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a9f52ca10ad3bbfcea21f6b69d1c80621fff51f5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3839b46c20 | data/habitats/terrestrial/mire_peat_soil.yaml | generated | mire peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3839b46c20 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3839b46c20 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3839b46c20 | The native validation passed. |

## Scientific And Domain Assessments

### Surface peat phenol oxidase activity and soluble phenolics after long-term drainage at Lakkasuo mire

evidence: supported. Targets: habitatmech:GOLD.3839b46c20.

Approximately half of the Lakkasuo mire complex was ditched for forestry in 1961. The investigators sampled over four consecutive days in October 2006. At each of the mesotrophic fen, oligotrophic fen and ombrotrophic bog, they sampled nine randomly located small cores in the drained area and nine in an adjacent undrained area. Each area supplied the upper 0–4 cm of peat below the litter. The 54 cores sample spatial variation within six areas. Each mire type had one area per drainage history. The adjacent areas also differed in vegetation, litter and other accumulated effects of the 45-year history. Figure 1a shows approximately 146 and 42 nmol oxidation product per g dry peat per minute in the undrained and drained mesotrophic fen, respectively (plotted means, error bars are SE). The authors measured the combined potential activity of enzymes that oxidized the assay substrate. They report smaller activity under drainage at all three mire types. Within-type one-way ANOVA gave P &lt; 0.001 at each fen and P = 0.010 at the bog. The across-type letter comparisons used only the undrained areas and constitute a separate test. Figure 1b shows approximately 66 and 94 µg water-extractable phenolics per cm³ field-wet peat in the undrained and drained mesotrophic fen, respectively (plotted means ± SE). Drainage-history comparisons gave P = 0.028 at the mesotrophic fen, 0.017 at the oligotrophic fen and 0.005 at the bog. These assay concentrations summarize a pool of extractable material and differ in both numerator and denominator from the enzyme activity measurements. Figure 1c shows mean peat homogenate pH of about 5.5 versus 4.2 in the undrained and drained mesotrophic fen, 4.5 versus 4.3 in the oligotrophic fen and about 4.0 in both areas of the bog. The within-type comparisons gave P &lt; 0.001, P = 0.004 and P = 0.526, respectively. The bog therefore showed the enzyme and phenolic differences in the absence of a detectable pH difference. The measurements compare field drainage histories followed by laboratory assays. They neither determine which organisms or enzymes contributed to oxidation in the soil nor measure the rate of decomposition or carbon storage in the mire. Covariation between pH, extractable phenolics and substrate oxidation cannot isolate a causal pathway.

## Findings

### F1: Mire peat soil lacks the Lakkasuo surface peat drainage and oxidase comparison

minor / open / confirmed; issue key: lakkasuo-mire-peat-drainage-and-phenol-oxidase.

At a mesotrophic fen, an oligotrophic fen and an ombrotrophic bog, drained surface peat had lower potential phenol oxidase activity and more water-extractable phenolics than the adjacent undrained surface peat. A pH difference was detected in the two fens only.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured phenol oxidase activity, soluble phenolics and pH in surface mire peat across Lakkasuo drainage histories.

- Preserve the Victor Fen and Storflaket studies and their earlier history.
- Distinguish the single drained or undrained area per mire type from its nine spatial cores.
- Distinguish the extracted enzyme activity and measured phenolics from inferred peat carbon loss.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.3839b46c20; Native mire peat soil class and GOLD node 5809. | supports | The GOLD path ends in Peat &gt; Mire, node 5809, with no count attached to the source attestation. Toberman and colleagues sampled peat from a peat-forming wetland complex at Lakkasuo in central Finland. They removed the overlying litter before separating the upper 0–4 cm of peat. This comparison concerns the sampled surface material. |
| E2 | https://doi.org/10.1111/j.1365-2389.2010.01292.x; Published pp. 951–952, Study site and Soil sampling. | supports | Approximately half of the Lakkasuo mire complex was ditched for forestry in 1961. The investigators sampled over four consecutive days in October 2006. At each of the mesotrophic fen, oligotrophic fen and ombrotrophic bog, they sampled nine randomly located small cores in the drained area and nine in an adjacent undrained area. Each area supplied the upper 0–4 cm of peat below the litter. The 54 cores sample spatial variation within six areas. Each mire type had one area per drainage history. The adjacent areas also differed in vegetation, litter and other accumulated effects of the 45-year history. |
| E3 | https://doi.org/10.1111/j.1365-2389.2010.01292.x; Published pp. 952–954, Laboratory analyses, Results and Fig. 1a–c. | supports | Figure 1a shows approximately 146 and 42 nmol oxidation product per g dry peat per minute in the undrained and drained mesotrophic fen, respectively (plotted means, error bars are SE). The authors measured the combined potential activity of enzymes that oxidized the assay substrate. They report smaller activity under drainage at all three mire types. Within-type one-way ANOVA gave P &lt; 0.001 at each fen and P = 0.010 at the bog. The across-type letter comparisons used only the undrained areas and constitute a separate test. Figure 1b shows approximately 66 and 94 µg water-extractable phenolics per cm³ field-wet peat in the undrained and drained mesotrophic fen, respectively (plotted means ± SE). Drainage-history comparisons gave P = 0.028 at the mesotrophic fen, 0.017 at the oligotrophic fen and 0.005 at the bog. These assay concentrations summarize a pool of extractable material and differ in both numerator and denominator from the enzyme activity measurements. Figure 1c shows mean peat homogenate pH of about 5.5 versus 4.2 in the undrained and drained mesotrophic fen, 4.5 versus 4.3 in the oligotrophic fen and about 4.0 in both areas of the bog. The within-type comparisons gave P &lt; 0.001, P = 0.004 and P = 0.526, respectively. The bog therefore showed the enzyme and phenolic differences in the absence of a detectable pH difference. The measurements compare field drainage histories followed by laboratory assays. They neither determine which organisms or enzymes contributed to oxidation in the soil nor measure the rate of decomposition or carbon storage in the mire. Covariation between pH, extractable phenolics and substrate oxidation cannot isolate a causal pathway. |
| E4 | 20261215T194343Z-storflaket-mire-peat-snow; Prior study at Storflaket and preserved peat record. | supports | The original record describes a laboratory temperature and oxygen comparison on Victor Fen surface peat, and an experiment with snow fences at Storflaket. Lakkasuo supplies a distinct field drainage comparison across adjacent areas at three mire types. |

## Limits And Additional Notes

- Approximately half of the Lakkasuo mire complex was ditched for forestry in 1961. The investigators sampled over four consecutive days in October 2006. At each of the mesotrophic fen, oligotrophic fen and ombrotrophic bog, they sampled nine randomly located small cores in the drained area and nine in an adjacent undrained area. Each area supplied the upper 0–4 cm of peat below the litter. The 54 cores sample spatial variation within six areas. Each mire type had one area per drainage history. The adjacent areas also differed in vegetation, litter and other accumulated effects of the 45-year history.
- The measurements compare field drainage histories followed by laboratory assays. They neither determine which organisms or enzymes contributed to oxidation in the soil nor measure the rate of decomposition or carbon storage in the mire. Covariation between pH, extractable phenolics and substrate oxidation cannot isolate a causal pathway.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T130423Z-lakkasuo-mire-peat-drainage-and-phenol-oxidase
kind: record
repository: CultureBotAI/HabitatMech
title: Review drainage history, soil oxidase activity and extractable phenolics at
  Lakkasuo mire
started_at: '2026-12-17T12:58:15.337903Z'
finished_at: '2026-12-17T13:04:23.093359Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original article and Figure 1, the substrate and
    unit denominators, field history, depth and sampling units. A second reader independently
    checked plotted means in the mesotrophic fen, within-type tests and the ombrotrophic
    pH comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At a mesotrophic fen, an oligotrophic fen and an ombrotrophic bog, drained
  surface peat had lower potential phenol oxidase activity and more water-extractable
  phenolics than the adjacent undrained surface peat. A pH difference was detected
  in the two fens only.
source:
  git_revision: a9f52ca10ad3bbfcea21f6b69d1c80621fff51f5
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mire_peat_soil.yaml
    sha256: 6e252f4bbc594c050e010211db6be6d3bd7a9bd14786bbb6718f36a155d2ca85
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/mire_peat_soil.yaml
    sha256: e50df4c7937632c6567bd6fc8061699f5d5e5b7b5cce3f41ccb0c7b56bfe7cc4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261215T194343Z-storflaket-mire-peat-snow/review.yaml
    sha256: 447239259ca78af2c4a7aabe24afcf3c610d22b939aeb1077c87624d7c7b9c28
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.3839b46c20
  label: mire peat soil
  path: data/habitats/terrestrial/mire_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess the surface-peat field comparison at three mire types, the laboratory
    measurements and the spatial sampling units.
  selection: The GOLD path ends in Peat > Mire, node 5809, with no count attached
    to the source attestation. Toberman and colleagues sampled peat from a peat-forming
    wetland complex at Lakkasuo in central Finland. They removed the overlying litter
    before separating the upper 0–4 cm of peat. This comparison concerns the sampled
    surface material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3839b46c20
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.3839b46c20
  locator: Native mire peat soil class and GOLD node 5809.
  summary: The GOLD path ends in Peat > Mire, node 5809, with no count attached to
    the source attestation. Toberman and colleagues sampled peat from a peat-forming
    wetland complex at Lakkasuo in central Finland. They removed the overlying litter
    before separating the upper 0–4 cm of peat. This comparison concerns the sampled
    surface material.
  snapshot_sha256: e50df4c7937632c6567bd6fc8061699f5d5e5b7b5cce3f41ccb0c7b56bfe7cc4
  accessed_at: '2026-12-17T13:04:23.093359Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2389.2010.01292.x
  locator: Published pp. 951–952, Study site and Soil sampling.
  summary: Approximately half of the Lakkasuo mire complex was ditched for forestry
    in 1961. The investigators sampled over four consecutive days in October 2006.
    At each of the mesotrophic fen, oligotrophic fen and ombrotrophic bog, they sampled
    nine randomly located small cores in the drained area and nine in an adjacent
    undrained area. Each area supplied the upper 0–4 cm of peat below the litter.
    The 54 cores sample spatial variation within six areas. Each mire type had one
    area per drainage history. The adjacent areas also differed in vegetation, litter
    and other accumulated effects of the 45-year history.
  snapshot_sha256: bb23e7e411effe61b77ea5bbf0cfc819fed5a37608c3cc6e9089cb5fb49ec088
  accessed_at: '2026-12-17T13:04:23.093359Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2389.2010.01292.x
  locator: Published pp. 952–954, Laboratory analyses, Results and Fig. 1a–c.
  summary: Figure 1a shows approximately 146 and 42 nmol oxidation product per g dry
    peat per minute in the undrained and drained mesotrophic fen, respectively (plotted
    means, error bars are SE). The authors measured the combined potential activity
    of enzymes that oxidized the assay substrate. They report smaller activity under
    drainage at all three mire types. Within-type one-way ANOVA gave P < 0.001 at
    each fen and P = 0.010 at the bog. The across-type letter comparisons used only
    the undrained areas and constitute a separate test. Figure 1b shows approximately
    66 and 94 µg water-extractable phenolics per cm³ field-wet peat in the undrained
    and drained mesotrophic fen, respectively (plotted means ± SE). Drainage-history
    comparisons gave P = 0.028 at the mesotrophic fen, 0.017 at the oligotrophic fen
    and 0.005 at the bog. These assay concentrations summarize a pool of extractable
    material and differ in both numerator and denominator from the enzyme activity
    measurements. Figure 1c shows mean peat homogenate pH of about 5.5 versus 4.2
    in the undrained and drained mesotrophic fen, 4.5 versus 4.3 in the oligotrophic
    fen and about 4.0 in both areas of the bog. The within-type comparisons gave P
    < 0.001, P = 0.004 and P = 0.526, respectively. The bog therefore showed the enzyme
    and phenolic differences in the absence of a detectable pH difference. The measurements
    compare field drainage histories followed by laboratory assays. They neither determine
    which organisms or enzymes contributed to oxidation in the soil nor measure the
    rate of decomposition or carbon storage in the mire. Covariation between pH, extractable
    phenolics and substrate oxidation cannot isolate a causal pathway.
  snapshot_sha256: 9e7e5477812622b9ae8449621b3bbb3aedbf3ac409091778180ff123d02d6093
  accessed_at: '2026-12-17T13:04:23.093359Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261215T194343Z-storflaket-mire-peat-snow
  locator: Prior study at Storflaket and preserved peat record.
  summary: The original record describes a laboratory temperature and oxygen comparison
    on Victor Fen surface peat, and an experiment with snow fences at Storflaket.
    Lakkasuo supplies a distinct field drainage comparison across adjacent areas at
    three mire types.
  snapshot_sha256: 447239259ca78af2c4a7aabe24afcf3c610d22b939aeb1077c87624d7c7b9c28
  accessed_at: '2026-12-17T13:04:23.093359Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mire_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/lakkasuo-mire-peat-drainage-and-phenol-oxidase/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/lakkasuo-mire-peat-drainage-and-phenol-oxidase/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/lakkasuo-mire-peat-drainage-and-phenol-oxidase/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Surface peat phenol oxidase activity and soluble phenolics after long-term
    drainage at Lakkasuo mire
  outcome: supported
  summary: Approximately half of the Lakkasuo mire complex was ditched for forestry
    in 1961. The investigators sampled over four consecutive days in October 2006.
    At each of the mesotrophic fen, oligotrophic fen and ombrotrophic bog, they sampled
    nine randomly located small cores in the drained area and nine in an adjacent
    undrained area. Each area supplied the upper 0–4 cm of peat below the litter.
    The 54 cores sample spatial variation within six areas. Each mire type had one
    area per drainage history. The adjacent areas also differed in vegetation, litter
    and other accumulated effects of the 45-year history. Figure 1a shows approximately
    146 and 42 nmol oxidation product per g dry peat per minute in the undrained and
    drained mesotrophic fen, respectively (plotted means, error bars are SE). The
    authors measured the combined potential activity of enzymes that oxidized the
    assay substrate. They report smaller activity under drainage at all three mire
    types. Within-type one-way ANOVA gave P < 0.001 at each fen and P = 0.010 at the
    bog. The across-type letter comparisons used only the undrained areas and constitute
    a separate test. Figure 1b shows approximately 66 and 94 µg water-extractable
    phenolics per cm³ field-wet peat in the undrained and drained mesotrophic fen,
    respectively (plotted means ± SE). Drainage-history comparisons gave P = 0.028
    at the mesotrophic fen, 0.017 at the oligotrophic fen and 0.005 at the bog. These
    assay concentrations summarize a pool of extractable material and differ in both
    numerator and denominator from the enzyme activity measurements. Figure 1c shows
    mean peat homogenate pH of about 5.5 versus 4.2 in the undrained and drained mesotrophic
    fen, 4.5 versus 4.3 in the oligotrophic fen and about 4.0 in both areas of the
    bog. The within-type comparisons gave P < 0.001, P = 0.004 and P = 0.526, respectively.
    The bog therefore showed the enzyme and phenolic differences in the absence of
    a detectable pH difference. The measurements compare field drainage histories
    followed by laboratory assays. They neither determine which organisms or enzymes
    contributed to oxidation in the soil nor measure the rate of decomposition or
    carbon storage in the mire. Covariation between pH, extractable phenolics and
    substrate oxidation cannot isolate a causal pathway.
  target_ids:
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: lakkasuo-mire-peat-drainage-and-phenol-oxidase
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Mire peat soil lacks the Lakkasuo surface peat drainage and oxidase comparison
  description: At a mesotrophic fen, an oligotrophic fen and an ombrotrophic bog,
    drained surface peat had lower potential phenol oxidase activity and more water-extractable
    phenolics than the adjacent undrained surface peat. A pH difference was detected
    in the two fens only.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.3839b46c20
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured phenol oxidase activity, soluble phenolics and pH in surface
    mire peat across Lakkasuo drainage histories.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the Victor Fen and Storflaket studies and their earlier history.
  - Distinguish the single drained or undrained area per mire type from its nine spatial
    cores.
  - Distinguish the extracted enzyme activity and measured phenolics from inferred
    peat carbon loss.
  target_ids:
  - habitatmech:GOLD.3839b46c20
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Authoritative study graph
limitations:
- Approximately half of the Lakkasuo mire complex was ditched for forestry in 1961.
  The investigators sampled over four consecutive days in October 2006. At each of
  the mesotrophic fen, oligotrophic fen and ombrotrophic bog, they sampled nine randomly
  located small cores in the drained area and nine in an adjacent undrained area.
  Each area supplied the upper 0–4 cm of peat below the litter. The 54 cores sample
  spatial variation within six areas. Each mire type had one area per drainage history.
  The adjacent areas also differed in vegetation, litter and other accumulated effects
  of the 45-year history.
- The measurements compare field drainage histories followed by laboratory assays.
  They neither determine which organisms or enzymes contributed to oxidation in the
  soil nor measure the rate of decomposition or carbon storage in the mire. Covariation
  between pH, extractable phenolics and substrate oxidation cannot isolate a causal
  pathway.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T194343Z-storflaket-mire-peat-snow
  relationship: The original record describes a laboratory temperature and oxygen
    comparison on Victor Fen surface peat, and an experiment with snow fences at Storflaket.
    Lakkasuo supplies a distinct field drainage comparison across adjacent areas at
    three mire types.
```
