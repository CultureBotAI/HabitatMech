# Autumn light filters and loss of birch and oak leaf litter mass in a Changbai forest gap

- Review: 20261216T014427Z-changbai-leaf-litterfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:43:06.053858Z
- Finished UTC: 2026-12-16T01:44:27.246362Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Birch litter lost about 0.40% of its initial mass per day under the full-spectrum filter and about 0.35% per day under the filter attenuating wavelengths below 580 nm. The reported relative increase was 16%. Oak litter lost about 0.33% of its initial mass per day under the full-spectrum filter and about 0.24% per day under the filter attenuating wavelengths below 580 nm. The reported relative increase was 35%.

## Scope And Provenance

At the Changbai Mountain Forest Ecosystem Research Station in Jilin, China, litterboxes were pinned to the soil surface in four blocks in each of two plots, one in a forest gap and one in the understorey. The selected comparison is within the gap, in boxes deployed in October 2020 and collected on 6 December after 60 days.

Selection: The reviewed GOLD leaf litterfall owner represents senescent, shed leaf material on path Environmental &gt; Terrestrial &gt; Plant litter &gt; Litterfall &gt; Leaves. The frozen source has five ORGANISM assertions at node 5992. The sampled forest litter is a study example; the separate GOLD river-context samples and the original organisms have no asserted connection to Changbai.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.62854e626f | data/habitats/terrestrial/leaves.yaml | generated | leaf litterfall |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.62854e626f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.62854e626f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.62854e626f | The native validation passed. |

## Scientific And Domain Assessments

### Leaf litter mass loss under field spectral filters

evidence: supported. Targets: habitatmech:GOLD.62854e626f.

Mass loss was calculated from initial and recovered ash-free dry mass. Figure 2A expresses the interval loss as a percentage of starting mass per day. Figure 3A expresses the full-spectrum minus filtered mass loss relative to the filtered value. These ratios refer to the same autumn cohort and collection dates. Figure 2A assigns different significance letters to the two selected filter means within each species (p &lt; 0.05). The intermediate no-UV treatment in the gap shares a letter with both extremes for birch and with the full-spectrum treatment for oak.

## Findings

### F1: The leaf litterfall record lacks a field comparison of mass loss under autumn light filters

minor / open / confirmed; issue key: changbai-leaf-litterfall.

Schneider et al. measured hydrolytic activity in extracts of Austrian beech leaf litter. The citation correction in the prior owner review was resolved as F18 in the eighty-two-owner applied review. The Changbai experiment measures loss of leaf mass on a forest soil surface.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Changbai forest-gap comparison of ash-free leaf litter mass loss under spectral filters.

- Verify species and collection, deployment and harvest, field units, same-cohort filter comparison, daily loss units and response-ratio denominator.
- Preserve the Schneider extract graph and all prior events and source data. Verify native projection, forced canary, strict target and append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/leaves.yaml; Native GOLD material definition, source and Schneider extract graph | supports | The reviewed GOLD leaf litterfall owner represents senescent, shed leaf material on path Environmental &gt; Terrestrial &gt; Plant litter &gt; Litterfall &gt; Leaves. The frozen source has five ORGANISM assertions at node 5992. The sampled forest litter is a study example; the separate GOLD river-context samples and the original organisms have no asserted connection to Changbai. |
| E2 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F18, previous occurrence of the leaf-litterfall citation issue | supports | Schneider et al. measured hydrolytic activity in extracts of Austrian beech leaf litter. The citation correction in the prior owner review was resolved as F18 in the eighty-two-owner applied review. The Changbai experiment measures loss of leaf mass on a forest soil surface. |
| E3 | https://doi.org/10.1186/s13717-024-00528-2; Materials and methods, site, collection, experimental design, deployment and collection | supports | Li et al. collected freshly senesced Asian white birch (Betula platyphylla) leaves in September 2019 and Mongolian oak (Quercus mongolica) leaves in November 2019. The dried leaves were stored in darkness before field deployment. The authors identify the material as leaf litter but do not specify exactly how it was collected from the trees or forest floor. At the Changbai Mountain Forest Ecosystem Research Station in Jilin, China, litterboxes were pinned to the soil surface in four blocks in each of two plots, one in a forest gap and one in the understorey. The selected comparison is within the gap, in boxes deployed in October 2020 and collected on 6 December after 60 days. A transparent filter transmitted approximately 95% of sunlight above 280 nm. The comparison filter attenuated wavelengths below 580 nm, including ultraviolet, blue and green light. A third treatment attenuated ultraviolet below 400 nm. All three treatments used litterboxes. |
| E4 | https://doi.org/10.1186/s13717-024-00528-2; Figures 2A and 3A and Results, initial litter decomposition. Gap, autumn canopy opening. | supports | Mass loss was calculated from initial and recovered ash-free dry mass. Figure 2A expresses the interval loss as a percentage of starting mass per day. Figure 3A expresses the full-spectrum minus filtered mass loss relative to the filtered value. These ratios refer to the same autumn cohort and collection dates. Birch litter lost about 0.40% of its initial mass per day under the full-spectrum filter and about 0.35% per day under the filter attenuating wavelengths below 580 nm. The reported relative increase was 16%. Oak litter lost about 0.33% of its initial mass per day under the full-spectrum filter and about 0.24% per day under the filter attenuating wavelengths below 580 nm. The reported relative increase was 35%. Figure 2A assigns different significance letters to the two selected filter means within each species (p &lt; 0.05). The intermediate no-UV treatment in the gap shares a letter with both extremes for birch and with the full-spectrum treatment for oak. |

