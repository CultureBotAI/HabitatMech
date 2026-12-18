# Review measured nutrient responses in Ecuadorian montane forest organic soil

- Review: 20261218T095639Z-san-francisco-andean-forest-organic-soil-nutrients-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:49:32.271631Z
- Finished UTC: 2026-12-18T09:56:39.269457Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In upper organic soil from nitrogen-fertilized plots, estimated microbial biomass C was lower and respiration per unit of microbial biomass was higher. The combined nutrient treatment increased the phosphorus stock across the complete organic horizon.

## Scope And Provenance

Assess upper organic-soil microbial biomass, respiration normalized to biomass, full-horizon nitrogen stock and percolate nitrogen chemistry under field nutrient treatments.

Selection: Homeier et al. allocated ambient, N, P and N plus P treatments within four blocks at the San Francisco Reserve in southern Ecuador. The N-only treatment received 50 kg N/ha annually. For the May 2009 measurements, three samples of the upper organic layer from each plot were pooled. The sampled depth was 5 cm and the investigators removed the upper 1–2 cm of litter. Plot composites were the four replicates per arm.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3a0d7a688446d613549a0ae6dee22d74773c8122.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1683146938 | data/habitats/terrestrial/o_horizon_organic_layer.yaml | generated | tropical forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |

## Scientific And Domain Assessments

### Upper-soil and whole-horizon responses in the San Francisco Reserve

graph: concern. Targets: habitatmech:GOLD.1683146938.

In May 2009, microbial biomass C estimated from substrate-induced respiration averaged 5881 µg C/g dry soil in controls and 4699 with N alone. The P-alone and N-plus-P means were 6178 and 5991. Fig. 2a identifies the N-alone comparison with control as significant (P ≤ 0.05). Fig. 2b shows higher biomass-specific basal respiration with N alone than in controls (P ≤ 0.05). Oxygen consumption in unamended subsamples of the same organic soils was scaled to the estimated microbial biomass C. It represents a laboratory measurement on soil from the field treatments. For February 2008 to January 2009, Table S2 reports mean ammonium-to-nitrate ratios of 15.7, 11.0, 16.5 and 4.8 in the organic-layer percolate of control, N-alone, P-alone and N-plus-P plots. Three litter lysimeters beneath the organic layer fed a pooled sample per plot and collection. Fig. 2e marks no treatment difference from control at P ≤ 0.05. The corresponding combined-treatment comparison in the separately sampled mineral-soil solution was significant in Fig. 2f.

## Findings

### F1: The field nutrient study graph omits paired microbial responses and two measured chemical nulls

minor / open / confirmed; issue key: san-francisco-andean-forest-organic-soil-nutrients-and-respiration.

In upper organic soil from nitrogen-fertilized plots, estimated microbial biomass C was lower and respiration per unit of microbial biomass was higher. The combined nutrient treatment increased the phosphorus stock across the complete organic horizon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the upper organic-soil biomass and respiration contrasts, the N-stock and organic-drainage ratio nulls, and the N-only plot design.

- Keep the May dry-soil biomass estimate separate from respiration per unit of that biomass.
- Check complete organic-horizon stocks and drainage ratios against their own depth intervals and dates.
- Retain both existing stock-study edges and all three other studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1371/journal.pone.0047128; Study design and Methods for organic soil and drainage sampling | supports | Homeier et al. allocated ambient, N, P and N plus P treatments within four blocks at the San Francisco Reserve in southern Ecuador. The N-only treatment received 50 kg N/ha annually. For the May 2009 measurements, three samples of the upper organic layer from each plot were pooled. The sampled depth was 5 cm and the investigators removed the upper 1–2 cm of litter. Plot composites were the four replicates per arm. |
| E2 | https://doi.org/10.1371/journal.pone.0047128; Fig. 2a, b, e and f, responses relative to blocked controls | supports | In May 2009, microbial biomass C estimated from substrate-induced respiration averaged 5881 µg C/g dry soil in controls and 4699 with N alone. The P-alone and N-plus-P means were 6178 and 5991. Fig. 2a identifies the N-alone comparison with control as significant (P ≤ 0.05). Fig. 2b shows higher biomass-specific basal respiration with N alone than in controls (P ≤ 0.05). Oxygen consumption in unamended subsamples of the same organic soils was scaled to the estimated microbial biomass C. It represents a laboratory measurement on soil from the field treatments. For February 2008 to January 2009, Table S2 reports mean ammonium-to-nitrate ratios of 15.7, 11.0, 16.5 and 4.8 in the organic-layer percolate of control, N-alone, P-alone and N-plus-P plots. Three litter lysimeters beneath the organic layer fed a pooled sample per plot and collection. Fig. 2e marks no treatment difference from control at P ≤ 0.05. The corresponding combined-treatment comparison in the separately sampled mineral-soil solution was significant in Fig. 2f. |
| E3 | https://doi.org/10.1371/journal.pone.0047128; Figure 1a and b, complete organic-horizon stocks | supports | April 2009 mean full-organic-layer N stocks were 3.78, 3.45, 3.51 and 4.29 Mg N/ha in the same four arms. Five samples per plot supplied horizon material and separate samples supplied bulk density. Fig. 1a and the Results report no significant increase in the organic-layer N pool. |
| E4 | https://doi.org/10.1371/journal.pone.0047128.s003; Table S2, upper-soil biomass and respiration, plot ranges, organic-horizon N stocks and percolate ratios | supports | In May 2009, microbial biomass C estimated from substrate-induced respiration averaged 5881 µg C/g dry soil in controls and 4699 with N alone. The P-alone and N-plus-P means were 6178 and 5991. Fig. 2a identifies the N-alone comparison with control as significant (P ≤ 0.05). April 2009 mean full-organic-layer N stocks were 3.78, 3.45, 3.51 and 4.29 Mg N/ha in the same four arms. Five samples per plot supplied horizon material and separate samples supplied bulk density. Fig. 1a and the Results report no significant increase in the organic-layer N pool. For February 2008 to January 2009, Table S2 reports mean ammonium-to-nitrate ratios of 15.7, 11.0, 16.5 and 4.8 in the organic-layer percolate of control, N-alone, P-alone and N-plus-P plots. Three litter lysimeters beneath the organic layer fed a pooled sample per plot and collection. Fig. 2e marks no treatment difference from control at P ≤ 0.05. The corresponding combined-treatment comparison in the separately sampled mineral-soil solution was significant in Fig. 2f. |

