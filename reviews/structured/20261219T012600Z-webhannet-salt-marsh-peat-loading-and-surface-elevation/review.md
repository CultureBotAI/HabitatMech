# Winter loading depressed the peat surface of a Maine salt marsh

- Review: 20261219T012600Z-webhannet-salt-marsh-peat-loading-and-surface-elevation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T01:24:46.163389Z
- Finished UTC: 2026-12-19T01:26:00.789892Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Argow and FitzGerald placed ice-equivalent weights on the frozen high marsh at Wells, Maine. The two heaviest loads depressed the peat surface relative to an open quadrant. The surface rebounded after the weights were removed. A separate two-winter survey compared natural ice thickness with marsh surface elevation change.

## Scope And Provenance

Winter ice-equivalent loads and post-removal elevation of natural high-marsh peat at Wells, with the separate nine-site ice-thickness survey.

Selection: The existing soil graphs document chemicals, nutrients and warming. The winter peat experiment adds a field measurement of physical displacement and rebound under a specified load.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 21a14ae482589fadc61c07ab8d7bad00ca3dadd8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3d17e0fdbe | data/habitats/terrestrial/salt_marsh__657e2c21.yaml | generated | wetland salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3d17e0fdbe | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3d17e0fdbe | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3d17e0fdbe | The native validation passed. |

## Scientific And Domain Assessments

### Winter loading depressed the peat surface of a Maine salt marsh

evidence: supported. Targets: habitatmech:GOLD.3d17e0fdbe.

High-marsh surface peat in the Webhannet salt marsh at Wells, Maine, supplied the field setting. The authors positioned winter loads on three quadrants of surface elevation station OXH1 and left a fourth quadrant open. This high marsh sits above mean high water and floods during spring tides or storm surges. The OXH1 site held four quadrants around one surface elevation table. The west, east and north quadrants received weights equivalent to 12, 24 and 46 cm of ice, respectively. The south quadrant served as the open control. The quadrants were selected to separate the heaviest load and control. The three loaded quadrants carried weights equivalent to 12, 24 and 46 cm of ice for 105 days during winter 2003–2004. Relative to the open control, the authors report peat surface depression of 3.0 ± 0.8 mm at 24 cm and 6.9 ± 0.3 mm at 46 cm. The 12 cm quadrant and control both rose slightly in absolute elevation during loading. Each treatment occupied one quadrant. The nine pin positions within each quadrant underpin the uncertainty calculation in Figures 8–9. After removal all four quadrants gained elevation over two weeks. The 24 cm quadrant had returned near the control by the two-week visit, while the 46 cm quadrant still showed residual depression. By the one-month visit the investigators reported recovery relative to the control at all loads. Surface elevation was measured against the same station on successive visits. At nine separate measurement sites in the same marsh the investigators compared naturally accumulated shore-fast ice with the change in peat surface elevation. The association was weak in both winters (2003: R² = 0.02, P = 0.73; 2004: R² = 0.00, P = 0.92). This field comparison has nine sites per winter. The assigned loading experiment used only station OXH1.

## Findings

### F1: Winter loading and recovery of the high-marsh peat surface lack a measured field example

minor / open / confirmed; issue key: webhannet-salt-marsh-peat-loading-and-surface-elevation.

Argow and FitzGerald placed ice-equivalent weights on the frozen high marsh at Wells, Maine. The two heaviest loads depressed the peat surface relative to an open quadrant. The surface rebounded after the weights were removed. A separate two-winter survey compared natural ice thickness with marsh surface elevation change.

## Recommended Actions And Acceptance Checks

### ACT1

Add the winter loading, surface displacement and post-load recovery observations and distinguish the survey comparison.

