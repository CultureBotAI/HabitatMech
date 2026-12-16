# Root-endosphere field evidence across hosts and managed treatments

- Review: 20261216T113051Z-root-endosphere-plant-stress-revision
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T11:29:22.770272Z
- Finished UTC: 2026-12-16T11:30:51.711155Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Hu et al. (2023) compared six twice-weekly irrigation rates in the randomized Raleigh field trial, with three plots per rate and two cores pooled per plot. The published root profiles separated the zero and 40% groups from those at 60% replacement or above. Actinobacteria comprised about 50% and 34% of root bacterial markers under zero and full replacement, respectively. The prediction of Cu/Zn SOD1 representation used PICRUSt2. UniProtKB:O51917 identifies an Fe-Zn SodF1 from another organism, which does not identify that inferred target. The rice study compared root bacterial communities and DNA markers at jointing. Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid rice. The ENA project gives twelve distinct root sample accessions at Yangzhou in 2019. It does not establish a one-to-one correspondence with independent experimental plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while japonica had more relative nifH DNA than hybrid rice under traditional fertilization.

## Scope And Provenance

Check each legacy relationship and its references, the external protein identities and the separate sorghum study.

Selection: Two GOLD nodes share the path Host-associated &gt; Plants &gt; Roots &gt; Endosphere and report 69 ORGANISM assertions. These counts supply provenance for the habitat. The four study populations are independent field exemplars.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 32d1f53503bcdf6619ee7e5560af3446b51027a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0c4ac629 | data/habitats/host_associated/endosphere__005f8afe.yaml | generated | root endosphere |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.af0c4ac629 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.af0c4ac629 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.af0c4ac629 | The native validation passed. |

## Scientific And Domain Assessments

### Root bacterial marker profiles, DNA abundance and limits of functional inference

evidence: supported. Targets: habitatmech:GOLD.af0c4ac629.

Zhang et al. (2020) observed lower bacterial marker diversity in Alhagi sparsifolia root tissue than in rhizosphere soil. Their separate greenhouse experiment used wheat and a single isolate. Its plant response and the isolate genome cannot establish which genes were expressed by the field community or caused the observed greenhouse response. Pang et al. used four randomized blocks with monocropping and intercropping plots. Sugarcane roots in the intercropping system had a higher relative share of Proteobacteria than those in monoculture. The two cropping systems also differed in spacing and nutrient management. The reported soil richness responses and root nifH profiling do not establish root nitrogen-fixation rates. The four studies do not identify a shared functional consortium, quantify expression of a common gene suite in field roots, or establish mediation of plant stress tolerance. The three retained family-member accession records are external illustrations of two rice DNA markers. No field-root sample identified one of those proteins. The unrelated Hardoim identifier in the owner’s prior decision notes is outside this graph revision.

## Findings

### F1: Root endosphere functional and stress claims join incompatible experiments

major / open / confirmed; issue key: root-endosphere-plant-stress-revision.

The four retained primary studies measure different hosts, contrasts and endpoints. The old graph combined those into one putative guild and an expressed enzyme suite with a host-level outcome. It also directed water and nitrogen stress from the root interior itself. The independently curated sorghum drought and rewatering graph has a different study design and remains in place.

## Recommended Actions And Acceptance Checks

### ACT1

Replace the four legacy connections with six host-specific field relationships and correct the external protein-family evidence.

