# Clay soil and clay grassland soil: controlled litter-addition CO2 response

- Review: 20261211T144145Z-clay-litter-co2-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T14:38:35.960024Z
- Finished UTC: 2026-12-11T14:41:45Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Full Methods and Results retrieved from a university-hosted paper support two bounded graphs for the same Houston Black clay incubation. The measured response is total CO2 release. Source partition, nitrogen immobilization and effects in oil-contaminated clay are not established by these graphs.

## Scope And Provenance

Two whole native records, their authoritative inputs, and all four proposed graph edges.

Selection: Two clay owners outside the frozen thirty-owner application, following the clay-trio selected-source gap assessment.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002262 | data/habitats/terrestrial/clay_soil.yaml | generated | clay soil |
| habitatmech:GOLD.2b17b82ecc | data/habitats/terrestrial/clay_grassland_soil.yaml | generated | clay grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema ENVO:00002262 | passed | True | ENVO:00002262 | Terminal exit 0; log SHA256 eba5e1994cad3be8a4f7526b2b469a5237fccb8d68b1fa643b501a73a73f0734 |
| baseline-strict ENVO:00002262 | passed | True | ENVO:00002262 | Terminal exit 0; log SHA256 b07f327240a7b445787b9c164f97a2b974744fbb1d176a1dbce4345b1866b58d |
| candidate-schema habitatmech:GOLD.2b17b82ecc | passed | True | habitatmech:GOLD.2b17b82ecc | Terminal exit 0; log SHA256 6a40ebad2e5c4883d18782dd2d222a35195f35bbe7d062d7b2d5a35ee1ae3c2c |
| baseline-strict habitatmech:GOLD.2b17b82ecc | passed | True | habitatmech:GOLD.2b17b82ecc | Terminal exit 0; log SHA256 e8d8a4f54e2806984a73babfc8f67f9c39d5e37b1c476eb80579488651c23637 |
| Complete native projection comparison | passed | True | ENVO:00002262, habitatmech:GOLD.2b17b82ecc | Two graph-only changes; 3217 other complete concepts unchanged. |
| Actual application gates | skipped | True | ENVO:00002262, habitatmech:GOLD.2b17b82ecc | Private preparation only; actual history, canaries, regeneration and applied checks remain pending. |

## Scientific And Domain Assessments

### Clay texture and grassland material scope

identity: supported. Targets: ENVO:00002262, habitatmech:GOLD.2b17b82ecc.

The explicit heavy-clay description and grassland origin support the two bounded habitat examples. Preserve native identities, parents, counts and qualified lexical forms; the paper does not identify the original GOLD samples.

### Measured treatment response and replication

graph: supported. Targets: ENVO:00002262, habitatmech:GOLD.2b17b82ecc.

The context and response edges have direct Methods/Results support. Report laboratory treatment replication and qualitative total CO2 response, without assigning a pooled magnitude, every-comparison significance or independent evidence to the two owner graphs.

### Measured endpoints versus interpretation

evidence: supported. Targets: ENVO:00002262, habitatmech:GOLD.2b17b82ecc.

No edge asserts carbon-source partitioning, priming, nitrogen immobilization, an enzyme, a microbial taxon or a field CO2 gradient effect. The alternative Procter study is retained as context only.

## Findings

### F1: Two clay owners lack a bounded litter-addition response graph

minor / open / confirmed; issue key: clay-litter-incubation-causal-graph-gap.

Add a context edge and a qualitative litter-addition to total-CO2 response edge for each owner, retaining the shared study and laboratory scope. The prepared additions do not yet change the maintained corpus.

## Recommended Actions And Acceptance Checks

### A1

Apply the two reviewed graph additions after re-proving the actual later base.

