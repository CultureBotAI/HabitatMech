# Bacterial community composition of soil in contact with basalt at four Cadair Idris sites

- Review: 20261219T042944Z-cadair-idris-basalt-contact-soil-bacterial-communities
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:28:20.035912Z
- Finished UTC: 2026-12-19T04:29:44.344822Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors detected no difference in bacterial taxonomic composition among four contact-soil sites. Diversity curves for the four site libraries were still rising at the achieved sequencing depths.

## Scope And Provenance

Bacterial community DNA in acid peat soil in contact with basalt in the Cadair Idris grassland in May 2013.

Selection: The GOLD record identifies the soil–bedrock interface. At four basalt outcrops the authors sampled the centimetre of soil directly touching bedrock. This field comparison covers the sampled boundary material at those sites.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f2fe6b41d73a2ebb6b6aedf4eca534755ebd0853.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1d9982b7bf | The native validation passed. |

## Scientific And Domain Assessments

### Bacterial community composition of soil in contact with basalt at four Cadair Idris sites

evidence: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Four sites at basalt outcrops in acid peat grassland were sampled below the visible roots, about 15 cm beneath the surface. Three soil cores were taken per site. The authors retained the 1 cm layer that had been in contact with bedrock. The bacterial marker-gene profiles represent soil collected against the rock. The site libraries contained 74,485, 76,017, 72,430 and 51,703 bacterial reads, respectively. The authors pooled the triplicate cores by site for reporting. These are sequencing totals. The authors reported an ANOSIM R of −0.067 and P &gt; 0.05 across the four sites. The paper reports site-level pooling and gives limited detail on the units used for this test. The result did not establish equality of the communities. In the four libraries the authors report that rarefaction curves for clusters defined at 97% sequence similarity did not reach a plateau. This limits inference about total richness at each site.

## Findings

### F1: The soil_bedrock_interface record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: cadair-idris-basalt-contact-soil-bacterial-communities.

Four sites at basalt outcrops in acid peat grassland were sampled below the visible roots, about 15 cm beneath the surface. Three soil cores were taken per site. The authors retained the 1 cm layer that had been in contact with bedrock. The bacterial marker-gene profiles represent soil collected against the rock. The site libraries contained 74,485, 76,017, 72,430 and 51,703 bacterial reads, respectively. The authors pooled the triplicate cores by site for reporting. These are sequencing totals. The authors reported an ANOSIM R of −0.067 and P &gt; 0.05 across the four sites. The paper reports site-level pooling and gives limited detail on the units used for this test. The result did not establish equality of the communities. In the four libraries the authors report that rarefaction curves for clusters defined at 97% sequence similarity did not reach a plateau. This limits inference about total richness at each site.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Olsson-Francis et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Native identity and source attestation | supports | The GOLD record identifies the soil–bedrock interface. At four basalt outcrops the authors sampled the centimetre of soil directly touching bedrock. This field comparison covers the sampled boundary material at those sites. |
| E2 | https://doi.org/10.4236/aim.2015.513089; Methods §2.1, site layout and contact-layer collection. | supports | Four sites at basalt outcrops in acid peat grassland were sampled below the visible roots, about 15 cm beneath the surface. Three soil cores were taken per site. The authors retained the 1 cm layer that had been in contact with bedrock. |
| E3 | https://doi.org/10.4236/aim.2015.513089; Methods §§2.2–2.3 and Results §3.1, pooled site libraries. | supports | The bacterial marker-gene profiles represent soil collected against the rock. The site libraries contained 74,485, 76,017, 72,430 and 51,703 bacterial reads, respectively. The authors pooled the triplicate cores by site for reporting. These are sequencing totals. |
| E4 | https://doi.org/10.4236/aim.2015.513089; Methods §2.10 and Results §3.1, ANOSIM result following Figure 2. | supports | The authors reported an ANOSIM R of −0.067 and P &gt; 0.05 across the four sites. The paper reports site-level pooling and gives limited detail on the units used for this test. The result did not establish equality of the communities. |
| E5 | https://doi.org/10.4236/aim.2015.513089; Results §3.1 and Figure 1, rarefaction of site libraries. | supports | In the four libraries the authors report that rarefaction curves for clusters defined at 97% sequence similarity did not reach a plateau. This limits inference about total richness at each site. |

## Limits And Additional Notes

- An observational field comparison can identify differences among sampled sites. All four sites had similar vegetation and soil, with basalt beneath them. The study supplies no contrast with distant soil or a different bedrock.
- The three cores per site contributed to pooled sequence results. The paper does not make the independent units for its community test clear. The nonsignificant result establishes neither equivalent assemblages nor absence of variation.
- The rarefaction curves describe sampling coverage. Library read counts do not measure cell abundance, activity or weathering rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T042944Z-cadair-idris-basalt-contact-soil-bacterial-communities
kind: record
repository: CultureBotAI/HabitatMech
title: Bacterial community composition of soil in contact with basalt at four Cadair
  Idris sites
started_at: '2026-12-19T04:28:20.035912Z'
finished_at: '2026-12-19T04:29:44.344822Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Checked the field-sampled
    centimetre, pooling, section 3.1, both figures and the original ANOSIM result.
    The four site read counts sum to the reported filtered total after removal of
    non-bacterial reads.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The authors detected no difference in bacterial taxonomic composition among
  four contact-soil sites. Diversity curves for the four site libraries were still
  rising at the achieved sequencing depths.
