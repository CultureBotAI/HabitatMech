# Specimen provenance and preservation evidence for mammalian coprolites

- Review: 20261217T090513Z-mammalian-coprolite-specimen-and-evidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T09:04:31.859372Z
- Finished UTC: 2026-12-17T09:05:13.767911Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The only frozen organism accession resolves to a badger intestine specimen. The ten BioSamples are a separate counting unit. The later workbook and depositor titles identify actual mammalian coprolites, including two Illinois specimens linked to elemental measurements. Both source notes cite a molecular chemistry paper by PMID and a separate electrophysiology study by DOI. Neither paper identifies mammalian fecal remains.

## Scope And Provenance

Audit evidence for the source path and its molecular preservation claim, including two directly linked Illinois specimens.

Selection: Frozen organism, BioSample and study counts have different units. Their specimen provenance required separate checks.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.12648498b0 | data/habitats/host_associated/coprolite.yaml | generated | mammalian coprolite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed record schema | passed | True | habitatmech:GOLD.12648498b0 | The native record passed this check. |
| Strict record validation | passed | True | habitatmech:GOLD.12648498b0 | The native record passed this check. |

## Scientific And Domain Assessments

### Organism and BioSample provenance

provenance: concern. Targets: habitatmech:GOLD.12648498b0.

The only frozen organism accession resolves to a badger intestine specimen. The ten BioSamples are a separate counting unit. The later workbook and depositor titles identify actual mammalian coprolites, including two Illinois specimens linked to elemental measurements.

### Source citation identities

evidence: concern. Targets: habitatmech:GOLD.12648498b0.

Both source notes cite a molecular chemistry paper by PMID and a separate electrophysiology study by DOI. Neither paper identifies mammalian fecal remains.

### Composition of recovered specimens and limits on burial inference

scope: supported. Targets: habitatmech:GOLD.12648498b0.

The investigators separated ground interior material into 117–250 µm and &lt;117 µm fractions and removed carbonates before elemental analysis. The larger and smaller fractions of JBG 6227-15 contained 1.82 and 0.40 wt% C and 0.15 and 0.07 wt% N. A repeat of the large fraction gave 1.89 wt% C and 0.16 wt% N. JBG 750-16 contained 2.65 and 2.29 wt% C and 0.30 and 0.20 wt% N in the two fractions. The size fractions characterize material recovered from each specimen. Carbonates had already been removed. These measurements do not establish the original carbonate percentage, a mineral transformation or change through burial. Finding preserved molecules in particular specimens cannot establish that all mammalian coprolites retain both ancient gut microbial DNA and metabolites.

## Findings

### F1: The sole frozen organism accession has a badger-intestine source

major / open / confirmed; issue key: mammalian-coprolite-organism-badger-intestine.

The only frozen organism accession resolves to a badger intestine specimen. The ten BioSamples are a separate counting unit. The later workbook and depositor titles identify actual mammalian coprolites, including two Illinois specimens linked to elemental measurements.

### F2: The decision and definition cite two unrelated papers

major / open / confirmed; issue key: mammalian-coprolite-unrelated-source-citations.

Both source notes cite a molecular chemistry paper by PMID and a separate electrophysiology study by DOI. Neither paper identifies mammalian fecal remains.

### F3: The definition makes two molecular preservation outcomes universal

major / open / confirmed; issue key: mammalian-coprolite-definition-molecular-retention.

The size fractions characterize material recovered from each specimen. Carbonates had already been removed. These measurements do not establish the original carbonate percentage, a mineral transformation or change through burial. Finding preserved molecules in particular specimens cannot establish that all mammalian coprolites retain both ancient gut microbial DNA and metabolites.

## Recommended Actions And Acceptance Checks

### ACT1

Qualify the specimen provenance of the organism assertion while preserving traceability to the frozen row.

- Keep the organism accession and its source unit explicit.
- Report the BioSample and study counts by unit. Identify the later workbook when supplying specimen identities.

