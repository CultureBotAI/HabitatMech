# Scrubland area: rainout-shelter soil CO2 responses

- Review: 20261211T211056Z-scrubland-area-rainout-soil-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T21:09:10.246500Z
- Finished UTC: 2026-12-11T21:10:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One private graph describes two measured soil CO2 responses within a shrubland field experiment. Detailed Results and Figure 3 restrict the claim to PE60 versus ambient plots and exclude nonsignificant derived responses.

## Scope And Provenance

Whole target and exact native source/curation inputs, whole distinct shrubland-soil record, original primary Methods, Results, Discussion and Figure 3; complete private projection.

Selection: One area owner retained in the frozen soil-route inventory, separate from the conservative thirty and seventy-four earlier private graph owners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89e2cbdf4ad1789abda021829c3783c9aa8c7b18.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000300 | data/habitats/terrestrial/scrubland_area.yaml | generated | scrubland area |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema | passed | True | ENVO:00000300 | Observed terminal exit 0; log SHA256 a5ac91209256d4da17ef3a85928af43916a167dcdd3ab69c76c6f9ba04b7642e |
| baseline-strict | passed | True | ENVO:00000300 | Observed terminal exit 0; log SHA256 790395623868187892fa8962a7fbbf6db602b4757915eeec8bfada9248d3affb |
| Complete concept/document conservation | passed | True | ENVO:00000300 | All 3218 other complete concepts and every non-graph target field unchanged. |
| Actual application gates | skipped | True | ENVO:00000300 | Actual application, event/history, forced canary and full applied gates remain pending. |

## Scientific And Domain Assessments

### Vegetated area versus soil material

identity: supported. Targets: ENVO:00000300.

The explicit closed shrub canopy supports the area context. Preserve CLOSE mapping, vegetated-area parent and separate GOLD soil owner.

### Selected experimental contrast and measurement identity

graph: supported. Targets: ENVO:00000300.

PE60 decreases mean Rs and operational root-excluded Rh in the detailed Results. Explicit assay and figure limits prevent stronger component, mediation or field-wide causal claims.

### Source associations and native conservation

provenance: supported. Targets: ENVO:00000300.

All 321 STRAIN assertions, 271-taxon pool, 25 displayed associations, source scopes and lifecycle are retained. No associated taxon is assigned the measured response.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the bounded scrubland-area graph on the actual later base.

- Preserve separate area/soil identities, mapping strength, source units and taxa.
- Retain shelter-package scope, plot replication, temporal window and root-exclusion limitations.
- Append actual event/history and inspect forced canary and full regenerated diff.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/scrubland_area.yaml; Whole record, exact native BacDive rows and separate GOLD soil identity | supports | Scrubland area is CLOSE/REVIEWED with vegetated area as its only parent. BacDive contributes 321 STRAIN assertions, a pool of 271 taxa and 25 displayed associations. Shrub-Scrub remains related; the previously unmerged GOLD soil owner is distinct. |
| E2 | https://doi.org/10.3389/fenvs.2021.712301; Original Study Area and Plot Setting; Measurement of Soil Respiration; Statistical Analyses | supports | The semiarid shrubland field experiment used nine plots in a randomized block design, three per treatment. Plastic shelters excluded 60% of precipitation in the selected arm. Monthly measurements used untrenched collars and root-excluded mini-trenches, installed about a year before sampling. |
| E3 | https://doi.org/10.3389/fenvs.2021.712301; Detailed Rs and Its Components Results and Figure 3B, D, F, H | supports | Mean untrenched CO2 efflux and root-excluded CO2 efflux were lower under PE60 than CK. Both selected contrasts have a versus b groups. PE30 is ab, while Ra and Rh/Rs are nonsignificant. The abstract and conclusion overstate significance across components; these broader claims are excluded. |
| E4 | https://doi.org/10.3389/fenvs.2021.712301; Measurement Methods, Figure 3 caption and Discussion: Segmentation of Soil Respiration | supports | The root-excluded endpoint estimates Rh but root removal changes substrate supply. Figure 3D repeats an Rs axis label; its caption, Methods and numeric Results identify Rh. Ra is a subtraction-derived endpoint. Annual totals are interpolated. Neither moisture mediation nor an isolated microbial mechanism was established. |
| E5 | src/habitatmech/seed.py; Complete private concept/document comparison | supports | Only causal_graphs changes for the area; every other target field and all 3218 other complete concepts remain unchanged. |

## Limits And Additional Notes