- Re-prove both graphs on the actual post-batch base.
- Append two actual ADD_CAUSAL_GRAPH events and append-only histories.
- Inspect forced canaries and preserve all unrelated fields and concepts.
- Pass causal, strict, evidence, history, reproduction, render and full quality checks; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/PATHS.tsv; Whole clay-soil and clay-grassland-soil records and exact native input rows | supports | Clay soil remains an ENVO soil-material class; clay grassland soil remains a distinct minted combination of texture and land use. Native GOLD counts are 27 and 6 ORGANISM observations. Separate BioSample counts are 13 and 43 and are not added to those observations. Parents, qualified synonyms and earlier source-label corrections remain intact. |
| E2 | https://doi.org/10.1016/j.soilbio.2012.11.024; University repository full-text PDF extracted by CBORG Tavily; Methods 2.1-2.4 | supports | Houston Black is explicitly a heavy shrink-swell clay in the Texas grassland context. Forty grams of prepared soil received 0.25 grams dried grass litter or no litter, with moisture and drying-rewetting treatments crossed in a 112-day dark incubation. Original treatments were triplicated. Three litter-growth conditions were later pooled; they are not independent field sites. |
| E3 | https://doi.org/10.1016/j.soilbio.2012.11.024; Retrieved full-text Results 3.2 and Discussion 4.2 | supports | The Results explicitly report greater total CO2 release with litter in each soil versus matched no-litter controls. The graph retains this qualitative response only. Alkali-trap titration and interpolated drying-period emissions do not directly partition carbon sources. Litter-versus-native carbon calculations assume no priming and are excluded. |
| E4 | src/habitatmech/seed.py; Two-owner isolated proof, revision 2 | supports | Both private candidates pass causal-schema checks; both current records pass strict validation. Complete native projections change only causal_graphs. All 3217 other concepts and all other target fields are unchanged. No actual events or histories have been appended. |
| E5 | https://doi.org/10.1016/j.soilbio.2015.01.012; Procter 2015 original PDF, Methods and black-clay Results | supports | The alternative field study has a continuous CO2 gradient across two tunnels and nested monolith samples, not independent replicated CO2 chambers. Its black-clay measurements are informative context, but no causal edge from this alternative was selected when the controlled Jin incubation was available. |
| E6 | reviews/structured; Earlier ignored-inclusive exact-target review search | supports | The earlier clay-trio search found no exact-target review in the maintained review tree. This private follow-up builds on the earlier selected-source gap assessment without claiming that it has been saved or that those older source-access gaps disappeared. |

## Limits And Additional Notes

- Private partial preparation outside the frozen thirty-owner and twenty-eight-review plans; no maintained edit or completion credit.
- Same-agent assessment, not independent peer review.
- Evidence is the retained CBORG Tavily response containing full Methods and Results from the identified university-hosted PDF. A direct original-PDF download returned HTTP 403. No reconstructed text is represented as publisher bytes.
- Original figure images and raw measurements were not available for visual or numerical reanalysis. Figure 2 omits no-litter controls; the qualitative response edge uses the explicit Results statement.
- Unverified extracted Table 1 particle-size fractions did not sum to 100 percent and were removed from the private graphs before validation. Habitat fit rests on the explicit heavy-clay Methods description, not those numbers.
- The USDA metadata summary differs from the retrieved published text about litter-quality effects and a moisture level. The graph follows the published Methods/Results and does not use those conflicting summary claims.
- The two owner graphs reuse one soil incubation. Laboratory replicates do not establish geographically replicated clay-soil responses.
- No microbial-versus-abiotic fraction, litter-derived carbon fraction or priming rate was directly established for the selected endpoint.
- Oil-contaminated clay remains evidence-limited; the earlier Haghollahi and Parastesh fulltext access gaps are not resolved by acquiring a different study.
- The Jin extraction and all-rights-reserved Procter original remain private and unregistered; no sharing is claimed. The separately restricted Eichorst, Romani and Nuccio articles remain local without upload retries.
- The earlier private assessment 20261211T142734Z-clay-soil-selected-evidence-gaps remains an accurate account of its selected sources. This is a follow-up based on additional evidence, not a retrospective rewrite.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T144145Z-clay-litter-co2-response
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Clay soil and clay grassland soil: controlled litter-addition CO2 response'
started_at: '2026-12-11T14:38:35.960024Z'
finished_at: '2026-12-11T14:41:45Z'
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
summary: Full Methods and Results retrieved from a university-hosted paper support
  two bounded graphs for the same Houston Black clay incubation. The measured response
  is total CO2 release. Source partition, nitrogen immobilization and effects in oil-contaminated
  clay are not established by these graphs.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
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
  - path: data/habitats/terrestrial/clay_grassland_soil.yaml
    sha256: 90ca27d427f32fd447bb514d925ff8dc1f35bc2b4d4404ff059ba1fef635ff0f
    role: target
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: bdfd99d1aabec15cb3a48f5b69668fa51ec10675c2fd92bca77469b4a0036cde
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
- target_id: ENVO:00002262
  path: data/habitats/terrestrial/clay_soil.yaml
  label: clay soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.2b17b82ecc
  path: data/habitats/terrestrial/clay_grassland_soil.yaml
  label: clay grassland soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Native causal overlay to create
