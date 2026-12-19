# Glucose increased native carbon release in thawed Eight Mile Lake tundra permafrost

- Review: 20261219T233503Z-eight-mile-lake-tundra-permafrost-and-glucose-priming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T23:33:17.177348Z
- Finished UTC: 2026-12-19T23:35:03.591287Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In thawed soil from four Alaskan tundra cores, glucose increased seven-day release of native soil carbon dioxide to about twice the amount in unamended permafrost soil. A radiocarbon comparison pooling transition and permafrost layers indicated a shift toward relatively young soil carbon in the gas.

## Scope And Provenance

The 65–85 cm tundra permafrost layer at Eight Mile Lake and the pooled deep-layer radiocarbon contrast.

Selection: The authors identified both deep increments as tundra permafrost and kept cores frozen until processing. The experiment tested the response after thaw.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2cd4f7ac4f8cd08f5c9a03373890f3fcca4fe083.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.83818dd6ed | data/habitats/terrestrial/permafrost__db55a8c6.yaml | generated | tundra permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.83818dd6ed | The native validation passed. |

## Scientific And Domain Assessments

### Does adding glucose change the amount and radiocarbon signature of native carbon respired after thaw?

evidence: supported. Targets: habitatmech:GOLD.83818dd6ed.

Methods §§2.1–2.3. Four cores from moist acidic tundra near Eight Mile Lake, Alaska, supplied soil from two permafrost depth increments, 65–75 and 75–85 cm. At each depth within each core, separate jars received glucose, cellulose or the unamended treatment. The frozen soil was thawed and pre-incubated before the additions. Each jar was followed through successive pulses. Methods §§2.3–2.5 and Figures 1–2. The investigators measured carbon dioxide and its stable carbon isotope composition after adding labelled glucose. A two-source isotope balance estimated the contributions of native soil carbon and added glucose. The glucose treatment produced about twice as much cumulative soil-derived carbon dioxide as the unamended permafrost soil over the first seven days after each of three pulses. The ratio refers to soil-derived carbon in each seven-day interval. Methods §2.6 and Figure 4. The researchers measured radiocarbon in respired carbon dioxide on incubation days 15, 105 and 319. In amended samples, the gas contained both soil-derived and substrate-derived carbon. They used stable-isotope partitioning and substrate radiocarbon to estimate the radiocarbon signature of the soil-derived component. Table 2 and Figure 4. In the model fitted jointly to the transition and permafrost layers, the estimated effect of glucose on the radiocarbon signature of soil-derived respired carbon was +115.4‰ relative to the unamended treatment (95% interval 25.1 to 206.3‰). The authors interpreted this as a larger contribution from relatively young soil carbon to the gas released in the jars.

## Findings

### F1: A tracer experiment measures soil carbon release and radiocarbon after thaw

minor / open / confirmed; issue key: eight-mile-lake-tundra-permafrost-and-glucose-priming.

Methods §§2.1–2.3. Four cores from moist acidic tundra near Eight Mile Lake, Alaska, supplied soil from two permafrost depth increments, 65–75 and 75–85 cm. At each depth within each core, separate jars received glucose, cellulose or the unamended treatment. The frozen soil was thawed and pre-incubated before the additions. Each jar was followed through successive pulses. Methods §§2.3–2.5 and Figures 1–2. The investigators measured carbon dioxide and its stable carbon isotope composition after adding labelled glucose. A two-source isotope balance estimated the contributions of native soil carbon and added glucose. The glucose treatment produced about twice as much cumulative soil-derived carbon dioxide as the unamended permafrost soil over the first seven days after each of three pulses. The ratio refers to soil-derived carbon in each seven-day interval. Methods §2.6 and Figure 4. The researchers measured radiocarbon in respired carbon dioxide on incubation days 15, 105 and 319. In amended samples, the gas contained both soil-derived and substrate-derived carbon. They used stable-isotope partitioning and substrate radiocarbon to estimate the radiocarbon signature of the soil-derived component. Table 2 and Figure 4. In the model fitted jointly to the transition and permafrost layers, the estimated effect of glucose on the radiocarbon signature of soil-derived respired carbon was +115.4‰ relative to the unamended treatment (95% interval 25.1 to 206.3‰). The authors interpreted this as a larger contribution from relatively young soil carbon to the gas released in the jars.

