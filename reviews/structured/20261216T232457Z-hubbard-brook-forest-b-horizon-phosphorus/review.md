# Phosphorus in Bh and Bs soil water following whole-tree harvest at Hubbard Brook

- Review: 20261216T232457Z-hubbard-brook-forest-b-horizon-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:23:57.241967Z
- Finished UTC: 2026-12-16T23:24:57.316927Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Harvested forest sites had greater phosphorus input from the organic layer. The Bh and Bs waters below it showed statistically nonsignificant concentration differences between harvested and undisturbed sites. The paper estimated annual flux from modeled drainage and measured concentrations.

## Scope And Provenance

Bh and Bs horizons of northern hardwood forest at Hubbard Brook, New Hampshire, and drainage entering that mineral soil from the Oa horizon.

Selection: The study identified Bh and Bs soil by horizon in the temperate forest and measured their water chemistry directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.711a362a45 | data/habitats/terrestrial/b_horizon_subsoil.yaml | generated | temperate forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.711a362a45 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.711a362a45 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.711a362a45 | The native validation passed. |

## Scientific And Domain Assessments

### Whole-tree harvest, phosphorus in mineral soil water and input from the forest floor

evidence: supported. Targets: habitatmech:GOLD.711a362a45.

At Hubbard Brook, Yanai collected water below the Bh and Bs horizons in a harvested northern hardwood forest and nearby undisturbed forest at similar elevations, from January 1984 to December 1985. Mean total phosphorus in Bh drainage was 16 µg/L at undisturbed sites and 32 µg/L at harvested sites. This mineral-horizon difference was statistically nonsignificant. In deeper Bs drainage, total phosphorus averaged 10 µg/L in the undisturbed forest and 15 µg/L at harvested sites. This contrast was also statistically nonsignificant. Drainage entering mineral soil from the organic Oa horizon contained significantly more total phosphorus at harvested sites than undisturbed sites, averaging 248 and 67 µg/L respectively. Yanai combined modeled drainage with measured concentrations to estimate phosphorus delivery from Oa to B soil. The estimated annual flux was 1.02 kg/ha in the harvested watershed and 0.34 kg/ha in the reference watershed.

## Findings

### F1: Post-harvest phosphorus input increased while mineral-horizon concentration contrasts were statistically nonsignificant

minor / open / confirmed; issue key: hubbard-brook-forest-b-horizon-phosphorus.

At Hubbard Brook, Yanai collected water below the Bh and Bs horizons in a harvested northern hardwood forest and nearby undisturbed forest at similar elevations, from January 1984 to December 1985. Mean total phosphorus in Bh drainage was 16 µg/L at undisturbed sites and 32 µg/L at harvested sites. This mineral-horizon difference was statistically nonsignificant. In deeper Bs drainage, total phosphorus averaged 10 µg/L in the undisturbed forest and 15 µg/L at harvested sites. This contrast was also statistically nonsignificant. Drainage entering mineral soil from the organic Oa horizon contained significantly more total phosphorus at harvested sites than undisturbed sites, averaging 248 and 67 µg/L respectively. Yanai combined modeled drainage with measured concentrations to estimate phosphorus delivery from Oa to B soil. The estimated annual flux was 1.02 kg/ha in the harvested watershed and 0.34 kg/ha in the reference watershed.

## Recommended Actions And Acceptance Checks

### ACT1

Add field lysimeter evidence and label the modeled phosphorus input.

