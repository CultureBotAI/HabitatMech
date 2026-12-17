# Review Fire Island beach and dune change during Hurricane Sandy

- Review: 20261217T083009Z-fire-island-sea-coast-storm-surveys
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:28:41.515054Z
- Finished UTC: 2026-12-17T08:30:09.789076Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Atlantic shore surveys at Fire Island recorded a mean 54.4% loss of beach and dune profile volume between May and November 2012. The shorter October–November ground surveys found a 35.4% mean loss at nine positions. Mapped overwash deposits contained an estimated 509,354 m³ of sand inland of the primary dune.

## Scope And Provenance

Assess measured storm-associated volume losses and overwash deposition on one Atlantic barrier coast.

Selection: The ENVO sea coast extends inland from the sea to the first major terrain change. The beach and primary dunes studied here face the Atlantic on Fire Island, New York. The terrestrial owner retains its exact PREGO attestation with 79 taxon associations. A former GOLD coastal-soil mapping was separated.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aaccda9657cf0e99b40c41105125fafb531b06b2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000303 | data/habitats/terrestrial/sea_coast.yaml | generated | sea coast |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000303 | The native validation passed. |
| overlay | passed | True | ENVO:00000303 | The native validation passed. |
| strict | passed | True | ENVO:00000303 | The native validation passed. |

## Scientific And Domain Assessments

### Beach and dune erosion and inland sand deposition during Hurricane Sandy at Fire Island

evidence: supported. Targets: ENVO:00000303.

Hurricane Sandy made landfall on October 29, 2012. The USGS compared May 7 and November 5 airborne lidar at 42 cross-shore positions on the Atlantic face of Fire Island. It integrated each profile above the lowest elevation shared across surveys at that position. The May reference precedes landfall by nearly six months. October 28 ground measurements showed some differences from May in berm and lower-beach geometry (Hapke et al., §§2.1–2.3 and Table 1). Across lidar profiles the mean loss was 54.4% of pre-storm beach and dune profile volume from May 7 to November 5, 2012 (Table 2, Fig. 5). Percent change is relative to the initial volume on each profile. The authors separately estimate approximately 3.5 million m³ of subaerial volume loss from the island-wide profiles (§3.4). Nine field profiles in western and central Fire Island gave a mean volume loss of 35.4% relative to their immediate pre-storm volumes, ranging from 22% to 53% across positions. The surveys bracketed landfall from October 28 to November 2 or 4. This shorter field comparison excludes eastern Fire Island (§3.1.1, Table 2, Fig. 5). Within a week the team mapped 50 overwash fans. Field and aerial mapping, 797 thickness measurements and spatial interpolation yielded an estimated 509,354 m³ over 1,620,988 m² inland of the primary dune. This is about 14% of the estimated 3.5 million m³ of beach and dune volume lost. Ground mapping covered 73% of the deposit area. For the remainder, investigators delineated deposits on November 4 photographs and estimated thickness from nearby fans and relative elevations (§§2.5, 3.4, Table 7). USGS Data Series 931, version 1.1, provides the ground-survey archive at ten cross-shore locations across 16 dates beginning October 28, 2012. The nine profiles in the immediate paired field comparison and the 42 airborne lidar locations have distinct spatial coverage. One storm affected one island. Table 2 gives 42 lidar profiles, although its three subregional counts sum to 34. Table 6 also differs slightly in its percentage summary and has an ambiguous unit header. The graph uses Table 2 and the accompanying Results. Deposit thickness was referenced to a presumed pre-storm vegetation horizon. Teams prioritized developed areas before road clearance disturbed deposits. Section 3.4 reports overwash along 41% of island length while the summary gives 46.6%. Neither percentage measures deposit area. Offshore transport of the remaining volume is inferred.

## Findings

### F1: The sea coast lacks field evidence on storm erosion and overwash deposition

minor / open / confirmed; issue key: fire-island-sea-coast-storm-surveys.

