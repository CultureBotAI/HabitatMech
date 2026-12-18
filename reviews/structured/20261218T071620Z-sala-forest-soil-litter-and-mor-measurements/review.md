# Review measured litter and organic-soil responses to root trenching near Sala

- Review: 20261218T071620Z-sala-forest-soil-litter-and-mor-measurements
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:13:41.249064Z
- Finished UTC: 2026-12-18T07:16:20.641256Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 4a shows mean mass lost from the original dried brown pine needles. At four months the control and trenched means were approximately 27% and 30% of initial mass. At 16 months they were approximately 59% and 63%. Two bags per plot were harvested at each time. The plotted errors are SE over eight plots per group except the 16-month controls (six plots). The reported 11% increase is a relative treatment contrast across harvests. Table 4 gives P = 0.007 for trenching, P &lt; 0.0001 for incubation time and P = 0.53 for the interaction. The four-year Results report 3.0 ± 0.3 kg organic matter m⁻² in the mor of trenched plots and 3.8 ± 0.4 kg m⁻² in controls (P = 0.1). This is bulk organic matter assessed by loss on ignition. The Results give the spread without defining its statistic for this comparison. The field data did not resolve a trenching effect on this stock.

## Scope And Provenance

At one mixed pine and spruce forest near Sala in Sweden, the investigators compared eight trenched plots and eight controls in one hectare. Four soil cores per plot were collected at each visit, one and four years after the October 2009 intervention. Material was composited by layer within each plot and year.

Selection: The frozen forest soil owner includes GOLD forest-soil members, an environmental parameter row, and Madin and PREGO forest-soil rows. The organic horizon of the Swedish forest podzol is a single directly sampled example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4e21c048bef1df568c4c447f9f053efaf9cf1f89.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002261 | data/habitats/terrestrial/forest_soil.yaml | generated | forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002261 | The native validation passed. |
| overlay | passed | True | ENVO:00002261 | The native validation passed. |
| strict | passed | True | ENVO:00002261 | The native validation passed. |

## Scientific And Domain Assessments

### Introduced needle mass and isotope composition, native organic profile measurements and four-year mor stock

graph: concern. Targets: ENVO:00002261.

Figure 3i shows the depth profile of natural δ¹⁵N of native soil material sampled one year after trenching. The authors pooled both arms in this panel (n = 16). Mean values range from about −5‰ in needle and moss litter to about −0.2‰ in lower humus. Table 3 gives P &lt; 0.0001 for layer, P = 0.59 for treatment and P = 0.13 for their interaction. The profile and the bagged-needle isotope measurements concern different materials and collection dates. The authors report 62% lower ergosterol in the mor after four years and no detected first-year treatment response. In Figure 3h the four-year lower-humus means are approximately 32 and 10 µg ergosterol per g organic matter for control and trenched plots. The figure shows mean ± SE from three to eight plots per layer and arm. Ergosterol concentration served as a fungal biomass proxy.

## Findings

### F1: Four measured quantities are typed as processes or environmental factors and the stock and native isotope comparisons are absent

minor / open / confirmed; issue key: sala-forest-soil-litter-and-mor-measurements.

The litter mass, isotope ratio, peroxidase potential activity and ergosterol concentration each have a measured denominator. The study directly compared mor organic matter stocks at four years and measured a distinct native isotope profile at one year. Distinguishing these endpoints bounds the interpretation of faster litter mass loss.

## Recommended Actions And Acceptance Checks

### ACT1

Type the four litter and soil outcomes as measured environmental parameters. Record both litter harvests, the separate four-year stock comparison and the one-year soil isotope profile.