## Recommended Actions And Acceptance Checks

### ACT1

Add isotope-partitioned carbon loss and the scope of the deep-layer radiocarbon estimate.

- Verify soil origin, depth bins, four-core allocation and repeated pulses.
- Check the seven-day denominator and the joint deep-layer radiocarbon result.
- Preserve the four preceding graphs and their history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/permafrost__db55a8c6.yaml; Native identity and source attestation | supports | The authors identified both deep increments as tundra permafrost and kept cores frozen until processing. The experiment tested the response after thaw. |
| E2 | https://doi.org/10.1016/j.soilbio.2018.10.009; Methods §§2.1–2.3, site, depth bins and allocation of cores to treatments. | supports | Methods §§2.1–2.3. Four cores from moist acidic tundra near Eight Mile Lake, Alaska, supplied soil from two permafrost depth increments, 65–75 and 75–85 cm. At each depth within each core, separate jars received glucose, cellulose or the unamended treatment. The frozen soil was thawed and pre-incubated before the additions. Each jar was followed through successive pulses. |
| E3 | https://doi.org/10.1016/j.soilbio.2018.10.009; Figures 1–2 and Methods §§2.3–2.5, seven-day glucose-to-control response ratio for soil-derived carbon dioxide. | supports | Methods §§2.3–2.5 and Figures 1–2. The investigators measured carbon dioxide and its stable carbon isotope composition after adding labelled glucose. A two-source isotope balance estimated the contributions of native soil carbon and added glucose. The glucose treatment produced about twice as much cumulative soil-derived carbon dioxide as the unamended permafrost soil over the first seven days after each of three pulses. The ratio refers to soil-derived carbon in each seven-day interval. |
| E4 | https://doi.org/10.1016/j.soilbio.2018.10.009; Methods §2.6 and Figure 4 caption, mixed-source radiocarbon measurement and sampling days. | supports | Methods §2.6 and Figure 4. The researchers measured radiocarbon in respired carbon dioxide on incubation days 15, 105 and 319. In amended samples, the gas contained both soil-derived and substrate-derived carbon. They used stable-isotope partitioning and substrate radiocarbon to estimate the radiocarbon signature of the soil-derived component. |
| E5 | https://doi.org/10.1016/j.soilbio.2018.10.009; Table 2, deep-layer treatment coefficient, and Figure 4. | supports | Table 2 and Figure 4. In the model fitted jointly to the transition and permafrost layers, the estimated effect of glucose on the radiocarbon signature of soil-derived respired carbon was +115.4‰ relative to the unamended treatment (95% interval 25.1 to 206.3‰). The authors interpreted this as a larger contribution from relatively young soil carbon to the gas released in the jars. |

## Limits And Additional Notes

- The experiment used four field cores from one Alaskan tundra site. Both permafrost depth increments within a core, the treatment jars split from that core and repeated measurements belong to the same field replicate.
- The seven-day ratio concerns soil-derived carbon dioxide after each pulse in thawed soil. It cannot be extrapolated to undisturbed frozen soil or the full 409 days.
- The radiocarbon coefficient pools transition and permafrost layers. The measured mix of respired carbon cannot establish the age of a discrete soil carbon pool. The study did not identify individual compounds or organisms responsible for the additional release.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T233503Z-eight-mile-lake-tundra-permafrost-and-glucose-priming
kind: record
repository: CultureBotAI/HabitatMech
title: Glucose increased native carbon release in thawed Eight Mile Lake tundra permafrost
started_at: '2026-12-19T23:33:17.177348Z'
finished_at: '2026-12-19T23:35:03.591287Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the accepted manuscript, its main figures and supplement
    with an independent reading of the time windows, isotope denominators and the
    Table 2 estimate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In thawed soil from four Alaskan tundra cores, glucose increased seven-day
  release of native soil carbon dioxide to about twice the amount in unamended permafrost
  soil. A radiocarbon comparison pooling transition and permafrost layers indicated
  a shift toward relatively young soil carbon in the gas.
