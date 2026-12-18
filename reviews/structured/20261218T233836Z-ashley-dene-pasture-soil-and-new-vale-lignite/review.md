# New Zealand lignites, nitrogen sorption and leaching from pasture-soil lysimeters

- Review: 20261218T233836Z-ashley-dene-pasture-soil-and-new-vale-lignite
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T23:36:07.674086Z
- Finished UTC: 2026-12-18T23:38:36.069871Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

New Vale lignite sorbed ammonium in a pH-dependent batch assay and reduced ammonium loss from biosolids–sand columns. In transported pasture-soil monoliths it reduced nitrate loss in unfertilized soil, with no detectable reduction within either fertilizer group. The urea-plus-lignite arm had higher cumulative nitrous oxide loss than the urea-only arm.

## Scope And Provenance

ENVO lignite is a sedimentary rock. GOLD node 6466 has zero counted organisms in the frozen path inventory, and a separate inventory records one biosample. Paramashivam et al. examined powdered lignite from the New Vale, Charleston and Millerton open-cast mines. The receiving pasture soil was Lismore stony silt loam from Ashley Dene. Three determinations per source material, three laboratory columns per treatment and three outdoor monoliths per treatment represent different units. Only New Vale material entered the columns and soil experiment. Figure 5 expresses leached nitrate-N relative to total N in the upper soil and amendments. Chamber observations underpin the gas flux calculation. The gas campaign began in May 2013, after the May 2012 soil amendments. Figure 8 gives different time units in its caption and axis.

Selection: ENVO lignite is a sedimentary rock. GOLD node 6466 has zero counted organisms in the frozen path inventory, and a separate inventory records one biosample. Paramashivam et al. examined powdered lignite from the New Vale, Charleston and Millerton open-cast mines. The receiving pasture soil was Lismore stony silt loam from Ashley Dene.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8371a02143c1fc33674dc1fd0a1c4da8bc6c587c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:2000008 | data/habitats/terrestrial/lignite.yaml | generated | lignite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:2000008 | The native validation passed. |
| overlay | passed | True | ENVO:2000008 | The native validation passed. |
| strict | passed | True | ENVO:2000008 | The native validation passed. |

## Scientific And Domain Assessments

### New Zealand lignites, nitrogen sorption and leaching from pasture-soil lysimeters

evidence: supported. Targets: ENVO:2000008.

Section 2.3 identifies New Vale lignite from Southland and Charleston and Millerton lignites from the West Coast. These New Zealand specimens are independent examples of the lignite rock class. Table 1 gives New Vale, Charleston and Millerton cation exchange capacities of 43.6 ± 0.8, 14.7 ± 0.2 and 2.1 ± 0.3 cmol charge/kg, respectively (mean ± SE of three determinations). All three lignite means differed by Fisher’s test at 5%. Median pH in water was 4.5, 4.1 and 3.4. The receiving soil had 12.6 ± 0.2 cmol charge/kg and pH 6.3. Section 3 describes negligible ammonium sorption by the Charleston and Millerton materials under the tested conditions. New Vale Figure 2 means rose from about 50 mg ammonium/kg lignite near solution pH 4.1 to about 265 mg/kg near 6.7 (three replicates, SE). The batch assay found no nitrate sorption. The authors selected New Vale for the column comparison. Three replicate columns per treatment combined 5 g of biosolids with 0–5 g lignite and quartz sand to a common total dry mass of 30 g. This laboratory test used no pasture soil. Figures 3–4 report nitrogen leached as a percentage of total N applied. With 0, 1 and 2 g of lignite per 5 g biosolids, ammonium-N losses were approximately 0.98%, 0.46% and 0.33% (distinct Fisher groups at 5%). Additions from 2 to 5 g shared one group. Nitrate-N means ranged approximately from 5% to 6% of applied N and all six shared one group. Section 2.6.1 identifies New Vale as the only lignite used in the soil-monolith trial. Six treatment arms compared adding lignite to unfertilized soil or to soil with separately assigned weathered biosolids or urea. Eighteen 0.7-m-deep monoliths came from one Ashley Dene sheep farm and were transferred to the outdoor field station at Lincoln University. Three monoliths received each of six combinations. The top 10 cm was remixed in all arms. New Vale lignite at 20 t/ha was crossed with no fertilizer, 400 kg N/ha equivalent as weathered Kaikōura biosolids or 200 kg N/ha as urea. The investigators repeatedly sampled each monolith. Figure 5A ends near 28% without amendment and 22% with New Vale lignite (P &lt; 0.05). The Results define the denominator as total nitrogen in the upper 10 cm of soil including amendments. Within the biosolids or urea arms, the matched lignite comparison was nonsignificant. The approximate final means were 25% and 26% for biosolids alone and with lignite, and about 15% for both urea arms. These are cumulative drainage losses, with three outdoor soil lysimeters per arm. The May 2013 chamber series followed three monoliths per arm for 28 days. Figure 8 separates urea alone (group B) from urea plus New Vale lignite (A), with about 90% more cumulative nitrous oxide in the latter. Biosolids with and without lignite shared BC. The axis expresses g N₂O–N/ha, while its caption also divides by day despite describing a cumulative quantity. The daily measurements are separate in Figure 7.

