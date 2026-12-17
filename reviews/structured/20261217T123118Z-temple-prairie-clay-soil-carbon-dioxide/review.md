# Review microbial responses in Houston Black grassland clay along the Temple atmospheric CO₂ gradient

- Review: 20261217T123118Z-temple-prairie-clay-soil-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:29:00.098002Z
- Finished UTC: 2026-12-17T12:31:18.295092Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Houston Black prairie soil from locations higher along the outdoor CO₂ gradient gave higher respiration-derived active microbial biomass estimates and higher initial carbon mineralization in the laboratory. The same field gradient was associated with higher total soil CO₂ efflux in 2009.

## Scope And Provenance

Review black clay monolith exposures, postcollection measurements and total field efflux in one outdoor facility.

Selection: The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Grasslands supplies six organism assertions and the habitat identifier gold.ecosystem:4228. Its native clay grassland soil record has two parents, grassland soil and clay soil. The independently studied Houston Black prairie soil contains up to 55% clay in its upper 50 cm. Intact soil monoliths collected near Temple were planted with perennial prairie grasses and forbs. These particular monoliths supply one clay grassland soil example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 476a22a0902563ad80786736af6c337fec82d4c1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2b17b82ecc | data/habitats/terrestrial/clay_grassland_soil.yaml | generated | clay grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2b17b82ecc | The native validation passed. |

## Scientific And Domain Assessments

### Atmospheric carbon dioxide gradient and microbial biomass, carbon mineralization and field efflux in Texas prairie clay soil

evidence: supported. Targets: habitatmech:GOLD.2b17b82ecc.

Two outdoor tunnel chambers near Temple, Texas, imposed adjoining daytime CO₂ gradients from about 250 to 380 and 380 to 510 ppm. The researchers installed intact 1 × 1 × 1.5 m soil monoliths and planted a common prairie species mixture. The seasonal CO₂ treatment began in 2006. They removed 0–15 cm cores on November 9, 2009, at the end of the fourth exposure season. Each of the 20 tunnel sections contained four monoliths, two each from two soil types. For the laboratory endpoints the researchers averaged two soil samples within a section. They planned ten section means for the black clay, and Figure 4c and 4f each show nine points. Each field-flux point summarizes five monthly measurements. Monoliths, sections and dates share the same two adjoining exposure ranges at one facility. The experiment lacks independent tunnel replicates at a common CO₂ concentration. Active microbial biomass C estimated by substrate-induced respiration increased along the gradient. Figure 4c shows approximately 445 µg C per g soil at the lowest sampled black-clay exposure (about 270 ppm), and about 525 at the highest (about 515 ppm). The fitted slope was 0.42 ± 0.10 µg C per g soil per ppm CO₂, R² = 0.71, P = 0.004. Table 1 summarizes the fitted increase as about 18%. Biomass was calculated from headspace CO₂ accumulation after substrate addition to processed soil. Figure 4f shows the initial carbon mineralization rate measured on a separate portion of the collected soil. The initial rate was approximately 13 and 16 µg CO₂-C per g soil per day at about 270 and 515 ppm prior field exposure. The gradient slope was 0.018 ± 0.007 µg CO₂-C per g soil per day per ppm, R² = 0.46, P = 0.043. Table 1 reports a fitted increase of 31%. The yearlong cumulative proportion of initial soil organic C lost showed no significant exposure response in this clay. The initial rate is separate from modeled carbon pools. Figure 4i shows total CO₂ efflux through field soil collars, averaged over monthly observations from May through September 2009. Table 1 gives about 30% higher fitted efflux across the gradient, R² = 0.21 and P = 0.043 in the figure. Both roots and microorganisms contributed to field efflux. The study detected no treatment gradient in the total organic carbon concentration or in mineral-associated C for this clay. The first and last laboratory points are approximate visual readings of section means. The percentages and slopes summarize fitted regressions, and concentration varied with tunnel position. Neither microbial community composition nor the root and microbial shares of total field efflux were determined from these assays. Applying the source’s silty-clay interpretation of priming to Houston Black clay would exceed the evidence.

## Findings

### F1: Clay grassland soil lacks the Temple atmospheric gradient and microbial measurements

minor / open / confirmed; issue key: temple-prairie-clay-soil-carbon-dioxide.

