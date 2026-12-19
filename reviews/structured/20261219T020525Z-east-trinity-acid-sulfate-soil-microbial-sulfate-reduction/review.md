# Microbial sulfate reduction across a restored tidal wetland’s acid sulfate soil

- Review: 20261219T020525Z-east-trinity-acid-sulfate-soil-microbial-sulfate-reduction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:03:53.650193Z
- Finished UTC: 2026-12-19T02:05:25.806230Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In soil from East Trinity, Queensland, labeled sulfate sulfur entered reduced inorganic forms within a day. Near-surface intertidal rates reached approximately 300 nmol sulfate per cubic centimetre of soil per day. Some uppermost supratidal soil had no detectable reduction.

## Scope And Provenance

The GOLD record identifies coastal acid sulfate soil. Burton and colleagues sampled soil at five positions on one previously drained, tidally reflooded coastal acid sulfate landscape at East Trinity near Cairns. The same site features in the earlier acidity graph. This study adds direct sulfur-tracer turnover. A single transect sampled after reflooding cannot quantify the change in rate caused by restoration. Dissolved organic carbon covaried with the rate. Isotope exchange between elemental sulfur and acid-volatile sulfide limits assignment of absolute production rates to those fractions.

Selection: The GOLD record identifies coastal acid sulfate soil. Burton and colleagues sampled soil at five positions on one previously drained, tidally reflooded coastal acid sulfate landscape at East Trinity near Cairns. The same site features in the earlier acidity graph. This study adds direct sulfur-tracer turnover.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0c55d9043d955df207d2de1a0c62887723da58ed.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d518b2c16 | data/habitats/terrestrial/acid_sulfate_soil.yaml | generated | coastal acid sulfate soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6d518b2c16 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial sulfate reduction across a restored tidal wetland’s acid sulfate soil

evidence: supported. Targets: habitatmech:GOLD.6d518b2c16.

Burton et al. sampled five soil profiles (A–E) on one coastal acid sulfate wetland transect at East Trinity, Australia. The upper end was supratidal and the lower end subtidal after controlled tidal reflooding. Figures 1–3 report the field setting and water levels. In §2.4 and Figure 10, 24 h soil assays detected the dissimilatory reduction of labeled sulfate. At each 0.1 m depth interval to 1.5 m, three subsamples from intact soil cores furnished the rate and one subsample furnished a time-zero blank. Figure 10 bars show the full range of the three determinations. Equation 1 calculates sulfate turnover from label recovered above the time-zero blank in acid-volatile sulfide, elemental sulfur and residual chromium-reducible sulfur, with the local sulfate concentration. Rates use nmol sulfate per cm³ soil per day. Detection required signal more than 30 counts/min above the blank. Figure 10 and §3.5 locate the peak near-surface reduction around the intertidal zone (profiles B–D), up to about 300 nmol/cm³ soil/day. The uppermost intervals at A and B were below detection. Detectable activity occurred mainly in the upper 1.0 m. No before-and-after rate or randomized tidal comparison was measured. Figure 10 and §3.5 assign 73% to more than 99% of reduced tracer to elemental sulfur after 24 h. The authors describe the larger acid-volatile fraction in the upper 0–0.3 m at D. Isotopic exchange between those two fractions limits estimates of their separate rates of formation. Figure 11 relates paired porewater dissolved organic carbon and soil sulfate-reduction rates along the five profiles (r = 0.90, P &lt; 0.05). The positions and depths form one wetland transect. The correlation does not isolate the effect of an added electron donor. Figure 8 and §3.4 report that elemental sulfur comprised up to 69% of the existing reduced inorganic sulfur pool in near-surface reflooded soil. That percentage uses the extracted soil inventory as denominator. Figure 10 uses the recovered reduced tracer instead.

## Findings

### F1: Coastal acid sulfate soil lacks measurements of dissimilatory microbial sulfate reduction

minor / open / confirmed; issue key: east-trinity-acid-sulfate-soil-microbial-sulfate-reduction.

