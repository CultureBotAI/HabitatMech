# Climate treatments and microbial community composition in Clocaenog scrubland soil

- Review: 20261219T050714Z-clocaenog-scrubland-soil-community-and-climate-treatment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:05:37.676953Z
- Finished UTC: 2026-12-19T05:07:14.057802Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Control, summer drought and night warming plots in this heather-dominated Welsh heath differed in bacterial and fungal community composition after 18 years. Whole-soil richness showed no clear treatment response after accounting for plot identity.

## Scope And Provenance

Community composition and within-sample diversity in the soil of a Welsh dwarf-shrub heath under experimental climate change.

Selection: The ENVO owner has heath as an exact synonym. Prior graphs concern soil carbon, nutrients and partitioned CO₂ responses in other shrublands. The new study measured aggregate microbial communities in field soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b1a54e606b5bf771ba9673a4bc7c25af3127a7d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000300 | data/habitats/terrestrial/scrubland_area.yaml | generated | scrubland area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000300 | The native validation passed. |
| overlay | passed | True | ENVO:00000300 | The native validation passed. |
| strict | passed | True | ENVO:00000300 | The native validation passed. |

## Scientific And Domain Assessments

### Climate treatments and microbial community composition in Clocaenog scrubland soil

evidence: supported. Targets: ENVO:00000300.

At Clocaenog in North Wales, Seaton and colleagues sampled the soil of a heather-dominated upland heath on a peaty podzol. Three plots per treatment received summer drought, night warming or ambient conditions. In February 2003, after four years, the two soil layers were pooled separately within plots. In February 2017, after 18 years, three cores per plot were sampled separately in topsoil, the 2 cm transition and gleyed subsoil. The authors retained 15 and 78 material samples across those dates. These depth and core observations came from nine field plots. In 2017, the aggregate bacterial community composition differed among climate treatments (omnibus PERMANOVA P=.002) and depths (P=.001). The depth-by-treatment interaction was nonsignificant. The Results give model R²=.287 and interaction P=.08; the Fig. 2 caption gives R²=.219 and interaction P=.12. Plot identity was a blocking factor. The omnibus test establishes no specific pairwise treatment difference, and the article describes weaker separation in the 2003 ordination. For 2017 fungal composition the Results report depth and treatment P=.001, model R²=.259 and interaction P=.39. The Fig. 2 caption instead reports depth P=.001, treatment P=.002, R²=.186 and interaction P=.38. Both summaries support overall treatment and depth differences with a nonsignificant interaction. Supplementary Table 1 shows that fungal profiles were available for 21, 18 and 12 of the 26 submitted 2017 samples per control, drought and warming arm. Losses were greatest in warmed plots. The authors report no clear richness, Shannon or inverse Simpson response to treatment in models accounting for plot identity. From Supplementary Table 3, mean 2017 topsoil bacterial richness was 406.1, 417.2 and 393.7 variants per 25,000 reads for control, drought and warming, averaging quadrats within plot and giving each observed plot equal weight. The respective fungal values were 169.5, 218.9 and 160.7 per 10,000 reads. Three plots contributed per bacterial value, and three, two and two per fungal value. These descriptive means are calculated from individual samples; Fig. 1 gives posterior estimates.

## Findings

### F1: The existing scrubland graphs lack a measured whole-community comparison in field soil

minor / open / confirmed; issue key: clocaenog-scrubland-soil-community-and-climate-treatment.

Control, summer drought and night warming plots in this heather-dominated Welsh heath differed in bacterial and fungal community composition after 18 years. Whole-soil richness showed no clear treatment response after accounting for plot identity.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured soil profiles and their whole-community composition and diversity comparisons from the Welsh shrubland.