## Limits And Additional Notes

- The four blocks are within one gap. A separate cohort began in December and had a different exposure interval. This comparison does not estimate a canopy-gap effect, a later-season legacy effect or carbon dioxide production. The spectral filters do not distinguish direct photochemistry from microbial contributions.
- Li et al. collected freshly senesced Asian white birch (Betula platyphylla) leaves in September 2019 and Mongolian oak (Quercus mongolica) leaves in November 2019. The dried leaves were stored in darkness before field deployment. The authors identify the material as leaf litter but do not specify exactly how it was collected from the trees or forest floor.
- The reviewed GOLD leaf litterfall owner represents senescent, shed leaf material on path Environmental &gt; Terrestrial &gt; Plant litter &gt; Litterfall &gt; Leaves. The frozen source has five ORGANISM assertions at node 5992. The sampled forest litter is a study example; the separate GOLD river-context samples and the original organisms have no asserted connection to Changbai.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T014427Z-changbai-leaf-litterfall
kind: record
repository: CultureBotAI/HabitatMech
title: Autumn light filters and loss of birch and oak leaf litter mass in a Changbai
  forest gap
started_at: '2026-12-16T01:43:06.053858Z'
finished_at: '2026-12-16T01:44:27.246362Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original collection and deployment methods,
    inspected the plotted species-specific gap comparisons in Figures 2A and 3A, and
    checked how the authors calculated each rate and response ratio.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Birch litter lost about 0.40% of its initial mass per day under the full-spectrum
  filter and about 0.35% per day under the filter attenuating wavelengths below 580
  nm. The reported relative increase was 16%. Oak litter lost about 0.33% of its initial
  mass per day under the full-spectrum filter and about 0.24% per day under the filter
  attenuating wavelengths below 580 nm. The reported relative increase was 35%.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/leaves.yaml
    sha256: 4353ff9b748e18b42ac06e9e2348a9a6097817b8d0cf20e32d17aed50e3d6a62
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T201952Z-leaf-litterfall-citation-extract-assays/review.yaml
    sha256: 5eb04786860cf8f43e050d5f9eccc6b558c9841ce3620e279dfbe78502e1211f
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.62854e626f
  label: leaf litterfall
  path: data/habitats/terrestrial/leaves.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Authoritative study graph