## Findings

### F1: No existing graph measures nitrogen loss from soil receiving New Vale lignite

minor / open / confirmed; issue key: ashley-dene-pasture-soil-and-new-vale-lignite.

The current laboratory carbonaceous-material assay and the Fengshuigou shrinkage series have different materials and outcomes. The additional original study experimentally tested the effect of New Vale lignite on outdoor soil drainage.

## Recommended Actions And Acceptance Checks

### ACT1

Add lignite-specific batch measurements, column effluent and pasture-soil lysimeter responses.

- Preserve the two earlier graphs and events.
- Identify the specific lignite and separate analytical, column and lysimeter replicate units.
- Retain the fertilizer-conditioned null results and both figure denominator discrepancies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:2000008; Exact lignite owner and both earlier distinct experiments. | supports | ENVO lignite is a sedimentary rock. GOLD node 6466 has zero counted organisms in the frozen path inventory, and a separate inventory records one biosample. Paramashivam et al. examined powdered lignite from the New Vale, Charleston and Millerton open-cast mines. The receiving pasture soil was Lismore stony silt loam from Ashley Dene. |
| E2 | https://doi.org/10.1016/j.scitotenv.2015.11.075; Paramashivam et al. (2016), Table 1 and Figures 2–5, 7 and 8. | supports | New Vale lignite sorbed ammonium in a pH-dependent batch assay and reduced ammonium loss from biosolids–sand columns. In transported pasture-soil monoliths it reduced nitrate loss in unfertilized soil, with no detectable reduction within either fertilizer group. The urea-plus-lignite arm had higher cumulative nitrous oxide loss than the urea-only arm. Eighteen 0.7-m-deep monoliths came from one Ashley Dene sheep farm and were transferred to the outdoor field station at Lincoln University. Three monoliths received each of six combinations. The top 10 cm was remixed in all arms. New Vale lignite at 20 t/ha was crossed with no fertilizer, 400 kg N/ha equivalent as weathered Kaikōura biosolids or 200 kg N/ha as urea. The investigators repeatedly sampled each monolith. |
| E3 | https://doi.org/10.1016/j.scitotenv.2015.11.075; Printed page 604, Figures 2–5. The six column series are separate from the outdoor monoliths. | supports | Figures 3–4 report nitrogen leached as a percentage of total N applied. With 0, 1 and 2 g of lignite per 5 g biosolids, ammonium-N losses were approximately 0.98%, 0.46% and 0.33% (distinct Fisher groups at 5%). Additions from 2 to 5 g shared one group. Nitrate-N means ranged approximately from 5% to 6% of applied N and all six shared one group. Figure 5A ends near 28% without amendment and 22% with New Vale lignite (P &lt; 0.05). The Results define the denominator as total nitrogen in the upper 10 cm of soil including amendments. Within the biosolids or urea arms, the matched lignite comparison was nonsignificant. The approximate final means were 25% and 26% for biosolids alone and with lignite, and about 15% for both urea arms. These are cumulative drainage losses, with three outdoor soil lysimeters per arm. |
| E4 | https://doi.org/10.1016/j.scitotenv.2015.11.075; Printed page 606, Figures 7–8. | supports | The May 2013 chamber series followed three monoliths per arm for 28 days. Figure 8 separates urea alone (group B) from urea plus New Vale lignite (A), with about 90% more cumulative nitrous oxide in the latter. Biosolids with and without lignite shared BC. The axis expresses g N₂O–N/ha, while its caption also divides by day despite describing a cumulative quantity. The daily measurements are separate in Figure 7. |
| E5 | reviews/structured/20261217T051843Z-fengshuigou-lignite-moisture-and-shrinkage/review.yaml; Fengshuigou drying study. | supports | The earlier Chinese lignite moisture and shrinkage study remains a distinct physical comparison. |