- Keep Bh and Bs values separate.
- Record the significant Oa contrast as an input to the B horizon.
- Identify the Table 4 annual flux as model-assisted.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil.yaml; Native identity and source attestation | supports | The study identified Bh and Bs soil by horizon in the temperate forest and measured their water chemistry directly. |
| E2 | https://doi.org/10.2136/sssaj1991.03615995005500060040x; Materials and Methods, lysimeter layout and sampling period. | supports | At Hubbard Brook, Yanai collected water below the Bh and Bs horizons in a harvested northern hardwood forest and nearby undisturbed forest at similar elevations, from January 1984 to December 1985. |
| E3 | https://doi.org/10.2136/sssaj1991.03615995005500060040x; Results and Figure 1, Bh lysimeters. | supports | Mean total phosphorus in Bh drainage was 16 µg/L at undisturbed sites and 32 µg/L at harvested sites. This mineral-horizon difference was statistically nonsignificant. |
| E4 | https://doi.org/10.2136/sssaj1991.03615995005500060040x; Results and Figure 1, Bs lysimeters. | supports | In deeper Bs drainage, total phosphorus averaged 10 µg/L in the undisturbed forest and 15 µg/L at harvested sites. This contrast was also statistically nonsignificant. |
| E5 | https://doi.org/10.2136/sssaj1991.03615995005500060040x; Abstract and Results, Oa and mineral-horizon contrast. | supports | Drainage entering mineral soil from the organic Oa horizon contained significantly more total phosphorus at harvested sites than undisturbed sites, averaging 248 and 67 µg/L respectively. |
| E6 | https://doi.org/10.2136/sssaj1991.03615995005500060040x; Methods for calculating water flux and Table 4, Oa row. | supports | Yanai combined modeled drainage with measured concentrations to estimate phosphorus delivery from Oa to B soil. The estimated annual flux was 1.02 kg/ha in the harvested watershed and 0.34 kg/ha in the reference watershed. |

## Limits And Additional Notes

- The experimental harvest took place in one watershed.
- Some Bh collectors likely intercepted E or Bs material because boundaries were irregular.
- Direct measurement of phosphorus sorption in situ was outside the lysimeter study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T232457Z-hubbard-brook-forest-b-horizon-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphorus in Bh and Bs soil water following whole-tree harvest at Hubbard
  Brook
started_at: '2026-12-16T23:23:57.241967Z'
finished_at: '2026-12-16T23:24:57.316927Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original lysimeter methods, Figure 1 and Table 4, comparing
    observed water concentrations with post-harvest modeled delivery.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Harvested forest sites had greater phosphorus input from the organic layer.
  The Bh and Bs waters below it showed statistically nonsignificant concentration
  differences between harvested and undisturbed sites. The paper estimated annual
  flux from modeled drainage and measured concentrations.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/b_horizon_subsoil.yaml
    sha256: b5da8c67cb007f0a34ee7d78924d3f5370ce56483a8ca84b283eb67012542a29
    role: target
  - path: reviews/structured/20261212T124146Z-forest-subsoils-current-applied-followup/review.yaml
    sha256: 411e4bf96d4bd6b8255e5ec139be47cef8f45acd4272d184aac46e763a410368
    role: context
targets:
- target_id: habitatmech:GOLD.711a362a45
  label: temperate forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