- Retain the wetland salt marsh soil source path and three previous graphs.
- Verify the individual quadrant assignments, two measured displacements and recovery follow-up.
- Keep the separate natural ice survey and the inconsistent fitted coefficient distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh__657e2c21.yaml; GOLD wetland salt marsh soil and its three prior graphs | supports | The archived source establishes the wetland salt marsh soil category. The Wells study supplies an independent field example. |
| E2 | DOI:10.1016/j.ecss.2006.05.006; Study area pp. 361–363, Methods p. 364 and Figure 5a, supratidal peat surface and four quadrants | supports | High-marsh surface peat in the Webhannet salt marsh at Wells, Maine, supplied the field setting. The authors positioned winter loads on three quadrants of surface elevation station OXH1 and left a fourth quadrant open. This high marsh sits above mean high water and floods during spring tides or storm surges. |
| E3 | DOI:10.1016/j.ecss.2006.05.006; Methods and Figure 5a p. 364, allocation of the three simulated ice loads and the open quadrant | supports | The OXH1 site held four quadrants around one surface elevation table. The west, east and north quadrants received weights equivalent to 12, 24 and 46 cm of ice, respectively. The south quadrant served as the open control. The quadrants were selected to separate the heaviest load and control. |
| E4 | DOI:10.1016/j.ecss.2006.05.006; Original abstract p. 360, Methods p. 364 and Figures 5a, 8 and 9, load equivalence, control-normalized displacement, per-quadrant pin positions and error calculation | supports | The three loaded quadrants carried weights equivalent to 12, 24 and 46 cm of ice for 105 days during winter 2003–2004. Relative to the open control, the authors report peat surface depression of 3.0 ± 0.8 mm at 24 cm and 6.9 ± 0.3 mm at 46 cm. The 12 cm quadrant and control both rose slightly in absolute elevation during loading. Each treatment occupied one quadrant. The nine pin positions within each quadrant underpin the uncertainty calculation in Figures 8–9. |
| E5 | DOI:10.1016/j.ecss.2006.05.006; Results §3.2 and Figure 8b pp. 365–366, follow-up at two weeks and one month, relative to the open quadrant | supports | After removal all four quadrants gained elevation over two weeks. The 24 cm quadrant had returned near the control by the two-week visit, while the 46 cm quadrant still showed residual depression. By the one-month visit the investigators reported recovery relative to the control at all loads. Surface elevation was measured against the same station on successive visits. |
| E6 | DOI:10.1016/j.ecss.2006.05.006; Methods pp. 363–364, Results §3.1 and Figure 6b p. 365, nine-site winter natural ice comparisons | supports | At nine separate measurement sites in the same marsh the investigators compared naturally accumulated shore-fast ice with the change in peat surface elevation. The association was weak in both winters (2003: R² = 0.02, P = 0.73; 2004: R² = 0.00, P = 0.92). This field comparison has nine sites per winter. The assigned loading experiment used only station OXH1. |

## Limits And Additional Notes

- OXH1 has one quadrant per load. Repeated pin measurements within each quadrant do not independently replicate treatment loads or field stations. The two-winter survey used nine sites in the same marsh.
- The imposed masses simulated the weight of ice. The study did not assign ice growth or measure depth-specific soil compression. Rain immediately before and during removal may have contributed to surface swelling.
- The fitted per-thickness coefficient is expressed inconsistently in the original abstract, equations and Discussion. The graph retains the reported load-specific displacement and recovery timing. Its nine-site natural comparison has a distinct inferential basis.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T012600Z-webhannet-salt-marsh-peat-loading-and-surface-elevation
kind: record
repository: CultureBotAI/HabitatMech
title: Winter loading depressed the peat surface of a Maine salt marsh
started_at: '2026-12-19T01:24:46.163389Z'
finished_at: '2026-12-19T01:26:00.789892Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Methods, Results and original Figures 5–9 captions. An
    independent reader checked the assigned weights, quadrant and pin denominators,
    and load-specific recovery.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Argow and FitzGerald placed ice-equivalent weights on the frozen high marsh
  at Wells, Maine. The two heaviest loads depressed the peat surface relative to an
  open quadrant. The surface rebounded after the weights were removed. A separate
  two-winter survey compared natural ice thickness with marsh surface elevation change.
