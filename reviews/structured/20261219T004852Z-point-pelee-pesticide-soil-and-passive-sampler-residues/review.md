# Carbon amendments and pesticide partitioning in former orchard soil at Point Pelee

- Review: 20261219T004852Z-point-pelee-pesticide-soil-and-passive-sampler-residues
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:47:46.146268Z
- Finished UTC: 2026-12-19T00:48:52.874052Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In sandy soil from a former orchard at Point Pelee, the investigators measured pesticide residues on passive polymer samplers. Two of three carbon amendments significantly lowered the calculated freely dissolved concentration of 4,4′-DDT plus 4,4′-DDE at the 31-day endpoint.

## Scope And Provenance

Historically contaminated field soil and a laboratory carbon-amendment contrast measured by passive sampling.

Selection: The new comparison concerns a distinct soil and an abiotic partitioning response. The existing graph set covers atrazine, chlordecone and field redox.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e998df92c303a33040ceaf879ca12f3500623396.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8ebd2ee3c5 | data/habitats/terrestrial/pesticide.yaml | generated | pesticide-contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon amendments and pesticide partitioning in former orchard soil at Point Pelee

evidence: supported. Targets: habitatmech:GOLD.8ebd2ee3c5.

At Point Pelee National Park in Ontario, the authors sampled sandy soil from former orchard ground with legacy DDT contamination. The soil used for the passive-sampler experiment contained a reported 39 ± 1.8 µg/g total DDT-related residues, summed across six isomers of DDT, DDE and DDD. The authors report pH 7.9 and 3.1% organic matter for this soil. The other field area, at 2.5 ± 0.03 µg/g, belonged to a separate comparison. The investigators compared unamended material from the 39 µg/g soil with three carbon amendments, each at 2.8% by weight. Each condition comprised three 10-g dry soil aliquots. After 31 days they analyzed residues on a polyoxymethylene sampler in each vial. Each compound’s polymer concentration and published partition coefficient supplied its estimated freely dissolved concentration. These are laboratory replicates from one field material. Figure 2 gives a 29% reduction in the estimated freely dissolved sum of 4,4′-DDT and 4,4′-DDE with granular activated carbon relative to unamended soil. This contrast carries the figure’s P &lt; 0.05 mark. The reported test across all four treatments was F(3,8) = 7.69, P = 0.01. The percentages express availability inferred from the sampler. Under the same assay conditions, Figure 2 gives a 19% reduction with Burt’s biochar and a 31% reduction with BlueLeaf biochar, each relative to unamended soil. The BlueLeaf contrast carries a P &lt; 0.05 mark. The Burt’s contrast has no significance mark. The figure reports relative changes and tests each amendment against unamended soil.

## Findings

### F1: Pesticide-contaminated soil lacks a case measuring how carbon amendment changes the sampler-derived availability of legacy orchard residues

minor / open / confirmed; issue key: point-pelee-pesticide-soil-and-passive-sampler-residues.

In sandy soil from a former orchard at Point Pelee, the investigators measured pesticide residues on passive polymer samplers. Two of three carbon amendments significantly lowered the calculated freely dissolved concentration of 4,4′-DDT plus 4,4′-DDE at the 31-day endpoint.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Point Pelee field material and passive-sampler comparisons with the significant and nonsignificant results.

- Retain all three previous graphs and the reviewed GOLD pesticide soil identity.
- Give sample count and mass, field soil concentration basis and calculated aqueous endpoint.
- Show both significant comparisons and the nonsignificant 19% result with their denominator.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pesticide.yaml; Native pesticide-contaminated terrestrial soil and existing three graphs | supports | The habitat is soil containing elevated pesticide levels. The article directly identifies aged residues in field soil. |
| E2 | DOI:10.1016/j.chemosphere.2015.10.029; Sections 2.1–2.2, Point Pelee soil provenance and properties of the 2013 study area | supports | At Point Pelee National Park in Ontario, the authors sampled sandy soil from former orchard ground with legacy DDT contamination. The soil used for the passive-sampler experiment contained a reported 39 ± 1.8 µg/g total DDT-related residues, summed across six isomers of DDT, DDE and DDD. The authors report pH 7.9 and 3.1% organic matter for this soil. The other field area, at 2.5 ± 0.03 µg/g, belonged to a separate comparison. |
| E3 | DOI:10.1016/j.chemosphere.2015.10.029; Section 2.5, triplicate soil–polymer tests and calculation of dissolved concentrations | supports | The investigators compared unamended material from the 39 µg/g soil with three carbon amendments, each at 2.8% by weight. Each condition comprised three 10-g dry soil aliquots. After 31 days they analyzed residues on a polyoxymethylene sampler in each vial. Each compound’s polymer concentration and published partition coefficient supplied its estimated freely dissolved concentration. These are laboratory replicates from one field material. |
| E4 | DOI:10.1016/j.chemosphere.2015.10.029; Section 3.3 and Figure 2, granular activated carbon, POM symbol and test across treatments | supports | Figure 2 gives a 29% reduction in the estimated freely dissolved sum of 4,4′-DDT and 4,4′-DDE with granular activated carbon relative to unamended soil. This contrast carries the figure’s P &lt; 0.05 mark. The reported test across all four treatments was F(3,8) = 7.69, P = 0.01. The percentages express availability inferred from the sampler. |
| E5 | DOI:10.1016/j.chemosphere.2015.10.029; Section 3.3 and Figure 2, Burt’s and BlueLeaf POM symbols and significance marks | supports | Under the same assay conditions, Figure 2 gives a 19% reduction with Burt’s biochar and a 31% reduction with BlueLeaf biochar, each relative to unamended soil. The BlueLeaf contrast carries a P &lt; 0.05 mark. The Burt’s contrast has no significance mark. The figure reports relative changes and tests each amendment against unamended soil. |

