# Forest-floor placement increases vertebrate scavenging of chicken carcasses at Aiken

- Review: 20261217T180357Z-aiken-forest-floor-avian-carcass-fate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T18:02:38.406787Z
- Finished UTC: 2026-12-17T18:03:57.826921Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Vertebrates scavenged a higher proportion of chicken carcasses on the forest floor than in tree nests. The camera-classified invertebrate share was lower on the ground. Across placements, vertebrates took longer to remove chicken than quail carcasses.

## Scope And Provenance

Whole chick carcasses placed on the forest floor or in tree nests at Aiken, South Carolina.

Selection: The exact GOLD path for bird remains has 60 frozen organism memberships. In the later workbook, 48 of the same accessions name a chicken carcass and one names carcasses from a chicken farm. Nine name carcass rinses, one identifies only diseased fowl and one accession is absent. The independent Aiken study followed whole chick carcasses.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07c6babcdb | data/habitats/host_associated/remains.yaml | generated | avian carcass |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.07c6babcdb | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.07c6babcdb | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.07c6babcdb | The native validation passed. |

## Scientific And Domain Assessments

### Forest-floor placement increases vertebrate scavenging of chicken carcasses at Aiken

evidence: supported. Targets: habitatmech:GOLD.07c6babcdb.

Across nine mixed pine and hardwood stands in South Carolina, Smith et al. followed 214 single-carcass field placements during two summers. They retained 213 trials after wind displaced one quail. These included 107 chicken carcasses. The field team compared 53 chicken carcasses placed on the forest floor beneath tree canopies with 54 placed in artificial tree nests. Sets of four trials covered each bird type and placement, beginning with a randomly selected combination. Camera records assigned vertebrate scavenging to 14 of 53 ground-placed chicken carcasses (26.4%) and five of 54 nest-placed chicken carcasses (9.3%). The percentages use all placements in each group. Three chicken carcasses on the ground had unknown fates. Investigators assigned 36 of 53 chicken carcasses on the ground and 49 of 54 in tree nests to invertebrate scavenging from time-lapse images. They scored disappearance from view or visible removal of edible tissue. The images did not quantify microbial decomposition. In a separate comparison across both placement heights, cameras recorded complete vertebrate removal in the subset of trials with a vertebrate take. Table 1 gives 19 chicken and 16 quail carcasses scavenged by vertebrates. Among vertebrate takes, mean time to complete removal was 44.0 ± 7.3 hours for chicken and 22.5 ± 4.5 hours for quail (SE). Species and body size varied together. These elapsed times apply only to the observed vertebrate takes.

## Findings

### F1: Forest-floor placement increases vertebrate scavenging of chicken carcasses at Aiken

minor / open / confirmed; issue key: aiken-forest-floor-avian-carcass-fate.

Across nine mixed pine and hardwood stands in South Carolina, Smith et al. followed 214 single-carcass field placements during two summers. They retained 213 trials after wind displaced one quail. These included 107 chicken carcasses. The field team compared 53 chicken carcasses placed on the forest floor beneath tree canopies with 54 placed in artificial tree nests. Sets of four trials covered each bird type and placement, beginning with a randomly selected combination. Camera records assigned vertebrate scavenging to 14 of 53 ground-placed chicken carcasses (26.4%) and five of 54 nest-placed chicken carcasses (9.3%). The percentages use all placements in each group. Three chicken carcasses on the ground had unknown fates. Investigators assigned 36 of 53 chicken carcasses on the ground and 49 of 54 in tree nests to invertebrate scavenging from time-lapse images. They scored disappearance from view or visible removal of edible tissue. The images did not quantify microbial decomposition. In a separate comparison across both placement heights, cameras recorded complete vertebrate removal in the subset of trials with a vertebrate take. Table 1 gives 19 chicken and 16 quail carcasses scavenged by vertebrates. Among vertebrate takes, mean time to complete removal was 44.0 ± 7.3 hours for chicken and 22.5 ± 4.5 hours for quail (SE). Species and body size varied together. These elapsed times apply only to the observed vertebrate takes.

## Recommended Actions And Acceptance Checks

### ACT1

Add the experimental location contrast for chicken carcass fate and the separate camera-recorded time to vertebrate removal across the two bird types.

