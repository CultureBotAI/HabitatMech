# Feeding changes lipase activity in adult field cricket gastric caeca

- Review: 20261217T151916Z-bayreuth-cricket-caecal-lumen-lipase
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:17:51.196632Z
- Finished UTC: 2026-12-17T15:19:16.140416Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two days after the adult moult, female field crickets given food had higher lipase activity in their gastric caecal contents. An assay of the secretion released by isolated caeca showed a smaller feeding-associated difference.

## Scope And Provenance

Dietary comparison of caecal luminal activity and secreted material from adult female field crickets

Selection: The maintained GOLD path 7201 names gastric caeca of the insect midgut. The adult cricket is an independent example. The frozen organism count is zero and the later GOLD BioSample worksheet contains no matching specimen. The two BioSamples assigned to the separate larval path 7250 concern a different insect.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8f1269c14c | data/habitats/host_associated/gastric_caeca.yaml | generated | insect midgut gastric cecum |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8f1269c14c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8f1269c14c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8f1269c14c | The native validation passed. |

## Scientific And Domain Assessments

### Lipase activity in caecal contents after feeding or food deprivation

evidence: supported. Targets: habitatmech:GOLD.8f1269c14c.

Weidlich and colleagues separately collected the contents of the paired midgut gastric caeca of laboratory-raised adult female Mediterranean field crickets (Gryllus bimaculatus). One caecum supplied each sample in Figure 3. Newly moulted females were housed individually and either given the standard mixed diet or held without food. In Figure 3, a sample of the caecal lumen contents from fed two-day-old females yielded about 73 nmol p-nitrophenol in the lipase assay; the unfed group yielded about 8 nmol. These approximate means are read from the figure. Its error bars represent SEM, n=10 as reported, and the caption gives P&lt;0.05 for the feeding contrast. The investigators separately assayed the medium that received secretions from an isolated caecum over 30 minutes. The tested aliquots from fed and unfed two-day-old females yielded about 15 and 7 nmol p-nitrophenol, respectively (Figure 3, approximate means, SEM, n=10). The authors describe this decrease as about 50%.

## Findings

### F1: A feeding comparison quantifies hydrolysis in a gastric caecum

minor / open / confirmed; issue key: bayreuth-cricket-caecal-lumen-lipase.

Weidlich and colleagues separately collected the contents of the paired midgut gastric caeca of laboratory-raised adult female Mediterranean field crickets (Gryllus bimaculatus). One caecum supplied each sample in Figure 3. Newly moulted females were housed individually and either given the standard mixed diet or held without food. In Figure 3, a sample of the caecal lumen contents from fed two-day-old females yielded about 73 nmol p-nitrophenol in the lipase assay; the unfed group yielded about 8 nmol. These approximate means are read from the figure. Its error bars represent SEM, n=10 as reported, and the caption gives P&lt;0.05 for the feeding contrast. The investigators separately assayed the medium that received secretions from an isolated caecum over 30 minutes. The tested aliquots from fed and unfed two-day-old females yielded about 15 and 7 nmol p-nitrophenol, respectively (Figure 3, approximate means, SEM, n=10). The authors describe this decrease as about 50%.

## Recommended Actions And Acceptance Checks

### ACT1

Add the directly assayed caecal comparison and distinguish lumen contents from material released ex vivo.

- Verify the adult midgut diverticulum, frozen counts and independent experimental animals.
- Check both pairs of bars, axis units, age, sample unit and uncertainty against the publisher figure.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/gastric_caeca.yaml; Native identity and source attestation | supports | The maintained GOLD path 7201 names gastric caeca of the insect midgut. The adult cricket is an independent example. The frozen organism count is zero and the later GOLD BioSample worksheet contains no matching specimen. The two BioSamples assigned to the separate larval path 7250 concern a different insect. |
| E2 | https://doi.org/10.1002/arch.21303; Methods, source and separate sampling of the caecal lumen and secretion | supports | Weidlich and colleagues separately collected the contents of the paired midgut gastric caeca of laboratory-raised adult female Mediterranean field crickets (Gryllus bimaculatus). One caecum supplied each sample in Figure 3. Newly moulted females were housed individually and either given the standard mixed diet or held without food. |
| E3 | https://doi.org/10.1002/arch.21303; Figure 3, lumen bars and accompanying Results | supports | In Figure 3, a sample of the caecal lumen contents from fed two-day-old females yielded about 73 nmol p-nitrophenol in the lipase assay; the unfed group yielded about 8 nmol. These approximate means are read from the figure. Its error bars represent SEM, n=10 as reported, and the caption gives P&lt;0.05 for the feeding contrast. |
| E4 | https://doi.org/10.1002/arch.21303; Figure 3, secretion bars and accompanying Results | supports | The investigators separately assayed the medium that received secretions from an isolated caecum over 30 minutes. The tested aliquots from fed and unfed two-day-old females yielded about 15 and 7 nmol p-nitrophenol, respectively (Figure 3, approximate means, SEM, n=10). The authors describe this decrease as about 50%. |

