# Review gas production from Hudson Bay palsa permafrost peat

- Review: 20261218T001255Z-hudson-bay-palsa-permafrost-peat-gas-production
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:10:50.948930Z
- Finished UTC: 2026-12-18T00:12:55.335957Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thawed peat from below the palsa active layer accumulated more methane and carbon dioxide at 14 °C than at 4 °C over 225 days. At 4 °C the active-layer material produced more carbon dioxide than the frozen-source peat.

## Scope And Provenance

Laboratory gas production of peat recovered frozen from Hudson Bay Lowlands palsas and a comparison with its overlying active layer.

Selection: Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one palsa. In late August the investigators collected the thawed active layer (32–45 cm) and cored underlying frozen peat with segregated ice down to mineral sediment, reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground within 2 m of the palsa margins. The native owner covers the field-frozen palsa peat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 73b1e01feac5ceb0c79e84b9267c55a5c3935c85.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.78b905bd97 | data/habitats/terrestrial/peat_permafrost.yaml | generated | palsa peat permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.78b905bd97 | The native validation passed. |

## Scientific And Domain Assessments

### Anoxic gas production from field-frozen palsa peat in the Hudson Bay Lowlands

evidence: supported. Targets: habitatmech:GOLD.78b905bd97.

Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one palsa. In late August the investigators collected the thawed active layer (32–45 cm) and cored underlying frozen peat with segregated ice down to mineral sediment, reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground within 2 m of the palsa margins. The native owner covers the field-frozen palsa peat. The sampled cores were split into approximately 10-cm intervals and four subsamples per horizon. Thawed material was compared at 4 and 14 °C during 225 days of anoxic incubation. The authors divided the terminal amount of each headspace gas by 225 to express average production in µg gas per g dry peat per day. Five fields, depth intervals, subsamples and repeated gas measurements supplied different levels of replication. The investigators’ archive (DOI 10.6084/m9.figshare.14546823.v1, Anaerobic incubation data, X/Y) records ten matched PT-labeled depth intervals from four palsa profiles in both temperature arms. These intervals lie below the respective active layers, spanning 35–82 cm across sites. The sheet key uses PF for permafrost, whereas the observation rows use PT. Only PT rows enter the frozen-source reduction. Other rows carry IS, SD, SLT and TK+SLT codes. Each retained interval has equal weight, so more deeply sampled profiles contribute more rows. At 4 and 14 °C, respectively, mean terminal CH₄ for these ten intervals was 30.675 and 610.560 µg/g dry peat, equivalent to 0.136 and 2.714 µg CH₄ g⁻¹ d⁻¹. The corresponding CO₂ means were 649.891 and 1,281.989 µg/g dry peat, equivalent to 2.888 and 5.698 µg CO₂ g⁻¹ d⁻¹. Table 3 separately reports calculated Q₁₀ values of 25.3 for CH₄ and 1.9 for CO₂ for the authors’ permafrost category. At 4 °C the 20 AL rows from five sites averaged 0.0093 µg CH₄ and 4.198 µg CO₂ g⁻¹ dry peat d⁻¹. The 14 unmixed TK rows from three sites averaged 0.990 and 6.379 in the same units. Section 3.4.1 compares the authors’ peat classes across depth subsamples. Active layer vs permafrost CH₄ gave P=0.79, fen vs permafrost CH₄ P=0.03, and greater active-layer than permafrost CO₂ P=0.003. The three-class omnibus P values were 0.002 for CH₄ and 0.006 for CO₂. These tests cover the authors’ classes across depths. Figure 8B and D display the same CO₂ box and outlier positions at the two temperatures, although the archived measurements differ. Numerical comparisons here use the deposited endpoints. The article reports no PT-only or depth-specific temperature test. The authors also conducted a separate seven-day field-moisture incubation. The 225-day jar measurements do not quantify field peat emissions.

## Findings

### F1: Thawed palsa peat showed temperature-dependent anoxic gas production

minor / open / confirmed; issue key: hudson-bay-palsa-permafrost-peat-gas-production.

