# Primary microsite evidence for soil pores, particulate organic matter and local moisture

- Review: 20261216T054310Z-kellogg-soil-pore-microsites
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:41:22.532271Z
- Finished UTC: 2026-12-16T05:43:10.161662Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thirty intact, dry-sieved 4–6.3 mm aggregates came from 0–15 cm Kalamazoo loam at the Kellogg Biological Station, ten per management. The repeated tomographic scans bracketed 120 days of laboratory incubation. The original authors distinguished fragments with a resolved pore path to the atmosphere from fragments without one. Kellogg agricultural Ap soil collected at 0–15 cm was sieved and repacked around an air-dried corn or soybean leaf disc. Figure 1 gives triplicate means and standard errors after four hours. At the same 30% water-filled pore space the corn means were about 190 and 90 g water per 100 g dry leaf in large- and small-pore treatments. Soil water was set to 15 g per 100 g dry soil in both.

## Scope And Provenance

Assess the eight existing synthesis relationships and add primary evidence only to supported endpoints.

Selection: The soil record has independent ENVIRONMENTS_TABLE, GOLD, MADIN and PREGO attestations. The samples are named Kellogg Biological Station surface soils. The primary papers do not document an accession match to any of the archived records.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c2bbd2b947fe9689eaca5f0d3c34571b9953c70a.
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

### Spatially resolved measurements in actual soil aggregates and repacked agricultural soil

evidence: supported. Targets: ENVO:00001998.

Figure 3 measures the change in particulate voxels as a percentage of total aggregate volume. Its tests compare each mean loss with zero. The 5–15% figure in the Discussion uses the initial volume of the connected particulate material as its denominator. The paper neither manipulated pore connectivity nor directly measured microbial access to an individual fragment, mineral sorption or the carbon fate of any particular voxel. The local moisture result compares dry-mass-normalized water contents in two materials. It differs from volume-based water-filled pore space. No bacterial dispersal, enzyme-specific carbon flux or universal moisture ratio follows from the selected measurements.

## Findings

### F1: The soil pore synthesis lacks spatial observations from primary studies of soil

minor / open / confirmed; issue key: kellogg-soil-pore-microsites.

The December six-evidence and earlier applied reviews checked review-level source qualifications, conditionality and direction. The existing separate Tecon experiment uses model porous surfaces. The Harvard Forest warming study and soil-derived isolate graph address other questions. All eight synthesis edges retain their existing review evidence, and the three neighboring graphs retain their original contents.

## Recommended Actions And Acceptance Checks

### ACT1

Add five primary evidence items about pores, particulate organic matter and local water content to the existing soil pore and organic matter graph.

- Check the pore-size resolution, individual aggregate and whole-sample outcomes, particle-loss denominators and uncertainty in carbon fate.
- Check the tissue and soil dry-mass moisture denominators and four-hour microcosm comparison. Preserve the eight existing review items, all original graph and edge identifiers, three other graphs and prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/soil.yaml; First of four native soil graphs; eight directed relationships | supports | The December six-evidence and earlier applied reviews checked review-level source qualifications, conditionality and direction. The existing separate Tecon experiment uses model porous surfaces. The Harvard Forest warming study and soil-derived isolate graph address other questions. All eight synthesis edges retain their existing review evidence, and the three neighboring graphs retain their original contents. |
| E2 | reviews/structured/20261215T110601Z-soil-synthesis-six-evidence-proposal/review.yaml; Review F1 on qualifications for six synthesis evidence items | supports | The December six-evidence and earlier applied reviews checked review-level source qualifications, conditionality and direction. The existing separate Tecon experiment uses model porous surfaces. The Harvard Forest warming study and soil-derived isolate graph address other questions. All eight synthesis edges retain their existing review evidence, and the three neighboring graphs retain their original contents. |
| E3 | DOI:10.1038/srep16261; Methods, Figures 1 and 3, Table 1 and Discussion | supports | Thirty intact, dry-sieved 4–6.3 mm aggregates came from 0–15 cm Kalamazoo loam at the Kellogg Biological Station, ten per management. The repeated tomographic scans bracketed 120 days of laboratory incubation. The original authors distinguished fragments with a resolved pore path to the atmosphere from fragments without one. Figure 3 measures the change in particulate voxels as a percentage of total aggregate volume. Its tests compare each mean loss with zero. The 5–15% figure in the Discussion uses the initial volume of the connected particulate material as its denominator. The paper neither manipulated pore connectivity nor directly measured microbial access to an individual fragment, mineral sorption or the carbon fate of any particular voxel. |
| E4 | DOI:10.1038/ngeo2963; Figure 1, Methods on leaf-disc water, and Supplementary Table 1 | supports | Kellogg agricultural Ap soil collected at 0–15 cm was sieved and repacked around an air-dried corn or soybean leaf disc. Figure 1 gives triplicate means and standard errors after four hours. At the same 30% water-filled pore space the corn means were about 190 and 90 g water per 100 g dry leaf in large- and small-pore treatments. Soil water was set to 15 g per 100 g dry soil in both. The local moisture result compares dry-mass-normalized water contents in two materials. It differs from volume-based water-filled pore space. No bacterial dispersal, enzyme-specific carbon flux or universal moisture ratio follows from the selected measurements. |

