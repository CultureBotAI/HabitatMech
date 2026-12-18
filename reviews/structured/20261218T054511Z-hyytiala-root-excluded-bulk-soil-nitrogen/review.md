# Review the Hyytiälä time course on the broad bulk-soil record

- Review: 20261218T054511Z-hyytiala-root-excluded-bulk-soil-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:39:23.591029Z
- Finished UTC: 2026-12-18T05:45:11.073607Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The existing third-harvest relationship gives the treatment direction. The source workbook provides individual observations and reveals a discrepancy with the figure’s replicate count.

## Scope And Provenance

Check measured total soil nitrogen loss from both root-excluding meshes at the three September harvests.

Selection: The already represented Hyytiälä field study is a single boreal example for the broader bulk-soil class. At Hyytiälä, investigators placed bags of prepared organic-horizon soil at one Scots pine site in May 2013 and harvested them in September 2013, 2014 and 2015. Both selected meshes excluded roots. The treatment contrast combines mesh size and access by fungal hyphae.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 66303d1b9161d83d38e9639eb6ce4d02cb83d287.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005802 | The native validation passed. |
| overlay | passed | True | ENVO:00005802 | The native validation passed. |
| strict | passed | True | ENVO:00005802 | The native validation passed. |

## Scientific And Domain Assessments

### Annual nitrogen loss as a percentage of initial bag nitrogen

graph: concern. Targets: ENVO:00005802.

In the published Source Data workbook, Fig 2 worksheet, soil nitrogen lost as a percentage of initial bag N averaged 6.74/7.55% in September 2013, 12.53/13.29% in 2014 and 14.47/16.78% in 2015, in 1/50 µm mesh order. Each mean uses the 23 numerical entries in its mesh-by-year column. The corresponding SEMs from those entries are 0.63/0.60, 0.91/0.59 and 1.02/0.88 percentage points. Figure 2b reports 24 replicates and plots slightly different means. Its within-year Tukey letters coincide at the first two harvests and differ at the third (P &lt; 0.05), about 28 months after deployment. The final difference in the archived means is 2.32 percentage points. Figure 2a shows overlapping letters for organic-matter mass loss in these two meshes at the final harvest. The experiment leaves the route of nitrogen loss unresolved.

## Findings

### F1: The source archive supplies measured differences and a sample-count discrepancy

minor / open / confirmed; issue key: hyytiala-root-excluded-bulk-soil-nitrogen.

In the published Source Data workbook, Fig 2 worksheet, soil nitrogen lost as a percentage of initial bag N averaged 6.74/7.55% in September 2013, 12.53/13.29% in 2014 and 14.47/16.78% in 2015, in 1/50 µm mesh order. Each mean uses the 23 numerical entries in its mesh-by-year column. The corresponding SEMs from those entries are 0.63/0.60, 0.91/0.59 and 1.02/0.88 percentage points. Figure 2b reports 24 replicates and plots slightly different means. Its within-year Tukey letters coincide at the first two harvests and differ at the third (P &lt; 0.05), about 28 months after deployment. The final difference in the archived means is 2.32 percentage points. Figure 2a shows overlapping letters for organic-matter mass loss in these two meshes at the final harvest. The experiment leaves the route of nitrogen loss unresolved.

## Recommended Actions And Acceptance Checks

### ACT1

Record the three numerical contrasts and distinguish the archive count from the count printed in Figure 2.