The existing graphs describe iron, acidity, groundwater and reduced sulfur pools. The East Trinity radiotracer assays quantify microbial sulfate turnover and recovery in reduced sulfur fractions in soil from the tidal transect.

## Recommended Actions And Acceptance Checks

### ACT1

Add the East Trinity radiotracer study while preserving the four prior studies.

- Preserve four prior independent study graphs and the reviewed GOLD parent exclusion.
- Keep rates per soil volume, aliquot and time denominator, the range across triplicates and undetected intervals.
- Separate the 24-hour tracer from bulk sulfur inventories and limit attribution of elemental sulfur to its recovery in the assay.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.6d518b2c16; Native coastal soil, GOLD ecosystem node 7792. | supports | The GOLD record identifies coastal acid sulfate soil. Burton and colleagues sampled soil at five positions on one previously drained, tidally reflooded coastal acid sulfate landscape at East Trinity near Cairns. The same site features in the earlier acidity graph. This study adds direct sulfur-tracer turnover. |
| E2 | DOI:10.1016/j.gca.2011.03.020; Burton et al. 2011, §§2.4 and 3.5, Figs. 8, 10 and 11. | supports | In soil from East Trinity, Queensland, labeled sulfate sulfur entered reduced inorganic forms within a day. Near-surface intertidal rates reached approximately 300 nmol sulfate per cubic centimetre of soil per day. Some uppermost supratidal soil had no detectable reduction. |
| E3 | DOI:10.1016/j.gca.2011.03.020; Published page 3438, blank, replication and signal denominator. | supports | Profiles A through E spanned the supratidal to subtidal gradient. At each 10 cm interval to 1.5 m below the local ground surface, three soil subsamples were assayed for 24 h and one provided the time-zero blank. Figure 10 plots means and full ranges of the three subsamples. The investigators did not assign the five positions to tidal treatments. |
| E4 | DOI:10.1016/j.gca.2011.03.020; Published page 3445, field profiles and porewater comparison. | supports | Figure 11 relates paired porewater dissolved organic carbon and soil sulfate-reduction rates along the five profiles (r = 0.90, P &lt; 0.05). The positions and depths form one wetland transect. The correlation does not isolate the effect of an added electron donor. |
| E5 | reviews/structured/20261218T111122Z-aire-river-coastal-acid-sulfate-soil-flooding-and-redox/review.yaml; Aire River water-regime comparison. | supports | The existing graph records soil redox and reduced sulfur pools under flooding. Isotope turnover measures a different endpoint. |

## Limits And Additional Notes

- A single transect sampled after reflooding cannot quantify the change in rate caused by restoration. Dissolved organic carbon covaried with the rate. Isotope exchange between elemental sulfur and acid-volatile sulfide limits assignment of absolute production rates to those fractions.
- Profiles A through E spanned the supratidal to subtidal gradient. At each 10 cm interval to 1.5 m below the local ground surface, three soil subsamples were assayed for 24 h and one provided the time-zero blank. Figure 10 plots means and full ranges of the three subsamples. The investigators did not assign the five positions to tidal treatments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T020525Z-east-trinity-acid-sulfate-soil-microbial-sulfate-reduction
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial sulfate reduction across a restored tidal wetland’s acid sulfate
  soil
started_at: '2026-12-19T02:03:53.650193Z'
finished_at: '2026-12-19T02:05:25.806230Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original publication, assay conditions, time-zero controls,
    tracer partitioning limits and field profile figures. A second reader independently
    checked the primary numerical observations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In soil from East Trinity, Queensland, labeled sulfate sulfur entered reduced
  inorganic forms within a day. Near-surface intertidal rates reached approximately
  300 nmol sulfate per cubic centimetre of soil per day. Some uppermost supratidal
  soil had no detectable reduction.
source:
  git_revision: 0c55d9043d955df207d2de1a0c62887723da58ed
  state: git_commit
  inputs:
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/terrestrial/acid_sulfate_soil.yaml
    sha256: eb274cd47e627d25aad1f46d6106da15f8f851a98c88be63fa96c5524d0b2c5a
    role: target
  - path: reviews/structured/20261218T111122Z-aire-river-coastal-acid-sulfate-soil-flooding-and-redox/review.yaml
    sha256: d03d67a8e2119e42fc9d0abe114e2a2285839f380be90a1170cf6dee151258b3
    role: context
