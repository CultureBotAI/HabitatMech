# Review bicarbonate uptake on sand ciliates from Nivå Bay

- Review: 20261219T064040Z-niva-bay-sand-ciliate-and-associated-bicarbonate
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T06:39:31.455721Z
- Finished UTC: 2026-12-19T06:40:40.381786Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Dorsal bacteria on Kentrophoros from Danish sand accumulated labeled sulfur and incorporated bicarbonate. Bicarbonate incorporation was highest under low oxygen without added sulfur substrate. Later natural isotope measurements on ciliate-associated bacteria from Elba and France provide a separate comparison.

## Scope And Provenance

Natural thin bacterial layer on identified Kentrophoros from Nivå Bay sandy sediment, its sulfur and bicarbonate tracer responses, and a separately localized carbon isotope comparison on symbiont H.

Selection: The 37 later BioSamples name Kentrophoros-associated communities. The five Nivå Bay samples map to five project entries with PMID 31239380. These are later archive accessions. Fenchel and Finlay's 1988 field material predates them. Seah et al. independently collected Nivå material in 2016. Their protein isotope measurements for symbiont H came from Elba and France. The Danish BioSample accessions are Gb0147648, Gb0147649, Gb0150869, Gb0150870 and Gb0150871.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.23389b02b4 | data/habitats/host_associated/ciliates.yaml | generated | ciliate protist-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.23389b02b4 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.23389b02b4 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.23389b02b4 | The native validation passed. |

## Scientific And Domain Assessments

### Tracer incorporation on sand ciliates from Nivå Bay

evidence: supported. Targets: habitatmech:GOLD.23389b02b4.

Fenchel and Finlay, Table 1, p. 85. In the dark bicarbonate tracer experiment, mean silver-grain densities were 0.35, 0.11 and 0.07 grains per square micrometre at 5% atmospheric oxygen saturation with no added substrate, with sulfide and with thiosulfate, respectively. Under anoxia the mean was 0.01. The table reports relative standard deviations of 27%, 38%, 27% and 40%. It presents one of three experiments, averaging 3–5 ciliate cells. The two other experiments were described as similar. It gives no treatment-level statistical test. Fig. 10 illustrates a K. latum cell.

## Findings

### F1: The ciliate host record lacks a measured response on its extracellular bacterial layer

minor / open / confirmed; issue key: niva-bay-sand-ciliate-and-associated-bicarbonate.

Dorsal bacteria on Kentrophoros from Danish sand accumulated labeled sulfur and incorporated bicarbonate. Bicarbonate incorporation was highest under low oxygen without added sulfur substrate. Later natural isotope measurements on ciliate-associated bacteria from Elba and France provide a separate comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the original Danish sediment-ciliate experiment and name the separate Elba and France isotope comparison.