Thawed peat from below the palsa active layer accumulated more methane and carbon dioxide at 14 °C than at 4 °C over 225 days. At 4 °C the active-layer material produced more carbon dioxide than the frozen-source peat.

## Recommended Actions And Acceptance Checks

### ACT1

Record the frozen source, temperature-specific methane and carbon dioxide results and the separate active-layer comparison.

- Preserve the three earlier studies and native permafrost source assertion.
- Verify the archived terminal gas data, dry-mass denominator, division by time and depth rows used.
- Distinguish incubation responses, original peat-type tests, calculated temperature coefficients and field emissions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.78b905bd97; Native GOLD Palsa &gt; Peat permafrost path and existing graphs. | supports | Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one palsa. In late August the investigators collected the thawed active layer (32–45 cm) and cored underlying frozen peat with segregated ice down to mineral sediment, reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground within 2 m of the palsa margins. The native owner covers the field-frozen palsa peat. |
| E2 | DOI:10.1029/2021GB006954; Sections 2.1–2.3 and 2.6, pp. 4–7. | supports | Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one palsa. In late August the investigators collected the thawed active layer (32–45 cm) and cored underlying frozen peat with segregated ice down to mineral sediment, reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground within 2 m of the palsa margins. The native owner covers the field-frozen palsa peat. The sampled cores were split into approximately 10-cm intervals and four subsamples per horizon. Thawed material was compared at 4 and 14 °C during 225 days of anoxic incubation. The authors divided the terminal amount of each headspace gas by 225 to express average production in µg gas per g dry peat per day. Five fields, depth intervals, subsamples and repeated gas measurements supplied different levels of replication. |
| E3 | DOI:10.6084/m9.figshare.14546823.v1; Original workbook, Anaerobic incubation data, sample labels and day-225 columns X and Y. | supports | The investigators’ archive (DOI 10.6084/m9.figshare.14546823.v1, Anaerobic incubation data, X/Y) records ten matched PT-labeled depth intervals from four palsa profiles in both temperature arms. These intervals lie below the respective active layers, spanning 35–82 cm across sites. The sheet key uses PF for permafrost, whereas the observation rows use PT. Only PT rows enter the frozen-source reduction. Other rows carry IS, SD, SLT and TK+SLT codes. Each retained interval has equal weight, so more deeply sampled profiles contribute more rows. At 4 and 14 °C, respectively, mean terminal CH₄ for these ten intervals was 30.675 and 610.560 µg/g dry peat, equivalent to 0.136 and 2.714 µg CH₄ g⁻¹ d⁻¹. The corresponding CO₂ means were 649.891 and 1,281.989 µg/g dry peat, equivalent to 2.888 and 5.698 µg CO₂ g⁻¹ d⁻¹. Table 3 separately reports calculated Q₁₀ values of 25.3 for CH₄ and 1.9 for CO₂ for the authors’ permafrost category. |
| E4 | DOI:10.1029/2021GB006954; Results §§3.4.1 and 3.4.3, Fig. 8A–D and Table 3. | supports | At 4 °C the 20 AL rows from five sites averaged 0.0093 µg CH₄ and 4.198 µg CO₂ g⁻¹ dry peat d⁻¹. The 14 unmixed TK rows from three sites averaged 0.990 and 6.379 in the same units. Section 3.4.1 compares the authors’ peat classes across depth subsamples. Active layer vs permafrost CH₄ gave P=0.79, fen vs permafrost CH₄ P=0.03, and greater active-layer than permafrost CO₂ P=0.003. The three-class omnibus P values were 0.002 for CH₄ and 0.006 for CO₂. These tests cover the authors’ classes across depths. Figure 8B and D display the same CO₂ box and outlier positions at the two temperatures, although the archived measurements differ. Numerical comparisons here use the deposited endpoints. The article reports no PT-only or depth-specific temperature test. The authors also conducted a separate seven-day field-moisture incubation. The 225-day jar measurements do not quantify field peat emissions. |

## Limits And Additional Notes

