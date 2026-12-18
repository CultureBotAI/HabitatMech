# Wepawaug River bed silt and shell growth in hard-clam larvae

- Review: 20261218T002626Z-wepawaug-river-silt-and-hard-clam-larvae
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:23:31.611626Z
- Finished UTC: 2026-12-18T00:26:26.213767Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two laboratory experiments, high suspended loads of prepared riverbed silt reduced the increase in shell length of hard-clam larvae over 12 days. The author reported little apparent mortality in the silt treatments. Kaolin at the same dry mass per litre had a different effect on growth and survival.

## Scope And Provenance

Assess premetamorphic hard-clam responses to prepared Wepawaug River bed silt and mineral suspensions in the laboratory.

Selection: The mollusc larva-associated environment has 22 frozen GOLD organism assertions across three ecosystem nodes. In later descriptions of the same 22 accessions, 17 explicitly name bivalve or scallop larvae, one calls its material “calm larvae in shellfish hatchery”, three name turbot larval guts and one names a tank surface in a turbot facility. The source also counts 15 BioSamples separately. A controlled study of premetamorphic hard-clam larvae supplies an independent example of the bivalve component.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcd41f1c5d | data/habitats/host_associated/larvae.yaml | generated | mollusc larva-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcd41f1c5d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcd41f1c5d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcd41f1c5d | The native validation passed. |

## Scientific And Domain Assessments

### Wepawaug River bed silt and shell growth in hard-clam larvae

evidence: supported. Targets: habitatmech:GOLD.bcd41f1c5d.

Davis collected silt from the Wepawaug River bed near Milford, Connecticut. The screened, washed, dried and ground sediment was suspended in seawater for exposures of straight-hinge hard-clam larvae. Doses are grams of dry sediment per litre. The measured organism was the larval clam itself. Straight-hinge larvae were also exposed to suspended commercial kaolin. Figure 3 reports the twelve-day increase in mean shell length as a percentage of the length increment of controls. Each point averages 50 larvae per bottle in duplicate bottles in each of two experiments. Mean shell-length gain over 12 days was approximately normal at 0.75 g dry river silt/L. Figure 3 shows about 75% of the control increment at 2 g/L and about 20% at 4 g/L. The individual maximum length at 2 g/L was 185 µm. Percentages of growth use the gain in length of controls as denominator. At 0.50 g/L, Fig. 3 shows a mean length increment in kaolin of about half the control increment, compared with at least the control increment at the same dry mass concentration of riverbed silt. Growth was absent at higher kaolin concentrations described in the Results. The figure presents descriptive means without error bars. Davis describes mortality as negligible across the tested river-silt concentrations during the 12-day larval trial, including the high-load groups with suppressed shell growth. The article gives no numerical survival fraction or formal comparison for those silt groups. The same 12-day larval study reported approximately 50% mortality at 0.50 g kaolin/L and nearly complete mortality at higher kaolin concentrations. The comparison with silt is descriptive. The two solids had different compositions and particle-size distributions.

## Findings

### F1: Wepawaug River bed silt and shell growth in hard-clam larvae

minor / open / confirmed; issue key: wepawaug-river-silt-and-hard-clam-larvae.

Davis collected silt from the Wepawaug River bed near Milford, Connecticut. The screened, washed, dried and ground sediment was suspended in seawater for exposures of straight-hinge hard-clam larvae. Doses are grams of dry sediment per litre. The measured organism was the larval clam itself. Straight-hinge larvae were also exposed to suspended commercial kaolin. Figure 3 reports the twelve-day increase in mean shell length as a percentage of the length increment of controls. Each point averages 50 larvae per bottle in duplicate bottles in each of two experiments. Mean shell-length gain over 12 days was approximately normal at 0.75 g dry river silt/L. Figure 3 shows about 75% of the control increment at 2 g/L and about 20% at 4 g/L. The individual maximum length at 2 g/L was 185 µm. Percentages of growth use the gain in length of controls as denominator. At 0.50 g/L, Fig. 3 shows a mean length increment in kaolin of about half the control increment, compared with at least the control increment at the same dry mass concentration of riverbed silt. Growth was absent at higher kaolin concentrations described in the Results. The figure presents descriptive means without error bars. Davis describes mortality as negligible across the tested river-silt concentrations during the 12-day larval trial, including the high-load groups with suppressed shell growth. The article gives no numerical survival fraction or formal comparison for those silt groups. The same 12-day larval study reported approximately 50% mortality at 0.50 g kaolin/L and nearly complete mortality at higher kaolin concentrations. The comparison with silt is descriptive. The two solids had different compositions and particle-size distributions.

## Recommended Actions And Acceptance Checks

### ACT1

Add twelve-day physical growth and mortality observations from shell-bearing hard-clam larvae exposed to suspended sediment.