- Verify the compared compartments, hosts, treatment assignment, composition and DNA endpoints source by source.
- Verify all retained protein metadata, the selected unassigned SodF1 example, and preservation of the sorghum graph, prior events and native membership.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/endosphere__005f8afe.yaml; First of two graphs, four connections and four enzyme-family examples. | supports | The four retained primary studies measure different hosts, contrasts and endpoints. The old graph combined those into one putative guild and an expressed enzyme suite with a host-level outcome. It also directed water and nitrogen stress from the root interior itself. The independently curated sorghum drought and rewatering graph has a different study design and remains in place. |
| E2 | reviews/structured/20261215T162041Z-sorghum-root-endosphere-field-drought/review.yaml; Separate sorghum field drought and rewatering evidence. | supports | The four retained primary studies measure different hosts, contrasts and endpoints. The old graph combined those into one putative guild and an expressed enzyme suite with a host-level outcome. It also directed water and nitrogen stress from the root interior itself. The independently curated sorghum drought and rewatering graph has a different study design and remains in place. |
| E3 | PMID:32220847; Results on alpha diversity, Figure 1, Table S2, and separate wheat Figure 2. | supports | Zhang et al. (2020) observed lower bacterial marker diversity in Alhagi sparsifolia root tissue than in rhizosphere soil. Their separate greenhouse experiment used wheat and a single isolate. Its plant response and the isolate genome cannot establish which genes were expressed by the field community or caused the observed greenhouse response. |
| E4 | PMID:36977576; DOI 10.1093/femsec/fiad036, original Results, Figures 2B–4, Table 2. The snapshot preserves primary abstract metadata; original figures and text were read at the publisher. | supports | Hu et al. (2023) compared six twice-weekly irrigation rates in the randomized Raleigh field trial, with three plots per rate and two cores pooled per plot. The published root profiles separated the zero and 40% groups from those at 60% replacement or above. Actinobacteria comprised about 50% and 34% of root bacterial markers under zero and full replacement, respectively. The prediction of Cu/Zn SOD1 representation used PICRUSt2. UniProtKB:O51917 identifies an Fe-Zn SodF1 from another organism, which does not identify that inferred target. |
| E5 | PMID:36416970; Published Figure 2, two within-cultivar comparisons. | supports | The rice study compared root bacterial communities and DNA markers at jointing. Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid rice. The ENA project gives twelve distinct root sample accessions at Yangzhou in 2019. It does not establish a one-to-one correspondence with independent experimental plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while japonica had more relative nifH DNA than hybrid rice under traditional fertilization. |
| E6 | DOI:10.1007/s00203-022-03334-6; Publisher article, abstract on within-root marker abundance. | supports | The rice study compared root bacterial communities and DNA markers at jointing. Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid rice. The ENA project gives twelve distinct root sample accessions at Yangzhou in 2019. It does not establish a one-to-one correspondence with independent experimental plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while japonica had more relative nifH DNA than hybrid rice under traditional fertilization. |
| E7 | https://www.ebi.ac.uk/ena/browser/view/PRJNA757946; Deposited sample aliases, cultivar, nitrogen, country and year. | supports | The rice study compared root bacterial communities and DNA markers at jointing. Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid rice. The ENA project gives twelve distinct root sample accessions at Yangzhou in 2019. It does not establish a one-to-one correspondence with independent experimental plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while japonica had more relative nifH DNA than hybrid rice under traditional fertilization. |
| E8 | PMID:35250913; Field Methods and Results for Figure 3C. | supports | Pang et al. used four randomized blocks with monocropping and intercropping plots. Sugarcane roots in the intercropping system had a higher relative share of Proteobacteria than those in monoculture. The two cropping systems also differed in spacing and nutrient management. The reported soil richness responses and root nifH profiling do not establish root nitrogen-fixation rates. |
| E9 | https://rest.uniprot.org/uniprotkb/Q51813.json; UniProtKB recommended name, entry name, taxon, gene and length. | supports | External protein family identity. The reference organism is separately identified in the database. |
| E10 | https://rest.uniprot.org/uniprotkb/B2TBV3.json; UniProtKB recommended name, entry name, taxon, gene and length. | supports | External protein family identity. The reference organism is separately identified in the database. |
| E11 | https://rest.uniprot.org/uniprotkb/P06117.json; UniProtKB recommended name, entry name, taxon, gene and length. | supports | External protein family identity. The reference organism is separately identified in the database. |
| E12 | https://rest.uniprot.org/uniprotkb/O51917.json; UniProtKB recommended name, entry name, taxon, gene and length. | supports | External protein family identity. O51917 identifies an Fe-Zn SodF1 from another organism, which does not identify that inferred target. |

## Limits And Additional Notes