- Retain the native area and locate the observations in its field soil.
- Preserve the omnibus tests, nonsignificant interactions, and numerical discrepancies between text and caption.
- Check the descriptive richness means from observed quadrats and plots and retain the separately tested diversity null.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/scrubland_area.yaml; ENVO definition, exact heath synonym, BacDive record and two earlier graphs | supports | The habitat is an area of low perennial vegetation. The previous studies measured soil gas and nutrient outcomes. |
| E2 | https://doi.org/10.1007/s10021-021-00715-8; Methods, Field Site and Soil Sampling; 2003 and 2017 soil compartments and assignment units | supports | At Clocaenog in North Wales, Seaton and colleagues sampled the soil of a heather-dominated upland heath on a peaty podzol. Three plots per treatment received summer drought, night warming or ambient conditions. In February 2003, after four years, the two soil layers were pooled separately within plots. In February 2017, after 18 years, three cores per plot were sampled separately in topsoil, the 2 cm transition and gleyed subsoil. The authors retained 15 and 78 material samples across those dates. These depth and core observations came from nine field plots. |
| E3 | https://doi.org/10.1007/s10021-021-00715-8; Results, Microbial Community Composition and Fig. 2 caption; Methods, Statistical Analyses | supports | In 2017, the aggregate bacterial community composition differed among climate treatments (omnibus PERMANOVA P=.002) and depths (P=.001). The depth-by-treatment interaction was nonsignificant. The Results give model R²=.287 and interaction P=.08; the Fig. 2 caption gives R²=.219 and interaction P=.12. Plot identity was a blocking factor. The omnibus test establishes no specific pairwise treatment difference, and the article describes weaker separation in the 2003 ordination. |
| E4 | https://doi.org/10.1007/s10021-021-00715-8; Fig. 2 caption and accompanying Results; Supplementary Table 1, 2017 fungal profiles by soil depth and treatment | supports | For 2017 fungal composition the Results report depth and treatment P=.001, model R²=.259 and interaction P=.39. The Fig. 2 caption instead reports depth P=.001, treatment P=.002, R²=.186 and interaction P=.38. Both summaries support overall treatment and depth differences with a nonsignificant interaction. Supplementary Table 1 shows that fungal profiles were available for 21, 18 and 12 of the 26 submitted 2017 samples per control, drought and warming arm. Losses were greatest in warmed plots. |
| E5 | https://doi.org/10.1007/s10021-021-00715-8; Supplementary Table 3, 2017 T rows, BACT RICH and FUNG RICH, grouped by field plot; Fig. 1 and Microbial Diversity | supports | The authors report no clear richness, Shannon or inverse Simpson response to treatment in models accounting for plot identity. From Supplementary Table 3, mean 2017 topsoil bacterial richness was 406.1, 417.2 and 393.7 variants per 25,000 reads for control, drought and warming, averaging quadrats within plot and giving each observed plot equal weight. The respective fungal values were 169.5, 218.9 and 160.7 per 10,000 reads. Three plots contributed per bacterial value, and three, two and two per fungal value. These descriptive means are calculated from individual samples; Fig. 1 gives posterior estimates. |

## Limits And Additional Notes

- Clocaenog was one scrubland with three field plots per arm. Field samples are nested in plots. The native source category refers to an area, while the actual measurements concern the soil within it.
- The Results and figure caption give different PERMANOVA numbers; both have significant omnibus treatment and depth tests and nonsignificant interactions. No pairwise causal direction or separately established soil-chemistry mediation is claimed.
- Sample-level richness estimates have standardized read depths. Fungal topsoil retention varied by arm. The original plot-adjusted uncertainty and the descriptive means from the deposited counts answer different questions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T050714Z-clocaenog-scrubland-soil-community-and-climate-treatment
kind: record
repository: CultureBotAI/HabitatMech
title: Climate treatments and microbial community composition in Clocaenog scrubland
  soil
started_at: '2026-12-19T05:05:37.676953Z'
finished_at: '2026-12-19T05:07:14.057802Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independent readings of the original figure caption, Results,
    design and supplementary observations agreed on which tests were supported and
    on the six directly reconstructed plot-balanced richness values.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Control, summer drought and night warming plots in this heather-dominated
  Welsh heath differed in bacterial and fungal community composition after 18 years.
  Whole-soil richness showed no clear treatment response after accounting for plot
  identity.
source:
  git_revision: b1a54e606b5bf771ba9673a4bc7c25af3127a7d4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/scrubland_area.yaml
    sha256: 5c8e12a6bd9e53a353a592efdead98491f37c43d6e6c30c276d45f8e47a86f41
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: reviews/structured/20261216T164023Z-idaho-sagebrush-soil-resource-islands/review.yaml
    sha256: 43cec5fec107d89d65fdbf77e9c5e02fdf6764fc1142de81f57f8c70ae059804
    role: context
