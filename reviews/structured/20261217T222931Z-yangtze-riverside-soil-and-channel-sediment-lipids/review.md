# Review microbial lipid marker contrasts in Yangtze riverbank soil

- Review: 20261217T222931Z-yangtze-riverside-soil-and-channel-sediment-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:27:35.593938Z
- Finished UTC: 2026-12-17T22:29:31.177219Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across 38 sites on the Yangtze, bank soil had a median total phospholipid fatty acid concentration of about 12 nmol per gram of dry material. Nearby sediment had a median of 4–5 nmol per gram. The fungal-to-bacterial marker ratio was higher on the banks, while the Gram-positive to Gram-negative marker ratio was lower.

## Scope And Provenance

Total phospholipid fatty acids and two group ratios in riverbank soil and nearby sediment from the main channel of the Yangtze.

Selection: Zhang and colleagues sampled bank soils along the main channel of the Yangtze River from the plateau to the estuary. At each of 38 sites they collected the usually grass-covered bank soil 10–25 m from the water and sampled nearshore sediment below 0.2–0.5 m of water. The GOLD Riverside soil path includes nine organism assertions. The field specimens supply an independent example of this habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69e56e7293f0f963a679a97c0299ff83ad9b7cab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |

## Scientific And Domain Assessments

### Microbial lipid markers in Yangtze riverbank soil and nearshore sediment

evidence: supported. Targets: habitatmech:GOLD.c520027f8e.

Zhang and colleagues sampled bank soils along the main channel of the Yangtze River from the plateau to the estuary. At each of 38 sites they collected the usually grass-covered bank soil 10–25 m from the water and sampled nearshore sediment below 0.2–0.5 m of water. The GOLD Riverside soil path includes nine organism assertions. The field specimens supply an independent example of this habitat. Between 10 October and 20 November 2019, five cores to 5 cm depth were combined into one composite per site and material, giving 38 bank soils and 38 sediment composites (76 total). Each bank and sediment pair came from the same site. The field sites spanned about 5,500 km along one river. Figure S1 shows a median total phospholipid fatty acid concentration of approximately 12 nmol g⁻¹ dry material in bank soil and 4–5 nmol g⁻¹ in sediment. The published Wilcoxon rank-sum comparison across the two sets of 38 composites gave P=1×10⁻¹⁰. These are lipid concentrations used to indicate microbial biomass. The graph reports the medians read from the display. The median fungal-to-bacterial marker ratio was about 0.08 in bank soil and 0.03 in nearshore sediment (Fig. S1, rank-sum P=1.1×10⁻¹³). The numerator is the study’s saprotrophic fungal lipid marker. The denominator combines its Gram-positive, Gram-negative, actinobacterial and sulfate-reducing bacterial marker groups. The median Gram-positive to Gram-negative bacterial lipid marker ratio was about 6.5–7 in bank soil and 13–14 in nearshore sediment (Fig. S1, rank-sum P=1.4×10⁻¹⁰). The ratios compare concentrations of the assigned indicator lipids and have no units. The one-time survey estimates differences between the two field compartments along the river. Figure S1 reports a rank-sum test, which compares groups without using the pairing of locations. The composites describe individual sites. Variation in nutrients, land use, altitude and contaminants precludes assigning the compartment contrasts to a single driver. The assays do not provide cell counts.

## Findings

### F1: Yangtze riverbank and nearshore sediments have distinct lipid concentrations and marker ratios

minor / open / confirmed; issue key: yangtze-riverside-soil-and-channel-sediment-lipids.

Across 38 sites on the Yangtze, bank soil had a median total phospholipid fatty acid concentration of about 12 nmol per gram of dry material. Nearby sediment had a median of 4–5 nmol per gram. The fungal-to-bacterial marker ratio was higher on the banks, while the Gram-positive to Gram-negative marker ratio was lower.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired-site riverbank soil and sediment observations, including the lower bank Gram-positive to Gram-negative marker ratio.