Atlantic shore surveys at Fire Island recorded a mean 54.4% loss of beach and dune profile volume between May and November 2012. The shorter October–November ground surveys found a 35.4% mean loss at nine positions. Mapped overwash deposits contained an estimated 509,354 m³ of sand inland of the primary dune.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Fire Island field comparison of beach and dune erosion and estimated inland overwash deposition.

- Preserve the Chinese beach-sediment chemistry graph and distinguish the Great South Bay lagoon study of the same hurricane.
- Record each survey interval and denominator and preserve the distinct spatial coverage of the ground and airborne profiles.
- Use Table 7 overwash area and estimated volume without selecting an unresolved fraction of island length.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00000303; Exact terrestrial ENVO region, PREGO source and earlier laboratory study. | supports | The ENVO sea coast extends inland from the sea to the first major terrain change. The beach and primary dunes studied here face the Atlantic on Fire Island, New York. The terrestrial owner retains its exact PREGO attestation with 79 taxon associations. A former GOLD coastal-soil mapping was separated. The existing Sanggou Bay graph measures glucose-stimulated oxygen consumption in beach sediment reactors. The previous review classified that laboratory evidence. A separate lagoon graph on ENVO:00000038 concerns surface salinity in Great South Bay after the same October 2012 storm breached Fire Island. |
| E2 | https://doi.org/10.3133/ofr20131231; USGS OFR §§2.1–2.5, 3.1.1 and 3.4, Tables 1, 2 and 7. | supports | Hurricane Sandy made landfall on October 29, 2012. The USGS compared May 7 and November 5 airborne lidar at 42 cross-shore positions on the Atlantic face of Fire Island. It integrated each profile above the lowest elevation shared across surveys at that position. The May reference precedes landfall by nearly six months. October 28 ground measurements showed some differences from May in berm and lower-beach geometry (Hapke et al., §§2.1–2.3 and Table 1). Across lidar profiles the mean loss was 54.4% of pre-storm beach and dune profile volume from May 7 to November 5, 2012 (Table 2, Fig. 5). Percent change is relative to the initial volume on each profile. The authors separately estimate approximately 3.5 million m³ of subaerial volume loss from the island-wide profiles (§3.4). Nine field profiles in western and central Fire Island gave a mean volume loss of 35.4% relative to their immediate pre-storm volumes, ranging from 22% to 53% across positions. The surveys bracketed landfall from October 28 to November 2 or 4. This shorter field comparison excludes eastern Fire Island (§3.1.1, Table 2, Fig. 5). Within a week the team mapped 50 overwash fans. Field and aerial mapping, 797 thickness measurements and spatial interpolation yielded an estimated 509,354 m³ over 1,620,988 m² inland of the primary dune. This is about 14% of the estimated 3.5 million m³ of beach and dune volume lost. Ground mapping covered 73% of the deposit area. For the remainder, investigators delineated deposits on November 4 photographs and estimated thickness from nearby fans and relative elevations (§§2.5, 3.4, Table 7). |
| E3 | https://doi.org/10.3133/ds931; Version 1.1, field survey overview and cross-shore profile data inventory. | supports | USGS Data Series 931, version 1.1, provides the ground-survey archive at ten cross-shore locations across 16 dates beginning October 28, 2012. The nine profiles in the immediate paired field comparison and the 42 airborne lidar locations have distinct spatial coverage. |
| E4 | reviews/structured/20261215T113838Z-sea-coast-experimental-evidence-design/review.yaml; Earlier laboratory classification review of the Sanggou Bay reactor experiment. | supports | The existing Sanggou Bay graph measures glucose-stimulated oxygen consumption in beach sediment reactors. The previous review classified that laboratory evidence. A separate lagoon graph on ENVO:00000038 concerns surface salinity in Great South Bay after the same October 2012 storm breached Fire Island. |

## Limits And Additional Notes

