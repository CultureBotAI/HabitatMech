# Review dark carbon dioxide fixation in Bavarian forest Bw1 soil

- Review: 20261217T180602Z-bavarian-bw1-soil-dark-carbon-fixation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:01:59.304670Z
- Finished UTC: 2026-12-17T18:06:02.773002Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Higher headspace carbon dioxide increased tracer incorporation into soil organic carbon and microbial biomass in 30–40 cm Bw1 soil at all three forest sites. The authors measured these responses in dark incubations of material from a single profile per site.

## Scope And Provenance

Check the applied headspace contrast and both tracer incorporation outcomes in Bw1 soil.

Selection: In September 2018 Spohn and colleagues sampled the 30–40 cm Bw1 horizon of one soil profile in each of three Bavarian temperate forests. Bad Brueckenau and Mitterfels were mature beech stands on basalt and paragneiss, respectively. Rothenkirch was a mature spruce stand on greywacke. Soil was sieved and roots removed before incubation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 947e81d132404e001e3e694f293802241c6f4a8b.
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

### Dark carbon dioxide fixation in Bw1 soils from three Bavarian forests

evidence: supported. Targets: habitatmech:GOLD.711a362a45.

In September 2018 Spohn and colleagues sampled the 30–40 cm Bw1 horizon of one soil profile in each of three Bavarian temperate forests. Bad Brueckenau and Mitterfels were mature beech stands on basalt and paragneiss, respectively. Rothenkirch was a mature spruce stand on greywacke. Soil was sieved and roots removed before incubation. For each of the three Bw1 soils the authors allocated four jars to each of four initial headspace CO₂ concentrations, 1.00%, 2.50%, 4.70% and 6.10% by volume. Incubations lasted 165 hours in darkness. Four additional jars per horizon provided natural-abundance isotope references. The Ah and lower Bw2 samples received only the 2.50% tracer concentration. Raising headspace CO₂ from 1.00% to 6.10% increased the authors’ reported bulk-soil dark fixation rate by factors of 1.74, 1.73 and 1.73 in Bad Brueckenau, Mitterfels and Rothenkirch. Site-specific linear fits had R² = 0.79, 0.87 and 0.87, each P &lt; 0.001. The authors did not specify whether the factors use group means or fitted endpoints. Individual Rothenkirch points span approximately 32–39 and 60–66 µg CO₂-derived C kg⁻¹ soil d⁻¹ at the lowest and highest concentrations (Figure 2a). Incorporation of tracer carbon into the microbial biomass carbon pool, normalized to the size of that pool, also increased with CO₂ in each Bw1 soil. Figure 2b gives R² = 0.51, 0.43 and 0.56 for Bad Brueckenau, Mitterfels and Rothenkirch. Individual Rothenkirch points span approximately 125–165 and 200–265 µg CO₂-derived C g⁻¹ microbial biomass C d⁻¹ at 1.00% and 6.10% CO₂. Symbols overlap in the plot. Rates were calculated from final isotope enrichment relative to natural abundance, carbon pool size and incubation duration. Each set of jars came from one field profile per forest. Field fixation flux and the contributions of specific carboxylation pathways were unmeasured.

## Findings

### F1: The forest Bw1 incubation directly tests carbon dioxide concentration and tracer recovery

minor / open / confirmed; issue key: bavarian-bw1-soil-dark-carbon-fixation.

Higher headspace carbon dioxide increased tracer incorporation into soil organic carbon and microbial biomass in 30–40 cm Bw1 soil at all three forest sites. The authors measured these responses in dark incubations of material from a single profile per site.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Bw1-specific treatment contrast for tracer incorporation into soil organic carbon and microbial biomass.