## Limits And Additional Notes

- Three determinations per source material, three laboratory columns per treatment and three outdoor monoliths per treatment represent different units. Only New Vale material entered the columns and soil experiment. Figure 5 expresses leached nitrate-N relative to total N in the upper soil and amendments. Chamber observations underpin the gas flux calculation. The gas campaign began in May 2013, after the May 2012 soil amendments. Figure 8 gives different time units in its caption and axis.
- Eighteen 0.7-m-deep monoliths came from one Ashley Dene sheep farm and were transferred to the outdoor field station at Lincoln University. Three monoliths received each of six combinations. The top 10 cm was remixed in all arms. New Vale lignite at 20 t/ha was crossed with no fertilizer, 400 kg N/ha equivalent as weathered Kaikōura biosolids or 200 kg N/ha as urea. The investigators repeatedly sampled each monolith.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T233836Z-ashley-dene-pasture-soil-and-new-vale-lignite
kind: record
repository: CultureBotAI/HabitatMech
title: New Zealand lignites, nitrogen sorption and leaching from pasture-soil lysimeters
started_at: '2026-12-18T23:36:07.674086Z'
finished_at: '2026-12-18T23:38:36.069871Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original methods, physicochemical table and figure
    panels. Checked treatment-specific plotted means, reported statistics and the
    denominator distinction between both drainage experiments. A separate reader verified
    the matched comparisons and the cumulative gas contrast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: New Vale lignite sorbed ammonium in a pH-dependent batch assay and reduced
  ammonium loss from biosolids–sand columns. In transported pasture-soil monoliths
  it reduced nitrate loss in unfertilized soil, with no detectable reduction within
  either fertilizer group. The urea-plus-lignite arm had higher cumulative nitrous
  oxide loss than the urea-only arm.
source:
  git_revision: 8371a02143c1fc33674dc1fd0a1c4da8bc6c587c
  state: git_commit
  inputs:
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/terrestrial/lignite.yaml
    sha256: 5bc07f6cb0e4bb3d977cd38a581bcbc3fc476ffa1db687794ba3a9e1da2652dd
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T051843Z-fengshuigou-lignite-moisture-and-shrinkage/review.yaml
    sha256: 4d56a383da4f5becf31c63748b06653e4299344f97189175b6b949d5e632ee33
    role: context
targets:
- target_id: ENVO:2000008
  label: lignite
  path: data/habitats/terrestrial/lignite.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
