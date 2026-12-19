# Methane accumulation and archaeal marker abundance in straw-amended Fuyang paddy-field soil

- Review: 20261219T024503Z-fuyang-paddy-field-soil-and-straw-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:43:26.415479Z
- Finished UTC: 2026-12-19T02:45:03.718313Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rice and maize straw yielded different methane amounts and isotope compositions in incubated Fuyang paddy-field soil. The total archaeal marker increased over time in both treatments. The final marker abundance was higher with rice straw, although more methane accumulated with maize straw.

## Scope And Provenance

Fuyang paddy-field soil subjected to anoxic laboratory straw comparisons, with matched gas and whole-soil community measurements.

Selection: The exact habitat is directly named by the investigators. The five existing graphs feature planted-pot emission, porewater chemistry, water table or fern tracer pools. The new observation directly measures the soil archaeal marker alongside methane accumulation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a716405089a74b44d2739de32e697966adf7eaf2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005740 | The native validation passed. |
| overlay | passed | True | ENVO:00005740 | The native validation passed. |
| strict | passed | True | ENVO:00005740 | The native validation passed. |

## Scientific And Domain Assessments

### Methane accumulation and archaeal marker abundance in straw-amended Fuyang paddy-field soil

evidence: supported. Targets: ENVO:00005740.

The clay loam came directly from a rice field at the China National Rice Research Institute in Fuyang, Hangzhou, in 2007. The investigators air-dried and then rewetted the soil before comparing rice and maize straw in anoxic soil slurries. The selected series had no inhibitor. Three assay tubes supplied each plotted mean with SE. The paper provides one Fuyang collection, with no independently replicated field treatment. The Italian glasshouse-maintained soil and Thai upland maize soil are separate materials. At approximately 550 h, accumulated methane in the Fuyang soil averaged about 55 µmol/g with rice straw and 70 µmol/g with maize straw. Figure 1B gives means and SE from three tubes at each point. The investigators measured headspace methane partial pressure and calculated gas amount using the ideal gas relation. The plotted series gives no pairwise significance test for this terminal contrast. It measures cumulative gas rather than a field emission rate. At the last plotted visit, approximately 550 h, the methane from rice-straw soil had a carbon isotope composition of about −54‰ and that from maize-straw soil about −38‰. The starting rice and maize straws had δ¹³C of −30.96 ± 0.10‰ and −12.97 ± 0.05‰, respectively. Figure 4B shows means and SE of three soil tubes. The gas isotope measurement and the separately calculated partition of methanogenic pathways in Figure 7 have different evidential bases. In the Fuyang rice-straw soil the total archaeal 16S rRNA gene marker rose from roughly 0.94 to 2.50 × 10⁸ copies per g dry soil. In maize-straw soil the corresponding values were roughly 0.90 and 1.87 × 10⁸. The beginning and end bars within each straw treatment carried different letters at P &lt; 0.05. Values are approximate means with SE, n = 3. Gene copy abundance does not allocate the measured methane among the organisms present. The two initial Fuyang means shared letter a. The final rice-straw mean carried d and the final maize-straw mean c, indicating a higher endpoint under rice straw at P &lt; 0.05. This Fuyang panel differs from the broader Results statement that the increase was larger with maize straw. The letters refer to the marker bars in Figure 9A; no matching test is supplied for the plotted methane or isotope points.

## Findings

### F1: Paddy-field soil has no direct microbial-community measurement alongside its methane observations

minor / open / confirmed; issue key: fuyang-paddy-field-soil-and-straw-carbon.

Rice and maize straw yielded different methane amounts and isotope compositions in incubated Fuyang paddy-field soil. The total archaeal marker increased over time in both treatments. The final marker abundance was higher with rice straw, although more methane accumulated with maize straw.

## Recommended Actions And Acceptance Checks

### ACT1

Add soil-community and methane observations from field-collected Fuyang paddy soil.