- Preserve the native GOLD Riverside soil attestation, three earlier graphs and earlier history.
- Keep the five cores per composite, 38 matched locations and the groupwise test.
- Identify mass basis and marker proxies. Preserve the observed directions and limits of attribution.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.c520027f8e; Nine organism assertions on the GOLD Riverside soil path and three earlier graphs. | supports | Zhang and colleagues sampled bank soils along the main channel of the Yangtze River from the plateau to the estuary. At each of 38 sites they collected the usually grass-covered bank soil 10–25 m from the water and sampled nearshore sediment below 0.2–0.5 m of water. The GOLD Riverside soil path includes nine organism assertions. The field specimens supply an independent example of this habitat. |
| E2 | DOI:10.1016/j.envres.2025.120903; Zhang et al., field collection in §2.1 and Fig. 1. | supports | Between 10 October and 20 November 2019, five cores to 5 cm depth were combined into one composite per site and material, giving 38 bank soils and 38 sediment composites (76 total). Each bank and sediment pair came from the same site. The field sites spanned about 5,500 km along one river. |
| E3 | DOI:10.1016/j.envres.2025.120903; Results §3.1 and supplementary Fig. S1, top-left panel. | supports | Figure S1 shows a median total phospholipid fatty acid concentration of approximately 12 nmol g⁻¹ dry material in bank soil and 4–5 nmol g⁻¹ in sediment. The published Wilcoxon rank-sum comparison across the two sets of 38 composites gave P=1×10⁻¹⁰. These are lipid concentrations used to indicate microbial biomass. The graph reports the medians read from the display. |
| E4 | DOI:10.1016/j.envres.2025.120903; Original Fig. S1 and marker definitions in §2.2 and Table S2. | supports | The median fungal-to-bacterial marker ratio was about 0.08 in bank soil and 0.03 in nearshore sediment (Fig. S1, rank-sum P=1.1×10⁻¹³). The numerator is the study’s saprotrophic fungal lipid marker. The denominator combines its Gram-positive, Gram-negative, actinobacterial and sulfate-reducing bacterial marker groups. The median Gram-positive to Gram-negative bacterial lipid marker ratio was about 6.5–7 in bank soil and 13–14 in nearshore sediment (Fig. S1, rank-sum P=1.4×10⁻¹⁰). The ratios compare concentrations of the assigned indicator lipids and have no units. The one-time survey estimates differences between the two field compartments along the river. Figure S1 reports a rank-sum test, which compares groups without using the pairing of locations. The composites describe individual sites. Variation in nutrients, land use, altitude and contaminants precludes assigning the compartment contrasts to a single driver. The assays do not provide cell counts. |

## Limits And Additional Notes

- The one-time survey estimates differences between the two field compartments along the river. Figure S1 reports a rank-sum test, which compares groups without using the pairing of locations. The composites describe individual sites. Variation in nutrients, land use, altitude and contaminants precludes assigning the compartment contrasts to a single driver. The assays do not provide cell counts.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T222931Z-yangtze-riverside-soil-and-channel-sediment-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Review microbial lipid marker contrasts in Yangtze riverbank soil
started_at: '2026-12-17T22:27:35.593938Z'
finished_at: '2026-12-17T22:29:31.177219Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original article and supporting figure in the
    first author’s dissertation. Another reader independently checked the field material,
    sample count, mass basis, plotted medians and rank-sum tests. I compared the frozen
    path, earlier review and three earlier graphs with the principal branch.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across 38 sites on the Yangtze, bank soil had a median total phospholipid
  fatty acid concentration of about 12 nmol per gram of dry material. Nearby sediment
  had a median of 4–5 nmol per gram. The fungal-to-bacterial marker ratio was higher
  on the banks, while the Gram-positive to Gram-negative marker ratio was lower.