## Limits And Additional Notes

- The plotted quantities are the amount of assay product in a standard aliquot of each preparation. They do not represent whole-gut lipid content, an in vivo per-hour flux or a taxon-specific microbial activity.
- The animals were laboratory-raised. Figure 3 reports n=10 and mean ± SEM without stating whether the lumen and secretion samples came from the same individuals. Treatment randomization is unreported.
- Food availability can change caecal size and fluid volume. The authors could not establish that nutrients directly triggered secretion, and they did not partition a contribution by microbes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T151916Z-bayreuth-cricket-caecal-lumen-lipase
kind: record
repository: CultureBotAI/HabitatMech
title: Feeding changes lipase activity in adult field cricket gastric caeca
started_at: '2026-12-17T15:17:51.196632Z'
finished_at: '2026-12-17T15:19:16.140416Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Inspected the complete original Wiley article and original Figure
    3 bar heights. A separate reader checked the figure, n, units and the separation
    of luminal activity from secretion.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two days after the adult moult, female field crickets given food had higher
  lipase activity in their gastric caecal contents. An assay of the secretion released
  by isolated caeca showed a smaller feeding-associated difference.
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
  - path: data/habitats/host_associated/gastric_caeca.yaml
    sha256: ef03bef1ca1dc6ce4524e4b2f6232651c9fd27e22ddd3e96e8302129554d0735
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
- target_id: habitatmech:GOLD.8f1269c14c
  label: insect midgut gastric cecum
  path: data/habitats/host_associated/gastric_caeca.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gastric_caeca.yaml
    role: Authoritative study graph
