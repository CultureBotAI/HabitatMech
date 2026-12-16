# Residue amendments and dissolved methane in field paddy soil at Los Baños

- Review: 20261216T233600Z-los-banos-paddy-soil-solution
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:34:56.037935Z
- Finished UTC: 2026-12-16T23:36:00.723649Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across 19 sampling dates in the dry season, mean dissolved methane was 6.04 µL CH₄ per mL soil solution in rice-straw plots and 1.25 µL/mL in green-manure plots. Across 10 sampling dates in the wet season, mean dissolved methane was 5.47 µL CH₄ per mL soil solution in rice-straw plots and 2.46 µL/mL in green-manure plots.

## Scope And Provenance

Wassmann et al. measured dissolved methane in soil solution at the International Rice Research Institute experimental farm in Los Baños, Philippines. They compared amendments containing rice straw or Sesbania green manure in 1997.

Selection: Both frozen source records identify paddy field soil. GOLD records 133 organism assertions on one path with two ecosystem node IDs. PREGO records 30 taxon assertions and lists 25 taxon rows in the frozen table. These aggregate records do not identify particular Los Baños field plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 630994242df11f182176c8b983fd9de935c5e437.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005740 | The native validation passed. |
| overlay | passed | True | ENVO:00005740 | The native validation passed. |
| strict | passed | True | ENVO:00005740 | The native validation passed. |

## Scientific And Domain Assessments

### Organic amendments and methane in the soil solution

evidence: supported. Targets: ENVO:00005740.

In each of the 1997 dry and wet seasons there were four amendment treatments in a randomized complete-block design, with three 4 × 5 m plots per treatment. The two organic treatments each supplied 60 kg organic N and 90 kg urea N per hectare and shared a midtillering and preharvest drainage schedule. The researchers sampled soil solution through porous ceramic tubes and reported dissolved methane concentrations across the top 20 cm. The seasonal means give equal weight to the listed sampling dates. The paper reports chamber emission and ebullition separately.

## Findings

### F1: Paddy field soil lacks an organic-residue comparison for dissolved methane

minor / open / confirmed; issue key: los-banos-paddy-soil-solution.

The prior graphs address a rice genotype comparison and the timing of water levels under irrigation. Wassmann et al. measured dissolved methane in soil solution at the International Rice Research Institute experimental farm in Los Baños, Philippines. They compared amendments containing rice straw or Sesbania green manure in 1997.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Los Baños field comparison of dissolved methane in paddy soil under rice-straw and green-manure amendments.

- Keep both earlier graphs and the original GOLD and PREGO assertions.
- Describe the 0–20 cm solution concentration, matched N inputs, plot allocation and interval sampled in each season.
- Keep the two season means distinct and limit interpretation of the date-specific statistical groupings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Paddy field/soil GOLD row, nodes 5611 and 5613 | supports | Both frozen source records identify paddy field soil. GOLD records 133 organism assertions on one path with two ecosystem node IDs. PREGO records 30 taxon assertions and lists 25 taxon rows in the frozen table. These aggregate records do not identify particular Los Baños field plots. |
| E2 | data/raw/prego_habitats.tsv; PREGO paddy field soil | supports | Both frozen source records identify paddy field soil. GOLD records 133 organism assertions on one path with two ecosystem node IDs. PREGO records 30 taxon assertions and lists 25 taxon rows in the frozen table. These aggregate records do not identify particular Los Baños field plots. |
| E3 | reviews/structured/20261215T224706Z-prachin-buri-paddy-soil-water-levels/review.yaml; Prior field study of dry-season water levels | supports | Prachin Buri supplies a water-level graph. Los Baños adds an independent field soil chemistry comparison. |
| E4 | https://doi.org/10.1023/A:1009838401699; Methods, pp. 108–110, and Table 1 | supports | Wassmann et al. measured dissolved methane in soil solution at the International Rice Research Institute experimental farm in Los Baños, Philippines. They compared amendments containing rice straw or Sesbania green manure in 1997. In each of the 1997 dry and wet seasons there were four amendment treatments in a randomized complete-block design, with three 4 × 5 m plots per treatment. The two organic treatments each supplied 60 kg organic N and 90 kg urea N per hectare and shared a midtillering and preharvest drainage schedule. |
| E5 | https://doi.org/10.1023/A:1009838401699; Table 3, dry and wet season sections, p. 114 | supports | Across 19 sampling dates in the dry season, mean dissolved methane was 6.04 µL CH₄ per mL soil solution in rice-straw plots and 1.25 µL/mL in green-manure plots. Across 10 sampling dates in the wet season, mean dissolved methane was 5.47 µL CH₄ per mL soil solution in rice-straw plots and 2.46 µL/mL in green-manure plots. The researchers sampled soil solution through porous ceramic tubes and reported dissolved methane concentrations across the top 20 cm. The seasonal means give equal weight to the listed sampling dates. The paper reports chamber emission and ebullition separately. |