## Limits And Additional Notes

- Four blocks in the same montane forest provided the independent treatment replication.
- Biomass C was inferred from a respiratory response. The biomass-specific oxygen comparison describes collected organic soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T095639Z-san-francisco-andean-forest-organic-soil-nutrients-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review measured nutrient responses in Ecuadorian montane forest organic soil
started_at: '2026-12-18T09:49:32.271631Z'
finished_at: '2026-12-18T09:56:39.269457Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The signed treatment contrasts in the publisher figures and
    the means and ranges in the original authors’ Table S2 were checked separately
    against the field sampling design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In upper organic soil from nitrogen-fertilized plots, estimated microbial
  biomass C was lower and respiration per unit of microbial biomass was higher. The
  combined nutrient treatment increased the phosphorus stock across the complete organic
  horizon.
source:
  git_revision: 3a0d7a688446d613549a0ae6dee22d74773c8122
  state: git_commit
  inputs:
  - path: curation/causal_graphs/o_horizon_organic_layer.yaml
    sha256: 77c36d416de4d5aebf2052e87160dede8e9149291c929ca4c0d308910e64891d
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
  - path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
    sha256: 82013d4b73024d78bf99c330b689041e4bed04ef1c5afccebc3072053573e76c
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
  - path: reviews/structured/20261218T083643Z-luquillo-forest-oi-litter-moisture-and-nitrogenase/review.yaml
    sha256: c43271b5940c50c41d97289d1b6551b18791cae2add665e38e3018f767ef9b47
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1683146938
  label: tropical forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