scope:
  description: ENVO lignite is a sedimentary rock. GOLD node 6466 has zero counted
    organisms in the frozen path inventory, and a separate inventory records one biosample.
    Paramashivam et al. examined powdered lignite from the New Vale, Charleston and
    Millerton open-cast mines. The receiving pasture soil was Lismore stony silt loam
    from Ashley Dene. Three determinations per source material, three laboratory columns
    per treatment and three outdoor monoliths per treatment represent different units.
    Only New Vale material entered the columns and soil experiment. Figure 5 expresses
    leached nitrate-N relative to total N in the upper soil and amendments. Chamber
    observations underpin the gas flux calculation. The gas campaign began in May
    2013, after the May 2012 soil amendments. Figure 8 gives different time units
    in its caption and axis.
  selection: ENVO lignite is a sedimentary rock. GOLD node 6466 has zero counted organisms
    in the frozen path inventory, and a separate inventory records one biosample.
    Paramashivam et al. examined powdered lignite from the New Vale, Charleston and
    Millerton open-cast mines. The receiving pasture soil was Lismore stony silt loam
    from Ashley Dene.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:2000008
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:2000008
  locator: Exact lignite owner and both earlier distinct experiments.
  summary: ENVO lignite is a sedimentary rock. GOLD node 6466 has zero counted organisms
    in the frozen path inventory, and a separate inventory records one biosample.
    Paramashivam et al. examined powdered lignite from the New Vale, Charleston and
    Millerton open-cast mines. The receiving pasture soil was Lismore stony silt loam
    from Ashley Dene.
  snapshot_sha256: 5bc07f6cb0e4bb3d977cd38a581bcbc3fc476ffa1db687794ba3a9e1da2652dd
  accessed_at: '2026-12-18T23:38:36.069871Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2015.11.075
  locator: Paramashivam et al. (2016), Table 1 and Figures 2–5, 7 and 8.
  summary: New Vale lignite sorbed ammonium in a pH-dependent batch assay and reduced
    ammonium loss from biosolids–sand columns. In transported pasture-soil monoliths
    it reduced nitrate loss in unfertilized soil, with no detectable reduction within
    either fertilizer group. The urea-plus-lignite arm had higher cumulative nitrous
    oxide loss than the urea-only arm. Eighteen 0.7-m-deep monoliths came from one
    Ashley Dene sheep farm and were transferred to the outdoor field station at Lincoln
    University. Three monoliths received each of six combinations. The top 10 cm was
    remixed in all arms. New Vale lignite at 20 t/ha was crossed with no fertilizer,
    400 kg N/ha equivalent as weathered Kaikōura biosolids or 200 kg N/ha as urea.
    The investigators repeatedly sampled each monolith.
  snapshot_sha256: e726420b52e0d27d499673db800865661a53999a72653c09b5d86428c401589f
  accessed_at: '2026-12-18T23:38:36.069871Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2015.11.075
  locator: Printed page 604, Figures 2–5. The six column series are separate from
    the outdoor monoliths.
  summary: Figures 3–4 report nitrogen leached as a percentage of total N applied.
    With 0, 1 and 2 g of lignite per 5 g biosolids, ammonium-N losses were approximately
    0.98%, 0.46% and 0.33% (distinct Fisher groups at 5%). Additions from 2 to 5 g
    shared one group. Nitrate-N means ranged approximately from 5% to 6% of applied
    N and all six shared one group. Figure 5A ends near 28% without amendment and
    22% with New Vale lignite (P < 0.05). The Results define the denominator as total
    nitrogen in the upper 10 cm of soil including amendments. Within the biosolids
    or urea arms, the matched lignite comparison was nonsignificant. The approximate
    final means were 25% and 26% for biosolids alone and with lignite, and about 15%
    for both urea arms. These are cumulative drainage losses, with three outdoor soil
    lysimeters per arm.
  snapshot_sha256: 7339ebcf11479d1cd854710fa760d735d456ed6a833265afd34d43a38b171cc8
  accessed_at: '2026-12-18T23:38:36.069871Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2015.11.075
  locator: Printed page 606, Figures 7–8.
  summary: The May 2013 chamber series followed three monoliths per arm for 28 days.
    Figure 8 separates urea alone (group B) from urea plus New Vale lignite (A), with
    about 90% more cumulative nitrous oxide in the latter. Biosolids with and without
    lignite shared BC. The axis expresses g N₂O–N/ha, while its caption also divides
    by day despite describing a cumulative quantity. The daily measurements are separate
    in Figure 7.
  snapshot_sha256: c20d93afd362c3713d080e2555dcbe7cec628ded41bf05f0169517be43142156
  accessed_at: '2026-12-18T23:38:36.069871Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261217T051843Z-fengshuigou-lignite-moisture-and-shrinkage/review.yaml
  locator: Fengshuigou drying study.
  summary: The earlier Chinese lignite moisture and shrinkage study remains a distinct
    physical comparison.
  snapshot_sha256: 4d56a383da4f5becf31c63748b06653e4299344f97189175b6b949d5e632ee33
  accessed_at: '2026-12-18T23:38:36.069871Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lignite.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ashley-dene-pasture-soil-and-new-vale-lignite/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ashley-dene-pasture-soil-and-new-vale-lignite/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ashley-dene-pasture-soil-and-new-vale-lignite/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000008
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: New Zealand lignites, nitrogen sorption and leaching from pasture-soil lysimeters
  outcome: supported
  summary: Section 2.3 identifies New Vale lignite from Southland and Charleston and
    Millerton lignites from the West Coast. These New Zealand specimens are independent
    examples of the lignite rock class. Table 1 gives New Vale, Charleston and Millerton
    cation exchange capacities of 43.6 ± 0.8, 14.7 ± 0.2 and 2.1 ± 0.3 cmol charge/kg,
    respectively (mean ± SE of three determinations). All three lignite means differed
    by Fisher’s test at 5%. Median pH in water was 4.5, 4.1 and 3.4. The receiving
    soil had 12.6 ± 0.2 cmol charge/kg and pH 6.3. Section 3 describes negligible
    ammonium sorption by the Charleston and Millerton materials under the tested conditions.
    New Vale Figure 2 means rose from about 50 mg ammonium/kg lignite near solution
    pH 4.1 to about 265 mg/kg near 6.7 (three replicates, SE). The batch assay found
    no nitrate sorption. The authors selected New Vale for the column comparison.
    Three replicate columns per treatment combined 5 g of biosolids with 0–5 g lignite
    and quartz sand to a common total dry mass of 30 g. This laboratory test used
    no pasture soil. Figures 3–4 report nitrogen leached as a percentage of total
    N applied. With 0, 1 and 2 g of lignite per 5 g biosolids, ammonium-N losses were
    approximately 0.98%, 0.46% and 0.33% (distinct Fisher groups at 5%). Additions
    from 2 to 5 g shared one group. Nitrate-N means ranged approximately from 5% to
    6% of applied N and all six shared one group. Section 2.6.1 identifies New Vale
    as the only lignite used in the soil-monolith trial. Six treatment arms compared
    adding lignite to unfertilized soil or to soil with separately assigned weathered
    biosolids or urea. Eighteen 0.7-m-deep monoliths came from one Ashley Dene sheep
    farm and were transferred to the outdoor field station at Lincoln University.
    Three monoliths received each of six combinations. The top 10 cm was remixed in
    all arms. New Vale lignite at 20 t/ha was crossed with no fertilizer, 400 kg N/ha
    equivalent as weathered Kaikōura biosolids or 200 kg N/ha as urea. The investigators
    repeatedly sampled each monolith. Figure 5A ends near 28% without amendment and
    22% with New Vale lignite (P < 0.05). The Results define the denominator as total
    nitrogen in the upper 10 cm of soil including amendments. Within the biosolids
    or urea arms, the matched lignite comparison was nonsignificant. The approximate
    final means were 25% and 26% for biosolids alone and with lignite, and about 15%
    for both urea arms. These are cumulative drainage losses, with three outdoor soil
    lysimeters per arm. The May 2013 chamber series followed three monoliths per arm
    for 28 days. Figure 8 separates urea alone (group B) from urea plus New Vale lignite
    (A), with about 90% more cumulative nitrous oxide in the latter. Biosolids with
    and without lignite shared BC. The axis expresses g N₂O–N/ha, while its caption
    also divides by day despite describing a cumulative quantity. The daily measurements
    are separate in Figure 7.
  target_ids:
  - ENVO:2000008
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: ashley-dene-pasture-soil-and-new-vale-lignite
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: No existing graph measures nitrogen loss from soil receiving New Vale lignite
  description: The current laboratory carbonaceous-material assay and the Fengshuigou
    shrinkage series have different materials and outcomes. The additional original
    study experimentally tested the effect of New Vale lignite on outdoor soil drainage.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add lignite-specific batch measurements, column effluent and pasture-soil
    lysimeter responses.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the two earlier graphs and events.
  - Identify the specific lignite and separate analytical, column and lysimeter replicate
    units.
  - Retain the fertilizer-conditioned null results and both figure denominator discrepancies.
  target_ids:
  - ENVO:2000008
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lignite.yaml
    role: Authoritative study graph
limitations:
- Three determinations per source material, three laboratory columns per treatment
  and three outdoor monoliths per treatment represent different units. Only New Vale
  material entered the columns and soil experiment. Figure 5 expresses leached nitrate-N
  relative to total N in the upper soil and amendments. Chamber observations underpin
  the gas flux calculation. The gas campaign began in May 2013, after the May 2012
  soil amendments. Figure 8 gives different time units in its caption and axis.
- Eighteen 0.7-m-deep monoliths came from one Ashley Dene sheep farm and were transferred
  to the outdoor field station at Lincoln University. Three monoliths received each
  of six combinations. The top 10 cm was remixed in all arms. New Vale lignite at
  20 t/ha was crossed with no fertilizer, 400 kg N/ha equivalent as weathered Kaikōura
  biosolids or 200 kg N/ha as urea. The investigators repeatedly sampled each monolith.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T051843Z-fengshuigou-lignite-moisture-and-shrinkage
  relationship: The earlier Chinese physical study and its preceding graph have independent
    experimental endpoints.
```
