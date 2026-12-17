# Review long-term phosphorus inputs, availability and microbial biomass in Wexford pasture soil

- Review: 20261217T214744Z-wexford-pasture-soil-phosphorus-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:46:37.640700Z
- Finished UTC: 2026-12-17T21:47:44.328410Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 45 years of contrasting phosphorus inputs, cattle pasture receiving 30 kg P ha⁻¹ yr⁻¹ had higher extractable soil P and higher microbial biomass P and C than pasture receiving zero P. Microbial biomass N showed no significant treatment effect. Soil from fertilized plots had lower potential acid phosphomonoesterase activity.

## Scope And Provenance

Soil chemistry and microbial biomass after long-term phosphorus additions to grazed pasture.

Selection: The study sampled soil supporting rotationally grazed cattle pasture in County Wexford, Ireland (52°16′N, 6°30′W). The site is a Humic Gleysol. The two native GOLD soil-branch pasture paths map to ENVO pasture soil and retain their separate counts of six and two organisms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 47dbf2f61d9f81a73c1acd49b1e03cba54b53733.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005773 | data/habitats/terrestrial/pasture_soil.yaml | generated | pasture soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005773 | The native validation passed. |
| overlay | passed | True | ENVO:00005773 | The native validation passed. |
| strict | passed | True | ENVO:00005773 | The native validation passed. |

## Scientific And Domain Assessments

### Phosphorus fertilization and microbial nutrient pools in County Wexford pasture soil

evidence: supported. Targets: ENVO:00005773.

The study sampled soil supporting rotationally grazed cattle pasture in County Wexford, Ireland (52°16′N, 6°30′W). The site is a Humic Gleysol. The two native GOLD soil-branch pasture paths map to ENVO pasture soil and retain their separate counts of six and two organisms. In October 2013, three 0.45-ha plots per phosphorus level provided one composite soil sample each. The nine selected plots had continuously received 0, 15 or 30 kg inorganic P ha⁻¹ yr⁻¹ as calcium superphosphate since 1968. The trial included common N and K inputs. The authors distinguish the plots kept under continuous treatments from plots whose phosphorus regimes changed after 1999. The sampling description gives the 4-cm diameter of the auger and leaves sampling depth and the number of cores per composite unspecified. Morgan-extractable inorganic P averaged 3.13±0.24, 8.88±1.06 and 20.83±2.11 mg P/kg dry soil under 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Table 1 gives means±SE for three plot composites per rate and groups a, ab and b. The within-pasture ANOVA across all three rates yielded F=7.56, P=.042. Fumigation-extraction estimates of microbial biomass P rose from 98.05 to 182.10 mg P/kg dry soil between the zero and highest P additions. The within-pasture three-rate test gave F=7.43, P=.024. Figure 1a shows means and SE over three plots per rate. Microbial biomass C averaged 465.2, 1386.5 and 1484.6 mg C/kg dry soil in plots receiving 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Both fertilized groups exceeded the zero-P group and the 15 and 30 groups were statistically indistinguishable (three-rate F=13.17, P=.006). The within-pasture test detected no difference in microbial biomass N among the three application rates. Figure 1c places all grazed groups in the same significance group. Potential acid phosphomonoesterase activity was higher in the zero-P pasture soil than in either fertilized group. Figure 2 reports µg p-nitrophenol released per g dry soil per hour in an assay of collected soil (three-rate F=6.44, P=.032). The assay gives potential activity under the test conditions. One pasture supplied three field plots per selected phosphorus rate at one sampling time. The earlier stocking histories and changes in vegetation can contribute to the long-term responses. The separately located cut-and-removed trial has its own history. The authors do not give a pasture-specific random assignment statement. Fumigation-extraction estimates biomass element pools. The enzyme assay does not directly quantify phosphorus release in the field.

## Findings

### F1: The Wexford field phosphorus trial measured changes in pasture soil nutrient pools and potential enzyme activity

minor / open / confirmed; issue key: wexford-pasture-soil-phosphorus-and-microbial-biomass.

After 45 years of contrasting phosphorus inputs, cattle pasture receiving 30 kg P ha⁻¹ yr⁻¹ had higher extractable soil P and higher microbial biomass P and C than pasture receiving zero P. Microbial biomass N showed no significant treatment effect. Soil from fertilized plots had lower potential acid phosphomonoesterase activity.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Wexford grazed pasture soil phosphorus experiment and its microbial biomass and potential enzyme responses.