- Bind cortical material to the named primary studies and distinguish the two collection periods.
- Read back the four silver-grain densities, dispersions and biomass-normalized estimates.
- Record the natural isotope sites, eight observations, and independence from the 1989 Danish experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.23389b02b4; Host-associated &gt; Protists &gt; Ciliates; three coalesced nodes | supports | The 37 later BioSamples name Kentrophoros-associated communities. The five Nivå Bay samples map to five project entries with PMID 31239380. These are later archive accessions. Fenchel and Finlay's 1988 field material predates them. Seah et al. independently collected Nivå material in 2016. Their protein isotope measurements for symbiont H came from Elba and France. The Danish BioSample accessions are Gb0147648, Gb0147649, Gb0150869, Gb0150870 and Gb0150871. |
| E2 | GOLD:Gb0147648; Five Danish BioSamples with their five archived project rows and publication PMID | supports | The 37 later BioSamples name Kentrophoros-associated communities. The five Nivå Bay samples map to five project entries with PMID 31239380. These are later archive accessions. Fenchel and Finlay's 1988 field material predates them. Seah et al. independently collected Nivå material in 2016. Their protein isotope measurements for symbiont H came from Elba and France. The Danish BioSample accessions are Gb0147648, Gb0147649, Gb0150869, Gb0150870 and Gb0150871. |
| E3 | https://www.vliz.be/imisdocs/publications/262406.pdf; Study locality, morphology, Figs. 1–5 | supports | Fenchel and Finlay, pp. 76–81, Figs. 1–5. In spring and summer 1988 the authors collected Kentrophoros from well-sorted sandy sediment at Nivå Bay, Denmark. The ciliated ventral surface usually faced the substrate. A single layer of bacterial rods covered most of the dorsal surface, at a reported mean density of 0.75 bacteria per square micrometre. The morphology of most specimens resembled K. fasciolata, and a further form resembled K. latum. The number of independent sediment samples is unspecified. The tracer series did not quantify a separate ventral bacterial layer. |
| E4 | https://www.vliz.be/imisdocs/publications/262406.pdf; Figs. 8–9 and sulfur tracer Results | supports | Fenchel and Finlay, pp. 83–85, Figs. 8 and 9. The sulfur-35 autoradiograph in Fig. 9 shows K. fasciolata after exposure to labeled sulfide. Other ciliates included in the same experiment showed no significant signal above the preparation background. Because sulfide concentration in the test water was not measured, the sulfur-35 result establishes accumulation qualitatively. It does not give an oxidation rate. |
| E5 | https://www.vliz.be/imisdocs/publications/262406.pdf; Methods, pp. 77–78 | supports | Fenchel and Finlay, pp. 77–78, 83–85. Ciliates were taken from the field sediment immediately before the bicarbonate experiments. The authors examined the labeled cells by autoradiography and counted silver grains per surface area. The measured material was the ciliate with attached bacteria. The sediment community itself was not the experimental unit. |
| E6 | https://www.vliz.be/imisdocs/publications/262406.pdf; Table 1 and Figs. 9–10 | supports | Fenchel and Finlay, Table 1, p. 85. In the dark bicarbonate tracer experiment, mean silver-grain densities were 0.35, 0.11 and 0.07 grains per square micrometre at 5% atmospheric oxygen saturation with no added substrate, with sulfide and with thiosulfate, respectively. Under anoxia the mean was 0.01. The table reports relative standard deviations of 27%, 38%, 27% and 40%. It presents one of three experiments, averaging 3–5 ciliate cells. The two other experiments were described as similar. It gives no treatment-level statistical test. Fig. 10 illustrates a K. latum cell. |
| E7 | https://www.vliz.be/imisdocs/publications/262406.pdf; Table 1, bicarbonate Results and growth calculation | supports | Fenchel and Finlay, carbon uptake Results and Table 1. For the same four conditions, estimated incorporation per unit bacterial carbon was 0.117, 0.037, 0.013 and 0.002 per hour. This calculation uses autoradiographic grain counts and an assumed carbon fraction of wet biomass after accounting for stored sulfur. The authors distinguish the highest group mean (11.7% per hour) from a maximum observation (13.3% per hour). Bicarbonate incorporation alone does not establish the carbon source sustaining growth. |
| E8 | DOI:10.1128/mBio.01112-19; Fig. 6, protein isotope Results and sample counts | supports | Seah et al., stable isotope Results, Fig. 6 and Methods. The investigators also collected Kentrophoros at Nivå Bay in 2016. Their natural carbon-isotope fingerprints for symbiont H came from Elba and France. Protein δ¹³C ranged from −12.3 to −2.5‰ across eight measurements. Seven of nine pools of four or five hosts yielded sufficient peptides, and one individual supplied the eighth measurement with fewer peptides. Elba porewater dissolved inorganic carbon ranged from −2.99 to −1.32‰. These are separate field observations from the earlier Danish tracer experiment. They do not measure a carbon flux or establish obligate autotrophy. |

## Limits And Additional Notes

- The 1989 group values describe one of three experiments, averaging 3–5 ciliates. Particle counts within one cell are subsamples.
- The authors explicitly give tentative species names for some 1988 morphotypes. Five later Danish accessions support the genus and location. They are separate collections.
- The normalized carbon uptake assumes a biomass carbon fraction. Incorporation of bicarbonate can also occur during heterotrophic growth.
- The later δ¹³C comparison is from Elba and France. It does not assign autotrophy or heterotrophy as the obligatory mode for the Danish cells.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T064040Z-niva-bay-sand-ciliate-and-associated-bicarbonate
kind: record
repository: CultureBotAI/HabitatMech
title: Review bicarbonate uptake on sand ciliates from Nivå Bay
started_at: '2026-12-19T06:39:31.455721Z'
finished_at: '2026-12-19T06:40:40.381786Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the five Nivå Bay GOLD BioSamples against their project
    rows and 2019 publication, then verified the original 1989 sample and tracer comparisons
    and the independent origin of the natural isotope samples.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Dorsal bacteria on Kentrophoros from Danish sand accumulated labeled sulfur
  and incorporated bicarbonate. Bicarbonate incorporation was highest under low oxygen
  without added sulfur substrate. Later natural isotope measurements on ciliate-associated
  bacteria from Elba and France provide a separate comparison.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/host_associated/ciliates.yaml
    sha256: ba82bb0bbb698f5e7bf42c736a8ea8df1836740b1007140913f3109e11fead61
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.23389b02b4
  label: ciliate protist-associated environment
  path: data/habitats/host_associated/ciliates.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ciliates.yaml
    role: Authoritative study graph