- Figure 8B and D display the same CO₂ box and outlier positions at the two temperatures, although the archived measurements differ. Numerical comparisons here use the deposited endpoints. The article reports no PT-only or depth-specific temperature test. The authors also conducted a separate seven-day field-moisture incubation. The 225-day jar measurements do not quantify field peat emissions.
- The investigators’ archive (DOI 10.6084/m9.figshare.14546823.v1, Anaerobic incubation data, X/Y) records ten matched PT-labeled depth intervals from four palsa profiles in both temperature arms. These intervals lie below the respective active layers, spanning 35–82 cm across sites. The sheet key uses PF for permafrost, whereas the observation rows use PT. Only PT rows enter the frozen-source reduction. Other rows carry IS, SD, SLT and TK+SLT codes. Each retained interval has equal weight, so more deeply sampled profiles contribute more rows.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T001255Z-hudson-bay-palsa-permafrost-peat-gas-production
kind: record
repository: CultureBotAI/HabitatMech
title: Review gas production from Hudson Bay palsa permafrost peat
started_at: '2026-12-18T00:10:50.948930Z'
finished_at: '2026-12-18T00:12:55.335957Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the native frozen-peat owner, the previous studies,
    the current resolved alias and parent dispositions, the field source and nested
    sampling in the original article, both gas columns in the original archive and
    an independent calculation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Thawed peat from below the palsa active layer accumulated more methane and
  carbon dioxide at 14 °C than at 4 °C over 225 days. At 4 °C the active-layer material
  produced more carbon dioxide than the frozen-source peat.
source:
  git_revision: 73b1e01feac5ceb0c79e84b9267c55a5c3935c85
  state: git_commit
  inputs:
  - path: curation/causal_graphs/peat_permafrost.yaml
    sha256: 60d5d026d821bf878c6a096081ff590b9cf1e8e07fbfa0d827a6bc28ecdd460e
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
  - path: data/habitats/terrestrial/peat_permafrost.yaml
    sha256: aedb5835155e7850236f824cdbcaa928e8051956a0f8620bb37ff2efe24f149b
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
  - path: reviews/structured/20261217T004315Z-palsa-field-snow/review.yaml
    sha256: 3f5f3b4047ec0b9d0a636cc09da750e7f09506c61ade5fdaef01e79729f3a24f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.78b905bd97
  label: palsa peat permafrost
  path: data/habitats/terrestrial/peat_permafrost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
