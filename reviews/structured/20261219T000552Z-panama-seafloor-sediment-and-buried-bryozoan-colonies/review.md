# Review Panamanian gymnolaemate sediment burial and particle-size effects in the archived host species

- Review: 20261219T000552Z-panama-seafloor-sediment-and-buried-bryozoan-colonies
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:04:40.971514Z
- Finished UTC: 2026-12-19T00:05:52.018751Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Seafloor sediments occupied by free-living gymnolaemate colonies in Panama, their emergence and survival under experimental burial, and particle-size effects on ingestion in the named archive species.

## Scope And Provenance

Seafloor sediments occupied by free-living gymnolaemate colonies in Panama, their emergence and survival under experimental burial, and particle-size effects on ingestion in the named archive species.

Selection: The two frozen GOLD nodes for gymnolaemates (3642 and 4087) have zero organism occurrences. The later archive identifies one Bugula neritina specimen series, sample 33269 from Front Street Docks, Beaufort, North Carolina, on node 4087 (Gb0094525 and project Gp0094525). The feeding study used other B. neritina from Florida. The free-living Panamanian colonies were other species of the same class. Their physical results apply to those colonies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.587378d673 | data/habitats/host_associated/gymnolaemates.yaml | generated | gymnolaemate bryozoan-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.587378d673 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.587378d673 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.587378d673 | The native validation passed. |

## Scientific And Domain Assessments

### Natural substrate, experimental sediment burial and suspension feeding in gymnolaemates

evidence: supported. Targets: habitatmech:GOLD.587378d673.

In Table 3, Phase II, 23 of 30 colonies emerged from 2 cm of silty sand in 31 days, 15 of 30 from coarse beach sand and 3 of 30 from sticky brown mud. Surfaced colonies were counted daily and removed. Methods and Results identify C. exfragminis, whereas Table 3 and Figure 11B name C. biporosa. The 23/30 row repeats the Phase I results for C. exfragminis. Independent aquaria per sediment and tests comparing these proportions were not specified. The authors’ description of almost all emerging within two weeks exceeds the tabulated final 23/30. Okamura’s Table 1 counts Florida Bugula neritina zooids containing zero polystyrene particles of a given diameter after feeding on an equal-number mixture. For 9.6, 14.6 and 19.1 µm particles, these counts were 69, 37 and 32 out of 156 zooids per size in slow flow (1–2 cm/s, seven colonies) and 99, 51 and 40 out of 185 in fast flow (10–12 cm/s, eight colonies). Particles of each size were scored in separate zooid subsamples. Particle size affected the ingestion-count distribution (G = 726.63, 21 df, P &lt; 0.001). The flow test gave G = 11.47, 7 df, P &gt; 0.05. Zooids were nested in colonies. The particles were synthetic and both flow speeds refer to the ambient tank current.

## Findings

### F1: Gymnolaemate colonies lack measured sediment burial and particle-handling evidence on the native host record

minor / open / confirmed; issue key: panama-seafloor-sediment-and-buried-bryozoan-colonies.

Seafloor sediments occupied by free-living gymnolaemate colonies in Panama, their emergence and survival under experimental burial, and particle-size effects on ingestion in the named archive species.

## Recommended Actions And Acceptance Checks

### ACT1

Record direct field measurements and the whole-colony burial experiment, with a separate experiment on ingested synthetic particles in the named archive species.