- Preserve four previous studies and both exact GOLD pasture soil attestations.
- Keep grazing, plot replication and continuous phosphorus histories attached to the measured soils.
- Retain the microbial nitrogen null and distinguish the laboratory potential enzyme measurement from field flux.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005773; Exact ENVO owner and two GOLD pasture soil attestations. | supports | The study sampled soil supporting rotationally grazed cattle pasture in County Wexford, Ireland (52°16′N, 6°30′W). The site is a Humic Gleysol. The two native GOLD soil-branch pasture paths map to ENVO pasture soil and retain their separate counts of six and two organisms. |
| E2 | DOI:10.1016/j.apsoil.2019.02.002; §§2.1 and 2.2, grazed site and sampling. | supports | In October 2013, three 0.45-ha plots per phosphorus level provided one composite soil sample each. The nine selected plots had continuously received 0, 15 or 30 kg inorganic P ha⁻¹ yr⁻¹ as calcium superphosphate since 1968. The trial included common N and K inputs. The authors distinguish the plots kept under continuous treatments from plots whose phosphorus regimes changed after 1999. The sampling description gives the 4-cm diameter of the auger and leaves sampling depth and the number of cores per composite unspecified. |
| E3 | DOI:10.1016/j.apsoil.2019.02.002; Table 1, Morgan-extractable inorganic P. | supports | Morgan-extractable inorganic P averaged 3.13±0.24, 8.88±1.06 and 20.83±2.11 mg P/kg dry soil under 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Table 1 gives means±SE for three plot composites per rate and groups a, ab and b. The within-pasture ANOVA across all three rates yielded F=7.56, P=.042. |
| E4 | DOI:10.1016/j.apsoil.2019.02.002; §§3.2–3.3, Figs. 1 and 2, grazed plot groups. | supports | Fumigation-extraction estimates of microbial biomass P rose from 98.05 to 182.10 mg P/kg dry soil between the zero and highest P additions. The within-pasture three-rate test gave F=7.43, P=.024. Figure 1a shows means and SE over three plots per rate. Microbial biomass C averaged 465.2, 1386.5 and 1484.6 mg C/kg dry soil in plots receiving 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Both fertilized groups exceeded the zero-P group and the 15 and 30 groups were statistically indistinguishable (three-rate F=13.17, P=.006). The within-pasture test detected no difference in microbial biomass N among the three application rates. Figure 1c places all grazed groups in the same significance group. Potential acid phosphomonoesterase activity was higher in the zero-P pasture soil than in either fertilized group. Figure 2 reports µg p-nitrophenol released per g dry soil per hour in an assay of collected soil (three-rate F=6.44, P=.032). The assay gives potential activity under the test conditions. |

## Limits And Additional Notes

- One pasture supplied three field plots per selected phosphorus rate at one sampling time. The earlier stocking histories and changes in vegetation can contribute to the long-term responses. The separately located cut-and-removed trial has its own history. The authors do not give a pasture-specific random assignment statement. Fumigation-extraction estimates biomass element pools. The enzyme assay does not directly quantify phosphorus release in the field.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T214744Z-wexford-pasture-soil-phosphorus-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Review long-term phosphorus inputs, availability and microbial biomass in Wexford
  pasture soil
started_at: '2026-12-17T21:46:37.640700Z'
finished_at: '2026-12-17T21:47:44.328410Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the investigators’ article, site and sampling description,
    Table 1, Figures 1 and 2, and Results. An independent reader confirmed the grazed
    plot counts, concentration means, all-rate tests and microbial N null.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 45 years of contrasting phosphorus inputs, cattle pasture receiving
  30 kg P ha⁻¹ yr⁻¹ had higher extractable soil P and higher microbial biomass P and
  C than pasture receiving zero P. Microbial biomass N showed no significant treatment
  effect. Soil from fertilized plots had lower potential acid phosphomonoesterase
  activity.