- Verify measured dry mass, isotope reference, sampling dates and denominators.
- Verify stock units and P = 0.1 separately from the mass and isotope treatment tests.
- Preserve the original comparison groups, earlier studies and curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | PMID:29880913; Methods, Field experiment and Litter decomposition assay; Results, four-year organic stocks | supports | At one mixed pine and spruce forest near Sala in Sweden, the investigators compared eight trenched plots and eight controls in one hectare. Four soil cores per plot were collected at each visit, one and four years after the October 2009 intervention. Material was composited by layer within each plot and year. The four-year Results report 3.0 ± 0.3 kg organic matter m⁻² in the mor of trenched plots and 3.8 ± 0.4 kg m⁻² in controls (P = 0.1). This is bulk organic matter assessed by loss on ignition. The Results give the spread without defining its statistic for this comparison. The field data did not resolve a trenching effect on this stock. |
| E2 | PMID:29880913; Figure 4a and 4b, control and trenched litter bags at four and 16 months | supports | Figure 4a shows mean mass lost from the original dried brown pine needles. At four months the control and trenched means were approximately 27% and 30% of initial mass. At 16 months they were approximately 59% and 63%. Two bags per plot were harvested at each time. The plotted errors are SE over eight plots per group except the 16-month controls (six plots). The reported 11% increase is a relative treatment contrast across harvests. Table 4 gives P = 0.007 for trenching, P &lt; 0.0001 for incubation time and P = 0.53 for the interaction. Figure 4b gives the natural δ¹⁵N of the remaining needles relative to atmospheric nitrogen. The approximate control and trenched means were −5.6 and −4.4‰ at four months and −5.35 and −4.25‰ at 16 months. Table 4 gives P &lt; 0.0001 for trenching, P = 0.13 for time and P = 0.75 for their interaction. The published difference across harvests was 1.2‰. The source of the nitrogen in the needles was unresolved. |
| E3 | PMID:29880913; Figure 3f, g, h and i, potential peroxidase activity, ergosterol and native profile isotope ratio | supports | Figure 3f gives the four-year potential manganese-dependent peroxidase activity per gram of organic matter per second in extracts. In lower humus the control and trenched means were approximately 1.4 and 0.04 nmol g⁻¹ s⁻¹. The authors report 91% lower activity in the mor overall. Table 3 gives P &lt; 0.0001 for treatment and P = 0.003 for the treatment-by-layer interaction. The figure uses means ± SE from seven to eight plots per point. The treatment test spans the full profile. The authors report 62% lower ergosterol in the mor after four years and no detected first-year treatment response. In Figure 3h the four-year lower-humus means are approximately 32 and 10 µg ergosterol per g organic matter for control and trenched plots. The figure shows mean ± SE from three to eight plots per layer and arm. Ergosterol concentration served as a fungal biomass proxy. Figure 3i shows the depth profile of natural δ¹⁵N of native soil material sampled one year after trenching. The authors pooled both arms in this panel (n = 16). Mean values range from about −5‰ in needle and moss litter to about −0.2‰ in lower humus. Table 3 gives P &lt; 0.0001 for layer, P = 0.59 for treatment and P = 0.13 for their interaction. The profile and the bagged-needle isotope measurements concern different materials and collection dates. |
| E4 | PMID:29880913; Table 3, separation of trenching and layer effects; Table 4, trenching and harvest effects | supports | Figure 4b gives the natural δ¹⁵N of the remaining needles relative to atmospheric nitrogen. The approximate control and trenched means were −5.6 and −4.4‰ at four months and −5.35 and −4.25‰ at 16 months. Table 4 gives P &lt; 0.0001 for trenching, P = 0.13 for time and P = 0.75 for their interaction. The published difference across harvests was 1.2‰. The source of the nitrogen in the needles was unresolved. Figure 3i shows the depth profile of natural δ¹⁵N of native soil material sampled one year after trenching. The authors pooled both arms in this panel (n = 16). Mean values range from about −5‰ in needle and moss litter to about −0.2‰ in lower humus. Table 3 gives P &lt; 0.0001 for layer, P = 0.59 for treatment and P = 0.13 for their interaction. The profile and the bagged-needle isotope measurements concern different materials and collection dates. |

## Limits And Additional Notes

- Field inference is confined to a single stand. Root trenching disrupted several belowground connections. The measurements alone do not assign a fungal producer to an enzyme, an origin to needle nitrogen, or a field carbon loss to the change in activity.
- Both soil owners represent the same Swedish field experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T071620Z-sala-forest-soil-litter-and-mor-measurements
kind: record
repository: CultureBotAI/HabitatMech
title: Review measured litter and organic-soil responses to root trenching near Sala
started_at: '2026-12-18T07:13:41.249064Z'
finished_at: '2026-12-18T07:16:20.641256Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the registered article and inspected both original figures.
    A second reader independently checked the litter means, times, Table 4 tests and
    sampling units against the article, and corroborated the four-year stock result.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 4a shows mean mass lost from the original dried brown pine needles.
  At four months the control and trenched means were approximately 27% and 30% of
  initial mass. At 16 months they were approximately 59% and 63%. Two bags per plot
  were harvested at each time. The plotted errors are SE over eight plots per group
  except the 16-month controls (six plots). The reported 11% increase is a relative
  treatment contrast across harvests. Table 4 gives P = 0.007 for trenching, P < 0.0001
  for incubation time and P = 0.53 for the interaction. The four-year Results report
  3.0 ± 0.3 kg organic matter m⁻² in the mor of trenched plots and 3.8 ± 0.4 kg m⁻²
  in controls (P = 0.1). This is bulk organic matter assessed by loss on ignition.
  The Results give the spread without defining its statistic for this comparison.
  The field data did not resolve a trenching effect on this stock.
