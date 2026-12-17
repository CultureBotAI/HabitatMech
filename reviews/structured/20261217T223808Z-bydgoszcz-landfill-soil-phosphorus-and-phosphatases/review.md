# Review phosphorus availability and phosphatase activity in Bydgoszcz landfill topsoil

- Review: 20261217T223808Z-bydgoszcz-landfill-soil-phosphorus-and-phosphatases
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:35:10.612309Z
- Finished UTC: 2026-12-17T22:38:08.104457Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Autumn topsoil beside the active basin contained 54.62 mg extractable P per kg, compared with 16.70 on the closed sector. The ordering of those two sampled positions for alkaline phosphatase activity reversed between spring and autumn. Acid phosphatase shared a statistical group at the two positions on both visits.

## Scope And Provenance

Within-landfill differences in extractable phosphorus and two potential phosphatase activities across two seasonal visits.

Selection: Lemanowicz and colleagues sampled the grass-covered mineral topsoil of a municipal landfill near Bydgoszcz, Poland. S2 was on a sector closed two years earlier. S4 was beside the basin of a sector that had operated for two years. Both locations match the GOLD landfill soil path. The offsite control and cropland locations are separate comparisons.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 292469c94f617d239195dd25d7e4693cc834ca6c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.de8a7c8184 | data/habitats/terrestrial/landfill__170b6252.yaml | generated | landfill soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.de8a7c8184 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.de8a7c8184 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.de8a7c8184 | The native validation passed. |

## Scientific And Domain Assessments

### Phosphorus and phosphatase activities in topsoil at the Bydgoszcz landfill

evidence: supported. Targets: habitatmech:GOLD.de8a7c8184.

Lemanowicz and colleagues sampled the grass-covered mineral topsoil of a municipal landfill near Bydgoszcz, Poland. S2 was on a sector closed two years earlier. S4 was beside the basin of a sector that had operated for two years. Both locations match the GOLD landfill soil path. The offsite control and cropland locations are separate comparisons. In spring and autumn 2018 the researchers sampled eight positions on the landfill and two outside it. At each position and visit they combined ten 0–20 cm soil increments into one composite. The P analyses and enzyme assays were performed in triplicate. The paper reports means ±SD and compares locations within each seasonal column using Tukey’s test at P&lt;0.05. In spring, extractable P at S2 and S4 was 30.13±0.37 and 28.34±0.61 mg kg⁻¹, respectively. Both carried group a. In autumn it was 16.70±0.26 at S2 (d) and 54.62±1.13 mg kg⁻¹ at S4 (a). The authors measured Egner–Riehm extractable P in the sampled soil (Table 2). In spring, S2 and S4 had alkaline phosphatase activities of 1.43±0.07 (a) and 1.19±0.02 (b), respectively. In autumn, S2 was lower at 0.957±0.03 (c) and S4 higher at 1.87±0.06 (a). The Results give the unit as mM pNP kg⁻¹ h⁻¹, based on p-nitrophenol release in assays of collected soil (Table 5). For acid phosphatase, S2 and S4 were 2.93±0.04 and 2.69±0.03 in spring (both a), and 3.26±0.02 and 3.50±0.05 in autumn (ab and a), in the reported mM pNP kg⁻¹ h⁻¹. The two locations shared a Tukey group in both seasons. Table 5 thus gives a narrower result than the prose claim of a spring maximum at S4. Each named setting had a single field composite on each visit. Analytical triplicates measure within-sample variation. The seasonal columns carry tests among sampled locations. Their letters give neither a within-location test across time nor an independent test of sector age. The assays estimate the capacity of the collected whole soil to hydrolyze the test substrate. The study did not partition plant and microbial contributions or measure phosphorus release in the field.

## Findings

### F1: Two landfill topsoil positions differed in autumn extractable P and showed opposite seasonal ordering for alkaline phosphatase

minor / open / confirmed; issue key: bydgoszcz-landfill-soil-phosphorus-and-phosphatases.

Autumn topsoil beside the active basin contained 54.62 mg extractable P per kg, compared with 16.70 on the closed sector. The ordering of those two sampled positions for alkaline phosphatase activity reversed between spring and autumn. Acid phosphatase shared a statistical group at the two positions on both visits.