source:
  git_revision: 47dbf2f61d9f81a73c1acd49b1e03cba54b53733
  state: git_commit
  inputs:
  - path: curation/causal_graphs/pasture_soil.yaml
    sha256: 289511081e50ad5f61db3b2f0ae02bffcd91b15eba59dfef0fbe6e10f27f0b99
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
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: bcac976a4e1197f63c748256d73d27503916991fd06a65ad6b41efe467757341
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
  - path: reviews/structured/20261217T052338Z-north-wyke-pasture-soil-ploughing-and-sediment-loss/review.yaml
    sha256: 042df22a78fd81e6235acf9b00b590118ccba3f9eb44d42c08483266f8856fc1
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005773
  label: pasture soil
  path: data/habitats/terrestrial/pasture_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
scope:
  description: Soil chemistry and microbial biomass after long-term phosphorus additions
    to grazed pasture.
  selection: The study sampled soil supporting rotationally grazed cattle pasture
    in County Wexford, Ireland (52°16′N, 6°30′W). The site is a Humic Gleysol. The
    two native GOLD soil-branch pasture paths map to ENVO pasture soil and retain
    their separate counts of six and two organisms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005773
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005773
  locator: Exact ENVO owner and two GOLD pasture soil attestations.
  summary: The study sampled soil supporting rotationally grazed cattle pasture in
    County Wexford, Ireland (52°16′N, 6°30′W). The site is a Humic Gleysol. The two
    native GOLD soil-branch pasture paths map to ENVO pasture soil and retain their
    separate counts of six and two organisms.
  snapshot_sha256: bcac976a4e1197f63c748256d73d27503916991fd06a65ad6b41efe467757341
  accessed_at: '2026-12-17T21:47:44.328410Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.apsoil.2019.02.002
  locator: §§2.1 and 2.2, grazed site and sampling.
  summary: In October 2013, three 0.45-ha plots per phosphorus level provided one
    composite soil sample each. The nine selected plots had continuously received
    0, 15 or 30 kg inorganic P ha⁻¹ yr⁻¹ as calcium superphosphate since 1968. The
    trial included common N and K inputs. The authors distinguish the plots kept under
    continuous treatments from plots whose phosphorus regimes changed after 1999.
    The sampling description gives the 4-cm diameter of the auger and leaves sampling
    depth and the number of cores per composite unspecified.
  snapshot_sha256: c082e16ca635a3b045b6660f930b27dc4485dea5f84ecd2870e905d280f92fa4
  accessed_at: '2026-12-17T21:47:44.328410Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.apsoil.2019.02.002
  locator: Table 1, Morgan-extractable inorganic P.
  summary: Morgan-extractable inorganic P averaged 3.13±0.24, 8.88±1.06 and 20.83±2.11
    mg P/kg dry soil under 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Table 1 gives means±SE for
    three plot composites per rate and groups a, ab and b. The within-pasture ANOVA
    across all three rates yielded F=7.56, P=.042.
  snapshot_sha256: 27cb43990d235d8b187dbc8c0628c32a7b6d4707a8259700ba0dec39c136764f
  accessed_at: '2026-12-17T21:47:44.328410Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.apsoil.2019.02.002
  locator: §§3.2–3.3, Figs. 1 and 2, grazed plot groups.
  summary: Fumigation-extraction estimates of microbial biomass P rose from 98.05
    to 182.10 mg P/kg dry soil between the zero and highest P additions. The within-pasture
    three-rate test gave F=7.43, P=.024. Figure 1a shows means and SE over three plots
    per rate. Microbial biomass C averaged 465.2, 1386.5 and 1484.6 mg C/kg dry soil
    in plots receiving 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Both fertilized groups exceeded
    the zero-P group and the 15 and 30 groups were statistically indistinguishable
    (three-rate F=13.17, P=.006). The within-pasture test detected no difference in
    microbial biomass N among the three application rates. Figure 1c places all grazed
    groups in the same significance group. Potential acid phosphomonoesterase activity
    was higher in the zero-P pasture soil than in either fertilized group. Figure
    2 reports µg p-nitrophenol released per g dry soil per hour in an assay of collected
    soil (three-rate F=6.44, P=.032). The assay gives potential activity under the
    test conditions.
  snapshot_sha256: 98dad5c4da6e2bda4da43941cff6c2ed47aa02497390835cba8f8abd16fbeb3a
  accessed_at: '2026-12-17T21:47:44.328410Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pasture_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/wexford-pasture-soil-phosphorus-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/wexford-pasture-soil-phosphorus-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/wexford-pasture-soil-phosphorus-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Phosphorus fertilization and microbial nutrient pools in County Wexford pasture
    soil
  outcome: supported
  summary: The study sampled soil supporting rotationally grazed cattle pasture in
    County Wexford, Ireland (52°16′N, 6°30′W). The site is a Humic Gleysol. The two
    native GOLD soil-branch pasture paths map to ENVO pasture soil and retain their
    separate counts of six and two organisms. In October 2013, three 0.45-ha plots
    per phosphorus level provided one composite soil sample each. The nine selected
    plots had continuously received 0, 15 or 30 kg inorganic P ha⁻¹ yr⁻¹ as calcium
    superphosphate since 1968. The trial included common N and K inputs. The authors
    distinguish the plots kept under continuous treatments from plots whose phosphorus
    regimes changed after 1999. The sampling description gives the 4-cm diameter of
    the auger and leaves sampling depth and the number of cores per composite unspecified.
    Morgan-extractable inorganic P averaged 3.13±0.24, 8.88±1.06 and 20.83±2.11 mg
    P/kg dry soil under 0, 15 and 30 kg P ha⁻¹ yr⁻¹. Table 1 gives means±SE for three
    plot composites per rate and groups a, ab and b. The within-pasture ANOVA across
    all three rates yielded F=7.56, P=.042. Fumigation-extraction estimates of microbial
    biomass P rose from 98.05 to 182.10 mg P/kg dry soil between the zero and highest
    P additions. The within-pasture three-rate test gave F=7.43, P=.024. Figure 1a
    shows means and SE over three plots per rate. Microbial biomass C averaged 465.2,
    1386.5 and 1484.6 mg C/kg dry soil in plots receiving 0, 15 and 30 kg P ha⁻¹ yr⁻¹.
    Both fertilized groups exceeded the zero-P group and the 15 and 30 groups were
    statistically indistinguishable (three-rate F=13.17, P=.006). The within-pasture
    test detected no difference in microbial biomass N among the three application
    rates. Figure 1c places all grazed groups in the same significance group. Potential
    acid phosphomonoesterase activity was higher in the zero-P pasture soil than in
    either fertilized group. Figure 2 reports µg p-nitrophenol released per g dry
    soil per hour in an assay of collected soil (three-rate F=6.44, P=.032). The assay
    gives potential activity under the test conditions. One pasture supplied three
    field plots per selected phosphorus rate at one sampling time. The earlier stocking
    histories and changes in vegetation can contribute to the long-term responses.
    The separately located cut-and-removed trial has its own history. The authors
    do not give a pasture-specific random assignment statement. Fumigation-extraction
    estimates biomass element pools. The enzyme assay does not directly quantify phosphorus
    release in the field.
  target_ids:
  - ENVO:00005773
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: wexford-pasture-soil-phosphorus-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Wexford field phosphorus trial measured changes in pasture soil nutrient
    pools and potential enzyme activity
  description: After 45 years of contrasting phosphorus inputs, cattle pasture receiving
    30 kg P ha⁻¹ yr⁻¹ had higher extractable soil P and higher microbial biomass P
    and C than pasture receiving zero P. Microbial biomass N showed no significant
    treatment effect. Soil from fertilized plots had lower potential acid phosphomonoesterase
    activity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Wexford grazed pasture soil phosphorus experiment and its microbial
    biomass and potential enzyme responses.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve four previous studies and both exact GOLD pasture soil attestations.
  - Keep grazing, plot replication and continuous phosphorus histories attached to
    the measured soils.
  - Retain the microbial nitrogen null and distinguish the laboratory potential enzyme
    measurement from field flux.
  target_ids:
  - ENVO:00005773
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Authoritative study graph
limitations:
- One pasture supplied three field plots per selected phosphorus rate at one sampling
  time. The earlier stocking histories and changes in vegetation can contribute to
  the long-term responses. The separately located cut-and-removed trial has its own
  history. The authors do not give a pasture-specific random assignment statement.
  Fumigation-extraction estimates biomass element pools. The enzyme assay does not
  directly quantify phosphorus release in the field.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T052338Z-north-wyke-pasture-soil-ploughing-and-sediment-loss
  relationship: follows_up
```