- Independently reproduce each mean and SEM from both original workbook columns across three harvests.
- Keep the figure’s within-year tests and caption count distinct from the archive observations.
- Preserve the organic-matter comparison, treatment limits and the other two studies on this owner.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1038/s41467-019-11993-1; Adamczyk et al. (2019), Experimental design and Reporting Summary | supports | The already represented Hyytiälä field study is a single boreal example for the broader bulk-soil class. At Hyytiälä, investigators placed bags of prepared organic-horizon soil at one Scots pine site in May 2013 and harvested them in September 2013, 2014 and 2015. Both selected meshes excluded roots. The treatment contrast combines mesh size and access by fungal hyphae. |
| E2 | https://doi.org/10.1038/s41467-019-11993-1; Original Fig. 2a/b, axis definitions, letters and caption for the three field harvests | supports | Figure 2b labels 1/50 µm meshes b/b in 2013 and 2014 and b/a in 2015. Lowercase letters identify within-year Tukey comparisons at P &lt; 0.05. The caption reports 24 replicates and SEM. Figure 2a assigns the two meshes an overlapping letter at the third harvest for organic-matter mass loss. |
| E3 | https://doi.org/10.1038/s41467-019-11993-1; Source Data, Fig 2 worksheet, H6:I28, H32:I54 and H58:I80 | supports | In the published Source Data workbook, Fig 2 worksheet, soil nitrogen lost as a percentage of initial bag N averaged 6.74/7.55% in September 2013, 12.53/13.29% in 2014 and 14.47/16.78% in 2015, in 1/50 µm mesh order. Each mean uses the 23 numerical entries in its mesh-by-year column. The corresponding SEMs from those entries are 0.63/0.60, 0.91/0.59 and 1.02/0.88 percentage points. Figure 2b reports 24 replicates and plots slightly different means. Its within-year Tukey letters coincide at the first two harvests and differ at the third (P &lt; 0.05), about 28 months after deployment. The final difference in the archived means is 2.32 percentage points. Figure 2a shows overlapping letters for organic-matter mass loss in these two meshes at the final harvest. The experiment leaves the route of nitrogen loss unresolved. |

## Limits And Additional Notes

- One boreal forest site supplied the soil and all bag deployments. The archive contains 23 unlabelled numerical measurements in every mesh-by-year group and the paper reports 24 replicates. No individual bag identifier resolves the difference.
- The workbook lists losses as percentages of initial bag nitrogen. Its values do not give the mass of N in each bag or the route by which N left it.
- The 50 and 1 µm treatments both excluded roots. Mesh size and access for hyphae varied together.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T054511Z-hyytiala-root-excluded-bulk-soil-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Hyytiälä time course on the broad bulk-soil record
started_at: '2026-12-18T05:39:23.591029Z'
finished_at: '2026-12-18T05:45:11.073607Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original figure, temporal contrast and
    caption. Workbook reduction used both spreadsheet values and underlying XML cells.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The existing third-harvest relationship gives the treatment direction. The
  source workbook provides individual observations and reveals a discrepancy with
  the figure’s replicate count.
source:
  git_revision: 66303d1b9161d83d38e9639eb6ce4d02cb83d287
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil.yaml
    sha256: b0d1826d2c0748b2f06460d307b416721e8a3f684d03864d1869ec703b687697
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: e40767a2d8f66352d3ecf4dccdf089c02bd957b30f763037cef413b9184539d5
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261217T165627Z-sourhope-bare-bulk-soil-carbon-turnover/review.yaml
    sha256: 36fb41ce1ba7375602c277165a16146c8c5cac3063b21977f4199d27a500d65a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005802
  label: bulk soil
  path: data/habitats/terrestrial/bulk_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
