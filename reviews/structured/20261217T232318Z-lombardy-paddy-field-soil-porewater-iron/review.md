# Review the Lombardy paddy-soil porewater iron experiment

- Review: 20261217T232318Z-lombardy-paddy-field-soil-porewater-iron
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T23:17:48.661064Z
- Finished UTC: 2026-12-17T23:23:18.728185Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rice planting reduced porewater Fe(II) in the medium- and low-phosphorus soils. High-phosphorus soils gave no significant planting effect. The plots compare weekly concentrations in a controlled flooding trial.

## Scope And Provenance

Dissolved ferrous iron in flooded mesocosms from Lombardy paddy field soils.

Selection: Martinengo et al. selected 12 representative soils from 100 paddy topsoils sampled at 0–20 cm in Lombardy, northwestern Italy. They grouped the selected soils by their field total phosphorus (P) content. The P groups also differed in other properties. The study compared porewater in flooded, repacked paddy soil with and without rice in a growth chamber.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 66cb67702ec57a304455d94e3a960e29137164d9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005740 | The native validation passed. |
| overlay | passed | True | ENVO:00005740 | The native validation passed. |
| strict | passed | True | ENVO:00005740 | The native validation passed. |

## Scientific And Domain Assessments

### Dissolved ferrous iron in flooded Lombardy paddy soils with and without rice

evidence: supported. Targets: ENVO:00005740.

Martinengo et al. selected 12 representative soils from 100 paddy topsoils sampled at 0–20 cm in Lombardy, northwestern Italy. They grouped the selected soils by their field total phosphorus (P) content. The P groups also differed in other properties. The study compared porewater in flooded, repacked paddy soil with and without rice in a growth chamber. The 60-day trial used four replicates according to Methods. Soil solution was sampled weekly, with the sampler near the roots in planted mesocosms. The paper specifies unplanted mesocosms for each P level, without enumerating the control pots per individual soil or the separate observations contributing to each Fig. 3 point. Figure 3 plots seven mean concentrations against days after flooding. Approximate final plotted Fe(II) concentrations with and without rice, respectively, were 15 and 31 mg/L for high-P soils, 42 and 70 mg/L for medium-P soils, and 39 and 111 mg/L for low-P soils. The final symbol falls near day 63 on the plotted axis, while Methods states a 60-day experiment. The figure supplies no error bars. The authors report significantly lower dissolved Fe(II) with rice in medium- and low-P soils (P&lt;0.05) and describe concentrations without rice as approximately twofold and threefold higher, respectively. They detected no significant planting effect in high-P soils. The medium-P series first displays distinct comparison letters near day 42, the low-P series near day 28. The high-P series includes a visit near day 49 at which the unplanted mean was lower. The ratios summarize the reported comparison across the trial. The grouping used native soil P and there was no randomized P addition. The measured endpoint was dissolved Fe(II) in soil porewater. The investigators interpreted the concentration contrast as a proxy for root oxygen release. Neither oxygen flux from roots nor rates of microbial iron reduction were measured by this comparison. The same mesocosms supplied successive porewater samples.

## Findings

### F1: Porewater iron responds differently to planting across the three soil phosphorus groups

minor / open / confirmed; issue key: lombardy-paddy-field-soil-porewater-iron.

Rice planting reduced porewater Fe(II) in the medium- and low-phosphorus soils. High-phosphorus soils gave no significant planting effect. The plots compare weekly concentrations in a controlled flooding trial.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured planted and unplanted porewater Fe(II) comparisons across the three groups of Lombardy paddy soils.

