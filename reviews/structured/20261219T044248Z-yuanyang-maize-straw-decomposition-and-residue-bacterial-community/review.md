# Microbial succession on maize harvest residues decomposing in agricultural soils

- Review: 20261219T044248Z-yuanyang-maize-straw-decomposition-and-residue-bacterial-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:40:18.318892Z
- Finished UTC: 2026-12-19T04:42:48.466096Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bacterial abundance in buried maize harvest residue at Yuanyang peaked earlier than in the surrounding soil. The residue community became richer over the sampling period while the soil indices showed no detected change. An independent field transplant recorded a decline in total residue microbial phospholipids in the black-soil cell at Yingtan.

## Scope And Provenance

The native agricultural waste material definition includes harvest waste. Wang et al. identified the recovered Yuanyang material as mature maize stalk and leaf residue, separately sampling surrounding field soil. Sun et al. measured microbial lipids in maize straw recovered from soil at three other agricultural experimental stations. These are independent examples of one material class within the broader native record. The time series combine decomposition age and changing field conditions. The three-station study has one site per climatic region. Its phospholipid concentrations are biomass estimates for recovered material. Remaining mass does not partition loss among microorganisms, leaching or fragmentation. The Yuanyang numerical microbial index values and uncertainties were unavailable in the inspected abstract.

Selection: The native agricultural waste material definition includes harvest waste. Wang et al. identified the recovered Yuanyang material as mature maize stalk and leaf residue, separately sampling surrounding field soil. Sun et al. measured microbial lipids in maize straw recovered from soil at three other agricultural experimental stations. These are independent examples of one material class within the broader native record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2a940211db4184c5ba8bfdc5f8997c76a3a9ea85.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000371 | data/habitats/engineered/agricultural_waste_material.yaml | generated | agricultural waste material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000371 | The native validation passed. |
| overlay | passed | True | ENVO:01000371 | The native validation passed. |
| strict | passed | True | ENVO:01000371 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial succession on maize harvest residues decomposing in agricultural soils

evidence: supported. Targets: ENVO:01000371.

Wang et al., Chinese and English primary abstracts, Methods. Mature maize stalk and leaf residue was buried between wheat rows at Yuanyang, Henan, in October 2014. Residue recovered from mesh bags and the surrounding field soil were evaluated as separate materials. The study followed the mature plant residue for 12 months. Wang et al., primary abstract, Results. The residue lost 19.2%, 32.9%, 44.2%, 52.2%, 66.8% and 73.8% of initial dry mass after 1, 2, 4, 7, 10 and 12 months, respectively. The authors identified the first two months as the period of most rapid decomposition. These observations measure mass of the recovered plant material. Wang et al., primary abstract, Methods and Results. The bacterial abundance indicator increased after burial and peaked on recovered straw at month 4. The corresponding peak in the separately sampled soil occurred at month 7. The Chinese abstract identifies microbial measurements at 0, 2, 4, 7 and 12 months. It supplies neither a numerical effect size nor the number of independent bags or field plots. Wang et al., primary abstract, Results. Observed operational-taxonomic-unit richness, the ACE and Chao1 estimators and Shannon diversity increased over the residue series. The reported Simpson index decreased. The authors detected no significant time-related changes in those indices in the surrounding soil. The index values and per-date pairwise tests were unavailable in the inspected abstract. Sun et al. (2013), Fig. 2 and Results. At Yingtan, the total microbial phospholipid concentration in straw recovered from the black-soil cell was approximately 1110 nmol/g at 0.5 years, 700 at 1 year and 310 at 2 years (figure estimates). The authors report the latter two means as 62.7% and 26.8% of the half-year mean. Three separately collected bags supplied each soil-by-station mean at each time. Sun et al. (2013), Results and Fig. 2. Across the nine soil-by-site means for total microbial phospholipids on residue, the coefficient of variation fell from 48.1% at 0.5 years to 26.9% at 1 year and 22.4% at 2 years. The design had one black, one Chao and one red soil cell at each of Hailun, Fengqiu and Yingtan. The 81 recovered bags sampled these cells at three times.

