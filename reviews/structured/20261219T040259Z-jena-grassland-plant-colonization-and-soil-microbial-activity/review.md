# Soil respiration and microbial biomass after plant colonization in experimental grassland

- Review: 20261219T040259Z-jena-grassland-plant-colonization-and-soil-microbial-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:01:41.204314Z
- Finished UTC: 2026-12-19T04:02:59.248811Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Jena, respiration and estimated microbial biomass increased with sown richness in weeded grassland subplots. Unweeded subplots showed no significant richness slope. After five years, the unweeded soils had higher average respiration and microbial biomass.

## Scope And Provenance

Topsoil from weeded and unweeded subplots in the Jena grassland biodiversity experiment, sampled in 2011 and 2014.

Selection: Steinauer and colleagues sampled soils within the Jena grassland biodiversity experiment. The experiment is independent of the PREGO taxon associations and compares treatments within a single grassland site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0c2263343330863cf6d1044a1c75e9093bdde5df.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000106 | data/habitats/terrestrial/grassland_area.yaml | generated | grassland area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000106 | The native validation passed. |
| overlay | passed | True | ENVO:00000106 | The native validation passed. |
| strict | passed | True | ENVO:00000106 | The native validation passed. |

## Scientific And Domain Assessments

### Soil respiration and microbial biomass after plant colonization in experimental grassland

evidence: supported. Targets: ENVO:00000106.

At Jena the field experiment maintained six levels of sown richness, from one to 60 plant species. Each of 80 main plots supplied a weeded and an unweeded subplot for each of two separate experiments. Five cores per subplot were pooled. The two-year subplots were sampled in June 2011 and the five-year subplots in May 2014. In weeded soil, basal respiration increased with sown richness in 2011 and 2014 (both P &lt; 0.001). The richness slopes in the unweeded subplots were nonsignificant (P = 0.428 and 0.815). Table 2 reports a richness-by-colonization interaction in 2011 (P = 0.010) and no significant interaction in 2014 (P = 0.268). The weeded-subplot biomass estimate increased with sown richness (2011 P &lt; 0.001, 2014 P = 0.008). The unweeded-subplot slopes were nonsignificant (P = 0.256 and 0.938). The interaction tests in Table 2 gave P = 0.028 and 0.474 in the respective years. In a separate set of subplots established in 2009, investigators allowed colonizing plants to remain for five years or continued weeding. The corresponding 2014 comparison tests the effect of the whole weeding and colonization treatment. Mean basal respiration in the five-year unweeded subplots was 90% higher than in the weeded subplots. The colonization term had P &lt; 0.001. This was an oxygen-consumption assay on collected soil. The five-year unweeded subplots averaged 104% higher estimated microbial biomass than weeded subplots (colonization term P &lt; 0.001). The estimate was derived from the respiration response to substrate addition.

## Findings

### F1: The grassland_area record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: jena-grassland-plant-colonization-and-soil-microbial-activity.