scope:
  description: Dietary comparison of caecal luminal activity and secreted material
    from adult female field crickets
  selection: The maintained GOLD path 7201 names gastric caeca of the insect midgut.
    The adult cricket is an independent example. The frozen organism count is zero
    and the later GOLD BioSample worksheet contains no matching specimen. The two
    BioSamples assigned to the separate larval path 7250 concern a different insect.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8f1269c14c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/gastric_caeca.yaml
  locator: Native identity and source attestation
  summary: The maintained GOLD path 7201 names gastric caeca of the insect midgut.
    The adult cricket is an independent example. The frozen organism count is zero
    and the later GOLD BioSample worksheet contains no matching specimen. The two
    BioSamples assigned to the separate larval path 7250 concern a different insect.
  snapshot_sha256: ef03bef1ca1dc6ce4524e4b2f6232651c9fd27e22ddd3e96e8302129554d0735
  accessed_at: '2026-12-17T15:19:16.140416Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/arch.21303
  locator: Methods, source and separate sampling of the caecal lumen and secretion
  summary: Weidlich and colleagues separately collected the contents of the paired
    midgut gastric caeca of laboratory-raised adult female Mediterranean field crickets
    (Gryllus bimaculatus). One caecum supplied each sample in Figure 3. Newly moulted
    females were housed individually and either given the standard mixed diet or held
    without food.
  snapshot_sha256: c53279ff6b7a0f64356356c2d09fe5ddb637eeb10dc13b288f958af1b29a3661
  accessed_at: '2026-12-17T15:19:16.140416Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/arch.21303
  locator: Figure 3, lumen bars and accompanying Results
  summary: In Figure 3, a sample of the caecal lumen contents from fed two-day-old
    females yielded about 73 nmol p-nitrophenol in the lipase assay; the unfed group
    yielded about 8 nmol. These approximate means are read from the figure. Its error
    bars represent SEM, n=10 as reported, and the caption gives P<0.05 for the feeding
    contrast.
  snapshot_sha256: c53279ff6b7a0f64356356c2d09fe5ddb637eeb10dc13b288f958af1b29a3661
  accessed_at: '2026-12-17T15:19:16.140416Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/arch.21303
  locator: Figure 3, secretion bars and accompanying Results
  summary: The investigators separately assayed the medium that received secretions
    from an isolated caecum over 30 minutes. The tested aliquots from fed and unfed
    two-day-old females yielded about 15 and 7 nmol p-nitrophenol, respectively (Figure
    3, approximate means, SEM, n=10). The authors describe this decrease as about
    50%.
  snapshot_sha256: c53279ff6b7a0f64356356c2d09fe5ddb637eeb10dc13b288f958af1b29a3661
  accessed_at: '2026-12-17T15:19:16.140416Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/gastric_caeca.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f1269c14c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bayreuth-cricket-caecal-lumen-lipase/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f1269c14c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bayreuth-cricket-caecal-lumen-lipase/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bayreuth-cricket-caecal-lumen-lipase/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f1269c14c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Lipase activity in caecal contents after feeding or food deprivation
  outcome: supported
  summary: Weidlich and colleagues separately collected the contents of the paired
    midgut gastric caeca of laboratory-raised adult female Mediterranean field crickets
    (Gryllus bimaculatus). One caecum supplied each sample in Figure 3. Newly moulted
    females were housed individually and either given the standard mixed diet or held
    without food. In Figure 3, a sample of the caecal lumen contents from fed two-day-old
    females yielded about 73 nmol p-nitrophenol in the lipase assay; the unfed group
    yielded about 8 nmol. These approximate means are read from the figure. Its error
    bars represent SEM, n=10 as reported, and the caption gives P<0.05 for the feeding
    contrast. The investigators separately assayed the medium that received secretions
    from an isolated caecum over 30 minutes. The tested aliquots from fed and unfed
    two-day-old females yielded about 15 and 7 nmol p-nitrophenol, respectively (Figure
    3, approximate means, SEM, n=10). The authors describe this decrease as about
    50%.
  target_ids:
  - habitatmech:GOLD.8f1269c14c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: bayreuth-cricket-caecal-lumen-lipase
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A feeding comparison quantifies hydrolysis in a gastric caecum
  description: Weidlich and colleagues separately collected the contents of the paired
    midgut gastric caeca of laboratory-raised adult female Mediterranean field crickets
    (Gryllus bimaculatus). One caecum supplied each sample in Figure 3. Newly moulted
    females were housed individually and either given the standard mixed diet or held
    without food. In Figure 3, a sample of the caecal lumen contents from fed two-day-old
    females yielded about 73 nmol p-nitrophenol in the lipase assay; the unfed group
    yielded about 8 nmol. These approximate means are read from the figure. Its error
    bars represent SEM, n=10 as reported, and the caption gives P<0.05 for the feeding
    contrast. The investigators separately assayed the medium that received secretions
    from an isolated caecum over 30 minutes. The tested aliquots from fed and unfed
    two-day-old females yielded about 15 and 7 nmol p-nitrophenol, respectively (Figure
    3, approximate means, SEM, n=10). The authors describe this decrease as about
    50%.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.8f1269c14c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gastric_caeca.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the directly assayed caecal comparison and distinguish lumen contents
    from material released ex vivo.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the adult midgut diverticulum, frozen counts and independent experimental
    animals.
  - Check both pairs of bars, axis units, age, sample unit and uncertainty against
    the publisher figure.
  target_ids:
  - habitatmech:GOLD.8f1269c14c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/gastric_caeca.yaml
    role: Authoritative study graph
limitations:
- The plotted quantities are the amount of assay product in a standard aliquot of
  each preparation. They do not represent whole-gut lipid content, an in vivo per-hour
  flux or a taxon-specific microbial activity.
- The animals were laboratory-raised. Figure 3 reports n=10 and mean ± SEM without
  stating whether the lumen and secretion samples came from the same individuals.
  Treatment randomization is unreported.
- Food availability can change caecal size and fluid volume. The authors could not
  establish that nutrients directly triggered secretion, and they did not partition
  a contribution by microbes.
related_reviews: []
```
