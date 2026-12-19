# Review isotope enrichment on Appalachian woodroach parabasalids

- Review: 20261219T061305Z-appalachian-rotting-wood-parabasalid-and-associated-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T06:11:53.154700Z
- Finished UTC: 2026-12-19T06:13:05.694469Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bacteria on four Barbulanympha surfaces incorporated nitrogen derived from labeled gas. On both protists with an accessible interior, the attached bacteria were more enriched than the adjacent cytoplasm.

## Scope And Provenance

Microscopy and nitrogen isotope enrichment on identified parabasalid surfaces in the hindgut of a wood-feeding cockroach.

Selection: The GOLD path identifies a parabasalid as the microbial host. Node 7279 has zero frozen organism, study and BioSample assertions. The later archive has no directly classified BioSample or organism at this four-level path. The separately archived narrower Anaerobic path has a study and BioSample. Tai et al. independently identify bacteria attached to Barbulanympha cells from the hindgut of a wood-feeding cockroach. The protist surface is the material under review.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2173317f9c | data/habitats/host_associated/parabasalids.yaml | generated | parabasalid-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2173317f9c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2173317f9c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2173317f9c | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen-15 enrichment on parabasalids from Virginia wood-feeding cockroaches

evidence: supported. Targets: habitatmech:GOLD.2173317f9c.

Figure 6B–D and Results. For the two Barbulanympha with accessible interiors, the surface bacteria and host cytoplasm averaged 2.46 versus 1.47 and 1.73 versus 1.15 atom percent excess nitrogen-15. Each within-protist t test gave P &lt; 0.001. The intact interiors of the other two cells were inaccessible. Enrichment can arise from fixation or access to recently fixed nitrogen. These measurements do not resolve the rate or direction of transfer between partners.

## Findings

### F1: The parabasalid host environment lacks evidence for measured nitrogen incorporation on the protist surface

minor / open / confirmed; issue key: appalachian-rotting-wood-parabasalid-and-associated-nitrogen.

Bacteria on four Barbulanympha surfaces incorporated nitrogen derived from labeled gas. On both protists with an accessible interior, the attached bacteria were more enriched than the adjacent cytoplasm.

## Recommended Actions And Acceptance Checks

### ACT1

Add the spatially resolved isotope observations on four identified parabasalid hosts from the pooled Virginia woodroach sample.

- Keep the independently collected material separate from GOLD specimen assertions and the deadwood field context.
- Read back the four ectosymbiont means and the two paired cytoplasm values.
- Retain the nested cell counts, pooled source and limits on nitrogen-transfer inference.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.2173317f9c; Host-associated &gt; Protists &gt; Excavata &gt; Parabasalids (node 7279) | supports | The GOLD path identifies a parabasalid as the microbial host. Node 7279 has zero frozen organism, study and BioSample assertions. The later archive has no directly classified BioSample or organism at this four-level path. The separately archived narrower Anaerobic path has a study and BioSample. Tai et al. independently identify bacteria attached to Barbulanympha cells from the hindgut of a wood-feeding cockroach. The protist surface is the material under review. |
| E2 | DOI:10.1038/s41598-020-79030-6; Li et al., Methods, insect collection | supports | Li and colleagues collected Cryptocercus punctulatus from rotting logs at Mountain Lake Biological Station, Virginia. This independently supports the deadwood association at the same field station as Tai et al.; the collections are distinct. |
| E3 | DOI:10.1128/AEM.00611-16; Study material and Fig. 6A–C | supports | Methods, p. 4683 and Fig. 6A–C, p. 4691. The wood-feeding cockroach Cryptocercus punctulatus was collected at Mountain Lake Biological Station in Giles County, Virginia. The isotope series used April 2011 nymphs. Microscopy distinguished bacteria attached to the parabasalid Barbulanympha from its own exposed cytoplasm. The electron micrograph and isotope map show the same region of one protist. |
| E4 | DOI:10.1128/AEM.00611-16; Fig. 6D, counts and four surface means in Results | supports | Methods and Fig. 6D with the stable-isotope Results. Three nymphs received a two-week nitrogen-15 gas exposure. Their hindgut contents formed one pool. Mean excess nitrogen-15 on four protist surfaces was 2.46, 1.73, 4.26 and 4.68 atom percent, respectively. The figure counts 76, 34, 26 and 53 attached bacteria on those surfaces and shows the means with standard errors. These cells are nested within four protists from the one pool. |
| E5 | DOI:10.1128/AEM.00611-16; Fig. 6B–D and two pairwise tests | supports | Figure 6B–D and Results. For the two Barbulanympha with accessible interiors, the surface bacteria and host cytoplasm averaged 2.46 versus 1.47 and 1.73 versus 1.15 atom percent excess nitrogen-15. Each within-protist t test gave P &lt; 0.001. The intact interiors of the other two cells were inaccessible. Enrichment can arise from fixation or access to recently fixed nitrogen. These measurements do not resolve the rate or direction of transfer between partners. |
| E6 | DOI:10.1128/AEM.00611-16; Fig. 6D and Results on other hindgut microbes | supports | Figure 6D and Results. Of 302 free bacterial cells in the pooled hindgut comparison, 33 showed significant nitrogen-15 enrichment and seven of those reached the range of the attached bacteria. Six of eight other protist cells showed no significant enrichment over natural abundance. A cell was classed as enriched when its isotope ratio exceeded background by more than three standard errors. The comparisons describe cells from one pooled sample. |