## Limits And Additional Notes

- Figure 3 measures the change in particulate voxels as a percentage of total aggregate volume. Its tests compare each mean loss with zero. The 5–15% figure in the Discussion uses the initial volume of the connected particulate material as its denominator. The paper neither manipulated pore connectivity nor directly measured microbial access to an individual fragment, mineral sorption or the carbon fate of any particular voxel.
- The local moisture result compares dry-mass-normalized water contents in two materials. It differs from volume-based water-filled pore space. No bacterial dispersal, enzyme-specific carbon flux or universal moisture ratio follows from the selected measurements.
- The selected measurements supply no direct test of cell dispersal, enzyme activity or mineral sorption.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T054310Z-kellogg-soil-pore-microsites
kind: record
repository: CultureBotAI/HabitatMech
title: Primary microsite evidence for soil pores, particulate organic matter and local
  moisture
started_at: '2026-12-16T05:41:22.532271Z'
finished_at: '2026-12-16T05:43:10.161662Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the two original papers, their figures,
    methods and the existing native review. Two independent readers checked the respective
    sample designs, measurements, denominators and limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Thirty intact, dry-sieved 4–6.3 mm aggregates came from 0–15 cm Kalamazoo
  loam at the Kellogg Biological Station, ten per management. The repeated tomographic
  scans bracketed 120 days of laboratory incubation. The original authors distinguished
  fragments with a resolved pore path to the atmosphere from fragments without one.
  Kellogg agricultural Ap soil collected at 0–15 cm was sieved and repacked around
  an air-dried corn or soybean leaf disc. Figure 1 gives triplicate means and standard
  errors after four hours. At the same 30% water-filled pore space the corn means
  were about 190 and 90 g water per 100 g dry leaf in large- and small-pore treatments.
  Soil water was set to 15 g per 100 g dry soil in both.
