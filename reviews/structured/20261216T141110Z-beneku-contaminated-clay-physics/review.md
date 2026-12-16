# Water transmission and release in clay cores from spill-affected and reference fields at Beneku

- Review: 20261216T141110Z-beneku-contaminated-clay-physics
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:09:47.409573Z
- Finished UTC: 2026-12-16T14:11:10.203765Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Cores from the spill-affected Okpai 7 clay had lower saturated hydraulic conductivity than cores from the Okpai 4 reference field at 15–30 cm. Laboratory pressure-plate measurements gave similar water release from saturation to −33 kPa at the two sites.

## Scope And Provenance

Physical measurements on 15–30 cm clay cores from two meander-belt fields at Beneku, one spill-affected field and one reference field.

Selection: The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Contaminated records nine ORGANISM assertions. Okpai 7 is an independent spill-affected example of the clay-textured soil in that definition. The paper reports a recorded spill history and did not assay a hydrocarbon concentration. The comparison adds no assertion about the identities of the nine source organisms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7f389946d7 | data/habitats/terrestrial/contaminated_clay_soil.yaml | generated | contaminated clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7f389946d7 | The native validation passed. |

## Scientific And Domain Assessments

### Beneku field-clay conductivity and equilibrium water release

evidence: supported. Targets: habitatmech:GOLD.7f389946d7.

At Beneku in the Niger Delta, Okpai 7 had a documented crude-oil spill history and Okpai 4 had no recorded spill. Both fields were on meander-belt deposits. At 15–30 cm the paper classifies both soils as clay, with 474 and 471 g clay/kg respectively (Table 1). The investigators sampled intact cores and adjacent disturbed soil at the two surveyed depths during one dry-season campaign. Constant-head tests of the intact 15–30 cm cores gave saturated hydraulic conductivities of about 3.0 × 10⁻³ cm/min at Okpai 7 and 4.6 × 10⁻³ cm/min at Okpai 4 (Fig. 5b, approximate bar heights). The authors report a 35.5% lower value at Okpai 7. The field means have different Fisher LSD letters at the 0.05 level. This contrast describes the two sampled fields. From the same surveyed depth, the researchers first saturated intact cores, then measured equilibrium water content at controlled matric potentials, including −33 kPa. They calculated air capacity from the decrease in volumetric water content between saturation and −33 kPa. For the 15–30 cm cores, the water-content decrease between saturation and −33 kPa was about 2.7 volume percentage points in Okpai 7 clay and 2.9 in the Okpai 4 reference (Fig. 6b, approximate bar heights). Both means carry the same Fisher LSD group letter. The imposed pressure comparison describes water release from collected cores.

## Findings

### F1: The broader contaminated clay record has an independent measured physical comparison at Beneku

minor / open / confirmed; issue key: beneku-contaminated-clay-physics.

At Beneku in the Niger Delta, Okpai 7 had a documented crude-oil spill history and Okpai 4 had no recorded spill. Both fields were on meander-belt deposits. At 15–30 cm the paper classifies both soils as clay, with 474 and 471 g clay/kg respectively (Table 1). The investigators sampled intact cores and adjacent disturbed soil at the two surveyed depths during one dry-season campaign. Constant-head tests of the intact 15–30 cm cores gave saturated hydraulic conductivities of about 3.0 × 10⁻³ cm/min at Okpai 7 and 4.6 × 10⁻³ cm/min at Okpai 4 (Fig. 5b, approximate bar heights). The authors report a 35.5% lower value at Okpai 7. The field means have different Fisher LSD letters at the 0.05 level. This contrast describes the two sampled fields. From the same surveyed depth, the researchers first saturated intact cores, then measured equilibrium water content at controlled matric potentials, including −33 kPa. They calculated air capacity from the decrease in volumetric water content between saturation and −33 kPa. For the 15–30 cm cores, the water-content decrease between saturation and −33 kPa was about 2.7 volume percentage points in Okpai 7 clay and 2.9 in the Okpai 4 reference (Fig. 6b, approximate bar heights). Both means carry the same Fisher LSD group letter. The imposed pressure comparison describes water release from collected cores.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Beneku intact-core conductivity and water-release comparisons for the 15–30 cm clay layer.

