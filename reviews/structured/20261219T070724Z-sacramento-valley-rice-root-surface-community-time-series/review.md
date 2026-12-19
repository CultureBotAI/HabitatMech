# Root-surface community succession after rice transplantation into Davis field soil

- Review: 20261219T070724Z-sacramento-valley-rice-root-surface-community-time-series
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T07:05:05.120216Z
- Finished UTC: 2026-12-19T07:07:24.002673Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After rice was transplanted into Davis field soil, 53 operational taxonomic units previously selected for enrichment inside roots had their highest mean scaled abundance on the root surface at day 8. The surface-only test detected no change in whole-community effective Shannon diversity over time.

## Scope And Provenance

External rice root surfaces in a greenhouse time series using transported Davis rice-field soil.

Selection: The existing rhizoplane studies leave the reported whole-community diversity comparison and interior-selected subset trajectory unrepresented.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001181 | data/habitats/host_associated/rhizoplane.yaml | generated | rhizoplane |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001181 | The native validation passed. |
| overlay | passed | True | ENVO:01001181 | The native validation passed. |
| strict | passed | True | ENVO:01001181 | The native validation passed. |

## Scientific And Domain Assessments

### Temporal change in the sampled rhizoplane assemblage

evidence: supported. Targets: ENVO:01001181.

After rice was transplanted into Davis field soil, 53 operational taxonomic units previously selected for enrichment inside roots had their highest mean scaled abundance on the root surface at day 8. The surface-only test detected no change in whole-community effective Shannon diversity over time.

## Findings

### F1: The rice root-surface community time series is absent

minor / open / confirmed; issue key: sacramento-valley-rice-root-surface-community-time-series.

After rice was transplanted into Davis field soil, 53 operational taxonomic units previously selected for enrichment inside roots had their highest mean scaled abundance on the root surface at day 8. The surface-only test detected no change in whole-community effective Shannon diversity over time.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Davis time series with its six deposited surface sampling dates, selected-subset trajectory and whole-community diversity result.

- Keep the averaged selected-OTU trend scoped to the green root-surface trace.
- Distinguish field soil origin from greenhouse growth and surface archive samples from field replicates.
- Preserve the alpha-diversity null, existing graph identities, source rows and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:01001181; GOLD rhizoplane attestation and the two pre-existing studies | supports | This record denotes the external surface layer of roots and includes a frozen GOLD rhizoplane source path with 19 organism assertions. |
| E2 | https://doi.org/10.1073/pnas.1414592112; Results pp. E917–E918, Figure 6E and its legend, and Methods pp. E918–E919. | supports | Edwards et al. grew rice cultivar M104 in a greenhouse after transplanting seedlings into rice-field soil from Davis, California. They sampled the root-surface community separately from adjoining rhizosphere soil and the root interior. The full experiment ran from day 0 through day 13. The root-surface trace in Figure 6E begins on day 1. The 42-day samples in other panels came from an earlier experiment. |
| E3 | https://www.ebi.ac.uk/ena/browser/view/SRP044745; Study SRP044745, JE.TC time-course records whose titles begin Rhizoplane_. | supports | The deposited time-course study SRP044745 includes 18 distinct root-surface BioSamples, three each on days 1, 2, 3, 5, 8 and 13. The six groups span SAMN03301263 through SAMN03301330, interleaved with other compartments. The three day-3 surface labels end in 1, 2 and 4. These are archived sample counts. The deposit does not identify the number of independently collected fields or establish the denominator of each plotted standard error. |
| E4 | https://doi.org/10.1073/pnas.1414592112; Figure 6E green curve, Results pp. E917–E918. | supports | In Figure 6E the mean scaled abundance of the selected OTUs on the root surface was highest on day 8 and lower on day 13. An earlier greenhouse comparison identified 92 OTUs enriched in the root interior. The authors selected the 53 also detected in the interior during the time series, then followed this same subset in each compartment. The figure shows standard errors on a scale labeled minimum to maximum, without concentration units or a test of the day-8 to day-13 difference. These profiles do not track individual cells moving into the root. |
| E5 | https://doi.org/10.1073/pnas.1414592112; Within-compartment and omnibus diversity tests in the time-course Results, p. E917. | supports | The Results on p. E917 report no significant change through time in within-sample diversity on the root surface. Only unplanted bulk soil showed a significant time effect when compartments were tested separately. Across compartments the authors report P&lt;2×10⁻¹⁶ for compartment and P=0.042 for its interaction with sampling time. Those P values describe the joint analysis, separately from the surface-only result and the selected-OTU trajectory in Figure 6E. |
| E6 | https://github.com/ricemicrobiome/Edwards-et-al.-2014/blob/b0d76a3636904b69a7f2edc62f3f32db02f5eb6c/TimeCourse/alpha_div.r; Investigator repository, TimeCourse/alpha_div.r, exponential Shannon index and separate rhizoplane regression. | supports | The authors’ time-course analysis calculates the exponential of the Shannon index for each sample. It includes a separate root-surface model of that effective diversity against sampling day, restricted to the series through day 13. |

