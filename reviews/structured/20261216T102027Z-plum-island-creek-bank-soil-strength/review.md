# Soil respiration during tidal creek enrichment and shear strength at the creek bank

- Review: 20261216T102027Z-plum-island-creek-bank-soil-strength
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:18:18.924980Z
- Finished UTC: 2026-12-16T10:20:27.085328Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Plum Island, soil on banks of creeks receiving long-term nutrient additions had higher summer carbon dioxide efflux than soil on paired reference banks. At 40–60 cm depth, bank soil had lower shear strength than soil under the adjoining marsh vegetation zones across the study groups.

## Scope And Provenance

At Plum Island Sound, Massachusetts, two first-order tidal creeks received growing-season nutrient additions beginning in 2004 and were paired with two long-term reference creeks. Nitrate was added to incoming tides; phosphate additions ended after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide efflux near low tide between tall cordgrass stems on the creek banks.

Selection: The native habitat is soil on a creek bank. The field experiment reports the low-marsh creek bank separately from the adjacent interface and the high marsh.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.59cb2c0cce | data/habitats/terrestrial/creek.yaml | generated | creek bank soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.59cb2c0cce | The native validation passed. |

## Scientific And Domain Assessments

### Field measurements of carbon dioxide release and depth-specific shear strength in tidal creek bank soil

evidence: supported. Targets: habitatmech:GOLD.59cb2c0cce.

At Plum Island Sound, Massachusetts, two first-order tidal creeks received growing-season nutrient additions beginning in 2004 and were paired with two long-term reference creeks. Nitrate was added to incoming tides; phosphate additions ended after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide efflux near low tide between tall cordgrass stems on the creek banks. The authors report mean soil respiration of 4.02 ± 1.05 μmol CO₂ m⁻² s⁻¹ in the long-term enrichment group and 1.77 ± 0.30 μmol CO₂ m⁻² s⁻¹ at long-term reference creeks. They averaged repeated collar measurements within creek bank sampling locations. Figure 3 shows the group means and multiple comparisons. The 2012 vane measurements distinguished the tall cordgrass creek bank from the adjacent mixed-vegetation interface and high marsh. At 40–60 cm, soil strength was lower in the creek bank zone than in the other two zones across the study groups (zone by depth interaction, P = 0.02; Table 1 and Results). Chamber efflux includes root and microbial respiration. The researchers did not partition those sources. The markedly weaker shallow rooting layer in the long-term enriched marsh occurred at the interface; it cannot be transferred to the bank itself.

## Findings

### F1: The Plum Island study measured the creek bank compartment separately for respiration and shear strength

minor / open / confirmed; issue key: plum-island-creek-bank-soil-strength.

At Plum Island Sound, Massachusetts, two first-order tidal creeks received growing-season nutrient additions beginning in 2004 and were paired with two long-term reference creeks. Nitrate was added to incoming tides; phosphate additions ended after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide efflux near low tide between tall cordgrass stems on the creek banks. The authors report mean soil respiration of 4.02 ± 1.05 μmol CO₂ m⁻² s⁻¹ in the long-term enrichment group and 1.77 ± 0.30 μmol CO₂ m⁻² s⁻¹ at long-term reference creeks. They averaged repeated collar measurements within creek bank sampling locations. Figure 3 shows the group means and multiple comparisons. The 2012 vane measurements distinguished the tall cordgrass creek bank from the adjacent mixed-vegetation interface and high marsh. At 40–60 cm, soil strength was lower in the creek bank zone than in the other two zones across the study groups (zone by depth interaction, P = 0.02; Table 1 and Results). Chamber efflux includes root and microbial respiration. The researchers did not partition those sources. The markedly weaker shallow rooting layer in the long-term enriched marsh occurred at the interface; it cannot be transferred to the bank itself.

## Recommended Actions And Acceptance Checks

### ACT1

Add the bank-specific field carbon dioxide response to long-term nutrient enrichment and the depth-specific soil strength comparison.

- Check the bank collar positions and the summer 2011 long-term group means in Figure 3.
- Separate the across-group vegetation-zone comparison at 40–60 cm from the shallow interface response in Table 1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/creek.yaml; Native identity and source attestation | supports | The native habitat is soil on a creek bank. The field experiment reports the low-marsh creek bank separately from the adjacent interface and the high marsh. |
| E2 | https://doi.org/10.1002/ecs2.2329; Methods on soil shear strength and respiration, Results, Table 1 and Figures 1 and 3. | supports | The original research measured carbon dioxide efflux between cordgrass stems on tidal creek banks and compared depth-specific vane measurements across vegetation zones. |

## Limits And Additional Notes

- Chamber efflux includes root and microbial respiration. The researchers did not partition those sources. The markedly weaker shallow rooting layer in the long-term enriched marsh occurred at the interface; it cannot be transferred to the bank itself.
- Two enriched and two reference creeks underlie the long-term treatment comparison. The summer flux measurement does not establish annual carbon loss or rates in other creek banks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T102027Z-plum-island-creek-bank-soil-strength
kind: record
repository: CultureBotAI/HabitatMech
title: Soil respiration during tidal creek enrichment and shear strength at the creek
  bank
started_at: '2026-12-16T10:18:18.924980Z'
finished_at: '2026-12-16T10:20:27.085328Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the original full paper, identified the location of
    the respiration collars and vane profiles, and checked which vegetation zones
    and enrichment durations entered each reported contrast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Plum Island, soil on banks of creeks receiving long-term nutrient additions
  had higher summer carbon dioxide efflux than soil on paired reference banks. At
  40–60 cm depth, bank soil had lower shear strength than soil under the adjoining
  marsh vegetation zones across the study groups.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/creek.yaml
    sha256: 303a57ee3235b8350400cbc077b014236023ef6d033aaecf7e97cd25ee5b62c8
    role: target
  - path: reviews/structured/20261211T181230Z-creek-bank-acetate-solution-responses/review.yaml
    sha256: e202bf5473b1b6eb1ab6c6ba7af04d1b3f027f46fd6d172ec18a44d6e14df0a9
    role: context