- Confirm both selected 15–30 cm soils are classed as clay and share the same mapped meander-belt deposits.
- Check the Figure 5b conductivity values and their units, the Figure 6b air-capacity groups and the Methods definition of saturation-to-field-capacity water release.
- Record measured core outcomes and the within-site unit caveat while preserving the earlier Karamay study and F6 disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_clay_soil.yaml; Native identity and source attestation | supports | The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Contaminated records nine ORGANISM assertions. Okpai 7 is an independent spill-affected example of the clay-textured soil in that definition. The paper reports a recorded spill history and did not assay a hydrocarbon concentration. The comparison adds no assertion about the identities of the nine source organisms. |
| E2 | https://doi.org/10.1007/s44378-026-00402-x; Aliku et al. (2026), §§2.1–2.4, Table 1 and Fig. 2. Soil identity, site history, sampling and design. | supports | At Beneku in the Niger Delta, Okpai 7 had a documented crude-oil spill history and Okpai 4 had no recorded spill. Both fields were on meander-belt deposits. At 15–30 cm the paper classifies both soils as clay, with 474 and 471 g clay/kg respectively (Table 1). The investigators sampled intact cores and adjacent disturbed soil at the two surveyed depths during one dry-season campaign. |
| E3 | https://doi.org/10.1007/s44378-026-00402-x; Original Fig. 5b and §3.3; 15–30 cm Okpai 7 and Okpai 4 only. Constant-head measurement described in §2.3. | supports | Constant-head tests of the intact 15–30 cm cores gave saturated hydraulic conductivities of about 3.0 × 10⁻³ cm/min at Okpai 7 and 4.6 × 10⁻³ cm/min at Okpai 4 (Fig. 5b, approximate bar heights). The authors report a 35.5% lower value at Okpai 7. The field means have different Fisher LSD letters at the 0.05 level. This contrast describes the two sampled fields. |
| E4 | https://doi.org/10.1007/s44378-026-00402-x; Methods §2.3, pressure plate and definition of air capacity. | supports | From the same surveyed depth, the researchers first saturated intact cores, then measured equilibrium water content at controlled matric potentials, including −33 kPa. They calculated air capacity from the decrease in volumetric water content between saturation and −33 kPa. |
| E5 | https://doi.org/10.1007/s44378-026-00402-x; Original Fig. 6b and §2.3, 15–30 cm cores from Okpai 7 and reference only. | supports | For the 15–30 cm cores, the water-content decrease between saturation and −33 kPa was about 2.7 volume percentage points in Okpai 7 clay and 2.9 in the Okpai 4 reference (Fig. 6b, approximate bar heights). Both means carry the same Fisher LSD group letter. The imposed pressure comparison describes water release from collected cores. |

## Limits And Additional Notes

- There was one Okpai 7 field and one reference field, approximately 5 km apart. Both occur on the same mapped floodplain landform, however spill history and site remain confounded. The study compared pre-existing sites during the dry season with no random assignment of spills or independently replicated reference fields.
- The Methods report 35 randomly selected points per site, each with cores at both depths. Figs. 5b and 6b label their panels n = 8; the paper does not explain how those eight relate to the 35 points. The figure captions identify the bars as least significant differences. They supply no standard errors for the selected comparison.
- The selected 15–30 cm depth was classified explicitly as clay at both sites. Table 1 calls the 0–15 cm Okpai 7 soil silty clay. No results for the shallower layer are assigned here.
- Hydraulic conductivity was measured on recovered cores and the air-capacity estimate came from laboratory water retention. The figure-specific cm/min unit and the reported 35.5% contrast apply to Fig. 5b; its approximate plotted Okpai 7 mean is below the broader prose range, which starts at 3.2 × 10⁻³ cm/min. The plotted values are approximate. The authors give no independent field hydraulic flux or oil dose.
- The established Karamay amended-matrix graph is an independent study. The accepted native definition and the earlier closed graph-gap finding remain as recorded.
- The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Contaminated records nine ORGANISM assertions. Okpai 7 is an independent spill-affected example of the clay-textured soil in that definition. The paper reports a recorded spill history and did not assay a hydrocarbon concentration. The comparison adds no assertion about the identities of the nine source organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T141110Z-beneku-contaminated-clay-physics
kind: record
repository: CultureBotAI/HabitatMech
title: Water transmission and release in clay cores from spill-affected and reference
  fields at Beneku
