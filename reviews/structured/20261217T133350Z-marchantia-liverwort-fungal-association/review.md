# Arbuscular fungal association increases carbon assimilation and whole-plant phosphorus in Marchantia

- Review: 20261217T133350Z-marchantia-liverwort-fungal-association
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:32:18.837913Z
- Finished UTC: 2026-12-17T13:33:50.479534Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In individually potted Marchantia paleacea, experimentally established arbuscular fungal association increased thallus CO₂ assimilation and total plant phosphorus. Tissue phosphorus concentration showed no detectable treatment effect.

## Scope And Provenance

A controlled comparison of field-derived liverworts with and without their native arbuscular mycorrhizal associates.

Selection: The GOLD path identifies an environment determined by a liverwort, with ecosystem nodes 8112 and 8113 sharing that path. The native row reports zero counted records. This independent experiment used intact gametophytes of the field-derived liverwort Marchantia paleacea. The existing study of nutrient exchange in two other liverworts used different fungi and tracers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ad3fcffca0f615bd7e9e262fcd46f5220385e945.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b2bb6d6801 | data/habitats/host_associated/liverworts.yaml | generated | liverwort-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b2bb6d6801 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b2bb6d6801 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b2bb6d6801 | The native validation passed. |

## Scientific And Domain Assessments

### Arbuscular fungal association in Marchantia, thallus gas exchange and whole-plant phosphorus

evidence: supported. Targets: habitatmech:GOLD.b2bb6d6801.

Humphreys and colleagues traced their Marchantia paleacea stock to cloud-forest soil in Veracruz, Mexico. Microscopy of field thalli and experimental colonized thalli showed arbuscular mycorrhizal hyphae in cortical tissue beneath the photosynthetic layer. The investigators established colonized and fungus-free gametophytes from age-matched vegetative propagules of the field stock. They compared six individually potted gametophytes in each combination of association status, two nutrient levels in sand–compost substrate and two atmospheric CO₂ levels. Microscopy confirmed fungal presence or absence at harvest. Figure 2a shows mean net thallus CO₂ assimilation at the growth irradiance of approximately 0.6 versus 1.6 µmol CO₂ m⁻² s⁻¹ in fungus-free and colonized plants at 400 ppm CO₂, and 1.4 versus 2.4 at 1,500 ppm. Three randomly selected plants per factorial cell supplied the gas measurements after 70 days, 24 plants in total. Bars show means ± SE across soil nutrient treatments. The authors report higher rates in the colonized plants under both CO₂ regimes (P &lt; 0.001). Total phosphorus per colonized plant was 70% greater than in fungus-free controls at a given nutrient level under either CO₂ regime (likelihood-ratio test, P &lt; 0.00001). Thallus phosphorus concentration averaged 2.22 ± 0.06 µg P per mg dry mass (mean ± SE). The three-way analysis detected no main effect or interaction on concentration (all P &gt; 0.08). Counts of fungal hyphae in soil cores beneath the plants were extrapolated to a length per plant after subtracting matched controls. The study estimated 100–400 m of fungal mycelium per associated plant (274.9 ± 53.1 m, mean ± SE). Variation among plants was substantial. Neither soil nutrient level, CO₂ level nor their interaction had a detectable effect on length (all P &gt; 0.4).

## Findings

### F1: The controlled Marchantia comparison supports physiological effects of arbuscular fungal association

minor / open / confirmed; issue key: marchantia-liverwort-fungal-association.

