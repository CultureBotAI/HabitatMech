# Surface nitrogen additions and microbial responses in near-stream and upslope riparian forest soil

- Review: 20261219T101839Z-tifton-riparian-tree-stand-soil-and-nitrogen-addition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T10:17:11.677512Z
- Finished UTC: 2026-12-19T10:18:39.067362Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In one Georgia riparian forest, nitrogen addition stimulated denitrification near the stream and produced no significant denitrification response upslope. The six-month soil study also followed microbial carbon, activity and nematode feeding groups.

## Scope And Provenance

The GOLD leaf 7682 names soil beneath a riparian tree stand. Ettema and colleagues sampled a 50-year-old forest beside a stream in the Little River watershed, Georgia. The near-stream zone included a 5–8 m hardwood strip. The upslope soil was 8–10 m from the near-stream soil in the same forest.

Selection: The soil is from a mature riparian tree stand. The previous Maryland, Agali and Pinelands graphs cover separate experiments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b7219549f898347f9d1473c9b79723f23101d82.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.aa6bf27e0e | data/habitats/terrestrial/trees_stand.yaml | generated | riparian tree stand soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.aa6bf27e0e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.aa6bf27e0e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.aa6bf27e0e | The native validation passed. |

## Scientific And Domain Assessments

### Surface nitrogen additions and microbial responses in near-stream and upslope riparian forest soil

evidence: supported. Targets: habitatmech:GOLD.aa6bf27e0e.

The experiment took place in a 50-year-old riparian forest in the Little River watershed near Tifton. The second soil was 8–10 m upslope from the near-stream soil within this forest. The positions describe natural site variation (Ettema et al., site description and discussion). Near-stream and upslope control microcosms averaged 3.5 and 2.7 µg ammonium-N per g of soil, 0.5 and 0.8 µg nitrate-N per g, and 7.3 and 6.2 µg labile organic N per g, respectively. The near-stream controls had significantly more labile organic N and 41% more microbial N (Ettema et al., Results, N pools and pH, Table 1). Ettema et al. compared one large surface addition of inorganic nitrogen, repeated smaller additions, and controls in the near-stream and upslope soils over six months. The two zones belong to one riparian forest (Methods and abstract). Near the stream, denitrification responded to nitrogen supplied in either a single large pulse or repeated smaller pulses. Upslope, nitrogen addition produced no significant stimulation of denitrification (Ettema et al., abstract). In both zones the authors report a slight reduction in basal soil respiration and microbial biomass carbon after nitrogen addition. The accessible abstract supplies directions for both responses without numerical effect sizes or significance values. Nitrogen addition increased fungal activity in both zones. The authors detected no significant response in bacterial activity. These are the activity assays reported by Ettema et al. in the abstract. Over the six-month experiment the authors found no net immobilization of added nitrogen into microbial biomass in either zone (Ettema et al., abstract). The microbial nitrogen difference between the two sets of control soils was a spatial comparison. The companion study in the same soil experiment found a significant increase in bacterial-feeding nematode abundance in both zones after nitrogen addition. Fungal-feeding nematodes showed no significant increase. Bacterivore abundance returned to control levels by the end of six months (Ettema et al., companion abstract and Results).

## Findings

### F1: The existing riparian soil graphs lack the Tifton near-stream and upslope nitrogen-addition comparison

minor / open / confirmed; issue key: tifton-riparian-tree-stand-soil-and-nitrogen-addition.

The two papers support a controlled comparison of soil denitrification, basal respiration, microbial biomass and activity, and free-living soil fauna at one forest.

## Recommended Actions And Acceptance Checks

### ACT1

Add the six-month responses to nitrogen addition in near-stream and upslope riparian tree stand soil near Tifton.

