# Freeze–thaw effects on the compressive response of Shisifenzi Bend bank soil

- Review: 20261218T185954Z-shisifenzi-riverbank-soil-freeze-thaw-strength
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T18:55:32.905393Z
- Finished UTC: 2026-12-18T18:59:54.450738Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Repeated freezing and thawing lowered the stress sustained by remolded Yellow River bank soil during triaxial loading. Secant modulus and cohesion were calculated from the mechanical tests.

## Scope And Provenance

Yang et al. collected low-liquid-limit silt at 0.1–1.6 m depth on the bank of Shisifenzi Bend of the Yellow River, Inner Mongolia. They tested remolded specimens at the optimum water content of 18.48%. Table 1 gives a liquid limit of 29.14% and a plastic limit of 23.69%. The study identifies one river bend and gives no independent field-site or specimen count for each curve.

Selection: The frozen bank owner is an ENVO watercourse margin with a single PREGO association. The previously open question about the source strain’s seawater origin is separate from this independent bank-soil experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000141 | data/habitats/terrestrial/bank.yaml | generated | bank |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000141 | The native validation passed. |
| overlay | passed | True | ENVO:00000141 | The native validation passed. |
| strict | passed | True | ENVO:00000141 | The native validation passed. |

## Scientific And Domain Assessments

### Freeze–thaw effects on the compressive response of Shisifenzi Bend bank soil

evidence: supported. Targets: ENVO:00000141.

Yang et al. collected low-liquid-limit silt at 0.1–1.6 m depth on the bank of Shisifenzi Bend of the Yellow River, Inner Mongolia. They tested remolded specimens at the optimum water content of 18.48%. Table 1 gives a liquid limit of 29.14% and a plastic limit of 23.69%. The study identifies one river bend and gives no independent field-site or specimen count for each curve. Figure 5 shows the response to triaxial compression after zero to ten freeze–thaw cycles with a minimum temperature of −10 °C. At about 12% axial strain the zero-cycle and ten-cycle curves show approximately 165 and 145 kPa deviatoric stress under 50 kPa confinement, 280 and 245 under 100 kPa, and 375 and 345 under 150 kPa. Each pair is read at the same strain and confining pressure. Successive points follow the loading of a specimen. The authors give no uncertainty or pairwise statistical test for these curves. Equation 6 defines the secant modulus from the stress increment between zero and 1% axial strain. After ten cycles the Results report modulus decreases relative to uncycled soil of 40.84%, 47.53%, 35.96% and 68.70% at freezing temperatures of −5, −10, −15 and −20 °C, respectively. Figure 6 also shows the smaller decline at −15 than −10 °C. The abstract’s stated minimum of 40.84% omits that −15 °C value. The authors derived cohesion from the failure line through results at three confining pressures. For ten cycles versus uncycled soil, the reported cohesion decreases were 41.96%, 45.94%, 49.69% and 56.66% at −5, −10, −15 and −20 °C, respectively. The stress–strain measurements came from remolded soil. The subsequent slope-stability calculation used those derived material properties in a separate model.

## Findings

### F1: The bank graph lacks the experimentally measured freeze–thaw response of bank soil

minor / open / confirmed; issue key: shisifenzi-riverbank-soil-freeze-thaw-strength.

Repeated freezing and thawing lowered the stress sustained by remolded Yellow River bank soil during triaxial loading. Secant modulus and cohesion were calculated from the mechanical tests.

## Recommended Actions And Acceptance Checks

### ACT1

Add the tested freeze–thaw effects on remolded Shisifenzi Bend soil, with measured deviatoric stress and calculated stiffness and cohesion.