## Findings

### F1: Existing harvest-waste graphs lack a direct assay of the microbial community in the recovered residue

minor / open / confirmed; issue key: yuanyang-maize-straw-decomposition-and-residue-bacterial-community.

The Nebraska surface-residue experiment measures erosion under different amounts of material. The independent dairy-manure laboratory graph concerns bulk methane released during incubation. Add field observations of residue-associated bacterial abundance, alpha diversity and total microbial phospholipids. Distinguish the receiving soil samples, recovered residue mass and single-cell design.

## Recommended Actions And Acceptance Checks

### ACT1

Add field observations of residue-associated bacterial abundance, alpha diversity and total microbial phospholipids. Distinguish the receiving soil samples, recovered residue mass and single-cell design.

- Preserve GOLD 4908 and PREGO ENVO:00002265 with their different assertion units.
- Separate residue microbiota from soil indices, and physical mass loss from direct community assays.
- Check the nine cells, the repeated sampling by date and the 81 separately recovered bags.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:01000371; Source attestations and preceding field comparisons. | supports | The native agricultural waste material definition includes harvest waste. Wang et al. identified the recovered Yuanyang material as mature maize stalk and leaf residue, separately sampling surrounding field soil. Sun et al. measured microbial lipids in maize straw recovered from soil at three other agricultural experimental stations. These are independent examples of one material class within the broader native record. |
| E2 | PMID:23524671; Experimental setup, Fig. 2 and PLFA results for residue in the three-station field experiment. | supports | Sun et al. (2013), Fig. 2 and Results. At Yingtan, the total microbial phospholipid concentration in straw recovered from the black-soil cell was approximately 1110 nmol/g at 0.5 years, 700 at 1 year and 310 at 2 years (figure estimates). The authors report the latter two means as 62.7% and 26.8% of the half-year mean. Three separately collected bags supplied each soil-by-station mean at each time. |
| E3 | PMID:23524671; Published Fig. 2, total bar height for the Yingtan black-soil treatment at each time. | supports | Sun et al. (2013), Results and Fig. 2. Across the nine soil-by-site means for total microbial phospholipids on residue, the coefficient of variation fell from 48.1% at 0.5 years to 26.9% at 1 year and 22.4% at 2 years. The design had one black, one Chao and one red soil cell at each of Hailun, Fengqiu and Yingtan. The 81 recovered bags sampled these cells at three times. |
| E4 | DOI:10.11674/zwyf.20242; Yuanyang authors’ primary abstracts in Chinese and English, Methods and Results. | supports | Wang et al., primary abstract, Results. The residue lost 19.2%, 32.9%, 44.2%, 52.2%, 66.8% and 73.8% of initial dry mass after 1, 2, 4, 7, 10 and 12 months, respectively. The authors identified the first two months as the period of most rapid decomposition. These observations measure mass of the recovered plant material. Wang et al., primary abstract, Methods and Results. The bacterial abundance indicator increased after burial and peaked on recovered straw at month 4. The corresponding peak in the separately sampled soil occurred at month 7. The Chinese abstract identifies microbial measurements at 0, 2, 4, 7 and 12 months. It supplies neither a numerical effect size nor the number of independent bags or field plots. Wang et al., primary abstract, Results. Observed operational-taxonomic-unit richness, the ACE and Chao1 estimators and Shannon diversity increased over the residue series. The reported Simpson index decreased. The authors detected no significant time-related changes in those indices in the surrounding soil. The index values and per-date pairwise tests were unavailable in the inspected abstract. |
| E5 | reviews/structured/20261216T211953Z-nebraska-corn-residue-soil-erosion/review.yaml; Previous reviewed field experiment. | supports | The Nebraska surface-residue experiment measures erosion under different amounts of material. The independent dairy-manure laboratory graph concerns bulk methane released during incubation. |