started_at: '2026-12-16T14:09:47.409573Z'
finished_at: '2026-12-16T14:11:10.203765Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Matched the actual spill and reference field soils to Table
    1, read the original conductivity and air-capacity panels, checked controlled
    pressure and constant-head Methods and compared an independent scientific reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Cores from the spill-affected Okpai 7 clay had lower saturated hydraulic
  conductivity than cores from the Okpai 4 reference field at 15–30 cm. Laboratory
  pressure-plate measurements gave similar water release from saturation to −33 kPa
  at the two sites.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_clay_soil.yaml
    sha256: d450cfa82527645d3c925dc40bbea92926eca354e0971411c8655cb5ce3b96f7
    role: target
  - path: reviews/structured/20261211T162412Z-contaminated-clay-soil-amended-matrix-treatment/review.yaml
    sha256: d5c3a48b14f8d894283f7ab4d7974db8200cef065673fe1bad3bb02e0110f53d
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.7f389946d7
  label: contaminated clay soil
  path: data/habitats/terrestrial/contaminated_clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Physical measurements on 15–30 cm clay cores from two meander-belt
    fields at Beneku, one spill-affected field and one reference field.
  selection: The native GOLD path Environmental > Terrestrial > Soil > Clay > Contaminated
    records nine ORGANISM assertions. Okpai 7 is an independent spill-affected example
    of the clay-textured soil in that definition. The paper reports a recorded spill
    history and did not assay a hydrocarbon concentration. The comparison adds no
    assertion about the identities of the nine source organisms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7f389946d7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_clay_soil.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path Environmental > Terrestrial > Soil > Clay > Contaminated
    records nine ORGANISM assertions. Okpai 7 is an independent spill-affected example
    of the clay-textured soil in that definition. The paper reports a recorded spill
    history and did not assay a hydrocarbon concentration. The comparison adds no
    assertion about the identities of the nine source organisms.
  snapshot_sha256: d450cfa82527645d3c925dc40bbea92926eca354e0971411c8655cb5ce3b96f7
  accessed_at: '2026-12-16T14:11:10.203765Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s44378-026-00402-x
  locator: Aliku et al. (2026), §§2.1–2.4, Table 1 and Fig. 2. Soil identity, site
    history, sampling and design.
  summary: At Beneku in the Niger Delta, Okpai 7 had a documented crude-oil spill
    history and Okpai 4 had no recorded spill. Both fields were on meander-belt deposits.
    At 15–30 cm the paper classifies both soils as clay, with 474 and 471 g clay/kg
    respectively (Table 1). The investigators sampled intact cores and adjacent disturbed
    soil at the two surveyed depths during one dry-season campaign.
  snapshot_sha256: 4ceb3e5ac6c249b3d11dd1450e8a66c48de5a3e194c1ac8151b4a0104abf08f1
  accessed_at: '2026-12-16T14:11:10.203765Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s44378-026-00402-x
  locator: Original Fig. 5b and §3.3; 15–30 cm Okpai 7 and Okpai 4 only. Constant-head
    measurement described in §2.3.
  summary: Constant-head tests of the intact 15–30 cm cores gave saturated hydraulic
    conductivities of about 3.0 × 10⁻³ cm/min at Okpai 7 and 4.6 × 10⁻³ cm/min at
    Okpai 4 (Fig. 5b, approximate bar heights). The authors report a 35.5% lower value
    at Okpai 7. The field means have different Fisher LSD letters at the 0.05 level.
    This contrast describes the two sampled fields.
  snapshot_sha256: b077fda89d984cf5672f156f57fb1e8e738ab29910fdc0db64f2792adf03e364
  accessed_at: '2026-12-16T14:11:10.203765Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s44378-026-00402-x
  locator: Methods §2.3, pressure plate and definition of air capacity.
  summary: From the same surveyed depth, the researchers first saturated intact cores,
    then measured equilibrium water content at controlled matric potentials, including
    −33 kPa. They calculated air capacity from the decrease in volumetric water content
    between saturation and −33 kPa.
  snapshot_sha256: 4ceb3e5ac6c249b3d11dd1450e8a66c48de5a3e194c1ac8151b4a0104abf08f1
  accessed_at: '2026-12-16T14:11:10.203765Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s44378-026-00402-x
  locator: Original Fig. 6b and §2.3, 15–30 cm cores from Okpai 7 and reference only.
  summary: For the 15–30 cm cores, the water-content decrease between saturation and
    −33 kPa was about 2.7 volume percentage points in Okpai 7 clay and 2.9 in the
    Okpai 4 reference (Fig. 6b, approximate bar heights). Both means carry the same
    Fisher LSD group letter. The imposed pressure comparison describes water release
    from collected cores.
  snapshot_sha256: b077fda89d984cf5672f156f57fb1e8e738ab29910fdc0db64f2792adf03e364
  accessed_at: '2026-12-16T14:11:10.203765Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/beneku-contaminated-clay-physics/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/beneku-contaminated-clay-physics/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/beneku-contaminated-clay-physics/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f389946d7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Beneku field-clay conductivity and equilibrium water release
  outcome: supported
  summary: At Beneku in the Niger Delta, Okpai 7 had a documented crude-oil spill
    history and Okpai 4 had no recorded spill. Both fields were on meander-belt deposits.
    At 15–30 cm the paper classifies both soils as clay, with 474 and 471 g clay/kg
    respectively (Table 1). The investigators sampled intact cores and adjacent disturbed
    soil at the two surveyed depths during one dry-season campaign. Constant-head
    tests of the intact 15–30 cm cores gave saturated hydraulic conductivities of
    about 3.0 × 10⁻³ cm/min at Okpai 7 and 4.6 × 10⁻³ cm/min at Okpai 4 (Fig. 5b,
    approximate bar heights). The authors report a 35.5% lower value at Okpai 7. The
    field means have different Fisher LSD letters at the 0.05 level. This contrast
    describes the two sampled fields. From the same surveyed depth, the researchers
    first saturated intact cores, then measured equilibrium water content at controlled
    matric potentials, including −33 kPa. They calculated air capacity from the decrease
    in volumetric water content between saturation and −33 kPa. For the 15–30 cm cores,
    the water-content decrease between saturation and −33 kPa was about 2.7 volume
    percentage points in Okpai 7 clay and 2.9 in the Okpai 4 reference (Fig. 6b, approximate
    bar heights). Both means carry the same Fisher LSD group letter. The imposed pressure
    comparison describes water release from collected cores.
  target_ids:
  - habitatmech:GOLD.7f389946d7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: beneku-contaminated-clay-physics
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The broader contaminated clay record has an independent measured physical
    comparison at Beneku
  description: At Beneku in the Niger Delta, Okpai 7 had a documented crude-oil spill
    history and Okpai 4 had no recorded spill. Both fields were on meander-belt deposits.
    At 15–30 cm the paper classifies both soils as clay, with 474 and 471 g clay/kg
    respectively (Table 1). The investigators sampled intact cores and adjacent disturbed
    soil at the two surveyed depths during one dry-season campaign. Constant-head
    tests of the intact 15–30 cm cores gave saturated hydraulic conductivities of
    about 3.0 × 10⁻³ cm/min at Okpai 7 and 4.6 × 10⁻³ cm/min at Okpai 4 (Fig. 5b,
    approximate bar heights). The authors report a 35.5% lower value at Okpai 7. The
    field means have different Fisher LSD letters at the 0.05 level. This contrast
    describes the two sampled fields. From the same surveyed depth, the researchers
    first saturated intact cores, then measured equilibrium water content at controlled
    matric potentials, including −33 kPa. They calculated air capacity from the decrease
    in volumetric water content between saturation and −33 kPa. For the 15–30 cm cores,
    the water-content decrease between saturation and −33 kPa was about 2.7 volume
    percentage points in Okpai 7 clay and 2.9 in the Okpai 4 reference (Fig. 6b, approximate
    bar heights). Both means carry the same Fisher LSD group letter. The imposed pressure
    comparison describes water release from collected cores.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Beneku intact-core conductivity and water-release comparisons
    for the 15–30 cm clay layer.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm both selected 15–30 cm soils are classed as clay and share the same mapped
    meander-belt deposits.
  - Check the Figure 5b conductivity values and their units, the Figure 6b air-capacity
    groups and the Methods definition of saturation-to-field-capacity water release.
  - Record measured core outcomes and the within-site unit caveat while preserving
    the earlier Karamay study and F6 disposition.
  target_ids:
  - habitatmech:GOLD.7f389946d7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_clay_soil.yaml
    role: Authoritative study graph