Humphreys and colleagues traced their Marchantia paleacea stock to cloud-forest soil in Veracruz, Mexico. Microscopy of field thalli and experimental colonized thalli showed arbuscular mycorrhizal hyphae in cortical tissue beneath the photosynthetic layer. The investigators established colonized and fungus-free gametophytes from age-matched vegetative propagules of the field stock. They compared six individually potted gametophytes in each combination of association status, two nutrient levels in sand–compost substrate and two atmospheric CO₂ levels. Microscopy confirmed fungal presence or absence at harvest. Figure 2a shows mean net thallus CO₂ assimilation at the growth irradiance of approximately 0.6 versus 1.6 µmol CO₂ m⁻² s⁻¹ in fungus-free and colonized plants at 400 ppm CO₂, and 1.4 versus 2.4 at 1,500 ppm. Three randomly selected plants per factorial cell supplied the gas measurements after 70 days, 24 plants in total. Bars show means ± SE across soil nutrient treatments. The authors report higher rates in the colonized plants under both CO₂ regimes (P &lt; 0.001). Total phosphorus per colonized plant was 70% greater than in fungus-free controls at a given nutrient level under either CO₂ regime (likelihood-ratio test, P &lt; 0.00001). Thallus phosphorus concentration averaged 2.22 ± 0.06 µg P per mg dry mass (mean ± SE). The three-way analysis detected no main effect or interaction on concentration (all P &gt; 0.08). Counts of fungal hyphae in soil cores beneath the plants were extrapolated to a length per plant after subtracting matched controls. The study estimated 100–400 m of fungal mycelium per associated plant (274.9 ± 53.1 m, mean ± SE). Variation among plants was substantial. Neither soil nutrient level, CO₂ level nor their interaction had a detectable effect on length (all P &gt; 0.4).

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled Marchantia fungal-association comparison and its distinct thallus, whole-plant and soil outcomes.

- Check the species, field origin, anatomical evidence and experimental association allocation.
- Compare direct thallus gas exchange, whole-plant phosphorus, tissue concentration and corrected soil hyphal length with the original figures and results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/liverworts.yaml; Native identity and source attestation | supports | The GOLD path identifies an environment determined by a liverwort, with ecosystem nodes 8112 and 8113 sharing that path. The native row reports zero counted records. This independent experiment used intact gametophytes of the field-derived liverwort Marchantia paleacea. The existing study of nutrient exchange in two other liverworts used different fungi and tracers. |
| E2 | https://doi.org/10.1038/ncomms1105; Field source and cortical anatomy, Results and Figure 1 | supports | Humphreys and colleagues traced their Marchantia paleacea stock to cloud-forest soil in Veracruz, Mexico. Microscopy of field thalli and experimental colonized thalli showed arbuscular mycorrhizal hyphae in cortical tissue beneath the photosynthetic layer. |
| E3 | https://doi.org/10.1038/ncomms1105; Experimental design and harvest verification, Methods | supports | The investigators established colonized and fungus-free gametophytes from age-matched vegetative propagules of the field stock. They compared six individually potted gametophytes in each combination of association status, two nutrient levels in sand–compost substrate and two atmospheric CO₂ levels. Microscopy confirmed fungal presence or absence at harvest. |
| E4 | https://doi.org/10.1038/ncomms1105; Results and Figure 2, operational thallus gas exchange | supports | Figure 2a shows mean net thallus CO₂ assimilation at the growth irradiance of approximately 0.6 versus 1.6 µmol CO₂ m⁻² s⁻¹ in fungus-free and colonized plants at 400 ppm CO₂, and 1.4 versus 2.4 at 1,500 ppm. Three randomly selected plants per factorial cell supplied the gas measurements after 70 days, 24 plants in total. Bars show means ± SE across soil nutrient treatments. The authors report higher rates in the colonized plants under both CO₂ regimes (P &lt; 0.001). |
| E5 | https://doi.org/10.1038/ncomms1105; Results, whole-plant phosphorus content and tissue concentration | supports | Total phosphorus per colonized plant was 70% greater than in fungus-free controls at a given nutrient level under either CO₂ regime (likelihood-ratio test, P &lt; 0.00001). Thallus phosphorus concentration averaged 2.22 ± 0.06 µg P per mg dry mass (mean ± SE). The three-way analysis detected no main effect or interaction on concentration (all P &gt; 0.08). |
| E6 | https://doi.org/10.1038/ncomms1105; Results and Methods, extraradical mycelium estimated from soil cores | supports | Counts of fungal hyphae in soil cores beneath the plants were extrapolated to a length per plant after subtracting matched controls. The study estimated 100–400 m of fungal mycelium per associated plant (274.9 ± 53.1 m, mean ± SE). Variation among plants was substantial. Neither soil nutrient level, CO₂ level nor their interaction had a detectable effect on length (all P &gt; 0.4). |