- Verify the forest floor, artificial nest, trial, species and fate counts.
- Keep time to complete vertebrate removal distinct from time to visible disappearance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/remains.yaml; Native identity and source attestation | supports | The exact GOLD path for bird remains has 60 frozen organism memberships. In the later workbook, 48 of the same accessions name a chicken carcass and one names carcasses from a chicken farm. Nine name carcass rinses, one identifies only diseased fowl and one accession is absent. The independent Aiken study followed whole chick carcasses. |
| E2 | https://doi.org/10.1038/s41598-017-10046-1; Methods, nine stands and trial allocation; Results, retained carcasses | supports | Across nine mixed pine and hardwood stands in South Carolina, Smith et al. followed 214 single-carcass field placements during two summers. They retained 213 trials after wind displaced one quail. These included 107 chicken carcasses. |
| E3 | https://doi.org/10.1038/s41598-017-10046-1; Methods, randomized blocks and ground or artificial-nest placement; Table 1 | supports | The field team compared 53 chicken carcasses placed on the forest floor beneath tree canopies with 54 placed in artificial tree nests. Sets of four trials covered each bird type and placement, beginning with a randomly selected combination. |
| E4 | https://doi.org/10.1038/s41598-017-10046-1; Table 1, chicken ground and chicken tree, vertebrate and unknown fates | supports | Camera records assigned vertebrate scavenging to 14 of 53 ground-placed chicken carcasses (26.4%) and five of 54 nest-placed chicken carcasses (9.3%). The percentages use all placements in each group. Three chicken carcasses on the ground had unknown fates. |
| E5 | https://doi.org/10.1038/s41598-017-10046-1; Table 1, chicken ground and chicken tree, invertebrate fates; Camera Analysis | supports | Investigators assigned 36 of 53 chicken carcasses on the ground and 49 of 54 in tree nests to invertebrate scavenging from time-lapse images. They scored disappearance from view or visible removal of edible tissue. The images did not quantify microbial decomposition. |
| E6 | https://doi.org/10.1038/s41598-017-10046-1; Results, Table 1 species totals; Statistical Methods, vertebrate removal | supports | In a separate comparison across both placement heights, cameras recorded complete vertebrate removal in the subset of trials with a vertebrate take. Table 1 gives 19 chicken and 16 quail carcasses scavenged by vertebrates. |
| E7 | https://doi.org/10.1038/s41598-017-10046-1; Results, time to vertebrate removal and species model; Methods, carcass sizes | supports | Among vertebrate takes, mean time to complete removal was 44.0 ± 7.3 hours for chicken and 22.5 ± 4.5 hours for quail (SE). Species and body size varied together. These elapsed times apply only to the observed vertebrate takes. |

## Limits And Additional Notes

- One carcass was the unit of a placement trial. Trials shared nine forest stands and two summers. The field layout compared ground beneath tree canopies with artificial nests in the low canopy.
- Table 1 rows and Results give 213 retained carcasses, although the caption gives 210. Table 2 totals 36 scavenger takes, including 20 chicken takes. The carcass-fate analysis used Table 1 and the Results, which give 35 and 19, respectively.
- The time-lapse records did not partition consumption among invertebrates and microbes or quantify losses of mass or nutrients. The authors compared persistence using a separate analysis that censored vertebrate takes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T180357Z-aiken-forest-floor-avian-carcass-fate
kind: record
repository: CultureBotAI/HabitatMech
title: Forest-floor placement increases vertebrate scavenging of chicken carcasses
  at Aiken
started_at: '2026-12-17T18:02:38.406787Z'
finished_at: '2026-12-17T18:03:57.826921Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original endpoint table,
    forest placements, sampling units, timing analysis and the differing totals in
    Table 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Vertebrates scavenged a higher proportion of chicken carcasses on the forest
  floor than in tree nests. The camera-classified invertebrate share was lower on
  the ground. Across placements, vertebrates took longer to remove chicken than quail
  carcasses.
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
  - path: data/habitats/host_associated/remains.yaml
    sha256: 954ab2107a018ed8c3a8dd8e46353e8551d5e3b2e2767de8bd9c2a2c08343e11
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.07c6babcdb
  label: avian carcass
  path: data/habitats/host_associated/remains.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/remains.yaml
    role: Authoritative study graph