- The four studies do not identify a shared functional consortium, quantify expression of a common gene suite in field roots, or establish mediation of plant stress tolerance. The three retained family-member accession records are external illustrations of two rice DNA markers. No field-root sample identified one of those proteins. The unrelated Hardoim identifier in the owner’s prior decision notes is outside this graph revision.
- The inspected public rice figure and sample metadata do not specify independent plot replication. The within-cultivar statistics provide no cultivar-by-treatment test.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T113051Z-root-endosphere-plant-stress-revision
kind: record
repository: CultureBotAI/HabitatMech
title: Root-endosphere field evidence across hosts and managed treatments
started_at: '2026-12-16T11:29:22.770272Z'
finished_at: '2026-12-16T11:30:51.711155Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original publications, the published
    rice figure, ENA sample metadata and sequence-free UniProtKB fields. Independent
    readers separately checked the rice figure and irrigation trial.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Hu et al. (2023) compared six twice-weekly irrigation rates in the randomized
  Raleigh field trial, with three plots per rate and two cores pooled per plot. The
  published root profiles separated the zero and 40% groups from those at 60% replacement
  or above. Actinobacteria comprised about 50% and 34% of root bacterial markers under
  zero and full replacement, respectively. The prediction of Cu/Zn SOD1 representation
  used PICRUSt2. UniProtKB:O51917 identifies an Fe-Zn SodF1 from another organism,
  which does not identify that inferred target. The rice study compared root bacterial
  communities and DNA markers at jointing. Within-cultivar PERMANOVA F values were
  54.81 and 28.42 for japonica and hybrid rice. The ENA project gives twelve distinct
  root sample accessions at Yangzhou in 2019. It does not establish a one-to-one correspondence
  with independent experimental plots. Relative acdS DNA increased with reduced nitrogen
  in hybrid rice, while japonica had more relative nifH DNA than hybrid rice under
  traditional fertilization.
source:
  git_revision: 32d1f53503bcdf6619ee7e5560af3446b51027a6
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/endosphere__005f8afe.yaml
    sha256: 743e6f338e295cd05d6e0788b405fb531160a685e4b0f2f5a05eb31c7920d8c9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261101T061223Z-endosphere__005f8afe-record/review.yaml
    sha256: 56da00108e3ed7c8a763e731b98ae1f832bc25ff7739087082082918cac8747a
    role: context
  - path: reviews/structured/20261215T162041Z-sorghum-root-endosphere-field-drought/review.yaml
    sha256: 63bc762e632edd5a80bcea75074c43d728a45836224e6f2eed40391f9acc8d7a
    role: context
targets:
- target_id: habitatmech:GOLD.af0c4ac629
  label: root endosphere
  path: data/habitats/host_associated/endosphere__005f8afe.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere__005f8afe.yaml
    role: Authoritative study graph