### ACT2

Correct the two evidence notes in a separate curation.

- Resolve each bibliographic identifier independently.
- Cite the specimen-linked archaeological report for the mammalian material example.

### ACT3

Define the material by preserved mammalian feces and qualify molecular retention as a specimen-dependent observation.

- Preserve the mammalian origin and feces genus.
- Distinguish observed specimen composition from taphonomic processes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Path 6429 and organism count | supports | The source path has one organism assertion. |
| E2 | data/raw/gold_path_biosamples.tsv; Path 6429 BioSample count | supports | Ten BioSamples are counted separately. |
| E3 | data/raw/gold_studies.tsv; Gs0111543 and Gs0161452 | supports | Two study records include this path. The Illinois study has three other paths. |
| E4 | https://gold.jgi.doe.gov/download?mode=site_excel; December 2026 workbook, Go0028520, matched to the sole frozen organism edge ending at 6429 | supports | The accession-matched source material is the small intestine of a dead badger. |
| E5 | https://doi.org/10.1099/00207713-52-1-207; Original source report, specimen provenance in title | supports | The report linked by PMID 11837304 identifies the source as badger intestine. |
| E6 | https://gold.jgi.doe.gov/download?mode=site_excel; Later GOLD BioSample, study and project worksheets | supports | One cave-hyena and nine dog coprolites occur among the ten BioSamples in the later workbook. |
| E7 | https://www.ncbi.nlm.nih.gov/biosample/SAMN15824596; Depositor title and accession | supports | GOLD Gb0371479 resolves through the project record to SAMN15824596. The depositor title identifies Janey B. Goode feature 6227-15. |
| E8 | https://www.ncbi.nlm.nih.gov/biosample/SAMN15824590; Depositor title and accession | supports | GOLD Gb0371473 resolves through the project record to SAMN15824590. The depositor title identifies Janey B. Goode feature 750-16. |
| E9 | https://doi.org/10.1038/s41598-021-82362-6; Methods, stable isotope analysis, and Table 2 for JBG 6227-15 and 750-16 | supports | The investigators separated ground interior material into 117–250 µm and &lt;117 µm fractions and removed carbonates before elemental analysis. The larger and smaller fractions of JBG 6227-15 contained 1.82 and 0.40 wt% C and 0.15 and 0.07 wt% N. A repeat of the large fraction gave 1.89 wt% C and 0.16 wt% N. JBG 750-16 contained 2.65 and 2.29 wt% C and 0.30 and 0.20 wt% N in the two fractions. |
| E10 | curation/decisions.tsv; October 17 authoritative row | supports | The notes pair PMID 22575917 with DOI 10.1371/journal.pone.0036407. |
| E11 | curation/term_requests.tsv; October 17 authoritative row | supports | The notes pair PMID 22575917 with DOI 10.1371/journal.pone.0036407. |
| E12 | https://pubmed.ncbi.nlm.nih.gov/22575917/; PMID and associated DOI | supports | The PMID resolves to a physical chemistry paper about molecular self-assembly and polarized luminescence, DOI 10.1039/C2CC31512B. |
| E13 | https://doi.org/10.1371/journal.pone.0036407; Crossref title and DOI | supports | The DOI resolves to a study of electrophysiological responses and reaction time. |
| E14 | data/habitats/host_associated/coprolite.yaml; Definition and scope | supports | The definition requires the retention of ancient gut microbial DNA and metabolites. |

## Limits And Additional Notes

- The later workbook identifies the members associated with the frozen aggregate BioSample count. Its detailed identities are date-specific.
- The two size fractions come from each processed specimen. The coarse repeat for JBG 6227-15 is an analytical rerun.
- The selected measurements supply no time-ordered or experimental evidence of taphonomic change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T090513Z-mammalian-coprolite-specimen-and-evidence
kind: record
repository: CultureBotAI/HabitatMech
title: Specimen provenance and preservation evidence for mammalian coprolites
started_at: '2026-12-17T09:04:31.859372Z'
finished_at: '2026-12-17T09:05:13.767911Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the frozen occurrence, the released workbook and two
    depositor records against the original Illinois article. A second reader checked
    the paired fractions, preparation and elemental concentrations.
