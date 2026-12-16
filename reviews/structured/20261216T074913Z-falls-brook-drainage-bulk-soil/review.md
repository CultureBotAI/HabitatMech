# Exchangeable aluminum and mineral-soil chemistry in Falls Brook drainage bulk soil

- Review: 20261216T074913Z-falls-brook-drainage-bulk-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:47:33.747369Z
- Finished UTC: 2026-12-16T07:49:13.513325Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Phillips and Yanai studied northern hardwood forest plots in the upper Falls Brook drainage at Hubbard Brook Experimental Forest, New Hampshire. In October 1997 they separated loose, root-free soil from soil adhering to sugar-maple fine roots after gentle shaking. In the combined O and A horizons, mean exchangeable Al in bulk soil was 18.7 ± 1.0 after Al addition and 13.9 ± 1.3 in controls (cmol of charge per kg of organic matter, mean ± SE). The treatment means shared the same significance group.

## Scope And Provenance

Phillips and Yanai studied northern hardwood forest plots in the upper Falls Brook drainage at Hubbard Brook Experimental Forest, New Hampshire. In October 1997 they separated loose, root-free soil from soil adhering to sugar-maple fine roots after gentle shaking.

Selection: The frozen GOLD assertion Go0539932 belongs to LT46, for which JCM 34157 documents saline soil in China’s Tarim Basin. GOLD supplies the bulk qualifier. The New Hampshire field plots and the Alaska soil cylinders in the existing graph are independent examples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.48845e371f | data/habitats/terrestrial/bulk_soil__792eb6de.yaml | generated | drainage basin bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.48845e371f | The native validation passed. |

## Scientific And Domain Assessments

### Root-free bulk soil chemistry in a field aluminum addition and paired sampling study

evidence: supported. Targets: habitatmech:GOLD.48845e371f.

In the combined O and A horizons, mean exchangeable Al in bulk soil was 18.7 ± 1.0 after Al addition and 13.9 ± 1.3 in controls (cmol of charge per kg of organic matter, mean ± SE). The treatment means shared the same significance group. In the upper 10 cm of mineral soil, mean pH was 3.83 ± 0.03 in bulk soil and 3.72 ± 0.04 in soil adhering to roots. The difference was significant at P &lt; 0.05. In the upper mineral horizon, organic matter averaged 12.0 ± 0.8% in bulk soil and 14.7 ± 0.9% in soil adhering to roots. The difference was significant at P &lt; 0.05.

## Findings

### F1: A field comparison of the root-free bulk soil in Falls Brook drainage is missing

minor / open / confirmed; issue key: falls-brook-drainage-bulk-soil.

Phillips and Yanai studied northern hardwood forest plots in the upper Falls Brook drainage at Hubbard Brook Experimental Forest, New Hampshire. In October 1997 they separated loose, root-free soil from soil adhering to sugar-maple fine roots after gentle shaking. Four 45 × 45 m plots received aluminum chloride between spring 1996 and spring 1997; four plots served as controls. At each plot the authors selected four sugar maples and sampled two pits per tree. Plots were the treatment replicates.

## Recommended Actions And Acceptance Checks

### ACT1

Record the measured bulk-soil aluminum comparison and the mineral-horizon pH and organic-matter contrasts with adjacent root-adhering soil.

- Verify Tables III–IV, four plots per treatment, sample fraction, horizon, standard errors, organic-matter mass basis and statistical groups.
- Keep the treatment comparison distinct from the pooled compartment comparisons and preserve the resolved Alaska study and its scientific scope.
- Check the native one-owner projection, exact canary, original overlay and event bytes, global evidence and corpus validations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__792eb6de.yaml; Qualified drainage-basin bulk-soil owner, native source, two parents and Alaska graph | supports | The frozen GOLD assertion Go0539932 belongs to LT46, for which JCM 34157 documents saline soil in China’s Tarim Basin. GOLD supplies the bulk qualifier. The New Hampshire field plots and the Alaska soil cylinders in the existing graph are independent examples. |
| E2 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; F2 applied scientific review of the existing laboratory experiment | supports | The existing graph reports the oxygen treatment of prepared Caribou–Poker Creeks watershed soil. Its scientific follow-up resolved F2. The neighboring drainage-basin soil record has a different Bear Brook watershed and a broad softwood O-horizon sample. |
| E3 | DOI:10.1023/B:WATE.0000049187.35869.7d; Phillips and Yanai 2004, §§2.1–2.4, Tables III–IV (printed pp. 346–347) and §4.1 on the organic-matter normalization | supports | In the combined O and A horizons, mean exchangeable Al in bulk soil was 18.7 ± 1.0 after Al addition and 13.9 ± 1.3 in controls (cmol of charge per kg of organic matter, mean ± SE). The treatment means shared the same significance group. In the upper 10 cm of mineral soil, mean pH was 3.83 ± 0.03 in bulk soil and 3.72 ± 0.04 in soil adhering to roots. The difference was significant at P &lt; 0.05. In the upper mineral horizon, organic matter averaged 12.0 ± 0.8% in bulk soil and 14.7 ± 0.9% in soil adhering to roots. The difference was significant at P &lt; 0.05. |
| E4 | data/raw/MANIFEST.yaml; Frozen GOLD organism edge row 263054 and exact target ecosystem node 5880 | supports | The only frozen organism assertion belongs to LT46. The New Hampshire plots are independent of this isolate. |
| E5 | https://www.jcm.riken.jp/cgi-bin/jcm/jcm_number?JCM=34157; JCM 34157, strain aliases and collection source | supports | The depositor’s LT46 strain is recorded as originating from saline soil of China’s Tarim Basin. The collection records no Falls Brook material. |