- The ENVO sea coast extends inland from the sea to the first major terrain change. The beach and primary dunes studied here face the Atlantic on Fire Island, New York. The terrestrial owner retains its exact PREGO attestation with 79 taxon associations. A former GOLD coastal-soil mapping was separated.
- The existing Sanggou Bay graph measures glucose-stimulated oxygen consumption in beach sediment reactors. The previous review classified that laboratory evidence. A separate lagoon graph on ENVO:00000038 concerns surface salinity in Great South Bay after the same October 2012 storm breached Fire Island.
- One storm affected one island. Table 2 gives 42 lidar profiles, although its three subregional counts sum to 34. Table 6 also differs slightly in its percentage summary and has an ambiguous unit header. The graph uses Table 2 and the accompanying Results. Deposit thickness was referenced to a presumed pre-storm vegetation horizon. Teams prioritized developed areas before road clearance disturbed deposits. Section 3.4 reports overwash along 41% of island length while the summary gives 46.6%. Neither percentage measures deposit area. Offshore transport of the remaining volume is inferred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T083009Z-fire-island-sea-coast-storm-surveys
kind: record
repository: CultureBotAI/HabitatMech
title: Review Fire Island beach and dune change during Hurricane Sandy
started_at: '2026-12-17T08:28:41.515054Z'
finished_at: '2026-12-17T08:30:09.789076Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the numerical tables with the survey methods, deposit
    mapping methods, summary and companion ground-survey inventory. I checked previous
    reviews and graph evidence for this coast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Atlantic shore surveys at Fire Island recorded a mean 54.4% loss of beach
  and dune profile volume between May and November 2012. The shorter October–November
  ground surveys found a 35.4% mean loss at nine positions. Mapped overwash deposits
  contained an estimated 509,354 m³ of sand inland of the primary dune.
source:
  git_revision: aaccda9657cf0e99b40c41105125fafb531b06b2
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/sea_coast.yaml
    sha256: ae2fe087c6ae0a460964cb0de9dd8b0e11b15eb586c4ace9d2f67f52e28096ee
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261215T113838Z-sea-coast-experimental-evidence-design/review.yaml
    sha256: bafb3c45c9e3fc4550d6159aa14675ce2e178d7b82fb25d49bde47b6283286a4
    role: context
targets:
- target_id: ENVO:00000303
  label: sea coast
  path: data/habitats/terrestrial/sea_coast.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative study graph
