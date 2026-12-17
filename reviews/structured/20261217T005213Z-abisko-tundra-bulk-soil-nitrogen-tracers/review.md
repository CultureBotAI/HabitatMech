# Nitrogen tracer recovery in bulk soil at two Abisko tundra sites

- Review: 20261217T005213Z-abisko-tundra-bulk-soil-nitrogen-tracers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:51:18.165757Z
- Finished UTC: 2026-12-17T00:52:13.082380Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Microbial recovery of applied nitrogen-15 in bulk soil fell by about half between days 2 and 26 at two tundra sites near Abisko. Tracer form affected microbial recovery at the shrub site. Dissolved recovery also differed between sites.

## Scope And Provenance

Root-sorted bulk soil from labeled plots at one heath and one shrub tundra site near Abisko, Sweden.

Selection: The authors used mixed soil subsamples from field columns and removed roots and rhizomes for separate plant measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5e7080e54ba10d7d6511717c99f47004a3f4068d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.660a97fe3c | data/habitats/terrestrial/bulk_soil__9c49c281.yaml | generated | tundra bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |

## Scientific And Domain Assessments

### Effects of harvest time and tracer form on extractable microbial nitrogen tracer recovery

evidence: supported. Targets: habitatmech:GOLD.660a97fe3c.

At separate harvests six plots per treatment provided bulk soil. The authors removed roots and rhizomes from mixed soil subsamples taken to 10 cm at the heath and 15 cm at the shrub site. Extractable microbial biomass contained about half as much of the applied nitrogen-15 on day 26 as on day 2. Each site showed a harvest effect (P &lt; 0.01). At the shrub site, microbial tracer recovery was lower for nitrate than for ammonium or glycine. The authors found no significant form effect at the heath. Dissolved total nitrogen held 0.08–0.24% of the added tracer at the heath and 0.30–0.46% at the shrub site (site P &lt; 0.001).

## Findings

### F1: Extractable microbial tracer recovery fell between field harvests at both tundra sites

minor / open / confirmed; issue key: abisko-tundra-bulk-soil-nitrogen-tracers.

At separate harvests six plots per treatment provided bulk soil. The authors removed roots and rhizomes from mixed soil subsamples taken to 10 cm at the heath and 15 cm at the shrub site. Extractable microbial biomass contained about half as much of the applied nitrogen-15 on day 26 as on day 2. Each site showed a harvest effect (P &lt; 0.01). At the shrub site, microbial tracer recovery was lower for nitrate than for ammonium or glycine. The authors found no significant form effect at the heath. Dissolved total nitrogen held 0.08–0.24% of the added tracer at the heath and 0.30–0.46% at the shrub site (site P &lt; 0.001).

## Recommended Actions And Acceptance Checks

### ACT1

Add the effects of harvest time and tracer form and the observed site difference in dissolved tracer recovery.

- Verify root sorting and separate field harvests.
- Use applied tracer as the denominator.
- Distinguish the extractable microbial and dissolved pools.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__9c49c281.yaml; Native identity and source attestation | supports | The authors used mixed soil subsamples from field columns and removed roots and rhizomes for separate plant measurements. |
| E2 | https://lup.lub.lu.se/record/620277; Author abstract archived at Lund University. | supports | Microbial recovery of the applied tracer declined by about half during the four-week study. |
| E3 | https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2; Sampling and isotope analysis, pp. 172–173. Local file contains selected observations transcribed from the journal PDF. | supports | At separate harvests six plots per treatment provided bulk soil. The authors removed roots and rhizomes from mixed soil subsamples taken to 10 cm at the heath and 15 cm at the shrub site. |
| E4 | https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2; Results and Figure 4, pp. 175 and 178. Local file contains the curator's measurement transcription. | supports | Extractable microbial biomass contained about half as much of the applied nitrogen-15 on day 26 as on day 2. Each site showed a harvest effect (P &lt; 0.01). |
| E5 | https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2; Results and Figure 4, pp. 175 and 178. Field tracer forms. | supports | At the shrub site, microbial tracer recovery was lower for nitrate than for ammonium or glycine. The authors found no significant form effect at the heath. |
| E6 | https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2; Results, p. 174. Dissolved total nitrogen at both harvests. | supports | Dissolved total nitrogen held 0.08–0.24% of the added tracer at the heath and 0.30–0.46% at the shrub site (site P &lt; 0.001). |

## Limits And Additional Notes

- Each vegetation type was represented by one site, with site-specific sampling depths.
- Extractability could change with time. Cell turnover was not directly measured. Soil organic matter tracer recovery was calculated by subtraction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T005213Z-abisko-tundra-bulk-soil-nitrogen-tracers
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen tracer recovery in bulk soil at two Abisko tundra sites
started_at: '2026-12-17T00:51:18.165757Z'
finished_at: '2026-12-17T00:52:13.082380Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary journal PDF online and checked the sampling,
    tracer denominator, Figure 4, and the author's abstract in the Lund repository.
    The saved measurements identify their source pages.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Microbial recovery of applied nitrogen-15 in bulk soil fell by about half
  between days 2 and 26 at two tundra sites near Abisko. Tracer form affected microbial
  recovery at the shrub site. Dissolved recovery also differed between sites.
source:
  git_revision: 5e7080e54ba10d7d6511717c99f47004a3f4068d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
    sha256: 655526ebacaf599c250c0c8e18481a82c61e474ba50eb18d787f38202784df61
    role: target
  - path: reviews/structured/20261216T051118Z-brooks-range-tundra-bulk-soil/review.yaml
    sha256: a452daaa49f88876fa6eec4b165ae3bdd6ed35f6736e7e1e4077b5e86bc70c97
    role: context
