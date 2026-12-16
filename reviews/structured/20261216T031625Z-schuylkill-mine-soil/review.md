# Mine-soil pH and total carbon under two reclamation treatments in Pennsylvania

- Review: 20261216T031625Z-schuylkill-mine-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T03:14:43.596280Z
- Finished UTC: 2026-12-16T03:16:25.396387Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 2009 the 0–5 cm mine soil had pH 7.28 under Compost 1 and 6.99 under limestone and fertilizer. Total carbon concentration was 94.2 and 48.1 g/kg, respectively.

## Scope And Provenance

Stehouwer et al. worked at an abandoned coal surface mine in Schuylkill County, Pennsylvania. The soil was a very channery sandy loam classified as a strip-mine Udorthent, with coal fragments in the spoil. In 2006 the field experiment assigned five reclamation treatments in four randomized complete blocks. The selected comparison is the lower compost rate (Compost 1, composted poultry manure with woody and leaf material) versus the standard limestone and inorganic fertilizer treatment. Each treatment had four plots; the plots were also seeded and straw-mulched.

Selection: The native definition covers soil at a site used for mining. The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Unclassified &gt; Mine has nine frozen ORGANISM assertions. The Pennsylvania field experiment is independently documented and supplies no identification with those records. The Pilbara glasshouse inoculum and rewetting assay remains a separate graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.17a7055549 | data/habitats/terrestrial/mine__d26624ca.yaml | generated | mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.17a7055549 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.17a7055549 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.17a7055549 | The native validation passed. |

## Scientific And Domain Assessments

### Measured soil pH and carbon concentration in field reclamation plots

evidence: supported. Targets: habitatmech:GOLD.17a7055549.

Five soil cores were composited for each plot. Table 2 assigns different significance letters to the two treatments for both pH and total carbon at α = 0.05. These are comparisons between complete reclamation treatments at one mine. Carbon was measured by combustion on air-dried, sieved soil. Coal fragments and carbon-containing amendments were present. This is a mass-based total carbon concentration, with no partition between recent organic inputs, geological carbon or carbonate and no measured change in carbon stock.

## Findings

### F1: Mine soil has no direct field comparison of reclamation amendments and soil chemistry

minor / open / confirmed; issue key: schuylkill-mine-soil.

The original Pilbara graph documents an assay of treated pots. A separately measured Pennsylvania field trial supplies two soil endpoints under replicated reclamation treatments.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Schuylkill County field comparison of mine-soil pH and total carbon under Compost 1 and limestone plus fertilizer.

- Check the four original Table 2 entries, replication and individual plot composites, and preserve the active comparator and whole-treatment scope.
- Record the carbon basis and source discrepancies, retain every earlier record field and event, and verify the single-owner projection, forced canary, strict record, overlay and append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine__d26624ca.yaml; Complete mine-soil record, source path, identity and existing Pilbara study | supports | The native definition covers soil at a site used for mining. The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Unclassified &gt; Mine has nine frozen ORGANISM assertions. The Pennsylvania field experiment is independently documented and supplies no identification with those records. The Pilbara glasshouse inoculum and rewetting assay remains a separate graph. |
| E2 | https://doi.org/10.21000/JASMR10011184; Methods pp. 1188–1191, Tables 1 and 2 | supports | Stehouwer et al. worked at an abandoned coal surface mine in Schuylkill County, Pennsylvania. The soil was a very channery sandy loam classified as a strip-mine Udorthent, with coal fragments in the spoil. In 2006 the field experiment assigned five reclamation treatments in four randomized complete blocks. The selected comparison is the lower compost rate (Compost 1, composted poultry manure with woody and leaf material) versus the standard limestone and inorganic fertilizer treatment. Each treatment had four plots; the plots were also seeded and straw-mulched. Table 2 labels the 2009 observations as spring, while the sampling methods describe autumn follow-up collections. The comparison uses 2009, three years after treatment. Table 1 and the abstract give different nominal masses for Compost 1, so the treatment is identified by its table label. |
| E3 | https://www.asrs.us/wp-content/uploads/2021/09/1184-Stehouwer.pdf; Table 2, printed p. 1192, Compost 1 and Lime and fertilizer rows in 2009 | supports | In 2009 the 0–5 cm mine soil had pH 7.28 under Compost 1 and 6.99 under limestone and fertilizer. Total carbon concentration was 94.2 and 48.1 g/kg, respectively. Five soil cores were composited for each plot. Table 2 assigns different significance letters to the two treatments for both pH and total carbon at α = 0.05. These are comparisons between complete reclamation treatments at one mine. Carbon was measured by combustion on air-dried, sieved soil. Coal fragments and carbon-containing amendments were present. This is a mass-based total carbon concentration, with no partition between recent organic inputs, geological carbon or carbonate and no measured change in carbon stock. |