## Limits And Additional Notes

- The 53 taxa form an interior-selected subset detected in the time series. The scaled surface trajectory neither follows individual cells nor measures absolute population size.
- The study used transported soil in a greenhouse and reported a standard error for a relative trajectory. It gave no pairwise test for the day 8 to day 13 decline in Figure 6E.
- The 18 archived root-surface samples include three per sampled day. The printed main Results and investigator analysis code support the diversity result. The separate S25/S23 supplement was unavailable for an independent numerical reread.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T070724Z-sacramento-valley-rice-root-surface-community-time-series
kind: record
repository: CultureBotAI/HabitatMech
title: Root-surface community succession after rice transplantation into Davis field
  soil
started_at: '2026-12-19T07:05:05.120216Z'
finished_at: '2026-12-19T07:07:24.002673Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the root-surface curve from the paginated author original,
    the deposited surface sample counts from archive records and the diversity index
    from a fixed revision of the investigators’ analysis.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After rice was transplanted into Davis field soil, 53 operational taxonomic
  units previously selected for enrichment inside roots had their highest mean scaled
  abundance on the root surface at day 8. The surface-only test detected no change
  in whole-community effective Shannon diversity over time.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: working_tree
  inputs:
  - path: curation/causal_graphs/rhizoplane.yaml
    sha256: 06215ebe109afa29bb2c449a1a38af1787690a5245ea241ff476785c8fcd24a2
    role: context
  - path: data/habitats/host_associated/rhizoplane.yaml
    sha256: e826e751a3b88b7758a2e7fe390e05f3a4e9bc7190f1c5a7cd41b7cdd6a95104
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T220702Z-rice-field-root-plaque/review.yaml
    sha256: 36785b0fc8c0a61d999c633ab64c9abe9f5a52f301972568e8693f5e41f3f224
    role: context
targets:
- target_id: ENVO:01001181
  label: rhizoplane
  path: data/habitats/host_associated/rhizoplane.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