At Jena the field experiment maintained six levels of sown richness, from one to 60 plant species. Each of 80 main plots supplied a weeded and an unweeded subplot for each of two separate experiments. Five cores per subplot were pooled. The two-year subplots were sampled in June 2011 and the five-year subplots in May 2014. In weeded soil, basal respiration increased with sown richness in 2011 and 2014 (both P &lt; 0.001). The richness slopes in the unweeded subplots were nonsignificant (P = 0.428 and 0.815). Table 2 reports a richness-by-colonization interaction in 2011 (P = 0.010) and no significant interaction in 2014 (P = 0.268). The weeded-subplot biomass estimate increased with sown richness (2011 P &lt; 0.001, 2014 P = 0.008). The unweeded-subplot slopes were nonsignificant (P = 0.256 and 0.938). The interaction tests in Table 2 gave P = 0.028 and 0.474 in the respective years. In a separate set of subplots established in 2009, investigators allowed colonizing plants to remain for five years or continued weeding. The corresponding 2014 comparison tests the effect of the whole weeding and colonization treatment. Mean basal respiration in the five-year unweeded subplots was 90% higher than in the weeded subplots. The colonization term had P &lt; 0.001. This was an oxygen-consumption assay on collected soil. The five-year unweeded subplots averaged 104% higher estimated microbial biomass than weeded subplots (colonization term P &lt; 0.001). The estimate was derived from the respiration response to substrate addition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Steinauer et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/grassland_area.yaml; Native identity and source attestation | supports | Steinauer and colleagues sampled soils within the Jena grassland biodiversity experiment. The experiment is independent of the PREGO taxon associations and compares treatments within a single grassland site. |
| E2 | https://doi.org/10.1186/s12898-016-0073-0; Study site, experimental design and soil measurements. | supports | At Jena the field experiment maintained six levels of sown richness, from one to 60 plant species. Each of 80 main plots supplied a weeded and an unweeded subplot for each of two separate experiments. Five cores per subplot were pooled. The two-year subplots were sampled in June 2011 and the five-year subplots in May 2014. |
| E3 | https://doi.org/10.1186/s12898-016-0073-0; Table 1 and Figure 3a,c. | supports | In weeded soil, basal respiration increased with sown richness in 2011 and 2014 (both P &lt; 0.001). The richness slopes in the unweeded subplots were nonsignificant (P = 0.428 and 0.815). Table 2 reports a richness-by-colonization interaction in 2011 (P = 0.010) and no significant interaction in 2014 (P = 0.268). |
| E4 | https://doi.org/10.1186/s12898-016-0073-0; Table 1 and Figure 3b,d. | supports | The weeded-subplot biomass estimate increased with sown richness (2011 P &lt; 0.001, 2014 P = 0.008). The unweeded-subplot slopes were nonsignificant (P = 0.256 and 0.938). The interaction tests in Table 2 gave P = 0.028 and 0.474 in the respective years. |
| E5 | https://doi.org/10.1186/s12898-016-0073-0; Experiment B, Results and Table 2. | supports | In a separate set of subplots established in 2009, investigators allowed colonizing plants to remain for five years or continued weeding. The corresponding 2014 comparison tests the effect of the whole weeding and colonization treatment. |
| E6 | https://doi.org/10.1186/s12898-016-0073-0; Experiment B Results, Table 2 (2014), Figure 3c. | supports | Mean basal respiration in the five-year unweeded subplots was 90% higher than in the weeded subplots. The colonization term had P &lt; 0.001. This was an oxygen-consumption assay on collected soil. |
| E7 | https://doi.org/10.1186/s12898-016-0073-0; Experiment B Results, Table 2 (2014), Figure 3d. | supports | The five-year unweeded subplots averaged 104% higher estimated microbial biomass than weeded subplots (colonization term P &lt; 0.001). The estimate was derived from the respiration response to substrate addition. |

## Limits And Additional Notes

- The two-year and five-year comparisons used separate subplots within the same main plots. They do not track the same soil samples through time.
- The authors estimated microbial biomass carbon from substrate-induced respiration. They noted that sieving disrupted fungal hyphae and could favor bacterial contributions.
- The study describes plots within a single grassland experiment that varied in functional composition. The comparisons do not estimate an effect specific to grasses or identify the PREGO organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T040259Z-jena-grassland-plant-colonization-and-soil-microbial-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Soil respiration and microbial biomass after plant colonization in experimental
  grassland
started_at: '2026-12-19T04:01:41.204314Z'
finished_at: '2026-12-19T04:02:59.248811Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Compared the separate
    experiments, subplot replication and all 2011 and 2014 estimates in Table 1 against
    interactions in Table 2 and the Figure 3 legend.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Jena, respiration and estimated microbial biomass increased with sown
  richness in weeded grassland subplots. Unweeded subplots showed no significant richness
  slope. After five years, the unweeded soils had higher average respiration and microbial
  biomass.
source:
  git_revision: 0c2263343330863cf6d1044a1c75e9093bdde5df
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/grassland_area.yaml
    sha256: 3c2672c303250fffee1396cee9d2186a08569269dfe7f9ae23f25d02f2d22be9
    role: target
  - path: reviews/structured/20261217T045408Z-konza-grassland-soil-rainfall-timing/review.yaml
    sha256: d8a3bffacfbb2ef55cd89e0ba79ef0aa4d7201f2ae467447066407fdf086e797
    role: context