skill: .claude/skills/review-yaml-record/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The only frozen organism accession resolves to a badger intestine specimen.
  The ten BioSamples are a separate counting unit. The later workbook and depositor
  titles identify actual mammalian coprolites, including two Illinois specimens linked
  to elemental measurements. Both source notes cite a molecular chemistry paper by
  PMID and a separate electrophysiology study by DOI. Neither paper identifies mammalian
  fecal remains.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/coprolite.yaml
    sha256: e494197fb75c909cec9a6355102beeba1805847e5d6f63b26810364b836ae6df
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: reviews/structured/20261016T054406Z-coprolite-record/review.yaml
    sha256: 461eb0b324313854cbf55073f00e77ceb0a1da9fa53f71fe87428c1aac93d349
    role: context
targets:
- target_id: habitatmech:GOLD.12648498b0
  path: data/habitats/host_associated/coprolite.yaml
  label: mammalian coprolite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Mapping decision and evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition and evidence note
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen ecosystem path and organism count
scope:
  description: Audit evidence for the source path and its molecular preservation claim,
    including two directly linked Illinois specimens.
  selection: Frozen organism, BioSample and study counts have different units. Their
    specimen provenance required separate checks.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.12648498b0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Path 6429 and organism count
  summary: The source path has one organism assertion.
  snapshot_sha256: cb69704293141a09ff82c200acb4a4c43b181218fc58b37f94301271ee89f7be
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_path_biosamples.tsv
  locator: Path 6429 BioSample count
  summary: Ten BioSamples are counted separately.
  snapshot_sha256: 675ffeb85dd00001fac8034d35d87b435590ac3b9df35600f77a31f9778e7fd0
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E3
  kind: record_content
  reference: data/raw/gold_studies.tsv
  locator: Gs0111543 and Gs0161452
  summary: Two study records include this path. The Illinois study has three other
    paths.
  snapshot_sha256: 02a8f3b58a47b70ffa4e7f9a3dffb69e94d4bdf91f6add5cd048510f8486dc97
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E4
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: December 2026 workbook, Go0028520, matched to the sole frozen organism
    edge ending at 6429
  summary: The accession-matched source material is the small intestine of a dead
    badger.
  snapshot_sha256: a60d056fff107c8ddd53b943ce5d5c528ad9386a32b1dd2788433f5969c1a48f
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1099/00207713-52-1-207
  locator: Original source report, specimen provenance in title
  summary: The report linked by PMID 11837304 identifies the source as badger intestine.
  snapshot_sha256: 8e37fc116ff6f22694a8d42bd69ae7ab99f30d6a08be0efccfd9a7a8ee6475cf
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E6
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Later GOLD BioSample, study and project worksheets
  summary: One cave-hyena and nine dog coprolites occur among the ten BioSamples in
    the later workbook.
  snapshot_sha256: a9633ba9eb54826db65264304b551bc951096775c0e87e161921c3226fae0f87
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E7
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/biosample/SAMN15824596
  locator: Depositor title and accession
  summary: GOLD Gb0371479 resolves through the project record to SAMN15824596. The
    depositor title identifies Janey B. Goode feature 6227-15.
  snapshot_sha256: 6f23287e65c7ba737330a15d9abaa172854a70d1f7c4bae678793cede9cf7cf2
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E8
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/biosample/SAMN15824590
  locator: Depositor title and accession
  summary: GOLD Gb0371473 resolves through the project record to SAMN15824590. The
    depositor title identifies Janey B. Goode feature 750-16.
  snapshot_sha256: 34b011096155c5fe9501c902bf4df52cef5bb924df0a3b5195edb7efdce567b9
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-82362-6
  locator: Methods, stable isotope analysis, and Table 2 for JBG 6227-15 and 750-16
  summary: The investigators separated ground interior material into 117–250 µm and
    <117 µm fractions and removed carbonates before elemental analysis. The larger
    and smaller fractions of JBG 6227-15 contained 1.82 and 0.40 wt% C and 0.15 and
    0.07 wt% N. A repeat of the large fraction gave 1.89 wt% C and 0.16 wt% N. JBG
    750-16 contained 2.65 and 2.29 wt% C and 0.30 and 0.20 wt% N in the two fractions.
  snapshot_sha256: db6698ba5b21e9de10b9474508b25dfd1a2136ddc596a8def3072c855096f5b5
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E10
  kind: record_content
  reference: curation/decisions.tsv
  locator: October 17 authoritative row
  summary: The notes pair PMID 22575917 with DOI 10.1371/journal.pone.0036407.
  snapshot_sha256: 6054ed72c7aeacaa1a4995d4f9036bf5b6770016e44d4964a1d7bb16893458a4
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E11
  kind: record_content
  reference: curation/term_requests.tsv
  locator: October 17 authoritative row
  summary: The notes pair PMID 22575917 with DOI 10.1371/journal.pone.0036407.
  snapshot_sha256: 97a8f4f39ec44653e1182d7cc462665e851312d249fe7fcebf2dc650a01a51d1
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E12
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/22575917/
  locator: PMID and associated DOI
  summary: The PMID resolves to a physical chemistry paper about molecular self-assembly
    and polarized luminescence, DOI 10.1039/C2CC31512B.
  snapshot_sha256: e5da7281a2e87106d104bee4e5f1dcbad640abfad1dafac1d76ab19d56d9f105
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E13
  kind: database
  reference: https://doi.org/10.1371/journal.pone.0036407
  locator: Crossref title and DOI
  summary: The DOI resolves to a study of electrophysiological responses and reaction
    time.
  snapshot_sha256: 70aae1264abbffb132ff6ee7f51aa95e7e5233060ccda31179e891e89e2ccdb2
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
- evidence_id: E14
  kind: record_content
  reference: data/habitats/host_associated/coprolite.yaml
  locator: Definition and scope
  summary: The definition requires the retention of ancient gut microbial DNA and
    metabolites.
  snapshot_sha256: e494197fb75c909cec9a6355102beeba1805847e5d6f63b26810364b836ae6df
  support: supports
  accessed_at: '2026-12-17T09:04:31.859372Z'