targets:
- target_id: habitatmech:GOLD.59cb2c0cce
  label: creek bank soil
  path: data/habitats/terrestrial/creek.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
scope:
  description: At Plum Island Sound, Massachusetts, two first-order tidal creeks received
    growing-season nutrient additions beginning in 2004 and were paired with two long-term
    reference creeks. Nitrate was added to incoming tides; phosphate additions ended
    after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide
    efflux near low tide between tall cordgrass stems on the creek banks.
  selection: The native habitat is soil on a creek bank. The field experiment reports
    the low-marsh creek bank separately from the adjacent interface and the high marsh.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.59cb2c0cce
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/creek.yaml
  locator: Native identity and source attestation
  summary: The native habitat is soil on a creek bank. The field experiment reports
    the low-marsh creek bank separately from the adjacent interface and the high marsh.
  snapshot_sha256: 303a57ee3235b8350400cbc077b014236023ef6d033aaecf7e97cd25ee5b62c8
  accessed_at: '2026-12-16T10:20:27.085328Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.2329
  locator: Methods on soil shear strength and respiration, Results, Table 1 and Figures
    1 and 3.
  summary: The original research measured carbon dioxide efflux between cordgrass
    stems on tidal creek banks and compared depth-specific vane measurements across
    vegetation zones.
  snapshot_sha256: a63fd42f213b6f6bb004b83b108f3ce55a95a8b7c9bb8dbe1cf6a63b5a083084
  accessed_at: '2026-12-16T10:20:27.085328Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/creek.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/plum-island-creek-bank-soil-strength/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/plum-island-creek-bank-soil-strength/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/plum-island-creek-bank-soil-strength/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field measurements of carbon dioxide release and depth-specific shear strength
    in tidal creek bank soil
  outcome: supported
  summary: At Plum Island Sound, Massachusetts, two first-order tidal creeks received
    growing-season nutrient additions beginning in 2004 and were paired with two long-term
    reference creeks. Nitrate was added to incoming tides; phosphate additions ended
    after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide
    efflux near low tide between tall cordgrass stems on the creek banks. The authors
    report mean soil respiration of 4.02 ± 1.05 μmol CO₂ m⁻² s⁻¹ in the long-term
    enrichment group and 1.77 ± 0.30 μmol CO₂ m⁻² s⁻¹ at long-term reference creeks.
    They averaged repeated collar measurements within creek bank sampling locations.
    Figure 3 shows the group means and multiple comparisons. The 2012 vane measurements
    distinguished the tall cordgrass creek bank from the adjacent mixed-vegetation
    interface and high marsh. At 40–60 cm, soil strength was lower in the creek bank
    zone than in the other two zones across the study groups (zone by depth interaction,
    P = 0.02; Table 1 and Results). Chamber efflux includes root and microbial respiration.
    The researchers did not partition those sources. The markedly weaker shallow rooting
    layer in the long-term enriched marsh occurred at the interface; it cannot be
    transferred to the bank itself.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: plum-island-creek-bank-soil-strength
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Plum Island study measured the creek bank compartment separately for
    respiration and shear strength
  description: At Plum Island Sound, Massachusetts, two first-order tidal creeks received
    growing-season nutrient additions beginning in 2004 and were paired with two long-term
    reference creeks. Nitrate was added to incoming tides; phosphate additions ended
    after 2010. In summer 2011, Wigand and colleagues measured soil carbon dioxide
    efflux near low tide between tall cordgrass stems on the creek banks. The authors
    report mean soil respiration of 4.02 ± 1.05 μmol CO₂ m⁻² s⁻¹ in the long-term
    enrichment group and 1.77 ± 0.30 μmol CO₂ m⁻² s⁻¹ at long-term reference creeks.
    They averaged repeated collar measurements within creek bank sampling locations.
    Figure 3 shows the group means and multiple comparisons. The 2012 vane measurements
    distinguished the tall cordgrass creek bank from the adjacent mixed-vegetation
    interface and high marsh. At 40–60 cm, soil strength was lower in the creek bank
    zone than in the other two zones across the study groups (zone by depth interaction,
    P = 0.02; Table 1 and Results). Chamber efflux includes root and microbial respiration.
    The researchers did not partition those sources. The markedly weaker shallow rooting
    layer in the long-term enriched marsh occurred at the interface; it cannot be
    transferred to the bank itself.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the bank-specific field carbon dioxide response to long-term nutrient
    enrichment and the depth-specific soil strength comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the bank collar positions and the summer 2011 long-term group means in Figure
    3.
  - Separate the across-group vegetation-zone comparison at 40–60 cm from the shallow
    interface response in Table 1.
  target_ids:
  - habitatmech:GOLD.59cb2c0cce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/creek.yaml
    role: Authoritative study graph
limitations:
- Chamber efflux includes root and microbial respiration. The researchers did not
  partition those sources. The markedly weaker shallow rooting layer in the long-term
  enriched marsh occurred at the interface; it cannot be transferred to the bank itself.
- Two enriched and two reference creeks underlie the long-term treatment comparison.
  The summer flux measurement does not establish annual carbon loss or rates in other
  creek banks.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T181230Z-creek-bank-acetate-solution-responses
  relationship: The earlier creek bank study tested acetate addition in a prepared,
    metal-contaminated soil. The present field observations document a tidal nutrient
    treatment in intact vegetated banks.
```