## Limits And Additional Notes

- At Yuanyang, mature maize stalks and leaves were buried in a winter-wheat field in October 2014 and followed for a year. The Chinese primary abstract identifies five microbial sampling dates. It gives no bag or plot replicate count. In the independent three-station study, three bags were collected per soil, site and time from one cell for each soil type at each station. The 81 bags span nine cells and three retrieval dates.
- The time series combine decomposition age and changing field conditions. The three-station study has one site per climatic region. Its phospholipid concentrations are biomass estimates for recovered material. Remaining mass does not partition loss among microorganisms, leaching or fragmentation. The Yuanyang numerical microbial index values and uncertainties were unavailable in the inspected abstract.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T044248Z-yuanyang-maize-straw-decomposition-and-residue-bacterial-community
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial succession on maize harvest residues decomposing in agricultural
  soils
started_at: '2026-12-19T04:40:18.318892Z'
finished_at: '2026-12-19T04:42:48.466096Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers separately checked the three-station Fig. 2, values
    normalized to the half-year sample, cell and bag counts, and the Table 1 versus
    Table 2 model denominators. The two language versions of the Yuanyang primary
    abstract were compared for material, dates and scope.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bacterial abundance in buried maize harvest residue at Yuanyang peaked earlier
  than in the surrounding soil. The residue community became richer over the sampling
  period while the soil indices showed no detected change. An independent field transplant
  recorded a decline in total residue microbial phospholipids in the black-soil cell
  at Yingtan.
source:
  git_revision: 2a940211db4184c5ba8bfdc5f8997c76a3a9ea85
  state: git_commit
  inputs:
  - path: data/habitats/engineered/agricultural_waste_material.yaml
    sha256: e9bb328e551e93656e3af65c9ce8be438b42658f1cf32d009452fcf3bb0fefc7
    role: target
  - path: reviews/structured/20261216T211953Z-nebraska-corn-residue-soil-erosion/review.yaml
    sha256: 59cf315685612db0e941e803ca5ae78d64031e94a803b9e4d7192bf06e87e54b
    role: context
targets:
- target_id: ENVO:01000371
  label: agricultural waste material
  path: data/habitats/engineered/agricultural_waste_material.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Authoritative study graph