targets:
- target_id: habitatmech:GOLD.6d518b2c16
  label: coastal acid sulfate soil
  path: data/habitats/terrestrial/acid_sulfate_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
scope:
  description: The GOLD record identifies coastal acid sulfate soil. Burton and colleagues
    sampled soil at five positions on one previously drained, tidally reflooded coastal
    acid sulfate landscape at East Trinity near Cairns. The same site features in
    the earlier acidity graph. This study adds direct sulfur-tracer turnover. A single
    transect sampled after reflooding cannot quantify the change in rate caused by
    restoration. Dissolved organic carbon covaried with the rate. Isotope exchange
    between elemental sulfur and acid-volatile sulfide limits assignment of absolute
    production rates to those fractions.
  selection: The GOLD record identifies coastal acid sulfate soil. Burton and colleagues
    sampled soil at five positions on one previously drained, tidally reflooded coastal
    acid sulfate landscape at East Trinity near Cairns. The same site features in
    the earlier acidity graph. This study adds direct sulfur-tracer turnover.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d518b2c16
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.6d518b2c16
  locator: Native coastal soil, GOLD ecosystem node 7792.
  summary: The GOLD record identifies coastal acid sulfate soil. Burton and colleagues
    sampled soil at five positions on one previously drained, tidally reflooded coastal
    acid sulfate landscape at East Trinity near Cairns. The same site features in
    the earlier acidity graph. This study adds direct sulfur-tracer turnover.
  snapshot_sha256: eb274cd47e627d25aad1f46d6106da15f8f851a98c88be63fa96c5524d0b2c5a
  accessed_at: '2026-12-19T02:05:25.806230Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.gca.2011.03.020
  locator: Burton et al. 2011, §§2.4 and 3.5, Figs. 8, 10 and 11.
  summary: In soil from East Trinity, Queensland, labeled sulfate sulfur entered reduced
    inorganic forms within a day. Near-surface intertidal rates reached approximately
    300 nmol sulfate per cubic centimetre of soil per day. Some uppermost supratidal
    soil had no detectable reduction.
  snapshot_sha256: 4c4e8683ae4f2c64ba427651df69ed124eb6770a5d8dac550107b54f8053c177
  accessed_at: '2026-12-19T02:05:25.806230Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.gca.2011.03.020
  locator: Published page 3438, blank, replication and signal denominator.
  summary: Profiles A through E spanned the supratidal to subtidal gradient. At each
    10 cm interval to 1.5 m below the local ground surface, three soil subsamples
    were assayed for 24 h and one provided the time-zero blank. Figure 10 plots means
    and full ranges of the three subsamples. The investigators did not assign the
    five positions to tidal treatments.
  snapshot_sha256: a572ca84e7e603259ef04214421c65c50c6d48516d4579f5c0512e99f4b4c4d9
  accessed_at: '2026-12-19T02:05:25.806230Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.gca.2011.03.020
  locator: Published page 3445, field profiles and porewater comparison.
  summary: Figure 11 relates paired porewater dissolved organic carbon and soil sulfate-reduction
    rates along the five profiles (r = 0.90, P < 0.05). The positions and depths form
    one wetland transect. The correlation does not isolate the effect of an added
    electron donor.
  snapshot_sha256: 49dc290993a8b7e8c30fff49d774e57e51eec0139d10a0f118aa7364353344ac
  accessed_at: '2026-12-19T02:05:25.806230Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T111122Z-aire-river-coastal-acid-sulfate-soil-flooding-and-redox/review.yaml
  locator: Aire River water-regime comparison.
  summary: The existing graph records soil redox and reduced sulfur pools under flooding.
    Isotope turnover measures a different endpoint.
  snapshot_sha256: d03d67a8e2119e42fc9d0abe114e2a2285839f380be90a1170cf6dee151258b3
  accessed_at: '2026-12-19T02:05:25.806230Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/acid_sulfate_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/east-trinity-acid-sulfate-soil-microbial-sulfate-reduction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/east-trinity-acid-sulfate-soil-microbial-sulfate-reduction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/east-trinity-acid-sulfate-soil-microbial-sulfate-reduction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial sulfate reduction across a restored tidal wetland’s acid sulfate
    soil
  outcome: supported
  summary: Burton et al. sampled five soil profiles (A–E) on one coastal acid sulfate
    wetland transect at East Trinity, Australia. The upper end was supratidal and
    the lower end subtidal after controlled tidal reflooding. Figures 1–3 report the
    field setting and water levels. In §2.4 and Figure 10, 24 h soil assays detected
    the dissimilatory reduction of labeled sulfate. At each 0.1 m depth interval to
    1.5 m, three subsamples from intact soil cores furnished the rate and one subsample
    furnished a time-zero blank. Figure 10 bars show the full range of the three determinations.
    Equation 1 calculates sulfate turnover from label recovered above the time-zero
    blank in acid-volatile sulfide, elemental sulfur and residual chromium-reducible
    sulfur, with the local sulfate concentration. Rates use nmol sulfate per cm³ soil
    per day. Detection required signal more than 30 counts/min above the blank. Figure
    10 and §3.5 locate the peak near-surface reduction around the intertidal zone
    (profiles B–D), up to about 300 nmol/cm³ soil/day. The uppermost intervals at
    A and B were below detection. Detectable activity occurred mainly in the upper
    1.0 m. No before-and-after rate or randomized tidal comparison was measured. Figure
    10 and §3.5 assign 73% to more than 99% of reduced tracer to elemental sulfur
    after 24 h. The authors describe the larger acid-volatile fraction in the upper
    0–0.3 m at D. Isotopic exchange between those two fractions limits estimates of
    their separate rates of formation. Figure 11 relates paired porewater dissolved
    organic carbon and soil sulfate-reduction rates along the five profiles (r = 0.90,
    P < 0.05). The positions and depths form one wetland transect. The correlation
    does not isolate the effect of an added electron donor. Figure 8 and §3.4 report
    that elemental sulfur comprised up to 69% of the existing reduced inorganic sulfur
    pool in near-surface reflooded soil. That percentage uses the extracted soil inventory
    as denominator. Figure 10 uses the recovered reduced tracer instead.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: east-trinity-acid-sulfate-soil-microbial-sulfate-reduction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Coastal acid sulfate soil lacks measurements of dissimilatory microbial sulfate
    reduction
  description: The existing graphs describe iron, acidity, groundwater and reduced
    sulfur pools. The East Trinity radiotracer assays quantify microbial sulfate turnover
    and recovery in reduced sulfur fractions in soil from the tidal transect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the East Trinity radiotracer study while preserving the four prior
    studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve four prior independent study graphs and the reviewed GOLD parent exclusion.
  - Keep rates per soil volume, aliquot and time denominator, the range across triplicates
    and undetected intervals.
  - Separate the 24-hour tracer from bulk sulfur inventories and limit attribution
    of elemental sulfur to its recovery in the assay.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Authoritative study graph
limitations:
- A single transect sampled after reflooding cannot quantify the change in rate caused
  by restoration. Dissolved organic carbon covaried with the rate. Isotope exchange
  between elemental sulfur and acid-volatile sulfide limits assignment of absolute
  production rates to those fractions.
- Profiles A through E spanned the supratidal to subtidal gradient. At each 10 cm
  interval to 1.5 m below the local ground surface, three soil subsamples were assayed
  for 24 h and one provided the time-zero blank. Figure 10 plots means and full ranges
  of the three subsamples. The investigators did not assign the five positions to
  tidal treatments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T111122Z-aire-river-coastal-acid-sulfate-soil-flooding-and-redox
  relationship: The Aire River field-soil study measures sulfur pools. The East Trinity
    tracer assays quantify sulfate reduction directly.
```
