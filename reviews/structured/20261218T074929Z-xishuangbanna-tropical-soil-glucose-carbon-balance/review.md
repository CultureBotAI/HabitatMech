# Review the endpoint of the Xishuangbanna tropical-soil carbon-balance comparison

- Review: 20261218T074929Z-xishuangbanna-tropical-soil-glucose-carbon-balance
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:47:31.477055Z
- Finished UTC: 2026-12-18T07:49:29.227143Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 1g gives final net carbon balances of approximately +8.8, +11.1 and +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated extra loss of native soil C from the amount of added glucose C remaining after respiratory loss. The Results report a greater final balance for weekly versus single additions. This is a calculated 170-day balance; its positive sign does not measure the persistence of the remaining carbon. Figure 3a shows approximately 5.7, 7.6, 4.1 and 3.3 mg dissolved organic C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The measured C was in unfumigated soil extracts. Within tropical soil the Tukey letters are ab, a, b and b, respectively. Thus the weekly and single arms differ at P &lt; 0.05. The control shares a letter with each of the other arms.

## Scope And Provenance

Qiao et al. studied surface mineral soil from the Xishuangbanna tropical rainforest in Yunnan, China. They collected the upper 10 cm in July 2009 after removing surface litter. The separate Ailaoshan forest supplied the subtropical arm of the same study.

Selection: Qiao et al. studied surface mineral soil from the Xishuangbanna tropical rainforest in Yunnan, China. They collected the upper 10 cm in July 2009 after removing surface litter. The separate Ailaoshan forest supplied the subtropical arm of the same study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 87e31cdc3961a863fd7788452f0d156bf1e61797.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005778 | The native validation passed. |
| overlay | passed | True | ENVO:00005778 | The native validation passed. |
| strict | passed | True | ENVO:00005778 | The native validation passed. |

## Scientific And Domain Assessments

### Source-partitioned respiratory losses, calculated 170-day balances and extracted C pools

graph: concern. Targets: ENVO:00005778.

Figure 1e shows day-170 estimated cumulative priming of approximately +5.6, +0.4 and −0.5 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly glucose additions, respectively (means ± SE, four bottles per regimen). The calculation subtracts isotope-estimated glucose-derived CO₂ and the unamended control CO₂ from treatment CO₂. The authors report greater priming under the single addition, and similar priming under monthly and weekly additions. The negative weekly mean alone does not establish a difference from zero. At day 170 the monthly regimen released 43.1% of the added glucose carbon as CO₂. The one-off and weekly means were approximately 29% and 28% in Fig. 1c, respectively. The Results report a higher terminal fraction for monthly than for either other regimen (Tukey HSD, P &lt; 0.05). Added glucose carbon is the denominator. Glucose-derived CO₂ was estimated from measured CO₂ and its carbon-isotope ratio. Figure 1g gives final net carbon balances of approximately +8.8, +11.1 and +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated extra loss of native soil C from the amount of added glucose C remaining after respiratory loss. The Results report a greater final balance for weekly versus single additions. This is a calculated 170-day balance; its positive sign does not measure the persistence of the remaining carbon.

## Findings

### F1: The net carbon balance edge targets the incubation assay and two other quantitative outcomes are modeled as community processes

minor / open / confirmed; issue key: xishuangbanna-tropical-soil-glucose-carbon-balance.

Figure 1g gives final net carbon balances of approximately +8.8, +11.1 and +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated extra loss of native soil C from the amount of added glucose C remaining after respiratory loss. The Results report a greater final balance for weekly versus single additions. This is a calculated 170-day balance; its positive sign does not measure the persistence of the remaining carbon. Figure 3a shows approximately 5.7, 7.6, 4.1 and 3.3 mg dissolved organic C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The measured C was in unfumigated soil extracts. Within tropical soil the Tukey letters are ab, a, b and b, respectively. Thus the weekly and single arms differ at P &lt; 0.05. The control shares a letter with each of the other arms. Figure 3b shows approximately 2.2, 2.6, 2.0 and 3.7 mg microbial biomass C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The investigators divided the fumigated-minus-unfumigated extractable C difference by 0.45. The weekly arm has letter a and the three other tropical arms letter b (Tukey HSD, P &lt; 0.05). The bars estimate total microbial biomass C in each treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Point the weekly-versus-single comparison to the numeric carbon-balance endpoint, classify the isotope-partitioned outcomes by their measured or calculated quantities, and include the independent terminal soil-extract comparisons.