scope:
  description: The native agricultural waste material definition includes harvest
    waste. Wang et al. identified the recovered Yuanyang material as mature maize
    stalk and leaf residue, separately sampling surrounding field soil. Sun et al.
    measured microbial lipids in maize straw recovered from soil at three other agricultural
    experimental stations. These are independent examples of one material class within
    the broader native record. The time series combine decomposition age and changing
    field conditions. The three-station study has one site per climatic region. Its
    phospholipid concentrations are biomass estimates for recovered material. Remaining
    mass does not partition loss among microorganisms, leaching or fragmentation.
    The Yuanyang numerical microbial index values and uncertainties were unavailable
    in the inspected abstract.
  selection: The native agricultural waste material definition includes harvest waste.
    Wang et al. identified the recovered Yuanyang material as mature maize stalk and
    leaf residue, separately sampling surrounding field soil. Sun et al. measured
    microbial lipids in maize straw recovered from soil at three other agricultural
    experimental stations. These are independent examples of one material class within
    the broader native record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000371
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:01000371
  locator: Source attestations and preceding field comparisons.
  summary: The native agricultural waste material definition includes harvest waste.
    Wang et al. identified the recovered Yuanyang material as mature maize stalk and
    leaf residue, separately sampling surrounding field soil. Sun et al. measured
    microbial lipids in maize straw recovered from soil at three other agricultural
    experimental stations. These are independent examples of one material class within
    the broader native record.
  snapshot_sha256: e9bb328e551e93656e3af65c9ce8be438b42658f1cf32d009452fcf3bb0fefc7
  accessed_at: '2026-12-19T04:42:48.466096Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:23524671
  locator: Experimental setup, Fig. 2 and PLFA results for residue in the three-station
    field experiment.
  summary: Sun et al. (2013), Fig. 2 and Results. At Yingtan, the total microbial
    phospholipid concentration in straw recovered from the black-soil cell was approximately
    1110 nmol/g at 0.5 years, 700 at 1 year and 310 at 2 years (figure estimates).
    The authors report the latter two means as 62.7% and 26.8% of the half-year mean.
    Three separately collected bags supplied each soil-by-station mean at each time.
  snapshot_sha256: 279542c0fb1085684a70d86bc1cd9b931f230620fe529b7446cde725826b6d8c
  accessed_at: '2026-12-19T04:42:48.466096Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:23524671
  locator: Published Fig. 2, total bar height for the Yingtan black-soil treatment
    at each time.
  summary: Sun et al. (2013), Results and Fig. 2. Across the nine soil-by-site means
    for total microbial phospholipids on residue, the coefficient of variation fell
    from 48.1% at 0.5 years to 26.9% at 1 year and 22.4% at 2 years. The design had
    one black, one Chao and one red soil cell at each of Hailun, Fengqiu and Yingtan.
    The 81 recovered bags sampled these cells at three times.
  snapshot_sha256: 36bb9749090d8770965cedf4406f2ab016efeda673ed4badc6ea4a68839451ec
  accessed_at: '2026-12-19T04:42:48.466096Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.11674/zwyf.20242
  locator: Yuanyang authors’ primary abstracts in Chinese and English, Methods and
    Results.
  summary: Wang et al., primary abstract, Results. The residue lost 19.2%, 32.9%,
    44.2%, 52.2%, 66.8% and 73.8% of initial dry mass after 1, 2, 4, 7, 10 and 12
    months, respectively. The authors identified the first two months as the period
    of most rapid decomposition. These observations measure mass of the recovered
    plant material. Wang et al., primary abstract, Methods and Results. The bacterial
    abundance indicator increased after burial and peaked on recovered straw at month
    4. The corresponding peak in the separately sampled soil occurred at month 7.
    The Chinese abstract identifies microbial measurements at 0, 2, 4, 7 and 12 months.
    It supplies neither a numerical effect size nor the number of independent bags
    or field plots. Wang et al., primary abstract, Results. Observed operational-taxonomic-unit
    richness, the ACE and Chao1 estimators and Shannon diversity increased over the
    residue series. The reported Simpson index decreased. The authors detected no
    significant time-related changes in those indices in the surrounding soil. The
    index values and per-date pairwise tests were unavailable in the inspected abstract.
  snapshot_sha256: 566b4c12f61d8e410f59010e9f9eb7a1daca8f59de346c80db122156831fb74c
  accessed_at: '2026-12-19T04:42:48.466096Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261216T211953Z-nebraska-corn-residue-soil-erosion/review.yaml
  locator: Previous reviewed field experiment.
  summary: The Nebraska surface-residue experiment measures erosion under different
    amounts of material. The independent dairy-manure laboratory graph concerns bulk
    methane released during incubation.
  snapshot_sha256: 59cf315685612db0e941e803ca5ae78d64031e94a803b9e4d7192bf06e87e54b
  accessed_at: '2026-12-19T04:42:48.466096Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/agricultural_waste_material.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/yuanyang-maize-straw-decomposition-and-residue-bacterial-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/yuanyang-maize-straw-decomposition-and-residue-bacterial-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/yuanyang-maize-straw-decomposition-and-residue-bacterial-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial succession on maize harvest residues decomposing in agricultural
    soils
  outcome: supported
  summary: Wang et al., Chinese and English primary abstracts, Methods. Mature maize
    stalk and leaf residue was buried between wheat rows at Yuanyang, Henan, in October
    2014. Residue recovered from mesh bags and the surrounding field soil were evaluated
    as separate materials. The study followed the mature plant residue for 12 months.
    Wang et al., primary abstract, Results. The residue lost 19.2%, 32.9%, 44.2%,
    52.2%, 66.8% and 73.8% of initial dry mass after 1, 2, 4, 7, 10 and 12 months,
    respectively. The authors identified the first two months as the period of most
    rapid decomposition. These observations measure mass of the recovered plant material.
    Wang et al., primary abstract, Methods and Results. The bacterial abundance indicator
    increased after burial and peaked on recovered straw at month 4. The corresponding
    peak in the separately sampled soil occurred at month 7. The Chinese abstract
    identifies microbial measurements at 0, 2, 4, 7 and 12 months. It supplies neither
    a numerical effect size nor the number of independent bags or field plots. Wang
    et al., primary abstract, Results. Observed operational-taxonomic-unit richness,
    the ACE and Chao1 estimators and Shannon diversity increased over the residue
    series. The reported Simpson index decreased. The authors detected no significant
    time-related changes in those indices in the surrounding soil. The index values
    and per-date pairwise tests were unavailable in the inspected abstract. Sun et
    al. (2013), Fig. 2 and Results. At Yingtan, the total microbial phospholipid concentration
    in straw recovered from the black-soil cell was approximately 1110 nmol/g at 0.5
    years, 700 at 1 year and 310 at 2 years (figure estimates). The authors report
    the latter two means as 62.7% and 26.8% of the half-year mean. Three separately
    collected bags supplied each soil-by-station mean at each time. Sun et al. (2013),
    Results and Fig. 2. Across the nine soil-by-site means for total microbial phospholipids
    on residue, the coefficient of variation fell from 48.1% at 0.5 years to 26.9%
    at 1 year and 22.4% at 2 years. The design had one black, one Chao and one red
    soil cell at each of Hailun, Fengqiu and Yingtan. The 81 recovered bags sampled
    these cells at three times.
  target_ids:
  - ENVO:01000371
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: yuanyang-maize-straw-decomposition-and-residue-bacterial-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Existing harvest-waste graphs lack a direct assay of the microbial community
    in the recovered residue
  description: The Nebraska surface-residue experiment measures erosion under different
    amounts of material. The independent dairy-manure laboratory graph concerns bulk
    methane released during incubation. Add field observations of residue-associated
    bacterial abundance, alpha diversity and total microbial phospholipids. Distinguish
    the receiving soil samples, recovered residue mass and single-cell design.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000371
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field observations of residue-associated bacterial abundance, alpha
    diversity and total microbial phospholipids. Distinguish the receiving soil samples,
    recovered residue mass and single-cell design.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve GOLD 4908 and PREGO ENVO:00002265 with their different assertion units.
  - Separate residue microbiota from soil indices, and physical mass loss from direct
    community assays.
  - Check the nine cells, the repeated sampling by date and the 81 separately recovered
    bags.
  target_ids:
  - ENVO:01000371
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Authoritative study graph
limitations:
- At Yuanyang, mature maize stalks and leaves were buried in a winter-wheat field
  in October 2014 and followed for a year. The Chinese primary abstract identifies
  five microbial sampling dates. It gives no bag or plot replicate count. In the independent
  three-station study, three bags were collected per soil, site and time from one
  cell for each soil type at each station. The 81 bags span nine cells and three retrieval
  dates.
- The time series combine decomposition age and changing field conditions. The three-station
  study has one site per climatic region. Its phospholipid concentrations are biomass
  estimates for recovered material. Remaining mass does not partition loss among microorganisms,
  leaching or fragmentation. The Yuanyang numerical microbial index values and uncertainties
  were unavailable in the inspected abstract.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T211953Z-nebraska-corn-residue-soil-erosion
  relationship: The Nebraska surface-residue experiment measures erosion under different
    amounts of material. The independent dairy-manure laboratory graph concerns bulk
    methane released during incubation.
```