Houston Black prairie soil from locations higher along the outdoor CO₂ gradient gave higher respiration-derived active microbial biomass estimates and higher initial carbon mineralization in the laboratory. The same field gradient was associated with higher total soil CO₂ efflux in 2009.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Temple field exposure and the associated biomass, initial mineralization and total field efflux measurements.

- Keep both previous graphs and their source and history entries.
- Distinguish field and laboratory measurements, observed section means and regression summaries.
- Retain tunnel replication limits and the undetected total organic carbon response.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.2b17b82ecc; Native GOLD path, six organism assertions and two parents. | supports | The GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Grasslands supplies six organism assertions and the habitat identifier gold.ecosystem:4228. Its native clay grassland soil record has two parents, grassland soil and clay soil. The independently studied Houston Black prairie soil contains up to 55% clay in its upper 50 cm. Intact soil monoliths collected near Temple were planted with perennial prairie grasses and forbs. These particular monoliths supply one clay grassland soil example. |
| E2 | https://doi.org/10.1016/j.soilbio.2015.01.012; Sections 2.1–2.3, 2.6–2.7 and 3.2; Table 1 and Figure 4i. | supports | Two outdoor tunnel chambers near Temple, Texas, imposed adjoining daytime CO₂ gradients from about 250 to 380 and 380 to 510 ppm. The researchers installed intact 1 × 1 × 1.5 m soil monoliths and planted a common prairie species mixture. The seasonal CO₂ treatment began in 2006. They removed 0–15 cm cores on November 9, 2009, at the end of the fourth exposure season. Each of the 20 tunnel sections contained four monoliths, two each from two soil types. For the laboratory endpoints the researchers averaged two soil samples within a section. They planned ten section means for the black clay, and Figure 4c and 4f each show nine points. Each field-flux point summarizes five monthly measurements. Monoliths, sections and dates share the same two adjoining exposure ranges at one facility. The experiment lacks independent tunnel replicates at a common CO₂ concentration. Figure 4i shows total CO₂ efflux through field soil collars, averaged over monthly observations from May through September 2009. Table 1 gives about 30% higher fitted efflux across the gradient, R² = 0.21 and P = 0.043 in the figure. Both roots and microorganisms contributed to field efflux. The study detected no treatment gradient in the total organic carbon concentration or in mineral-associated C for this clay. |
| E3 | https://doi.org/10.1016/j.soilbio.2015.01.012; Sections 2.4–2.5, 3.2–3.3 and Table 1; Figure 4c and 4f. | supports | Active microbial biomass C estimated by substrate-induced respiration increased along the gradient. Figure 4c shows approximately 445 µg C per g soil at the lowest sampled black-clay exposure (about 270 ppm), and about 525 at the highest (about 515 ppm). The fitted slope was 0.42 ± 0.10 µg C per g soil per ppm CO₂, R² = 0.71, P = 0.004. Table 1 summarizes the fitted increase as about 18%. Biomass was calculated from headspace CO₂ accumulation after substrate addition to processed soil. Figure 4f shows the initial carbon mineralization rate measured on a separate portion of the collected soil. The initial rate was approximately 13 and 16 µg CO₂-C per g soil per day at about 270 and 515 ppm prior field exposure. The gradient slope was 0.018 ± 0.007 µg CO₂-C per g soil per day per ppm, R² = 0.46, P = 0.043. Table 1 reports a fitted increase of 31%. The yearlong cumulative proportion of initial soil organic C lost showed no significant exposure response in this clay. The initial rate is separate from modeled carbon pools. The first and last laboratory points are approximate visual readings of section means. The percentages and slopes summarize fitted regressions, and concentration varied with tunnel position. Neither microbial community composition nor the root and microbial shares of total field efflux were determined from these assays. Applying the source’s silty-clay interpretation of priming to Houston Black clay would exceed the evidence. |
| E4 | 20261211T144145Z-clay-litter-co2-response; Original choice of the separately replicated Jin litter incubation and explicit Procter scope. | supports | The earlier Jin study tested litter additions to soil from the same Houston Black soil series in a laboratory incubation. Its scientific review explicitly reserved Procter as contextual evidence and identified the lack of independently replicated atmospheric gradients. Laewest separately recorded seasonal soil cracks. The present comparison adds the measured soil response along the Temple field exposure, with channel position and carbon dioxide exposure kept together in interpreting the results. |