- Retain both soil attestations and five existing graphs.
- Keep assay replicates, primary isotope values and model pathway shares distinct.
- Preserve the Fig. 9A letter group results and their disagreement with the general Results statement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paddy_field_soil.yaml; Native paddy-field-soil definition, two source attestations and five previous graphs | supports | The native record includes one GOLD path with 133 organism assertions and PREGO support from 30 taxon assertions. |
| E2 | PMID:22291691; Materials and Methods, soil incubation, pp. 2–3, and captions to Figs. 1 and 9 | supports | The clay loam came directly from a rice field at the China National Rice Research Institute in Fuyang, Hangzhou, in 2007. The investigators air-dried and then rewetted the soil before comparing rice and maize straw in anoxic soil slurries. The selected series had no inhibitor. Three assay tubes supplied each plotted mean with SE. The paper provides one Fuyang collection, with no independently replicated field treatment. The Italian glasshouse-maintained soil and Thai upland maize soil are separate materials. |
| E3 | PMID:22291691; Fig. 1B, p. 4, last open and filled square; Methods, chemical measurements, p. 3 | supports | At approximately 550 h, accumulated methane in the Fuyang soil averaged about 55 µmol/g with rice straw and 70 µmol/g with maize straw. Figure 1B gives means and SE from three tubes at each point. The investigators measured headspace methane partial pressure and calculated gas amount using the ideal gas relation. The plotted series gives no pairwise significance test for this terminal contrast. It measures cumulative gas rather than a field emission rate. |
| E4 | PMID:22291691; Fig. 4B, p. 5, last open and filled square; Methods, chemical measurements, p. 3 | supports | At the last plotted visit, approximately 550 h, the methane from rice-straw soil had a carbon isotope composition of about −54‰ and that from maize-straw soil about −38‰. The starting rice and maize straws had δ¹³C of −30.96 ± 0.10‰ and −12.97 ± 0.05‰, respectively. Figure 4B shows means and SE of three soil tubes. The gas isotope measurement and the separately calculated partition of methanogenic pathways in Figure 7 have different evidential bases. |
| E5 | PMID:22291691; Fig. 9A, p. 8, open and hatched first and second bar pairs; Results, Methanogenic archaea | supports | In the Fuyang rice-straw soil the total archaeal 16S rRNA gene marker rose from roughly 0.94 to 2.50 × 10⁸ copies per g dry soil. In maize-straw soil the corresponding values were roughly 0.90 and 1.87 × 10⁸. The beginning and end bars within each straw treatment carried different letters at P &lt; 0.05. Values are approximate means with SE, n = 3. Gene copy abundance does not allocate the measured methane among the organisms present. |
| E6 | PMID:22291691; Fig. 9A, p. 8, letters in the first and second bar pairs; Results, Methanogenic archaea, pp. 6–7 | supports | The two initial Fuyang means shared letter a. The final rice-straw mean carried d and the final maize-straw mean c, indicating a higher endpoint under rice straw at P &lt; 0.05. This Fuyang panel differs from the broader Results statement that the increase was larger with maize straw. The letters refer to the marker bars in Figure 9A; no matching test is supplied for the plotted methane or isotope points. |

## Limits And Additional Notes

- One Fuyang field supplied the clay loam. Triplicate tubes per observation were separate soil portions from this collection. The Vercelli soil had a subsequent glasshouse history, while the Suwan soil came from an upland maize field.
- The endpoints are associated with two distinct whole straws. Neither an unamended Fuyang time series in these figures nor an independently assigned straw isotope contrast separates straw identity, composition and time.
- Figure 9A gives a significant final rice-over-maize total archaeal marker comparison despite the opposite general wording in Results. Figures 1B and 4B omit corresponding pointwise tests. Figure 7 estimates the pathway shares from a model.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T024503Z-fuyang-paddy-field-soil-and-straw-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Methane accumulation and archaeal marker abundance in straw-amended Fuyang
  paddy-field soil
started_at: '2026-12-19T02:43:26.415479Z'
finished_at: '2026-12-19T02:45:03.718313Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked natural soil origin, matched
    Fuyang gas, isotope and marker panels, denominators and statistical letters against
    the original article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rice and maize straw yielded different methane amounts and isotope compositions
  in incubated Fuyang paddy-field soil. The total archaeal marker increased over time
  in both treatments. The final marker abundance was higher with rice straw, although
  more methane accumulated with maize straw.
source:
  git_revision: a716405089a74b44d2739de32e697966adf7eaf2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: 08c4172a68595d7421c5f93af1d397a60c7f8ad631629cc63ee63e4f755c6c36
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: reviews/structured/20261218T172441Z-los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery/review.yaml
    sha256: 63ee0fd7c524cac55b9fee4470cbb0d832b22786c8589b8f04e000f04cf5c87b
    role: context