## Limits And Additional Notes

- Association was established experimentally using the host’s natural fungal partners. No randomization of this establishment step was reported. Six gametophytes in each of eight factorial cells do not represent six independent populations or field locations.
- Gas exchange was measured over an area of thallus. The reported whole-plant phosphorus difference is an endpoint content contrast; it does not determine a transport route, instantaneous phosphorus flux, or phosphorus concentration response.
- The estimated mycelial length is based on cores beneath the plants and subtraction of matched control values. It represents external soil mycelium associated with these experimental plants. The authors measured neither the full mycelium of individual plants nor phosphorus movement through particular hyphae.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T133350Z-marchantia-liverwort-fungal-association
kind: record
repository: CultureBotAI/HabitatMech
title: Arbuscular fungal association increases carbon assimilation and whole-plant
  phosphorus in Marchantia
started_at: '2026-12-17T13:32:18.837913Z'
finished_at: '2026-12-17T13:33:50.479534Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the manipulated association,
    tissue and pot outcomes, full factorial design and distinction between the measured
    thallus and the soil-based estimate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In individually potted Marchantia paleacea, experimentally established arbuscular
  fungal association increased thallus CO₂ assimilation and total plant phosphorus.
  Tissue phosphorus concentration showed no detectable treatment effect.
source:
  git_revision: ad3fcffca0f615bd7e9e262fcd46f5220385e945
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/liverworts.yaml
    sha256: df93790174bbb55a482c905b376f87cf1c386e7089e7ccafcd66780d7ec77f84
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T184928Z-liverwort-soil-fungal-nutrient-exchange/review.yaml
    sha256: e4bbccd056d14b2afb91c639635b622d7ec8370baa4b6d27d422bccb8752bf49
    role: context
targets:
- target_id: habitatmech:GOLD.b2bb6d6801
  label: liverwort-associated environment
  path: data/habitats/host_associated/liverworts.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/liverworts.yaml
    role: Authoritative study graph