- Reconcile all three day-170 curves and distinguish glucose-C, initial SOC and cumulative net-carbon denominators.
- Check within-tropical-soil letters, null control contrast for extractable C and bottle replication.
- Preserve the existing Luquillo and Gigante studies and the reviewed PREGO source identity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | PMID:24293210; Methods, advanced-publication pp. 3–4, soils, experimental design and calculations | supports | Qiao et al. studied surface mineral soil from the Xishuangbanna tropical rainforest in Yunnan, China. They collected the upper 10 cm in July 2009 after removing surface litter. The separate Ailaoshan forest supplied the subtropical arm of the same study. The investigators incubated portions of prepared tropical soil for 170 days at 20 °C. The three glucose regimens supplied the same total glucose carbon, 2% of initial soil organic carbon (SOC), once at the start, in six monthly additions or in 24 weekly additions. Water-only controls were included. Four laboratory bottles per treatment supplied each mean. The study does not specify four independent field plots. Pulse size and timing varied together. |
| E2 | PMID:24293210; Fig. 1c and 1e, p. 6, caption p. 7; Results pp. 5–6, tropical soil | supports | At day 170 the monthly regimen released 43.1% of the added glucose carbon as CO₂. The one-off and weekly means were approximately 29% and 28% in Fig. 1c, respectively. The Results report a higher terminal fraction for monthly than for either other regimen (Tukey HSD, P &lt; 0.05). Added glucose carbon is the denominator. Glucose-derived CO₂ was estimated from measured CO₂ and its carbon-isotope ratio. Figure 1e shows day-170 estimated cumulative priming of approximately +5.6, +0.4 and −0.5 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly glucose additions, respectively (means ± SE, four bottles per regimen). The calculation subtracts isotope-estimated glucose-derived CO₂ and the unamended control CO₂ from treatment CO₂. The authors report greater priming under the single addition, and similar priming under monthly and weekly additions. The negative weekly mean alone does not establish a difference from zero. |
| E3 | PMID:24293210; Fig. 1g, p. 6; net-C-balance Methods and Results, pp. 4 and 7 | supports | Figure 1g gives final net carbon balances of approximately +8.8, +11.1 and +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated extra loss of native soil C from the amount of added glucose C remaining after respiratory loss. The Results report a greater final balance for weekly versus single additions. This is a calculated 170-day balance; its positive sign does not measure the persistence of the remaining carbon. |
| E4 | PMID:24293210; Fig. 3a and 3b, p. 8, treatment letters for tropical soil and Methods pp. 4–5 | supports | Figure 3a shows approximately 5.7, 7.6, 4.1 and 3.3 mg dissolved organic C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The measured C was in unfumigated soil extracts. Within tropical soil the Tukey letters are ab, a, b and b, respectively. Thus the weekly and single arms differ at P &lt; 0.05. The control shares a letter with each of the other arms. Figure 3b shows approximately 2.2, 2.6, 2.0 and 3.7 mg microbial biomass C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The investigators divided the fumigated-minus-unfumigated extractable C difference by 0.45. The weekly arm has letter a and the three other tropical arms letter b (Tukey HSD, P &lt; 0.05). The bars estimate total microbial biomass C in each treatment. |

## Limits And Additional Notes