- Check natural sediment collection, the two laboratory trials and bottles, initial developmental stage, elapsed time and the growth denominator.
- Check the silt and kaolin contrasts separately, the limits of the mortality observations and the attested and misclassified GOLD source material.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/larvae.yaml; Native identity and source attestation | supports | The mollusc larva-associated environment has 22 frozen GOLD organism assertions across three ecosystem nodes. In later descriptions of the same 22 accessions, 17 explicitly name bivalve or scallop larvae, one calls its material “calm larvae in shellfish hatchery”, three name turbot larval guts and one names a tank surface in a turbot facility. The source also counts 15 BioSamples separately. A controlled study of premetamorphic hard-clam larvae supplies an independent example of the bivalve component. |
| E2 | https://doi.org/10.2307/1539054; Materials and Methods, pp. 48–50, and Results, pp. 52–53, exposures of straight-hinge larvae | supports | Davis collected silt from the Wepawaug River bed near Milford, Connecticut. The screened, washed, dried and ground sediment was suspended in seawater for exposures of straight-hinge hard-clam larvae. Doses are grams of dry sediment per litre. The measured organism was the larval clam itself. |
| E3 | https://doi.org/10.2307/1539054; Results and Fig. 3 caption, p. 52, physical length endpoint and replication | supports | Straight-hinge larvae were also exposed to suspended commercial kaolin. Figure 3 reports the twelve-day increase in mean shell length as a percentage of the length increment of controls. Each point averages 50 larvae per bottle in duplicate bottles in each of two experiments. |
| E4 | https://doi.org/10.2307/1539054; Figure 3 and Results, pp. 52–53, Wepawaug silt series and twelve-day length increments | supports | Mean shell-length gain over 12 days was approximately normal at 0.75 g dry river silt/L. Figure 3 shows about 75% of the control increment at 2 g/L and about 20% at 4 g/L. The individual maximum length at 2 g/L was 185 µm. Percentages of growth use the gain in length of controls as denominator. |
| E5 | https://doi.org/10.2307/1539054; Figure 3, p. 52, kaolin and silt at 0.50 g/L, and Results, pp. 52–53 | supports | At 0.50 g/L, Fig. 3 shows a mean length increment in kaolin of about half the control increment, compared with at least the control increment at the same dry mass concentration of riverbed silt. Growth was absent at higher kaolin concentrations described in the Results. The figure presents descriptive means without error bars. |
| E6 | https://doi.org/10.2307/1539054; Results, p. 53, qualitative twelve-day survival in riverbed silt | supports | Davis describes mortality as negligible across the tested river-silt concentrations during the 12-day larval trial, including the high-load groups with suppressed shell growth. The article gives no numerical survival fraction or formal comparison for those silt groups. |
| E7 | https://doi.org/10.2307/1539054; Results, pp. 52–53, twelve-day mortality in kaolin and silt | supports | The same 12-day larval study reported approximately 50% mortality at 0.50 g kaolin/L and nearly complete mortality at higher kaolin concentrations. The comparison with silt is descriptive. The two solids had different compositions and particle-size distributions. |

## Limits And Additional Notes

- Prepared riverbed silt and commercial kaolin were compared under laboratory exposure. Processing altered the sediment. The two experiments supplied four bottle groups per point, each represented by 50 measured larvae. The article does not give separate variances, confidence intervals or treatment-specific growth tests for Fig. 3.
- The exposures began with larvae that had already developed in ordinary seawater. The separate experiment in Table I begins with eggs. Its percentage reaching the straight-hinge stage uses a different denominator. The shell-length data do not measure recruitment in the Wepawaug River, sediment transport in the river or microbial community responses.
- Hard-clam larvae in the study are an external example. The native GOLD attestation mixes genuine mollusc material with four fish-related descriptions and an ambiguous collection label. No organism accession or field provenance in the source rows is assigned to the Davis experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T002626Z-wepawaug-river-silt-and-hard-clam-larvae
kind: record
repository: CultureBotAI/HabitatMech
title: Wepawaug River bed silt and shell growth in hard-clam larvae
started_at: '2026-12-18T00:23:31.611626Z'
finished_at: '2026-12-18T00:26:26.213767Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the riverbed silt origin,
    replication, twelve-day shell-length endpoint and mortality prose against the
    original study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In two laboratory experiments, high suspended loads of prepared riverbed
  silt reduced the increase in shell length of hard-clam larvae over 12 days. The
  author reported little apparent mortality in the silt treatments. Kaolin at the
  same dry mass per litre had a different effect on growth and survival.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/larvae.yaml
    sha256: 4468a5b463531556bbd18612c250d7e9b2426e7e4b8bb9b39f5210d13c738ae4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.bcd41f1c5d
  label: mollusc larva-associated environment
  path: data/habitats/host_associated/larvae.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/larvae.yaml
    role: Authoritative study graph