- Verify the field grabs and abundance-weighted depth and mud summaries.
- Check the counts of emergent and still-buried colonies, the discrepant species headings and aquarium-level replication.
- Compare the Florida ingestion counts and free-stream water velocities with the particle material and the nested zooid counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.587378d673; Frozen gymnolaemate nodes 3642 and 4087 and later project Gp0094525, sample 33269 | supports | The two frozen GOLD nodes for gymnolaemates (3642 and 4087) have zero organism occurrences. The later archive identifies one Bugula neritina specimen series, sample 33269 from Front Street Docks, Beaufort, North Carolina, on node 4087 (Gb0094525 and project Gp0094525). The feeding study used other B. neritina from Florida. The free-living Panamanian colonies were other species of the same class. Their physical results apply to those colonies. |
| E2 | DOI:10.3354/ab00175; O’Dea, Panama field samples and burial experiments, Tables 1 and 3 and Figures 7 and 11 | supports | O’Dea identified colonies in 193 dredge samples from the Caribbean and Pacific shelves of Panama. Three grabs at each dredge location supplied mean carbonate content and the fraction of bottom sediment finer than 63 µm. Table 1 summarizes colony abundance after standardizing for sampling effort within environmental bins. For Pacific Cupuladria exfragminis (1,134 colonies), median water depth, mud and carbonate were 65 m, 58.2% and 39.4%. For Caribbean C. biporosa (1,227 colonies), the corresponding medians were 20 m, 53.6% and 41.6%. These descriptive distributions combine seafloor conditions with geography. In Table 3, Phase II, 23 of 30 colonies emerged from 2 cm of silty sand in 31 days, 15 of 30 from coarse beach sand and 3 of 30 from sticky brown mud. Surfaced colonies were counted daily and removed. Methods and Results identify C. exfragminis, whereas Table 3 and Figure 11B name C. biporosa. The 23/30 row repeats the Phase I results for C. exfragminis. Independent aquaria per sediment and tests comparing these proportions were not specified. The authors’ description of almost all emerging within two weeks exceeds the tabulated final 23/30. Among the colonies still buried after 31 days, Table 3 reports mortality proportions of 0.29 in silty sand, 0.13 in coarse beach sand and 0.85 in mud. The denominators remaining after emergence were 7, 15 and 27, respectively, out of 30 initial colonies per material. The trial tested a single Cupuladria species, named differently in the text and the table. The aquarium was shared within each material, with no stated independent aquarium replication. Earlier-emerging colonies were removed from follow-up. |
| E3 | DOI:10.1007/BF01344268; Okamura, Link Port colonies in mixed particle suspensions, pp. 33–35 and Table 1 | supports | Okamura’s Table 1 counts Florida Bugula neritina zooids containing zero polystyrene particles of a given diameter after feeding on an equal-number mixture. For 9.6, 14.6 and 19.1 µm particles, these counts were 69, 37 and 32 out of 156 zooids per size in slow flow (1–2 cm/s, seven colonies) and 99, 51 and 40 out of 185 in fast flow (10–12 cm/s, eight colonies). Particles of each size were scored in separate zooid subsamples. Particle size affected the ingestion-count distribution (G = 726.63, 21 df, P &lt; 0.001). The flow test gave G = 11.47, 7 df, P &gt; 0.05. Zooids were nested in colonies. The particles were synthetic and both flow speeds refer to the ambient tank current. |

## Limits And Additional Notes

- The two frozen GOLD nodes for gymnolaemates (3642 and 4087) have zero organism occurrences. The later archive identifies one Bugula neritina specimen series, sample 33269 from Front Street Docks, Beaufort, North Carolina, on node 4087 (Gb0094525 and project Gp0094525). The feeding study used other B. neritina from Florida. The free-living Panamanian colonies were other species of the same class. Their physical results apply to those colonies.
- Species attribution in the burial substrate contrast differs between the text, table and figure. Colonies shared aquaria. The Florida study scored different zooids within colony branches exposed to a mixture of synthetic particles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T000552Z-panama-seafloor-sediment-and-buried-bryozoan-colonies
kind: record
repository: CultureBotAI/HabitatMech
title: Review Panamanian gymnolaemate sediment burial and particle-size effects in
  the archived host species
started_at: '2026-12-19T00:04:40.971514Z'
finished_at: '2026-12-19T00:05:52.018751Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the Panamanian original and its two species labels,
    the stage-specific mortality denominator and the physical material in the separate
    Florida experiment. Compared both sources with the specific native sample and
    the adjacent ovicell study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Seafloor sediments occupied by free-living gymnolaemate colonies in Panama,
  their emergence and survival under experimental burial, and particle-size effects
  on ingestion in the named archive species.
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
  - path: data/habitats/host_associated/gymnolaemates.yaml
    sha256: 30b341dbeaf5160a1956d386cc4a1958ef75890bd47b6b314526ad6e09eccd9e
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.587378d673
  label: gymnolaemate bryozoan-associated environment
  path: data/habitats/host_associated/gymnolaemates.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gymnolaemates.yaml
    role: Authoritative study graph