source:
  git_revision: c2bbd2b947fe9689eaca5f0d3c34571b9953c70a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: d66bbc02a62732d4a7f5cda476db8f49bcc1c0dc6615c81b24217888f54f5d23
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261215T110601Z-soil-synthesis-six-evidence-proposal/review.yaml
    sha256: 22ef9fc60d8056e98d8171dbb9728ecd306528d4a51d1f54a51753dd7ac4b7c8
    role: context
  - path: reviews/structured/20261216T014637Z-harvard-forest-soil-warming/review.yaml
    sha256: 49ab7a90552aa63e03c194b2b6dc8543901983c47e7780ca63322f1c99425c93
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
  description: Assess the eight existing synthesis relationships and add primary evidence
    only to supported endpoints.
  selection: The soil record has independent ENVIRONMENTS_TABLE, GOLD, MADIN and PREGO
    attestations. The samples are named Kellogg Biological Station surface soils.
    The primary papers do not document an accession match to any of the archived records.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/soil.yaml
  locator: First of four native soil graphs; eight directed relationships
  summary: The December six-evidence and earlier applied reviews checked review-level
    source qualifications, conditionality and direction. The existing separate Tecon
    experiment uses model porous surfaces. The Harvard Forest warming study and soil-derived
    isolate graph address other questions. All eight synthesis edges retain their
    existing review evidence, and the three neighboring graphs retain their original
    contents.
  snapshot_sha256: 99479ec2dcc2f1c3b579f72f8c04b729ba85fd0313c0c11df44703b0d80e664b
  accessed_at: '2026-12-16T05:43:10.161662Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T110601Z-soil-synthesis-six-evidence-proposal/review.yaml
  locator: Review F1 on qualifications for six synthesis evidence items
  summary: The December six-evidence and earlier applied reviews checked review-level
    source qualifications, conditionality and direction. The existing separate Tecon
    experiment uses model porous surfaces. The Harvard Forest warming study and soil-derived
    isolate graph address other questions. All eight synthesis edges retain their
    existing review evidence, and the three neighboring graphs retain their original
    contents.
  snapshot_sha256: 22ef9fc60d8056e98d8171dbb9728ecd306528d4a51d1f54a51753dd7ac4b7c8
  accessed_at: '2026-12-16T05:43:10.161662Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1038/srep16261
  locator: Methods, Figures 1 and 3, Table 1 and Discussion
  summary: Thirty intact, dry-sieved 4–6.3 mm aggregates came from 0–15 cm Kalamazoo
    loam at the Kellogg Biological Station, ten per management. The repeated tomographic
    scans bracketed 120 days of laboratory incubation. The original authors distinguished
    fragments with a resolved pore path to the atmosphere from fragments without one.
    Figure 3 measures the change in particulate voxels as a percentage of total aggregate
    volume. Its tests compare each mean loss with zero. The 5–15% figure in the Discussion
    uses the initial volume of the connected particulate material as its denominator.
    The paper neither manipulated pore connectivity nor directly measured microbial
    access to an individual fragment, mineral sorption or the carbon fate of any particular
    voxel.
  snapshot_sha256: d78c3cd234e2f2a7d38841042676b4eeb158b1cce196dd6a1d09740a89afe672
  accessed_at: '2026-12-16T05:43:10.161662Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1038/ngeo2963
  locator: Figure 1, Methods on leaf-disc water, and Supplementary Table 1
  summary: Kellogg agricultural Ap soil collected at 0–15 cm was sieved and repacked
    around an air-dried corn or soybean leaf disc. Figure 1 gives triplicate means
    and standard errors after four hours. At the same 30% water-filled pore space
    the corn means were about 190 and 90 g water per 100 g dry leaf in large- and
    small-pore treatments. Soil water was set to 15 g per 100 g dry soil in both.
    The local moisture result compares dry-mass-normalized water contents in two materials.
    It differs from volume-based water-filled pore space. No bacterial dispersal,
    enzyme-specific carbon flux or universal moisture ratio follows from the selected
    measurements.
  snapshot_sha256: fb9946aca14fa0632b9d75a0f36b9c8b328a9892b65aecb86d41577ffe438a7d
  accessed_at: '2026-12-16T05:43:10.161662Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kellogg-soil-pore-microsites/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kellogg-soil-pore-microsites/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/kellogg-soil-pore-microsites/projected.tsv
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
  topic: Spatially resolved measurements in actual soil aggregates and repacked agricultural
    soil
  outcome: supported
  summary: Figure 3 measures the change in particulate voxels as a percentage of total
    aggregate volume. Its tests compare each mean loss with zero. The 5–15% figure
    in the Discussion uses the initial volume of the connected particulate material
    as its denominator. The paper neither manipulated pore connectivity nor directly
    measured microbial access to an individual fragment, mineral sorption or the carbon
    fate of any particular voxel. The local moisture result compares dry-mass-normalized
    water contents in two materials. It differs from volume-based water-filled pore
    space. No bacterial dispersal, enzyme-specific carbon flux or universal moisture
    ratio follows from the selected measurements.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kellogg-soil-pore-microsites
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The soil pore synthesis lacks spatial observations from primary studies of
    soil
  description: The December six-evidence and earlier applied reviews checked review-level
    source qualifications, conditionality and direction. The existing separate Tecon
    experiment uses model porous surfaces. The Harvard Forest warming study and soil-derived
    isolate graph address other questions. All eight synthesis edges retain their
    existing review evidence, and the three neighboring graphs retain their original
    contents.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add five primary evidence items about pores, particulate organic matter
    and local water content to the existing soil pore and organic matter graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the pore-size resolution, individual aggregate and whole-sample outcomes,
    particle-loss denominators and uncertainty in carbon fate.
  - Check the tissue and soil dry-mass moisture denominators and four-hour microcosm
    comparison. Preserve the eight existing review items, all original graph and edge
    identifiers, three other graphs and prior history.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- Figure 3 measures the change in particulate voxels as a percentage of total aggregate
  volume. Its tests compare each mean loss with zero. The 5–15% figure in the Discussion
  uses the initial volume of the connected particulate material as its denominator.
  The paper neither manipulated pore connectivity nor directly measured microbial
  access to an individual fragment, mineral sorption or the carbon fate of any particular
  voxel.
- The local moisture result compares dry-mass-normalized water contents in two materials.
  It differs from volume-based water-filled pore space. No bacterial dispersal, enzyme-specific
  carbon flux or universal moisture ratio follows from the selected measurements.
- The selected measurements supply no direct test of cell dispersal, enzyme activity
  or mineral sorption.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T110601Z-soil-synthesis-six-evidence-proposal
  relationship: Qualified the existing synthesis references. The present review adds
    directly measured primary comparisons.
```