scope:
  description: Bh and Bs horizons of northern hardwood forest at Hubbard Brook, New
    Hampshire, and drainage entering that mineral soil from the Oa horizon.
  selection: The study identified Bh and Bs soil by horizon in the temperate forest
    and measured their water chemistry directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.711a362a45
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil.yaml
  locator: Native identity and source attestation
  summary: The study identified Bh and Bs soil by horizon in the temperate forest
    and measured their water chemistry directly.
  snapshot_sha256: b5da8c67cb007f0a34ee7d78924d3f5370ce56483a8ca84b283eb67012542a29
  accessed_at: '2026-12-16T23:24:57.316927Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj1991.03615995005500060040x
  locator: Materials and Methods, lysimeter layout and sampling period.
  summary: At Hubbard Brook, Yanai collected water below the Bh and Bs horizons in
    a harvested northern hardwood forest and nearby undisturbed forest at similar
    elevations, from January 1984 to December 1985.
  snapshot_sha256: aa7e06fe9df99cf5e1c2b525f1c09df5ca3d9319f7478d0fb0dad557a9a8a48a
  accessed_at: '2026-12-16T23:24:57.316927Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj1991.03615995005500060040x
  locator: Results and Figure 1, Bh lysimeters.
  summary: Mean total phosphorus in Bh drainage was 16 µg/L at undisturbed sites and
    32 µg/L at harvested sites. This mineral-horizon difference was statistically
    nonsignificant.
  snapshot_sha256: aa7e06fe9df99cf5e1c2b525f1c09df5ca3d9319f7478d0fb0dad557a9a8a48a
  accessed_at: '2026-12-16T23:24:57.316927Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj1991.03615995005500060040x
  locator: Results and Figure 1, Bs lysimeters.
  summary: In deeper Bs drainage, total phosphorus averaged 10 µg/L in the undisturbed
    forest and 15 µg/L at harvested sites. This contrast was also statistically nonsignificant.
  snapshot_sha256: aa7e06fe9df99cf5e1c2b525f1c09df5ca3d9319f7478d0fb0dad557a9a8a48a
  accessed_at: '2026-12-16T23:24:57.316927Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj1991.03615995005500060040x
  locator: Abstract and Results, Oa and mineral-horizon contrast.
  summary: Drainage entering mineral soil from the organic Oa horizon contained significantly
    more total phosphorus at harvested sites than undisturbed sites, averaging 248
    and 67 µg/L respectively.
  snapshot_sha256: aa7e06fe9df99cf5e1c2b525f1c09df5ca3d9319f7478d0fb0dad557a9a8a48a
  accessed_at: '2026-12-16T23:24:57.316927Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj1991.03615995005500060040x
  locator: Methods for calculating water flux and Table 4, Oa row.
  summary: Yanai combined modeled drainage with measured concentrations to estimate
    phosphorus delivery from Oa to B soil. The estimated annual flux was 1.02 kg/ha
    in the harvested watershed and 0.34 kg/ha in the reference watershed.
  snapshot_sha256: aa7e06fe9df99cf5e1c2b525f1c09df5ca3d9319f7478d0fb0dad557a9a8a48a
  accessed_at: '2026-12-16T23:24:57.316927Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/b_horizon_subsoil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hubbard-brook-forest-b-horizon-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hubbard-brook-forest-b-horizon-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hubbard-brook-forest-b-horizon-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Whole-tree harvest, phosphorus in mineral soil water and input from the forest
    floor
  outcome: supported
  summary: At Hubbard Brook, Yanai collected water below the Bh and Bs horizons in
    a harvested northern hardwood forest and nearby undisturbed forest at similar
    elevations, from January 1984 to December 1985. Mean total phosphorus in Bh drainage
    was 16 µg/L at undisturbed sites and 32 µg/L at harvested sites. This mineral-horizon
    difference was statistically nonsignificant. In deeper Bs drainage, total phosphorus
    averaged 10 µg/L in the undisturbed forest and 15 µg/L at harvested sites. This
    contrast was also statistically nonsignificant. Drainage entering mineral soil
    from the organic Oa horizon contained significantly more total phosphorus at harvested
    sites than undisturbed sites, averaging 248 and 67 µg/L respectively. Yanai combined
    modeled drainage with measured concentrations to estimate phosphorus delivery
    from Oa to B soil. The estimated annual flux was 1.02 kg/ha in the harvested watershed
    and 0.34 kg/ha in the reference watershed.
  target_ids:
  - habitatmech:GOLD.711a362a45
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: hubbard-brook-forest-b-horizon-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Post-harvest phosphorus input increased while mineral-horizon concentration
    contrasts were statistically nonsignificant
  description: At Hubbard Brook, Yanai collected water below the Bh and Bs horizons
    in a harvested northern hardwood forest and nearby undisturbed forest at similar
    elevations, from January 1984 to December 1985. Mean total phosphorus in Bh drainage
    was 16 µg/L at undisturbed sites and 32 µg/L at harvested sites. This mineral-horizon
    difference was statistically nonsignificant. In deeper Bs drainage, total phosphorus
    averaged 10 µg/L in the undisturbed forest and 15 µg/L at harvested sites. This
    contrast was also statistically nonsignificant. Drainage entering mineral soil
    from the organic Oa horizon contained significantly more total phosphorus at harvested
    sites than undisturbed sites, averaging 248 and 67 µg/L respectively. Yanai combined
    modeled drainage with measured concentrations to estimate phosphorus delivery
    from Oa to B soil. The estimated annual flux was 1.02 kg/ha in the harvested watershed
    and 0.34 kg/ha in the reference watershed.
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
  - habitatmech:GOLD.711a362a45
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field lysimeter evidence and label the modeled phosphorus input.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep Bh and Bs values separate.
  - Record the significant Oa contrast as an input to the B horizon.
  - Identify the Table 4 annual flux as model-assisted.
  target_ids:
  - habitatmech:GOLD.711a362a45
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
limitations:
- The experimental harvest took place in one watershed.
- Some Bh collectors likely intercepted E or Bs material because boundaries were irregular.
- Direct measurement of phosphorus sorption in situ was outside the lysimeter study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T124146Z-forest-subsoils-current-applied-followup
  relationship: The previous review concerns forest subsoil identity. The two existing
    graphs concern laboratory assays. This study adds a field comparison for the same
    named mineral horizon.
```