source:
  git_revision: 69e56e7293f0f963a679a97c0299ff83ad9b7cab
  state: git_commit
  inputs:
  - path: curation/causal_graphs/riverside.yaml
    sha256: 0b9025b68ae5901ba840f15f9719ec3965c739e157eb44f4b28510ee4fa2a942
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
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: 4579c8d8b6b5b5645f1c19af6461a6073b068f0ae44a3fd65ea9cdb2757d0acc
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T020402Z-goodwin-creek-riverside-soil-water-and-roots/review.yaml
    sha256: 4b848865cb8f4deccfa8882c0a3e46c3d75391540fda907430ea3b068d7ca429
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.c520027f8e
  label: riverside soil
  path: data/habitats/terrestrial/riverside.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
scope:
  description: Total phospholipid fatty acids and two group ratios in riverbank soil
    and nearby sediment from the main channel of the Yangtze.
  selection: Zhang and colleagues sampled bank soils along the main channel of the
    Yangtze River from the plateau to the estuary. At each of 38 sites they collected
    the usually grass-covered bank soil 10–25 m from the water and sampled nearshore
    sediment below 0.2–0.5 m of water. The GOLD Riverside soil path includes nine
    organism assertions. The field specimens supply an independent example of this
    habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c520027f8e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.c520027f8e
  locator: Nine organism assertions on the GOLD Riverside soil path and three earlier
    graphs.
  summary: Zhang and colleagues sampled bank soils along the main channel of the Yangtze
    River from the plateau to the estuary. At each of 38 sites they collected the
    usually grass-covered bank soil 10–25 m from the water and sampled nearshore sediment
    below 0.2–0.5 m of water. The GOLD Riverside soil path includes nine organism
    assertions. The field specimens supply an independent example of this habitat.
  snapshot_sha256: 4579c8d8b6b5b5645f1c19af6461a6073b068f0ae44a3fd65ea9cdb2757d0acc
  accessed_at: '2026-12-17T22:29:31.177219Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.envres.2025.120903
  locator: Zhang et al., field collection in §2.1 and Fig. 1.
  summary: Between 10 October and 20 November 2019, five cores to 5 cm depth were
    combined into one composite per site and material, giving 38 bank soils and 38
    sediment composites (76 total). Each bank and sediment pair came from the same
    site. The field sites spanned about 5,500 km along one river.
  snapshot_sha256: 6f99b9ac4e9363f80af0058eba8ad53fac68dc01ad31f832408ecc6bd87e558b
  accessed_at: '2026-12-17T22:29:31.177219Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.envres.2025.120903
  locator: Results §3.1 and supplementary Fig. S1, top-left panel.
  summary: Figure S1 shows a median total phospholipid fatty acid concentration of
    approximately 12 nmol g⁻¹ dry material in bank soil and 4–5 nmol g⁻¹ in sediment.
    The published Wilcoxon rank-sum comparison across the two sets of 38 composites
    gave P=1×10⁻¹⁰. These are lipid concentrations used to indicate microbial biomass.
    The graph reports the medians read from the display.
  snapshot_sha256: 9e1f3c990a0fb8da84dc578a12777ce9225b1aec1d57bffe80c85b1f824ea510
  accessed_at: '2026-12-17T22:29:31.177219Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.envres.2025.120903
  locator: Original Fig. S1 and marker definitions in §2.2 and Table S2.
  summary: The median fungal-to-bacterial marker ratio was about 0.08 in bank soil
    and 0.03 in nearshore sediment (Fig. S1, rank-sum P=1.1×10⁻¹³). The numerator
    is the study’s saprotrophic fungal lipid marker. The denominator combines its
    Gram-positive, Gram-negative, actinobacterial and sulfate-reducing bacterial marker
    groups. The median Gram-positive to Gram-negative bacterial lipid marker ratio
    was about 6.5–7 in bank soil and 13–14 in nearshore sediment (Fig. S1, rank-sum
    P=1.4×10⁻¹⁰). The ratios compare concentrations of the assigned indicator lipids
    and have no units. The one-time survey estimates differences between the two field
    compartments along the river. Figure S1 reports a rank-sum test, which compares
    groups without using the pairing of locations. The composites describe individual
    sites. Variation in nutrients, land use, altitude and contaminants precludes assigning
    the compartment contrasts to a single driver. The assays do not provide cell counts.
  snapshot_sha256: 8b01fb135dc1cf9f4d5bd08530f855a481a3dfdc30745c39899197d0068ae49d
  accessed_at: '2026-12-17T22:29:31.177219Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riverside.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/yangtze-riverside-soil-and-channel-sediment-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/yangtze-riverside-soil-and-channel-sediment-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/yangtze-riverside-soil-and-channel-sediment-lipids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial lipid markers in Yangtze riverbank soil and nearshore sediment
  outcome: supported
  summary: Zhang and colleagues sampled bank soils along the main channel of the Yangtze
    River from the plateau to the estuary. At each of 38 sites they collected the
    usually grass-covered bank soil 10–25 m from the water and sampled nearshore sediment
    below 0.2–0.5 m of water. The GOLD Riverside soil path includes nine organism
    assertions. The field specimens supply an independent example of this habitat.
    Between 10 October and 20 November 2019, five cores to 5 cm depth were combined
    into one composite per site and material, giving 38 bank soils and 38 sediment
    composites (76 total). Each bank and sediment pair came from the same site. The
    field sites spanned about 5,500 km along one river. Figure S1 shows a median total
    phospholipid fatty acid concentration of approximately 12 nmol g⁻¹ dry material
    in bank soil and 4–5 nmol g⁻¹ in sediment. The published Wilcoxon rank-sum comparison
    across the two sets of 38 composites gave P=1×10⁻¹⁰. These are lipid concentrations
    used to indicate microbial biomass. The graph reports the medians read from the
    display. The median fungal-to-bacterial marker ratio was about 0.08 in bank soil
    and 0.03 in nearshore sediment (Fig. S1, rank-sum P=1.1×10⁻¹³). The numerator
    is the study’s saprotrophic fungal lipid marker. The denominator combines its
    Gram-positive, Gram-negative, actinobacterial and sulfate-reducing bacterial marker
    groups. The median Gram-positive to Gram-negative bacterial lipid marker ratio
    was about 6.5–7 in bank soil and 13–14 in nearshore sediment (Fig. S1, rank-sum
    P=1.4×10⁻¹⁰). The ratios compare concentrations of the assigned indicator lipids
    and have no units. The one-time survey estimates differences between the two field
    compartments along the river. Figure S1 reports a rank-sum test, which compares
    groups without using the pairing of locations. The composites describe individual
    sites. Variation in nutrients, land use, altitude and contaminants precludes assigning
    the compartment contrasts to a single driver. The assays do not provide cell counts.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: yangtze-riverside-soil-and-channel-sediment-lipids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Yangtze riverbank and nearshore sediments have distinct lipid concentrations
    and marker ratios
  description: Across 38 sites on the Yangtze, bank soil had a median total phospholipid
    fatty acid concentration of about 12 nmol per gram of dry material. Nearby sediment
    had a median of 4–5 nmol per gram. The fungal-to-bacterial marker ratio was higher
    on the banks, while the Gram-positive to Gram-negative marker ratio was lower.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired-site riverbank soil and sediment observations, including
    the lower bank Gram-positive to Gram-negative marker ratio.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the native GOLD Riverside soil attestation, three earlier graphs and
    earlier history.
  - Keep the five cores per composite, 38 matched locations and the groupwise test.
  - Identify mass basis and marker proxies. Preserve the observed directions and limits
    of attribution.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
limitations:
- The one-time survey estimates differences between the two field compartments along
  the river. Figure S1 reports a rank-sum test, which compares groups without using
  the pairing of locations. The composites describe individual sites. Variation in
  nutrients, land use, altitude and contaminants precludes assigning the compartment
  contrasts to a single driver. The assays do not provide cell counts.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T020402Z-goodwin-creek-riverside-soil-water-and-roots
  relationship: follows_up
```
