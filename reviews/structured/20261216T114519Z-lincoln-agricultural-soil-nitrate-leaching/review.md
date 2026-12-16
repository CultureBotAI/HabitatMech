# Nitrate transport in agricultural soil and measured lysimeter export

- Review: 20261216T114519Z-lincoln-agricultural-soil-nitrate-leaching
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:43:28.805000Z
- Finished UTC: 2026-12-16T11:45:19.301427Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Di and Cameron studied nine intact 80-cm-diameter, 1.2-m-deep monoliths of Templeton fine sandy loam from established Canterbury pasture. The cores were transferred to an outdoor field lysimeter facility and allocated randomly to three arms. Nitrogen inputs and simulated irrigation were matched. One arm received no inhibitor and two received dicyandiamide, once in May 2002 or in May and August. The primary Results report annual nitrate-N export around 85 kg N per hectare without inhibitor and 20–22 with inhibitor. Both treated comparisons differed from untreated at P &lt; 0.05. The treatments did not differ detectably from each other. The load integrates each lysimeter’s drainage volume and nitrate measurements rather than a single concentration; near-field management and the selected simulated urine loads give its scope. The study supplies no measured nitrification rate, source apportionment or whole-farm annual inventory.

## Scope And Provenance

Assess the endpoint linking nitrate formation to leaching in the original agricultural nitrogen graph.

Selection: The native ENVO soil is used for agriculture and retains independent GOLD, PREGO and environmental-table provenance. The New Zealand dairy-pasture profile supplies a physical example distinct from the archive records.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c1a416b6a3b303ab7fd0171152e37d11800e7365.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Nitrification, water transport and nitrate export after an inhibitor treatment

evidence: supported. Targets: ENVO:00002259.

The synthesis already distinguished nitrification from loss in prose. Its structured endpoint called all nitrogen loss a biological process, even though the evidence specifically concerns nitrate exported by percolating water. The accompanying inhibition study measured mineral N pools during a separate incubation. Actual export also depends on drainage and uptake. The direct leachate experiment supports an intervention on transport of measured nitrate-N. It cannot attribute all that nitrate to in-soil nitrification.

## Findings

### F1: The structured nitrogen-loss endpoint conflates soil nitrate transport with a biological process

minor / open / confirmed; issue key: lincoln-agricultural-soil-nitrate-leaching.

The synthesis already distinguished nitrification from loss in prose. Its structured endpoint called all nitrogen loss a biological process, even though the evidence specifically concerns nitrate exported by percolating water. The accompanying inhibition study measured mineral N pools during a separate incubation. Actual export also depends on drainage and uptake. The direct leachate experiment supports an intervention on transport of measured nitrate-N. It cannot attribute all that nitrate to in-soil nitrification.

## Recommended Actions And Acceptance Checks

### ACT1

Identify nitrate-N export in soil drainage as the leaching endpoint and add the direct Templeton lysimeter comparison.

- Check mass export against leachate concentration and volume, common nitrogen inputs, three true lysimeters per treatment and treatment dates.
- Retain the conceptual upstream evidence, the separate mineral-N incubation and wheel-compaction graphs, native membership and prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; First of three graphs. Nitrate production, leaching and inhibitor edges. | supports | The synthesis already distinguished nitrification from loss in prose. Its structured endpoint called all nitrogen loss a biological process, even though the evidence specifically concerns nitrate exported by percolating water. The accompanying inhibition study measured mineral N pools during a separate incubation. Actual export also depends on drainage and uptake. The direct leachate experiment supports an intervention on transport of measured nitrate-N. It cannot attribute all that nitrate to in-soil nitrification. |
| E2 | reviews/structured/20261212T091050Z-agricultural-soil-applied-assessment/review.yaml; Previously reviewed laboratory mineral-N and conceptual evidence. | supports | The cohort screen counted 276 graphs on 141 of 142 native soils at the checked principal revision. Previously studied forest, boreal and tropical examples retained explicit treatment and endpoint qualification. The registered fossil lateritic soil had no graph. The prior applied agricultural-soil review concerned a review synthesis and a separate incubated soil. The wheel-compaction review concerned soil physical properties. The original papers and graphs represent distinct outcomes. |
| E3 | DOI:10.1080/00288233.2004.9513604; Di and Cameron, 2004, pp. 352–356, Figure 3A. Snapshot is the publisher-deposited abstract and bibliographic record. | supports | Di and Cameron studied nine intact 80-cm-diameter, 1.2-m-deep monoliths of Templeton fine sandy loam from established Canterbury pasture. The cores were transferred to an outdoor field lysimeter facility and allocated randomly to three arms. Nitrogen inputs and simulated irrigation were matched. One arm received no inhibitor and two received dicyandiamide, once in May 2002 or in May and August. The primary Results report annual nitrate-N export around 85 kg N per hectare without inhibitor and 20–22 with inhibitor. Both treated comparisons differed from untreated at P &lt; 0.05. The treatments did not differ detectably from each other. The load integrates each lysimeter’s drainage volume and nitrate measurements rather than a single concentration; near-field management and the selected simulated urine loads give its scope. The study supplies no measured nitrification rate, source apportionment or whole-farm annual inventory. |
| E4 | https://www.tandfonline.com/doi/pdf/10.1080/00288233.2004.9513604; Curator readback of the original PDF, Methods and Results, compared independently with the publisher abstract. | supports | The primary Results report annual nitrate-N export around 85 kg N per hectare without inhibitor and 20–22 with inhibitor. Both treated comparisons differed from untreated at P &lt; 0.05. The treatments did not differ detectably from each other. The load integrates each lysimeter’s drainage volume and nitrate measurements rather than a single concentration; near-field management and the selected simulated urine loads give its scope. The study supplies no measured nitrification rate, source apportionment or whole-farm annual inventory. |

