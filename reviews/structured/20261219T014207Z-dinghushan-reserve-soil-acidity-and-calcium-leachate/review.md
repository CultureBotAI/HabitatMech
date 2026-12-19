# Acidity treatments changed soil and drainage chemistry in Dinghushan forest topsoil

- Review: 20261219T014207Z-dinghushan-reserve-soil-acidity-and-calcium-leachate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T01:41:00.577398Z
- Finished UTC: 2026-12-19T01:42:07.972836Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Liu and colleagues grew native saplings in pots of surface soil from the Dinghushan reserve. Under ambient rainfall, they assigned additional water of differing acidity. The strongest treatment lowered soil pH and yielded more concentrated calcium in water subsequently collected from the pots.

## Scope And Provenance

Soil acidity and exchangeable calcium in planted pots and the separate tap-water drainage observations.

Selection: This earlier independent outdoor pot experiment directly measured topsoil chemistry. The existing Dinghushan field trial instead measured efflux after nitrogen addition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 875f191e3a21de5199ef9d9de2eecd779aaec6d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.576e16fca0 | data/habitats/terrestrial/nature_reserve_soil.yaml | generated | nature reserve soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.576e16fca0 | The native validation passed. |

## Scientific And Domain Assessments

### Acidity treatments changed soil and drainage chemistry in Dinghushan forest topsoil

evidence: supported. Targets: habitatmech:GOLD.576e16fca0.

Lateritic surface soil from the monsoon evergreen broad-leaved forest in the Dinghushan reserve was placed with saplings into outdoor pots. From October 2000 to July 2002 the investigators supplied water at pH 4.40, 4.00, 3.52 or 3.05, or lake-derived tap water averaging pH 5.26. Natural rainfall reached all pots. Four randomized complete blocks each included one pot for each of three tree species under each solution treatment, 60 pots altogether. Three cores from the upper 10 cm of each pot supplied soil for each of six visits. At the final July 2002 visit the KCl-extract pH was approximately 3.32 in control soil and 2.87 under the pH 3.05 treatment in Figure 2. The Results describe these endpoints as 3.35 and 2.8, respectively, and report an overall treatment effect (P &lt; 0.01). In Figure 2, the July 2002 exchangeable calcium concentrations in the upper soil were approximately 400 mg/kg under control watering and 280 mg/kg under the pH 3.05 treatment. Results §2.3 reports an overall treatment effect on soil calcium (P &lt; 0.001). The authors give no separate P value for those two final points. Across treatments, soil magnesium and available phosphorus showed no significant treatment effect. Water recovered from the pot bottoms after a separate tap-water flush had mean pH values of 4.80, 4.16, 3.71, 3.64 and 3.23 for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments, respectively. Table 2 assigns those means the groups a, b, c, c and d at P &lt; 0.05. Its 72 observations per treatment cover 12 planted pots on six dates. Mean calcium concentrations in the recovered water were 3.30, 3.70, 3.20, 5.19 and 5.53 mg/L for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments, respectively. Table 2 gives a, a, a, ab and b as the comparison groups. The most acidic treatment differed from the control, and the intermediate pH 3.52 treatment shared a letter with both. These are concentrations from the six flushing visits.

## Findings

### F1: The reserve soil graph lacks the experimentally measured acid-water response in Dinghushan topsoil

minor / open / confirmed; issue key: dinghushan-reserve-soil-acidity-and-calcium-leachate.

Liu and colleagues grew native saplings in pots of surface soil from the Dinghushan reserve. Under ambient rainfall, they assigned additional water of differing acidity. The strongest treatment lowered soil pH and yielded more concentrated calcium in water subsequently collected from the pots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the acidity comparison for reserve topsoil and its distinct drainage pH and calcium observations.

