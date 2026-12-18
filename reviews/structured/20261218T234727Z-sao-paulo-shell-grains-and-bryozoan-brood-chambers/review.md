# Review measured bryozoan brood chambers on shelf sediment grains and field neighbor effects on brood-chamber counts

- Review: 20261218T234727Z-sao-paulo-shell-grains-and-bryozoan-brood-chambers
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T23:45:38.651701Z
- Finished UTC: 2026-12-18T23:47:27.083509Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Brood chambers on bryozoans encrusting shell grains in Brazilian shelf sediment and the effect of adding a neighboring colony on brood-chamber counts in an Australian field experiment.

## Scope And Provenance

Brood chambers on bryozoans encrusting shell grains in Brazilian shelf sediment and the effect of adding a neighboring colony on brood-chamber counts in an Australian field experiment.

Selection: Two frozen GOLD nodes, 8195 and 8196, name the bryozoan ovicell and carry zero organism occurrences. The later export links Gb0241811 on node 8196 to SAMN05039512. The original archive describes ovicell-rich sections containing larvae from an adult Bugula neritina collected at Atlantic Beach, North Carolina, on 2 November 2013. The Australian experiment measured chambers of the same species in independent colonies. The Brazilian sediment study measured Puellina caraguata, a different cheilostome with an anatomically identifiable ovicell.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.adcef5e4bd | data/habitats/host_associated/ovicells.yaml | generated | bryozoan ovicell |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.adcef5e4bd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.adcef5e4bd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.adcef5e4bd | The native validation passed. |

## Scientific And Domain Assessments

### Shell-grain colonies and the field response of brood-chamber counts

evidence: supported. Targets: habitatmech:GOLD.adcef5e4bd.

Table 9 reports length 0.117 ± 0.010 mm and width 0.156 ± 0.007 mm for six Puellina caraguata ovicells (mean ± SD). The ranges were 0.108–0.126 and 0.144–0.162 mm. The listed measured specimens are MZUSP 724 from station 205 and MZUSP 725 and VMNH 70016 from station 211. The table does not give the allocation of the six chambers among colonies. Two additional colonies near station 205 were listed separately. The description rounds the chamber to about 0.15 mm long and 0.2 mm wide, both above the respective Table 9 maxima. Table 2 gives 24-week sums of repeated ovicell counts per focal colony (mean ± SE, alone then with a neighbor). Panel 3 fell from 2,795.67 ± 667.78 to 1,402.11 ± 197.74 (P = 0.009). Panel 4 fell from 3,744.75 ± 1,250.82 to 1,615.39 ± 254.73 (P = 0.01). Panel 5 means were 1,004.73 and 1,696.83 (P = 0.15). The other two panel comparisons gave P = 0.11 and 0.31. The overall panel by neighbor interaction for the cumulative outcome gave P = 0.06. The sums count chambers across visits without tracking individual larvae to release.

## Findings

### F1: The ovicell record lacks measurements of grain-associated brood chambers and tested field effects on ovicell counts

minor / open / confirmed; issue key: sao-paulo-shell-grains-and-bryozoan-brood-chambers.

Winston and Vieira examined Puellina caraguata colonies on shell grains from the São Paulo shelf. Figure 11A shows a colony in the hollow of a grain. Panels B and C show the station 205 holotype growing from a cavity and a central zooid bearing an ovicell. The authors attribute formation of the chamber to the distal zooid. The specimens show the physical attachment to shell sediment. The study did not assign a substrate treatment or compare the frequency of brood chambers between types of grain. Table 2 gives 24-week sums of repeated ovicell counts per focal colony (mean ± SE, alone then with a neighbor). Panel 3 fell from 2,795.67 ± 667.78 to 1,402.11 ± 197.74 (P = 0.009). Panel 4 fell from 3,744.75 ± 1,250.82 to 1,615.39 ± 254.73 (P = 0.01). Panel 5 means were 1,004.73 and 1,696.83 (P = 0.15). The other two panel comparisons gave P = 0.11 and 0.31. The overall panel by neighbor interaction for the cumulative outcome gave P = 0.06. The sums count chambers across visits without tracking individual larvae to release.

## Recommended Actions And Acceptance Checks

### ACT1

Document the brood chambers of shell-grain colonies and the separate field neighbor treatment in the species independently identified in the archive.