## Limits And Additional Notes

- Table 3 prints groups a and b for the two seasonal means and describes its Duncan tests at individual sampling dates. It gives no uncertainty around the seasonal means. The soil-solution observations quantify dissolved methane concentration. They do not isolate production, oxidation or export.
- The researchers sampled soil solution through porous ceramic tubes and reported dissolved methane concentrations across the top 20 cm. The seasonal means give equal weight to the listed sampling dates. The paper reports chamber emission and ebullition separately.
- Both frozen source records identify paddy field soil. GOLD records 133 organism assertions on one path with two ecosystem node IDs. PREGO records 30 taxon assertions and lists 25 taxon rows in the frozen table. These aggregate records do not identify particular Los Baños field plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T233600Z-los-banos-paddy-soil-solution
kind: record
repository: CultureBotAI/HabitatMech
title: Residue amendments and dissolved methane in field paddy soil at Los Baños
started_at: '2026-12-16T23:34:56.037935Z'
finished_at: '2026-12-16T23:36:00.723649Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original treatment table, soil-solution assay and the
    two seasonal sections of Table 3. Another reader independently calculated the
    means from the individual sampling dates and verified the field plot allocation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across 19 sampling dates in the dry season, mean dissolved methane was 6.04
  µL CH₄ per mL soil solution in rice-straw plots and 1.25 µL/mL in green-manure plots.
  Across 10 sampling dates in the wet season, mean dissolved methane was 5.47 µL CH₄
  per mL soil solution in rice-straw plots and 2.46 µL/mL in green-manure plots.
source:
  git_revision: 630994242df11f182176c8b983fd9de935c5e437
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: 9716d2a3a5b5b4dbaa10f5ea790154f7ad37d2189e394eb519a7f6cf78a855f1
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261215T224706Z-prachin-buri-paddy-soil-water-levels/review.yaml
    sha256: f5de01a5c592710a2e415b3cd78f41cb7d869cb24616f19d80bf38b2ce99881b
    role: context