## Limits And Additional Notes

- The four treatment groups contained three assay aliquots each. Only the higher-contamination field soil supplied passive samplers.
- The polymer was analyzed directly. Its compound-specific partition coefficients give a calculated dissolved concentration. Figure 2 reports percent reduction of the summed 4,4′-DDT and 4,4′-DDE relative to unamended soil.
- The measurements address laboratory partitioning. Soil depletion, field efficacy and organism uptake are separate endpoints.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T004852Z-point-pelee-pesticide-soil-and-passive-sampler-residues
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon amendments and pesticide partitioning in former orchard soil at Point
  Pelee
started_at: '2026-12-19T00:47:46.146268Z'
finished_at: '2026-12-19T00:48:52.874052Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read original printed Figure 2, distinguished the polymer and
    field-soil measurements, and checked the independent reader’s quantities and denominators.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In sandy soil from a former orchard at Point Pelee, the investigators measured
  pesticide residues on passive polymer samplers. Two of three carbon amendments significantly
  lowered the calculated freely dissolved concentration of 4,4′-DDT plus 4,4′-DDE
  at the 31-day endpoint.
source:
  git_revision: e998df92c303a33040ceaf879ca12f3500623396
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pesticide.yaml
    sha256: 314bc598285750a6d223f50a62dbd9b57da378a07144b4111d5adae92ab9c0c7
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
  - path: reviews/structured/20261218T141115Z-martinique-nitisol-field-redox-contrast/review.yaml
    sha256: 108b3fdb2d544f35d236431dc8f51a9ec59c80bfaa7135fdc9d3fcc8e003bc48
    role: context
targets:
- target_id: habitatmech:GOLD.8ebd2ee3c5
  label: pesticide-contaminated soil
  path: data/habitats/terrestrial/pesticide.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