scope:
  description: Whole chick carcasses placed on the forest floor or in tree nests at
    Aiken, South Carolina.
  selection: The exact GOLD path for bird remains has 60 frozen organism memberships.
    In the later workbook, 48 of the same accessions name a chicken carcass and one
    names carcasses from a chicken farm. Nine name carcass rinses, one identifies
    only diseased fowl and one accession is absent. The independent Aiken study followed
    whole chick carcasses.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.07c6babcdb
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/remains.yaml
  locator: Native identity and source attestation
  summary: The exact GOLD path for bird remains has 60 frozen organism memberships.
    In the later workbook, 48 of the same accessions name a chicken carcass and one
    names carcasses from a chicken farm. Nine name carcass rinses, one identifies
    only diseased fowl and one accession is absent. The independent Aiken study followed
    whole chick carcasses.
  snapshot_sha256: 954ab2107a018ed8c3a8dd8e46353e8551d5e3b2e2767de8bd9c2a2c08343e11
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-10046-1
  locator: Methods, nine stands and trial allocation; Results, retained carcasses
  summary: Across nine mixed pine and hardwood stands in South Carolina, Smith et
    al. followed 214 single-carcass field placements during two summers. They retained
    213 trials after wind displaced one quail. These included 107 chicken carcasses.
  snapshot_sha256: b03611e147d026fd1ccc109813c140b593fe924861edeec06efc8cae5c32881c
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-10046-1
  locator: Methods, randomized blocks and ground or artificial-nest placement; Table
    1
  summary: The field team compared 53 chicken carcasses placed on the forest floor
    beneath tree canopies with 54 placed in artificial tree nests. Sets of four trials
    covered each bird type and placement, beginning with a randomly selected combination.
  snapshot_sha256: b03611e147d026fd1ccc109813c140b593fe924861edeec06efc8cae5c32881c
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-10046-1
  locator: Table 1, chicken ground and chicken tree, vertebrate and unknown fates
  summary: Camera records assigned vertebrate scavenging to 14 of 53 ground-placed
    chicken carcasses (26.4%) and five of 54 nest-placed chicken carcasses (9.3%).
    The percentages use all placements in each group. Three chicken carcasses on the
    ground had unknown fates.
  snapshot_sha256: b03611e147d026fd1ccc109813c140b593fe924861edeec06efc8cae5c32881c
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-10046-1
  locator: Table 1, chicken ground and chicken tree, invertebrate fates; Camera Analysis
  summary: Investigators assigned 36 of 53 chicken carcasses on the ground and 49
    of 54 in tree nests to invertebrate scavenging from time-lapse images. They scored
    disappearance from view or visible removal of edible tissue. The images did not
    quantify microbial decomposition.
  snapshot_sha256: b03611e147d026fd1ccc109813c140b593fe924861edeec06efc8cae5c32881c
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-10046-1
  locator: Results, Table 1 species totals; Statistical Methods, vertebrate removal
  summary: In a separate comparison across both placement heights, cameras recorded
    complete vertebrate removal in the subset of trials with a vertebrate take. Table
    1 gives 19 chicken and 16 quail carcasses scavenged by vertebrates.
  snapshot_sha256: b03611e147d026fd1ccc109813c140b593fe924861edeec06efc8cae5c32881c
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-017-10046-1
  locator: Results, time to vertebrate removal and species model; Methods, carcass
    sizes
  summary: Among vertebrate takes, mean time to complete removal was 44.0 ± 7.3 hours
    for chicken and 22.5 ± 4.5 hours for quail (SE). Species and body size varied
    together. These elapsed times apply only to the observed vertebrate takes.
  snapshot_sha256: b03611e147d026fd1ccc109813c140b593fe924861edeec06efc8cae5c32881c
  accessed_at: '2026-12-17T18:03:57.826921Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/remains.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07c6babcdb
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/aiken-forest-floor-avian-carcass-fate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07c6babcdb
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/aiken-forest-floor-avian-carcass-fate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/aiken-forest-floor-avian-carcass-fate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07c6babcdb
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Forest-floor placement increases vertebrate scavenging of chicken carcasses
    at Aiken
  outcome: supported
  summary: Across nine mixed pine and hardwood stands in South Carolina, Smith et
    al. followed 214 single-carcass field placements during two summers. They retained
    213 trials after wind displaced one quail. These included 107 chicken carcasses.
    The field team compared 53 chicken carcasses placed on the forest floor beneath
    tree canopies with 54 placed in artificial tree nests. Sets of four trials covered
    each bird type and placement, beginning with a randomly selected combination.
    Camera records assigned vertebrate scavenging to 14 of 53 ground-placed chicken
    carcasses (26.4%) and five of 54 nest-placed chicken carcasses (9.3%). The percentages
    use all placements in each group. Three chicken carcasses on the ground had unknown
    fates. Investigators assigned 36 of 53 chicken carcasses on the ground and 49
    of 54 in tree nests to invertebrate scavenging from time-lapse images. They scored
    disappearance from view or visible removal of edible tissue. The images did not
    quantify microbial decomposition. In a separate comparison across both placement
    heights, cameras recorded complete vertebrate removal in the subset of trials
    with a vertebrate take. Table 1 gives 19 chicken and 16 quail carcasses scavenged
    by vertebrates. Among vertebrate takes, mean time to complete removal was 44.0
    ± 7.3 hours for chicken and 22.5 ± 4.5 hours for quail (SE). Species and body
    size varied together. These elapsed times apply only to the observed vertebrate
    takes.
  target_ids:
  - habitatmech:GOLD.07c6babcdb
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
  issue_key: aiken-forest-floor-avian-carcass-fate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Forest-floor placement increases vertebrate scavenging of chicken carcasses
    at Aiken
  description: Across nine mixed pine and hardwood stands in South Carolina, Smith
    et al. followed 214 single-carcass field placements during two summers. They retained
    213 trials after wind displaced one quail. These included 107 chicken carcasses.
    The field team compared 53 chicken carcasses placed on the forest floor beneath
    tree canopies with 54 placed in artificial tree nests. Sets of four trials covered
    each bird type and placement, beginning with a randomly selected combination.
    Camera records assigned vertebrate scavenging to 14 of 53 ground-placed chicken
    carcasses (26.4%) and five of 54 nest-placed chicken carcasses (9.3%). The percentages
    use all placements in each group. Three chicken carcasses on the ground had unknown
    fates. Investigators assigned 36 of 53 chicken carcasses on the ground and 49
    of 54 in tree nests to invertebrate scavenging from time-lapse images. They scored
    disappearance from view or visible removal of edible tissue. The images did not
    quantify microbial decomposition. In a separate comparison across both placement
    heights, cameras recorded complete vertebrate removal in the subset of trials
    with a vertebrate take. Table 1 gives 19 chicken and 16 quail carcasses scavenged
    by vertebrates. Among vertebrate takes, mean time to complete removal was 44.0
    ± 7.3 hours for chicken and 22.5 ± 4.5 hours for quail (SE). Species and body
    size varied together. These elapsed times apply only to the observed vertebrate
    takes.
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
  - habitatmech:GOLD.07c6babcdb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/remains.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the experimental location contrast for chicken carcass fate and
    the separate camera-recorded time to vertebrate removal across the two bird types.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the forest floor, artificial nest, trial, species and fate counts.
  - Keep time to complete vertebrate removal distinct from time to visible disappearance.
  target_ids:
  - habitatmech:GOLD.07c6babcdb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/remains.yaml
    role: Authoritative study graph
limitations:
- One carcass was the unit of a placement trial. Trials shared nine forest stands
  and two summers. The field layout compared ground beneath tree canopies with artificial
  nests in the low canopy.
- Table 1 rows and Results give 213 retained carcasses, although the caption gives
  210. Table 2 totals 36 scavenger takes, including 20 chicken takes. The carcass-fate
  analysis used Table 1 and the Results, which give 35 and 19, respectively.
- The time-lapse records did not partition consumption among invertebrates and microbes
  or quantify losses of mass or nutrients. The authors compared persistence using
  a separate analysis that censored vertebrate takes.
related_reviews: []
```