## Limits And Additional Notes

- The primary Results report annual nitrate-N export around 85 kg N per hectare without inhibitor and 20–22 with inhibitor. Both treated comparisons differed from untreated at P &lt; 0.05. The treatments did not differ detectably from each other. The load integrates each lysimeter’s drainage volume and nitrate measurements rather than a single concentration; near-field management and the selected simulated urine loads give its scope. The study supplies no measured nitrification rate, source apportionment or whole-farm annual inventory.
- The primary report combines the two treated totals as a range in the text and does not provide a treatment-specific nitrification rate or leaching-source tracer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T114519Z-lincoln-agricultural-soil-nitrate-leaching
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrate transport in agricultural soil and measured lysimeter export
started_at: '2026-12-16T11:43:28.805000Z'
finished_at: '2026-12-16T11:45:19.301427Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the published original and its registered
    abstract. A second reader checked the original Results and study design independently.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Di and Cameron studied nine intact 80-cm-diameter, 1.2-m-deep monoliths of
  Templeton fine sandy loam from established Canterbury pasture. The cores were transferred
  to an outdoor field lysimeter facility and allocated randomly to three arms. Nitrogen
  inputs and simulated irrigation were matched. One arm received no inhibitor and
  two received dicyandiamide, once in May 2002 or in May and August. The primary Results
  report annual nitrate-N export around 85 kg N per hectare without inhibitor and
  20–22 with inhibitor. Both treated comparisons differed from untreated at P < 0.05.
  The treatments did not differ detectably from each other. The load integrates each
  lysimeter’s drainage volume and nitrate measurements rather than a single concentration;
  near-field management and the selected simulated urine loads give its scope. The
  study supplies no measured nitrification rate, source apportionment or whole-farm
  annual inventory.