scope:
  description: Assess upper organic-soil microbial biomass, respiration normalized
    to biomass, full-horizon nitrogen stock and percolate nitrogen chemistry under
    field nutrient treatments.
  selection: Homeier et al. allocated ambient, N, P and N plus P treatments within
    four blocks at the San Francisco Reserve in southern Ecuador. The N-only treatment
    received 50 kg N/ha annually. For the May 2009 measurements, three samples of
    the upper organic layer from each plot were pooled. The sampled depth was 5 cm
    and the investigators removed the upper 1–2 cm of litter. Plot composites were
    the four replicates per arm.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1683146938
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128
  locator: Study design and Methods for organic soil and drainage sampling
  summary: Homeier et al. allocated ambient, N, P and N plus P treatments within four
    blocks at the San Francisco Reserve in southern Ecuador. The N-only treatment
    received 50 kg N/ha annually. For the May 2009 measurements, three samples of
    the upper organic layer from each plot were pooled. The sampled depth was 5 cm
    and the investigators removed the upper 1–2 cm of litter. Plot composites were
    the four replicates per arm.
  snapshot_sha256: 4de864732874eb1c2909e2909ba459564726fe4a701b91d8d28132365c862819
  accessed_at: '2026-12-18T09:56:39.269457Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128
  locator: Fig. 2a, b, e and f, responses relative to blocked controls
  summary: In May 2009, microbial biomass C estimated from substrate-induced respiration
    averaged 5881 µg C/g dry soil in controls and 4699 with N alone. The P-alone and
    N-plus-P means were 6178 and 5991. Fig. 2a identifies the N-alone comparison with
    control as significant (P ≤ 0.05). Fig. 2b shows higher biomass-specific basal
    respiration with N alone than in controls (P ≤ 0.05). Oxygen consumption in unamended
    subsamples of the same organic soils was scaled to the estimated microbial biomass
    C. It represents a laboratory measurement on soil from the field treatments. For
    February 2008 to January 2009, Table S2 reports mean ammonium-to-nitrate ratios
    of 15.7, 11.0, 16.5 and 4.8 in the organic-layer percolate of control, N-alone,
    P-alone and N-plus-P plots. Three litter lysimeters beneath the organic layer
    fed a pooled sample per plot and collection. Fig. 2e marks no treatment difference
    from control at P ≤ 0.05. The corresponding combined-treatment comparison in the
    separately sampled mineral-soil solution was significant in Fig. 2f.
  snapshot_sha256: 69cd643a37a6532dde1e5807c109db89836a55877ac12ed3f9203803efec5d8f
  accessed_at: '2026-12-18T09:56:39.269457Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128
  locator: Figure 1a and b, complete organic-horizon stocks
  summary: April 2009 mean full-organic-layer N stocks were 3.78, 3.45, 3.51 and 4.29
    Mg N/ha in the same four arms. Five samples per plot supplied horizon material
    and separate samples supplied bulk density. Fig. 1a and the Results report no
    significant increase in the organic-layer N pool.
  snapshot_sha256: 715651cdd755a5cd7256bb3a586132d27c8175c6c72a4f5ee540c455ed009e12
  accessed_at: '2026-12-18T09:56:39.269457Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128.s003
  locator: Table S2, upper-soil biomass and respiration, plot ranges, organic-horizon
    N stocks and percolate ratios
  summary: In May 2009, microbial biomass C estimated from substrate-induced respiration
    averaged 5881 µg C/g dry soil in controls and 4699 with N alone. The P-alone and
    N-plus-P means were 6178 and 5991. Fig. 2a identifies the N-alone comparison with
    control as significant (P ≤ 0.05). April 2009 mean full-organic-layer N stocks
    were 3.78, 3.45, 3.51 and 4.29 Mg N/ha in the same four arms. Five samples per
    plot supplied horizon material and separate samples supplied bulk density. Fig.
    1a and the Results report no significant increase in the organic-layer N pool.
    For February 2008 to January 2009, Table S2 reports mean ammonium-to-nitrate ratios
    of 15.7, 11.0, 16.5 and 4.8 in the organic-layer percolate of control, N-alone,
    P-alone and N-plus-P plots. Three litter lysimeters beneath the organic layer
    fed a pooled sample per plot and collection. Fig. 2e marks no treatment difference
    from control at P ≤ 0.05. The corresponding combined-treatment comparison in the
    separately sampled mineral-soil solution was significant in Fig. 2f.
  snapshot_sha256: c0b9363055e80df32648fa532f805ada8d5cae6bc9094b74d207debcd22a0e83
  accessed_at: '2026-12-18T09:56:39.269457Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-francisco-andean-forest-organic-soil-nutrients-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-francisco-andean-forest-organic-soil-nutrients-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-francisco-andean-forest-organic-soil-nutrients-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Upper-soil and whole-horizon responses in the San Francisco Reserve
  outcome: concern
  summary: In May 2009, microbial biomass C estimated from substrate-induced respiration
    averaged 5881 µg C/g dry soil in controls and 4699 with N alone. The P-alone and
    N-plus-P means were 6178 and 5991. Fig. 2a identifies the N-alone comparison with
    control as significant (P ≤ 0.05). Fig. 2b shows higher biomass-specific basal
    respiration with N alone than in controls (P ≤ 0.05). Oxygen consumption in unamended
    subsamples of the same organic soils was scaled to the estimated microbial biomass
    C. It represents a laboratory measurement on soil from the field treatments. For
    February 2008 to January 2009, Table S2 reports mean ammonium-to-nitrate ratios
    of 15.7, 11.0, 16.5 and 4.8 in the organic-layer percolate of control, N-alone,
    P-alone and N-plus-P plots. Three litter lysimeters beneath the organic layer
    fed a pooled sample per plot and collection. Fig. 2e marks no treatment difference
    from control at P ≤ 0.05. The corresponding combined-treatment comparison in the
    separately sampled mineral-soil solution was significant in Fig. 2f.
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: san-francisco-andean-forest-organic-soil-nutrients-and-respiration
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The field nutrient study graph omits paired microbial responses and two measured
    chemical nulls
  description: In upper organic soil from nitrogen-fertilized plots, estimated microbial
    biomass C was lower and respiration per unit of microbial biomass was higher.
    The combined nutrient treatment increased the phosphorus stock across the complete
    organic horizon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the upper organic-soil biomass and respiration contrasts, the N-stock
    and organic-drainage ratio nulls, and the N-only plot design.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the May dry-soil biomass estimate separate from respiration per unit of that
    biomass.
  - Check complete organic-horizon stocks and drainage ratios against their own depth
    intervals and dates.
  - Retain both existing stock-study edges and all three other studies.
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
limitations:
- Four blocks in the same montane forest provided the independent treatment replication.
- Biomass C was inferred from a respiratory response. The biomass-specific oxygen
  comparison describes collected organic soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T083643Z-luquillo-forest-oi-litter-moisture-and-nitrogenase
  relationship: Retains the Luquillo and other tropical forest-floor studies while
    extending an earlier Andean field comparison.
```