scope:
  description: Check each legacy relationship and its references, the external protein
    identities and the separate sorghum study.
  selection: Two GOLD nodes share the path Host-associated > Plants > Roots > Endosphere
    and report 69 ORGANISM assertions. These counts supply provenance for the habitat.
    The four study populations are independent field exemplars.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0c4ac629
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/endosphere__005f8afe.yaml
  locator: First of two graphs, four connections and four enzyme-family examples.
  summary: The four retained primary studies measure different hosts, contrasts and
    endpoints. The old graph combined those into one putative guild and an expressed
    enzyme suite with a host-level outcome. It also directed water and nitrogen stress
    from the root interior itself. The independently curated sorghum drought and rewatering
    graph has a different study design and remains in place.
  snapshot_sha256: 08247bb63cfc21cc0b385afb2475c45eb5719d619e5ef81412d637dd7de90562
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261215T162041Z-sorghum-root-endosphere-field-drought/review.yaml
  locator: Separate sorghum field drought and rewatering evidence.
  summary: The four retained primary studies measure different hosts, contrasts and
    endpoints. The old graph combined those into one putative guild and an expressed
    enzyme suite with a host-level outcome. It also directed water and nitrogen stress
    from the root interior itself. The independently curated sorghum drought and rewatering
    graph has a different study design and remains in place.
  snapshot_sha256: 63bc762e632edd5a80bcea75074c43d728a45836224e6f2eed40391f9acc8d7a
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:32220847
  locator: Results on alpha diversity, Figure 1, Table S2, and separate wheat Figure
    2.
  summary: Zhang et al. (2020) observed lower bacterial marker diversity in Alhagi
    sparsifolia root tissue than in rhizosphere soil. Their separate greenhouse experiment
    used wheat and a single isolate. Its plant response and the isolate genome cannot
    establish which genes were expressed by the field community or caused the observed
    greenhouse response.
  snapshot_sha256: f739a406d7c9b2fc216a9f340861572ba2d3970171b0deca87bcf8fd87247a4a
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:36977576
  locator: DOI 10.1093/femsec/fiad036, original Results, Figures 2B–4, Table 2. The
    snapshot preserves primary abstract metadata; original figures and text were read
    at the publisher.
  summary: Hu et al. (2023) compared six twice-weekly irrigation rates in the randomized
    Raleigh field trial, with three plots per rate and two cores pooled per plot.
    The published root profiles separated the zero and 40% groups from those at 60%
    replacement or above. Actinobacteria comprised about 50% and 34% of root bacterial
    markers under zero and full replacement, respectively. The prediction of Cu/Zn
    SOD1 representation used PICRUSt2. UniProtKB:O51917 identifies an Fe-Zn SodF1
    from another organism, which does not identify that inferred target.
  snapshot_sha256: e3f9a6e72b5113447c4936c7c99860b829ad0a32e720ba35136717168418863c
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:36416970
  locator: Published Figure 2, two within-cultivar comparisons.
  summary: The rice study compared root bacterial communities and DNA markers at jointing.
    Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid
    rice. The ENA project gives twelve distinct root sample accessions at Yangzhou
    in 2019. It does not establish a one-to-one correspondence with independent experimental
    plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while
    japonica had more relative nifH DNA than hybrid rice under traditional fertilization.
  snapshot_sha256: 180389bb77a33ceb51549fc60f26897ad08f1dca5b21cf599480d0ac46962fb0
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1007/s00203-022-03334-6
  locator: Publisher article, abstract on within-root marker abundance.
  summary: The rice study compared root bacterial communities and DNA markers at jointing.
    Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid
    rice. The ENA project gives twelve distinct root sample accessions at Yangzhou
    in 2019. It does not establish a one-to-one correspondence with independent experimental
    plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while
    japonica had more relative nifH DNA than hybrid rice under traditional fertilization.
  snapshot_sha256: 0d2319db4fb367fc2869249ab3b0a9c8ced58bac2ece23d1f466191cd5a53005
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E7
  kind: database
  reference: https://www.ebi.ac.uk/ena/browser/view/PRJNA757946
  locator: Deposited sample aliases, cultivar, nitrogen, country and year.
  summary: The rice study compared root bacterial communities and DNA markers at jointing.
    Within-cultivar PERMANOVA F values were 54.81 and 28.42 for japonica and hybrid
    rice. The ENA project gives twelve distinct root sample accessions at Yangzhou
    in 2019. It does not establish a one-to-one correspondence with independent experimental
    plots. Relative acdS DNA increased with reduced nitrogen in hybrid rice, while
    japonica had more relative nifH DNA than hybrid rice under traditional fertilization.
  snapshot_sha256: bb51742c4e182ecac69737fd89455198c33ec5ca440298389384ff1e98e8f58a
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: PMID:35250913
  locator: Field Methods and Results for Figure 3C.
  summary: Pang et al. used four randomized blocks with monocropping and intercropping
    plots. Sugarcane roots in the intercropping system had a higher relative share
    of Proteobacteria than those in monoculture. The two cropping systems also differed
    in spacing and nutrient management. The reported soil richness responses and root
    nifH profiling do not establish root nitrogen-fixation rates.
  snapshot_sha256: 5d68817ef31d646324dff05b62bedce7d8ff479394b8e06fb9472c755c587064
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E9
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q51813.json
  locator: UniProtKB recommended name, entry name, taxon, gene and length.
  summary: External protein family identity. The reference organism is separately
    identified in the database.
  snapshot_sha256: 8b731613c0694f3499280c10916301ac76840d7ca46e9d2c34498905e12a2a80
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E10
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/B2TBV3.json
  locator: UniProtKB recommended name, entry name, taxon, gene and length.
  summary: External protein family identity. The reference organism is separately
    identified in the database.
  snapshot_sha256: 152bb5bf9734bdaf4726d37db90685db8c80084d3428483283011151f35f9c12
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E11
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P06117.json
  locator: UniProtKB recommended name, entry name, taxon, gene and length.
  summary: External protein family identity. The reference organism is separately
    identified in the database.
  snapshot_sha256: 1ec02474c8858d7f957ed051a3a8e76b12f15a11f6f15cc663b59d46210e486a
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
- evidence_id: E12
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/O51917.json
  locator: UniProtKB recommended name, entry name, taxon, gene and length.
  summary: External protein family identity. O51917 identifies an Fe-Zn SodF1 from
    another organism, which does not identify that inferred target.
  snapshot_sha256: 9e75db75340ae0738ca34797faff6eab5f1bcdcf249fa5c0f466bbebfeaee5f3
  accessed_at: '2026-12-16T11:30:51.711155Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/endosphere__005f8afe.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/root-endosphere-plant-stress-revision/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/root-endosphere-plant-stress-revision/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/root-endosphere-plant-stress-revision/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Root bacterial marker profiles, DNA abundance and limits of functional inference
  outcome: supported
  summary: Zhang et al. (2020) observed lower bacterial marker diversity in Alhagi
    sparsifolia root tissue than in rhizosphere soil. Their separate greenhouse experiment
    used wheat and a single isolate. Its plant response and the isolate genome cannot
    establish which genes were expressed by the field community or caused the observed
    greenhouse response. Pang et al. used four randomized blocks with monocropping
    and intercropping plots. Sugarcane roots in the intercropping system had a higher
    relative share of Proteobacteria than those in monoculture. The two cropping systems
    also differed in spacing and nutrient management. The reported soil richness responses
    and root nifH profiling do not establish root nitrogen-fixation rates. The four
    studies do not identify a shared functional consortium, quantify expression of
    a common gene suite in field roots, or establish mediation of plant stress tolerance.
    The three retained family-member accession records are external illustrations
    of two rice DNA markers. No field-root sample identified one of those proteins.
    The unrelated Hardoim identifier in the owner’s prior decision notes is outside
    this graph revision.
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
  - E11
  - E12