- Check the archive accession, source animals and exact named brood chamber.
- Read the shell-grain images and chamber-specific Table 9 measurements, including the structure versus colony denominators.
- Match each controlled contrast to the printed means, tests, shared plates and five panels at one site.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.adcef5e4bd; Ovicells path at nodes 8195 and 8196 with separately identified later sample Gb0241811 | supports | Two frozen GOLD nodes, 8195 and 8196, name the bryozoan ovicell and carry zero organism occurrences. The later export links Gb0241811 on node 8196 to SAMN05039512. The original archive describes ovicell-rich sections containing larvae from an adult Bugula neritina collected at Atlantic Beach, North Carolina, on 2 November 2013. The Australian experiment measured chambers of the same species in independent colonies. The Brazilian sediment study measured Puellina caraguata, a different cheilostome with an anatomically identifiable ovicell. |
| E2 | PMID:26106679; Puellina caraguata in Brazilian shelf sediment, pp. 116–118, Figure 11 and Table 9 | supports | Winston and Vieira examined Puellina caraguata colonies on shell grains from the São Paulo shelf. Figure 11A shows a colony in the hollow of a grain. Panels B and C show the station 205 holotype growing from a cavity and a central zooid bearing an ovicell. The authors attribute formation of the chamber to the distal zooid. The specimens show the physical attachment to shell sediment. The study did not assign a substrate treatment or compare the frequency of brood chambers between types of grain. Table 9 reports length 0.117 ± 0.010 mm and width 0.156 ± 0.007 mm for six Puellina caraguata ovicells (mean ± SD). The ranges were 0.108–0.126 and 0.144–0.162 mm. The listed measured specimens are MZUSP 724 from station 205 and MZUSP 725 and VMNH 70016 from station 211. The table does not give the allocation of the six chambers among colonies. Two additional colonies near station 205 were listed separately. The description rounds the chamber to about 0.15 mm long and 0.2 mm wide, both above the respective Table 9 maxima. |
| E3 | PMID:35003649; Port Phillip Bay Bugula neritina field trial, Sections 2.3 and 3.1, Table 2 and Figure 4 | supports | Schuster et al. placed Bugula neritina colonies either beside another colony or beside blank material at 1 cm in Port Phillip Bay. Five backing panels at one field site carried 162 plates. Both members of each pair were followed, giving 206 colonies on 103 paired plates and 59 colonies on single-colony plates. The investigators counted ovicells every two weeks from April to October 2019. These were suspended plates. The study did not expose the colonies to the shell grains from the Brazilian survey. Table 2 gives 24-week sums of repeated ovicell counts per focal colony (mean ± SE, alone then with a neighbor). Panel 3 fell from 2,795.67 ± 667.78 to 1,402.11 ± 197.74 (P = 0.009). Panel 4 fell from 3,744.75 ± 1,250.82 to 1,615.39 ± 254.73 (P = 0.01). Panel 5 means were 1,004.73 and 1,696.83 (P = 0.15). The other two panel comparisons gave P = 0.11 and 0.31. The overall panel by neighbor interaction for the cumulative outcome gave P = 0.06. The sums count chambers across visits without tracking individual larvae to release. Figure 4a shows the mean per-census ovicell counts with standard errors. Isolated colonies generally had higher counts on panels 1–4. Colonies with a neighbor generally had higher counts on panel 5. The repeated-measures panel by neighbor by time test gave F(36, 1975) = 1.42, P = 0.05. Measurements recurred on the same colonies. The five panels were located at one field site and each neighbor pair shared a plate. |

## Limits And Additional Notes

- Two frozen GOLD nodes, 8195 and 8196, name the bryozoan ovicell and carry zero organism occurrences. The later export links Gb0241811 on node 8196 to SAMN05039512. The original archive describes ovicell-rich sections containing larvae from an adult Bugula neritina collected at Atlantic Beach, North Carolina, on 2 November 2013. The Australian experiment measured chambers of the same species in independent colonies. The Brazilian sediment study measured Puellina caraguata, a different cheilostome with an anatomically identifiable ovicell.
- The shell-grain survey provides no assigned sediment treatment. The Australian trial used suspended plates. The counts tracked the same colonies repeatedly, and each paired plate contributed two focal observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T234727Z-sao-paulo-shell-grains-and-bryozoan-brood-chambers
kind: record
repository: CultureBotAI/HabitatMech
title: Review measured bryozoan brood chambers on shelf sediment grains and field
  neighbor effects on brood-chamber counts
started_at: '2026-12-18T23:45:38.651701Z'
finished_at: '2026-12-18T23:47:27.083509Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the archive specimen and source path independently of
    the study animals. Read the published type material, measured structures and field
    trial, identified the denominator for each endpoint and compared the repeated
    observations with the panel-specific and overall tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Brood chambers on bryozoans encrusting shell grains in Brazilian shelf sediment
  and the effect of adding a neighboring colony on brood-chamber counts in an Australian
  field experiment.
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
  - path: data/habitats/host_associated/ovicells.yaml
    sha256: d34911401faade7dcd40886ef203b2e2c4d386a50a867d681a7e7ebbd82714b4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.adcef5e4bd
  label: bryozoan ovicell
  path: data/habitats/host_associated/ovicells.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ovicells.yaml
    role: Authoritative study graph