## Limits And Additional Notes

- Each of the 20 tunnel sections contained four monoliths, two each from two soil types. For the laboratory endpoints the researchers averaged two soil samples within a section. They planned ten section means for the black clay, and Figure 4c and 4f each show nine points. Each field-flux point summarizes five monthly measurements. Monoliths, sections and dates share the same two adjoining exposure ranges at one facility. The experiment lacks independent tunnel replicates at a common CO₂ concentration.
- The first and last laboratory points are approximate visual readings of section means. The percentages and slopes summarize fitted regressions, and concentration varied with tunnel position. Neither microbial community composition nor the root and microbial shares of total field efflux were determined from these assays. Applying the source’s silty-clay interpretation of priming to Houston Black clay would exceed the evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T123118Z-temple-prairie-clay-soil-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review microbial responses in Houston Black grassland clay along the Temple
  atmospheric CO₂ gradient
started_at: '2026-12-17T12:29:00.098002Z'
finished_at: '2026-12-17T12:31:18.295092Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the investigator-hosted original and its field design,
    checked the nine Figure 4c and 4f section means, regression statistics, November
    sampling and monthly field observations, and compared these endpoints with the
    separate Jin soil-litter incubation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Houston Black prairie soil from locations higher along the outdoor CO₂ gradient
  gave higher respiration-derived active microbial biomass estimates and higher initial
  carbon mineralization in the laboratory. The same field gradient was associated
  with higher total soil CO₂ efflux in 2009.