targets:
- target_id: ENVO:00000106
  label: grassland area
  path: data/habitats/terrestrial/grassland_area.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_area.yaml
    role: Authoritative study graph
scope:
  description: Topsoil from weeded and unweeded subplots in the Jena grassland biodiversity
    experiment, sampled in 2011 and 2014.
  selection: Steinauer and colleagues sampled soils within the Jena grassland biodiversity
    experiment. The experiment is independent of the PREGO taxon associations and
    compares treatments within a single grassland site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000106
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/grassland_area.yaml
  locator: Native identity and source attestation
  summary: Steinauer and colleagues sampled soils within the Jena grassland biodiversity
    experiment. The experiment is independent of the PREGO taxon associations and
    compares treatments within a single grassland site.
  snapshot_sha256: 3c2672c303250fffee1396cee9d2186a08569269dfe7f9ae23f25d02f2d22be9
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1186/s12898-016-0073-0
  locator: Study site, experimental design and soil measurements.
  summary: At Jena the field experiment maintained six levels of sown richness, from
    one to 60 plant species. Each of 80 main plots supplied a weeded and an unweeded
    subplot for each of two separate experiments. Five cores per subplot were pooled.
    The two-year subplots were sampled in June 2011 and the five-year subplots in
    May 2014.
  snapshot_sha256: 69fe1ba82ee9ef0cfe236d1db88cd1da6ba0357689361a1fc8b17b6c3669ca41
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1186/s12898-016-0073-0
  locator: Table 1 and Figure 3a,c.
  summary: In weeded soil, basal respiration increased with sown richness in 2011
    and 2014 (both P < 0.001). The richness slopes in the unweeded subplots were nonsignificant
    (P = 0.428 and 0.815). Table 2 reports a richness-by-colonization interaction
    in 2011 (P = 0.010) and no significant interaction in 2014 (P = 0.268).
  snapshot_sha256: 69fe1ba82ee9ef0cfe236d1db88cd1da6ba0357689361a1fc8b17b6c3669ca41
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1186/s12898-016-0073-0
  locator: Table 1 and Figure 3b,d.
  summary: The weeded-subplot biomass estimate increased with sown richness (2011
    P < 0.001, 2014 P = 0.008). The unweeded-subplot slopes were nonsignificant (P
    = 0.256 and 0.938). The interaction tests in Table 2 gave P = 0.028 and 0.474
    in the respective years.
  snapshot_sha256: 69fe1ba82ee9ef0cfe236d1db88cd1da6ba0357689361a1fc8b17b6c3669ca41
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1186/s12898-016-0073-0
  locator: Experiment B, Results and Table 2.
  summary: In a separate set of subplots established in 2009, investigators allowed
    colonizing plants to remain for five years or continued weeding. The corresponding
    2014 comparison tests the effect of the whole weeding and colonization treatment.
  snapshot_sha256: 69fe1ba82ee9ef0cfe236d1db88cd1da6ba0357689361a1fc8b17b6c3669ca41
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1186/s12898-016-0073-0
  locator: Experiment B Results, Table 2 (2014), Figure 3c.
  summary: Mean basal respiration in the five-year unweeded subplots was 90% higher
    than in the weeded subplots. The colonization term had P < 0.001. This was an
    oxygen-consumption assay on collected soil.
  snapshot_sha256: 69fe1ba82ee9ef0cfe236d1db88cd1da6ba0357689361a1fc8b17b6c3669ca41
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1186/s12898-016-0073-0
  locator: Experiment B Results, Table 2 (2014), Figure 3d.
  summary: The five-year unweeded subplots averaged 104% higher estimated microbial
    biomass than weeded subplots (colonization term P < 0.001). The estimate was derived
    from the respiration response to substrate addition.
  snapshot_sha256: 69fe1ba82ee9ef0cfe236d1db88cd1da6ba0357689361a1fc8b17b6c3669ca41
  accessed_at: '2026-12-19T04:02:59.248811Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/grassland_area.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000106
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/jena-grassland-plant-colonization-and-soil-microbial-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000106
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/jena-grassland-plant-colonization-and-soil-microbial-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/jena-grassland-plant-colonization-and-soil-microbial-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000106
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil respiration and microbial biomass after plant colonization in experimental
    grassland
  outcome: supported
  summary: At Jena the field experiment maintained six levels of sown richness, from
    one to 60 plant species. Each of 80 main plots supplied a weeded and an unweeded
    subplot for each of two separate experiments. Five cores per subplot were pooled.
    The two-year subplots were sampled in June 2011 and the five-year subplots in
    May 2014. In weeded soil, basal respiration increased with sown richness in 2011
    and 2014 (both P < 0.001). The richness slopes in the unweeded subplots were nonsignificant
    (P = 0.428 and 0.815). Table 2 reports a richness-by-colonization interaction
    in 2011 (P = 0.010) and no significant interaction in 2014 (P = 0.268). The weeded-subplot
    biomass estimate increased with sown richness (2011 P < 0.001, 2014 P = 0.008).
    The unweeded-subplot slopes were nonsignificant (P = 0.256 and 0.938). The interaction
    tests in Table 2 gave P = 0.028 and 0.474 in the respective years. In a separate
    set of subplots established in 2009, investigators allowed colonizing plants to
    remain for five years or continued weeding. The corresponding 2014 comparison
    tests the effect of the whole weeding and colonization treatment. Mean basal respiration
    in the five-year unweeded subplots was 90% higher than in the weeded subplots.
    The colonization term had P < 0.001. This was an oxygen-consumption assay on collected
    soil. The five-year unweeded subplots averaged 104% higher estimated microbial
    biomass than weeded subplots (colonization term P < 0.001). The estimate was derived
    from the respiration response to substrate addition.
  target_ids:
  - ENVO:00000106
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: jena-grassland-plant-colonization-and-soil-microbial-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The grassland_area record lacks a microbial measurement from this field comparison
  description: At Jena the field experiment maintained six levels of sown richness,
    from one to 60 plant species. Each of 80 main plots supplied a weeded and an unweeded
    subplot for each of two separate experiments. Five cores per subplot were pooled.
    The two-year subplots were sampled in June 2011 and the five-year subplots in
    May 2014. In weeded soil, basal respiration increased with sown richness in 2011
    and 2014 (both P < 0.001). The richness slopes in the unweeded subplots were nonsignificant
    (P = 0.428 and 0.815). Table 2 reports a richness-by-colonization interaction
    in 2011 (P = 0.010) and no significant interaction in 2014 (P = 0.268). The weeded-subplot
    biomass estimate increased with sown richness (2011 P < 0.001, 2014 P = 0.008).
    The unweeded-subplot slopes were nonsignificant (P = 0.256 and 0.938). The interaction
    tests in Table 2 gave P = 0.028 and 0.474 in the respective years. In a separate
    set of subplots established in 2009, investigators allowed colonizing plants to
    remain for five years or continued weeding. The corresponding 2014 comparison
    tests the effect of the whole weeding and colonization treatment. Mean basal respiration
    in the five-year unweeded subplots was 90% higher than in the weeded subplots.
    The colonization term had P < 0.001. This was an oxygen-consumption assay on collected
    soil. The five-year unweeded subplots averaged 104% higher estimated microbial
    biomass than weeded subplots (colonization term P < 0.001). The estimate was derived
    from the respiration response to substrate addition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00000106
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_area.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Steinauer et al. and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - ENVO:00000106
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_area.yaml
    role: Authoritative study graph
limitations:
- The two-year and five-year comparisons used separate subplots within the same main
  plots. They do not track the same soil samples through time.
- The authors estimated microbial biomass carbon from substrate-induced respiration.
  They noted that sieving disrupted fungal hyphae and could favor bacterial contributions.
- The study describes plots within a single grassland experiment that varied in functional
  composition. The comparisons do not estimate an effect specific to grasses or identify
  the PREGO organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T045408Z-konza-grassland-soil-rainfall-timing
  relationship: The Konza study measured combined surface carbon dioxide efflux. This
    independent field experiment measured microbial responses in sampled grassland
    soil.
```