## Limits And Additional Notes

- Three field-collected insect nymphs contributed one pool. Individual insect responses cannot be recovered.
- The within-protist comparisons concern two exposed interiors and attached bacterial cells nested within those two hosts.
- The stable isotope data measure enrichment. They do not identify the organism fixing the nitrogen or a direction or rate of nutrient transfer.
- The same-station field account of cockroaches in rotting logs concerns an independent collection. Wood decomposition and bulk soil were not measured in the isotope experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T061305Z-appalachian-rotting-wood-parabasalid-and-associated-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Review isotope enrichment on Appalachian woodroach parabasalids
started_at: '2026-12-19T06:11:53.154700Z'
finished_at: '2026-12-19T06:13:05.694469Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the four-level host path, the separate child path, same-station
    deadwood observations, registered article identifiers, isotope means and cell
    counts against the original article and figure.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bacteria on four Barbulanympha surfaces incorporated nitrogen derived from
  labeled gas. On both protists with an accessible interior, the attached bacteria
  were more enriched than the adjacent cytoplasm.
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
  - path: data/habitats/host_associated/parabasalids.yaml
    sha256: f82f27f811be5770046545cbe35d913271d8cf306a4a7488017dcb539b9db6f4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: reviews/structured/20261015T041829Z-anaerobic-record/review.yaml
    sha256: bb8a3c12dc9c4a2930f84aa3d912826b895743c1681835782f0e7882d34fcb94
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.2173317f9c
  label: parabasalid-associated environment
  path: data/habitats/host_associated/parabasalids.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/parabasalids.yaml
    role: Authoritative study graph