- Preserve the previous three studies, their events and the two distinct source attestations.
- Check concentration units, timepoints and group-specific tests against the primary figure.
- Keep the observed porewater measurements separate from proposed oxygen and microbial mechanisms.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005740; ENVO definition, GOLD and PREGO source attestations, three previous graphs. | supports | Martinengo et al. selected 12 representative soils from 100 paddy topsoils sampled at 0–20 cm in Lombardy, northwestern Italy. They grouped the selected soils by their field total phosphorus (P) content. The P groups also differed in other properties. The study compared porewater in flooded, repacked paddy soil with and without rice in a growth chamber. |
| E2 | DOI:10.1007/s00374-023-01714-8; Methods, Study sites and Mesocosm experiment setup. | supports | The 60-day trial used four replicates according to Methods. Soil solution was sampled weekly, with the sampler near the roots in planted mesocosms. The paper specifies unplanted mesocosms for each P level, without enumerating the control pots per individual soil or the separate observations contributing to each Fig. 3 point. |
| E3 | DOI:10.1007/s00374-023-01714-8; Fig. 3a, b and c, final plotted markers in each P group. | supports | Figure 3 plots seven mean concentrations against days after flooding. Approximate final plotted Fe(II) concentrations with and without rice, respectively, were 15 and 31 mg/L for high-P soils, 42 and 70 mg/L for medium-P soils, and 39 and 111 mg/L for low-P soils. The final symbol falls near day 63 on the plotted axis, while Methods states a 60-day experiment. The figure supplies no error bars. |
| E4 | DOI:10.1007/s00374-023-01714-8; Methods Statistical analyses and Results text for Fig. 3. | supports | The authors report significantly lower dissolved Fe(II) with rice in medium- and low-P soils (P&lt;0.05) and describe concentrations without rice as approximately twofold and threefold higher, respectively. They detected no significant planting effect in high-P soils. The medium-P series first displays distinct comparison letters near day 42, the low-P series near day 28. The high-P series includes a visit near day 49 at which the unplanted mean was lower. The ratios summarize the reported comparison across the trial. The grouping used native soil P and there was no randomized P addition. The measured endpoint was dissolved Fe(II) in soil porewater. The investigators interpreted the concentration contrast as a proxy for root oxygen release. Neither oxygen flux from roots nor rates of microbial iron reduction were measured by this comparison. The same mesocosms supplied successive porewater samples. |

## Limits And Additional Notes

- The grouping used native soil P and there was no randomized P addition. The measured endpoint was dissolved Fe(II) in soil porewater. The investigators interpreted the concentration contrast as a proxy for root oxygen release. Neither oxygen flux from roots nor rates of microbial iron reduction were measured by this comparison. The same mesocosms supplied successive porewater samples.
- The 60-day trial used four replicates according to Methods. Soil solution was sampled weekly, with the sampler near the roots in planted mesocosms. The paper specifies unplanted mesocosms for each P level, without enumerating the control pots per individual soil or the separate observations contributing to each Fig. 3 point.
- Figure 3 plots seven mean concentrations against days after flooding. Approximate final plotted Fe(II) concentrations with and without rice, respectively, were 15 and 31 mg/L for high-P soils, 42 and 70 mg/L for medium-P soils, and 39 and 111 mg/L for low-P soils. The final symbol falls near day 63 on the plotted axis, while Methods states a 60-day experiment. The figure supplies no error bars.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T232318Z-lombardy-paddy-field-soil-porewater-iron
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Lombardy paddy-soil porewater iron experiment
started_at: '2026-12-17T23:17:48.661064Z'
finished_at: '2026-12-17T23:23:18.728185Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the native paddy-soil source assertions and earlier
    evidence, the retrieved final paper, and the three time series against a second
    reading of the publisher figure.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rice planting reduced porewater Fe(II) in the medium- and low-phosphorus
  soils. High-phosphorus soils gave no significant planting effect. The plots compare
  weekly concentrations in a controlled flooding trial.