- Private preparation only; no maintained mutation, actual event/history or completion credit.
- Same-agent assessment, not independent peer review or a statistical reanalysis.
- The intervention is the tested rainout-shelter package. Some light interception is acknowledged, and an otherwise identical sham shelter is not reported.
- There are three plots per arm. Within-plot collars and repeated monthly measurements are not independent treatment replicates.
- Root removal and mesh enclosure alter carbon supply. Operational Rh does not equal a proven unbiased intact-soil heterotrophic flux or identify an organism.
- The abstract and conclusion assert broader component significance than the detailed Results. Figure 3D also repeats an Rs axis label; the caption, Methods and numeric Results identify Rh. These discrepancies are documented and no Ra or Rh/Rs effect is encoded.
- Monthly clear-day morning measurements do not supply a continuous annual flux. Interpolated annual totals and modeled temperature sensitivities are not encoded as directly measured mechanistic links.
- BacDive associations are preserved as source observations; original strain-to-isolation membership and current ontology synonym scopes were not re-audited. No new full-record scientific-status promotion is claimed.
- Hidden/ignored-inclusive target identifier/slug searches in maintained overlays, structured reviews and legacy record reports returned only a related shrubland-bulk-soil review, not an exact-target graph/review. This is a bounded search result.
- The selected publisher XML and Figure 3 were inspected and retained under their explicit CC BY license. Catalog lookup returned empty; get failed generically, not a verified Drive miss. The first ingest used an invalid rights argument and was rejected before import; the corrected import is recorded separately.
- Library registration state: durable locally; Drive publication pending. No shared-status claim is made when publication is pending.
- Actual application gates remain pending and the plan requires re-proving after the frozen batch changes authoritative inputs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T211056Z-scrubland-area-rainout-soil-responses
kind: record
repository: CultureBotAI/HabitatMech
title: 'Scrubland area: rainout-shelter soil CO2 responses'
started_at: '2026-12-11T21:09:10.246500Z'
finished_at: '2026-12-11T21:10:56Z'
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
summary: One private graph describes two measured soil CO2 responses within a shrubland
  field experiment. Detailed Results and Figure 3 restrict the claim to PE60 versus
  ambient plots and exclude nonsignificant derived responses.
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
  - path: data/habitats/terrestrial/scrubland_area.yaml
    sha256: fa9ae4cc301cd6d6b1f7daf43501fd44c2c573a7d5916776636bed60c0157d3a
    role: target
  - path: data/habitats/terrestrial/shrubland_soil.yaml
    sha256: b6752f56301c27d63cdc4e7335a8d3ae1b75faaf94739a6af7c7a368c14587e1
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000300
  path: data/habitats/terrestrial/scrubland_area.yaml
  label: scrubland area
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
    path: curation/causal_graphs/scrubland_area.yaml
    role: Native causal overlay to create
scope:
  description: Whole target and exact native source/curation inputs, whole distinct
    shrubland-soil record, original primary Methods, Results, Discussion and Figure
    3; complete private projection.
  selection: One area owner retained in the frozen soil-route inventory, separate
    from the conservative thirty and seventy-four earlier private graph owners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000300
  exclusions:
  - target: Specific taxa/proteins, isolated moisture mediation and universal shrubland
      response
    reason: The field shelter package and operational CO2 measurements do not establish
      these claims.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/scrubland_area.yaml
  locator: Whole record, exact native BacDive rows and separate GOLD soil identity
  summary: Scrubland area is CLOSE/REVIEWED with vegetated area as its only parent.
    BacDive contributes 321 STRAIN assertions, a pool of 271 taxa and 25 displayed
    associations. Shrub-Scrub remains related; the previously unmerged GOLD soil owner
    is distinct.
  accessed_at: '2026-12-11T21:10:56Z'
  support: supports
  snapshot_sha256: 3fcc592d9763833be6de7765fd12491c4b03063a4965deb649118763f7179d78
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2021.712301
  locator: Original Study Area and Plot Setting; Measurement of Soil Respiration;
    Statistical Analyses
  summary: The semiarid shrubland field experiment used nine plots in a randomized
    block design, three per treatment. Plastic shelters excluded 60% of precipitation
    in the selected arm. Monthly measurements used untrenched collars and root-excluded
    mini-trenches, installed about a year before sampling.
  accessed_at: '2026-12-11T21:10:56Z'
  support: supports
  snapshot_sha256: 158e7dfebfe0b71bf53e8dab83f22ec59a6a500fa5db3cb9b64189049df8382d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2021.712301
  locator: Detailed Rs and Its Components Results and Figure 3B, D, F, H
  summary: Mean untrenched CO2 efflux and root-excluded CO2 efflux were lower under
    PE60 than CK. Both selected contrasts have a versus b groups. PE30 is ab, while
    Ra and Rh/Rs are nonsignificant. The abstract and conclusion overstate significance
    across components; these broader claims are excluded.
  accessed_at: '2026-12-11T21:10:56Z'
  support: supports
  snapshot_sha256: e49f2177a0d7a631d540ed8096cbe09b5c7f90314227bad7935bc0fa88bc5a71
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2021.712301
  locator: 'Measurement Methods, Figure 3 caption and Discussion: Segmentation of
    Soil Respiration'
  summary: The root-excluded endpoint estimates Rh but root removal changes substrate
    supply. Figure 3D repeats an Rs axis label; its caption, Methods and numeric Results
    identify Rh. Ra is a subtraction-derived endpoint. Annual totals are interpolated.
    Neither moisture mediation nor an isolated microbial mechanism was established.
  accessed_at: '2026-12-11T21:10:56Z'
  support: supports
  snapshot_sha256: 158e7dfebfe0b71bf53e8dab83f22ec59a6a500fa5db3cb9b64189049df8382d