targets:
- target_id: habitatmech:GOLD.660a97fe3c
  label: tundra bulk soil
  path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
scope:
  description: Root-sorted bulk soil from labeled plots at one heath and one shrub
    tundra site near Abisko, Sweden.
  selection: The authors used mixed soil subsamples from field columns and removed
    roots and rhizomes for separate plant measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.660a97fe3c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  locator: Native identity and source attestation
  summary: The authors used mixed soil subsamples from field columns and removed roots
    and rhizomes for separate plant measurements.
  snapshot_sha256: 655526ebacaf599c250c0c8e18481a82c61e474ba50eb18d787f38202784df61
  accessed_at: '2026-12-17T00:52:13.082380Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://lup.lub.lu.se/record/620277
  locator: Author abstract archived at Lund University.
  summary: Microbial recovery of the applied tracer declined by about half during
    the four-week study.
  snapshot_sha256: 230af002e18bd052df2ba29600a6896329699582acbdbd38e84e27bfec935f94
  accessed_at: '2026-12-17T00:52:13.082380Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2
  locator: Sampling and isotope analysis, pp. 172–173. Local file contains selected
    observations transcribed from the journal PDF.
  summary: At separate harvests six plots per treatment provided bulk soil. The authors
    removed roots and rhizomes from mixed soil subsamples taken to 10 cm at the heath
    and 15 cm at the shrub site.
  snapshot_sha256: 041f69b4353d5da2f0ce4fdaf9b18b1770c641c3a93a3098ad9e93038eca22c3
  accessed_at: '2026-12-17T00:52:13.082380Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2
  locator: Results and Figure 4, pp. 175 and 178. Local file contains the curator's
    measurement transcription.
  summary: Extractable microbial biomass contained about half as much of the applied
    nitrogen-15 on day 26 as on day 2. Each site showed a harvest effect (P < 0.01).
  snapshot_sha256: 041f69b4353d5da2f0ce4fdaf9b18b1770c641c3a93a3098ad9e93038eca22c3
  accessed_at: '2026-12-17T00:52:13.082380Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2
  locator: Results and Figure 4, pp. 175 and 178. Field tracer forms.
  summary: At the shrub site, microbial tracer recovery was lower for nitrate than
    for ammonium or glycine. The authors found no significant form effect at the heath.
  snapshot_sha256: 041f69b4353d5da2f0ce4fdaf9b18b1770c641c3a93a3098ad9e93038eca22c3
  accessed_at: '2026-12-17T00:52:13.082380Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1657/1523-0430(06-114)[SORENSEN]2.0.CO;2
  locator: Results, p. 174. Dissolved total nitrogen at both harvests.
  summary: Dissolved total nitrogen held 0.08–0.24% of the added tracer at the heath
    and 0.30–0.46% at the shrub site (site P < 0.001).
  snapshot_sha256: 041f69b4353d5da2f0ce4fdaf9b18b1770c641c3a93a3098ad9e93038eca22c3
  accessed_at: '2026-12-17T00:52:13.082380Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/abisko-tundra-bulk-soil-nitrogen-tracers/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/abisko-tundra-bulk-soil-nitrogen-tracers/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/abisko-tundra-bulk-soil-nitrogen-tracers/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of harvest time and tracer form on extractable microbial nitrogen
    tracer recovery
  outcome: supported
  summary: At separate harvests six plots per treatment provided bulk soil. The authors
    removed roots and rhizomes from mixed soil subsamples taken to 10 cm at the heath
    and 15 cm at the shrub site. Extractable microbial biomass contained about half
    as much of the applied nitrogen-15 on day 26 as on day 2. Each site showed a harvest
    effect (P < 0.01). At the shrub site, microbial tracer recovery was lower for
    nitrate than for ammonium or glycine. The authors found no significant form effect
    at the heath. Dissolved total nitrogen held 0.08–0.24% of the added tracer at
    the heath and 0.30–0.46% at the shrub site (site P < 0.001).
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: abisko-tundra-bulk-soil-nitrogen-tracers
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Extractable microbial tracer recovery fell between field harvests at both
    tundra sites
  description: At separate harvests six plots per treatment provided bulk soil. The
    authors removed roots and rhizomes from mixed soil subsamples taken to 10 cm at
    the heath and 15 cm at the shrub site. Extractable microbial biomass contained
    about half as much of the applied nitrogen-15 on day 26 as on day 2. Each site
    showed a harvest effect (P < 0.01). At the shrub site, microbial tracer recovery
    was lower for nitrate than for ammonium or glycine. The authors found no significant
    form effect at the heath. Dissolved total nitrogen held 0.08–0.24% of the added
    tracer at the heath and 0.30–0.46% at the shrub site (site P < 0.001).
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
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the effects of harvest time and tracer form and the observed site
    difference in dissolved tracer recovery.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify root sorting and separate field harvests.
  - Use applied tracer as the denominator.
  - Distinguish the extractable microbial and dissolved pools.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
limitations:
- Each vegetation type was represented by one site, with site-specific sampling depths.
- Extractability could change with time. Cell turnover was not directly measured.
  Soil organic matter tracer recovery was calculated by subtraction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T051118Z-brooks-range-tundra-bulk-soil
  relationship: The earlier Brooks Range study measured respiration after soil collection.
    Abisko adds nitrogen tracer measurements following an intervention in the field.
```