source:
  git_revision: 66cb67702ec57a304455d94e3a960e29137164d9
  state: git_commit
  inputs:
  - path: curation/causal_graphs/paddy_field_soil.yaml
    sha256: 2b9da367abcd05d4da8790180de42e29f825c55191762afd0558707329fac83f
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: e1e8b5d1725933eefbfc42108aacffc6f138cbfadbc3f63b369e4c904f6313d9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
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
  - path: reviews/structured/20261216T233600Z-los-banos-paddy-soil-solution/review.yaml
    sha256: 033bc07892dbba699aa7d8d2f7bf00b1cc4ffc110b317d3b7bbadc7968c0cd8a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005740
  label: paddy field soil
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: Dissolved ferrous iron in flooded mesocosms from Lombardy paddy field
    soils.
  selection: Martinengo et al. selected 12 representative soils from 100 paddy topsoils
    sampled at 0–20 cm in Lombardy, northwestern Italy. They grouped the selected
    soils by their field total phosphorus (P) content. The P groups also differed
    in other properties. The study compared porewater in flooded, repacked paddy soil
    with and without rice in a growth chamber.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005740
  locator: ENVO definition, GOLD and PREGO source attestations, three previous graphs.
  summary: Martinengo et al. selected 12 representative soils from 100 paddy topsoils
    sampled at 0–20 cm in Lombardy, northwestern Italy. They grouped the selected
    soils by their field total phosphorus (P) content. The P groups also differed
    in other properties. The study compared porewater in flooded, repacked paddy soil
    with and without rice in a growth chamber.
  snapshot_sha256: e1e8b5d1725933eefbfc42108aacffc6f138cbfadbc3f63b369e4c904f6313d9
  accessed_at: '2026-12-17T23:23:18.728185Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s00374-023-01714-8
  locator: Methods, Study sites and Mesocosm experiment setup.
  summary: The 60-day trial used four replicates according to Methods. Soil solution
    was sampled weekly, with the sampler near the roots in planted mesocosms. The
    paper specifies unplanted mesocosms for each P level, without enumerating the
    control pots per individual soil or the separate observations contributing to
    each Fig. 3 point.
  snapshot_sha256: e18bd8eef8b0a2f998205a968618a5e97617de5b3243f25ac9b7ba577390d440
  accessed_at: '2026-12-17T23:23:18.728185Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s00374-023-01714-8
  locator: Fig. 3a, b and c, final plotted markers in each P group.
  summary: Figure 3 plots seven mean concentrations against days after flooding. Approximate
    final plotted Fe(II) concentrations with and without rice, respectively, were
    15 and 31 mg/L for high-P soils, 42 and 70 mg/L for medium-P soils, and 39 and
    111 mg/L for low-P soils. The final symbol falls near day 63 on the plotted axis,
    while Methods states a 60-day experiment. The figure supplies no error bars.
  snapshot_sha256: 458769727a38c21585ee089abed90a2ce4658263555db48a841e3091c3db1577
  accessed_at: '2026-12-17T23:23:18.728185Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s00374-023-01714-8
  locator: Methods Statistical analyses and Results text for Fig. 3.
  summary: The authors report significantly lower dissolved Fe(II) with rice in medium-
    and low-P soils (P<0.05) and describe concentrations without rice as approximately
    twofold and threefold higher, respectively. They detected no significant planting
    effect in high-P soils. The medium-P series first displays distinct comparison
    letters near day 42, the low-P series near day 28. The high-P series includes
    a visit near day 49 at which the unplanted mean was lower. The ratios summarize
    the reported comparison across the trial. The grouping used native soil P and
    there was no randomized P addition. The measured endpoint was dissolved Fe(II)
    in soil porewater. The investigators interpreted the concentration contrast as
    a proxy for root oxygen release. Neither oxygen flux from roots nor rates of microbial
    iron reduction were measured by this comparison. The same mesocosms supplied successive
    porewater samples.
  snapshot_sha256: e0b51764c8fa6045dced86ab27a9f17968ff4317c931a4b90c87821d8dd7e91c
  accessed_at: '2026-12-17T23:23:18.728185Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/lombardy-paddy-field-soil-porewater-iron/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/lombardy-paddy-field-soil-porewater-iron/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/lombardy-paddy-field-soil-porewater-iron/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Dissolved ferrous iron in flooded Lombardy paddy soils with and without rice
  outcome: supported
  summary: Martinengo et al. selected 12 representative soils from 100 paddy topsoils
    sampled at 0–20 cm in Lombardy, northwestern Italy. They grouped the selected
    soils by their field total phosphorus (P) content. The P groups also differed
    in other properties. The study compared porewater in flooded, repacked paddy soil
    with and without rice in a growth chamber. The 60-day trial used four replicates
    according to Methods. Soil solution was sampled weekly, with the sampler near
    the roots in planted mesocosms. The paper specifies unplanted mesocosms for each
    P level, without enumerating the control pots per individual soil or the separate
    observations contributing to each Fig. 3 point. Figure 3 plots seven mean concentrations
    against days after flooding. Approximate final plotted Fe(II) concentrations with
    and without rice, respectively, were 15 and 31 mg/L for high-P soils, 42 and 70
    mg/L for medium-P soils, and 39 and 111 mg/L for low-P soils. The final symbol
    falls near day 63 on the plotted axis, while Methods states a 60-day experiment.
    The figure supplies no error bars. The authors report significantly lower dissolved
    Fe(II) with rice in medium- and low-P soils (P<0.05) and describe concentrations
    without rice as approximately twofold and threefold higher, respectively. They
    detected no significant planting effect in high-P soils. The medium-P series first
    displays distinct comparison letters near day 42, the low-P series near day 28.
    The high-P series includes a visit near day 49 at which the unplanted mean was
    lower. The ratios summarize the reported comparison across the trial. The grouping
    used native soil P and there was no randomized P addition. The measured endpoint
    was dissolved Fe(II) in soil porewater. The investigators interpreted the concentration
    contrast as a proxy for root oxygen release. Neither oxygen flux from roots nor
    rates of microbial iron reduction were measured by this comparison. The same mesocosms
    supplied successive porewater samples.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: lombardy-paddy-field-soil-porewater-iron
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Porewater iron responds differently to planting across the three soil phosphorus
    groups
  description: Rice planting reduced porewater Fe(II) in the medium- and low-phosphorus
    soils. High-phosphorus soils gave no significant planting effect. The plots compare
    weekly concentrations in a controlled flooding trial.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured planted and unplanted porewater Fe(II) comparisons
    across the three groups of Lombardy paddy soils.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the previous three studies, their events and the two distinct source
    attestations.
  - Check concentration units, timepoints and group-specific tests against the primary
    figure.
  - Keep the observed porewater measurements separate from proposed oxygen and microbial
    mechanisms.
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- The grouping used native soil P and there was no randomized P addition. The measured
  endpoint was dissolved Fe(II) in soil porewater. The investigators interpreted the
  concentration contrast as a proxy for root oxygen release. Neither oxygen flux from
  roots nor rates of microbial iron reduction were measured by this comparison. The
  same mesocosms supplied successive porewater samples.
- The 60-day trial used four replicates according to Methods. Soil solution was sampled
  weekly, with the sampler near the roots in planted mesocosms. The paper specifies
  unplanted mesocosms for each P level, without enumerating the control pots per individual
  soil or the separate observations contributing to each Fig. 3 point.
- Figure 3 plots seven mean concentrations against days after flooding. Approximate
  final plotted Fe(II) concentrations with and without rice, respectively, were 15
  and 31 mg/L for high-P soils, 42 and 70 mg/L for medium-P soils, and 39 and 111
  mg/L for low-P soils. The final symbol falls near day 63 on the plotted axis, while
  Methods states a 60-day experiment. The figure supplies no error bars.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T233600Z-los-banos-paddy-soil-solution
  relationship: follows_up
```
