# Compost and microbial lipid markers in São Domingos mine soil

- Review: 20261219T181424Z-sao-domingos-mine-soil-compost-and-microbial-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T18:12:19.726816Z
- Finished UTC: 2026-12-19T18:14:24.534974Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Compost addition increased total and fungal phospholipid fatty acids in fertilized mine soil after five months. The bacterial lipid response differed between planted and bare pots.

## Scope And Provenance

The trial used acidic sandy loam from the former São Domingos pyrite mine in Portugal, a studied example of soil on the GOLD terrestrial mine path.

Selection: The trial used acidic sandy loam from the former São Domingos pyrite mine in Portugal, a studied example of soil on the GOLD terrestrial mine path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0af2ed98a1d8bf1ad0dfad8c87a5e5c0a16257a5.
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

### Microbial biomass markers under compost addition to mine soil

evidence: supported. Targets: habitatmech:GOLD.17a7055549.

Compost addition increased total and fungal phospholipid fatty acids in fertilized mine soil after five months. The bacterial lipid response differed between planted and bare pots.

## Findings

### F1: The São Domingos pot trial measures microbial lipid responses in mine soil

minor / open / confirmed; issue key: sao-domingos-mine-soil-compost-and-microbial-lipids.

Compost addition increased total and fungal phospholipid fatty acids in fertilized mine soil after five months. The bacterial lipid response differed between planted and bare pots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the compost comparisons for total, fungal and bacterial lipid pools.

- Verify the mine soil origin and matched fertilizer inputs.
- Compare the Tukey groups for O and I separately in planted and bare pots.
- Verify pot replication and the sampling time.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine__d26624ca.yaml; Native identity and source attestation | supports | The trial used acidic sandy loam from the former São Domingos pyrite mine in Portugal, a studied example of soil on the GOLD terrestrial mine path. |
| E2 | https://doi.org/10.4067/S0718-95162017000400001; Methods 2.1, mine source and sieved soil | supports | Basanta and colleagues used the fraction below 2 mm of acidic sandy loam collected from the former São Domingos mine in Portugal. |
| E3 | https://doi.org/10.4067/S0718-95162017000400001; Methods 2.1, Table 1 and Figure 1 caption, pot design and sampling time | supports | Four replicate pots per combination contained 4 kg of soil each. Five amendments were crossed with bare soil or a cover of three native herbaceous plant species. Both the inorganic-only treatment (I) and the compost treatment (O) received the same mineral fertilizer inputs. Soil lipids were measured five months later. |
| E4 | https://doi.org/10.4067/S0718-95162017000400001; Methods 2.2 and Figure 1, TOTPLFA bars for I and O | supports | In Figure 1, total extracted soil phospholipid fatty acids were higher under O than I in both bare and planted soil. The Tukey groups for I and O were a and bc in bare pots and bc and d in planted pots (P &lt; 0.05). |
| E5 | https://doi.org/10.4067/S0718-95162017000400001; Methods 2.2 and Figure 1, FUNGPLFA bars for I and O | supports | The fungal marker 18:2 ω6,9 was higher with the added compost in both cover conditions. The Tukey groups for I and O were a and c in bare pots and b and e in planted pots (P &lt; 0.05). |
| E6 | https://doi.org/10.4067/S0718-95162017000400001; Methods 2.2 and Figure 1, BACTPLFA bars for I and O | supports | Summed bacterial lipid markers were higher under O than I in planted soil (Tukey groups c and a, respectively). In bare soil the two means shared group a. There were four pots for each treatment and cover combination. |

## Limits And Additional Notes

- The pot is the treatment replicate. The trial used one source soil.
- Lipid concentrations are biomass indicators. The comparisons measure neither cell counts nor metal removal.
- The bacterial marker contrast in bare soil did not reach the Tukey threshold.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T181424Z-sao-domingos-mine-soil-compost-and-microbial-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Compost and microbial lipid markers in São Domingos mine soil
started_at: '2026-12-19T18:12:19.726816Z'
finished_at: '2026-12-19T18:14:24.534974Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary methods and compared the two matched treatments
    in each of three original Figure 1 panels.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Compost addition increased total and fungal phospholipid fatty acids in fertilized
  mine soil after five months. The bacterial lipid response differed between planted
  and bare pots.
