# Nature reserve meadow soil: two bounded low-nitrogen responses

- Review: 20261211T174309Z-reserve-meadow-soil-low-n-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T17:40:56.496505Z
- Finished UTC: 2026-12-11T17:43:09Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One randomized field experiment supports separate low-nitrogen effects on soil CO2 efflux and an operational dehydrogenase assay. The graph preserves the protected wetland-edge meadow-soil example and does not connect the two outcomes through an untested mediator.

## Scope And Provenance

Whole maintained record, parent record and exact native inputs; original Methods, selected Results, Table 1, Figures 2 and 3B; all candidate components and complete generated projection.

Selection: One nature-reserve-meadow-soil owner outside the frozen thirty-owner application.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c2022a596f | data/habitats/terrestrial/meadow__e0d5e5ec.yaml | generated | nature reserve meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | habitatmech:GOLD.c2022a596f | Terminal exit 0; log SHA256 b5a6377107d7fe7a7d94f576cac93284e694fddff76d4a29a7bcbe304a4b47df |
| baseline-strict | passed | True | habitatmech:GOLD.c2022a596f | Terminal exit 0; log SHA256 f7b0f0b9c5f3bc3c265a6f5eb6dcba72075f608bd83b02dec9a6a0b6c2326629 |
| Complete concept and document conservation | passed | True | habitatmech:GOLD.c2022a596f | Only the target graph changes; all 3218 other complete concepts remain identical. |
| Actual application gates | skipped | True | habitatmech:GOLD.c2022a596f | Private preparation has no actual graph event, session history, forced canary or maintained application; final applied gates remain pending. |

## Scientific And Domain Assessments

### Protected meadow-soil material and its field instance

identity: supported. Targets: habitatmech:GOLD.c2022a596f.

The primary source explicitly identifies meadow soil within Honghe National Nature Reserve. This supports one reserve-meadow-soil instance while retaining the two broader native parents. It does not establish the more specific freshwater-marsh to upland transition identity.

### Parallel measured treatment responses

graph: supported. Targets: habitatmech:GOLD.c2022a596f.

Annual 4 g N per square metre addition increased the measured soil-respiration means and the September 2011 DHA endpoint. Three plots per arm are the experimental units. Neither soil DHA nor root biomass is established as a mediator of the other endpoint; no taxon, gene, enzyme sequence or microbial biomass change is assigned.

### Original source and complete conservation

provenance: supported. Targets: habitatmech:GOLD.c2022a596f.

The validated twelve-page publisher PDF retains its title, DOI and CC-BY copyright statement. The complete private proof changes only the target graph field, preserving source observations and all unrelated concepts.

## Findings

### F1: Nature reserve meadow soil lacks the supported low-nitrogen response graph

minor / open / confirmed; issue key: reserve-meadow-soil-low-n-response-graph-gap.

Add the two measured responses with dose, plot replication, time interval and assay limitations retained.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the scoped reserve-meadow-soil graph on the actual later base.

- Preserve source-defined identity, both broader parents and exact source attestations.
- Append an actual graph event and append-only session history.
- Inspect a forced canary preserving plot replication, dose, time and field-treatment/laboratory-endpoint distinctions.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Whole target, parent record and exact source rows | supports | The owner is meadow soil within a designated reserve, with meadow-soil and nature-reserve-soil parents. One GOLD node has zero ORGANISM assertions, omitted from the generated attestation. Exact path searches of the complete inspected BioSample, study and triad tables found no rows. Source material and reserve area remain distinct identities. |
| E2 | https://doi.org/10.1371/journal.pone.0211456; Original Methods pages 2-3 | supports | The source identifies meadow soil at Honghe National Nature Reserve and establishes nine rarely flooded wetland-edge plots. Random allocation gave three plots per treatment. Annual May ammonium-nitrate application supplied 4 or 8 g N per square metre, with equal water supplied to controls. Five collars per plot are subsamples. |
| E3 | https://doi.org/10.1371/journal.pone.0211456; Original Results page 4, Table 1 and visually inspected Figure 2 on page 6 | supports | Low-N increased growing-season mean soil CO2 efflux in all three measured years. Morning collar measurements did not partition root and microbial respiration or directly integrate annual flux. The higher dose had a different temporal response, including a nonsignificant 2010 decrease. |
| E4 | https://doi.org/10.1371/journal.pone.0211456; Original Methods page 3, Results page 5 and visually inspected Figure 3B on page 7 | supports | September 2011 soil from 0-10 cm underwent a TTC-to-TPF reduction assay at 37 degrees C for 24 hours. Low-N increased the reported dehydrogenase assay endpoint by 40%, with a distinct significance group from control. High-N did not show a significant decrease at the conventional 0.05 threshold. |
| E5 | src/habitatmech/seed.py; Complete private concept and document comparison | supports | Only the target causal_graphs changes. All 3218 other complete concepts and every non-graph target field remain identical. Candidate schema, baseline strict validation and closed-schema projection pass. |