scope:
  description: Assess measured storm-associated volume losses and overwash deposition
    on one Atlantic barrier coast.
  selection: The ENVO sea coast extends inland from the sea to the first major terrain
    change. The beach and primary dunes studied here face the Atlantic on Fire Island,
    New York. The terrestrial owner retains its exact PREGO attestation with 79 taxon
    associations. A former GOLD coastal-soil mapping was separated.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000303
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00000303
  locator: Exact terrestrial ENVO region, PREGO source and earlier laboratory study.
  summary: The ENVO sea coast extends inland from the sea to the first major terrain
    change. The beach and primary dunes studied here face the Atlantic on Fire Island,
    New York. The terrestrial owner retains its exact PREGO attestation with 79 taxon
    associations. A former GOLD coastal-soil mapping was separated. The existing Sanggou
    Bay graph measures glucose-stimulated oxygen consumption in beach sediment reactors.
    The previous review classified that laboratory evidence. A separate lagoon graph
    on ENVO:00000038 concerns surface salinity in Great South Bay after the same October
    2012 storm breached Fire Island.
  snapshot_sha256: ae2fe087c6ae0a460964cb0de9dd8b0e11b15eb586c4ace9d2f67f52e28096ee
  accessed_at: '2026-12-17T08:30:09.789076Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3133/ofr20131231
  locator: USGS OFR §§2.1–2.5, 3.1.1 and 3.4, Tables 1, 2 and 7.
  summary: Hurricane Sandy made landfall on October 29, 2012. The USGS compared May
    7 and November 5 airborne lidar at 42 cross-shore positions on the Atlantic face
    of Fire Island. It integrated each profile above the lowest elevation shared across
    surveys at that position. The May reference precedes landfall by nearly six months.
    October 28 ground measurements showed some differences from May in berm and lower-beach
    geometry (Hapke et al., §§2.1–2.3 and Table 1). Across lidar profiles the mean
    loss was 54.4% of pre-storm beach and dune profile volume from May 7 to November
    5, 2012 (Table 2, Fig. 5). Percent change is relative to the initial volume on
    each profile. The authors separately estimate approximately 3.5 million m³ of
    subaerial volume loss from the island-wide profiles (§3.4). Nine field profiles
    in western and central Fire Island gave a mean volume loss of 35.4% relative to
    their immediate pre-storm volumes, ranging from 22% to 53% across positions. The
    surveys bracketed landfall from October 28 to November 2 or 4. This shorter field
    comparison excludes eastern Fire Island (§3.1.1, Table 2, Fig. 5). Within a week
    the team mapped 50 overwash fans. Field and aerial mapping, 797 thickness measurements
    and spatial interpolation yielded an estimated 509,354 m³ over 1,620,988 m² inland
    of the primary dune. This is about 14% of the estimated 3.5 million m³ of beach
    and dune volume lost. Ground mapping covered 73% of the deposit area. For the
    remainder, investigators delineated deposits on November 4 photographs and estimated
    thickness from nearby fans and relative elevations (§§2.5, 3.4, Table 7).
  snapshot_sha256: 487a9000ae6eb89cc3c5d1df54e1673c436eb7f6289e6b064f394594f4d2c103
  accessed_at: '2026-12-17T08:30:09.789076Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3133/ds931
  locator: Version 1.1, field survey overview and cross-shore profile data inventory.
  summary: USGS Data Series 931, version 1.1, provides the ground-survey archive at
    ten cross-shore locations across 16 dates beginning October 28, 2012. The nine
    profiles in the immediate paired field comparison and the 42 airborne lidar locations
    have distinct spatial coverage.
  snapshot_sha256: 9e203576f3f7908fd31b6bdbd9592fff453ecc5908d47ee353a1628be2e55d51
  accessed_at: '2026-12-17T08:30:09.789076Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261215T113838Z-sea-coast-experimental-evidence-design/review.yaml
  locator: Earlier laboratory classification review of the Sanggou Bay reactor experiment.
  summary: The existing Sanggou Bay graph measures glucose-stimulated oxygen consumption
    in beach sediment reactors. The previous review classified that laboratory evidence.
    A separate lagoon graph on ENVO:00000038 concerns surface salinity in Great South
    Bay after the same October 2012 storm breached Fire Island.
  snapshot_sha256: bafb3c45c9e3fc4550d6159aa14675ce2e178d7b82fb25d49bde47b6283286a4
  accessed_at: '2026-12-17T08:30:09.789076Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/fire-island-sea-coast-storm-surveys/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/fire-island-sea-coast-storm-surveys/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/fire-island-sea-coast-storm-surveys/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Beach and dune erosion and inland sand deposition during Hurricane Sandy
    at Fire Island
  outcome: supported
  summary: Hurricane Sandy made landfall on October 29, 2012. The USGS compared May
    7 and November 5 airborne lidar at 42 cross-shore positions on the Atlantic face
    of Fire Island. It integrated each profile above the lowest elevation shared across
    surveys at that position. The May reference precedes landfall by nearly six months.
    October 28 ground measurements showed some differences from May in berm and lower-beach
    geometry (Hapke et al., §§2.1–2.3 and Table 1). Across lidar profiles the mean
    loss was 54.4% of pre-storm beach and dune profile volume from May 7 to November
    5, 2012 (Table 2, Fig. 5). Percent change is relative to the initial volume on
    each profile. The authors separately estimate approximately 3.5 million m³ of
    subaerial volume loss from the island-wide profiles (§3.4). Nine field profiles
    in western and central Fire Island gave a mean volume loss of 35.4% relative to
    their immediate pre-storm volumes, ranging from 22% to 53% across positions. The
    surveys bracketed landfall from October 28 to November 2 or 4. This shorter field
    comparison excludes eastern Fire Island (§3.1.1, Table 2, Fig. 5). Within a week
    the team mapped 50 overwash fans. Field and aerial mapping, 797 thickness measurements
    and spatial interpolation yielded an estimated 509,354 m³ over 1,620,988 m² inland
    of the primary dune. This is about 14% of the estimated 3.5 million m³ of beach
    and dune volume lost. Ground mapping covered 73% of the deposit area. For the
    remainder, investigators delineated deposits on November 4 photographs and estimated
    thickness from nearby fans and relative elevations (§§2.5, 3.4, Table 7). USGS
    Data Series 931, version 1.1, provides the ground-survey archive at ten cross-shore
    locations across 16 dates beginning October 28, 2012. The nine profiles in the
    immediate paired field comparison and the 42 airborne lidar locations have distinct
    spatial coverage. One storm affected one island. Table 2 gives 42 lidar profiles,
    although its three subregional counts sum to 34. Table 6 also differs slightly
    in its percentage summary and has an ambiguous unit header. The graph uses Table
    2 and the accompanying Results. Deposit thickness was referenced to a presumed
    pre-storm vegetation horizon. Teams prioritized developed areas before road clearance
    disturbed deposits. Section 3.4 reports overwash along 41% of island length while
    the summary gives 46.6%. Neither percentage measures deposit area. Offshore transport
    of the remaining volume is inferred.
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: fire-island-sea-coast-storm-surveys
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sea coast lacks field evidence on storm erosion and overwash deposition
  description: Atlantic shore surveys at Fire Island recorded a mean 54.4% loss of
    beach and dune profile volume between May and November 2012. The shorter October–November
    ground surveys found a 35.4% mean loss at nine positions. Mapped overwash deposits
    contained an estimated 509,354 m³ of sand inland of the primary dune.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Fire Island field comparison of beach and dune erosion and
    estimated inland overwash deposition.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the Chinese beach-sediment chemistry graph and distinguish the Great
    South Bay lagoon study of the same hurricane.
  - Record each survey interval and denominator and preserve the distinct spatial
    coverage of the ground and airborne profiles.
  - Use Table 7 overwash area and estimated volume without selecting an unresolved
    fraction of island length.
  target_ids:
  - ENVO:00000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative study graph