## Limits And Additional Notes

- Bulk soil meant the loose material separated from roots at sampling. The source does not establish root exclusion in the field. Exchangeable Al is reported on an organic-matter basis. The treatment contrast in bulk soil did not reach the stated significance threshold and cannot establish an absence of any effect.
- The authors pooled treatment groups for the compartment comparison after finding no significant fraction-by-treatment interaction. Table IV reports plot means with SE and gives n = 4. Eight plots belonged to the full experiment. The separate paired-pit analysis excluded composited rhizosphere samples.
- The frozen GOLD assertion Go0539932 belongs to LT46, for which JCM 34157 documents saline soil in China’s Tarim Basin. GOLD supplies the bulk qualifier. The New Hampshire field plots and the Alaska soil cylinders in the existing graph are independent examples.
- The existing graph reports the oxygen treatment of prepared Caribou–Poker Creeks watershed soil. Its scientific follow-up resolved F2. The neighboring drainage-basin soil record has a different Bear Brook watershed and a broad softwood O-horizon sample.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T074913Z-falls-brook-drainage-bulk-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Exchangeable aluminum and mineral-soil chemistry in Falls Brook drainage bulk
  soil
started_at: '2026-12-16T07:47:33.747369Z'
finished_at: '2026-12-16T07:49:13.513325Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the author-hosted published PDF and printed
    table images, used a second independent reader, reconstructed the original GOLD
    member, and checked the previous field and laboratory study boundaries.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Phillips and Yanai studied northern hardwood forest plots in the upper Falls
  Brook drainage at Hubbard Brook Experimental Forest, New Hampshire. In October 1997
  they separated loose, root-free soil from soil adhering to sugar-maple fine roots
  after gentle shaking. In the combined O and A horizons, mean exchangeable Al in
  bulk soil was 18.7 ± 1.0 after Al addition and 13.9 ± 1.3 in controls (cmol of charge
  per kg of organic matter, mean ± SE). The treatment means shared the same significance
  group.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
    sha256: 760d22d2cd301b4912f703807d45e0fd482778850253f352e35fc27f1d50e0d1
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T123140Z-drainage-bulk-soil-graph-rebased/review.yaml
    sha256: 681683df73471bd3af8b156e864f34b845d07f3cd3bdd58f7676753142d431b4
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:GOLD.48845e371f
  label: drainage basin bulk soil
  path: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