source:
  git_revision: c1a416b6a3b303ab7fd0171152e37d11800e7365
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 3ecac0a6988f74fa788d52568f805e15f7d97cfdd612de21e8730a2f9aa7e5e7
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261212T091050Z-agricultural-soil-applied-assessment/review.yaml
    sha256: c39a8b6602815ca1e0ab9f4f82d2a673e5b4b3cfa8461a39ccbc242f736aa29b
    role: context
  - path: reviews/structured/20261216T014636Z-reckenholz-agricultural-soil-compaction/review.yaml
    sha256: 4c69b389da81c19c08124a45ebe937fbe8fea4db08fbfe66e207b9d886001a94
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess the endpoint linking nitrate formation to leaching in the original
    agricultural nitrogen graph.
  selection: The native ENVO soil is used for agriculture and retains independent
    GOLD, PREGO and environmental-table provenance. The New Zealand dairy-pasture
    profile supplies a physical example distinct from the archive records.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: First of three graphs. Nitrate production, leaching and inhibitor edges.
  summary: The synthesis already distinguished nitrification from loss in prose. Its
    structured endpoint called all nitrogen loss a biological process, even though
    the evidence specifically concerns nitrate exported by percolating water. The
    accompanying inhibition study measured mineral N pools during a separate incubation.
    Actual export also depends on drainage and uptake. The direct leachate experiment
    supports an intervention on transport of measured nitrate-N. It cannot attribute
    all that nitrate to in-soil nitrification.
  snapshot_sha256: 48c71116b9bb09a530a69118799ec9b522c95a9986fac174298bb13a75ff9d93
  accessed_at: '2026-12-16T11:45:19.301427Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T091050Z-agricultural-soil-applied-assessment/review.yaml
  locator: Previously reviewed laboratory mineral-N and conceptual evidence.
  summary: The cohort screen counted 276 graphs on 141 of 142 native soils at the
    checked principal revision. Previously studied forest, boreal and tropical examples
    retained explicit treatment and endpoint qualification. The registered fossil
    lateritic soil had no graph. The prior applied agricultural-soil review concerned
    a review synthesis and a separate incubated soil. The wheel-compaction review
    concerned soil physical properties. The original papers and graphs represent distinct
    outcomes.
  snapshot_sha256: c39a8b6602815ca1e0ab9f4f82d2a673e5b4b3cfa8461a39ccbc242f736aa29b
  accessed_at: '2026-12-16T11:45:19.301427Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1080/00288233.2004.9513604
  locator: Di and Cameron, 2004, pp. 352–356, Figure 3A. Snapshot is the publisher-deposited
    abstract and bibliographic record.
  summary: Di and Cameron studied nine intact 80-cm-diameter, 1.2-m-deep monoliths
    of Templeton fine sandy loam from established Canterbury pasture. The cores were
    transferred to an outdoor field lysimeter facility and allocated randomly to three
    arms. Nitrogen inputs and simulated irrigation were matched. One arm received
    no inhibitor and two received dicyandiamide, once in May 2002 or in May and August.
    The primary Results report annual nitrate-N export around 85 kg N per hectare
    without inhibitor and 20–22 with inhibitor. Both treated comparisons differed
    from untreated at P < 0.05. The treatments did not differ detectably from each
    other. The load integrates each lysimeter’s drainage volume and nitrate measurements
    rather than a single concentration; near-field management and the selected simulated
    urine loads give its scope. The study supplies no measured nitrification rate,
    source apportionment or whole-farm annual inventory.
  snapshot_sha256: e03bf8ae4f56eb3bf7940f3f934194e398576b6adf0674ab7bf68b0772327b39
  accessed_at: '2026-12-16T11:45:19.301427Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.tandfonline.com/doi/pdf/10.1080/00288233.2004.9513604
  locator: Curator readback of the original PDF, Methods and Results, compared independently
    with the publisher abstract.
  summary: The primary Results report annual nitrate-N export around 85 kg N per hectare
    without inhibitor and 20–22 with inhibitor. Both treated comparisons differed
    from untreated at P < 0.05. The treatments did not differ detectably from each
    other. The load integrates each lysimeter’s drainage volume and nitrate measurements
    rather than a single concentration; near-field management and the selected simulated
    urine loads give its scope. The study supplies no measured nitrification rate,
    source apportionment or whole-farm annual inventory.
  snapshot_sha256: eac1f42908100ad61d3c809ef00b2839a04a281301d992fab0f166b531d52d11
  accessed_at: '2026-12-16T11:45:19.301427Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/lincoln-agricultural-soil-nitrate-leaching/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/lincoln-agricultural-soil-nitrate-leaching/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/lincoln-agricultural-soil-nitrate-leaching/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrification, water transport and nitrate export after an inhibitor treatment
  outcome: supported
  summary: The synthesis already distinguished nitrification from loss in prose. Its
    structured endpoint called all nitrogen loss a biological process, even though
    the evidence specifically concerns nitrate exported by percolating water. The
    accompanying inhibition study measured mineral N pools during a separate incubation.
    Actual export also depends on drainage and uptake. The direct leachate experiment
    supports an intervention on transport of measured nitrate-N. It cannot attribute
    all that nitrate to in-soil nitrification.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: lincoln-agricultural-soil-nitrate-leaching
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The structured nitrogen-loss endpoint conflates soil nitrate transport with
    a biological process
  description: The synthesis already distinguished nitrification from loss in prose.
    Its structured endpoint called all nitrogen loss a biological process, even though
    the evidence specifically concerns nitrate exported by percolating water. The
    accompanying inhibition study measured mineral N pools during a separate incubation.
    Actual export also depends on drainage and uptake. The direct leachate experiment
    supports an intervention on transport of measured nitrate-N. It cannot attribute
    all that nitrate to in-soil nitrification.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify nitrate-N export in soil drainage as the leaching endpoint
    and add the direct Templeton lysimeter comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Check mass export against leachate concentration and volume, common nitrogen inputs,
    three true lysimeters per treatment and treatment dates.
  - Retain the conceptual upstream evidence, the separate mineral-N incubation and
    wheel-compaction graphs, native membership and prior history.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- The primary Results report annual nitrate-N export around 85 kg N per hectare without
  inhibitor and 20–22 with inhibitor. Both treated comparisons differed from untreated
  at P < 0.05. The treatments did not differ detectably from each other. The load
  integrates each lysimeter’s drainage volume and nitrate measurements rather than
  a single concentration; near-field management and the selected simulated urine loads
  give its scope. The study supplies no measured nitrification rate, source apportionment
  or whole-farm annual inventory.
- The primary report combines the two treated totals as a range in the text and does
  not provide a treatment-specific nitrification rate or leaching-source tracer.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T091050Z-agricultural-soil-applied-assessment
  relationship: The prior review scoped the agricultural nitrogen synthesis and direct
    incubation. This assessment corrects the downstream leaching endpoint.
```