checks:
- check_id: C1
  name: Closed record schema
  command: just validate data/habitats/host_associated/coprolite.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.12648498b0
  summary: The native record passed this check.
- check_id: C2
  name: Strict record validation
  command: just validate-strict data/habitats/host_associated/coprolite.yaml --out
    /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-causal-20261210/illinois-coprolite-carbonate-and-food-remains/verified-strict.tsv
    --workers 1
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.12648498b0
  summary: The native record passed this check.
assessments:
- assessment_id: A1
  area: provenance
  topic: Organism and BioSample provenance
  outcome: concern
  summary: The only frozen organism accession resolves to a badger intestine specimen.
    The ten BioSamples are a separate counting unit. The later workbook and depositor
    titles identify actual mammalian coprolites, including two Illinois specimens
    linked to elemental measurements.
  target_ids:
  - habitatmech:GOLD.12648498b0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
- assessment_id: A2
  area: evidence
  topic: Source citation identities
  outcome: concern
  summary: Both source notes cite a molecular chemistry paper by PMID and a separate
    electrophysiology study by DOI. Neither paper identifies mammalian fecal remains.
  target_ids:
  - habitatmech:GOLD.12648498b0
  evidence_ids:
  - E10
  - E11
  - E12
  - E13
- assessment_id: A3
  area: scope
  topic: Composition of recovered specimens and limits on burial inference
  outcome: supported
  summary: The investigators separated ground interior material into 117–250 µm and
    <117 µm fractions and removed carbonates before elemental analysis. The larger
    and smaller fractions of JBG 6227-15 contained 1.82 and 0.40 wt% C and 0.15 and
    0.07 wt% N. A repeat of the large fraction gave 1.89 wt% C and 0.16 wt% N. JBG
    750-16 contained 2.65 and 2.29 wt% C and 0.30 and 0.20 wt% N in the two fractions.
    The size fractions characterize material recovered from each specimen. Carbonates
    had already been removed. These measurements do not establish the original carbonate
    percentage, a mineral transformation or change through burial. Finding preserved
    molecules in particular specimens cannot establish that all mammalian coprolites
    retain both ancient gut microbial DNA and metabolites.
  target_ids:
  - habitatmech:GOLD.12648498b0
  evidence_ids:
  - E7
  - E8
  - E9
  - E14