- Establish field bank provenance and the remolded specimen.
- Cross-read stress at fixed axial strain and confining pressure.
- Check the derivation, reference levels and temperature ordering for modulus and cohesion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bank.yaml; PREGO bank assertion, ENVO bank definition and existing site A incubation | supports | The frozen bank owner is an ENVO watercourse margin with a single PREGO association. The previously open question about the source strain’s seawater origin is separate from this independent bank-soil experiment. |
| E2 | https://link.springer.com/content/pdf/10.1038/s41598-024-60698-z.pdf; Methods, soil collection, Table 1, and preparation of the mechanical specimens, pp. 2–4 | supports | Yang et al. collected low-liquid-limit silt at 0.1–1.6 m depth on the bank of Shisifenzi Bend of the Yellow River, Inner Mongolia. They tested remolded specimens at the optimum water content of 18.48%. Table 1 gives a liquid limit of 29.14% and a plastic limit of 23.69%. The study identifies one river bend and gives no independent field-site or specimen count for each curve. |
| E3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11058199.1/41598_2024_60698_Fig5_HTML.jpg; Figure 5a–c, p. 5, −10 °C series at 50, 100 and 150 kPa confinement, axial strain near 12% | supports | Figure 5 shows the response to triaxial compression after zero to ten freeze–thaw cycles with a minimum temperature of −10 °C. At about 12% axial strain the zero-cycle and ten-cycle curves show approximately 165 and 145 kPa deviatoric stress under 50 kPa confinement, 280 and 245 under 100 kPa, and 375 and 345 under 150 kPa. Each pair is read at the same strain and confining pressure. Successive points follow the loading of a specimen. The authors give no uncertainty or pairwise statistical test for these curves. |
| E4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11058199.1/41598_2024_60698_Fig6_HTML.jpg; Equation 6 and elastic-modulus Results p. 5; Figure 6a–b p. 6; Abstract p. 1 | supports | Equation 6 defines the secant modulus from the stress increment between zero and 1% axial strain. After ten cycles the Results report modulus decreases relative to uncycled soil of 40.84%, 47.53%, 35.96% and 68.70% at freezing temperatures of −5, −10, −15 and −20 °C, respectively. Figure 6 also shows the smaller decline at −15 than −10 °C. The abstract’s stated minimum of 40.84% omits that −15 °C value. |
| E5 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11058199.1/41598_2024_60698_Fig7_HTML.jpg; Figure 4 and Equations 1–5, pp. 4–5; cohesion Results p. 5 and Figure 7 p. 6 | supports | The authors derived cohesion from the failure line through results at three confining pressures. For ten cycles versus uncycled soil, the reported cohesion decreases were 41.96%, 45.94%, 49.69% and 56.66% at −5, −10, −15 and −20 °C, respectively. The stress–strain measurements came from remolded soil. The subsequent slope-stability calculation used those derived material properties in a separate model. |

## Limits And Additional Notes

- The frozen bank owner is an ENVO watercourse margin with a single PREGO association. The previously open question about the source strain’s seawater origin is separate from this independent bank-soil experiment.
- The river bend supplied the original silt. Remolding changed its field structure. The paper gives treatment levels and loading traces without a sample count or error per curve.
- The −10 °C stress values are approximate readings at matched strain. Elastic modulus and cohesion are derived from mechanical tests. Neither parameter directly measures erosion or bank failure in the field.
- At −15 °C the reported ten-cycle modulus decrease was smaller than those at −5 and −10 °C, despite the range stated in the abstract.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T185954Z-shisifenzi-riverbank-soil-freeze-thaw-strength
kind: record
repository: CultureBotAI/HabitatMech
title: Freeze–thaw effects on the compressive response of Shisifenzi Bend bank soil
started_at: '2026-12-18T18:55:32.905393Z'
finished_at: '2026-12-18T18:59:54.450738Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary Results and original figures independently
    of the Shibetsu denitrification study and compared the stress values across both
    pressure and strain.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Repeated freezing and thawing lowered the stress sustained by remolded Yellow
  River bank soil during triaxial loading. Secant modulus and cohesion were calculated
  from the mechanical tests.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bank.yaml
    sha256: e8459efd93ba1bdad60b8a5b90413e7b7b89107ca0dd1be32aa694f61587cf82
    role: target
  - path: reviews/structured/20261213T220615Z-bank-glucose-assay-proposal/review.yaml
    sha256: 283d732e59d8df21bcf882a8a25b16d45013f6eb58c9ac2bc759e2a3042831a6
    role: context
  - path: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
    sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
    role: context