## Limits And Additional Notes

- Table 2 labels the 2009 observations as spring, while the sampling methods describe autumn follow-up collections. The comparison uses 2009, three years after treatment. Table 1 and the abstract give different nominal masses for Compost 1, so the treatment is identified by its table label.
- Carbon was measured by combustion on air-dried, sieved soil. Coal fragments and carbon-containing amendments were present. This is a mass-based total carbon concentration, with no partition between recent organic inputs, geological carbon or carbonate and no measured change in carbon stock.
- The native definition covers soil at a site used for mining. The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Unclassified &gt; Mine has nine frozen ORGANISM assertions. The Pennsylvania field experiment is independently documented and supplies no identification with those records. The Pilbara glasshouse inoculum and rewetting assay remains a separate graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T031625Z-schuylkill-mine-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Mine-soil pH and total carbon under two reclamation treatments in Pennsylvania
started_at: '2026-12-16T03:14:43.596280Z'
finished_at: '2026-12-16T03:16:25.396387Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the publisher’s full proceedings paper including
    its plotted site, treatment table, sampling methods and printed Table 2. A second
    curator independently verified the four Table 2 entries, significance letters,
    four blocks, five cores per plot, active comparator and soil carbon denominator.
    They also confirmed the season and dose discrepancies between source sections.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 2009 the 0–5 cm mine soil had pH 7.28 under Compost 1 and 6.99 under limestone
  and fertilizer. Total carbon concentration was 94.2 and 48.1 g/kg, respectively.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine__d26624ca.yaml
    sha256: a7bd3d5b8c23d3974169457497434573feed55ea88366e36e1c2fb788c761b10
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T172037Z-mine-soil-inoculum-co2-response/review.yaml
    sha256: be5e67cff9819021d71d1f101d56d91569c69ad422ebcacc1f20210d7cd71645
    role: context
targets:
- target_id: habitatmech:GOLD.17a7055549
  label: mine soil
  path: data/habitats/terrestrial/mine__d26624ca.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