source:
  git_revision: 21a14ae482589fadc61c07ab8d7bad00ca3dadd8
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
    sha256: 550b9154cb8013a6ccef1044d79ff22a54639b726445a9977778726d48b8e5c5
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
  - path: reviews/structured/20261217T154956Z-hamburger-hallig-salt-marsh-soil-litter-warming/review.yaml
    sha256: 5d289bb455f7928fe3617b708eb53a04986a6d0a4e4253496c639fe83c7399e9
    role: context
targets:
- target_id: habitatmech:GOLD.3d17e0fdbe
  label: wetland salt marsh soil
  path: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Authoritative study graph
scope:
  description: Winter ice-equivalent loads and post-removal elevation of natural high-marsh
    peat at Wells, with the separate nine-site ice-thickness survey.
  selection: The existing soil graphs document chemicals, nutrients and warming. The
    winter peat experiment adds a field measurement of physical displacement and rebound
    under a specified load.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3d17e0fdbe
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  locator: GOLD wetland salt marsh soil and its three prior graphs
  summary: The archived source establishes the wetland salt marsh soil category. The
    Wells study supplies an independent field example.
  snapshot_sha256: 550b9154cb8013a6ccef1044d79ff22a54639b726445a9977778726d48b8e5c5
  accessed_at: '2026-12-19T01:26:00.789892Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.ecss.2006.05.006
  locator: Study area pp. 361–363, Methods p. 364 and Figure 5a, supratidal peat surface
    and four quadrants
  summary: High-marsh surface peat in the Webhannet salt marsh at Wells, Maine, supplied
    the field setting. The authors positioned winter loads on three quadrants of surface
    elevation station OXH1 and left a fourth quadrant open. This high marsh sits above
    mean high water and floods during spring tides or storm surges.
  snapshot_sha256: dad30d178e01806c78dc538cb03cf1a6a751014c2ab56c9b480274b343edda1f
  accessed_at: '2026-12-19T01:26:00.789892Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.ecss.2006.05.006
  locator: Methods and Figure 5a p. 364, allocation of the three simulated ice loads
    and the open quadrant
  summary: The OXH1 site held four quadrants around one surface elevation table. The
    west, east and north quadrants received weights equivalent to 12, 24 and 46 cm
    of ice, respectively. The south quadrant served as the open control. The quadrants
    were selected to separate the heaviest load and control.
  snapshot_sha256: dad30d178e01806c78dc538cb03cf1a6a751014c2ab56c9b480274b343edda1f
  accessed_at: '2026-12-19T01:26:00.789892Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.ecss.2006.05.006
  locator: Original abstract p. 360, Methods p. 364 and Figures 5a, 8 and 9, load
    equivalence, control-normalized displacement, per-quadrant pin positions and error
    calculation
  summary: The three loaded quadrants carried weights equivalent to 12, 24 and 46
    cm of ice for 105 days during winter 2003–2004. Relative to the open control,
    the authors report peat surface depression of 3.0 ± 0.8 mm at 24 cm and 6.9 ±
    0.3 mm at 46 cm. The 12 cm quadrant and control both rose slightly in absolute
    elevation during loading. Each treatment occupied one quadrant. The nine pin positions
    within each quadrant underpin the uncertainty calculation in Figures 8–9.
  snapshot_sha256: dad30d178e01806c78dc538cb03cf1a6a751014c2ab56c9b480274b343edda1f
  accessed_at: '2026-12-19T01:26:00.789892Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1016/j.ecss.2006.05.006
  locator: Results §3.2 and Figure 8b pp. 365–366, follow-up at two weeks and one
    month, relative to the open quadrant
  summary: After removal all four quadrants gained elevation over two weeks. The 24
    cm quadrant had returned near the control by the two-week visit, while the 46
    cm quadrant still showed residual depression. By the one-month visit the investigators
    reported recovery relative to the control at all loads. Surface elevation was
    measured against the same station on successive visits.
  snapshot_sha256: dad30d178e01806c78dc538cb03cf1a6a751014c2ab56c9b480274b343edda1f
  accessed_at: '2026-12-19T01:26:00.789892Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1016/j.ecss.2006.05.006
  locator: Methods pp. 363–364, Results §3.1 and Figure 6b p. 365, nine-site winter
    natural ice comparisons
  summary: 'At nine separate measurement sites in the same marsh the investigators
    compared naturally accumulated shore-fast ice with the change in peat surface
    elevation. The association was weak in both winters (2003: R² = 0.02, P = 0.73;
    2004: R² = 0.00, P = 0.92). This field comparison has nine sites per winter. The
    assigned loading experiment used only station OXH1.'
  snapshot_sha256: dad30d178e01806c78dc538cb03cf1a6a751014c2ab56c9b480274b343edda1f
  accessed_at: '2026-12-19T01:26:00.789892Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh__657e2c21.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/webhannet-salt-marsh-peat-loading-and-surface-elevation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/webhannet-salt-marsh-peat-loading-and-surface-elevation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/webhannet-salt-marsh-peat-loading-and-surface-elevation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Winter loading depressed the peat surface of a Maine salt marsh
  outcome: supported
  summary: 'High-marsh surface peat in the Webhannet salt marsh at Wells, Maine, supplied
    the field setting. The authors positioned winter loads on three quadrants of surface
    elevation station OXH1 and left a fourth quadrant open. This high marsh sits above
    mean high water and floods during spring tides or storm surges. The OXH1 site
    held four quadrants around one surface elevation table. The west, east and north
    quadrants received weights equivalent to 12, 24 and 46 cm of ice, respectively.
    The south quadrant served as the open control. The quadrants were selected to
    separate the heaviest load and control. The three loaded quadrants carried weights
    equivalent to 12, 24 and 46 cm of ice for 105 days during winter 2003–2004. Relative
    to the open control, the authors report peat surface depression of 3.0 ± 0.8 mm
    at 24 cm and 6.9 ± 0.3 mm at 46 cm. The 12 cm quadrant and control both rose slightly
    in absolute elevation during loading. Each treatment occupied one quadrant. The
    nine pin positions within each quadrant underpin the uncertainty calculation in
    Figures 8–9. After removal all four quadrants gained elevation over two weeks.
    The 24 cm quadrant had returned near the control by the two-week visit, while
    the 46 cm quadrant still showed residual depression. By the one-month visit the
    investigators reported recovery relative to the control at all loads. Surface
    elevation was measured against the same station on successive visits. At nine
    separate measurement sites in the same marsh the investigators compared naturally
    accumulated shore-fast ice with the change in peat surface elevation. The association
    was weak in both winters (2003: R² = 0.02, P = 0.73; 2004: R² = 0.00, P = 0.92).
    This field comparison has nine sites per winter. The assigned loading experiment
    used only station OXH1.'
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: webhannet-salt-marsh-peat-loading-and-surface-elevation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Winter loading and recovery of the high-marsh peat surface lack a measured
    field example
  description: Argow and FitzGerald placed ice-equivalent weights on the frozen high
    marsh at Wells, Maine. The two heaviest loads depressed the peat surface relative
    to an open quadrant. The surface rebounded after the weights were removed. A separate
    two-winter survey compared natural ice thickness with marsh surface elevation
    change.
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
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the winter loading, surface displacement and post-load recovery
    observations and distinguish the survey comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the wetland salt marsh soil source path and three previous graphs.
  - Verify the individual quadrant assignments, two measured displacements and recovery
    follow-up.
  - Keep the separate natural ice survey and the inconsistent fitted coefficient distinct.
  target_ids:
  - habitatmech:GOLD.3d17e0fdbe
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh__657e2c21.yaml
    role: Authoritative study graph
limitations:
- OXH1 has one quadrant per load. Repeated pin measurements within each quadrant do
  not independently replicate treatment loads or field stations. The two-winter survey
  used nine sites in the same marsh.
- The imposed masses simulated the weight of ice. The study did not assign ice growth
  or measure depth-specific soil compression. Rain immediately before and during removal
  may have contributed to surface swelling.
- The fitted per-thickness coefficient is expressed inconsistently in the original
  abstract, equations and Discussion. The graph retains the reported load-specific
  displacement and recovery timing. Its nine-site natural comparison has a distinct
  inferential basis.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T154956Z-hamburger-hallig-salt-marsh-soil-litter-warming
  relationship: follows_up
```