source:
  git_revision: f2fe6b41d73a2ebb6b6aedf4eca534755ebd0853
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: 694cc85e961420b9eebb47025083121d732b0e9abb36fdc8c187022197f3f7c8
    role: target
  - path: reviews/structured/20261217T225622Z-harbechy-soil-limestone-contact-carbon-dioxide/review.yaml
    sha256: a281db352f70bda248cd736de8de42e194db7776198be12a3149fe499e9b17fb
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  label: soil-bedrock interface
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
scope:
  description: Bacterial community DNA in acid peat soil in contact with basalt in
    the Cadair Idris grassland in May 2013.
  selection: The GOLD record identifies the soil–bedrock interface. At four basalt
    outcrops the authors sampled the centimetre of soil directly touching bedrock.
    This field comparison covers the sampled boundary material at those sites.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Native identity and source attestation
  summary: The GOLD record identifies the soil–bedrock interface. At four basalt outcrops
    the authors sampled the centimetre of soil directly touching bedrock. This field
    comparison covers the sampled boundary material at those sites.
  snapshot_sha256: 694cc85e961420b9eebb47025083121d732b0e9abb36fdc8c187022197f3f7c8
  accessed_at: '2026-12-19T04:29:44.344822Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Methods §2.1, site layout and contact-layer collection.
  summary: Four sites at basalt outcrops in acid peat grassland were sampled below
    the visible roots, about 15 cm beneath the surface. Three soil cores were taken
    per site. The authors retained the 1 cm layer that had been in contact with bedrock.
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
  accessed_at: '2026-12-19T04:29:44.344822Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Methods §§2.2–2.3 and Results §3.1, pooled site libraries.
  summary: The bacterial marker-gene profiles represent soil collected against the
    rock. The site libraries contained 74,485, 76,017, 72,430 and 51,703 bacterial
    reads, respectively. The authors pooled the triplicate cores by site for reporting.
    These are sequencing totals.
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
  accessed_at: '2026-12-19T04:29:44.344822Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Methods §2.10 and Results §3.1, ANOSIM result following Figure 2.
  summary: The authors reported an ANOSIM R of −0.067 and P > 0.05 across the four
    sites. The paper reports site-level pooling and gives limited detail on the units
    used for this test. The result did not establish equality of the communities.
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
  accessed_at: '2026-12-19T04:29:44.344822Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.4236/aim.2015.513089
  locator: Results §3.1 and Figure 1, rarefaction of site libraries.
  summary: In the four libraries the authors report that rarefaction curves for clusters
    defined at 97% sequence similarity did not reach a plateau. This limits inference
    about total richness at each site.
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
  accessed_at: '2026-12-19T04:29:44.344822Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_bedrock_interface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/cadair-idris-basalt-contact-soil-bacterial-communities/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/cadair-idris-basalt-contact-soil-bacterial-communities/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/cadair-idris-basalt-contact-soil-bacterial-communities/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Bacterial community composition of soil in contact with basalt at four Cadair
    Idris sites
  outcome: supported
  summary: Four sites at basalt outcrops in acid peat grassland were sampled below
    the visible roots, about 15 cm beneath the surface. Three soil cores were taken
    per site. The authors retained the 1 cm layer that had been in contact with bedrock.
    The bacterial marker-gene profiles represent soil collected against the rock.
    The site libraries contained 74,485, 76,017, 72,430 and 51,703 bacterial reads,
    respectively. The authors pooled the triplicate cores by site for reporting. These
    are sequencing totals. The authors reported an ANOSIM R of −0.067 and P > 0.05
    across the four sites. The paper reports site-level pooling and gives limited
    detail on the units used for this test. The result did not establish equality
    of the communities. In the four libraries the authors report that rarefaction
    curves for clusters defined at 97% sequence similarity did not reach a plateau.
    This limits inference about total richness at each site.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: cadair-idris-basalt-contact-soil-bacterial-communities
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil_bedrock_interface record lacks a microbial measurement from this
    field comparison
  description: Four sites at basalt outcrops in acid peat grassland were sampled below
    the visible roots, about 15 cm beneath the surface. Three soil cores were taken
    per site. The authors retained the 1 cm layer that had been in contact with bedrock.
    The bacterial marker-gene profiles represent soil collected against the rock.
    The site libraries contained 74,485, 76,017, 72,430 and 51,703 bacterial reads,
    respectively. The authors pooled the triplicate cores by site for reporting. These
    are sequencing totals. The authors reported an ANOSIM R of −0.067 and P > 0.05
    across the four sites. The paper reports site-level pooling and gives limited
    detail on the units used for this test. The result did not establish equality
    of the communities. In the four libraries the authors report that rarefaction
    curves for clusters defined at 97% sequence similarity did not reach a plateau.
    This limits inference about total richness at each site.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Olsson-Francis et al. and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Authoritative study graph
limitations:
- An observational field comparison can identify differences among sampled sites.
  All four sites had similar vegetation and soil, with basalt beneath them. The study
  supplies no contrast with distant soil or a different bedrock.
- The three cores per site contributed to pooled sequence results. The paper does
  not make the independent units for its community test clear. The nonsignificant
  result establishes neither equivalent assemblages nor absence of variation.
- The rarefaction curves describe sampling coverage. Library read counts do not measure
  cell abundance, activity or weathering rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T225622Z-harbechy-soil-limestone-contact-carbon-dioxide
  relationship: The earlier study graph from the same paper covers a laboratory mineral-release
    assay with an isolate. These field community data are a different measurement
    from the same study. The hydrology and gas-profile graphs describe separate studies.
```