scope:
  description: Laboratory gas production of peat recovered frozen from Hudson Bay
    Lowlands palsas and a comparison with its overlying active layer.
  selection: Kirkwood et al. sampled five palsa fields about 10 km apart in Polar
    Bear Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed
    one palsa. In late August the investigators collected the thawed active layer
    (32–45 cm) and cored underlying frozen peat with segregated ice down to mineral
    sediment, reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent
    ground within 2 m of the palsa margins. The native owner covers the field-frozen
    palsa peat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.78b905bd97
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.78b905bd97
  locator: Native GOLD Palsa > Peat permafrost path and existing graphs.
  summary: Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear
    Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one
    palsa. In late August the investigators collected the thawed active layer (32–45
    cm) and cored underlying frozen peat with segregated ice down to mineral sediment,
    reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground
    within 2 m of the palsa margins. The native owner covers the field-frozen palsa
    peat.
  snapshot_sha256: aedb5835155e7850236f824cdbcaa928e8051956a0f8620bb37ff2efe24f149b
  accessed_at: '2026-12-18T00:12:55.335957Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1029/2021GB006954
  locator: Sections 2.1–2.3 and 2.6, pp. 4–7.
  summary: Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear
    Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one
    palsa. In late August the investigators collected the thawed active layer (32–45
    cm) and cored underlying frozen peat with segregated ice down to mineral sediment,
    reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground
    within 2 m of the palsa margins. The native owner covers the field-frozen palsa
    peat. The sampled cores were split into approximately 10-cm intervals and four
    subsamples per horizon. Thawed material was compared at 4 and 14 °C during 225
    days of anoxic incubation. The authors divided the terminal amount of each headspace
    gas by 225 to express average production in µg gas per g dry peat per day. Five
    fields, depth intervals, subsamples and repeated gas measurements supplied different
    levels of replication.
  snapshot_sha256: 4df3a8063438c5e9b06c096816a38a49a090ce03022730445d88878c8e67eeca
  accessed_at: '2026-12-18T00:12:55.335957Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.6084/m9.figshare.14546823.v1
  locator: Original workbook, Anaerobic incubation data, sample labels and day-225
    columns X and Y.
  summary: The investigators’ archive (DOI 10.6084/m9.figshare.14546823.v1, Anaerobic
    incubation data, X/Y) records ten matched PT-labeled depth intervals from four
    palsa profiles in both temperature arms. These intervals lie below the respective
    active layers, spanning 35–82 cm across sites. The sheet key uses PF for permafrost,
    whereas the observation rows use PT. Only PT rows enter the frozen-source reduction.
    Other rows carry IS, SD, SLT and TK+SLT codes. Each retained interval has equal
    weight, so more deeply sampled profiles contribute more rows. At 4 and 14 °C,
    respectively, mean terminal CH₄ for these ten intervals was 30.675 and 610.560
    µg/g dry peat, equivalent to 0.136 and 2.714 µg CH₄ g⁻¹ d⁻¹. The corresponding
    CO₂ means were 649.891 and 1,281.989 µg/g dry peat, equivalent to 2.888 and 5.698
    µg CO₂ g⁻¹ d⁻¹. Table 3 separately reports calculated Q₁₀ values of 25.3 for CH₄
    and 1.9 for CO₂ for the authors’ permafrost category.
  snapshot_sha256: 652b9615c364776ddebd3cb6e57526fa065175d6b40d3ec1cf295ac9847087f7
  accessed_at: '2026-12-18T00:12:55.335957Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1029/2021GB006954
  locator: Results §§3.4.1 and 3.4.3, Fig. 8A–D and Table 3.
  summary: At 4 °C the 20 AL rows from five sites averaged 0.0093 µg CH₄ and 4.198
    µg CO₂ g⁻¹ dry peat d⁻¹. The 14 unmixed TK rows from three sites averaged 0.990
    and 6.379 in the same units. Section 3.4.1 compares the authors’ peat classes
    across depth subsamples. Active layer vs permafrost CH₄ gave P=0.79, fen vs permafrost
    CH₄ P=0.03, and greater active-layer than permafrost CO₂ P=0.003. The three-class
    omnibus P values were 0.002 for CH₄ and 0.006 for CO₂. These tests cover the authors’
    classes across depths. Figure 8B and D display the same CO₂ box and outlier positions
    at the two temperatures, although the archived measurements differ. Numerical
    comparisons here use the deposited endpoints. The article reports no PT-only or
    depth-specific temperature test. The authors also conducted a separate seven-day
    field-moisture incubation. The 225-day jar measurements do not quantify field
    peat emissions.
  snapshot_sha256: 3e4f2c2752100e391f86df99c5fa680653c733a8e7b0a765722cf821761f775b
  accessed_at: '2026-12-18T00:12:55.335957Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat_permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hudson-bay-palsa-permafrost-peat-gas-production/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hudson-bay-palsa-permafrost-peat-gas-production/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hudson-bay-palsa-permafrost-peat-gas-production/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.78b905bd97
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Anoxic gas production from field-frozen palsa peat in the Hudson Bay Lowlands
  outcome: supported
  summary: Kirkwood et al. sampled five palsa fields about 10 km apart in Polar Bear
    Provincial Park, Ontario, near the Hudson Bay coast. Each field contributed one
    palsa. In late August the investigators collected the thawed active layer (32–45
    cm) and cored underlying frozen peat with segregated ice down to mineral sediment,
    reaching a maximum depth of 91 cm. Thermokarst fen peat came from adjacent ground
    within 2 m of the palsa margins. The native owner covers the field-frozen palsa
    peat. The sampled cores were split into approximately 10-cm intervals and four
    subsamples per horizon. Thawed material was compared at 4 and 14 °C during 225
    days of anoxic incubation. The authors divided the terminal amount of each headspace
    gas by 225 to express average production in µg gas per g dry peat per day. Five
    fields, depth intervals, subsamples and repeated gas measurements supplied different
    levels of replication. The investigators’ archive (DOI 10.6084/m9.figshare.14546823.v1,
    Anaerobic incubation data, X/Y) records ten matched PT-labeled depth intervals
    from four palsa profiles in both temperature arms. These intervals lie below the
    respective active layers, spanning 35–82 cm across sites. The sheet key uses PF
    for permafrost, whereas the observation rows use PT. Only PT rows enter the frozen-source
    reduction. Other rows carry IS, SD, SLT and TK+SLT codes. Each retained interval
    has equal weight, so more deeply sampled profiles contribute more rows. At 4 and
    14 °C, respectively, mean terminal CH₄ for these ten intervals was 30.675 and
    610.560 µg/g dry peat, equivalent to 0.136 and 2.714 µg CH₄ g⁻¹ d⁻¹. The corresponding
    CO₂ means were 649.891 and 1,281.989 µg/g dry peat, equivalent to 2.888 and 5.698
    µg CO₂ g⁻¹ d⁻¹. Table 3 separately reports calculated Q₁₀ values of 25.3 for CH₄
    and 1.9 for CO₂ for the authors’ permafrost category. At 4 °C the 20 AL rows from
    five sites averaged 0.0093 µg CH₄ and 4.198 µg CO₂ g⁻¹ dry peat d⁻¹. The 14 unmixed
    TK rows from three sites averaged 0.990 and 6.379 in the same units. Section 3.4.1
    compares the authors’ peat classes across depth subsamples. Active layer vs permafrost
    CH₄ gave P=0.79, fen vs permafrost CH₄ P=0.03, and greater active-layer than permafrost
    CO₂ P=0.003. The three-class omnibus P values were 0.002 for CH₄ and 0.006 for
    CO₂. These tests cover the authors’ classes across depths. Figure 8B and D display
    the same CO₂ box and outlier positions at the two temperatures, although the archived
    measurements differ. Numerical comparisons here use the deposited endpoints. The
    article reports no PT-only or depth-specific temperature test. The authors also
    conducted a separate seven-day field-moisture incubation. The 225-day jar measurements
    do not quantify field peat emissions.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hudson-bay-palsa-permafrost-peat-gas-production
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Thawed palsa peat showed temperature-dependent anoxic gas production
  description: Thawed peat from below the palsa active layer accumulated more methane
    and carbon dioxide at 14 °C than at 4 °C over 225 days. At 4 °C the active-layer
    material produced more carbon dioxide than the frozen-source peat.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the frozen source, temperature-specific methane and carbon dioxide
    results and the separate active-layer comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three earlier studies and native permafrost source assertion.
  - Verify the archived terminal gas data, dry-mass denominator, division by time
    and depth rows used.
  - Distinguish incubation responses, original peat-type tests, calculated temperature
    coefficients and field emissions.
  target_ids:
  - habitatmech:GOLD.78b905bd97
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_permafrost.yaml
    role: Authoritative study graph
limitations:
- Figure 8B and D display the same CO₂ box and outlier positions at the two temperatures,
  although the archived measurements differ. Numerical comparisons here use the deposited
  endpoints. The article reports no PT-only or depth-specific temperature test. The
  authors also conducted a separate seven-day field-moisture incubation. The 225-day
  jar measurements do not quantify field peat emissions.
- The investigators’ archive (DOI 10.6084/m9.figshare.14546823.v1, Anaerobic incubation
  data, X/Y) records ten matched PT-labeled depth intervals from four palsa profiles
  in both temperature arms. These intervals lie below the respective active layers,
  spanning 35–82 cm across sites. The sheet key uses PF for permafrost, whereas the
  observation rows use PT. Only PT rows enter the frozen-source reduction. Other rows
  carry IS, SD, SLT and TK+SLT codes. Each retained interval has equal weight, so
  more deeply sampled profiles contribute more rows.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T004315Z-palsa-field-snow
  relationship: follows_up
```