targets:
- target_id: ENVO:00005740
  label: paddy field soil
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: Wassmann et al. measured dissolved methane in soil solution at the
    International Rice Research Institute experimental farm in Los Baños, Philippines.
    They compared amendments containing rice straw or Sesbania green manure in 1997.
  selection: Both frozen source records identify paddy field soil. GOLD records 133
    organism assertions on one path with two ecosystem node IDs. PREGO records 30
    taxon assertions and lists 25 taxon rows in the frozen table. These aggregate
    records do not identify particular Los Baños field plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Paddy field/soil GOLD row, nodes 5611 and 5613
  summary: Both frozen source records identify paddy field soil. GOLD records 133
    organism assertions on one path with two ecosystem node IDs. PREGO records 30
    taxon assertions and lists 25 taxon rows in the frozen table. These aggregate
    records do not identify particular Los Baños field plots.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-16T23:36:00.723649Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: PREGO paddy field soil
  summary: Both frozen source records identify paddy field soil. GOLD records 133
    organism assertions on one path with two ecosystem node IDs. PREGO records 30
    taxon assertions and lists 25 taxon rows in the frozen table. These aggregate
    records do not identify particular Los Baños field plots.
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
  accessed_at: '2026-12-16T23:36:00.723649Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261215T224706Z-prachin-buri-paddy-soil-water-levels/review.yaml
  locator: Prior field study of dry-season water levels
  summary: Prachin Buri supplies a water-level graph. Los Baños adds an independent
    field soil chemistry comparison.
  snapshot_sha256: f5de01a5c592710a2e415b3cd78f41cb7d869cb24616f19d80bf38b2ce99881b
  accessed_at: '2026-12-16T23:36:00.723649Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1023/A:1009838401699
  locator: Methods, pp. 108–110, and Table 1
  summary: Wassmann et al. measured dissolved methane in soil solution at the International
    Rice Research Institute experimental farm in Los Baños, Philippines. They compared
    amendments containing rice straw or Sesbania green manure in 1997. In each of
    the 1997 dry and wet seasons there were four amendment treatments in a randomized
    complete-block design, with three 4 × 5 m plots per treatment. The two organic
    treatments each supplied 60 kg organic N and 90 kg urea N per hectare and shared
    a midtillering and preharvest drainage schedule.
  snapshot_sha256: dd6839851ae1252da6fc263c3d1db90cd8b80f424287cadcefe65bc589f0c43f
  accessed_at: '2026-12-16T23:36:00.723649Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1023/A:1009838401699
  locator: Table 3, dry and wet season sections, p. 114
  summary: Across 19 sampling dates in the dry season, mean dissolved methane was
    6.04 µL CH₄ per mL soil solution in rice-straw plots and 1.25 µL/mL in green-manure
    plots. Across 10 sampling dates in the wet season, mean dissolved methane was
    5.47 µL CH₄ per mL soil solution in rice-straw plots and 2.46 µL/mL in green-manure
    plots. The researchers sampled soil solution through porous ceramic tubes and
    reported dissolved methane concentrations across the top 20 cm. The seasonal means
    give equal weight to the listed sampling dates. The paper reports chamber emission
    and ebullition separately.
  snapshot_sha256: dd6839851ae1252da6fc263c3d1db90cd8b80f424287cadcefe65bc589f0c43f
  accessed_at: '2026-12-16T23:36:00.723649Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/los-banos-paddy-soil-solution/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/los-banos-paddy-soil-solution/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/los-banos-paddy-soil-solution/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Organic amendments and methane in the soil solution
  outcome: supported
  summary: In each of the 1997 dry and wet seasons there were four amendment treatments
    in a randomized complete-block design, with three 4 × 5 m plots per treatment.
    The two organic treatments each supplied 60 kg organic N and 90 kg urea N per
    hectare and shared a midtillering and preharvest drainage schedule. The researchers
    sampled soil solution through porous ceramic tubes and reported dissolved methane
    concentrations across the top 20 cm. The seasonal means give equal weight to the
    listed sampling dates. The paper reports chamber emission and ebullition separately.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: los-banos-paddy-soil-solution
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paddy field soil lacks an organic-residue comparison for dissolved methane
  description: The prior graphs address a rice genotype comparison and the timing
    of water levels under irrigation. Wassmann et al. measured dissolved methane in
    soil solution at the International Rice Research Institute experimental farm in
    Los Baños, Philippines. They compared amendments containing rice straw or Sesbania
    green manure in 1997.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Los Baños field comparison of dissolved methane in paddy soil
    under rice-straw and green-manure amendments.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep both earlier graphs and the original GOLD and PREGO assertions.
  - Describe the 0–20 cm solution concentration, matched N inputs, plot allocation
    and interval sampled in each season.
  - Keep the two season means distinct and limit interpretation of the date-specific
    statistical groupings.
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- Table 3 prints groups a and b for the two seasonal means and describes its Duncan
  tests at individual sampling dates. It gives no uncertainty around the seasonal
  means. The soil-solution observations quantify dissolved methane concentration.
  They do not isolate production, oxidation or export.
- The researchers sampled soil solution through porous ceramic tubes and reported
  dissolved methane concentrations across the top 20 cm. The seasonal means give equal
  weight to the listed sampling dates. The paper reports chamber emission and ebullition
  separately.
- Both frozen source records identify paddy field soil. GOLD records 133 organism
  assertions on one path with two ecosystem node IDs. PREGO records 30 taxon assertions
  and lists 25 taxon rows in the frozen table. These aggregate records do not identify
  particular Los Baños field plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224706Z-prachin-buri-paddy-soil-water-levels
  relationship: follows_up
```
