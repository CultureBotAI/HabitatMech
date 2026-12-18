# Field soil contact and particulate loading on the human skin surface

- Review: 20261218T034400Z-field-soil-contact-and-human-skin-surface-loading
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T03:42:31.940712Z
- Finished UTC: 2026-12-18T03:44:00.878313Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil-contact activities left measurable particles on the human skin surface. After wet-field rugby, hand and lower-leg geometric mean loadings were similar in magnitude. In both groups of farmers, geometric mean loading was higher on hands than on lower legs.

## Scope And Provenance

External skin surfaces sampled from field participants during soil-contact activities.

Selection: The GOLD path identifies the human skin surface as the habitat. The investigators measured soil particles recovered from the skin of volunteers following outdoor activities.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b40f9c3903 | data/habitats/host_associated/skin_surface.yaml | generated | human skin surface environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b40f9c3903 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b40f9c3903 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b40f9c3903 | The native validation passed. |

## Scientific And Domain Assessments

### Field soil contact and regional skin surface loading

evidence: supported. Targets: habitatmech:GOLD.b40f9c3903.

Eight adult men practised rugby for 105 minutes on a wet field with patches of grass and bare earth. They wore shorts and short sleeves. Investigators washed each sampled skin region before and after practice. After rugby, hand and forearm geometric means were 0.40 and 0.27 mg soil/cm². Lower-leg and face means were 0.36 and 0.059 mg/cm². The 95% confidence intervals for hands and lower legs were 0.26–0.62 and 0.23–0.55 mg/cm². After two hours of weeding, cultivating or related work, the May and July farmer groups had geometric mean hand loadings of 0.41 and 0.47 mg soil/cm². Their corresponding lower-leg means were 0.0059 and 0.037 mg/cm². The groups wore different clothing. Across sampled activities, paired pre- and post-activity measurements generally showed higher loading after activity. Wilcoxon signed-rank tests gave P &lt; 0.0001 for hands (87 pairs), forearms (87), lower legs (83) and faces (73). The test for feet gave P = 0.055 (17 pairs).

## Findings

### F1: Field measurements distinguish hand, forearm, lower-leg and face loading after soil contact

minor / open / confirmed; issue key: field-soil-contact-and-human-skin-surface-loading.

Eight adult men practised rugby for 105 minutes on a wet field with patches of grass and bare earth. They wore shorts and short sleeves. Investigators washed each sampled skin region before and after practice. After rugby, hand and forearm geometric means were 0.40 and 0.27 mg soil/cm². Lower-leg and face means were 0.36 and 0.059 mg/cm². The 95% confidence intervals for hands and lower legs were 0.26–0.62 and 0.23–0.55 mg/cm². After two hours of weeding, cultivating or related work, the May and July farmer groups had geometric mean hand loadings of 0.41 and 0.47 mg soil/cm². Their corresponding lower-leg means were 0.0059 and 0.037 mg/cm². The groups wore different clothing. Across sampled activities, paired pre- and post-activity measurements generally showed higher loading after activity. Wilcoxon signed-rank tests gave P &lt; 0.0001 for hands (87 pairs), forearms (87), lower legs (83) and faces (73). The test for feet gave P = 0.055 (17 pairs).

## Recommended Actions And Acceptance Checks

### ACT1

Add the field measurements of skin surface loading, preserving the sampled region, study group and distinction between post-activity means and paired comparisons.