scope:
  description: Microscopy and nitrogen isotope enrichment on identified parabasalid
    surfaces in the hindgut of a wood-feeding cockroach.
  selection: The GOLD path identifies a parabasalid as the microbial host. Node 7279
    has zero frozen organism, study and BioSample assertions. The later archive has
    no directly classified BioSample or organism at this four-level path. The separately
    archived narrower Anaerobic path has a study and BioSample. Tai et al. independently
    identify bacteria attached to Barbulanympha cells from the hindgut of a wood-feeding
    cockroach. The protist surface is the material under review.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2173317f9c
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.2173317f9c
  locator: Host-associated > Protists > Excavata > Parabasalids (node 7279)
  summary: The GOLD path identifies a parabasalid as the microbial host. Node 7279
    has zero frozen organism, study and BioSample assertions. The later archive has
    no directly classified BioSample or organism at this four-level path. The separately
    archived narrower Anaerobic path has a study and BioSample. Tai et al. independently
    identify bacteria attached to Barbulanympha cells from the hindgut of a wood-feeding
    cockroach. The protist surface is the material under review.
  snapshot_sha256: f82f27f811be5770046545cbe35d913271d8cf306a4a7488017dcb539b9db6f4
  accessed_at: '2026-12-19T06:13:05.694469Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/s41598-020-79030-6
  locator: Li et al., Methods, insect collection
  summary: Li and colleagues collected Cryptocercus punctulatus from rotting logs
    at Mountain Lake Biological Station, Virginia. This independently supports the
    deadwood association at the same field station as Tai et al.; the collections
    are distinct.
  snapshot_sha256: 051ffbb34fd2c4e7e0fb392ce3dc7e5296bcb609f2e0ca46e0f5e0bdce66ed1d
  accessed_at: '2026-12-19T06:13:05.694469Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1128/AEM.00611-16
  locator: Study material and Fig. 6A–C
  summary: Methods, p. 4683 and Fig. 6A–C, p. 4691. The wood-feeding cockroach Cryptocercus
    punctulatus was collected at Mountain Lake Biological Station in Giles County,
    Virginia. The isotope series used April 2011 nymphs. Microscopy distinguished
    bacteria attached to the parabasalid Barbulanympha from its own exposed cytoplasm.
    The electron micrograph and isotope map show the same region of one protist.
  snapshot_sha256: ccc54c2d1325dc20feeeb19d95d29ac4c1e6285f130e26d790d7cbceafe54c2f
  accessed_at: '2026-12-19T06:13:05.694469Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1128/AEM.00611-16
  locator: Fig. 6D, counts and four surface means in Results
  summary: Methods and Fig. 6D with the stable-isotope Results. Three nymphs received
    a two-week nitrogen-15 gas exposure. Their hindgut contents formed one pool. Mean
    excess nitrogen-15 on four protist surfaces was 2.46, 1.73, 4.26 and 4.68 atom
    percent, respectively. The figure counts 76, 34, 26 and 53 attached bacteria on
    those surfaces and shows the means with standard errors. These cells are nested
    within four protists from the one pool.
  snapshot_sha256: a3c5bf01bc01db74f7bb8f7ddaef56001d9535c3985462c46c9ff38ef03c47be
  accessed_at: '2026-12-19T06:13:05.694469Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1128/AEM.00611-16
  locator: Fig. 6B–D and two pairwise tests
  summary: Figure 6B–D and Results. For the two Barbulanympha with accessible interiors,
    the surface bacteria and host cytoplasm averaged 2.46 versus 1.47 and 1.73 versus
    1.15 atom percent excess nitrogen-15. Each within-protist t test gave P < 0.001.
    The intact interiors of the other two cells were inaccessible. Enrichment can
    arise from fixation or access to recently fixed nitrogen. These measurements do
    not resolve the rate or direction of transfer between partners.
  snapshot_sha256: ccc54c2d1325dc20feeeb19d95d29ac4c1e6285f130e26d790d7cbceafe54c2f
  accessed_at: '2026-12-19T06:13:05.694469Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1128/AEM.00611-16
  locator: Fig. 6D and Results on other hindgut microbes
  summary: Figure 6D and Results. Of 302 free bacterial cells in the pooled hindgut
    comparison, 33 showed significant nitrogen-15 enrichment and seven of those reached
    the range of the attached bacteria. Six of eight other protist cells showed no
    significant enrichment over natural abundance. A cell was classed as enriched
    when its isotope ratio exceeded background by more than three standard errors.
    The comparisons describe cells from one pooled sample.
  snapshot_sha256: ccc54c2d1325dc20feeeb19d95d29ac4c1e6285f130e26d790d7cbceafe54c2f
  accessed_at: '2026-12-19T06:13:05.694469Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/parabasalids.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2173317f9c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/appalachian-rotting-wood-parabasalid-and-associated-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2173317f9c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/appalachian-rotting-wood-parabasalid-and-associated-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/appalachian-rotting-wood-parabasalid-and-associated-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2173317f9c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen-15 enrichment on parabasalids from Virginia wood-feeding cockroaches
  outcome: supported
  summary: Figure 6B–D and Results. For the two Barbulanympha with accessible interiors,
    the surface bacteria and host cytoplasm averaged 2.46 versus 1.47 and 1.73 versus
    1.15 atom percent excess nitrogen-15. Each within-protist t test gave P < 0.001.
    The intact interiors of the other two cells were inaccessible. Enrichment can
    arise from fixation or access to recently fixed nitrogen. These measurements do
    not resolve the rate or direction of transfer between partners.
  target_ids:
  - habitatmech:GOLD.2173317f9c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: appalachian-rotting-wood-parabasalid-and-associated-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The parabasalid host environment lacks evidence for measured nitrogen incorporation
    on the protist surface
  description: Bacteria on four Barbulanympha surfaces incorporated nitrogen derived
    from labeled gas. On both protists with an accessible interior, the attached bacteria
    were more enriched than the adjacent cytoplasm.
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
  - habitatmech:GOLD.2173317f9c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/parabasalids.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the spatially resolved isotope observations on four identified
    parabasalid hosts from the pooled Virginia woodroach sample.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the independently collected material separate from GOLD specimen assertions
    and the deadwood field context.
  - Read back the four ectosymbiont means and the two paired cytoplasm values.
  - Retain the nested cell counts, pooled source and limits on nitrogen-transfer inference.
  target_ids:
  - habitatmech:GOLD.2173317f9c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/parabasalids.yaml
    role: Authoritative study graph
limitations:
- Three field-collected insect nymphs contributed one pool. Individual insect responses
  cannot be recovered.
- The within-protist comparisons concern two exposed interiors and attached bacterial
  cells nested within those two hosts.
- The stable isotope data measure enrichment. They do not identify the organism fixing
  the nitrogen or a direction or rate of nutrient transfer.
- The same-station field account of cockroaches in rotting logs concerns an independent
  collection. Wood decomposition and bulk soil were not measured in the isotope experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261015T041829Z-anaerobic-record
  relationship: The previous review records the separate atmospheric quality child
    and its archive counts.
```