## Recommended Actions And Acceptance Checks

### ACT1

Record the sampled topsoil comparisons, including the shared acid phosphatase groups.

- Preserve the GOLD landfill soil definition, attestation, three earlier graphs and existing history.
- Identify the ten increments per field composite, analytical triplicates, seasons and letter-test scope.
- Retain the spring and autumn results, including the overlapping acid phosphatase groups, with whole-soil assay units.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.de8a7c8184; Native GOLD landfill soil path and three earlier graphs. | supports | Lemanowicz and colleagues sampled the grass-covered mineral topsoil of a municipal landfill near Bydgoszcz, Poland. S2 was on a sector closed two years earlier. S4 was beside the basin of a sector that had operated for two years. Both locations match the GOLD landfill soil path. The offsite control and cropland locations are separate comparisons. |
| E2 | DOI:10.3390/min13010047; Original article §§2.2–2.3 and Fig. 1. | supports | In spring and autumn 2018 the researchers sampled eight positions on the landfill and two outside it. At each position and visit they combined ten 0–20 cm soil increments into one composite. The P analyses and enzyme assays were performed in triplicate. The paper reports means ±SD and compares locations within each seasonal column using Tukey’s test at P&lt;0.05. |
| E3 | DOI:10.3390/min13010047; Original Table 2, S2 and S4, spring and autumn P. | supports | In spring, extractable P at S2 and S4 was 30.13±0.37 and 28.34±0.61 mg kg⁻¹, respectively. Both carried group a. In autumn it was 16.70±0.26 at S2 (d) and 54.62±1.13 mg kg⁻¹ at S4 (a). The authors measured Egner–Riehm extractable P in the sampled soil (Table 2). |
| E4 | DOI:10.3390/min13010047; Original Table 5, S2 and S4 for both phosphatases, and Results. | supports | In spring, S2 and S4 had alkaline phosphatase activities of 1.43±0.07 (a) and 1.19±0.02 (b), respectively. In autumn, S2 was lower at 0.957±0.03 (c) and S4 higher at 1.87±0.06 (a). The Results give the unit as mM pNP kg⁻¹ h⁻¹, based on p-nitrophenol release in assays of collected soil (Table 5). For acid phosphatase, S2 and S4 were 2.93±0.04 and 2.69±0.03 in spring (both a), and 3.26±0.02 and 3.50±0.05 in autumn (ab and a), in the reported mM pNP kg⁻¹ h⁻¹. The two locations shared a Tukey group in both seasons. Table 5 thus gives a narrower result than the prose claim of a spring maximum at S4. Each named setting had a single field composite on each visit. Analytical triplicates measure within-sample variation. The seasonal columns carry tests among sampled locations. Their letters give neither a within-location test across time nor an independent test of sector age. The assays estimate the capacity of the collected whole soil to hydrolyze the test substrate. The study did not partition plant and microbial contributions or measure phosphorus release in the field. |

## Limits And Additional Notes

- Each named setting had a single field composite on each visit. Analytical triplicates measure within-sample variation. The seasonal columns carry tests among sampled locations. Their letters give neither a within-location test across time nor an independent test of sector age. The assays estimate the capacity of the collected whole soil to hydrolyze the test substrate. The study did not partition plant and microbial contributions or measure phosphorus release in the field.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T223808Z-bydgoszcz-landfill-soil-phosphorus-and-phosphatases
kind: record
repository: CultureBotAI/HabitatMech
title: Review phosphorus availability and phosphatase activity in Bydgoszcz landfill
  topsoil
started_at: '2026-12-17T22:35:10.612309Z'
finished_at: '2026-12-17T22:38:08.104457Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the primary XML and PDF, independently reproduced
    the S2 and S4 cells and checked their within-season Tukey letters with another
    reader. I checked the frozen GOLD material and earlier study files against the
    principal.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Autumn topsoil beside the active basin contained 54.62 mg extractable P per
  kg, compared with 16.70 on the closed sector. The ordering of those two sampled
  positions for alkaline phosphatase activity reversed between spring and autumn.
  Acid phosphatase shared a statistical group at the two positions on both visits.