- Retain the reserve soil identity and all three existing graphs.
- Verify the distinct solid-soil and leachate units, the treatment order, and the 12 pots per treatment.
- Bind the figure-versus-text pH difference and the calcium comparisons to their original locations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/nature_reserve_soil.yaml; Frozen GOLD nature reserve soil owner and its earlier graphs | supports | The GOLD record preserves the source classification. The sampled reserve topsoil is an independent experimental example. |
| E2 | PMID:17455822; Methods §§1.1–1.3, OnlineFirst pp. 2–3, fresh forest soil, open-air pots, mixed-acid watering, ambient rain and block allocation | supports | Lateritic surface soil from the monsoon evergreen broad-leaved forest in the Dinghushan reserve was placed with saplings into outdoor pots. From October 2000 to July 2002 the investigators supplied water at pH 4.40, 4.00, 3.52 or 3.05, or lake-derived tap water averaging pH 5.26. Natural rainfall reached all pots. Four randomized complete blocks each included one pot for each of three tree species under each solution treatment, 60 pots altogether. |
| E3 | PMID:17455822; Methods §§1.3–1.4, Results §2.1 and Figure 2 upper left panel, OnlineFirst pp. 3–4, KCl extract, six dates and last pH markers | supports | Three cores from the upper 10 cm of each pot supplied soil for each of six visits. At the final July 2002 visit the KCl-extract pH was approximately 3.32 in control soil and 2.87 under the pH 3.05 treatment in Figure 2. The Results describe these endpoints as 3.35 and 2.8, respectively, and report an overall treatment effect (P &lt; 0.01). |
| E4 | PMID:17455822; Results §§2.2–2.3 and Figure 2 calcium panel, OnlineFirst pp. 4–5, solid-soil means and scope of the time and treatment tests | supports | In Figure 2, the July 2002 exchangeable calcium concentrations in the upper soil were approximately 400 mg/kg under control watering and 280 mg/kg under the pH 3.05 treatment. Results §2.3 reports an overall treatment effect on soil calcium (P &lt; 0.001). The authors give no separate P value for those two final points. Across treatments, soil magnesium and available phosphorus showed no significant treatment effect. |
| E5 | PMID:17455822; Methods §1.3 and Table 2, OnlineFirst pp. 3–4, six tap-water-flush visits and leachate pH letters | supports | Water recovered from the pot bottoms after a separate tap-water flush had mean pH values of 4.80, 4.16, 3.71, 3.64 and 3.23 for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments, respectively. Table 2 assigns those means the groups a, b, c, c and d at P &lt; 0.05. Its 72 observations per treatment cover 12 planted pots on six dates. |
| E6 | PMID:17455822; Methods §1.3, Table 2 calcium column and Results §2.3, OnlineFirst pp. 3–5, mg/L and treatment group letters | supports | Mean calcium concentrations in the recovered water were 3.30, 3.70, 3.20, 5.19 and 5.53 mg/L for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments, respectively. Table 2 gives a, a, a, ab and b as the comparison groups. The most acidic treatment differed from the control, and the intermediate pH 3.52 treatment shared a letter with both. These are concentrations from the six flushing visits. |

## Limits And Additional Notes

- Soil came from one forest. The four blocks, three plant species, six visits and three soil cores per pot/date represent different sampling levels.
- The authors give slightly different terminal pH values in Results §2.1 and Figure 2. Its caption gives no error-bar convention or date-specific p-value for the two terminal calcium markers.
- Water recovered after the pot flush supplied the concentration measurements. These values do not establish natural drainage volumes, export fluxes or a mass balance for calcium. The treatment varied added acid and its associated ions together.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T014207Z-dinghushan-reserve-soil-acidity-and-calcium-leachate
kind: record
repository: CultureBotAI/HabitatMech
title: Acidity treatments changed soil and drainage chemistry in Dinghushan forest
  topsoil
started_at: '2026-12-19T01:41:00.577398Z'
finished_at: '2026-12-19T01:42:07.972836Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full original, the terminal markers in the upper soil
    and the separate leachate comparison letters. A second reader independently checked
    the material, values and denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Liu and colleagues grew native saplings in pots of surface soil from the
  Dinghushan reserve. Under ambient rainfall, they assigned additional water of differing
  acidity. The strongest treatment lowered soil pH and yielded more concentrated calcium
  in water subsequently collected from the pots.
source:
  git_revision: 875f191e3a21de5199ef9d9de2eecd779aaec6d4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/nature_reserve_soil.yaml
    sha256: 64a1733f35b01fcb0cdb5b43340c5324f847ab24e0082eadaaedf2f700f1058b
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
  - path: reviews/structured/20261218T045458Z-jasper-ridge-canopy-senescence-and-soil-moisture/review.yaml
    sha256: 72b0496431a2bd5a0bf635f88056c3e3b76552f2465a1c50c12438497ac88422
    role: context