scope:
  description: External rice root surfaces in a greenhouse time series using transported
    Davis rice-field soil.
  selection: The existing rhizoplane studies leave the reported whole-community diversity
    comparison and interior-selected subset trajectory unrepresented.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001181
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:01001181
  locator: GOLD rhizoplane attestation and the two pre-existing studies
  summary: This record denotes the external surface layer of roots and includes a
    frozen GOLD rhizoplane source path with 19 organism assertions.
  snapshot_sha256: e826e751a3b88b7758a2e7fe390e05f3a4e9bc7190f1c5a7cd41b7cdd6a95104
  accessed_at: '2026-12-19T07:07:24.002673Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1414592112
  locator: Results pp. E917–E918, Figure 6E and its legend, and Methods pp. E918–E919.
  summary: Edwards et al. grew rice cultivar M104 in a greenhouse after transplanting
    seedlings into rice-field soil from Davis, California. They sampled the root-surface
    community separately from adjoining rhizosphere soil and the root interior. The
    full experiment ran from day 0 through day 13. The root-surface trace in Figure
    6E begins on day 1. The 42-day samples in other panels came from an earlier experiment.
  snapshot_sha256: 705c7ea3aca36c1fc184531f8f6b58eeab8ef4f1a04bbada965c5b5b7611775a
  accessed_at: '2026-12-19T07:07:24.002673Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/ena/browser/view/SRP044745
  locator: Study SRP044745, JE.TC time-course records whose titles begin Rhizoplane_.
  summary: The deposited time-course study SRP044745 includes 18 distinct root-surface
    BioSamples, three each on days 1, 2, 3, 5, 8 and 13. The six groups span SAMN03301263
    through SAMN03301330, interleaved with other compartments. The three day-3 surface
    labels end in 1, 2 and 4. These are archived sample counts. The deposit does not
    identify the number of independently collected fields or establish the denominator
    of each plotted standard error.
  snapshot_sha256: 7237f7093a51a6c5fee1cbcc96dace356a5da267d413407975ec1f1d2c60fa4b
  accessed_at: '2026-12-19T07:07:24.002673Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1414592112
  locator: Figure 6E green curve, Results pp. E917–E918.
  summary: In Figure 6E the mean scaled abundance of the selected OTUs on the root
    surface was highest on day 8 and lower on day 13. An earlier greenhouse comparison
    identified 92 OTUs enriched in the root interior. The authors selected the 53
    also detected in the interior during the time series, then followed this same
    subset in each compartment. The figure shows standard errors on a scale labeled
    minimum to maximum, without concentration units or a test of the day-8 to day-13
    difference. These profiles do not track individual cells moving into the root.
  snapshot_sha256: 705c7ea3aca36c1fc184531f8f6b58eeab8ef4f1a04bbada965c5b5b7611775a
  accessed_at: '2026-12-19T07:07:24.002673Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1414592112
  locator: Within-compartment and omnibus diversity tests in the time-course Results,
    p. E917.
  summary: The Results on p. E917 report no significant change through time in within-sample
    diversity on the root surface. Only unplanted bulk soil showed a significant time
    effect when compartments were tested separately. Across compartments the authors
    report P<2×10⁻¹⁶ for compartment and P=0.042 for its interaction with sampling
    time. Those P values describe the joint analysis, separately from the surface-only
    result and the selected-OTU trajectory in Figure 6E.
  snapshot_sha256: 705c7ea3aca36c1fc184531f8f6b58eeab8ef4f1a04bbada965c5b5b7611775a
  accessed_at: '2026-12-19T07:07:24.002673Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://github.com/ricemicrobiome/Edwards-et-al.-2014/blob/b0d76a3636904b69a7f2edc62f3f32db02f5eb6c/TimeCourse/alpha_div.r
  locator: Investigator repository, TimeCourse/alpha_div.r, exponential Shannon index
    and separate rhizoplane regression.
  summary: The authors’ time-course analysis calculates the exponential of the Shannon
    index for each sample. It includes a separate root-surface model of that effective
    diversity against sampling day, restricted to the series through day 13.
  snapshot_sha256: 9fb0ab81d573f6d2533a6850969868d3a9d12b915e2ab2d188248b96d42095e5
  accessed_at: '2026-12-19T07:07:24.002673Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizoplane.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edwards-davis-rhizoplane/.temp/sacramento-valley-rice-root-surface-community-time-series/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edwards-davis-rhizoplane/.temp/sacramento-valley-rice-root-surface-community-time-series/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-edwards-davis-rhizoplane/.temp/sacramento-valley-rice-root-surface-community-time-series/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001181
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Temporal change in the sampled rhizoplane assemblage
  outcome: supported
  summary: After rice was transplanted into Davis field soil, 53 operational taxonomic
    units previously selected for enrichment inside roots had their highest mean scaled
    abundance on the root surface at day 8. The surface-only test detected no change
    in whole-community effective Shannon diversity over time.
  target_ids:
  - ENVO:01001181
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: sacramento-valley-rice-root-surface-community-time-series
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The rice root-surface community time series is absent
  description: After rice was transplanted into Davis field soil, 53 operational taxonomic
    units previously selected for enrichment inside roots had their highest mean scaled
    abundance on the root surface at day 8. The surface-only test detected no change
    in whole-community effective Shannon diversity over time.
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
  - ENVO:01001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Davis time series with its six deposited surface sampling dates,
    selected-subset trajectory and whole-community diversity result.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the averaged selected-OTU trend scoped to the green root-surface trace.
  - Distinguish field soil origin from greenhouse growth and surface archive samples
    from field replicates.
  - Preserve the alpha-diversity null, existing graph identities, source rows and
    history.
  target_ids:
  - ENVO:01001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizoplane.yaml
    role: Authoritative study graph
limitations:
- The 53 taxa form an interior-selected subset detected in the time series. The scaled
  surface trajectory neither follows individual cells nor measures absolute population
  size.
- The study used transported soil in a greenhouse and reported a standard error for
  a relative trajectory. It gave no pairwise test for the day 8 to day 13 decline
  in Figure 6E.
- The 18 archived root-surface samples include three per sampled day. The printed
  main Results and investigator analysis code support the diversity result. The separate
  S25/S23 supplement was unavailable for an independent numerical reread.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T220702Z-rice-field-root-plaque
  relationship: follows_up
```