## Limits And Additional Notes

- Private preparation outside the frozen thirty-owner application; no maintained application or completion credit.
- Same-agent scientific assessment, not independent peer review or raw-data reanalysis.
- One protected wetland-edge site; the paper calls its soil type meadow soil. Applicability is confined to that described material, not all nature-reserve meadows or a mapped marsh-upland boundary.
- The CO2 measurements include unpartitioned root and microbial contributions and morning growing-season observations; they do not directly measure annual losses.
- The soil DHA endpoint is an operational TTC reduction assay, not an identified enzyme sequence, microbial biomass measurement or experimentally demonstrated mediator of field respiration.
- The high-dose response differs over years. Its 2010 respiration decline and 2011 DHA decline were not significant at 0.05 and are not positive causal claims.
- The source Results say soil water content increased under nitrogen whereas Table 1 lists lower treatment means. No water-content effect or moisture mediation is represented; the disagreement is retained rather than resolved by assumption.
- Catalog queries returned no entries; get failed generically. The original public CC-BY PDF was acquired and validated. First ingestion failed because the pinned CLI prohibits query-bearing source URLs before import; a retry uses the canonical DOI while preserving the exact download URL privately. The corrected ingestion exited 2: the persisted object was rehashed and is durable locally, with Drive publication pending.
- The native definition PMID38919497/DOI10.3389/fmicb.2024.1404848 was identity-checked through PubMed metadata/abstract, not treated as causal evidence. Its full text was not inspected here.
- Ignored-inclusive exact-owner structured-review search found no target assessment. The related nature-reserve-soil draft concerns the broader parent and a different forest experiment.
- Baseline full QC failed a TSV representation assertion; the exact repair and focused regressions passed. Full applied QC remains pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T174309Z-reserve-meadow-soil-low-n-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Nature reserve meadow soil: two bounded low-nitrogen responses'
started_at: '2026-12-11T17:40:56.496505Z'
finished_at: '2026-12-11T17:43:09Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: One randomized field experiment supports separate low-nitrogen effects on
  soil CO2 efflux and an operational dehydrogenase assay. The graph preserves the
  protected wetland-edge meadow-soil example and does not connect the two outcomes
  through an untested mediator.
source:
  git_revision: 89e2cbdf4ad1789abda021829c3783c9aa8c7b18
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 874b9e5a42f6760873d80d63306096e9930f10e79d5be3b4b0bba6ed2a7c80c8
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: f98d0a43e4cd619733496ab6e8078402a3a69861597a5baf39202bef3e9d103b
    role: target
  - path: data/habitats/terrestrial/nature_reserve_soil.yaml
    sha256: 9242e93da086737346626bb99f9e3a9cdb8ca2cb7188849ebf128d7636ff285f
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.c2022a596f
  path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  label: nature reserve meadow soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native authoritative input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Native causal overlay to create
scope:
  description: Whole maintained record, parent record and exact native inputs; original
    Methods, selected Results, Table 1, Figures 2 and 3B; all candidate components
    and complete generated projection.
  selection: One nature-reserve-meadow-soil owner outside the frozen thirty-owner
    application.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c2022a596f
  exclusions:
  - target: Marsh-upland transition soil and a complete nitrogen-response pathway
    reason: Wetland-edge location alone does not establish the narrower transition
      boundary. Only the selected low-dose manipulated contrast is graphed; soil respiration
      is not partitioned.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Whole target, parent record and exact source rows
  summary: The owner is meadow soil within a designated reserve, with meadow-soil
    and nature-reserve-soil parents. One GOLD node has zero ORGANISM assertions, omitted
    from the generated attestation. Exact path searches of the complete inspected
    BioSample, study and triad tables found no rows. Source material and reserve area
    remain distinct identities.
  accessed_at: '2026-12-11T17:43:09Z'
  support: supports
  snapshot_sha256: fdc63632507e40b328e2f782eb0c7383e64185540d17f6c8b2954e0f3e16f086
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Original Methods pages 2-3
  summary: The source identifies meadow soil at Honghe National Nature Reserve and
    establishes nine rarely flooded wetland-edge plots. Random allocation gave three
    plots per treatment. Annual May ammonium-nitrate application supplied 4 or 8 g
    N per square metre, with equal water supplied to controls. Five collars per plot
    are subsamples.
  accessed_at: '2026-12-11T17:43:09Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Original Results page 4, Table 1 and visually inspected Figure 2 on page
    6
  summary: Low-N increased growing-season mean soil CO2 efflux in all three measured
    years. Morning collar measurements did not partition root and microbial respiration
    or directly integrate annual flux. The higher dose had a different temporal response,
    including a nonsignificant 2010 decrease.
  accessed_at: '2026-12-11T17:43:09Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0211456
  locator: Original Methods page 3, Results page 5 and visually inspected Figure 3B
    on page 7
  summary: September 2011 soil from 0-10 cm underwent a TTC-to-TPF reduction assay
    at 37 degrees C for 24 hours. Low-N increased the reported dehydrogenase assay
    endpoint by 40%, with a distinct significance group from control. High-N did not
    show a significant decrease at the conventional 0.05 threshold.
  accessed_at: '2026-12-11T17:43:09Z'
  support: supports
  snapshot_sha256: 540344478c202df70d4cbf88aa3f3defc49d4ea76823bf4911eb22012533164b
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept and document comparison
  summary: Only the target causal_graphs changes. All 3218 other complete concepts
    and every non-graph target field remain identical. Candidate schema, baseline
    strict validation and closed-schema projection pass.
  accessed_at: '2026-12-11T17:43:09Z'
  support: supports
  snapshot_sha256: 43fb096a7abb7060f3efce64c24e882e0624bbb88a74688b7382f8f5dcc72b00