scope:
  description: Check measured total soil nitrogen loss from both root-excluding meshes
    at the three September harvests.
  selection: The already represented Hyytiälä field study is a single boreal example
    for the broader bulk-soil class. At Hyytiälä, investigators placed bags of prepared
    organic-horizon soil at one Scots pine site in May 2013 and harvested them in
    September 2013, 2014 and 2015. Both selected meshes excluded roots. The treatment
    contrast combines mesh size and access by fungal hyphae.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005802
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-11993-1
  locator: Adamczyk et al. (2019), Experimental design and Reporting Summary
  summary: The already represented Hyytiälä field study is a single boreal example
    for the broader bulk-soil class. At Hyytiälä, investigators placed bags of prepared
    organic-horizon soil at one Scots pine site in May 2013 and harvested them in
    September 2013, 2014 and 2015. Both selected meshes excluded roots. The treatment
    contrast combines mesh size and access by fungal hyphae.
  snapshot_sha256: 1806f6c72d9e7a13f5e9a818b8ce6de1c4146ea5d2831d8166720d8fe3a2f954
  accessed_at: '2026-12-18T05:45:11.073607Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-11993-1
  locator: Original Fig. 2a/b, axis definitions, letters and caption for the three
    field harvests
  summary: Figure 2b labels 1/50 µm meshes b/b in 2013 and 2014 and b/a in 2015. Lowercase
    letters identify within-year Tukey comparisons at P < 0.05. The caption reports
    24 replicates and SEM. Figure 2a assigns the two meshes an overlapping letter
    at the third harvest for organic-matter mass loss.
  snapshot_sha256: 252114a85fd8d7f04b9e2a0a34ae5d1bac89816b5e3f894d3fac1dd96438a12d
  accessed_at: '2026-12-18T05:45:11.073607Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-11993-1
  locator: Source Data, Fig 2 worksheet, H6:I28, H32:I54 and H58:I80
  summary: In the published Source Data workbook, Fig 2 worksheet, soil nitrogen lost
    as a percentage of initial bag N averaged 6.74/7.55% in September 2013, 12.53/13.29%
    in 2014 and 14.47/16.78% in 2015, in 1/50 µm mesh order. Each mean uses the 23
    numerical entries in its mesh-by-year column. The corresponding SEMs from those
    entries are 0.63/0.60, 0.91/0.59 and 1.02/0.88 percentage points. Figure 2b reports
    24 replicates and plots slightly different means. Its within-year Tukey letters
    coincide at the first two harvests and differ at the third (P < 0.05), about 28
    months after deployment. The final difference in the archived means is 2.32 percentage
    points. Figure 2a shows overlapping letters for organic-matter mass loss in these
    two meshes at the final harvest. The experiment leaves the route of nitrogen loss
    unresolved.
  snapshot_sha256: ed6656b54722a807e620d3cb21bc6c0d071a7604989ff5ef7e04bf281a264eb5
  accessed_at: '2026-12-18T05:45:11.073607Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hyytiala-root-excluded-bulk-soil-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hyytiala-root-excluded-bulk-soil-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hyytiala-root-excluded-bulk-soil-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Annual nitrogen loss as a percentage of initial bag nitrogen
  outcome: concern
  summary: In the published Source Data workbook, Fig 2 worksheet, soil nitrogen lost
    as a percentage of initial bag N averaged 6.74/7.55% in September 2013, 12.53/13.29%
    in 2014 and 14.47/16.78% in 2015, in 1/50 µm mesh order. Each mean uses the 23
    numerical entries in its mesh-by-year column. The corresponding SEMs from those
    entries are 0.63/0.60, 0.91/0.59 and 1.02/0.88 percentage points. Figure 2b reports
    24 replicates and plots slightly different means. Its within-year Tukey letters
    coincide at the first two harvests and differ at the third (P < 0.05), about 28
    months after deployment. The final difference in the archived means is 2.32 percentage
    points. Figure 2a shows overlapping letters for organic-matter mass loss in these
    two meshes at the final harvest. The experiment leaves the route of nitrogen loss
    unresolved.
  target_ids:
  - ENVO:00005802
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hyytiala-root-excluded-bulk-soil-nitrogen
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The source archive supplies measured differences and a sample-count discrepancy
  description: In the published Source Data workbook, Fig 2 worksheet, soil nitrogen
    lost as a percentage of initial bag N averaged 6.74/7.55% in September 2013, 12.53/13.29%
    in 2014 and 14.47/16.78% in 2015, in 1/50 µm mesh order. Each mean uses the 23
    numerical entries in its mesh-by-year column. The corresponding SEMs from those
    entries are 0.63/0.60, 0.91/0.59 and 1.02/0.88 percentage points. Figure 2b reports
    24 replicates and plots slightly different means. Its within-year Tukey letters
    coincide at the first two harvests and differ at the third (P < 0.05), about 28
    months after deployment. The final difference in the archived means is 2.32 percentage
    points. Figure 2a shows overlapping letters for organic-matter mass loss in these
    two meshes at the final harvest. The experiment leaves the route of nitrogen loss
    unresolved.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00005802
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the three numerical contrasts and distinguish the archive count
    from the count printed in Figure 2.
  finding_ids:
  - F1
  acceptance_checks:
  - Independently reproduce each mean and SEM from both original workbook columns
    across three harvests.
  - Keep the figure’s within-year tests and caption count distinct from the archive
    observations.
  - Preserve the organic-matter comparison, treatment limits and the other two studies
    on this owner.
  target_ids:
  - ENVO:00005802
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Authoritative study graph
limitations:
- One boreal forest site supplied the soil and all bag deployments. The archive contains
  23 unlabelled numerical measurements in every mesh-by-year group and the paper reports
  24 replicates. No individual bag identifier resolves the difference.
- The workbook lists losses as percentages of initial bag nitrogen. Its values do
  not give the mass of N in each bag or the route by which N left it.
- The 50 and 1 µm treatments both excluded roots. Mesh size and access for hyphae
  varied together.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T165627Z-sourhope-bare-bulk-soil-carbon-turnover
  relationship: Builds on the bulk-soil record after the independent Sourhope field
    comparison was added.
```