findings:
- finding_id: F1
  issue_key: root-endosphere-plant-stress-revision
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Root endosphere functional and stress claims join incompatible experiments
  description: The four retained primary studies measure different hosts, contrasts
    and endpoints. The old graph combined those into one putative guild and an expressed
    enzyme suite with a host-level outcome. It also directed water and nitrogen stress
    from the root interior itself. The independently curated sorghum drought and rewatering
    graph has a different study design and remains in place.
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
  - E8
  - E9
  - E10
  - E11
  - E12
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere__005f8afe.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Replace the four legacy connections with six host-specific field relationships
    and correct the external protein-family evidence.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the compared compartments, hosts, treatment assignment, composition and
    DNA endpoints source by source.
  - Verify all retained protein metadata, the selected unassigned SodF1 example, and
    preservation of the sorghum graph, prior events and native membership.
  target_ids:
  - habitatmech:GOLD.af0c4ac629
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/endosphere__005f8afe.yaml
    role: Authoritative study graph
limitations:
- The four studies do not identify a shared functional consortium, quantify expression
  of a common gene suite in field roots, or establish mediation of plant stress tolerance.
  The three retained family-member accession records are external illustrations of
  two rice DNA markers. No field-root sample identified one of those proteins. The
  unrelated Hardoim identifier in the owner’s prior decision notes is outside this
  graph revision.
- The inspected public rice figure and sample metadata do not specify independent
  plot replication. The within-cultivar statistics provide no cultivar-by-treatment
  test.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T162041Z-sorghum-root-endosphere-field-drought
  relationship: The reviewed record already includes an independent field study of
    sorghum. Its evidence and history fall outside the legacy graph correction.
```