source:
  git_revision: 292469c94f617d239195dd25d7e4693cc834ca6c
  state: git_commit
  inputs:
  - path: curation/causal_graphs/landfill__170b6252.yaml
    sha256: e2a3c92ef73cdae49ce193c375c1a972e2047a5f0180165dc8b4fd208091bb3a
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/landfill__170b6252.yaml
    sha256: 9110fa38fad368a2ff49cbf258e6c618614a683e0ef7aea5544380ac6e563266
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
  - path: reviews/structured/20261216T232623Z-sudokwon-landfill-topsoil-amendment/review.yaml
    sha256: 098689b123d9e25f8a16c6440e6fda9571b58d4fa4cc101f913ced0e8a1fbc7b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.de8a7c8184
  label: landfill soil
  path: data/habitats/terrestrial/landfill__170b6252.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Authoritative study graph
scope:
  description: Within-landfill differences in extractable phosphorus and two potential
    phosphatase activities across two seasonal visits.
  selection: Lemanowicz and colleagues sampled the grass-covered mineral topsoil of
    a municipal landfill near Bydgoszcz, Poland. S2 was on a sector closed two years
    earlier. S4 was beside the basin of a sector that had operated for two years.
    Both locations match the GOLD landfill soil path. The offsite control and cropland
    locations are separate comparisons.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.de8a7c8184
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.de8a7c8184
  locator: Native GOLD landfill soil path and three earlier graphs.
  summary: Lemanowicz and colleagues sampled the grass-covered mineral topsoil of
    a municipal landfill near Bydgoszcz, Poland. S2 was on a sector closed two years
    earlier. S4 was beside the basin of a sector that had operated for two years.
    Both locations match the GOLD landfill soil path. The offsite control and cropland
    locations are separate comparisons.
  snapshot_sha256: 9110fa38fad368a2ff49cbf258e6c618614a683e0ef7aea5544380ac6e563266
  accessed_at: '2026-12-17T22:38:08.104457Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/min13010047
  locator: Original article §§2.2–2.3 and Fig. 1.
  summary: In spring and autumn 2018 the researchers sampled eight positions on the
    landfill and two outside it. At each position and visit they combined ten 0–20
    cm soil increments into one composite. The P analyses and enzyme assays were performed
    in triplicate. The paper reports means ±SD and compares locations within each
    seasonal column using Tukey’s test at P<0.05.
  snapshot_sha256: 9e4a4ef75f1b4ba7349a05b248ec3118b45df140c03cc9e17dc7850e2ed84620
  accessed_at: '2026-12-17T22:38:08.104457Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/min13010047
  locator: Original Table 2, S2 and S4, spring and autumn P.
  summary: In spring, extractable P at S2 and S4 was 30.13±0.37 and 28.34±0.61 mg
    kg⁻¹, respectively. Both carried group a. In autumn it was 16.70±0.26 at S2 (d)
    and 54.62±1.13 mg kg⁻¹ at S4 (a). The authors measured Egner–Riehm extractable
    P in the sampled soil (Table 2).
  snapshot_sha256: ee0a3c91610d813798e17c5278985093bf9f28d71612e99d3a9626cdd5893870
  accessed_at: '2026-12-17T22:38:08.104457Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3390/min13010047
  locator: Original Table 5, S2 and S4 for both phosphatases, and Results.
  summary: In spring, S2 and S4 had alkaline phosphatase activities of 1.43±0.07 (a)
    and 1.19±0.02 (b), respectively. In autumn, S2 was lower at 0.957±0.03 (c) and
    S4 higher at 1.87±0.06 (a). The Results give the unit as mM pNP kg⁻¹ h⁻¹, based
    on p-nitrophenol release in assays of collected soil (Table 5). For acid phosphatase,
    S2 and S4 were 2.93±0.04 and 2.69±0.03 in spring (both a), and 3.26±0.02 and 3.50±0.05
    in autumn (ab and a), in the reported mM pNP kg⁻¹ h⁻¹. The two locations shared
    a Tukey group in both seasons. Table 5 thus gives a narrower result than the prose
    claim of a spring maximum at S4. Each named setting had a single field composite
    on each visit. Analytical triplicates measure within-sample variation. The seasonal
    columns carry tests among sampled locations. Their letters give neither a within-location
    test across time nor an independent test of sector age. The assays estimate the
    capacity of the collected whole soil to hydrolyze the test substrate. The study
    did not partition plant and microbial contributions or measure phosphorus release
    in the field.
  snapshot_sha256: 0beae6b94647d6b20706f907dc4ce82a68e48ab0b0be584600f1a0112181aaaa
  accessed_at: '2026-12-17T22:38:08.104457Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/landfill__170b6252.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bydgoszcz-landfill-soil-phosphorus-and-phosphatases/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bydgoszcz-landfill-soil-phosphorus-and-phosphatases/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/bydgoszcz-landfill-soil-phosphorus-and-phosphatases/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Phosphorus and phosphatase activities in topsoil at the Bydgoszcz landfill
  outcome: supported
  summary: Lemanowicz and colleagues sampled the grass-covered mineral topsoil of
    a municipal landfill near Bydgoszcz, Poland. S2 was on a sector closed two years
    earlier. S4 was beside the basin of a sector that had operated for two years.
    Both locations match the GOLD landfill soil path. The offsite control and cropland
    locations are separate comparisons. In spring and autumn 2018 the researchers
    sampled eight positions on the landfill and two outside it. At each position and
    visit they combined ten 0–20 cm soil increments into one composite. The P analyses
    and enzyme assays were performed in triplicate. The paper reports means ±SD and
    compares locations within each seasonal column using Tukey’s test at P<0.05. In
    spring, extractable P at S2 and S4 was 30.13±0.37 and 28.34±0.61 mg kg⁻¹, respectively.
    Both carried group a. In autumn it was 16.70±0.26 at S2 (d) and 54.62±1.13 mg
    kg⁻¹ at S4 (a). The authors measured Egner–Riehm extractable P in the sampled
    soil (Table 2). In spring, S2 and S4 had alkaline phosphatase activities of 1.43±0.07
    (a) and 1.19±0.02 (b), respectively. In autumn, S2 was lower at 0.957±0.03 (c)
    and S4 higher at 1.87±0.06 (a). The Results give the unit as mM pNP kg⁻¹ h⁻¹,
    based on p-nitrophenol release in assays of collected soil (Table 5). For acid
    phosphatase, S2 and S4 were 2.93±0.04 and 2.69±0.03 in spring (both a), and 3.26±0.02
    and 3.50±0.05 in autumn (ab and a), in the reported mM pNP kg⁻¹ h⁻¹. The two locations
    shared a Tukey group in both seasons. Table 5 thus gives a narrower result than
    the prose claim of a spring maximum at S4. Each named setting had a single field
    composite on each visit. Analytical triplicates measure within-sample variation.
    The seasonal columns carry tests among sampled locations. Their letters give neither
    a within-location test across time nor an independent test of sector age. The
    assays estimate the capacity of the collected whole soil to hydrolyze the test
    substrate. The study did not partition plant and microbial contributions or measure
    phosphorus release in the field.
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bydgoszcz-landfill-soil-phosphorus-and-phosphatases
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two landfill topsoil positions differed in autumn extractable P and showed
    opposite seasonal ordering for alkaline phosphatase
  description: Autumn topsoil beside the active basin contained 54.62 mg extractable
    P per kg, compared with 16.70 on the closed sector. The ordering of those two
    sampled positions for alkaline phosphatase activity reversed between spring and
    autumn. Acid phosphatase shared a statistical group at the two positions on both
    visits.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the sampled topsoil comparisons, including the shared acid phosphatase
    groups.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the GOLD landfill soil definition, attestation, three earlier graphs
    and existing history.
  - Identify the ten increments per field composite, analytical triplicates, seasons
    and letter-test scope.
  - Retain the spring and autumn results, including the overlapping acid phosphatase
    groups, with whole-soil assay units.
  target_ids:
  - habitatmech:GOLD.de8a7c8184
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/landfill__170b6252.yaml
    role: Authoritative study graph
limitations:
- Each named setting had a single field composite on each visit. Analytical triplicates
  measure within-sample variation. The seasonal columns carry tests among sampled
  locations. Their letters give neither a within-location test across time nor an
  independent test of sector age. The assays estimate the capacity of the collected
  whole soil to hydrolyze the test substrate. The study did not partition plant and
  microbial contributions or measure phosphorus release in the field.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T232623Z-sudokwon-landfill-topsoil-amendment
  relationship: follows_up
```