scope:
  description: Assess premetamorphic hard-clam responses to prepared Wepawaug River
    bed silt and mineral suspensions in the laboratory.
  selection: The mollusc larva-associated environment has 22 frozen GOLD organism
    assertions across three ecosystem nodes. In later descriptions of the same 22
    accessions, 17 explicitly name bivalve or scallop larvae, one calls its material
    “calm larvae in shellfish hatchery”, three name turbot larval guts and one names
    a tank surface in a turbot facility. The source also counts 15 BioSamples separately.
    A controlled study of premetamorphic hard-clam larvae supplies an independent
    example of the bivalve component.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcd41f1c5d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/larvae.yaml
  locator: Native identity and source attestation
  summary: The mollusc larva-associated environment has 22 frozen GOLD organism assertions
    across three ecosystem nodes. In later descriptions of the same 22 accessions,
    17 explicitly name bivalve or scallop larvae, one calls its material “calm larvae
    in shellfish hatchery”, three name turbot larval guts and one names a tank surface
    in a turbot facility. The source also counts 15 BioSamples separately. A controlled
    study of premetamorphic hard-clam larvae supplies an independent example of the
    bivalve component.
  snapshot_sha256: 4468a5b463531556bbd18612c250d7e9b2426e7e4b8bb9b39f5210d13c738ae4
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2307/1539054
  locator: Materials and Methods, pp. 48–50, and Results, pp. 52–53, exposures of
    straight-hinge larvae
  summary: Davis collected silt from the Wepawaug River bed near Milford, Connecticut.
    The screened, washed, dried and ground sediment was suspended in seawater for
    exposures of straight-hinge hard-clam larvae. Doses are grams of dry sediment
    per litre. The measured organism was the larval clam itself.
  snapshot_sha256: e7f4367892b65de77faad4eda8191b245369dd7f9d3679084f1facd46416ab78
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2307/1539054
  locator: Results and Fig. 3 caption, p. 52, physical length endpoint and replication
  summary: Straight-hinge larvae were also exposed to suspended commercial kaolin.
    Figure 3 reports the twelve-day increase in mean shell length as a percentage
    of the length increment of controls. Each point averages 50 larvae per bottle
    in duplicate bottles in each of two experiments.
  snapshot_sha256: e7f4367892b65de77faad4eda8191b245369dd7f9d3679084f1facd46416ab78
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2307/1539054
  locator: Figure 3 and Results, pp. 52–53, Wepawaug silt series and twelve-day length
    increments
  summary: Mean shell-length gain over 12 days was approximately normal at 0.75 g
    dry river silt/L. Figure 3 shows about 75% of the control increment at 2 g/L and
    about 20% at 4 g/L. The individual maximum length at 2 g/L was 185 µm. Percentages
    of growth use the gain in length of controls as denominator.
  snapshot_sha256: e7f4367892b65de77faad4eda8191b245369dd7f9d3679084f1facd46416ab78
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2307/1539054
  locator: Figure 3, p. 52, kaolin and silt at 0.50 g/L, and Results, pp. 52–53
  summary: At 0.50 g/L, Fig. 3 shows a mean length increment in kaolin of about half
    the control increment, compared with at least the control increment at the same
    dry mass concentration of riverbed silt. Growth was absent at higher kaolin concentrations
    described in the Results. The figure presents descriptive means without error
    bars.
  snapshot_sha256: e7f4367892b65de77faad4eda8191b245369dd7f9d3679084f1facd46416ab78
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2307/1539054
  locator: Results, p. 53, qualitative twelve-day survival in riverbed silt
  summary: Davis describes mortality as negligible across the tested river-silt concentrations
    during the 12-day larval trial, including the high-load groups with suppressed
    shell growth. The article gives no numerical survival fraction or formal comparison
    for those silt groups.
  snapshot_sha256: e7f4367892b65de77faad4eda8191b245369dd7f9d3679084f1facd46416ab78
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.2307/1539054
  locator: Results, pp. 52–53, twelve-day mortality in kaolin and silt
  summary: The same 12-day larval study reported approximately 50% mortality at 0.50
    g kaolin/L and nearly complete mortality at higher kaolin concentrations. The
    comparison with silt is descriptive. The two solids had different compositions
    and particle-size distributions.
  snapshot_sha256: e7f4367892b65de77faad4eda8191b245369dd7f9d3679084f1facd46416ab78
  accessed_at: '2026-12-18T00:26:26.213767Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/larvae.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcd41f1c5d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/wepawaug-river-silt-and-hard-clam-larvae/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcd41f1c5d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/wepawaug-river-silt-and-hard-clam-larvae/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/wepawaug-river-silt-and-hard-clam-larvae/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcd41f1c5d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Wepawaug River bed silt and shell growth in hard-clam larvae
  outcome: supported
  summary: Davis collected silt from the Wepawaug River bed near Milford, Connecticut.
    The screened, washed, dried and ground sediment was suspended in seawater for
    exposures of straight-hinge hard-clam larvae. Doses are grams of dry sediment
    per litre. The measured organism was the larval clam itself. Straight-hinge larvae
    were also exposed to suspended commercial kaolin. Figure 3 reports the twelve-day
    increase in mean shell length as a percentage of the length increment of controls.
    Each point averages 50 larvae per bottle in duplicate bottles in each of two experiments.
    Mean shell-length gain over 12 days was approximately normal at 0.75 g dry river
    silt/L. Figure 3 shows about 75% of the control increment at 2 g/L and about 20%
    at 4 g/L. The individual maximum length at 2 g/L was 185 µm. Percentages of growth
    use the gain in length of controls as denominator. At 0.50 g/L, Fig. 3 shows a
    mean length increment in kaolin of about half the control increment, compared
    with at least the control increment at the same dry mass concentration of riverbed
    silt. Growth was absent at higher kaolin concentrations described in the Results.
    The figure presents descriptive means without error bars. Davis describes mortality
    as negligible across the tested river-silt concentrations during the 12-day larval
    trial, including the high-load groups with suppressed shell growth. The article
    gives no numerical survival fraction or formal comparison for those silt groups.
    The same 12-day larval study reported approximately 50% mortality at 0.50 g kaolin/L
    and nearly complete mortality at higher kaolin concentrations. The comparison
    with silt is descriptive. The two solids had different compositions and particle-size
    distributions.
  target_ids:
  - habitatmech:GOLD.bcd41f1c5d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: wepawaug-river-silt-and-hard-clam-larvae
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Wepawaug River bed silt and shell growth in hard-clam larvae
  description: Davis collected silt from the Wepawaug River bed near Milford, Connecticut.
    The screened, washed, dried and ground sediment was suspended in seawater for
    exposures of straight-hinge hard-clam larvae. Doses are grams of dry sediment
    per litre. The measured organism was the larval clam itself. Straight-hinge larvae
    were also exposed to suspended commercial kaolin. Figure 3 reports the twelve-day
    increase in mean shell length as a percentage of the length increment of controls.
    Each point averages 50 larvae per bottle in duplicate bottles in each of two experiments.
    Mean shell-length gain over 12 days was approximately normal at 0.75 g dry river
    silt/L. Figure 3 shows about 75% of the control increment at 2 g/L and about 20%
    at 4 g/L. The individual maximum length at 2 g/L was 185 µm. Percentages of growth
    use the gain in length of controls as denominator. At 0.50 g/L, Fig. 3 shows a
    mean length increment in kaolin of about half the control increment, compared
    with at least the control increment at the same dry mass concentration of riverbed
    silt. Growth was absent at higher kaolin concentrations described in the Results.
    The figure presents descriptive means without error bars. Davis describes mortality
    as negligible across the tested river-silt concentrations during the 12-day larval
    trial, including the high-load groups with suppressed shell growth. The article
    gives no numerical survival fraction or formal comparison for those silt groups.
    The same 12-day larval study reported approximately 50% mortality at 0.50 g kaolin/L
    and nearly complete mortality at higher kaolin concentrations. The comparison
    with silt is descriptive. The two solids had different compositions and particle-size
    distributions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.bcd41f1c5d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/larvae.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add twelve-day physical growth and mortality observations from shell-bearing
    hard-clam larvae exposed to suspended sediment.
  finding_ids:
  - F1
  acceptance_checks:
  - Check natural sediment collection, the two laboratory trials and bottles, initial
    developmental stage, elapsed time and the growth denominator.
  - Check the silt and kaolin contrasts separately, the limits of the mortality observations
    and the attested and misclassified GOLD source material.
  target_ids:
  - habitatmech:GOLD.bcd41f1c5d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/larvae.yaml
    role: Authoritative study graph
limitations:
- Prepared riverbed silt and commercial kaolin were compared under laboratory exposure.
  Processing altered the sediment. The two experiments supplied four bottle groups
  per point, each represented by 50 measured larvae. The article does not give separate
  variances, confidence intervals or treatment-specific growth tests for Fig. 3.
- The exposures began with larvae that had already developed in ordinary seawater.
  The separate experiment in Table I begins with eggs. Its percentage reaching the
  straight-hinge stage uses a different denominator. The shell-length data do not
  measure recruitment in the Wepawaug River, sediment transport in the river or microbial
  community responses.
- Hard-clam larvae in the study are an external example. The native GOLD attestation
  mixes genuine mollusc material with four fish-related descriptions and an ambiguous
  collection label. No organism accession or field provenance in the source rows is
  assigned to the Davis experiment.
related_reviews: []
```