source:
  git_revision: 2cd4f7ac4f8cd08f5c9a03373890f3fcca4fe083
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
    sha256: 32a645155975608236f847f66d9e2293dd0e355a6bf9602b30240eae0744cd15
    role: target
  - path: reviews/structured/20261219T054450Z-toolik-and-imnavait-tundra-permafrost-community-profiles/review.yaml
    sha256: ebc61291f59f4d83a10a6293eef35332c6cef302906c488708cd2679c3cf3a40
    role: context
targets:
- target_id: habitatmech:GOLD.83818dd6ed
  label: tundra permafrost
  path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
scope:
  description: The 65–85 cm tundra permafrost layer at Eight Mile Lake and the pooled
    deep-layer radiocarbon contrast.
  selection: The authors identified both deep increments as tundra permafrost and
    kept cores frozen until processing. The experiment tested the response after thaw.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.83818dd6ed
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/permafrost__db55a8c6.yaml
  locator: Native identity and source attestation
  summary: The authors identified both deep increments as tundra permafrost and kept
    cores frozen until processing. The experiment tested the response after thaw.
  snapshot_sha256: 32a645155975608236f847f66d9e2293dd0e355a6bf9602b30240eae0744cd15
  accessed_at: '2026-12-19T23:35:03.591287Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2018.10.009
  locator: Methods §§2.1–2.3, site, depth bins and allocation of cores to treatments.
  summary: Methods §§2.1–2.3. Four cores from moist acidic tundra near Eight Mile
    Lake, Alaska, supplied soil from two permafrost depth increments, 65–75 and 75–85
    cm. At each depth within each core, separate jars received glucose, cellulose
    or the unamended treatment. The frozen soil was thawed and pre-incubated before
    the additions. Each jar was followed through successive pulses.
  snapshot_sha256: 2c58de546c4c3e79b427fcd3729fc523c686610a6bd5ef6207f1e4f5dee98f3d
  accessed_at: '2026-12-19T23:35:03.591287Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2018.10.009
  locator: Figures 1–2 and Methods §§2.3–2.5, seven-day glucose-to-control response
    ratio for soil-derived carbon dioxide.
  summary: Methods §§2.3–2.5 and Figures 1–2. The investigators measured carbon dioxide
    and its stable carbon isotope composition after adding labelled glucose. A two-source
    isotope balance estimated the contributions of native soil carbon and added glucose.
    The glucose treatment produced about twice as much cumulative soil-derived carbon
    dioxide as the unamended permafrost soil over the first seven days after each
    of three pulses. The ratio refers to soil-derived carbon in each seven-day interval.
  snapshot_sha256: 2c58de546c4c3e79b427fcd3729fc523c686610a6bd5ef6207f1e4f5dee98f3d
  accessed_at: '2026-12-19T23:35:03.591287Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2018.10.009
  locator: Methods §2.6 and Figure 4 caption, mixed-source radiocarbon measurement
    and sampling days.
  summary: Methods §2.6 and Figure 4. The researchers measured radiocarbon in respired
    carbon dioxide on incubation days 15, 105 and 319. In amended samples, the gas
    contained both soil-derived and substrate-derived carbon. They used stable-isotope
    partitioning and substrate radiocarbon to estimate the radiocarbon signature of
    the soil-derived component.
  snapshot_sha256: 2c58de546c4c3e79b427fcd3729fc523c686610a6bd5ef6207f1e4f5dee98f3d
  accessed_at: '2026-12-19T23:35:03.591287Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2018.10.009
  locator: Table 2, deep-layer treatment coefficient, and Figure 4.
  summary: Table 2 and Figure 4. In the model fitted jointly to the transition and
    permafrost layers, the estimated effect of glucose on the radiocarbon signature
    of soil-derived respired carbon was +115.4‰ relative to the unamended treatment
    (95% interval 25.1 to 206.3‰). The authors interpreted this as a larger contribution
    from relatively young soil carbon to the gas released in the jars.
  snapshot_sha256: 2c58de546c4c3e79b427fcd3729fc523c686610a6bd5ef6207f1e4f5dee98f3d
  accessed_at: '2026-12-19T23:35:03.591287Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__db55a8c6.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/eight-mile-lake-tundra-permafrost-and-glucose-priming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/eight-mile-lake-tundra-permafrost-and-glucose-priming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/eight-mile-lake-tundra-permafrost-and-glucose-priming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Does adding glucose change the amount and radiocarbon signature of native
    carbon respired after thaw?
  outcome: supported
  summary: Methods §§2.1–2.3. Four cores from moist acidic tundra near Eight Mile
    Lake, Alaska, supplied soil from two permafrost depth increments, 65–75 and 75–85
    cm. At each depth within each core, separate jars received glucose, cellulose
    or the unamended treatment. The frozen soil was thawed and pre-incubated before
    the additions. Each jar was followed through successive pulses. Methods §§2.3–2.5
    and Figures 1–2. The investigators measured carbon dioxide and its stable carbon
    isotope composition after adding labelled glucose. A two-source isotope balance
    estimated the contributions of native soil carbon and added glucose. The glucose
    treatment produced about twice as much cumulative soil-derived carbon dioxide
    as the unamended permafrost soil over the first seven days after each of three
    pulses. The ratio refers to soil-derived carbon in each seven-day interval. Methods
    §2.6 and Figure 4. The researchers measured radiocarbon in respired carbon dioxide
    on incubation days 15, 105 and 319. In amended samples, the gas contained both
    soil-derived and substrate-derived carbon. They used stable-isotope partitioning
    and substrate radiocarbon to estimate the radiocarbon signature of the soil-derived
    component. Table 2 and Figure 4. In the model fitted jointly to the transition
    and permafrost layers, the estimated effect of glucose on the radiocarbon signature
    of soil-derived respired carbon was +115.4‰ relative to the unamended treatment
    (95% interval 25.1 to 206.3‰). The authors interpreted this as a larger contribution
    from relatively young soil carbon to the gas released in the jars.
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: eight-mile-lake-tundra-permafrost-and-glucose-priming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A tracer experiment measures soil carbon release and radiocarbon after thaw
  description: Methods §§2.1–2.3. Four cores from moist acidic tundra near Eight Mile
    Lake, Alaska, supplied soil from two permafrost depth increments, 65–75 and 75–85
    cm. At each depth within each core, separate jars received glucose, cellulose
    or the unamended treatment. The frozen soil was thawed and pre-incubated before
    the additions. Each jar was followed through successive pulses. Methods §§2.3–2.5
    and Figures 1–2. The investigators measured carbon dioxide and its stable carbon
    isotope composition after adding labelled glucose. A two-source isotope balance
    estimated the contributions of native soil carbon and added glucose. The glucose
    treatment produced about twice as much cumulative soil-derived carbon dioxide
    as the unamended permafrost soil over the first seven days after each of three
    pulses. The ratio refers to soil-derived carbon in each seven-day interval. Methods
    §2.6 and Figure 4. The researchers measured radiocarbon in respired carbon dioxide
    on incubation days 15, 105 and 319. In amended samples, the gas contained both
    soil-derived and substrate-derived carbon. They used stable-isotope partitioning
    and substrate radiocarbon to estimate the radiocarbon signature of the soil-derived
    component. Table 2 and Figure 4. In the model fitted jointly to the transition
    and permafrost layers, the estimated effect of glucose on the radiocarbon signature
    of soil-derived respired carbon was +115.4‰ relative to the unamended treatment
    (95% interval 25.1 to 206.3‰). The authors interpreted this as a larger contribution
    from relatively young soil carbon to the gas released in the jars.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add isotope-partitioned carbon loss and the scope of the deep-layer
    radiocarbon estimate.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify soil origin, depth bins, four-core allocation and repeated pulses.
  - Check the seven-day denominator and the joint deep-layer radiocarbon result.
  - Preserve the four preceding graphs and their history.
  target_ids:
  - habitatmech:GOLD.83818dd6ed
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__db55a8c6.yaml
    role: Authoritative study graph
limitations:
- The experiment used four field cores from one Alaskan tundra site. Both permafrost
  depth increments within a core, the treatment jars split from that core and repeated
  measurements belong to the same field replicate.
- The seven-day ratio concerns soil-derived carbon dioxide after each pulse in thawed
  soil. It cannot be extrapolated to undisturbed frozen soil or the full 409 days.
- The radiocarbon coefficient pools transition and permafrost layers. The measured
  mix of respired carbon cannot establish the age of a discrete soil carbon pool.
  The study did not identify individual compounds or organisms responsible for the
  additional release.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T054450Z-toolik-and-imnavait-tundra-permafrost-community-profiles
  relationship: follows_up
```