scope:
  description: Brood chambers on bryozoans encrusting shell grains in Brazilian shelf
    sediment and the effect of adding a neighboring colony on brood-chamber counts
    in an Australian field experiment.
  selection: Two frozen GOLD nodes, 8195 and 8196, name the bryozoan ovicell and carry
    zero organism occurrences. The later export links Gb0241811 on node 8196 to SAMN05039512.
    The original archive describes ovicell-rich sections containing larvae from an
    adult Bugula neritina collected at Atlantic Beach, North Carolina, on 2 November
    2013. The Australian experiment measured chambers of the same species in independent
    colonies. The Brazilian sediment study measured Puellina caraguata, a different
    cheilostome with an anatomically identifiable ovicell.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.adcef5e4bd
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.adcef5e4bd
  locator: Ovicells path at nodes 8195 and 8196 with separately identified later sample
    Gb0241811
  summary: Two frozen GOLD nodes, 8195 and 8196, name the bryozoan ovicell and carry
    zero organism occurrences. The later export links Gb0241811 on node 8196 to SAMN05039512.
    The original archive describes ovicell-rich sections containing larvae from an
    adult Bugula neritina collected at Atlantic Beach, North Carolina, on 2 November
    2013. The Australian experiment measured chambers of the same species in independent
    colonies. The Brazilian sediment study measured Puellina caraguata, a different
    cheilostome with an anatomically identifiable ovicell.
  snapshot_sha256: d34911401faade7dcd40886ef203b2e2c4d386a50a867d681a7e7ebbd82714b4
  accessed_at: '2026-12-18T23:47:27.083509Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:26106679
  locator: Puellina caraguata in Brazilian shelf sediment, pp. 116–118, Figure 11
    and Table 9
  summary: Winston and Vieira examined Puellina caraguata colonies on shell grains
    from the São Paulo shelf. Figure 11A shows a colony in the hollow of a grain.
    Panels B and C show the station 205 holotype growing from a cavity and a central
    zooid bearing an ovicell. The authors attribute formation of the chamber to the
    distal zooid. The specimens show the physical attachment to shell sediment. The
    study did not assign a substrate treatment or compare the frequency of brood chambers
    between types of grain. Table 9 reports length 0.117 ± 0.010 mm and width 0.156
    ± 0.007 mm for six Puellina caraguata ovicells (mean ± SD). The ranges were 0.108–0.126
    and 0.144–0.162 mm. The listed measured specimens are MZUSP 724 from station 205
    and MZUSP 725 and VMNH 70016 from station 211. The table does not give the allocation
    of the six chambers among colonies. Two additional colonies near station 205 were
    listed separately. The description rounds the chamber to about 0.15 mm long and
    0.2 mm wide, both above the respective Table 9 maxima.
  snapshot_sha256: 6f4089677457e27cf4a4f24e699db55c3ee31ed711a12e41d0cff39cd0bd31a6
  accessed_at: '2026-12-18T23:47:27.083509Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:35003649
  locator: Port Phillip Bay Bugula neritina field trial, Sections 2.3 and 3.1, Table
    2 and Figure 4
  summary: Schuster et al. placed Bugula neritina colonies either beside another colony
    or beside blank material at 1 cm in Port Phillip Bay. Five backing panels at one
    field site carried 162 plates. Both members of each pair were followed, giving
    206 colonies on 103 paired plates and 59 colonies on single-colony plates. The
    investigators counted ovicells every two weeks from April to October 2019. These
    were suspended plates. The study did not expose the colonies to the shell grains
    from the Brazilian survey. Table 2 gives 24-week sums of repeated ovicell counts
    per focal colony (mean ± SE, alone then with a neighbor). Panel 3 fell from 2,795.67
    ± 667.78 to 1,402.11 ± 197.74 (P = 0.009). Panel 4 fell from 3,744.75 ± 1,250.82
    to 1,615.39 ± 254.73 (P = 0.01). Panel 5 means were 1,004.73 and 1,696.83 (P =
    0.15). The other two panel comparisons gave P = 0.11 and 0.31. The overall panel
    by neighbor interaction for the cumulative outcome gave P = 0.06. The sums count
    chambers across visits without tracking individual larvae to release. Figure 4a
    shows the mean per-census ovicell counts with standard errors. Isolated colonies
    generally had higher counts on panels 1–4. Colonies with a neighbor generally
    had higher counts on panel 5. The repeated-measures panel by neighbor by time
    test gave F(36, 1975) = 1.42, P = 0.05. Measurements recurred on the same colonies.
    The five panels were located at one field site and each neighbor pair shared a
    plate.
  snapshot_sha256: aaf4b731957c591a2726516086b3d27c7df9c1f2aadc65caaea5b72290a7ee91
  accessed_at: '2026-12-18T23:47:27.083509Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/ovicells.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.adcef5e4bd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/sao-paulo-shell-grains-and-bryozoan-brood-chambers/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.adcef5e4bd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/sao-paulo-shell-grains-and-bryozoan-brood-chambers/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/sao-paulo-shell-grains-and-bryozoan-brood-chambers/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.adcef5e4bd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Shell-grain colonies and the field response of brood-chamber counts
  outcome: supported
  summary: Table 9 reports length 0.117 ± 0.010 mm and width 0.156 ± 0.007 mm for
    six Puellina caraguata ovicells (mean ± SD). The ranges were 0.108–0.126 and 0.144–0.162
    mm. The listed measured specimens are MZUSP 724 from station 205 and MZUSP 725
    and VMNH 70016 from station 211. The table does not give the allocation of the
    six chambers among colonies. Two additional colonies near station 205 were listed
    separately. The description rounds the chamber to about 0.15 mm long and 0.2 mm
    wide, both above the respective Table 9 maxima. Table 2 gives 24-week sums of
    repeated ovicell counts per focal colony (mean ± SE, alone then with a neighbor).
    Panel 3 fell from 2,795.67 ± 667.78 to 1,402.11 ± 197.74 (P = 0.009). Panel 4
    fell from 3,744.75 ± 1,250.82 to 1,615.39 ± 254.73 (P = 0.01). Panel 5 means were
    1,004.73 and 1,696.83 (P = 0.15). The other two panel comparisons gave P = 0.11
    and 0.31. The overall panel by neighbor interaction for the cumulative outcome
    gave P = 0.06. The sums count chambers across visits without tracking individual
    larvae to release.
  target_ids:
  - habitatmech:GOLD.adcef5e4bd
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: sao-paulo-shell-grains-and-bryozoan-brood-chambers
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The ovicell record lacks measurements of grain-associated brood chambers
    and tested field effects on ovicell counts
  description: Winston and Vieira examined Puellina caraguata colonies on shell grains
    from the São Paulo shelf. Figure 11A shows a colony in the hollow of a grain.
    Panels B and C show the station 205 holotype growing from a cavity and a central
    zooid bearing an ovicell. The authors attribute formation of the chamber to the
    distal zooid. The specimens show the physical attachment to shell sediment. The
    study did not assign a substrate treatment or compare the frequency of brood chambers
    between types of grain. Table 2 gives 24-week sums of repeated ovicell counts
    per focal colony (mean ± SE, alone then with a neighbor). Panel 3 fell from 2,795.67
    ± 667.78 to 1,402.11 ± 197.74 (P = 0.009). Panel 4 fell from 3,744.75 ± 1,250.82
    to 1,615.39 ± 254.73 (P = 0.01). Panel 5 means were 1,004.73 and 1,696.83 (P =
    0.15). The other two panel comparisons gave P = 0.11 and 0.31. The overall panel
    by neighbor interaction for the cumulative outcome gave P = 0.06. The sums count
    chambers across visits without tracking individual larvae to release.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.adcef5e4bd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ovicells.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Document the brood chambers of shell-grain colonies and the separate
    field neighbor treatment in the species independently identified in the archive.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the archive accession, source animals and exact named brood chamber.
  - Read the shell-grain images and chamber-specific Table 9 measurements, including
    the structure versus colony denominators.
  - Match each controlled contrast to the printed means, tests, shared plates and
    five panels at one site.
  target_ids:
  - habitatmech:GOLD.adcef5e4bd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ovicells.yaml
    role: Authoritative study graph
limitations:
- Two frozen GOLD nodes, 8195 and 8196, name the bryozoan ovicell and carry zero organism
  occurrences. The later export links Gb0241811 on node 8196 to SAMN05039512. The
  original archive describes ovicell-rich sections containing larvae from an adult
  Bugula neritina collected at Atlantic Beach, North Carolina, on 2 November 2013.
  The Australian experiment measured chambers of the same species in independent colonies.
  The Brazilian sediment study measured Puellina caraguata, a different cheilostome
  with an anatomically identifiable ovicell.
- The shell-grain survey provides no assigned sediment treatment. The Australian trial
  used suspended plates. The counts tracked the same colonies repeatedly, and each
  paired plate contributed two focal observations.
related_reviews: []
```