- All carbon balances and isotope source estimates apply to the incubated topsoil. The organic carbon and microbial biomass concentrations in Figure 3 use SOC mass as their denominator. They measure different quantities from the fraction of added glucose respired.
- The investigators incubated portions of prepared tropical soil for 170 days at 20 °C. The three glucose regimens supplied the same total glucose carbon, 2% of initial soil organic carbon (SOC), once at the start, in six monthly additions or in 24 weekly additions. Water-only controls were included. Four laboratory bottles per treatment supplied each mean. The study does not specify four independent field plots. Pulse size and timing varied together.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T074929Z-xishuangbanna-tropical-soil-glucose-carbon-balance
kind: record
repository: CultureBotAI/HabitatMech
title: Review the endpoint of the Xishuangbanna tropical-soil carbon-balance comparison
started_at: '2026-12-18T07:47:31.477055Z'
finished_at: '2026-12-18T07:49:29.227143Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently inspected the original tropical-soil
    panels, numerical denominators, terminal means, treatment letters, and field and
    laboratory replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 1g gives final net carbon balances of approximately +8.8, +11.1 and
  +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively
  (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated
  extra loss of native soil C from the amount of added glucose C remaining after respiratory
  loss. The Results report a greater final balance for weekly versus single additions.
  This is a calculated 170-day balance; its positive sign does not measure the persistence
  of the remaining carbon. Figure 3a shows approximately 5.7, 7.6, 4.1 and 3.3 mg
  dissolved organic C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms
  at 170 days (means ± SE, four bottles per arm). The measured C was in unfumigated
  soil extracts. Within tropical soil the Tukey letters are ab, a, b and b, respectively.
  Thus the weekly and single arms differ at P < 0.05. The control shares a letter
  with each of the other arms.
source:
  git_revision: 87e31cdc3961a863fd7788452f0d156bf1e61797
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tropical_soil.yaml
    sha256: 8f085479d8a011d0f3ab953d04cb732bb2b56fb4e6278edc86ee2b08186f5e56
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: e68d9a6121bf8fcb605305ed49368020ca4283b9e45fea7283536234552d7714
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml
    sha256: 3aa3c5514474a46a6ca78329f8061007eb476d7c9f11b391f143abb74395ed65
    role: context
  - path: reviews/structured/20261217T115505Z-gigante-tropical-soil-phosphorus-and-phosphatase/review.yaml
    sha256: 35db2216cb02b15a89cb6a4b3b8175301666114f473e8b55b195f9e300eea983
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005778
  label: tropical soil
  path: data/habitats/terrestrial/tropical_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
scope:
  description: Qiao et al. studied surface mineral soil from the Xishuangbanna tropical
    rainforest in Yunnan, China. They collected the upper 10 cm in July 2009 after
    removing surface litter. The separate Ailaoshan forest supplied the subtropical
    arm of the same study.
  selection: Qiao et al. studied surface mineral soil from the Xishuangbanna tropical
    rainforest in Yunnan, China. They collected the upper 10 cm in July 2009 after
    removing surface litter. The separate Ailaoshan forest supplied the subtropical
    arm of the same study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005778
evidence:
- evidence_id: E1
  kind: primary_source
  reference: PMID:24293210
  locator: Methods, advanced-publication pp. 3–4, soils, experimental design and calculations
  summary: Qiao et al. studied surface mineral soil from the Xishuangbanna tropical
    rainforest in Yunnan, China. They collected the upper 10 cm in July 2009 after
    removing surface litter. The separate Ailaoshan forest supplied the subtropical
    arm of the same study. The investigators incubated portions of prepared tropical
    soil for 170 days at 20 °C. The three glucose regimens supplied the same total
    glucose carbon, 2% of initial soil organic carbon (SOC), once at the start, in
    six monthly additions or in 24 weekly additions. Water-only controls were included.
    Four laboratory bottles per treatment supplied each mean. The study does not specify
    four independent field plots. Pulse size and timing varied together.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-18T07:49:29.227143Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:24293210
  locator: Fig. 1c and 1e, p. 6, caption p. 7; Results pp. 5–6, tropical soil
  summary: At day 170 the monthly regimen released 43.1% of the added glucose carbon
    as CO₂. The one-off and weekly means were approximately 29% and 28% in Fig. 1c,
    respectively. The Results report a higher terminal fraction for monthly than for
    either other regimen (Tukey HSD, P < 0.05). Added glucose carbon is the denominator.
    Glucose-derived CO₂ was estimated from measured CO₂ and its carbon-isotope ratio.
    Figure 1e shows day-170 estimated cumulative priming of approximately +5.6, +0.4
    and −0.5 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly glucose additions,
    respectively (means ± SE, four bottles per regimen). The calculation subtracts
    isotope-estimated glucose-derived CO₂ and the unamended control CO₂ from treatment
    CO₂. The authors report greater priming under the single addition, and similar
    priming under monthly and weekly additions. The negative weekly mean alone does
    not establish a difference from zero.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-18T07:49:29.227143Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:24293210
  locator: Fig. 1g, p. 6; net-C-balance Methods and Results, pp. 4 and 7
  summary: Figure 1g gives final net carbon balances of approximately +8.8, +11.1
    and +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively
    (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated
    extra loss of native soil C from the amount of added glucose C remaining after
    respiratory loss. The Results report a greater final balance for weekly versus
    single additions. This is a calculated 170-day balance; its positive sign does
    not measure the persistence of the remaining carbon.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-18T07:49:29.227143Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:24293210
  locator: Fig. 3a and 3b, p. 8, treatment letters for tropical soil and Methods pp.
    4–5
  summary: Figure 3a shows approximately 5.7, 7.6, 4.1 and 3.3 mg dissolved organic
    C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms at 170 days (means
    ± SE, four bottles per arm). The measured C was in unfumigated soil extracts.
    Within tropical soil the Tukey letters are ab, a, b and b, respectively. Thus
    the weekly and single arms differ at P < 0.05. The control shares a letter with
    each of the other arms. Figure 3b shows approximately 2.2, 2.6, 2.0 and 3.7 mg
    microbial biomass C g⁻¹ SOC in the water-only, one-off, monthly and weekly arms
    at 170 days (means ± SE, four bottles per arm). The investigators divided the
    fumigated-minus-unfumigated extractable C difference by 0.45. The weekly arm has
    letter a and the three other tropical arms letter b (Tukey HSD, P < 0.05). The
    bars estimate total microbial biomass C in each treatment.
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  accessed_at: '2026-12-18T07:49:29.227143Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/xishuangbanna-tropical-soil-glucose-carbon-balance/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/xishuangbanna-tropical-soil-glucose-carbon-balance/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/xishuangbanna-tropical-soil-glucose-carbon-balance/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Source-partitioned respiratory losses, calculated 170-day balances and extracted
    C pools
  outcome: concern
  summary: Figure 1e shows day-170 estimated cumulative priming of approximately +5.6,
    +0.4 and −0.5 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly glucose
    additions, respectively (means ± SE, four bottles per regimen). The calculation
    subtracts isotope-estimated glucose-derived CO₂ and the unamended control CO₂
    from treatment CO₂. The authors report greater priming under the single addition,
    and similar priming under monthly and weekly additions. The negative weekly mean
    alone does not establish a difference from zero. At day 170 the monthly regimen
    released 43.1% of the added glucose carbon as CO₂. The one-off and weekly means
    were approximately 29% and 28% in Fig. 1c, respectively. The Results report a
    higher terminal fraction for monthly than for either other regimen (Tukey HSD,
    P < 0.05). Added glucose carbon is the denominator. Glucose-derived CO₂ was estimated
    from measured CO₂ and its carbon-isotope ratio. Figure 1g gives final net carbon
    balances of approximately +8.8, +11.1 and +15.1 mg C g⁻¹ initial SOC for one,
    six monthly and 24 weekly additions, respectively (means ± SE, four bottles per
    regimen). The authors subtracted the isotope-estimated extra loss of native soil
    C from the amount of added glucose C remaining after respiratory loss. The Results
    report a greater final balance for weekly versus single additions. This is a calculated
    170-day balance; its positive sign does not measure the persistence of the remaining
    carbon.
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: xishuangbanna-tropical-soil-glucose-carbon-balance
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The net carbon balance edge targets the incubation assay and two other quantitative
    outcomes are modeled as community processes
  description: Figure 1g gives final net carbon balances of approximately +8.8, +11.1
    and +15.1 mg C g⁻¹ initial SOC for one, six monthly and 24 weekly additions, respectively
    (means ± SE, four bottles per regimen). The authors subtracted the isotope-estimated
    extra loss of native soil C from the amount of added glucose C remaining after
    respiratory loss. The Results report a greater final balance for weekly versus
    single additions. This is a calculated 170-day balance; its positive sign does
    not measure the persistence of the remaining carbon. Figure 3a shows approximately
    5.7, 7.6, 4.1 and 3.3 mg dissolved organic C g⁻¹ SOC in the water-only, one-off,
    monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The measured
    C was in unfumigated soil extracts. Within tropical soil the Tukey letters are
    ab, a, b and b, respectively. Thus the weekly and single arms differ at P < 0.05.
    The control shares a letter with each of the other arms. Figure 3b shows approximately
    2.2, 2.6, 2.0 and 3.7 mg microbial biomass C g⁻¹ SOC in the water-only, one-off,
    monthly and weekly arms at 170 days (means ± SE, four bottles per arm). The investigators
    divided the fumigated-minus-unfumigated extractable C difference by 0.45. The
    weekly arm has letter a and the three other tropical arms letter b (Tukey HSD,
    P < 0.05). The bars estimate total microbial biomass C in each treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Point the weekly-versus-single comparison to the numeric carbon-balance
    endpoint, classify the isotope-partitioned outcomes by their measured or calculated
    quantities, and include the independent terminal soil-extract comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Reconcile all three day-170 curves and distinguish glucose-C, initial SOC and
    cumulative net-carbon denominators.
  - Check within-tropical-soil letters, null control contrast for extractable C and
    bottle replication.
  - Preserve the existing Luquillo and Gigante studies and the reviewed PREGO source
    identity.
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
limitations:
- All carbon balances and isotope source estimates apply to the incubated topsoil.
  The organic carbon and microbial biomass concentrations in Figure 3 use SOC mass
  as their denominator. They measure different quantities from the fraction of added
  glucose respired.
- The investigators incubated portions of prepared tropical soil for 170 days at 20
  °C. The three glucose regimens supplied the same total glucose carbon, 2% of initial
  soil organic carbon (SOC), once at the start, in six monthly additions or in 24
  weekly additions. Water-only controls were included. Four laboratory bottles per
  treatment supplied each mean. The study does not specify four independent field
  plots. Pulse size and timing varied together.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T221647Z-assay-node-types-nine-scoped-proposals
  relationship: Revisits the numerical balance formerly represented through its assay
    and checks that outcome against the original data.
```
