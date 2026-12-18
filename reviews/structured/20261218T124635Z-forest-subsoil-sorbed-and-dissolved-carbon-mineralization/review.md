# Carbon mineralization of spruce organic matter in solution and after sorption to a forest Bw horizon

- Review: 20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T12:45:17.706340Z
- Finished UTC: 2026-12-18T12:46:35.145365Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Less carbon was mineralized after sorption of two forest-floor dissolved fractions to a Bw horizon, compared with the corresponding source solutions. The 50-day Oa observations and the final Oa and Oi fractions document different times in the same experiment.

## Scope And Provenance

One existing synthesis edge relates access to organic matter and carbon turnover. The soil owner admits the independent forest mineral subsoil and the comparison is limited to that material.

Selection: The existing evidence describes pore connections and particulate organic-matter loss. A mineral-association experiment also measured the mineralized carbon fraction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0fe652ab7a3bdf807e5fb48d016698b004f7e46a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Observed mineralization of forest-floor carbon before and after mineral-soil sorption

evidence: supported. Targets: ENVO:00001998.

Kalbitz et al. measured cumulative headspace CO₂ during a year-long incubation of dissolved organic material from spruce Oa and Oi horizons, comparing each solution with material sorbed to the Bw horizon of a Haplic Podzol. Egbert Matzner’s Bayreuth presentation of these data (slide 57) shows approximately 28% and 5% of initial C mineralized for dissolved and sorbed Oa material, respectively. For Oi material the corresponding fractions were approximately 77% and 14%. Each percentage uses the initial C of its own fraction. Sorption also selected the compounds present in the retained material. The experiment leaves the contribution of restricted physical access unresolved. Kalbitz and Kaiser, Table 1, first two rows and footnote b, report the 50-day data from the same Bw-horizon experiment. Of the initial Oa-derived carbon, 18.6% was mineralized in solution and 1.4% after sorption. The measured percentages occupy the first numerical column. The adjacent columns give parameters of a fitted exponential model. These are earlier observations in the same incubation series.

## Findings

### F1: The organic-access edge omits a measured mineralization comparison in forest subsoil

minor / open / confirmed; issue key: forest-subsoil-sorbed-and-dissolved-carbon-mineralization.

Physical access and compositional selection may both contribute to the difference in released CO₂ between the dissolved and sorbed treatments. Its magnitude and time course were absent from the edge.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured Oa and Oi dissolved versus sorbed carbon mineralization to the existing synthesis edge with separate denominators and measurement times.

- Verify the relative mineralized fractions, both O-horizon sources, the receiving Bw material and initial-C denominators.
- Distinguish the first author’s 50-day observations from the one-year outcome and fitted rate constants.
- Preserve every earlier evidence item, edge, node and independent study graph and validate the regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil.yaml; Soil pore organic-matter microhabitats, organic access and carbon turnover edge | supports | The edge currently links a synthesis and an observational contrast between connected and disconnected particulate material. |
| E2 | reviews/structured/20261218T123024Z-root-soil-mineral-association-and-peat-enzyme-responses/review.yaml; Preceding primary-source review of enzymatic release and peat carbon mobilization | supports | The earlier contributions and all existing evidence remain in the graph. |
| E3 | DOI:10.1016/j.soilbio.2004.11.028; Study team’s publication page and original abstract | supports | The authors report frequent headspace CO₂ measurements, a dissolved comparator from the same source and a one-third to one-sixth mineralized fraction following sorption across substrates. |
| E4 | DOI:10.1016/j.soilbio.2004.11.028; Study coauthor Egbert Matzner, slide 57, citing Kalbitz et al. 2005 | supports | Kalbitz et al. measured cumulative headspace CO₂ during a year-long incubation of dissolved organic material from spruce Oa and Oi horizons, comparing each solution with material sorbed to the Bw horizon of a Haplic Podzol. Egbert Matzner’s Bayreuth presentation of these data (slide 57) shows approximately 28% and 5% of initial C mineralized for dissolved and sorbed Oa material, respectively. For Oi material the corresponding fractions were approximately 77% and 14%. Each percentage uses the initial C of its own fraction. Sorption also selected the compounds present in the retained material. The experiment leaves the contribution of restricted physical access unresolved. |
| E5 | DOI:10.1002/jpln.200700043; Kalbitz and Kaiser (2008), Table 1 and footnote b, Table 3 caption | supports | Kalbitz and Kaiser, Table 1, first two rows and footnote b, report the 50-day data from the same Bw-horizon experiment. Of the initial Oa-derived carbon, 18.6% was mineralized in solution and 1.4% after sorption. The measured percentages occupy the first numerical column. The adjacent columns give parameters of a fitted exponential model. These are earlier observations in the same incubation series. |