source:
  git_revision: 476a22a0902563ad80786736af6c337fec82d4c1
  state: git_commit
  inputs:
  - path: curation/causal_graphs/clay_grassland_soil.yaml
    sha256: 0c7b06dc5f678ae75e0d96d7b433f3f635a2bec709104673ef26d778ec9a89ba
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/clay_grassland_soil.yaml
    sha256: ed3149e31c75ec4aed569a854275bed401303a6d93ef30457e5ee03157b11056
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
  - path: reviews/structured/20261211T144145Z-clay-litter-co2-response/review.yaml
    sha256: 5eb828067991a62081c8a3e71a33702e586e487b6244b28314accf2f1562cf07
    role: context
  - path: reviews/structured/20261216T020740Z-laewest-grassland-clay-cracks/review.yaml
    sha256: 9c0ef616db128f02e63c3c8a3f051b6150f75257564db3923d8b3521ae46e040
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.2b17b82ecc
  label: clay grassland soil
  path: data/habitats/terrestrial/clay_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Review black clay monolith exposures, postcollection measurements and
    total field efflux in one outdoor facility.
  selection: The GOLD path Environmental > Terrestrial > Soil > Clay > Grasslands
    supplies six organism assertions and the habitat identifier gold.ecosystem:4228.
    Its native clay grassland soil record has two parents, grassland soil and clay
    soil. The independently studied Houston Black prairie soil contains up to 55%
    clay in its upper 50 cm. Intact soil monoliths collected near Temple were planted
    with perennial prairie grasses and forbs. These particular monoliths supply one
    clay grassland soil example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2b17b82ecc
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.2b17b82ecc
  locator: Native GOLD path, six organism assertions and two parents.
  summary: The GOLD path Environmental > Terrestrial > Soil > Clay > Grasslands supplies
    six organism assertions and the habitat identifier gold.ecosystem:4228. Its native
    clay grassland soil record has two parents, grassland soil and clay soil. The
    independently studied Houston Black prairie soil contains up to 55% clay in its
    upper 50 cm. Intact soil monoliths collected near Temple were planted with perennial
    prairie grasses and forbs. These particular monoliths supply one clay grassland
    soil example.
  snapshot_sha256: ed3149e31c75ec4aed569a854275bed401303a6d93ef30457e5ee03157b11056
  accessed_at: '2026-12-17T12:31:18.295092Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2015.01.012
  locator: Sections 2.1–2.3, 2.6–2.7 and 3.2; Table 1 and Figure 4i.
  summary: Two outdoor tunnel chambers near Temple, Texas, imposed adjoining daytime
    CO₂ gradients from about 250 to 380 and 380 to 510 ppm. The researchers installed
    intact 1 × 1 × 1.5 m soil monoliths and planted a common prairie species mixture.
    The seasonal CO₂ treatment began in 2006. They removed 0–15 cm cores on November
    9, 2009, at the end of the fourth exposure season. Each of the 20 tunnel sections
    contained four monoliths, two each from two soil types. For the laboratory endpoints
    the researchers averaged two soil samples within a section. They planned ten section
    means for the black clay, and Figure 4c and 4f each show nine points. Each field-flux
    point summarizes five monthly measurements. Monoliths, sections and dates share
    the same two adjoining exposure ranges at one facility. The experiment lacks independent
    tunnel replicates at a common CO₂ concentration. Figure 4i shows total CO₂ efflux
    through field soil collars, averaged over monthly observations from May through
    September 2009. Table 1 gives about 30% higher fitted efflux across the gradient,
    R² = 0.21 and P = 0.043 in the figure. Both roots and microorganisms contributed
    to field efflux. The study detected no treatment gradient in the total organic
    carbon concentration or in mineral-associated C for this clay.
  snapshot_sha256: 374c18c465a38ad8bf81acad8887853a94999d23cdbc9cd5ce74b5e28fc3e2d6
  accessed_at: '2026-12-17T12:31:18.295092Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2015.01.012
  locator: Sections 2.4–2.5, 3.2–3.3 and Table 1; Figure 4c and 4f.
  summary: Active microbial biomass C estimated by substrate-induced respiration increased
    along the gradient. Figure 4c shows approximately 445 µg C per g soil at the lowest
    sampled black-clay exposure (about 270 ppm), and about 525 at the highest (about
    515 ppm). The fitted slope was 0.42 ± 0.10 µg C per g soil per ppm CO₂, R² = 0.71,
    P = 0.004. Table 1 summarizes the fitted increase as about 18%. Biomass was calculated
    from headspace CO₂ accumulation after substrate addition to processed soil. Figure
    4f shows the initial carbon mineralization rate measured on a separate portion
    of the collected soil. The initial rate was approximately 13 and 16 µg CO₂-C per
    g soil per day at about 270 and 515 ppm prior field exposure. The gradient slope
    was 0.018 ± 0.007 µg CO₂-C per g soil per day per ppm, R² = 0.46, P = 0.043. Table
    1 reports a fitted increase of 31%. The yearlong cumulative proportion of initial
    soil organic C lost showed no significant exposure response in this clay. The
    initial rate is separate from modeled carbon pools. The first and last laboratory
    points are approximate visual readings of section means. The percentages and slopes
    summarize fitted regressions, and concentration varied with tunnel position. Neither
    microbial community composition nor the root and microbial shares of total field
    efflux were determined from these assays. Applying the source’s silty-clay interpretation
    of priming to Houston Black clay would exceed the evidence.
  snapshot_sha256: 3b52471b872f27d8ab161ae562c48889f0198bb2b0a3869358eef80664d88062
  accessed_at: '2026-12-17T12:31:18.295092Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261211T144145Z-clay-litter-co2-response
  locator: Original choice of the separately replicated Jin litter incubation and
    explicit Procter scope.
  summary: The earlier Jin study tested litter additions to soil from the same Houston
    Black soil series in a laboratory incubation. Its scientific review explicitly
    reserved Procter as contextual evidence and identified the lack of independently
    replicated atmospheric gradients. Laewest separately recorded seasonal soil cracks.
    The present comparison adds the measured soil response along the Temple field
    exposure, with channel position and carbon dioxide exposure kept together in interpreting
    the results.
  snapshot_sha256: 5eb828067991a62081c8a3e71a33702e586e487b6244b28314accf2f1562cf07
  accessed_at: '2026-12-17T12:31:18.295092Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/temple-prairie-clay-soil-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/temple-prairie-clay-soil-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/temple-prairie-clay-soil-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Atmospheric carbon dioxide gradient and microbial biomass, carbon mineralization
    and field efflux in Texas prairie clay soil
  outcome: supported
  summary: Two outdoor tunnel chambers near Temple, Texas, imposed adjoining daytime
    CO₂ gradients from about 250 to 380 and 380 to 510 ppm. The researchers installed
    intact 1 × 1 × 1.5 m soil monoliths and planted a common prairie species mixture.
    The seasonal CO₂ treatment began in 2006. They removed 0–15 cm cores on November
    9, 2009, at the end of the fourth exposure season. Each of the 20 tunnel sections
    contained four monoliths, two each from two soil types. For the laboratory endpoints
    the researchers averaged two soil samples within a section. They planned ten section
    means for the black clay, and Figure 4c and 4f each show nine points. Each field-flux
    point summarizes five monthly measurements. Monoliths, sections and dates share
    the same two adjoining exposure ranges at one facility. The experiment lacks independent
    tunnel replicates at a common CO₂ concentration. Active microbial biomass C estimated
    by substrate-induced respiration increased along the gradient. Figure 4c shows
    approximately 445 µg C per g soil at the lowest sampled black-clay exposure (about
    270 ppm), and about 525 at the highest (about 515 ppm). The fitted slope was 0.42
    ± 0.10 µg C per g soil per ppm CO₂, R² = 0.71, P = 0.004. Table 1 summarizes the
    fitted increase as about 18%. Biomass was calculated from headspace CO₂ accumulation
    after substrate addition to processed soil. Figure 4f shows the initial carbon
    mineralization rate measured on a separate portion of the collected soil. The
    initial rate was approximately 13 and 16 µg CO₂-C per g soil per day at about
    270 and 515 ppm prior field exposure. The gradient slope was 0.018 ± 0.007 µg
    CO₂-C per g soil per day per ppm, R² = 0.46, P = 0.043. Table 1 reports a fitted
    increase of 31%. The yearlong cumulative proportion of initial soil organic C
    lost showed no significant exposure response in this clay. The initial rate is
    separate from modeled carbon pools. Figure 4i shows total CO₂ efflux through field
    soil collars, averaged over monthly observations from May through September 2009.
    Table 1 gives about 30% higher fitted efflux across the gradient, R² = 0.21 and
    P = 0.043 in the figure. Both roots and microorganisms contributed to field efflux.
    The study detected no treatment gradient in the total organic carbon concentration
    or in mineral-associated C for this clay. The first and last laboratory points
    are approximate visual readings of section means. The percentages and slopes summarize
    fitted regressions, and concentration varied with tunnel position. Neither microbial
    community composition nor the root and microbial shares of total field efflux
    were determined from these assays. Applying the source’s silty-clay interpretation
    of priming to Houston Black clay would exceed the evidence.
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: temple-prairie-clay-soil-carbon-dioxide
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Clay grassland soil lacks the Temple atmospheric gradient and microbial measurements
  description: Houston Black prairie soil from locations higher along the outdoor
    CO₂ gradient gave higher respiration-derived active microbial biomass estimates
    and higher initial carbon mineralization in the laboratory. The same field gradient
    was associated with higher total soil CO₂ efflux in 2009.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Temple field exposure and the associated biomass, initial mineralization
    and total field efflux measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep both previous graphs and their source and history entries.
  - Distinguish field and laboratory measurements, observed section means and regression
    summaries.
  - Retain tunnel replication limits and the undetected total organic carbon response.
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- Each of the 20 tunnel sections contained four monoliths, two each from two soil
  types. For the laboratory endpoints the researchers averaged two soil samples within
  a section. They planned ten section means for the black clay, and Figure 4c and
  4f each show nine points. Each field-flux point summarizes five monthly measurements.
  Monoliths, sections and dates share the same two adjoining exposure ranges at one
  facility. The experiment lacks independent tunnel replicates at a common CO₂ concentration.
- The first and last laboratory points are approximate visual readings of section
  means. The percentages and slopes summarize fitted regressions, and concentration
  varied with tunnel position. Neither microbial community composition nor the root
  and microbial shares of total field efflux were determined from these assays. Applying
  the source’s silty-clay interpretation of priming to Houston Black clay would exceed
  the evidence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T020740Z-laewest-grassland-clay-cracks
  relationship: The earlier Jin study tested litter additions to soil from the same
    Houston Black soil series in a laboratory incubation. Its scientific review explicitly
    reserved Procter as contextual evidence and identified the lack of independently
    replicated atmospheric gradients. Laewest separately recorded seasonal soil cracks.
    The present comparison adds the measured soil response along the Temple field
    exposure, with channel position and carbon dioxide exposure kept together in interpreting
    the results.
```