targets:
- target_id: ENVO:00000300
  label: scrubland area
  path: data/habitats/terrestrial/scrubland_area.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Authoritative study graph
scope:
  description: Community composition and within-sample diversity in the soil of a
    Welsh dwarf-shrub heath under experimental climate change.
  selection: The ENVO owner has heath as an exact synonym. Prior graphs concern soil
    carbon, nutrients and partitioned CO₂ responses in other shrublands. The new study
    measured aggregate microbial communities in field soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000300
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/scrubland_area.yaml
  locator: ENVO definition, exact heath synonym, BacDive record and two earlier graphs
  summary: The habitat is an area of low perennial vegetation. The previous studies
    measured soil gas and nutrient outcomes.
  snapshot_sha256: 5c8e12a6bd9e53a353a592efdead98491f37c43d6e6c30c276d45f8e47a86f41
  accessed_at: '2026-12-19T05:07:14.057802Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-021-00715-8
  locator: Methods, Field Site and Soil Sampling; 2003 and 2017 soil compartments
    and assignment units
  summary: At Clocaenog in North Wales, Seaton and colleagues sampled the soil of
    a heather-dominated upland heath on a peaty podzol. Three plots per treatment
    received summer drought, night warming or ambient conditions. In February 2003,
    after four years, the two soil layers were pooled separately within plots. In
    February 2017, after 18 years, three cores per plot were sampled separately in
    topsoil, the 2 cm transition and gleyed subsoil. The authors retained 15 and 78
    material samples across those dates. These depth and core observations came from
    nine field plots.
  snapshot_sha256: b217b6f65a7f2b454e3723fbbcee3370f5f6c1e661510c30b95d8148e4937575
  accessed_at: '2026-12-19T05:07:14.057802Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-021-00715-8
  locator: Results, Microbial Community Composition and Fig. 2 caption; Methods, Statistical
    Analyses
  summary: In 2017, the aggregate bacterial community composition differed among climate
    treatments (omnibus PERMANOVA P=.002) and depths (P=.001). The depth-by-treatment
    interaction was nonsignificant. The Results give model R²=.287 and interaction
    P=.08; the Fig. 2 caption gives R²=.219 and interaction P=.12. Plot identity was
    a blocking factor. The omnibus test establishes no specific pairwise treatment
    difference, and the article describes weaker separation in the 2003 ordination.
  snapshot_sha256: b217b6f65a7f2b454e3723fbbcee3370f5f6c1e661510c30b95d8148e4937575
  accessed_at: '2026-12-19T05:07:14.057802Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-021-00715-8
  locator: Fig. 2 caption and accompanying Results; Supplementary Table 1, 2017 fungal
    profiles by soil depth and treatment
  summary: For 2017 fungal composition the Results report depth and treatment P=.001,
    model R²=.259 and interaction P=.39. The Fig. 2 caption instead reports depth
    P=.001, treatment P=.002, R²=.186 and interaction P=.38. Both summaries support
    overall treatment and depth differences with a nonsignificant interaction. Supplementary
    Table 1 shows that fungal profiles were available for 21, 18 and 12 of the 26
    submitted 2017 samples per control, drought and warming arm. Losses were greatest
    in warmed plots.
  snapshot_sha256: b217b6f65a7f2b454e3723fbbcee3370f5f6c1e661510c30b95d8148e4937575
  accessed_at: '2026-12-19T05:07:14.057802Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-021-00715-8
  locator: Supplementary Table 3, 2017 T rows, BACT RICH and FUNG RICH, grouped by
    field plot; Fig. 1 and Microbial Diversity
  summary: The authors report no clear richness, Shannon or inverse Simpson response
    to treatment in models accounting for plot identity. From Supplementary Table
    3, mean 2017 topsoil bacterial richness was 406.1, 417.2 and 393.7 variants per
    25,000 reads for control, drought and warming, averaging quadrats within plot
    and giving each observed plot equal weight. The respective fungal values were
    169.5, 218.9 and 160.7 per 10,000 reads. Three plots contributed per bacterial
    value, and three, two and two per fungal value. These descriptive means are calculated
    from individual samples; Fig. 1 gives posterior estimates.
  snapshot_sha256: 228dcf432eb524f219e9bd972970c5e48769760768d4ce18f00c6fb678edd97d
  accessed_at: '2026-12-19T05:07:14.057802Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/scrubland_area.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/clocaenog-scrubland-soil-community-and-climate-treatment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/clocaenog-scrubland-soil-community-and-climate-treatment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-hanford/.temp/clocaenog-scrubland-soil-community-and-climate-treatment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Climate treatments and microbial community composition in Clocaenog scrubland
    soil
  outcome: supported
  summary: At Clocaenog in North Wales, Seaton and colleagues sampled the soil of
    a heather-dominated upland heath on a peaty podzol. Three plots per treatment
    received summer drought, night warming or ambient conditions. In February 2003,
    after four years, the two soil layers were pooled separately within plots. In
    February 2017, after 18 years, three cores per plot were sampled separately in
    topsoil, the 2 cm transition and gleyed subsoil. The authors retained 15 and 78
    material samples across those dates. These depth and core observations came from
    nine field plots. In 2017, the aggregate bacterial community composition differed
    among climate treatments (omnibus PERMANOVA P=.002) and depths (P=.001). The depth-by-treatment
    interaction was nonsignificant. The Results give model R²=.287 and interaction
    P=.08; the Fig. 2 caption gives R²=.219 and interaction P=.12. Plot identity was
    a blocking factor. The omnibus test establishes no specific pairwise treatment
    difference, and the article describes weaker separation in the 2003 ordination.
    For 2017 fungal composition the Results report depth and treatment P=.001, model
    R²=.259 and interaction P=.39. The Fig. 2 caption instead reports depth P=.001,
    treatment P=.002, R²=.186 and interaction P=.38. Both summaries support overall
    treatment and depth differences with a nonsignificant interaction. Supplementary
    Table 1 shows that fungal profiles were available for 21, 18 and 12 of the 26
    submitted 2017 samples per control, drought and warming arm. Losses were greatest
    in warmed plots. The authors report no clear richness, Shannon or inverse Simpson
    response to treatment in models accounting for plot identity. From Supplementary
    Table 3, mean 2017 topsoil bacterial richness was 406.1, 417.2 and 393.7 variants
    per 25,000 reads for control, drought and warming, averaging quadrats within plot
    and giving each observed plot equal weight. The respective fungal values were
    169.5, 218.9 and 160.7 per 10,000 reads. Three plots contributed per bacterial
    value, and three, two and two per fungal value. These descriptive means are calculated
    from individual samples; Fig. 1 gives posterior estimates.
  target_ids:
  - ENVO:00000300
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: clocaenog-scrubland-soil-community-and-climate-treatment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing scrubland graphs lack a measured whole-community comparison
    in field soil
  description: Control, summer drought and night warming plots in this heather-dominated
    Welsh heath differed in bacterial and fungal community composition after 18 years.
    Whole-soil richness showed no clear treatment response after accounting for plot
    identity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000300
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured soil profiles and their whole-community composition
    and diversity comparisons from the Welsh shrubland.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the native area and locate the observations in its field soil.
  - Preserve the omnibus tests, nonsignificant interactions, and numerical discrepancies
    between text and caption.
  - Check the descriptive richness means from observed quadrats and plots and retain
    the separately tested diversity null.
  target_ids:
  - ENVO:00000300
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Authoritative study graph
limitations:
- Clocaenog was one scrubland with three field plots per arm. Field samples are nested
  in plots. The native source category refers to an area, while the actual measurements
  concern the soil within it.
- The Results and figure caption give different PERMANOVA numbers; both have significant
  omnibus treatment and depth tests and nonsignificant interactions. No pairwise causal
  direction or separately established soil-chemistry mediation is claimed.
- Sample-level richness estimates have standardized read depths. Fungal topsoil retention
  varied by arm. The original plot-adjusted uncertainty and the descriptive means
  from the deposited counts answer different questions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T164023Z-idaho-sagebrush-soil-resource-islands
  relationship: follows_up
```