targets:
- target_id: ENVO:00005740
  label: paddy field soil
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: Fuyang paddy-field soil subjected to anoxic laboratory straw comparisons,
    with matched gas and whole-soil community measurements.
  selection: The exact habitat is directly named by the investigators. The five existing
    graphs feature planted-pot emission, porewater chemistry, water table or fern
    tracer pools. The new observation directly measures the soil archaeal marker alongside
    methane accumulation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paddy_field_soil.yaml
  locator: Native paddy-field-soil definition, two source attestations and five previous
    graphs
  summary: The native record includes one GOLD path with 133 organism assertions and
    PREGO support from 30 taxon assertions.
  snapshot_sha256: 08c4172a68595d7421c5f93af1d397a60c7f8ad631629cc63ee63e4f755c6c36
  accessed_at: '2026-12-19T02:45:03.718313Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:22291691
  locator: Materials and Methods, soil incubation, pp. 2–3, and captions to Figs.
    1 and 9
  summary: The clay loam came directly from a rice field at the China National Rice
    Research Institute in Fuyang, Hangzhou, in 2007. The investigators air-dried and
    then rewetted the soil before comparing rice and maize straw in anoxic soil slurries.
    The selected series had no inhibitor. Three assay tubes supplied each plotted
    mean with SE. The paper provides one Fuyang collection, with no independently
    replicated field treatment. The Italian glasshouse-maintained soil and Thai upland
    maize soil are separate materials.
  snapshot_sha256: 9e277c622265e24d8ad99dcbe2d71a2730526a1d03ce500f4b85eed02f1adb9a
  accessed_at: '2026-12-19T02:45:03.718313Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:22291691
  locator: Fig. 1B, p. 4, last open and filled square; Methods, chemical measurements,
    p. 3
  summary: At approximately 550 h, accumulated methane in the Fuyang soil averaged
    about 55 µmol/g with rice straw and 70 µmol/g with maize straw. Figure 1B gives
    means and SE from three tubes at each point. The investigators measured headspace
    methane partial pressure and calculated gas amount using the ideal gas relation.
    The plotted series gives no pairwise significance test for this terminal contrast.
    It measures cumulative gas rather than a field emission rate.
  snapshot_sha256: 9e277c622265e24d8ad99dcbe2d71a2730526a1d03ce500f4b85eed02f1adb9a
  accessed_at: '2026-12-19T02:45:03.718313Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:22291691
  locator: Fig. 4B, p. 5, last open and filled square; Methods, chemical measurements,
    p. 3
  summary: At the last plotted visit, approximately 550 h, the methane from rice-straw
    soil had a carbon isotope composition of about −54‰ and that from maize-straw
    soil about −38‰. The starting rice and maize straws had δ¹³C of −30.96 ± 0.10‰
    and −12.97 ± 0.05‰, respectively. Figure 4B shows means and SE of three soil tubes.
    The gas isotope measurement and the separately calculated partition of methanogenic
    pathways in Figure 7 have different evidential bases.
  snapshot_sha256: 9e277c622265e24d8ad99dcbe2d71a2730526a1d03ce500f4b85eed02f1adb9a
  accessed_at: '2026-12-19T02:45:03.718313Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: PMID:22291691
  locator: Fig. 9A, p. 8, open and hatched first and second bar pairs; Results, Methanogenic
    archaea
  summary: In the Fuyang rice-straw soil the total archaeal 16S rRNA gene marker rose
    from roughly 0.94 to 2.50 × 10⁸ copies per g dry soil. In maize-straw soil the
    corresponding values were roughly 0.90 and 1.87 × 10⁸. The beginning and end bars
    within each straw treatment carried different letters at P < 0.05. Values are
    approximate means with SE, n = 3. Gene copy abundance does not allocate the measured
    methane among the organisms present.
  snapshot_sha256: 9e277c622265e24d8ad99dcbe2d71a2730526a1d03ce500f4b85eed02f1adb9a
  accessed_at: '2026-12-19T02:45:03.718313Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: PMID:22291691
  locator: Fig. 9A, p. 8, letters in the first and second bar pairs; Results, Methanogenic
    archaea, pp. 6–7
  summary: The two initial Fuyang means shared letter a. The final rice-straw mean
    carried d and the final maize-straw mean c, indicating a higher endpoint under
    rice straw at P < 0.05. This Fuyang panel differs from the broader Results statement
    that the increase was larger with maize straw. The letters refer to the marker
    bars in Figure 9A; no matching test is supplied for the plotted methane or isotope
    points.
  snapshot_sha256: 9e277c622265e24d8ad99dcbe2d71a2730526a1d03ce500f4b85eed02f1adb9a
  accessed_at: '2026-12-19T02:45:03.718313Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/fuyang-paddy-field-soil-and-straw-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/fuyang-paddy-field-soil-and-straw-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/fuyang-paddy-field-soil-and-straw-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane accumulation and archaeal marker abundance in straw-amended Fuyang
    paddy-field soil
  outcome: supported
  summary: The clay loam came directly from a rice field at the China National Rice
    Research Institute in Fuyang, Hangzhou, in 2007. The investigators air-dried and
    then rewetted the soil before comparing rice and maize straw in anoxic soil slurries.
    The selected series had no inhibitor. Three assay tubes supplied each plotted
    mean with SE. The paper provides one Fuyang collection, with no independently
    replicated field treatment. The Italian glasshouse-maintained soil and Thai upland
    maize soil are separate materials. At approximately 550 h, accumulated methane
    in the Fuyang soil averaged about 55 µmol/g with rice straw and 70 µmol/g with
    maize straw. Figure 1B gives means and SE from three tubes at each point. The
    investigators measured headspace methane partial pressure and calculated gas amount
    using the ideal gas relation. The plotted series gives no pairwise significance
    test for this terminal contrast. It measures cumulative gas rather than a field
    emission rate. At the last plotted visit, approximately 550 h, the methane from
    rice-straw soil had a carbon isotope composition of about −54‰ and that from maize-straw
    soil about −38‰. The starting rice and maize straws had δ¹³C of −30.96 ± 0.10‰
    and −12.97 ± 0.05‰, respectively. Figure 4B shows means and SE of three soil tubes.
    The gas isotope measurement and the separately calculated partition of methanogenic
    pathways in Figure 7 have different evidential bases. In the Fuyang rice-straw
    soil the total archaeal 16S rRNA gene marker rose from roughly 0.94 to 2.50 ×
    10⁸ copies per g dry soil. In maize-straw soil the corresponding values were roughly
    0.90 and 1.87 × 10⁸. The beginning and end bars within each straw treatment carried
    different letters at P < 0.05. Values are approximate means with SE, n = 3. Gene
    copy abundance does not allocate the measured methane among the organisms present.
    The two initial Fuyang means shared letter a. The final rice-straw mean carried
    d and the final maize-straw mean c, indicating a higher endpoint under rice straw
    at P < 0.05. This Fuyang panel differs from the broader Results statement that
    the increase was larger with maize straw. The letters refer to the marker bars
    in Figure 9A; no matching test is supplied for the plotted methane or isotope
    points.
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: fuyang-paddy-field-soil-and-straw-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paddy-field soil has no direct microbial-community measurement alongside
    its methane observations
  description: Rice and maize straw yielded different methane amounts and isotope
    compositions in incubated Fuyang paddy-field soil. The total archaeal marker increased
    over time in both treatments. The final marker abundance was higher with rice
    straw, although more methane accumulated with maize straw.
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
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add soil-community and methane observations from field-collected Fuyang
    paddy soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both soil attestations and five existing graphs.
  - Keep assay replicates, primary isotope values and model pathway shares distinct.
  - Preserve the Fig. 9A letter group results and their disagreement with the general
    Results statement.
  target_ids:
  - ENVO:00005740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- One Fuyang field supplied the clay loam. Triplicate tubes per observation were separate
  soil portions from this collection. The Vercelli soil had a subsequent glasshouse
  history, while the Suwan soil came from an upland maize field.
- The endpoints are associated with two distinct whole straws. Neither an unamended
  Fuyang time series in these figures nor an independently assigned straw isotope
  contrast separates straw identity, composition and time.
- Figure 9A gives a significant final rice-over-maize total archaeal marker comparison
  despite the opposite general wording in Results. Figures 1B and 4B omit corresponding
  pointwise tests. Figure 7 estimates the pathway shares from a model.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T172441Z-los-banos-flooded-paddy-soil-and-azolla-nitrogen-recovery
  relationship: follows_up
```