- Preserve the three previous graphs, events and habitat identity.
- Keep control-zone nitrogen pools distinct from N-addition responses and retain the upslope and microbial null results.
- Identify the common experiment behind the two papers.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.aa6bf27e0e; Environmental &gt; Terrestrial &gt; Soil &gt; Riparian zone &gt; Trees stand | supports | The GOLD leaf 7682 names soil beneath a riparian tree stand. Ettema and colleagues sampled a 50-year-old forest beside a stream in the Little River watershed, Georgia. The near-stream zone included a 5–8 m hardwood strip. The upslope soil was 8–10 m from the near-stream soil in the same forest. |
| E2 | doi:10.1016/S0038-0717(99)00071-1; Publisher article, Abstract and Results (N pools and pH, Table 1) and zone differences | supports | The experiment took place in a 50-year-old riparian forest in the Little River watershed near Tifton. The second soil was 8–10 m upslope from the near-stream soil within this forest. The positions describe natural site variation (Ettema et al., site description and discussion). Near-stream and upslope control microcosms averaged 3.5 and 2.7 µg ammonium-N per g of soil, 0.5 and 0.8 µg nitrate-N per g, and 7.3 and 6.2 µg labile organic N per g, respectively. The near-stream controls had significantly more labile organic N and 41% more microbial N (Ettema et al., Results, N pools and pH, Table 1). Near the stream, denitrification responded to nitrogen supplied in either a single large pulse or repeated smaller pulses. Upslope, nitrogen addition produced no significant stimulation of denitrification (Ettema et al., abstract). |
| E3 | doi:10.1016/S0038-0717(99)00071-1; Ettema, Lowrance and Coleman, author abstract in USDA National Agricultural Library record via AGRIS | supports | In both zones the authors report a slight reduction in basal soil respiration and microbial biomass carbon after nitrogen addition. The accessible abstract supplies directions for both responses without numerical effect sizes or significance values. Nitrogen addition increased fungal activity in both zones. The authors detected no significant response in bacterial activity. These are the activity assays reported by Ettema et al. in the abstract. Over the six-month experiment the authors found no net immobilization of added nitrogen into microbial biomass in either zone (Ettema et al., abstract). The microbial nitrogen difference between the two sets of control soils was a spatial comparison. |
| E4 | doi:10.1016/S0038-0717(99)00072-3; Companion article, Site description, Results referring to Table 1, and abstract | supports | Ettema et al. compared one large surface addition of inorganic nitrogen, repeated smaller additions, and controls in the near-stream and upslope soils over six months. The two zones belong to one riparian forest (Methods and abstract). The companion study in the same soil experiment found a significant increase in bacterial-feeding nematode abundance in both zones after nitrogen addition. Fungal-feeding nematodes showed no significant increase. Bacterivore abundance returned to control levels by the end of six months (Ettema et al., companion abstract and Results). |
| E5 | doi:10.1016/S0038-0717(99)00072-3; USDA ARS publication 103031, coauthor technical abstract | supports | The companion study in the same soil experiment found a significant increase in bacterial-feeding nematode abundance in both zones after nitrogen addition. Fungal-feeding nematodes showed no significant increase. Bacterivore abundance returned to control levels by the end of six months (Ettema et al., companion abstract and Results). |
| E6 | reviews/structured/20261218T013151Z-agali-riparian-alder-soil-water-and-methane-flux/review.yaml; Agali alder-stand source and its retained scope | supports | Preserves the prior Agali observations and adds an independent experiment on soil from Georgia. |

## Limits And Additional Notes

- The two papers report different measurements from the same six-month experiment at one forest. The accessible primary sections do not give the number of independent microcosms in each zone and treatment, assay replication or uncertainty for the reported zone means.
- Complete removal of the added nitrogen by denitrification was the authors’ balance interpretation. The accessible sections do not report direct tracing of the fate of all added nitrogen.
- A temporary rise in bacterial production and predation as the cause of declining bacterivore abundance were proposed explanations. The measured bacterial activity response was nonsignificant.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T101839Z-tifton-riparian-tree-stand-soil-and-nitrogen-addition
kind: record
repository: CultureBotAI/HabitatMech
title: Surface nitrogen additions and microbial responses in near-stream and upslope
  riparian forest soil
started_at: '2026-12-19T10:17:11.677512Z'
finished_at: '2026-12-19T10:18:39.067362Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the publisher-indexed original site descriptions,
    abstracts and Results excerpts, the Table 1 numbers as printed in the Results,
    and the USDA coauthor abstract for the companion study. Separate readers checked
    both original papers.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In one Georgia riparian forest, nitrogen addition stimulated denitrification
  near the stream and produced no significant denitrification response upslope. The
  six-month soil study also followed microbial carbon, activity and nematode feeding
  groups.
source:
  git_revision: 9b7219549f898347f9d1473c9b79723f23101d82
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/trees_stand.yaml
    sha256: e56dab693ada0a4729fb5c67f5a88418e410cde7790aca3f78eab125130bf378
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T013151Z-agali-riparian-alder-soil-water-and-methane-flux/review.yaml
    sha256: 3cb063922c70ab736ffa5f98606db606c95436e76c4e8aa386dc992ede1c0b9d
    role: context