scope:
  description: Natural thin bacterial layer on identified Kentrophoros from Nivå Bay
    sandy sediment, its sulfur and bicarbonate tracer responses, and a separately
    localized carbon isotope comparison on symbiont H.
  selection: The 37 later BioSamples name Kentrophoros-associated communities. The
    five Nivå Bay samples map to five project entries with PMID 31239380. These are
    later archive accessions. Fenchel and Finlay's 1988 field material predates them.
    Seah et al. independently collected Nivå material in 2016. Their protein isotope
    measurements for symbiont H came from Elba and France. The Danish BioSample accessions
    are Gb0147648, Gb0147649, Gb0150869, Gb0150870 and Gb0150871.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.23389b02b4
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.23389b02b4
  locator: Host-associated > Protists > Ciliates; three coalesced nodes
  summary: The 37 later BioSamples name Kentrophoros-associated communities. The five
    Nivå Bay samples map to five project entries with PMID 31239380. These are later
    archive accessions. Fenchel and Finlay's 1988 field material predates them. Seah
    et al. independently collected Nivå material in 2016. Their protein isotope measurements
    for symbiont H came from Elba and France. The Danish BioSample accessions are
    Gb0147648, Gb0147649, Gb0150869, Gb0150870 and Gb0150871.
  snapshot_sha256: ba82bb0bbb698f5e7bf42c736a8ea8df1836740b1007140913f3109e11fead61
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: GOLD:Gb0147648
  locator: Five Danish BioSamples with their five archived project rows and publication
    PMID
  summary: The 37 later BioSamples name Kentrophoros-associated communities. The five
    Nivå Bay samples map to five project entries with PMID 31239380. These are later
    archive accessions. Fenchel and Finlay's 1988 field material predates them. Seah
    et al. independently collected Nivå material in 2016. Their protein isotope measurements
    for symbiont H came from Elba and France. The Danish BioSample accessions are
    Gb0147648, Gb0147649, Gb0150869, Gb0150870 and Gb0150871.
  snapshot_sha256: 8f14e049f8ec9dfcb2a159e843b33bc929822056a3d36b98cf022f227d0635d8
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.vliz.be/imisdocs/publications/262406.pdf
  locator: Study locality, morphology, Figs. 1–5
  summary: Fenchel and Finlay, pp. 76–81, Figs. 1–5. In spring and summer 1988 the
    authors collected Kentrophoros from well-sorted sandy sediment at Nivå Bay, Denmark.
    The ciliated ventral surface usually faced the substrate. A single layer of bacterial
    rods covered most of the dorsal surface, at a reported mean density of 0.75 bacteria
    per square micrometre. The morphology of most specimens resembled K. fasciolata,
    and a further form resembled K. latum. The number of independent sediment samples
    is unspecified. The tracer series did not quantify a separate ventral bacterial
    layer.
  snapshot_sha256: 35f3fc214d2c9b24c132663d93d4c59c4462cdba2258171e4a67c283ae635036
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.vliz.be/imisdocs/publications/262406.pdf
  locator: Figs. 8–9 and sulfur tracer Results
  summary: Fenchel and Finlay, pp. 83–85, Figs. 8 and 9. The sulfur-35 autoradiograph
    in Fig. 9 shows K. fasciolata after exposure to labeled sulfide. Other ciliates
    included in the same experiment showed no significant signal above the preparation
    background. Because sulfide concentration in the test water was not measured,
    the sulfur-35 result establishes accumulation qualitatively. It does not give
    an oxidation rate.
  snapshot_sha256: 35f3fc214d2c9b24c132663d93d4c59c4462cdba2258171e4a67c283ae635036
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.vliz.be/imisdocs/publications/262406.pdf
  locator: Methods, pp. 77–78
  summary: Fenchel and Finlay, pp. 77–78, 83–85. Ciliates were taken from the field
    sediment immediately before the bicarbonate experiments. The authors examined
    the labeled cells by autoradiography and counted silver grains per surface area.
    The measured material was the ciliate with attached bacteria. The sediment community
    itself was not the experimental unit.
  snapshot_sha256: 35f3fc214d2c9b24c132663d93d4c59c4462cdba2258171e4a67c283ae635036
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.vliz.be/imisdocs/publications/262406.pdf
  locator: Table 1 and Figs. 9–10
  summary: Fenchel and Finlay, Table 1, p. 85. In the dark bicarbonate tracer experiment,
    mean silver-grain densities were 0.35, 0.11 and 0.07 grains per square micrometre
    at 5% atmospheric oxygen saturation with no added substrate, with sulfide and
    with thiosulfate, respectively. Under anoxia the mean was 0.01. The table reports
    relative standard deviations of 27%, 38%, 27% and 40%. It presents one of three
    experiments, averaging 3–5 ciliate cells. The two other experiments were described
    as similar. It gives no treatment-level statistical test. Fig. 10 illustrates
    a K. latum cell.
  snapshot_sha256: 84dc7cd98a743c2e7e77e580f452c3cc101d75603741d58c7e2826d69f930f05
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://www.vliz.be/imisdocs/publications/262406.pdf
  locator: Table 1, bicarbonate Results and growth calculation
  summary: Fenchel and Finlay, carbon uptake Results and Table 1. For the same four
    conditions, estimated incorporation per unit bacterial carbon was 0.117, 0.037,
    0.013 and 0.002 per hour. This calculation uses autoradiographic grain counts
    and an assumed carbon fraction of wet biomass after accounting for stored sulfur.
    The authors distinguish the highest group mean (11.7% per hour) from a maximum
    observation (13.3% per hour). Bicarbonate incorporation alone does not establish
    the carbon source sustaining growth.
  snapshot_sha256: 84dc7cd98a743c2e7e77e580f452c3cc101d75603741d58c7e2826d69f930f05
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: DOI:10.1128/mBio.01112-19
  locator: Fig. 6, protein isotope Results and sample counts
  summary: Seah et al., stable isotope Results, Fig. 6 and Methods. The investigators
    also collected Kentrophoros at Nivå Bay in 2016. Their natural carbon-isotope
    fingerprints for symbiont H came from Elba and France. Protein δ¹³C ranged from
    −12.3 to −2.5‰ across eight measurements. Seven of nine pools of four or five
    hosts yielded sufficient peptides, and one individual supplied the eighth measurement
    with fewer peptides. Elba porewater dissolved inorganic carbon ranged from −2.99
    to −1.32‰. These are separate field observations from the earlier Danish tracer
    experiment. They do not measure a carbon flux or establish obligate autotrophy.
  snapshot_sha256: bb8afa9ac539c38567d170a1874fc59adf74e630111e850f3556d336dbe99cec
  accessed_at: '2026-12-19T06:40:40.381786Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/ciliates.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.23389b02b4
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/niva-bay-sand-ciliate-and-associated-bicarbonate/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.23389b02b4
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/niva-bay-sand-ciliate-and-associated-bicarbonate/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/niva-bay-sand-ciliate-and-associated-bicarbonate/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.23389b02b4
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tracer incorporation on sand ciliates from Nivå Bay
  outcome: supported
  summary: Fenchel and Finlay, Table 1, p. 85. In the dark bicarbonate tracer experiment,
    mean silver-grain densities were 0.35, 0.11 and 0.07 grains per square micrometre
    at 5% atmospheric oxygen saturation with no added substrate, with sulfide and
    with thiosulfate, respectively. Under anoxia the mean was 0.01. The table reports
    relative standard deviations of 27%, 38%, 27% and 40%. It presents one of three
    experiments, averaging 3–5 ciliate cells. The two other experiments were described
    as similar. It gives no treatment-level statistical test. Fig. 10 illustrates
    a K. latum cell.
  target_ids:
  - habitatmech:GOLD.23389b02b4
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: niva-bay-sand-ciliate-and-associated-bicarbonate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The ciliate host record lacks a measured response on its extracellular bacterial
    layer
  description: Dorsal bacteria on Kentrophoros from Danish sand accumulated labeled
    sulfur and incorporated bicarbonate. Bicarbonate incorporation was highest under
    low oxygen without added sulfur substrate. Later natural isotope measurements
    on ciliate-associated bacteria from Elba and France provide a separate comparison.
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
  target_ids:
  - habitatmech:GOLD.23389b02b4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ciliates.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the original Danish sediment-ciliate experiment and name the separate
    Elba and France isotope comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind cortical material to the named primary studies and distinguish the two collection
    periods.
  - Read back the four silver-grain densities, dispersions and biomass-normalized
    estimates.
  - Record the natural isotope sites, eight observations, and independence from the
    1989 Danish experiment.
  target_ids:
  - habitatmech:GOLD.23389b02b4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ciliates.yaml
    role: Authoritative study graph
limitations:
- The 1989 group values describe one of three experiments, averaging 3–5 ciliates.
  Particle counts within one cell are subsamples.
- The authors explicitly give tentative species names for some 1988 morphotypes. Five
  later Danish accessions support the genus and location. They are separate collections.
- The normalized carbon uptake assumes a biomass carbon fraction. Incorporation of
  bicarbonate can also occur during heterotrophic growth.
- The later δ¹³C comparison is from Elba and France. It does not assign autotrophy
  or heterotrophy as the obligatory mode for the Danish cells.
related_reviews: []
```