findings:
- finding_id: F1
  issue_key: mammalian-coprolite-organism-badger-intestine
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: The sole frozen organism accession has a badger-intestine source
  description: The only frozen organism accession resolves to a badger intestine specimen.
    The ten BioSamples are a separate counting unit. The later workbook and depositor
    titles identify actual mammalian coprolites, including two Illinois specimens
    linked to elemental measurements.
  target_ids:
  - habitatmech:GOLD.12648498b0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Mapping decision and evidence note
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen ecosystem path and organism count
  field_paths:
  - source_attestations[0]
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
- finding_id: F2
  issue_key: mammalian-coprolite-unrelated-source-citations
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The decision and definition cite two unrelated papers
  description: Both source notes cite a molecular chemistry paper by PMID and a separate
    electrophysiology study by DOI. Neither paper identifies mammalian fecal remains.
  target_ids:
  - habitatmech:GOLD.12648498b0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Mapping decision and evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition and evidence note
  field_paths:
  - curation_history[1].changes
  - curation_history[2].changes
  evidence_ids:
  - E10
  - E11
  - E12
  - E13
- finding_id: F3
  issue_key: mammalian-coprolite-definition-molecular-retention
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: The definition makes two molecular preservation outcomes universal
  description: The size fractions characterize material recovered from each specimen.
    Carbonates had already been removed. These measurements do not establish the original
    carbonate percentage, a mineral transformation or change through burial. Finding
    preserved molecules in particular specimens cannot establish that all mammalian
    coprolites retain both ancient gut microbial DNA and metabolites.
  target_ids:
  - habitatmech:GOLD.12648498b0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition and evidence note
  field_paths:
  - definition
  evidence_ids:
  - E9
  - E11
  - E14
actions:
- action_id: ACT1
  description: Qualify the specimen provenance of the organism assertion while preserving
    traceability to the frozen row.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.12648498b0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Mapping decision and evidence note
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen ecosystem path and organism count
  acceptance_checks:
  - Keep the organism accession and its source unit explicit.
  - Report the BioSample and study counts by unit. Identify the later workbook when
    supplying specimen identities.
- action_id: ACT2
  description: Correct the two evidence notes in a separate curation.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.12648498b0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Mapping decision and evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition and evidence note
  acceptance_checks:
  - Resolve each bibliographic identifier independently.
  - Cite the specimen-linked archaeological report for the mammalian material example.
- action_id: ACT3
  description: Define the material by preserved mammalian feces and qualify molecular
    retention as a specimen-dependent observation.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.12648498b0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition and evidence note
  acceptance_checks:
  - Preserve the mammalian origin and feces genus.
  - Distinguish observed specimen composition from taphonomic processes.
limitations:
- The later workbook identifies the members associated with the frozen aggregate BioSample
  count. Its detailed identities are date-specific.
- The two size fractions come from each processed specimen. The coarse repeat for
  JBG 6227-15 is an analytical rerun.
- The selected measurements supply no time-ordered or experimental evidence of taphonomic
  change.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261016T054406Z-coprolite-record
  relationship: follows_up
```