targets:
- target_id: habitatmech:GOLD.aa6bf27e0e
  label: riparian tree stand soil
  path: data/habitats/terrestrial/trees_stand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative study graph
scope:
  description: The GOLD leaf 7682 names soil beneath a riparian tree stand. Ettema
    and colleagues sampled a 50-year-old forest beside a stream in the Little River
    watershed, Georgia. The near-stream zone included a 5–8 m hardwood strip. The
    upslope soil was 8–10 m from the near-stream soil in the same forest.
  selection: The soil is from a mature riparian tree stand. The previous Maryland,
    Agali and Pinelands graphs cover separate experiments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.aa6bf27e0e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.aa6bf27e0e
  locator: Environmental > Terrestrial > Soil > Riparian zone > Trees stand
  summary: The GOLD leaf 7682 names soil beneath a riparian tree stand. Ettema and
    colleagues sampled a 50-year-old forest beside a stream in the Little River watershed,
    Georgia. The near-stream zone included a 5–8 m hardwood strip. The upslope soil
    was 8–10 m from the near-stream soil in the same forest.
  snapshot_sha256: e56dab693ada0a4729fb5c67f5a88418e410cde7790aca3f78eab125130bf378
  accessed_at: '2026-12-19T10:18:39.067362Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.1016/S0038-0717(99)00071-1
  locator: Publisher article, Abstract and Results (N pools and pH, Table 1) and zone
    differences
  summary: The experiment took place in a 50-year-old riparian forest in the Little
    River watershed near Tifton. The second soil was 8–10 m upslope from the near-stream
    soil within this forest. The positions describe natural site variation (Ettema
    et al., site description and discussion). Near-stream and upslope control microcosms
    averaged 3.5 and 2.7 µg ammonium-N per g of soil, 0.5 and 0.8 µg nitrate-N per
    g, and 7.3 and 6.2 µg labile organic N per g, respectively. The near-stream controls
    had significantly more labile organic N and 41% more microbial N (Ettema et al.,
    Results, N pools and pH, Table 1). Near the stream, denitrification responded
    to nitrogen supplied in either a single large pulse or repeated smaller pulses.
    Upslope, nitrogen addition produced no significant stimulation of denitrification
    (Ettema et al., abstract).
  snapshot_sha256: fb6735d2abd2d7ce87402ae0ddf3ca94280a8d1ba6e76de529bfcb776b4632e4
  accessed_at: '2026-12-19T10:18:39.067362Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1016/S0038-0717(99)00071-1
  locator: Ettema, Lowrance and Coleman, author abstract in USDA National Agricultural
    Library record via AGRIS
  summary: In both zones the authors report a slight reduction in basal soil respiration
    and microbial biomass carbon after nitrogen addition. The accessible abstract
    supplies directions for both responses without numerical effect sizes or significance
    values. Nitrogen addition increased fungal activity in both zones. The authors
    detected no significant response in bacterial activity. These are the activity
    assays reported by Ettema et al. in the abstract. Over the six-month experiment
    the authors found no net immobilization of added nitrogen into microbial biomass
    in either zone (Ettema et al., abstract). The microbial nitrogen difference between
    the two sets of control soils was a spatial comparison.
  snapshot_sha256: 7059301dc611a0cdd1c3236dd98950b18f414362015b3b6af6138714babcc2af
  accessed_at: '2026-12-19T10:18:39.067362Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.1016/S0038-0717(99)00072-3
  locator: Companion article, Site description, Results referring to Table 1, and
    abstract
  summary: Ettema et al. compared one large surface addition of inorganic nitrogen,
    repeated smaller additions, and controls in the near-stream and upslope soils
    over six months. The two zones belong to one riparian forest (Methods and abstract).
    The companion study in the same soil experiment found a significant increase in
    bacterial-feeding nematode abundance in both zones after nitrogen addition. Fungal-feeding
    nematodes showed no significant increase. Bacterivore abundance returned to control
    levels by the end of six months (Ettema et al., companion abstract and Results).
  snapshot_sha256: 78132c17a6ad4916f0763bebbc35b637aac0c4ee63532e1fb1610a0613ff180f
  accessed_at: '2026-12-19T10:18:39.067362Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: doi:10.1016/S0038-0717(99)00072-3
  locator: USDA ARS publication 103031, coauthor technical abstract
  summary: The companion study in the same soil experiment found a significant increase
    in bacterial-feeding nematode abundance in both zones after nitrogen addition.
    Fungal-feeding nematodes showed no significant increase. Bacterivore abundance
    returned to control levels by the end of six months (Ettema et al., companion
    abstract and Results).
  snapshot_sha256: 6788abfdd8fc1fd273279268155a5424b5de45c22828e4143e77e3af65a06fb4
  accessed_at: '2026-12-19T10:18:39.067362Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261218T013151Z-agali-riparian-alder-soil-water-and-methane-flux/review.yaml
  locator: Agali alder-stand source and its retained scope
  summary: Preserves the prior Agali observations and adds an independent experiment
    on soil from Georgia.
  snapshot_sha256: 3cb063922c70ab736ffa5f98606db606c95436e76c4e8aa386dc992ede1c0b9d
  accessed_at: '2026-12-19T10:18:39.067362Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/trees_stand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/tifton-riparian-tree-stand-soil-and-nitrogen-addition/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/tifton-riparian-tree-stand-soil-and-nitrogen-addition/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/tifton-riparian-tree-stand-soil-and-nitrogen-addition/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Surface nitrogen additions and microbial responses in near-stream and upslope
    riparian forest soil
  outcome: supported
  summary: The experiment took place in a 50-year-old riparian forest in the Little
    River watershed near Tifton. The second soil was 8–10 m upslope from the near-stream
    soil within this forest. The positions describe natural site variation (Ettema
    et al., site description and discussion). Near-stream and upslope control microcosms
    averaged 3.5 and 2.7 µg ammonium-N per g of soil, 0.5 and 0.8 µg nitrate-N per
    g, and 7.3 and 6.2 µg labile organic N per g, respectively. The near-stream controls
    had significantly more labile organic N and 41% more microbial N (Ettema et al.,
    Results, N pools and pH, Table 1). Ettema et al. compared one large surface addition
    of inorganic nitrogen, repeated smaller additions, and controls in the near-stream
    and upslope soils over six months. The two zones belong to one riparian forest
    (Methods and abstract). Near the stream, denitrification responded to nitrogen
    supplied in either a single large pulse or repeated smaller pulses. Upslope, nitrogen
    addition produced no significant stimulation of denitrification (Ettema et al.,
    abstract). In both zones the authors report a slight reduction in basal soil respiration
    and microbial biomass carbon after nitrogen addition. The accessible abstract
    supplies directions for both responses without numerical effect sizes or significance
    values. Nitrogen addition increased fungal activity in both zones. The authors
    detected no significant response in bacterial activity. These are the activity
    assays reported by Ettema et al. in the abstract. Over the six-month experiment
    the authors found no net immobilization of added nitrogen into microbial biomass
    in either zone (Ettema et al., abstract). The microbial nitrogen difference between
    the two sets of control soils was a spatial comparison. The companion study in
    the same soil experiment found a significant increase in bacterial-feeding nematode
    abundance in both zones after nitrogen addition. Fungal-feeding nematodes showed
    no significant increase. Bacterivore abundance returned to control levels by the
    end of six months (Ettema et al., companion abstract and Results).
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: tifton-riparian-tree-stand-soil-and-nitrogen-addition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing riparian soil graphs lack the Tifton near-stream and upslope
    nitrogen-addition comparison
  description: The two papers support a controlled comparison of soil denitrification,
    basal respiration, microbial biomass and activity, and free-living soil fauna
    at one forest.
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
  - habitatmech:GOLD.aa6bf27e0e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the six-month responses to nitrogen addition in near-stream and
    upslope riparian tree stand soil near Tifton.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three previous graphs, events and habitat identity.
  - Keep control-zone nitrogen pools distinct from N-addition responses and retain
    the upslope and microbial null results.
  - Identify the common experiment behind the two papers.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative study graph
limitations:
- The two papers report different measurements from the same six-month experiment
  at one forest. The accessible primary sections do not give the number of independent
  microcosms in each zone and treatment, assay replication or uncertainty for the
  reported zone means.
- Complete removal of the added nitrogen by denitrification was the authors’ balance
  interpretation. The accessible sections do not report direct tracing of the fate
  of all added nitrogen.
- A temporary rise in bacterial production and predation as the cause of declining
  bacterivore abundance were proposed explanations. The measured bacterial activity
  response was nonsignificant.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T013151Z-agali-riparian-alder-soil-water-and-methane-flux
  relationship: Preserves the prior Agali observations and adds an independent experiment
    on soil from Georgia.
```