- Compare the participant groups, duration and clothing with Table II and the field descriptions.
- Check quantitative loadings and their units against the printed Table IV.
- Verify the pooled paired tests, normalize loads to skin area, and preserve the original GOLD skin-surface attestation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/skin_surface.yaml; Native identity and source attestation | supports | The GOLD path identifies the human skin surface as the habitat. The investigators measured soil particles recovered from the skin of volunteers following outdoor activities. |
| E2 | https://doi.org/10.1111/j.1539-6924.1996.tb01441.x; Table II and §2.2.4, p. 117 | supports | Eight adult men practised rugby for 105 minutes on a wet field with patches of grass and bare earth. They wore shorts and short sleeves. Investigators washed each sampled skin region before and after practice. |
| E3 | https://doi.org/10.1111/j.1539-6924.1996.tb01441.x; Table IV, p. 121, rugby row | supports | After rugby, hand and forearm geometric means were 0.40 and 0.27 mg soil/cm². Lower-leg and face means were 0.36 and 0.059 mg/cm². The 95% confidence intervals for hands and lower legs were 0.26–0.62 and 0.23–0.55 mg/cm². |
| E4 | https://doi.org/10.1111/j.1539-6924.1996.tb01441.x; Table II and §2.2.5, p. 117 and Table IV, p. 121, Farmers 1 and 2 | supports | After two hours of weeding, cultivating or related work, the May and July farmer groups had geometric mean hand loadings of 0.41 and 0.47 mg soil/cm². Their corresponding lower-leg means were 0.0059 and 0.037 mg/cm². The groups wore different clothing. |
| E5 | https://doi.org/10.1111/j.1539-6924.1996.tb01441.x; §§2.3 and 3, pp. 118–119 and Figure 1 | supports | Across sampled activities, paired pre- and post-activity measurements generally showed higher loading after activity. Wilcoxon signed-rank tests gave P &lt; 0.0001 for hands (87 pairs), forearms (87), lower legs (83) and faces (73). The test for feet gave P = 0.055 (17 pairs). |

## Limits And Additional Notes

- Geometric means describe dry particulate mass recovered by washing and normalized to estimated skin area. Local coverage can be uneven. The data do not measure penetration through the skin, microbiome changes or the composition of the particles.
- Weather, clothing, activity and participants differed across groups. Cross-group loading differences cannot isolate the effect of a particular soil property. The post-activity means include the background present at the time of sampling.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T034400Z-field-soil-contact-and-human-skin-surface-loading
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil contact and particulate loading on the human skin surface
started_at: '2026-12-18T03:42:31.940712Z'
finished_at: '2026-12-18T03:44:00.878313Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary article’s printed tables, regional skin
    wash measurements and paired statistical tests against the native GOLD habitat
    and its single source attestation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil-contact activities left measurable particles on the human skin surface.
  After wet-field rugby, hand and lower-leg geometric mean loadings were similar in
  magnitude. In both groups of farmers, geometric mean loading was higher on hands
  than on lower legs.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/skin_surface.yaml
    sha256: 821a8d3406bb8c8d75ce0062b995debace175a330004cc6e204d38cd5f6e247a
    role: target
targets:
- target_id: habitatmech:GOLD.b40f9c3903
  label: human skin surface environment
  path: data/habitats/host_associated/skin_surface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skin_surface.yaml
    role: Authoritative study graph