scope:
  description: Two whole native records, their authoritative inputs, and all four
    proposed graph edges.
  selection: Two clay owners outside the frozen thirty-owner application, following
    the clay-trio selected-source gap assessment.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  exclusions:
  - target: habitatmech:GOLD.1987807a0b
    reason: Oil-contaminated clay is not represented by this uncontaminated grassland
      incubation and retains its separate evidence gap.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/PATHS.tsv
  locator: Whole clay-soil and clay-grassland-soil records and exact native input
    rows
  summary: Clay soil remains an ENVO soil-material class; clay grassland soil remains
    a distinct minted combination of texture and land use. Native GOLD counts are
    27 and 6 ORGANISM observations. Separate BioSample counts are 13 and 43 and are
    not added to those observations. Parents, qualified synonyms and earlier source-label
    corrections remain intact.
  accessed_at: '2026-12-11T14:41:45Z'
  support: supports
  snapshot_sha256: 1a5ede26d862e5ac964664910f6ec3397cf7cd6f227d2e393bdbe1c0d21242ba
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.11.024
  locator: University repository full-text PDF extracted by CBORG Tavily; Methods
    2.1-2.4
  summary: Houston Black is explicitly a heavy shrink-swell clay in the Texas grassland
    context. Forty grams of prepared soil received 0.25 grams dried grass litter or
    no litter, with moisture and drying-rewetting treatments crossed in a 112-day
    dark incubation. Original treatments were triplicated. Three litter-growth conditions
    were later pooled; they are not independent field sites.
  accessed_at: '2026-12-11T14:41:45Z'
  support: supports
  snapshot_sha256: 8f85bb312935a7df6c82d7d7358c51111dc41bd5c55a21c865d7b272bb35bf87
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.11.024
  locator: Retrieved full-text Results 3.2 and Discussion 4.2
  summary: The Results explicitly report greater total CO2 release with litter in
    each soil versus matched no-litter controls. The graph retains this qualitative
    response only. Alkali-trap titration and interpolated drying-period emissions
    do not directly partition carbon sources. Litter-versus-native carbon calculations
    assume no priming and are excluded.
  accessed_at: '2026-12-11T14:41:45Z'
  support: supports
  snapshot_sha256: 8f85bb312935a7df6c82d7d7358c51111dc41bd5c55a21c865d7b272bb35bf87
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Two-owner isolated proof, revision 2
  summary: Both private candidates pass causal-schema checks; both current records
    pass strict validation. Complete native projections change only causal_graphs.
    All 3217 other concepts and all other target fields are unchanged. No actual events
    or histories have been appended.
  accessed_at: '2026-12-11T14:41:45Z'
  support: supports
  snapshot_sha256: bfa1da05442e3193805f1dceadcf2fa6d30f962f520790a73390fc33df9cc3f1
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2015.01.012
  locator: Procter 2015 original PDF, Methods and black-clay Results
  summary: The alternative field study has a continuous CO2 gradient across two tunnels
    and nested monolith samples, not independent replicated CO2 chambers. Its black-clay
    measurements are informative context, but no causal edge from this alternative
    was selected when the controlled Jin incubation was available.
  accessed_at: '2026-12-11T14:41:45Z'
  support: supports
  snapshot_sha256: d48edc50166279e56745717bb03f0bf8ace695d5153c69adbdd88f6399bb14c7
- evidence_id: E6
  kind: validation
  reference: reviews/structured
  locator: Earlier ignored-inclusive exact-target review search
  summary: The earlier clay-trio search found no exact-target review in the maintained
    review tree. This private follow-up builds on the earlier selected-source gap
    assessment without claiming that it has been saved or that those older source-access
    gaps disappeared.
  accessed_at: '2026-12-11T14:41:45Z'
  support: supports
  snapshot_sha256: 9f0fbb36ab40751680b846ba6b1e385f16dfc4bc048825a46eb20e3b5398ecd2
findings:
- finding_id: F1
  issue_key: clay-litter-incubation-causal-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Two clay owners lack a bounded litter-addition response graph
  description: Add a context edge and a qualitative litter-addition to total-CO2 response
    edge for each owner, retaining the shared study and laboratory scope. The prepared
    additions do not yet change the maintained corpus.
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Supported enrichment under the active goal, not a structural
    validation defect.
checks:
- check_id: C1
  name: candidate-schema ENVO:00002262
  command: just validate-causal .temp/soil-causal-20261210/clay-litter-drafts/clay_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: Terminal exit 0; log SHA256 eba5e1994cad3be8a4f7526b2b469a5237fccb8d68b1fa643b501a73a73f0734