source:
  git_revision: 4e21c048bef1df568c4c447f9f053efaf9cf1f89
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil.yaml
    sha256: 09719638f70dbfa63eb79f1b46d466c3017250117cedcf387093775aa9c63c53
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
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: afcb78bb45e96561aa588357b5388ac1b465e6cc2f70979a2266de32225d3b7f
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261210T132308Z-forest-soil-causal-audit/review.yaml
    sha256: 7eff3e4bdc5f919324d6546386a772cc4e75ec5c9aa73110e9b3a33decd0f0c9
    role: context
  - path: reviews/structured/20261218T012053Z-prospect-hill-forest-floor-carbon-stock-measurement/review.yaml
    sha256: ecbbf0ce2e314356e63a316a1cce081fa6d0598c22f555fb58d4a2b3e5d613dd
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002261
  label: forest soil
  path: data/habitats/terrestrial/forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
scope:
  description: At one mixed pine and spruce forest near Sala in Sweden, the investigators
    compared eight trenched plots and eight controls in one hectare. Four soil cores
    per plot were collected at each visit, one and four years after the October 2009
    intervention. Material was composited by layer within each plot and year.
  selection: The frozen forest soil owner includes GOLD forest-soil members, an environmental
    parameter row, and Madin and PREGO forest-soil rows. The organic horizon of the
    Swedish forest podzol is a single directly sampled example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002261