scope:
  description: Phillips and Yanai studied northern hardwood forest plots in the upper
    Falls Brook drainage at Hubbard Brook Experimental Forest, New Hampshire. In October
    1997 they separated loose, root-free soil from soil adhering to sugar-maple fine
    roots after gentle shaking.
  selection: The frozen GOLD assertion Go0539932 belongs to LT46, for which JCM 34157
    documents saline soil in China’s Tarim Basin. GOLD supplies the bulk qualifier.
    The New Hampshire field plots and the Alaska soil cylinders in the existing graph
    are independent examples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.48845e371f
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  locator: Qualified drainage-basin bulk-soil owner, native source, two parents and
    Alaska graph
  summary: The frozen GOLD assertion Go0539932 belongs to LT46, for which JCM 34157
    documents saline soil in China’s Tarim Basin. GOLD supplies the bulk qualifier.
    The New Hampshire field plots and the Alaska soil cylinders in the existing graph
    are independent examples.
  snapshot_sha256: 760d22d2cd301b4912f703807d45e0fd482778850253f352e35fc27f1d50e0d1
  accessed_at: '2026-12-16T07:49:13.513325Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: F2 applied scientific review of the existing laboratory experiment
  summary: The existing graph reports the oxygen treatment of prepared Caribou–Poker
    Creeks watershed soil. Its scientific follow-up resolved F2. The neighboring drainage-basin
    soil record has a different Bear Brook watershed and a broad softwood O-horizon
    sample.
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
  accessed_at: '2026-12-16T07:49:13.513325Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1023/B:WATE.0000049187.35869.7d
  locator: Phillips and Yanai 2004, §§2.1–2.4, Tables III–IV (printed pp. 346–347)
    and §4.1 on the organic-matter normalization
  summary: In the combined O and A horizons, mean exchangeable Al in bulk soil was
    18.7 ± 1.0 after Al addition and 13.9 ± 1.3 in controls (cmol of charge per kg
    of organic matter, mean ± SE). The treatment means shared the same significance
    group. In the upper 10 cm of mineral soil, mean pH was 3.83 ± 0.03 in bulk soil
    and 3.72 ± 0.04 in soil adhering to roots. The difference was significant at P
    < 0.05. In the upper mineral horizon, organic matter averaged 12.0 ± 0.8% in bulk
    soil and 14.7 ± 0.9% in soil adhering to roots. The difference was significant
    at P < 0.05.
  snapshot_sha256: cd10fb4d98a51ce04024bd9e5db726d70edfdb8b3bbcf12d67c0e2f098e48b19
  accessed_at: '2026-12-16T07:49:13.513325Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: data/raw/MANIFEST.yaml
  locator: Frozen GOLD organism edge row 263054 and exact target ecosystem node 5880
  summary: The only frozen organism assertion belongs to LT46. The New Hampshire plots
    are independent of this isolate.
  snapshot_sha256: 948c489732bd098f354622fd137ee298b18f4344e286e1421aca4deaf6546333
  accessed_at: '2026-12-16T07:49:13.513325Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.jcm.riken.jp/cgi-bin/jcm/jcm_number?JCM=34157
  locator: JCM 34157, strain aliases and collection source
  summary: The depositor’s LT46 strain is recorded as originating from saline soil
    of China’s Tarim Basin. The collection records no Falls Brook material.
  snapshot_sha256: 3d6635999da6e80158c8fbd0b7333e3becd4ef98baec57ab70e900da7c2cb19c
  accessed_at: '2026-12-16T07:49:13.513325Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__792eb6de.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/falls-brook-drainage-bulk-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/falls-brook-drainage-bulk-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/falls-brook-drainage-bulk-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.48845e371f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Root-free bulk soil chemistry in a field aluminum addition and paired sampling
    study
  outcome: supported
  summary: In the combined O and A horizons, mean exchangeable Al in bulk soil was
    18.7 ± 1.0 after Al addition and 13.9 ± 1.3 in controls (cmol of charge per kg
    of organic matter, mean ± SE). The treatment means shared the same significance
    group. In the upper 10 cm of mineral soil, mean pH was 3.83 ± 0.03 in bulk soil
    and 3.72 ± 0.04 in soil adhering to roots. The difference was significant at P
    < 0.05. In the upper mineral horizon, organic matter averaged 12.0 ± 0.8% in bulk
    soil and 14.7 ± 0.9% in soil adhering to roots. The difference was significant
    at P < 0.05.
  target_ids:
  - habitatmech:GOLD.48845e371f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: falls-brook-drainage-bulk-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field comparison of the root-free bulk soil in Falls Brook drainage is
    missing
  description: Phillips and Yanai studied northern hardwood forest plots in the upper
    Falls Brook drainage at Hubbard Brook Experimental Forest, New Hampshire. In October
    1997 they separated loose, root-free soil from soil adhering to sugar-maple fine
    roots after gentle shaking. Four 45 × 45 m plots received aluminum chloride between
    spring 1996 and spring 1997; four plots served as controls. At each plot the authors
    selected four sugar maples and sampled two pits per tree. Plots were the treatment
    replicates.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.48845e371f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the measured bulk-soil aluminum comparison and the mineral-horizon
    pH and organic-matter contrasts with adjacent root-adhering soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify Tables III–IV, four plots per treatment, sample fraction, horizon, standard
    errors, organic-matter mass basis and statistical groups.
  - Keep the treatment comparison distinct from the pooled compartment comparisons
    and preserve the resolved Alaska study and its scientific scope.
  - Check the native one-owner projection, exact canary, original overlay and event
    bytes, global evidence and corpus validations.
  target_ids:
  - habitatmech:GOLD.48845e371f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__792eb6de.yaml
    role: Authoritative study graph
limitations:
- Bulk soil meant the loose material separated from roots at sampling. The source
  does not establish root exclusion in the field. Exchangeable Al is reported on an
  organic-matter basis. The treatment contrast in bulk soil did not reach the stated
  significance threshold and cannot establish an absence of any effect.
- The authors pooled treatment groups for the compartment comparison after finding
  no significant fraction-by-treatment interaction. Table IV reports plot means with
  SE and gives n = 4. Eight plots belonged to the full experiment. The separate paired-pit
  analysis excluded composited rhizosphere samples.
- The frozen GOLD assertion Go0539932 belongs to LT46, for which JCM 34157 documents
  saline soil in China’s Tarim Basin. GOLD supplies the bulk qualifier. The New Hampshire
  field plots and the Alaska soil cylinders in the existing graph are independent
  examples.
- The existing graph reports the oxygen treatment of prepared Caribou–Poker Creeks
  watershed soil. Its scientific follow-up resolved F2. The neighboring drainage-basin
  soil record has a different Bear Brook watershed and a broad softwood O-horizon
  sample.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The earlier applied scientific review resolved the prepared-soil oxygen
    comparison. This study adds an independent field comparison.
```