- check_id: C2
  name: baseline-strict ENVO:00002262
  command: just validate-strict data/habitats/terrestrial/clay_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: Terminal exit 0; log SHA256 b07f327240a7b445787b9c164f97a2b974744fbb1d176a1dbce4345b1866b58d
- check_id: C3
  name: candidate-schema habitatmech:GOLD.2b17b82ecc
  command: just validate-causal .temp/soil-causal-20261210/clay-litter-drafts/clay_grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: Terminal exit 0; log SHA256 6a40ebad2e5c4883d18782dd2d222a35195f35bbe7d062d7b2d5a35ee1ae3c2c
- check_id: C4
  name: baseline-strict habitatmech:GOLD.2b17b82ecc
  command: just validate-strict data/habitats/terrestrial/clay_grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b17b82ecc
  summary: Terminal exit 0; log SHA256 e8d8a4f54e2806984a73babfc8f67f9c39d5e37b1c476eb80579488651c23637
- check_id: C5
  name: Complete native projection comparison
  command: uv run python .temp/soil-causal-20261210/prove_clay_litter_graphs_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  summary: Two graph-only changes; 3217 other complete concepts unchanged.
- check_id: C6
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  summary: Private preparation only; actual history, canaries, regeneration and applied
    checks remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Clay texture and grassland material scope
  outcome: supported
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  evidence_ids:
  - E1
  - E2
  summary: The explicit heavy-clay description and grassland origin support the two
    bounded habitat examples. Preserve native identities, parents, counts and qualified
    lexical forms; the paper does not identify the original GOLD samples.
- assessment_id: A2
  area: graph
  topic: Measured treatment response and replication
  outcome: supported
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  evidence_ids:
  - E2
  - E3
  summary: The context and response edges have direct Methods/Results support. Report
    laboratory treatment replication and qualitative total CO2 response, without assigning
    a pooled magnitude, every-comparison significance or independent evidence to the
    two owner graphs.
- assessment_id: A3
  area: evidence
  topic: Measured endpoints versus interpretation
  outcome: supported
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  evidence_ids:
  - E2
  - E3
  - E5
  summary: No edge asserts carbon-source partitioning, priming, nitrogen immobilization,
    an enzyme, a microbial taxon or a field CO2 gradient effect. The alternative Procter
    study is retained as context only.
actions:
- action_id: A1
  description: Apply the two reviewed graph additions after re-proving the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002262
  - habitatmech:GOLD.2b17b82ecc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_grassland_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove both graphs on the actual post-batch base.
  - Append two actual ADD_CAUSAL_GRAPH events and append-only histories.
  - Inspect forced canaries and preserve all unrelated fields and concepts.
  - Pass causal, strict, evidence, history, reproduction, render and full quality
    checks; save a linked applied assessment.
limitations:
- Private partial preparation outside the frozen thirty-owner and twenty-eight-review
  plans; no maintained edit or completion credit.
- Same-agent assessment, not independent peer review.
- Evidence is the retained CBORG Tavily response containing full Methods and Results
  from the identified university-hosted PDF. A direct original-PDF download returned
  HTTP 403. No reconstructed text is represented as publisher bytes.
- Original figure images and raw measurements were not available for visual or numerical
  reanalysis. Figure 2 omits no-litter controls; the qualitative response edge uses
  the explicit Results statement.
- Unverified extracted Table 1 particle-size fractions did not sum to 100 percent
  and were removed from the private graphs before validation. Habitat fit rests on
  the explicit heavy-clay Methods description, not those numbers.
- The USDA metadata summary differs from the retrieved published text about litter-quality
  effects and a moisture level. The graph follows the published Methods/Results and
  does not use those conflicting summary claims.
- The two owner graphs reuse one soil incubation. Laboratory replicates do not establish
  geographically replicated clay-soil responses.
- No microbial-versus-abiotic fraction, litter-derived carbon fraction or priming
  rate was directly established for the selected endpoint.
- Oil-contaminated clay remains evidence-limited; the earlier Haghollahi and Parastesh
  fulltext access gaps are not resolved by acquiring a different study.
- The Jin extraction and all-rights-reserved Procter original remain private and unregistered;
  no sharing is claimed. The separately restricted Eichorst, Romani and Nuccio articles
  remain local without upload retries.
- The earlier private assessment 20261211T142734Z-clay-soil-selected-evidence-gaps
  remains an accurate account of its selected sources. This is a follow-up based on
  additional evidence, not a retrospective rewrite.
links:
- https://doi.org/10.1016/j.soilbio.2012.11.024
- https://digitalcommons.unl.edu/usdaarsfacpub/1157/
- https://doi.org/10.1016/j.soilbio.2015.01.012
```