source:
  git_revision: 0af2ed98a1d8bf1ad0dfad8c87a5e5c0a16257a5
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine__d26624ca.yaml
    sha256: 12ba5b6c70e58947bd277372176218ccf2761cb16cfef67f2a595bbee69e0cd4
    role: target
  - path: reviews/structured/20261218T081054Z-sokolov-mine-soil-resampled-carbon-and-ph/review.yaml
    sha256: 4a90834409513b08b7af3c17b27e51632d0ac2a69fee4fece3f97989f2a94917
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
  description: The trial used acidic sandy loam from the former São Domingos pyrite
    mine in Portugal, a studied example of soil on the GOLD terrestrial mine path.
  selection: The trial used acidic sandy loam from the former São Domingos pyrite
    mine in Portugal, a studied example of soil on the GOLD terrestrial mine path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.17a7055549
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine__d26624ca.yaml
  locator: Native identity and source attestation
  summary: The trial used acidic sandy loam from the former São Domingos pyrite mine
    in Portugal, a studied example of soil on the GOLD terrestrial mine path.
  snapshot_sha256: 12ba5b6c70e58947bd277372176218ccf2761cb16cfef67f2a595bbee69e0cd4
  accessed_at: '2026-12-19T18:14:24.534974Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4067/S0718-95162017000400001
  locator: Methods 2.1, mine source and sieved soil
  summary: Basanta and colleagues used the fraction below 2 mm of acidic sandy loam
    collected from the former São Domingos mine in Portugal.
  snapshot_sha256: 11933cba3ff0a340b1888dc0f51a57dd48be1a0a47d4d24d0172bba884e8febf
  accessed_at: '2026-12-19T18:14:24.534974Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4067/S0718-95162017000400001
  locator: Methods 2.1, Table 1 and Figure 1 caption, pot design and sampling time
  summary: Four replicate pots per combination contained 4 kg of soil each. Five amendments
    were crossed with bare soil or a cover of three native herbaceous plant species.
    Both the inorganic-only treatment (I) and the compost treatment (O) received the
    same mineral fertilizer inputs. Soil lipids were measured five months later.
  snapshot_sha256: 11933cba3ff0a340b1888dc0f51a57dd48be1a0a47d4d24d0172bba884e8febf
  accessed_at: '2026-12-19T18:14:24.534974Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4067/S0718-95162017000400001
  locator: Methods 2.2 and Figure 1, TOTPLFA bars for I and O
  summary: In Figure 1, total extracted soil phospholipid fatty acids were higher
    under O than I in both bare and planted soil. The Tukey groups for I and O were
    a and bc in bare pots and bc and d in planted pots (P < 0.05).
  snapshot_sha256: 11933cba3ff0a340b1888dc0f51a57dd48be1a0a47d4d24d0172bba884e8febf
  accessed_at: '2026-12-19T18:14:24.534974Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.4067/S0718-95162017000400001
  locator: Methods 2.2 and Figure 1, FUNGPLFA bars for I and O
  summary: The fungal marker 18:2 ω6,9 was higher with the added compost in both cover
    conditions. The Tukey groups for I and O were a and c in bare pots and b and e
    in planted pots (P < 0.05).
  snapshot_sha256: 11933cba3ff0a340b1888dc0f51a57dd48be1a0a47d4d24d0172bba884e8febf
  accessed_at: '2026-12-19T18:14:24.534974Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.4067/S0718-95162017000400001
  locator: Methods 2.2 and Figure 1, BACTPLFA bars for I and O
  summary: Summed bacterial lipid markers were higher under O than I in planted soil
    (Tukey groups c and a, respectively). In bare soil the two means shared group
    a. There were four pots for each treatment and cover combination.
  snapshot_sha256: 11933cba3ff0a340b1888dc0f51a57dd48be1a0a47d4d24d0172bba884e8febf
  accessed_at: '2026-12-19T18:14:24.534974Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/sao-domingos-mine-soil-compost-and-microbial-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/sao-domingos-mine-soil-compost-and-microbial-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/sao-domingos-mine-soil-compost-and-microbial-lipids/projected.tsv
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
  topic: Microbial biomass markers under compost addition to mine soil
  outcome: supported
  summary: Compost addition increased total and fungal phospholipid fatty acids in
    fertilized mine soil after five months. The bacterial lipid response differed
    between planted and bare pots.
  target_ids:
  - habitatmech:GOLD.17a7055549
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: sao-domingos-mine-soil-compost-and-microbial-lipids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The São Domingos pot trial measures microbial lipid responses in mine soil
  description: Compost addition increased total and fungal phospholipid fatty acids
    in fertilized mine soil after five months. The bacterial lipid response differed
    between planted and bare pots.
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
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the compost comparisons for total, fungal and bacterial lipid pools.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the mine soil origin and matched fertilizer inputs.
  - Compare the Tukey groups for O and I separately in planted and bare pots.
  - Verify pot replication and the sampling time.
  target_ids:
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
limitations:
- The pot is the treatment replicate. The trial used one source soil.
- Lipid concentrations are biomass indicators. The comparisons measure neither cell
  counts nor metal removal.
- The bacterial marker contrast in bare soil did not reach the Tukey threshold.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T081054Z-sokolov-mine-soil-resampled-carbon-and-ph
  relationship: The Sokolov review concerns field carbon and pH. This pot study measured
    microbial lipids in soil with and without added compost.
```