findings:
- finding_id: F1
  issue_key: reserve-meadow-soil-low-n-response-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Nature reserve meadow soil lacks the supported low-nitrogen response graph
  description: Add the two measured responses with dose, plot replication, time interval
    and assay limitations retained.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; not a schema
    or identity defect.
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/reserve-meadow-soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: Terminal exit 0; log SHA256 b5a6377107d7fe7a7d94f576cac93284e694fddff76d4a29a7bcbe304a4b47df
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: Terminal exit 0; log SHA256 f7b0f0b9c5f3bc3c265a6f5eb6dcba72075f608bd83b02dec9a6a0b6c2326629
- check_id: C3
  name: Complete concept and document conservation
  command: uv run python .temp/soil-causal-20261210/prove_reserve_meadow_soil.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: Only the target graph changes; all 3218 other complete concepts remain
    identical.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: Private preparation has no actual graph event, session history, forced
    canary or maintained application; final applied gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Protected meadow-soil material and its field instance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E1
  - E2
  summary: The primary source explicitly identifies meadow soil within Honghe National
    Nature Reserve. This supports one reserve-meadow-soil instance while retaining
    the two broader native parents. It does not establish the more specific freshwater-marsh
    to upland transition identity.
- assessment_id: A2
  area: graph
  topic: Parallel measured treatment responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Annual 4 g N per square metre addition increased the measured soil-respiration
    means and the September 2011 DHA endpoint. Three plots per arm are the experimental
    units. Neither soil DHA nor root biomass is established as a mediator of the other
    endpoint; no taxon, gene, enzyme sequence or microbial biomass change is assigned.
- assessment_id: A3
  area: provenance
  topic: Original source and complete conservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The validated twelve-page publisher PDF retains its title, DOI and CC-BY
    copyright statement. The complete private proof changes only the target graph
    field, preserving source observations and all unrelated concepts.
actions:
- action_id: A1
  description: Re-prove and apply the scoped reserve-meadow-soil graph on the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve source-defined identity, both broader parents and exact source attestations.
  - Append an actual graph event and append-only session history.
  - Inspect a forced canary preserving plot replication, dose, time and field-treatment/laboratory-endpoint
    distinctions.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private preparation outside the frozen thirty-owner application; no maintained application
  or completion credit.
- Same-agent scientific assessment, not independent peer review or raw-data reanalysis.
- One protected wetland-edge site; the paper calls its soil type meadow soil. Applicability
  is confined to that described material, not all nature-reserve meadows or a mapped
  marsh-upland boundary.
- The CO2 measurements include unpartitioned root and microbial contributions and
  morning growing-season observations; they do not directly measure annual losses.
- The soil DHA endpoint is an operational TTC reduction assay, not an identified enzyme
  sequence, microbial biomass measurement or experimentally demonstrated mediator
  of field respiration.
- The high-dose response differs over years. Its 2010 respiration decline and 2011
  DHA decline were not significant at 0.05 and are not positive causal claims.
- The source Results say soil water content increased under nitrogen whereas Table
  1 lists lower treatment means. No water-content effect or moisture mediation is
  represented; the disagreement is retained rather than resolved by assumption.
- 'Catalog queries returned no entries; get failed generically. The original public
  CC-BY PDF was acquired and validated. First ingestion failed because the pinned
  CLI prohibits query-bearing source URLs before import; a retry uses the canonical
  DOI while preserving the exact download URL privately. The corrected ingestion exited
  2: the persisted object was rehashed and is durable locally, with Drive publication
  pending.'
- The native definition PMID38919497/DOI10.3389/fmicb.2024.1404848 was identity-checked
  through PubMed metadata/abstract, not treated as causal evidence. Its full text
  was not inspected here.
- Ignored-inclusive exact-owner structured-review search found no target assessment.
  The related nature-reserve-soil draft concerns the broader parent and a different
  forest experiment.
- Baseline full QC failed a TSV representation assertion; the exact repair and focused
  regressions passed. Full applied QC remains pending.
links:
- https://doi.org/10.1371/journal.pone.0211456
- https://pubmed.ncbi.nlm.nih.gov/30703158/
- https://pubmed.ncbi.nlm.nih.gov/38919497/
```