scope:
  description: Stehouwer et al. worked at an abandoned coal surface mine in Schuylkill
    County, Pennsylvania. The soil was a very channery sandy loam classified as a
    strip-mine Udorthent, with coal fragments in the spoil. In 2006 the field experiment
    assigned five reclamation treatments in four randomized complete blocks. The selected
    comparison is the lower compost rate (Compost 1, composted poultry manure with
    woody and leaf material) versus the standard limestone and inorganic fertilizer
    treatment. Each treatment had four plots; the plots were also seeded and straw-mulched.
  selection: The native definition covers soil at a site used for mining. The GOLD
    path Environmental > Terrestrial > Soil > Unclassified > Mine has nine frozen
    ORGANISM assertions. The Pennsylvania field experiment is independently documented
    and supplies no identification with those records. The Pilbara glasshouse inoculum
    and rewetting assay remains a separate graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.17a7055549
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine__d26624ca.yaml
  locator: Complete mine-soil record, source path, identity and existing Pilbara study
  summary: The native definition covers soil at a site used for mining. The GOLD path
    Environmental > Terrestrial > Soil > Unclassified > Mine has nine frozen ORGANISM
    assertions. The Pennsylvania field experiment is independently documented and
    supplies no identification with those records. The Pilbara glasshouse inoculum
    and rewetting assay remains a separate graph.
  snapshot_sha256: a7bd3d5b8c23d3974169457497434573feed55ea88366e36e1c2fb788c761b10
  accessed_at: '2026-12-16T03:16:25.396387Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.21000/JASMR10011184
  locator: Methods pp. 1188–1191, Tables 1 and 2
  summary: Stehouwer et al. worked at an abandoned coal surface mine in Schuylkill
    County, Pennsylvania. The soil was a very channery sandy loam classified as a
    strip-mine Udorthent, with coal fragments in the spoil. In 2006 the field experiment
    assigned five reclamation treatments in four randomized complete blocks. The selected
    comparison is the lower compost rate (Compost 1, composted poultry manure with
    woody and leaf material) versus the standard limestone and inorganic fertilizer
    treatment. Each treatment had four plots; the plots were also seeded and straw-mulched.
    Table 2 labels the 2009 observations as spring, while the sampling methods describe
    autumn follow-up collections. The comparison uses 2009, three years after treatment.
    Table 1 and the abstract give different nominal masses for Compost 1, so the treatment
    is identified by its table label.
  snapshot_sha256: cbb510264cb716c30eaffda2f6874a2812b378c829fec9797363d8675ea67bc9
  accessed_at: '2026-12-16T03:16:25.396387Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.asrs.us/wp-content/uploads/2021/09/1184-Stehouwer.pdf
  locator: Table 2, printed p. 1192, Compost 1 and Lime and fertilizer rows in 2009
  summary: In 2009 the 0–5 cm mine soil had pH 7.28 under Compost 1 and 6.99 under
    limestone and fertilizer. Total carbon concentration was 94.2 and 48.1 g/kg, respectively.
    Five soil cores were composited for each plot. Table 2 assigns different significance
    letters to the two treatments for both pH and total carbon at α = 0.05. These
    are comparisons between complete reclamation treatments at one mine. Carbon was
    measured by combustion on air-dried, sieved soil. Coal fragments and carbon-containing
    amendments were present. This is a mass-based total carbon concentration, with
    no partition between recent organic inputs, geological carbon or carbonate and
    no measured change in carbon stock.
  snapshot_sha256: 264c1929aa9b7fca34017834aa443690d008d5c202ed5207f1377b4cb8a46471
  accessed_at: '2026-12-16T03:16:25.396387Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mine__d26624ca.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/schuylkill-mine-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/schuylkill-mine-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/schuylkill-mine-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured soil pH and carbon concentration in field reclamation plots
  outcome: supported
  summary: Five soil cores were composited for each plot. Table 2 assigns different
    significance letters to the two treatments for both pH and total carbon at α =
    0.05. These are comparisons between complete reclamation treatments at one mine.
    Carbon was measured by combustion on air-dried, sieved soil. Coal fragments and
    carbon-containing amendments were present. This is a mass-based total carbon concentration,
    with no partition between recent organic inputs, geological carbon or carbonate
    and no measured change in carbon stock.
  target_ids:
  - habitatmech:GOLD.17a7055549
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: schuylkill-mine-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Mine soil has no direct field comparison of reclamation amendments and soil
    chemistry
  description: The original Pilbara graph documents an assay of treated pots. A separately
    measured Pennsylvania field trial supplies two soil endpoints under replicated
    reclamation treatments.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Schuylkill County field comparison of mine-soil pH and total
    carbon under Compost 1 and limestone plus fertilizer.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the four original Table 2 entries, replication and individual plot composites,
    and preserve the active comparator and whole-treatment scope.
  - Record the carbon basis and source discrepancies, retain every earlier record
    field and event, and verify the single-owner projection, forced canary, strict
    record, overlay and append-only history.
  target_ids:
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
limitations:
- Table 2 labels the 2009 observations as spring, while the sampling methods describe
  autumn follow-up collections. The comparison uses 2009, three years after treatment.
  Table 1 and the abstract give different nominal masses for Compost 1, so the treatment
  is identified by its table label.
- Carbon was measured by combustion on air-dried, sieved soil. Coal fragments and
  carbon-containing amendments were present. This is a mass-based total carbon concentration,
  with no partition between recent organic inputs, geological carbon or carbonate
  and no measured change in carbon stock.
- The native definition covers soil at a site used for mining. The GOLD path Environmental
  > Terrestrial > Soil > Unclassified > Mine has nine frozen ORGANISM assertions.
  The Pennsylvania field experiment is independently documented and supplies no identification
  with those records. The Pilbara glasshouse inoculum and rewetting assay remains
  a separate graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The applied follow-up covers the retained mine-soil identity and earlier
    graph. This review adds an independent field source and leaves the earlier finding
    dispositions in place.
```