- evidence_id: E5
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private concept/document comparison
  summary: Only causal_graphs changes for the area; every other target field and all
    3218 other complete concepts remain unchanged.
  accessed_at: '2026-12-11T21:10:56Z'
  support: supports
  snapshot_sha256: d35339032f444b44ec546be75fa1f80d6fe11a965c97ad2c1fe3a478eb112e5e
findings: []
checks:
- check_id: C1
  name: candidate-schema
  command: just validate-causal .temp/soil-causal-20261210/scrubland-area-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: Observed terminal exit 0; log SHA256 a5ac91209256d4da17ef3a85928af43916a167dcdd3ab69c76c6f9ba04b7642e
- check_id: C2
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/scrubland_area.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: Observed terminal exit 0; log SHA256 790395623868187892fa8962a7fbbf6db602b4757915eeec8bfada9248d3affb
- check_id: C3
  name: Complete concept/document conservation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000300
  summary: All 3218 other complete concepts and every non-graph target field unchanged.
- check_id: C4
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00000300
  summary: Actual application, event/history, forced canary and full applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Vegetated area versus soil material
  outcome: supported
  target_ids:
  - ENVO:00000300
  evidence_ids:
  - E1
  - E2
  summary: The explicit closed shrub canopy supports the area context. Preserve CLOSE
    mapping, vegetated-area parent and separate GOLD soil owner.
- assessment_id: A2
  area: graph
  topic: Selected experimental contrast and measurement identity
  outcome: supported
  target_ids:
  - ENVO:00000300
  evidence_ids:
  - E2
  - E3
  - E4
  summary: PE60 decreases mean Rs and operational root-excluded Rh in the detailed
    Results. Explicit assay and figure limits prevent stronger component, mediation
    or field-wide causal claims.
- assessment_id: A3
  area: provenance
  topic: Source associations and native conservation
  outcome: supported
  target_ids:
  - ENVO:00000300
  evidence_ids:
  - E1
  - E5
  summary: All 321 STRAIN assertions, 271-taxon pool, 25 displayed associations, source
    scopes and lifecycle are retained. No associated taxon is assigned the measured
    response.
actions:
- action_id: A1
  description: Re-prove and apply the bounded scrubland-area graph on the actual later
    base.
  finding_ids: []
  target_ids:
  - ENVO:00000300
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/scrubland_area.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve separate area/soil identities, mapping strength, source units and taxa.
  - Retain shelter-package scope, plot replication, temporal window and root-exclusion
    limitations.
  - Append actual event/history and inspect forced canary and full regenerated diff.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save applied assessment.
limitations:
- Private preparation only; no maintained mutation, actual event/history or completion
  credit.
- Same-agent assessment, not independent peer review or a statistical reanalysis.
- The intervention is the tested rainout-shelter package. Some light interception
  is acknowledged, and an otherwise identical sham shelter is not reported.
- There are three plots per arm. Within-plot collars and repeated monthly measurements
  are not independent treatment replicates.
- Root removal and mesh enclosure alter carbon supply. Operational Rh does not equal
  a proven unbiased intact-soil heterotrophic flux or identify an organism.
- The abstract and conclusion assert broader component significance than the detailed
  Results. Figure 3D also repeats an Rs axis label; the caption, Methods and numeric
  Results identify Rh. These discrepancies are documented and no Ra or Rh/Rs effect
  is encoded.
- Monthly clear-day morning measurements do not supply a continuous annual flux. Interpolated
  annual totals and modeled temperature sensitivities are not encoded as directly
  measured mechanistic links.
- BacDive associations are preserved as source observations; original strain-to-isolation
  membership and current ontology synonym scopes were not re-audited. No new full-record
  scientific-status promotion is claimed.
- Hidden/ignored-inclusive target identifier/slug searches in maintained overlays,
  structured reviews and legacy record reports returned only a related shrubland-bulk-soil
  review, not an exact-target graph/review. This is a bounded search result.
- The selected publisher XML and Figure 3 were inspected and retained under their
  explicit CC BY license. Catalog lookup returned empty; get failed generically, not
  a verified Drive miss. The first ingest used an invalid rights argument and was
  rejected before import; the corrected import is recorded separately.
- 'Library registration state: durable locally; Drive publication pending. No shared-status
  claim is made when publication is pending.'
- Actual application gates remain pending and the plan requires re-proving after the
  frozen batch changes authoritative inputs.
links:
- https://doi.org/10.3389/fenvs.2021.712301
related_reviews: []
```