- Preserve all three prior B-horizon graphs and the native identity.
- Distinguish the field material and laboratory treatments, including the different design for Ah and Bw2.
- Retain the separate soil and biomass denominators and the limitation of one profile per forest.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.711a362a45; Native temperate forest soil B horizon and its three earlier studies. | supports | In September 2018 Spohn and colleagues sampled the 30–40 cm Bw1 horizon of one soil profile in each of three Bavarian temperate forests. Bad Brueckenau and Mitterfels were mature beech stands on basalt and paragneiss, respectively. Rothenkirch was a mature spruce stand on greywacke. Soil was sieved and roots removed before incubation. |
| E2 | DOI:10.1111/gcb.14937; Sections 2.1–2.2 and Table 1. Forest, horizon and incubation design. | supports | For each of the three Bw1 soils the authors allocated four jars to each of four initial headspace CO₂ concentrations, 1.00%, 2.50%, 4.70% and 6.10% by volume. Incubations lasted 165 hours in darkness. Four additional jars per horizon provided natural-abundance isotope references. The Ah and lower Bw2 samples received only the 2.50% tracer concentration. |
| E3 | DOI:10.1111/gcb.14937; Figure 2a–b and Results on p. 1930. Section 2.7 gives isotope-based rates. | supports | Raising headspace CO₂ from 1.00% to 6.10% increased the authors’ reported bulk-soil dark fixation rate by factors of 1.74, 1.73 and 1.73 in Bad Brueckenau, Mitterfels and Rothenkirch. Site-specific linear fits had R² = 0.79, 0.87 and 0.87, each P &lt; 0.001. The authors did not specify whether the factors use group means or fitted endpoints. Individual Rothenkirch points span approximately 32–39 and 60–66 µg CO₂-derived C kg⁻¹ soil d⁻¹ at the lowest and highest concentrations (Figure 2a). Incorporation of tracer carbon into the microbial biomass carbon pool, normalized to the size of that pool, also increased with CO₂ in each Bw1 soil. Figure 2b gives R² = 0.51, 0.43 and 0.56 for Bad Brueckenau, Mitterfels and Rothenkirch. Individual Rothenkirch points span approximately 125–165 and 200–265 µg CO₂-derived C g⁻¹ microbial biomass C d⁻¹ at 1.00% and 6.10% CO₂. Symbols overlap in the plot. Rates were calculated from final isotope enrichment relative to natural abundance, carbon pool size and incubation duration. Each set of jars came from one field profile per forest. Field fixation flux and the contributions of specific carboxylation pathways were unmeasured. |
| E4 | 20261216T232457Z-hubbard-brook-forest-b-horizon-phosphorus; Hubbard Brook subsoil harvest and phosphorus. | supports | The earlier graphs concern glucose and lipid synthesis in Lakehurst subsoil, chloromethane consumption at Steigerwald, and phosphorus in drainage at Hubbard Brook. The Bavarian experiment measures dark carbon dioxide incorporation in soil organic matter and microbial biomass. |

## Limits And Additional Notes

- Rates were calculated from final isotope enrichment relative to natural abundance, carbon pool size and incubation duration. Each set of jars came from one field profile per forest. Field fixation flux and the contributions of specific carboxylation pathways were unmeasured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T180602Z-bavarian-bw1-soil-dark-carbon-fixation
kind: record
repository: CultureBotAI/HabitatMech
title: Review dark carbon dioxide fixation in Bavarian forest Bw1 soil
started_at: '2026-12-17T18:01:59.304670Z'
finished_at: '2026-12-17T18:06:02.773002Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the field profiles, horizon-specific treatment allocation,
    calculation units and Figure 2 against the university copy of the journal article.
    A second reading verified the denominators and the published fold changes.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Higher headspace carbon dioxide increased tracer incorporation into soil
  organic carbon and microbial biomass in 30–40 cm Bw1 soil at all three forest sites.
  The authors measured these responses in dark incubations of material from a single
  profile per site.