targets:
- target_id: habitatmech:GOLD.576e16fca0
  label: nature reserve soil
  path: data/habitats/terrestrial/nature_reserve_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
scope:
  description: Soil acidity and exchangeable calcium in planted pots and the separate
    tap-water drainage observations.
  selection: This earlier independent outdoor pot experiment directly measured topsoil
    chemistry. The existing Dinghushan field trial instead measured efflux after nitrogen
    addition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.576e16fca0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/nature_reserve_soil.yaml
  locator: Frozen GOLD nature reserve soil owner and its earlier graphs
  summary: The GOLD record preserves the source classification. The sampled reserve
    topsoil is an independent experimental example.
  snapshot_sha256: 64a1733f35b01fcb0cdb5b43340c5324f847ab24e0082eadaaedf2f700f1058b
  accessed_at: '2026-12-19T01:42:07.972836Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:17455822
  locator: Methods §§1.1–1.3, OnlineFirst pp. 2–3, fresh forest soil, open-air pots,
    mixed-acid watering, ambient rain and block allocation
  summary: Lateritic surface soil from the monsoon evergreen broad-leaved forest in
    the Dinghushan reserve was placed with saplings into outdoor pots. From October
    2000 to July 2002 the investigators supplied water at pH 4.40, 4.00, 3.52 or 3.05,
    or lake-derived tap water averaging pH 5.26. Natural rainfall reached all pots.
    Four randomized complete blocks each included one pot for each of three tree species
    under each solution treatment, 60 pots altogether.
  snapshot_sha256: ed7df360ddb347b7ccdca0357f74ce86b6b8b55ff138e54e4b44752db8b39d14
  accessed_at: '2026-12-19T01:42:07.972836Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:17455822
  locator: Methods §§1.3–1.4, Results §2.1 and Figure 2 upper left panel, OnlineFirst
    pp. 3–4, KCl extract, six dates and last pH markers
  summary: Three cores from the upper 10 cm of each pot supplied soil for each of
    six visits. At the final July 2002 visit the KCl-extract pH was approximately
    3.32 in control soil and 2.87 under the pH 3.05 treatment in Figure 2. The Results
    describe these endpoints as 3.35 and 2.8, respectively, and report an overall
    treatment effect (P < 0.01).
  snapshot_sha256: ed7df360ddb347b7ccdca0357f74ce86b6b8b55ff138e54e4b44752db8b39d14
  accessed_at: '2026-12-19T01:42:07.972836Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:17455822
  locator: Results §§2.2–2.3 and Figure 2 calcium panel, OnlineFirst pp. 4–5, solid-soil
    means and scope of the time and treatment tests
  summary: In Figure 2, the July 2002 exchangeable calcium concentrations in the upper
    soil were approximately 400 mg/kg under control watering and 280 mg/kg under the
    pH 3.05 treatment. Results §2.3 reports an overall treatment effect on soil calcium
    (P < 0.001). The authors give no separate P value for those two final points.
    Across treatments, soil magnesium and available phosphorus showed no significant
    treatment effect.
  snapshot_sha256: ed7df360ddb347b7ccdca0357f74ce86b6b8b55ff138e54e4b44752db8b39d14
  accessed_at: '2026-12-19T01:42:07.972836Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:17455822
  locator: Methods §1.3 and Table 2, OnlineFirst pp. 3–4, six tap-water-flush visits
    and leachate pH letters
  summary: Water recovered from the pot bottoms after a separate tap-water flush had
    mean pH values of 4.80, 4.16, 3.71, 3.64 and 3.23 for the control and pH 4.40,
    4.00, 3.52 and 3.05 treatments, respectively. Table 2 assigns those means the
    groups a, b, c, c and d at P < 0.05. Its 72 observations per treatment cover 12
    planted pots on six dates.
  snapshot_sha256: ed7df360ddb347b7ccdca0357f74ce86b6b8b55ff138e54e4b44752db8b39d14
  accessed_at: '2026-12-19T01:42:07.972836Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: PMID:17455822
  locator: Methods §1.3, Table 2 calcium column and Results §2.3, OnlineFirst pp.
    3–5, mg/L and treatment group letters
  summary: Mean calcium concentrations in the recovered water were 3.30, 3.70, 3.20,
    5.19 and 5.53 mg/L for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments,
    respectively. Table 2 gives a, a, a, ab and b as the comparison groups. The most
    acidic treatment differed from the control, and the intermediate pH 3.52 treatment
    shared a letter with both. These are concentrations from the six flushing visits.
  snapshot_sha256: ed7df360ddb347b7ccdca0357f74ce86b6b8b55ff138e54e4b44752db8b39d14
  accessed_at: '2026-12-19T01:42:07.972836Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/nature_reserve_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/dinghushan-reserve-soil-acidity-and-calcium-leachate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/dinghushan-reserve-soil-acidity-and-calcium-leachate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/dinghushan-reserve-soil-acidity-and-calcium-leachate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.576e16fca0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Acidity treatments changed soil and drainage chemistry in Dinghushan forest
    topsoil
  outcome: supported
  summary: Lateritic surface soil from the monsoon evergreen broad-leaved forest in
    the Dinghushan reserve was placed with saplings into outdoor pots. From October
    2000 to July 2002 the investigators supplied water at pH 4.40, 4.00, 3.52 or 3.05,
    or lake-derived tap water averaging pH 5.26. Natural rainfall reached all pots.
    Four randomized complete blocks each included one pot for each of three tree species
    under each solution treatment, 60 pots altogether. Three cores from the upper
    10 cm of each pot supplied soil for each of six visits. At the final July 2002
    visit the KCl-extract pH was approximately 3.32 in control soil and 2.87 under
    the pH 3.05 treatment in Figure 2. The Results describe these endpoints as 3.35
    and 2.8, respectively, and report an overall treatment effect (P < 0.01). In Figure
    2, the July 2002 exchangeable calcium concentrations in the upper soil were approximately
    400 mg/kg under control watering and 280 mg/kg under the pH 3.05 treatment. Results
    §2.3 reports an overall treatment effect on soil calcium (P < 0.001). The authors
    give no separate P value for those two final points. Across treatments, soil magnesium
    and available phosphorus showed no significant treatment effect. Water recovered
    from the pot bottoms after a separate tap-water flush had mean pH values of 4.80,
    4.16, 3.71, 3.64 and 3.23 for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments,
    respectively. Table 2 assigns those means the groups a, b, c, c and d at P < 0.05.
    Its 72 observations per treatment cover 12 planted pots on six dates. Mean calcium
    concentrations in the recovered water were 3.30, 3.70, 3.20, 5.19 and 5.53 mg/L
    for the control and pH 4.40, 4.00, 3.52 and 3.05 treatments, respectively. Table
    2 gives a, a, a, ab and b as the comparison groups. The most acidic treatment
    differed from the control, and the intermediate pH 3.52 treatment shared a letter
    with both. These are concentrations from the six flushing visits.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: dinghushan-reserve-soil-acidity-and-calcium-leachate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The reserve soil graph lacks the experimentally measured acid-water response
    in Dinghushan topsoil
  description: Liu and colleagues grew native saplings in pots of surface soil from
    the Dinghushan reserve. Under ambient rainfall, they assigned additional water
    of differing acidity. The strongest treatment lowered soil pH and yielded more
    concentrated calcium in water subsequently collected from the pots.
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
  - habitatmech:GOLD.576e16fca0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the acidity comparison for reserve topsoil and its distinct drainage
    pH and calcium observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the reserve soil identity and all three existing graphs.
  - Verify the distinct solid-soil and leachate units, the treatment order, and the
    12 pots per treatment.
  - Bind the figure-versus-text pH difference and the calcium comparisons to their
    original locations.
  target_ids:
  - habitatmech:GOLD.576e16fca0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nature_reserve_soil.yaml
    role: Authoritative study graph
limitations:
- Soil came from one forest. The four blocks, three plant species, six visits and
  three soil cores per pot/date represent different sampling levels.
- The authors give slightly different terminal pH values in Results §2.1 and Figure
  2. Its caption gives no error-bar convention or date-specific p-value for the two
  terminal calcium markers.
- Water recovered after the pot flush supplied the concentration measurements. These
  values do not establish natural drainage volumes, export fluxes or a mass balance
  for calcium. The treatment varied added acid and its associated ions together.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T045458Z-jasper-ridge-canopy-senescence-and-soil-moisture
  relationship: follows_up
```