scope:
  description: At the Changbai Mountain Forest Ecosystem Research Station in Jilin,
    China, litterboxes were pinned to the soil surface in four blocks in each of two
    plots, one in a forest gap and one in the understorey. The selected comparison
    is within the gap, in boxes deployed in October 2020 and collected on 6 December
    after 60 days.
  selection: The reviewed GOLD leaf litterfall owner represents senescent, shed leaf
    material on path Environmental > Terrestrial > Plant litter > Litterfall > Leaves.
    The frozen source has five ORGANISM assertions at node 5992. The sampled forest
    litter is a study example; the separate GOLD river-context samples and the original
    organisms have no asserted connection to Changbai.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.62854e626f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/leaves.yaml
  locator: Native GOLD material definition, source and Schneider extract graph
  summary: The reviewed GOLD leaf litterfall owner represents senescent, shed leaf
    material on path Environmental > Terrestrial > Plant litter > Litterfall > Leaves.
    The frozen source has five ORGANISM assertions at node 5992. The sampled forest
    litter is a study example; the separate GOLD river-context samples and the original
    organisms have no asserted connection to Changbai.
  snapshot_sha256: 4353ff9b748e18b42ac06e9e2348a9a6097817b8d0cf20e32d17aed50e3d6a62
  accessed_at: '2026-12-16T01:44:27.246362Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F18, previous occurrence of the leaf-litterfall citation issue
  summary: Schneider et al. measured hydrolytic activity in extracts of Austrian beech
    leaf litter. The citation correction in the prior owner review was resolved as
    F18 in the eighty-two-owner applied review. The Changbai experiment measures loss
    of leaf mass on a forest soil surface.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T01:44:27.246362Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1186/s13717-024-00528-2
  locator: Materials and methods, site, collection, experimental design, deployment
    and collection
  summary: Li et al. collected freshly senesced Asian white birch (Betula platyphylla)
    leaves in September 2019 and Mongolian oak (Quercus mongolica) leaves in November
    2019. The dried leaves were stored in darkness before field deployment. The authors
    identify the material as leaf litter but do not specify exactly how it was collected
    from the trees or forest floor. At the Changbai Mountain Forest Ecosystem Research
    Station in Jilin, China, litterboxes were pinned to the soil surface in four blocks
    in each of two plots, one in a forest gap and one in the understorey. The selected
    comparison is within the gap, in boxes deployed in October 2020 and collected
    on 6 December after 60 days. A transparent filter transmitted approximately 95%
    of sunlight above 280 nm. The comparison filter attenuated wavelengths below 580
    nm, including ultraviolet, blue and green light. A third treatment attenuated
    ultraviolet below 400 nm. All three treatments used litterboxes.
  snapshot_sha256: 5ea4ee65e40e30e07a96ada1315b4ef64f2151c4f64bcf0a27b53d59be721043
  accessed_at: '2026-12-16T01:44:27.246362Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1186/s13717-024-00528-2
  locator: Figures 2A and 3A and Results, initial litter decomposition. Gap, autumn
    canopy opening.
  summary: Mass loss was calculated from initial and recovered ash-free dry mass.
    Figure 2A expresses the interval loss as a percentage of starting mass per day.
    Figure 3A expresses the full-spectrum minus filtered mass loss relative to the
    filtered value. These ratios refer to the same autumn cohort and collection dates.
    Birch litter lost about 0.40% of its initial mass per day under the full-spectrum
    filter and about 0.35% per day under the filter attenuating wavelengths below
    580 nm. The reported relative increase was 16%. Oak litter lost about 0.33% of
    its initial mass per day under the full-spectrum filter and about 0.24% per day
    under the filter attenuating wavelengths below 580 nm. The reported relative increase
    was 35%. Figure 2A assigns different significance letters to the two selected
    filter means within each species (p < 0.05). The intermediate no-UV treatment
    in the gap shares a letter with both extremes for birch and with the full-spectrum
    treatment for oak.
  snapshot_sha256: 5ea4ee65e40e30e07a96ada1315b4ef64f2151c4f64bcf0a27b53d59be721043
  accessed_at: '2026-12-16T01:44:27.246362Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/leaves.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/changbai-leaf-litterfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/changbai-leaf-litterfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/changbai-leaf-litterfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.62854e626f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Leaf litter mass loss under field spectral filters
  outcome: supported
  summary: Mass loss was calculated from initial and recovered ash-free dry mass.
    Figure 2A expresses the interval loss as a percentage of starting mass per day.
    Figure 3A expresses the full-spectrum minus filtered mass loss relative to the
    filtered value. These ratios refer to the same autumn cohort and collection dates.
    Figure 2A assigns different significance letters to the two selected filter means
    within each species (p < 0.05). The intermediate no-UV treatment in the gap shares
    a letter with both extremes for birch and with the full-spectrum treatment for
    oak.
  target_ids:
  - habitatmech:GOLD.62854e626f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: changbai-leaf-litterfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The leaf litterfall record lacks a field comparison of mass loss under autumn
    light filters
  description: Schneider et al. measured hydrolytic activity in extracts of Austrian
    beech leaf litter. The citation correction in the prior owner review was resolved
    as F18 in the eighty-two-owner applied review. The Changbai experiment measures
    loss of leaf mass on a forest soil surface.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.62854e626f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Changbai forest-gap comparison of ash-free leaf litter mass
    loss under spectral filters.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify species and collection, deployment and harvest, field units, same-cohort
    filter comparison, daily loss units and response-ratio denominator.
  - Preserve the Schneider extract graph and all prior events and source data. Verify
    native projection, forced canary, strict target and append-only history.
  target_ids:
  - habitatmech:GOLD.62854e626f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/leaves.yaml
    role: Authoritative study graph
limitations:
- The four blocks are within one gap. A separate cohort began in December and had
  a different exposure interval. This comparison does not estimate a canopy-gap effect,
  a later-season legacy effect or carbon dioxide production. The spectral filters
  do not distinguish direct photochemistry from microbial contributions.
- Li et al. collected freshly senesced Asian white birch (Betula platyphylla) leaves
  in September 2019 and Mongolian oak (Quercus mongolica) leaves in November 2019.
  The dried leaves were stored in darkness before field deployment. The authors identify
  the material as leaf litter but do not specify exactly how it was collected from
  the trees or forest floor.
- The reviewed GOLD leaf litterfall owner represents senescent, shed leaf material
  on path Environmental > Terrestrial > Plant litter > Litterfall > Leaves. The frozen
  source has five ORGANISM assertions at node 5992. The sampled forest litter is a
  study example; the separate GOLD river-context samples and the original organisms
  have no asserted connection to Changbai.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: Schneider et al. measured hydrolytic activity in extracts of Austrian
    beech leaf litter. The citation correction in the prior owner review was resolved
    as F18 in the eighty-two-owner applied review. The Changbai experiment measures
    loss of leaf mass on a forest soil surface.
```