scope:
  description: A controlled comparison of field-derived liverworts with and without
    their native arbuscular mycorrhizal associates.
  selection: The GOLD path identifies an environment determined by a liverwort, with
    ecosystem nodes 8112 and 8113 sharing that path. The native row reports zero counted
    records. This independent experiment used intact gametophytes of the field-derived
    liverwort Marchantia paleacea. The existing study of nutrient exchange in two
    other liverworts used different fungi and tracers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b2bb6d6801
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/liverworts.yaml
  locator: Native identity and source attestation
  summary: The GOLD path identifies an environment determined by a liverwort, with
    ecosystem nodes 8112 and 8113 sharing that path. The native row reports zero counted
    records. This independent experiment used intact gametophytes of the field-derived
    liverwort Marchantia paleacea. The existing study of nutrient exchange in two
    other liverworts used different fungi and tracers.
  snapshot_sha256: df93790174bbb55a482c905b376f87cf1c386e7089e7ccafcd66780d7ec77f84
  accessed_at: '2026-12-17T13:33:50.479534Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms1105
  locator: Field source and cortical anatomy, Results and Figure 1
  summary: Humphreys and colleagues traced their Marchantia paleacea stock to cloud-forest
    soil in Veracruz, Mexico. Microscopy of field thalli and experimental colonized
    thalli showed arbuscular mycorrhizal hyphae in cortical tissue beneath the photosynthetic
    layer.
  snapshot_sha256: 60f461ac7c2e724906eacefc810b5d3f343b232ba584af06bba0af06ad344e73
  accessed_at: '2026-12-17T13:33:50.479534Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms1105
  locator: Experimental design and harvest verification, Methods
  summary: The investigators established colonized and fungus-free gametophytes from
    age-matched vegetative propagules of the field stock. They compared six individually
    potted gametophytes in each combination of association status, two nutrient levels
    in sand–compost substrate and two atmospheric CO₂ levels. Microscopy confirmed
    fungal presence or absence at harvest.
  snapshot_sha256: 60f461ac7c2e724906eacefc810b5d3f343b232ba584af06bba0af06ad344e73
  accessed_at: '2026-12-17T13:33:50.479534Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms1105
  locator: Results and Figure 2, operational thallus gas exchange
  summary: Figure 2a shows mean net thallus CO₂ assimilation at the growth irradiance
    of approximately 0.6 versus 1.6 µmol CO₂ m⁻² s⁻¹ in fungus-free and colonized
    plants at 400 ppm CO₂, and 1.4 versus 2.4 at 1,500 ppm. Three randomly selected
    plants per factorial cell supplied the gas measurements after 70 days, 24 plants
    in total. Bars show means ± SE across soil nutrient treatments. The authors report
    higher rates in the colonized plants under both CO₂ regimes (P < 0.001).
  snapshot_sha256: 60f461ac7c2e724906eacefc810b5d3f343b232ba584af06bba0af06ad344e73
  accessed_at: '2026-12-17T13:33:50.479534Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms1105
  locator: Results, whole-plant phosphorus content and tissue concentration
  summary: Total phosphorus per colonized plant was 70% greater than in fungus-free
    controls at a given nutrient level under either CO₂ regime (likelihood-ratio test,
    P < 0.00001). Thallus phosphorus concentration averaged 2.22 ± 0.06 µg P per mg
    dry mass (mean ± SE). The three-way analysis detected no main effect or interaction
    on concentration (all P > 0.08).
  snapshot_sha256: 60f461ac7c2e724906eacefc810b5d3f343b232ba584af06bba0af06ad344e73
  accessed_at: '2026-12-17T13:33:50.479534Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms1105
  locator: Results and Methods, extraradical mycelium estimated from soil cores
  summary: Counts of fungal hyphae in soil cores beneath the plants were extrapolated
    to a length per plant after subtracting matched controls. The study estimated
    100–400 m of fungal mycelium per associated plant (274.9 ± 53.1 m, mean ± SE).
    Variation among plants was substantial. Neither soil nutrient level, CO₂ level
    nor their interaction had a detectable effect on length (all P > 0.4).
  snapshot_sha256: 60f461ac7c2e724906eacefc810b5d3f343b232ba584af06bba0af06ad344e73
  accessed_at: '2026-12-17T13:33:50.479534Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/liverworts.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/marchantia-liverwort-fungal-association/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/marchantia-liverwort-fungal-association/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/marchantia-liverwort-fungal-association/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Arbuscular fungal association in Marchantia, thallus gas exchange and whole-plant
    phosphorus
  outcome: supported
  summary: Humphreys and colleagues traced their Marchantia paleacea stock to cloud-forest
    soil in Veracruz, Mexico. Microscopy of field thalli and experimental colonized
    thalli showed arbuscular mycorrhizal hyphae in cortical tissue beneath the photosynthetic
    layer. The investigators established colonized and fungus-free gametophytes from
    age-matched vegetative propagules of the field stock. They compared six individually
    potted gametophytes in each combination of association status, two nutrient levels
    in sand–compost substrate and two atmospheric CO₂ levels. Microscopy confirmed
    fungal presence or absence at harvest. Figure 2a shows mean net thallus CO₂ assimilation
    at the growth irradiance of approximately 0.6 versus 1.6 µmol CO₂ m⁻² s⁻¹ in fungus-free
    and colonized plants at 400 ppm CO₂, and 1.4 versus 2.4 at 1,500 ppm. Three randomly
    selected plants per factorial cell supplied the gas measurements after 70 days,
    24 plants in total. Bars show means ± SE across soil nutrient treatments. The
    authors report higher rates in the colonized plants under both CO₂ regimes (P
    < 0.001). Total phosphorus per colonized plant was 70% greater than in fungus-free
    controls at a given nutrient level under either CO₂ regime (likelihood-ratio test,
    P < 0.00001). Thallus phosphorus concentration averaged 2.22 ± 0.06 µg P per mg
    dry mass (mean ± SE). The three-way analysis detected no main effect or interaction
    on concentration (all P > 0.08). Counts of fungal hyphae in soil cores beneath
    the plants were extrapolated to a length per plant after subtracting matched controls.
    The study estimated 100–400 m of fungal mycelium per associated plant (274.9 ±
    53.1 m, mean ± SE). Variation among plants was substantial. Neither soil nutrient
    level, CO₂ level nor their interaction had a detectable effect on length (all
    P > 0.4).
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: marchantia-liverwort-fungal-association
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The controlled Marchantia comparison supports physiological effects of arbuscular
    fungal association
  description: Humphreys and colleagues traced their Marchantia paleacea stock to
    cloud-forest soil in Veracruz, Mexico. Microscopy of field thalli and experimental
    colonized thalli showed arbuscular mycorrhizal hyphae in cortical tissue beneath
    the photosynthetic layer. The investigators established colonized and fungus-free
    gametophytes from age-matched vegetative propagules of the field stock. They compared
    six individually potted gametophytes in each combination of association status,
    two nutrient levels in sand–compost substrate and two atmospheric CO₂ levels.
    Microscopy confirmed fungal presence or absence at harvest. Figure 2a shows mean
    net thallus CO₂ assimilation at the growth irradiance of approximately 0.6 versus
    1.6 µmol CO₂ m⁻² s⁻¹ in fungus-free and colonized plants at 400 ppm CO₂, and 1.4
    versus 2.4 at 1,500 ppm. Three randomly selected plants per factorial cell supplied
    the gas measurements after 70 days, 24 plants in total. Bars show means ± SE across
    soil nutrient treatments. The authors report higher rates in the colonized plants
    under both CO₂ regimes (P < 0.001). Total phosphorus per colonized plant was 70%
    greater than in fungus-free controls at a given nutrient level under either CO₂
    regime (likelihood-ratio test, P < 0.00001). Thallus phosphorus concentration
    averaged 2.22 ± 0.06 µg P per mg dry mass (mean ± SE). The three-way analysis
    detected no main effect or interaction on concentration (all P > 0.08). Counts
    of fungal hyphae in soil cores beneath the plants were extrapolated to a length
    per plant after subtracting matched controls. The study estimated 100–400 m of
    fungal mycelium per associated plant (274.9 ± 53.1 m, mean ± SE). Variation among
    plants was substantial. Neither soil nutrient level, CO₂ level nor their interaction
    had a detectable effect on length (all P > 0.4).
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
  - habitatmech:GOLD.b2bb6d6801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/liverworts.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled Marchantia fungal-association comparison and its
    distinct thallus, whole-plant and soil outcomes.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the species, field origin, anatomical evidence and experimental association
    allocation.
  - Compare direct thallus gas exchange, whole-plant phosphorus, tissue concentration
    and corrected soil hyphal length with the original figures and results.
  target_ids:
  - habitatmech:GOLD.b2bb6d6801
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/liverworts.yaml
    role: Authoritative study graph
limitations:
- Association was established experimentally using the host’s natural fungal partners.
  No randomization of this establishment step was reported. Six gametophytes in each
  of eight factorial cells do not represent six independent populations or field locations.
- Gas exchange was measured over an area of thallus. The reported whole-plant phosphorus
  difference is an endpoint content contrast; it does not determine a transport route,
  instantaneous phosphorus flux, or phosphorus concentration response.
- The estimated mycelial length is based on cores beneath the plants and subtraction
  of matched control values. It represents external soil mycelium associated with
  these experimental plants. The authors measured neither the full mycelium of individual
  plants nor phosphorus movement through particular hyphae.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T184928Z-liverwort-soil-fungal-nutrient-exchange
  relationship: follows_up
```