## Limits And Additional Notes

- The investigators reported the one-year experiment separately from the coauthor presentation plotting the treatment-specific fractions. The original journal full text was unavailable through the configured access route. The selected sources do not establish field replication, per-treatment vessel counts or the meaning of the plotted error bars.
- Sorption selected compounds of differing degradability. Microscopic substrate access was not directly measured. Model residence times and extrapolated field stocks are separate from measured CO₂.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon mineralization of spruce organic matter in solution and after sorption
  to a forest Bw horizon
started_at: '2026-12-18T12:45:17.706340Z'
finished_at: '2026-12-18T12:46:35.145365Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original publication abstract
    and treatment-specific plotted percentages from the study coauthor. The earlier
    Oa data were verified in the first author’s published follow-up table.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Less carbon was mineralized after sorption of two forest-floor dissolved
  fractions to a Bw horizon, compared with the corresponding source solutions. The
  50-day Oa observations and the final Oa and Oi fractions document different times
  in the same experiment.
source:
  git_revision: 0fe652ab7a3bdf807e5fb48d016698b004f7e46a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: 26bf96f63984dbcd200360f63010736580d34fea9ed8e4321f5f6cd7b8d2e4f5
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261218T123024Z-root-soil-mineral-association-and-peat-enzyme-responses/review.yaml
    sha256: e9068b4d4a6f374b8e19e839becc4a1590c0f7b7d5f656985b74a0c12fcd80e3
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: One existing synthesis edge relates access to organic matter and carbon
    turnover. The soil owner admits the independent forest mineral subsoil and the
    comparison is limited to that material.
  selection: The existing evidence describes pore connections and particulate organic-matter
    loss. A mineral-association experiment also measured the mineralized carbon fraction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil.yaml
  locator: Soil pore organic-matter microhabitats, organic access and carbon turnover
    edge
  summary: The edge currently links a synthesis and an observational contrast between
    connected and disconnected particulate material.
  snapshot_sha256: e23e422d08b749cdc9ea3b754a5c0f2f68020310c99ae841b6e4966efcb096bd
  accessed_at: '2026-12-18T12:46:35.145365Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261218T123024Z-root-soil-mineral-association-and-peat-enzyme-responses/review.yaml
  locator: Preceding primary-source review of enzymatic release and peat carbon mobilization
  summary: The earlier contributions and all existing evidence remain in the graph.
  snapshot_sha256: e9068b4d4a6f374b8e19e839becc4a1590c0f7b7d5f656985b74a0c12fcd80e3
  accessed_at: '2026-12-18T12:46:35.145365Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2004.11.028
  locator: Study team’s publication page and original abstract
  summary: The authors report frequent headspace CO₂ measurements, a dissolved comparator
    from the same source and a one-third to one-sixth mineralized fraction following
    sorption across substrates.
  snapshot_sha256: fb4324fa2f3a5be389e2864ffb9d169a1d9768c507acf1ed5df3c4c3189720e9
  accessed_at: '2026-12-18T12:46:35.145365Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2004.11.028
  locator: Study coauthor Egbert Matzner, slide 57, citing Kalbitz et al. 2005
  summary: Kalbitz et al. measured cumulative headspace CO₂ during a year-long incubation
    of dissolved organic material from spruce Oa and Oi horizons, comparing each solution
    with material sorbed to the Bw horizon of a Haplic Podzol. Egbert Matzner’s Bayreuth
    presentation of these data (slide 57) shows approximately 28% and 5% of initial
    C mineralized for dissolved and sorbed Oa material, respectively. For Oi material
    the corresponding fractions were approximately 77% and 14%. Each percentage uses
    the initial C of its own fraction. Sorption also selected the compounds present
    in the retained material. The experiment leaves the contribution of restricted
    physical access unresolved.
  snapshot_sha256: 8bf9800e2047faf780f76dca44bed58dff024037223a76d0c414709ce00f3cb7
  accessed_at: '2026-12-18T12:46:35.145365Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1002/jpln.200700043
  locator: Kalbitz and Kaiser (2008), Table 1 and footnote b, Table 3 caption
  summary: Kalbitz and Kaiser, Table 1, first two rows and footnote b, report the
    50-day data from the same Bw-horizon experiment. Of the initial Oa-derived carbon,
    18.6% was mineralized in solution and 1.4% after sorption. The measured percentages
    occupy the first numerical column. The adjacent columns give parameters of a fitted
    exponential model. These are earlier observations in the same incubation series.
  snapshot_sha256: 28ee785d977bb64e33129242861da7d0a2155999effbcdb70b120a896e91e87b
  accessed_at: '2026-12-18T12:46:35.145365Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/forest-subsoil-sorbed-and-dissolved-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/forest-subsoil-sorbed-and-dissolved-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/forest-subsoil-sorbed-and-dissolved-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Observed mineralization of forest-floor carbon before and after mineral-soil
    sorption
  outcome: supported
  summary: Kalbitz et al. measured cumulative headspace CO₂ during a year-long incubation
    of dissolved organic material from spruce Oa and Oi horizons, comparing each solution
    with material sorbed to the Bw horizon of a Haplic Podzol. Egbert Matzner’s Bayreuth
    presentation of these data (slide 57) shows approximately 28% and 5% of initial
    C mineralized for dissolved and sorbed Oa material, respectively. For Oi material
    the corresponding fractions were approximately 77% and 14%. Each percentage uses
    the initial C of its own fraction. Sorption also selected the compounds present
    in the retained material. The experiment leaves the contribution of restricted
    physical access unresolved. Kalbitz and Kaiser, Table 1, first two rows and footnote
    b, report the 50-day data from the same Bw-horizon experiment. Of the initial
    Oa-derived carbon, 18.6% was mineralized in solution and 1.4% after sorption.
    The measured percentages occupy the first numerical column. The adjacent columns
    give parameters of a fitted exponential model. These are earlier observations
    in the same incubation series.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: forest-subsoil-sorbed-and-dissolved-carbon-mineralization
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The organic-access edge omits a measured mineralization comparison in forest
    subsoil
  description: Physical access and compositional selection may both contribute to
    the difference in released CO₂ between the dissolved and sorbed treatments. Its
    magnitude and time course were absent from the edge.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured Oa and Oi dissolved versus sorbed carbon mineralization
    to the existing synthesis edge with separate denominators and measurement times.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the relative mineralized fractions, both O-horizon sources, the receiving
    Bw material and initial-C denominators.
  - Distinguish the first author’s 50-day observations from the one-year outcome and
    fitted rate constants.
  - Preserve every earlier evidence item, edge, node and independent study graph and
    validate the regenerated record.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- The investigators reported the one-year experiment separately from the coauthor
  presentation plotting the treatment-specific fractions. The original journal full
  text was unavailable through the configured access route. The selected sources do
  not establish field replication, per-treatment vessel counts or the meaning of the
  plotted error bars.
- Sorption selected compounds of differing degradability. Microscopic substrate access
  was not directly measured. Model residence times and extrapolated field stocks are
  separate from measured CO₂.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T123024Z-root-soil-mineral-association-and-peat-enzyme-responses
  relationship: The previous review addressed enzymatic release and carbon mobilization.
    This review concerns the fraction mineralized in a separate sorption experiment.
```