limitations:
- There was one Okpai 7 field and one reference field, approximately 5 km apart. Both
  occur on the same mapped floodplain landform, however spill history and site remain
  confounded. The study compared pre-existing sites during the dry season with no
  random assignment of spills or independently replicated reference fields.
- The Methods report 35 randomly selected points per site, each with cores at both
  depths. Figs. 5b and 6b label their panels n = 8; the paper does not explain how
  those eight relate to the 35 points. The figure captions identify the bars as least
  significant differences. They supply no standard errors for the selected comparison.
- The selected 15–30 cm depth was classified explicitly as clay at both sites. Table
  1 calls the 0–15 cm Okpai 7 soil silty clay. No results for the shallower layer
  are assigned here.
- Hydraulic conductivity was measured on recovered cores and the air-capacity estimate
  came from laboratory water retention. The figure-specific cm/min unit and the reported
  35.5% contrast apply to Fig. 5b; its approximate plotted Okpai 7 mean is below the
  broader prose range, which starts at 3.2 × 10⁻³ cm/min. The plotted values are approximate.
  The authors give no independent field hydraulic flux or oil dose.
- The established Karamay amended-matrix graph is an independent study. The accepted
  native definition and the earlier closed graph-gap finding remain as recorded.
- The native GOLD path Environmental > Terrestrial > Soil > Clay > Contaminated records
  nine ORGANISM assertions. Okpai 7 is an independent spill-affected example of the
  clay-textured soil in that definition. The paper reports a recorded spill history
  and did not assay a hydrocarbon concentration. The comparison adds no assertion
  about the identities of the nine source organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The December follow-up closed the original Li et al. amended-matrix
    gap (F6). This additional study uses a different site, natural spill history and
    physical endpoints, and leaves the existing graph and its evidence unchanged.
```