limitations:
- The ENVO sea coast extends inland from the sea to the first major terrain change.
  The beach and primary dunes studied here face the Atlantic on Fire Island, New York.
  The terrestrial owner retains its exact PREGO attestation with 79 taxon associations.
  A former GOLD coastal-soil mapping was separated.
- The existing Sanggou Bay graph measures glucose-stimulated oxygen consumption in
  beach sediment reactors. The previous review classified that laboratory evidence.
  A separate lagoon graph on ENVO:00000038 concerns surface salinity in Great South
  Bay after the same October 2012 storm breached Fire Island.
- One storm affected one island. Table 2 gives 42 lidar profiles, although its three
  subregional counts sum to 34. Table 6 also differs slightly in its percentage summary
  and has an ambiguous unit header. The graph uses Table 2 and the accompanying Results.
  Deposit thickness was referenced to a presumed pre-storm vegetation horizon. Teams
  prioritized developed areas before road clearance disturbed deposits. Section 3.4
  reports overwash along 41% of island length while the summary gives 46.6%. Neither
  percentage measures deposit area. Offshore transport of the remaining volume is
  inferred.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T113838Z-sea-coast-experimental-evidence-design
  relationship: The existing Sanggou Bay graph measures glucose-stimulated oxygen
    consumption in beach sediment reactors. The previous review classified that laboratory
    evidence. A separate lagoon graph on ENVO:00000038 concerns surface salinity in
    Great South Bay after the same October 2012 storm breached Fire Island.
```