targets:
- target_id: ENVO:00000141
  label: bank
  path: data/habitats/terrestrial/bank.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Authoritative study graph
scope:
  description: Yang et al. collected low-liquid-limit silt at 0.1–1.6 m depth on the
    bank of Shisifenzi Bend of the Yellow River, Inner Mongolia. They tested remolded
    specimens at the optimum water content of 18.48%. Table 1 gives a liquid limit
    of 29.14% and a plastic limit of 23.69%. The study identifies one river bend and
    gives no independent field-site or specimen count for each curve.
  selection: The frozen bank owner is an ENVO watercourse margin with a single PREGO
    association. The previously open question about the source strain’s seawater origin
    is separate from this independent bank-soil experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000141
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bank.yaml
  locator: PREGO bank assertion, ENVO bank definition and existing site A incubation
  summary: The frozen bank owner is an ENVO watercourse margin with a single PREGO
    association. The previously open question about the source strain’s seawater origin
    is separate from this independent bank-soil experiment.
  snapshot_sha256: e8459efd93ba1bdad60b8a5b90413e7b7b89107ca0dd1be32aa694f61587cf82
  accessed_at: '2026-12-18T18:59:54.450738Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://link.springer.com/content/pdf/10.1038/s41598-024-60698-z.pdf
  locator: Methods, soil collection, Table 1, and preparation of the mechanical specimens,
    pp. 2–4
  summary: Yang et al. collected low-liquid-limit silt at 0.1–1.6 m depth on the bank
    of Shisifenzi Bend of the Yellow River, Inner Mongolia. They tested remolded specimens
    at the optimum water content of 18.48%. Table 1 gives a liquid limit of 29.14%
    and a plastic limit of 23.69%. The study identifies one river bend and gives no
    independent field-site or specimen count for each curve.
  snapshot_sha256: 710b9f1bb73e36637bb7b8d2d5233ffe5314f276cef1589eaedcf042a573db73
  accessed_at: '2026-12-18T18:59:54.450738Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11058199.1/41598_2024_60698_Fig5_HTML.jpg
  locator: Figure 5a–c, p. 5, −10 °C series at 50, 100 and 150 kPa confinement, axial
    strain near 12%
  summary: Figure 5 shows the response to triaxial compression after zero to ten freeze–thaw
    cycles with a minimum temperature of −10 °C. At about 12% axial strain the zero-cycle
    and ten-cycle curves show approximately 165 and 145 kPa deviatoric stress under
    50 kPa confinement, 280 and 245 under 100 kPa, and 375 and 345 under 150 kPa.
    Each pair is read at the same strain and confining pressure. Successive points
    follow the loading of a specimen. The authors give no uncertainty or pairwise
    statistical test for these curves.
  snapshot_sha256: a079d0337c7c957a4e0e6f96653f8b4355dcdcf8f7e910332bbce5dd5b753b3f
  accessed_at: '2026-12-18T18:59:54.450738Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11058199.1/41598_2024_60698_Fig6_HTML.jpg
  locator: Equation 6 and elastic-modulus Results p. 5; Figure 6a–b p. 6; Abstract
    p. 1
  summary: Equation 6 defines the secant modulus from the stress increment between
    zero and 1% axial strain. After ten cycles the Results report modulus decreases
    relative to uncycled soil of 40.84%, 47.53%, 35.96% and 68.70% at freezing temperatures
    of −5, −10, −15 and −20 °C, respectively. Figure 6 also shows the smaller decline
    at −15 than −10 °C. The abstract’s stated minimum of 40.84% omits that −15 °C
    value.
  snapshot_sha256: 21a046fb3fced114376b83c7031e8c972ad1120beba867d0ab6b782f8555b820
  accessed_at: '2026-12-18T18:59:54.450738Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11058199.1/41598_2024_60698_Fig7_HTML.jpg
  locator: Figure 4 and Equations 1–5, pp. 4–5; cohesion Results p. 5 and Figure 7
    p. 6
  summary: The authors derived cohesion from the failure line through results at three
    confining pressures. For ten cycles versus uncycled soil, the reported cohesion
    decreases were 41.96%, 45.94%, 49.69% and 56.66% at −5, −10, −15 and −20 °C, respectively.
    The stress–strain measurements came from remolded soil. The subsequent slope-stability
    calculation used those derived material properties in a separate model.
  snapshot_sha256: d730626df7af879abc6210b541241c819e82781a5b30858917edac5e2f4742ef
  accessed_at: '2026-12-18T18:59:54.450738Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bank.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/shisifenzi-riverbank-soil-freeze-thaw-strength/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/shisifenzi-riverbank-soil-freeze-thaw-strength/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/shisifenzi-riverbank-soil-freeze-thaw-strength/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Freeze–thaw effects on the compressive response of Shisifenzi Bend bank soil
  outcome: supported
  summary: Yang et al. collected low-liquid-limit silt at 0.1–1.6 m depth on the bank
    of Shisifenzi Bend of the Yellow River, Inner Mongolia. They tested remolded specimens
    at the optimum water content of 18.48%. Table 1 gives a liquid limit of 29.14%
    and a plastic limit of 23.69%. The study identifies one river bend and gives no
    independent field-site or specimen count for each curve. Figure 5 shows the response
    to triaxial compression after zero to ten freeze–thaw cycles with a minimum temperature
    of −10 °C. At about 12% axial strain the zero-cycle and ten-cycle curves show
    approximately 165 and 145 kPa deviatoric stress under 50 kPa confinement, 280
    and 245 under 100 kPa, and 375 and 345 under 150 kPa. Each pair is read at the
    same strain and confining pressure. Successive points follow the loading of a
    specimen. The authors give no uncertainty or pairwise statistical test for these
    curves. Equation 6 defines the secant modulus from the stress increment between
    zero and 1% axial strain. After ten cycles the Results report modulus decreases
    relative to uncycled soil of 40.84%, 47.53%, 35.96% and 68.70% at freezing temperatures
    of −5, −10, −15 and −20 °C, respectively. Figure 6 also shows the smaller decline
    at −15 than −10 °C. The abstract’s stated minimum of 40.84% omits that −15 °C
    value. The authors derived cohesion from the failure line through results at three
    confining pressures. For ten cycles versus uncycled soil, the reported cohesion
    decreases were 41.96%, 45.94%, 49.69% and 56.66% at −5, −10, −15 and −20 °C, respectively.
    The stress–strain measurements came from remolded soil. The subsequent slope-stability
    calculation used those derived material properties in a separate model.
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: shisifenzi-riverbank-soil-freeze-thaw-strength
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The bank graph lacks the experimentally measured freeze–thaw response of
    bank soil
  description: Repeated freezing and thawing lowered the stress sustained by remolded
    Yellow River bank soil during triaxial loading. Secant modulus and cohesion were
    calculated from the mechanical tests.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000141
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the tested freeze–thaw effects on remolded Shisifenzi Bend soil,
    with measured deviatoric stress and calculated stiffness and cohesion.
  finding_ids:
  - F1
  acceptance_checks:
  - Establish field bank provenance and the remolded specimen.
  - Cross-read stress at fixed axial strain and confining pressure.
  - Check the derivation, reference levels and temperature ordering for modulus and
    cohesion.
  target_ids:
  - ENVO:00000141
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Authoritative study graph
limitations:
- The frozen bank owner is an ENVO watercourse margin with a single PREGO association.
  The previously open question about the source strain’s seawater origin is separate
  from this independent bank-soil experiment.
- The river bend supplied the original silt. Remolding changed its field structure.
  The paper gives treatment levels and loading traces without a sample count or error
  per curve.
- The −10 °C stress values are approximate readings at matched strain. Elastic modulus
  and cohesion are derived from mechanical tests. Neither parameter directly measures
  erosion or bank failure in the field.
- At −15 °C the reported ten-cycle modulus decrease was smaller than those at −5 and
  −10 °C, despite the range stated in the abstract.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T003933Z-seventeen-habitats-applied-followup
  relationship: The earlier review retains the bank source-association question and
    corrects the endpoint type in the separate Shibetsu study. The new study concerns
    an independent physical soil test.
```