scope:
  description: External skin surfaces sampled from field participants during soil-contact
    activities.
  selection: The GOLD path identifies the human skin surface as the habitat. The investigators
    measured soil particles recovered from the skin of volunteers following outdoor
    activities.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b40f9c3903
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/skin_surface.yaml
  locator: Native identity and source attestation
  summary: The GOLD path identifies the human skin surface as the habitat. The investigators
    measured soil particles recovered from the skin of volunteers following outdoor
    activities.
  snapshot_sha256: 821a8d3406bb8c8d75ce0062b995debace175a330004cc6e204d38cd5f6e247a
  accessed_at: '2026-12-18T03:44:00.878313Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1539-6924.1996.tb01441.x
  locator: Table II and §2.2.4, p. 117
  summary: Eight adult men practised rugby for 105 minutes on a wet field with patches
    of grass and bare earth. They wore shorts and short sleeves. Investigators washed
    each sampled skin region before and after practice.
  snapshot_sha256: 1f60ab8b0bfb6dcf737905d6d6773b415ee2a4dfd5893af136ae90bd927436c1
  accessed_at: '2026-12-18T03:44:00.878313Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1539-6924.1996.tb01441.x
  locator: Table IV, p. 121, rugby row
  summary: After rugby, hand and forearm geometric means were 0.40 and 0.27 mg soil/cm².
    Lower-leg and face means were 0.36 and 0.059 mg/cm². The 95% confidence intervals
    for hands and lower legs were 0.26–0.62 and 0.23–0.55 mg/cm².
  snapshot_sha256: 1f60ab8b0bfb6dcf737905d6d6773b415ee2a4dfd5893af136ae90bd927436c1
  accessed_at: '2026-12-18T03:44:00.878313Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1539-6924.1996.tb01441.x
  locator: Table II and §2.2.5, p. 117 and Table IV, p. 121, Farmers 1 and 2
  summary: After two hours of weeding, cultivating or related work, the May and July
    farmer groups had geometric mean hand loadings of 0.41 and 0.47 mg soil/cm². Their
    corresponding lower-leg means were 0.0059 and 0.037 mg/cm². The groups wore different
    clothing.
  snapshot_sha256: 1f60ab8b0bfb6dcf737905d6d6773b415ee2a4dfd5893af136ae90bd927436c1
  accessed_at: '2026-12-18T03:44:00.878313Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1539-6924.1996.tb01441.x
  locator: §§2.3 and 3, pp. 118–119 and Figure 1
  summary: Across sampled activities, paired pre- and post-activity measurements generally
    showed higher loading after activity. Wilcoxon signed-rank tests gave P < 0.0001
    for hands (87 pairs), forearms (87), lower legs (83) and faces (73). The test
    for feet gave P = 0.055 (17 pairs).
  snapshot_sha256: 1f60ab8b0bfb6dcf737905d6d6773b415ee2a4dfd5893af136ae90bd927436c1
  accessed_at: '2026-12-18T03:44:00.878313Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/skin_surface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b40f9c3903
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/field-soil-contact-and-human-skin-surface-loading/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b40f9c3903
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/field-soil-contact-and-human-skin-surface-loading/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/field-soil-contact-and-human-skin-surface-loading/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b40f9c3903
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field soil contact and regional skin surface loading
  outcome: supported
  summary: Eight adult men practised rugby for 105 minutes on a wet field with patches
    of grass and bare earth. They wore shorts and short sleeves. Investigators washed
    each sampled skin region before and after practice. After rugby, hand and forearm
    geometric means were 0.40 and 0.27 mg soil/cm². Lower-leg and face means were
    0.36 and 0.059 mg/cm². The 95% confidence intervals for hands and lower legs were
    0.26–0.62 and 0.23–0.55 mg/cm². After two hours of weeding, cultivating or related
    work, the May and July farmer groups had geometric mean hand loadings of 0.41
    and 0.47 mg soil/cm². Their corresponding lower-leg means were 0.0059 and 0.037
    mg/cm². The groups wore different clothing. Across sampled activities, paired
    pre- and post-activity measurements generally showed higher loading after activity.
    Wilcoxon signed-rank tests gave P < 0.0001 for hands (87 pairs), forearms (87),
    lower legs (83) and faces (73). The test for feet gave P = 0.055 (17 pairs).
  target_ids:
  - habitatmech:GOLD.b40f9c3903
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: field-soil-contact-and-human-skin-surface-loading
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field measurements distinguish hand, forearm, lower-leg and face loading
    after soil contact
  description: Eight adult men practised rugby for 105 minutes on a wet field with
    patches of grass and bare earth. They wore shorts and short sleeves. Investigators
    washed each sampled skin region before and after practice. After rugby, hand and
    forearm geometric means were 0.40 and 0.27 mg soil/cm². Lower-leg and face means
    were 0.36 and 0.059 mg/cm². The 95% confidence intervals for hands and lower legs
    were 0.26–0.62 and 0.23–0.55 mg/cm². After two hours of weeding, cultivating or
    related work, the May and July farmer groups had geometric mean hand loadings
    of 0.41 and 0.47 mg soil/cm². Their corresponding lower-leg means were 0.0059
    and 0.037 mg/cm². The groups wore different clothing. Across sampled activities,
    paired pre- and post-activity measurements generally showed higher loading after
    activity. Wilcoxon signed-rank tests gave P < 0.0001 for hands (87 pairs), forearms
    (87), lower legs (83) and faces (73). The test for feet gave P = 0.055 (17 pairs).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b40f9c3903
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skin_surface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field measurements of skin surface loading, preserving the
    sampled region, study group and distinction between post-activity means and paired
    comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the participant groups, duration and clothing with Table II and the field
    descriptions.
  - Check quantitative loadings and their units against the printed Table IV.
  - Verify the pooled paired tests, normalize loads to skin area, and preserve the
    original GOLD skin-surface attestation.
  target_ids:
  - habitatmech:GOLD.b40f9c3903
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skin_surface.yaml
    role: Authoritative study graph
limitations:
- Geometric means describe dry particulate mass recovered by washing and normalized
  to estimated skin area. Local coverage can be uneven. The data do not measure penetration
  through the skin, microbiome changes or the composition of the particles.
- Weather, clothing, activity and participants differed across groups. Cross-group
  loading differences cannot isolate the effect of a particular soil property. The
  post-activity means include the background present at the time of sampling.
related_reviews: []
```