scope:
  description: Seafloor sediments occupied by free-living gymnolaemate colonies in
    Panama, their emergence and survival under experimental burial, and particle-size
    effects on ingestion in the named archive species.
  selection: The two frozen GOLD nodes for gymnolaemates (3642 and 4087) have zero
    organism occurrences. The later archive identifies one Bugula neritina specimen
    series, sample 33269 from Front Street Docks, Beaufort, North Carolina, on node
    4087 (Gb0094525 and project Gp0094525). The feeding study used other B. neritina
    from Florida. The free-living Panamanian colonies were other species of the same
    class. Their physical results apply to those colonies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.587378d673
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.587378d673
  locator: Frozen gymnolaemate nodes 3642 and 4087 and later project Gp0094525, sample
    33269
  summary: The two frozen GOLD nodes for gymnolaemates (3642 and 4087) have zero organism
    occurrences. The later archive identifies one Bugula neritina specimen series,
    sample 33269 from Front Street Docks, Beaufort, North Carolina, on node 4087 (Gb0094525
    and project Gp0094525). The feeding study used other B. neritina from Florida.
    The free-living Panamanian colonies were other species of the same class. Their
    physical results apply to those colonies.
  snapshot_sha256: 30b341dbeaf5160a1956d386cc4a1958ef75890bd47b6b314526ad6e09eccd9e
  accessed_at: '2026-12-19T00:05:52.018751Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3354/ab00175
  locator: O’Dea, Panama field samples and burial experiments, Tables 1 and 3 and
    Figures 7 and 11
  summary: O’Dea identified colonies in 193 dredge samples from the Caribbean and
    Pacific shelves of Panama. Three grabs at each dredge location supplied mean carbonate
    content and the fraction of bottom sediment finer than 63 µm. Table 1 summarizes
    colony abundance after standardizing for sampling effort within environmental
    bins. For Pacific Cupuladria exfragminis (1,134 colonies), median water depth,
    mud and carbonate were 65 m, 58.2% and 39.4%. For Caribbean C. biporosa (1,227
    colonies), the corresponding medians were 20 m, 53.6% and 41.6%. These descriptive
    distributions combine seafloor conditions with geography. In Table 3, Phase II,
    23 of 30 colonies emerged from 2 cm of silty sand in 31 days, 15 of 30 from coarse
    beach sand and 3 of 30 from sticky brown mud. Surfaced colonies were counted daily
    and removed. Methods and Results identify C. exfragminis, whereas Table 3 and
    Figure 11B name C. biporosa. The 23/30 row repeats the Phase I results for C.
    exfragminis. Independent aquaria per sediment and tests comparing these proportions
    were not specified. The authors’ description of almost all emerging within two
    weeks exceeds the tabulated final 23/30. Among the colonies still buried after
    31 days, Table 3 reports mortality proportions of 0.29 in silty sand, 0.13 in
    coarse beach sand and 0.85 in mud. The denominators remaining after emergence
    were 7, 15 and 27, respectively, out of 30 initial colonies per material. The
    trial tested a single Cupuladria species, named differently in the text and the
    table. The aquarium was shared within each material, with no stated independent
    aquarium replication. Earlier-emerging colonies were removed from follow-up.
  snapshot_sha256: c8c4eb341add415f0507abe21664a1164a508c7f3fd09ff97c442be14a2d5586
  accessed_at: '2026-12-19T00:05:52.018751Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/BF01344268
  locator: Okamura, Link Port colonies in mixed particle suspensions, pp. 33–35 and
    Table 1
  summary: Okamura’s Table 1 counts Florida Bugula neritina zooids containing zero
    polystyrene particles of a given diameter after feeding on an equal-number mixture.
    For 9.6, 14.6 and 19.1 µm particles, these counts were 69, 37 and 32 out of 156
    zooids per size in slow flow (1–2 cm/s, seven colonies) and 99, 51 and 40 out
    of 185 in fast flow (10–12 cm/s, eight colonies). Particles of each size were
    scored in separate zooid subsamples. Particle size affected the ingestion-count
    distribution (G = 726.63, 21 df, P < 0.001). The flow test gave G = 11.47, 7 df,
    P > 0.05. Zooids were nested in colonies. The particles were synthetic and both
    flow speeds refer to the ambient tank current.
  snapshot_sha256: dab2908ff17125f86bdf33fb08caf4b2923b7de03e30ffd2c04e190ae4a65fc1
  accessed_at: '2026-12-19T00:05:52.018751Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/gymnolaemates.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.587378d673
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/panama-seafloor-sediment-and-buried-bryozoan-colonies/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.587378d673
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/panama-seafloor-sediment-and-buried-bryozoan-colonies/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/panama-seafloor-sediment-and-buried-bryozoan-colonies/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.587378d673
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Natural substrate, experimental sediment burial and suspension feeding in
    gymnolaemates
  outcome: supported
  summary: In Table 3, Phase II, 23 of 30 colonies emerged from 2 cm of silty sand
    in 31 days, 15 of 30 from coarse beach sand and 3 of 30 from sticky brown mud.
    Surfaced colonies were counted daily and removed. Methods and Results identify
    C. exfragminis, whereas Table 3 and Figure 11B name C. biporosa. The 23/30 row
    repeats the Phase I results for C. exfragminis. Independent aquaria per sediment
    and tests comparing these proportions were not specified. The authors’ description
    of almost all emerging within two weeks exceeds the tabulated final 23/30. Okamura’s
    Table 1 counts Florida Bugula neritina zooids containing zero polystyrene particles
    of a given diameter after feeding on an equal-number mixture. For 9.6, 14.6 and
    19.1 µm particles, these counts were 69, 37 and 32 out of 156 zooids per size
    in slow flow (1–2 cm/s, seven colonies) and 99, 51 and 40 out of 185 in fast flow
    (10–12 cm/s, eight colonies). Particles of each size were scored in separate zooid
    subsamples. Particle size affected the ingestion-count distribution (G = 726.63,
    21 df, P < 0.001). The flow test gave G = 11.47, 7 df, P > 0.05. Zooids were nested
    in colonies. The particles were synthetic and both flow speeds refer to the ambient
    tank current.
  target_ids:
  - habitatmech:GOLD.587378d673
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: panama-seafloor-sediment-and-buried-bryozoan-colonies
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Gymnolaemate colonies lack measured sediment burial and particle-handling
    evidence on the native host record
  description: Seafloor sediments occupied by free-living gymnolaemate colonies in
    Panama, their emergence and survival under experimental burial, and particle-size
    effects on ingestion in the named archive species.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.587378d673
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gymnolaemates.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record direct field measurements and the whole-colony burial experiment,
    with a separate experiment on ingested synthetic particles in the named archive
    species.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the field grabs and abundance-weighted depth and mud summaries.
  - Check the counts of emergent and still-buried colonies, the discrepant species
    headings and aquarium-level replication.
  - Compare the Florida ingestion counts and free-stream water velocities with the
    particle material and the nested zooid counts.
  target_ids:
  - habitatmech:GOLD.587378d673
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gymnolaemates.yaml
    role: Authoritative study graph
limitations:
- The two frozen GOLD nodes for gymnolaemates (3642 and 4087) have zero organism occurrences.
  The later archive identifies one Bugula neritina specimen series, sample 33269 from
  Front Street Docks, Beaufort, North Carolina, on node 4087 (Gb0094525 and project
  Gp0094525). The feeding study used other B. neritina from Florida. The free-living
  Panamanian colonies were other species of the same class. Their physical results
  apply to those colonies.
- Species attribution in the burial substrate contrast differs between the text, table
  and figure. Colonies shared aquaria. The Florida study scored different zooids within
  colony branches exposed to a mixture of synthetic particles.
related_reviews: []
```