scope:
  description: Historically contaminated field soil and a laboratory carbon-amendment
    contrast measured by passive sampling.
  selection: The new comparison concerns a distinct soil and an abiotic partitioning
    response. The existing graph set covers atrazine, chlordecone and field redox.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pesticide.yaml
  locator: Native pesticide-contaminated terrestrial soil and existing three graphs
  summary: The habitat is soil containing elevated pesticide levels. The article directly
    identifies aged residues in field soil.
  snapshot_sha256: 314bc598285750a6d223f50a62dbd9b57da378a07144b4111d5adae92ab9c0c7
  accessed_at: '2026-12-19T00:48:52.874052Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.chemosphere.2015.10.029
  locator: Sections 2.1–2.2, Point Pelee soil provenance and properties of the 2013
    study area
  summary: At Point Pelee National Park in Ontario, the authors sampled sandy soil
    from former orchard ground with legacy DDT contamination. The soil used for the
    passive-sampler experiment contained a reported 39 ± 1.8 µg/g total DDT-related
    residues, summed across six isomers of DDT, DDE and DDD. The authors report pH
    7.9 and 3.1% organic matter for this soil. The other field area, at 2.5 ± 0.03
    µg/g, belonged to a separate comparison.
  snapshot_sha256: 091d01c7d6d7a4cc9b1d2e92fb26eb00ff703fc253068dfdc4cc2c67ee08ec22
  accessed_at: '2026-12-19T00:48:52.874052Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.chemosphere.2015.10.029
  locator: Section 2.5, triplicate soil–polymer tests and calculation of dissolved
    concentrations
  summary: The investigators compared unamended material from the 39 µg/g soil with
    three carbon amendments, each at 2.8% by weight. Each condition comprised three
    10-g dry soil aliquots. After 31 days they analyzed residues on a polyoxymethylene
    sampler in each vial. Each compound’s polymer concentration and published partition
    coefficient supplied its estimated freely dissolved concentration. These are laboratory
    replicates from one field material.
  snapshot_sha256: 091d01c7d6d7a4cc9b1d2e92fb26eb00ff703fc253068dfdc4cc2c67ee08ec22
  accessed_at: '2026-12-19T00:48:52.874052Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.chemosphere.2015.10.029
  locator: Section 3.3 and Figure 2, granular activated carbon, POM symbol and test
    across treatments
  summary: Figure 2 gives a 29% reduction in the estimated freely dissolved sum of
    4,4′-DDT and 4,4′-DDE with granular activated carbon relative to unamended soil.
    This contrast carries the figure’s P < 0.05 mark. The reported test across all
    four treatments was F(3,8) = 7.69, P = 0.01. The percentages express availability
    inferred from the sampler.
  snapshot_sha256: 091d01c7d6d7a4cc9b1d2e92fb26eb00ff703fc253068dfdc4cc2c67ee08ec22
  accessed_at: '2026-12-19T00:48:52.874052Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1016/j.chemosphere.2015.10.029
  locator: Section 3.3 and Figure 2, Burt’s and BlueLeaf POM symbols and significance
    marks
  summary: Under the same assay conditions, Figure 2 gives a 19% reduction with Burt’s
    biochar and a 31% reduction with BlueLeaf biochar, each relative to unamended
    soil. The BlueLeaf contrast carries a P < 0.05 mark. The Burt’s contrast has no
    significance mark. The figure reports relative changes and tests each amendment
    against unamended soil.
  snapshot_sha256: 091d01c7d6d7a4cc9b1d2e92fb26eb00ff703fc253068dfdc4cc2c67ee08ec22
  accessed_at: '2026-12-19T00:48:52.874052Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pesticide.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/point-pelee-pesticide-soil-and-passive-sampler-residues/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/point-pelee-pesticide-soil-and-passive-sampler-residues/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/point-pelee-pesticide-soil-and-passive-sampler-residues/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon amendments and pesticide partitioning in former orchard soil at Point
    Pelee
  outcome: supported
  summary: At Point Pelee National Park in Ontario, the authors sampled sandy soil
    from former orchard ground with legacy DDT contamination. The soil used for the
    passive-sampler experiment contained a reported 39 ± 1.8 µg/g total DDT-related
    residues, summed across six isomers of DDT, DDE and DDD. The authors report pH
    7.9 and 3.1% organic matter for this soil. The other field area, at 2.5 ± 0.03
    µg/g, belonged to a separate comparison. The investigators compared unamended
    material from the 39 µg/g soil with three carbon amendments, each at 2.8% by weight.
    Each condition comprised three 10-g dry soil aliquots. After 31 days they analyzed
    residues on a polyoxymethylene sampler in each vial. Each compound’s polymer concentration
    and published partition coefficient supplied its estimated freely dissolved concentration.
    These are laboratory replicates from one field material. Figure 2 gives a 29%
    reduction in the estimated freely dissolved sum of 4,4′-DDT and 4,4′-DDE with
    granular activated carbon relative to unamended soil. This contrast carries the
    figure’s P < 0.05 mark. The reported test across all four treatments was F(3,8)
    = 7.69, P = 0.01. The percentages express availability inferred from the sampler.
    Under the same assay conditions, Figure 2 gives a 19% reduction with Burt’s biochar
    and a 31% reduction with BlueLeaf biochar, each relative to unamended soil. The
    BlueLeaf contrast carries a P < 0.05 mark. The Burt’s contrast has no significance
    mark. The figure reports relative changes and tests each amendment against unamended
    soil.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: point-pelee-pesticide-soil-and-passive-sampler-residues
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Pesticide-contaminated soil lacks a case measuring how carbon amendment changes
    the sampler-derived availability of legacy orchard residues
  description: In sandy soil from a former orchard at Point Pelee, the investigators
    measured pesticide residues on passive polymer samplers. Two of three carbon amendments
    significantly lowered the calculated freely dissolved concentration of 4,4′-DDT
    plus 4,4′-DDE at the 31-day endpoint.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Point Pelee field material and passive-sampler comparisons
    with the significant and nonsignificant results.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all three previous graphs and the reviewed GOLD pesticide soil identity.
  - Give sample count and mass, field soil concentration basis and calculated aqueous
    endpoint.
  - Show both significant comparisons and the nonsignificant 19% result with their
    denominator.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
limitations:
- The four treatment groups contained three assay aliquots each. Only the higher-contamination
  field soil supplied passive samplers.
- The polymer was analyzed directly. Its compound-specific partition coefficients
  give a calculated dissolved concentration. Figure 2 reports percent reduction of
  the summed 4,4′-DDT and 4,4′-DDE relative to unamended soil.
- The measurements address laboratory partitioning. Soil depletion, field efficacy
  and organism uptake are separate endpoints.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T141115Z-martinique-nitisol-field-redox-contrast
  relationship: follows_up
```