source:
  git_revision: 947e81d132404e001e3e694f293802241c6f4a8b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: 2f380d8f671068a1639c8990537846c7421f1b17e45be2415dccbcffdcc8465c
    role: context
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
  - path: data/habitats/terrestrial/b_horizon_subsoil.yaml
    sha256: 5294e8cb3c15d5c67955cb692a4a240510cc352b6cde9c036b75e5fdf7fd6fb2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T232457Z-hubbard-brook-forest-b-horizon-phosphorus/review.yaml
    sha256: c2624af3436e435d91b0e3a203e837e6db9bea453f511fac26ac326e679cb543
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Check the applied headspace contrast and both tracer incorporation
    outcomes in Bw1 soil.
  selection: In September 2018 Spohn and colleagues sampled the 30–40 cm Bw1 horizon
    of one soil profile in each of three Bavarian temperate forests. Bad Brueckenau
    and Mitterfels were mature beech stands on basalt and paragneiss, respectively.
    Rothenkirch was a mature spruce stand on greywacke. Soil was sieved and roots
    removed before incubation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.711a362a45
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.711a362a45
  locator: Native temperate forest soil B horizon and its three earlier studies.
  summary: In September 2018 Spohn and colleagues sampled the 30–40 cm Bw1 horizon
    of one soil profile in each of three Bavarian temperate forests. Bad Brueckenau
    and Mitterfels were mature beech stands on basalt and paragneiss, respectively.
    Rothenkirch was a mature spruce stand on greywacke. Soil was sieved and roots
    removed before incubation.
  snapshot_sha256: 5294e8cb3c15d5c67955cb692a4a240510cc352b6cde9c036b75e5fdf7fd6fb2
  accessed_at: '2026-12-17T18:06:02.773002Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/gcb.14937
  locator: Sections 2.1–2.2 and Table 1. Forest, horizon and incubation design.
  summary: For each of the three Bw1 soils the authors allocated four jars to each
    of four initial headspace CO₂ concentrations, 1.00%, 2.50%, 4.70% and 6.10% by
    volume. Incubations lasted 165 hours in darkness. Four additional jars per horizon
    provided natural-abundance isotope references. The Ah and lower Bw2 samples received
    only the 2.50% tracer concentration.
  snapshot_sha256: 6c998205388e050918d57e239525836ab5845bc2f7e0f4c127de14511c69801f
  accessed_at: '2026-12-17T18:06:02.773002Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/gcb.14937
  locator: Figure 2a–b and Results on p. 1930. Section 2.7 gives isotope-based rates.
  summary: Raising headspace CO₂ from 1.00% to 6.10% increased the authors’ reported
    bulk-soil dark fixation rate by factors of 1.74, 1.73 and 1.73 in Bad Brueckenau,
    Mitterfels and Rothenkirch. Site-specific linear fits had R² = 0.79, 0.87 and
    0.87, each P < 0.001. The authors did not specify whether the factors use group
    means or fitted endpoints. Individual Rothenkirch points span approximately 32–39
    and 60–66 µg CO₂-derived C kg⁻¹ soil d⁻¹ at the lowest and highest concentrations
    (Figure 2a). Incorporation of tracer carbon into the microbial biomass carbon
    pool, normalized to the size of that pool, also increased with CO₂ in each Bw1
    soil. Figure 2b gives R² = 0.51, 0.43 and 0.56 for Bad Brueckenau, Mitterfels
    and Rothenkirch. Individual Rothenkirch points span approximately 125–165 and
    200–265 µg CO₂-derived C g⁻¹ microbial biomass C d⁻¹ at 1.00% and 6.10% CO₂. Symbols
    overlap in the plot. Rates were calculated from final isotope enrichment relative
    to natural abundance, carbon pool size and incubation duration. Each set of jars
    came from one field profile per forest. Field fixation flux and the contributions
    of specific carboxylation pathways were unmeasured.
  snapshot_sha256: 2921714e62f5bbe69f8824bd78c53000a2bab3ba90471e5a06d283b4d13e4562
  accessed_at: '2026-12-17T18:06:02.773002Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T232457Z-hubbard-brook-forest-b-horizon-phosphorus
  locator: Hubbard Brook subsoil harvest and phosphorus.
  summary: The earlier graphs concern glucose and lipid synthesis in Lakehurst subsoil,
    chloromethane consumption at Steigerwald, and phosphorus in drainage at Hubbard
    Brook. The Bavarian experiment measures dark carbon dioxide incorporation in soil
    organic matter and microbial biomass.
  snapshot_sha256: c2624af3436e435d91b0e3a203e837e6db9bea453f511fac26ac326e679cb543
  accessed_at: '2026-12-17T18:06:02.773002Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bavarian-bw1-soil-dark-carbon-fixation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.711a362a45
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bavarian-bw1-soil-dark-carbon-fixation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bavarian-bw1-soil-dark-carbon-fixation/projected.tsv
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
  topic: Dark carbon dioxide fixation in Bw1 soils from three Bavarian forests
  outcome: supported
  summary: In September 2018 Spohn and colleagues sampled the 30–40 cm Bw1 horizon
    of one soil profile in each of three Bavarian temperate forests. Bad Brueckenau
    and Mitterfels were mature beech stands on basalt and paragneiss, respectively.
    Rothenkirch was a mature spruce stand on greywacke. Soil was sieved and roots
    removed before incubation. For each of the three Bw1 soils the authors allocated
    four jars to each of four initial headspace CO₂ concentrations, 1.00%, 2.50%,
    4.70% and 6.10% by volume. Incubations lasted 165 hours in darkness. Four additional
    jars per horizon provided natural-abundance isotope references. The Ah and lower
    Bw2 samples received only the 2.50% tracer concentration. Raising headspace CO₂
    from 1.00% to 6.10% increased the authors’ reported bulk-soil dark fixation rate
    by factors of 1.74, 1.73 and 1.73 in Bad Brueckenau, Mitterfels and Rothenkirch.
    Site-specific linear fits had R² = 0.79, 0.87 and 0.87, each P < 0.001. The authors
    did not specify whether the factors use group means or fitted endpoints. Individual
    Rothenkirch points span approximately 32–39 and 60–66 µg CO₂-derived C kg⁻¹ soil
    d⁻¹ at the lowest and highest concentrations (Figure 2a). Incorporation of tracer
    carbon into the microbial biomass carbon pool, normalized to the size of that
    pool, also increased with CO₂ in each Bw1 soil. Figure 2b gives R² = 0.51, 0.43
    and 0.56 for Bad Brueckenau, Mitterfels and Rothenkirch. Individual Rothenkirch
    points span approximately 125–165 and 200–265 µg CO₂-derived C g⁻¹ microbial biomass
    C d⁻¹ at 1.00% and 6.10% CO₂. Symbols overlap in the plot. Rates were calculated
    from final isotope enrichment relative to natural abundance, carbon pool size
    and incubation duration. Each set of jars came from one field profile per forest.
    Field fixation flux and the contributions of specific carboxylation pathways were
    unmeasured.
  target_ids:
  - habitatmech:GOLD.711a362a45
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bavarian-bw1-soil-dark-carbon-fixation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest Bw1 incubation directly tests carbon dioxide concentration and
    tracer recovery
  description: Higher headspace carbon dioxide increased tracer incorporation into
    soil organic carbon and microbial biomass in 30–40 cm Bw1 soil at all three forest
    sites. The authors measured these responses in dark incubations of material from
    a single profile per site.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.711a362a45
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Bw1-specific treatment contrast for tracer incorporation into
    soil organic carbon and microbial biomass.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three prior B-horizon graphs and the native identity.
  - Distinguish the field material and laboratory treatments, including the different
    design for Ah and Bw2.
  - Retain the separate soil and biomass denominators and the limitation of one profile
    per forest.
  target_ids:
  - habitatmech:GOLD.711a362a45
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative study graph
limitations:
- Rates were calculated from final isotope enrichment relative to natural abundance,
  carbon pool size and incubation duration. Each set of jars came from one field profile
  per forest. Field fixation flux and the contributions of specific carboxylation
  pathways were unmeasured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T232457Z-hubbard-brook-forest-b-horizon-phosphorus
  relationship: The earlier graphs concern glucose and lipid synthesis in Lakehurst
    subsoil, chloromethane consumption at Steigerwald, and phosphorus in drainage
    at Hubbard Brook. The Bavarian experiment measures dark carbon dioxide incorporation
    in soil organic matter and microbial biomass.
```