evidence:
- evidence_id: E1
  kind: primary_source
  reference: PMID:29880913
  locator: Methods, Field experiment and Litter decomposition assay; Results, four-year
    organic stocks
  summary: At one mixed pine and spruce forest near Sala in Sweden, the investigators
    compared eight trenched plots and eight controls in one hectare. Four soil cores
    per plot were collected at each visit, one and four years after the October 2009
    intervention. Material was composited by layer within each plot and year. The
    four-year Results report 3.0 ± 0.3 kg organic matter m⁻² in the mor of trenched
    plots and 3.8 ± 0.4 kg m⁻² in controls (P = 0.1). This is bulk organic matter
    assessed by loss on ignition. The Results give the spread without defining its
    statistic for this comparison. The field data did not resolve a trenching effect
    on this stock.
  snapshot_sha256: 5e363442e65c88bc07ae827601b0cf0de631a00f9a5714147b17f4e25984c2c0
  accessed_at: '2026-12-18T07:16:20.641256Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:29880913
  locator: Figure 4a and 4b, control and trenched litter bags at four and 16 months
  summary: Figure 4a shows mean mass lost from the original dried brown pine needles.
    At four months the control and trenched means were approximately 27% and 30% of
    initial mass. At 16 months they were approximately 59% and 63%. Two bags per plot
    were harvested at each time. The plotted errors are SE over eight plots per group
    except the 16-month controls (six plots). The reported 11% increase is a relative
    treatment contrast across harvests. Table 4 gives P = 0.007 for trenching, P <
    0.0001 for incubation time and P = 0.53 for the interaction. Figure 4b gives the
    natural δ¹⁵N of the remaining needles relative to atmospheric nitrogen. The approximate
    control and trenched means were −5.6 and −4.4‰ at four months and −5.35 and −4.25‰
    at 16 months. Table 4 gives P < 0.0001 for trenching, P = 0.13 for time and P
    = 0.75 for their interaction. The published difference across harvests was 1.2‰.
    The source of the nitrogen in the needles was unresolved.
  snapshot_sha256: 63c78d40bc303025cb2ed1671769b5f71178d3701b2cf33f8cdd7365a950ce06
  accessed_at: '2026-12-18T07:16:20.641256Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:29880913
  locator: Figure 3f, g, h and i, potential peroxidase activity, ergosterol and native
    profile isotope ratio
  summary: Figure 3f gives the four-year potential manganese-dependent peroxidase
    activity per gram of organic matter per second in extracts. In lower humus the
    control and trenched means were approximately 1.4 and 0.04 nmol g⁻¹ s⁻¹. The authors
    report 91% lower activity in the mor overall. Table 3 gives P < 0.0001 for treatment
    and P = 0.003 for the treatment-by-layer interaction. The figure uses means ±
    SE from seven to eight plots per point. The treatment test spans the full profile.
    The authors report 62% lower ergosterol in the mor after four years and no detected
    first-year treatment response. In Figure 3h the four-year lower-humus means are
    approximately 32 and 10 µg ergosterol per g organic matter for control and trenched
    plots. The figure shows mean ± SE from three to eight plots per layer and arm.
    Ergosterol concentration served as a fungal biomass proxy. Figure 3i shows the
    depth profile of natural δ¹⁵N of native soil material sampled one year after trenching.
    The authors pooled both arms in this panel (n = 16). Mean values range from about
    −5‰ in needle and moss litter to about −0.2‰ in lower humus. Table 3 gives P <
    0.0001 for layer, P = 0.59 for treatment and P = 0.13 for their interaction. The
    profile and the bagged-needle isotope measurements concern different materials
    and collection dates.
  snapshot_sha256: 34c5b0f1d31c910a5629890ef372c9e292f80cc82482c20b6e5709244bc5973e
  accessed_at: '2026-12-18T07:16:20.641256Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:29880913
  locator: Table 3, separation of trenching and layer effects; Table 4, trenching
    and harvest effects
  summary: Figure 4b gives the natural δ¹⁵N of the remaining needles relative to atmospheric
    nitrogen. The approximate control and trenched means were −5.6 and −4.4‰ at four
    months and −5.35 and −4.25‰ at 16 months. Table 4 gives P < 0.0001 for trenching,
    P = 0.13 for time and P = 0.75 for their interaction. The published difference
    across harvests was 1.2‰. The source of the nitrogen in the needles was unresolved.
    Figure 3i shows the depth profile of natural δ¹⁵N of native soil material sampled
    one year after trenching. The authors pooled both arms in this panel (n = 16).
    Mean values range from about −5‰ in needle and moss litter to about −0.2‰ in lower
    humus. Table 3 gives P < 0.0001 for layer, P = 0.59 for treatment and P = 0.13
    for their interaction. The profile and the bagged-needle isotope measurements
    concern different materials and collection dates.
  snapshot_sha256: 5e363442e65c88bc07ae827601b0cf0de631a00f9a5714147b17f4e25984c2c0
  accessed_at: '2026-12-18T07:16:20.641256Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sala-forest-soil-litter-and-mor-measurements/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sala-forest-soil-litter-and-mor-measurements/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/sala-forest-soil-litter-and-mor-measurements/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Introduced needle mass and isotope composition, native organic profile measurements
    and four-year mor stock
  outcome: concern
  summary: Figure 3i shows the depth profile of natural δ¹⁵N of native soil material
    sampled one year after trenching. The authors pooled both arms in this panel (n
    = 16). Mean values range from about −5‰ in needle and moss litter to about −0.2‰
    in lower humus. Table 3 gives P < 0.0001 for layer, P = 0.59 for treatment and
    P = 0.13 for their interaction. The profile and the bagged-needle isotope measurements
    concern different materials and collection dates. The authors report 62% lower
    ergosterol in the mor after four years and no detected first-year treatment response.
    In Figure 3h the four-year lower-humus means are approximately 32 and 10 µg ergosterol
    per g organic matter for control and trenched plots. The figure shows mean ± SE
    from three to eight plots per layer and arm. Ergosterol concentration served as
    a fungal biomass proxy.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: sala-forest-soil-litter-and-mor-measurements
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Four measured quantities are typed as processes or environmental factors
    and the stock and native isotope comparisons are absent
  description: The litter mass, isotope ratio, peroxidase potential activity and ergosterol
    concentration each have a measured denominator. The study directly compared mor
    organic matter stocks at four years and measured a distinct native isotope profile
    at one year. Distinguishing these endpoints bounds the interpretation of faster
    litter mass loss.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Type the four litter and soil outcomes as measured environmental parameters.
    Record both litter harvests, the separate four-year stock comparison and the one-year
    soil isotope profile.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify measured dry mass, isotope reference, sampling dates and denominators.
  - Verify stock units and P = 0.1 separately from the mass and isotope treatment
    tests.
  - Preserve the original comparison groups, earlier studies and curation history.
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
limitations:
- Field inference is confined to a single stand. Root trenching disrupted several
  belowground connections. The measurements alone do not assign a fungal producer
  to an enzyme, an origin to needle nitrogen, or a field carbon loss to the change
  in activity.
- Both soil owners represent the same Swedish field experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T132308Z-forest-soil-causal-audit
  relationship: Rechecks four measured outcome types and the distinct litter and native-soil
    comparisons in the same study.
```
