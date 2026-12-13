# Thirteen material owners: applied causal graphs and evidence repairs

- Review: 20261213T044056Z-thirteen-material-owners-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T19:04:17Z
- Finished UTC: 2026-12-13T04:40:56Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Eleven new graphs and two replacements are applied across thirteen owners. Eleven prior proposal findings are newly resolved locally and the earlier vermicompost material-role resolution remains supported. Poultry-litter PREGO provenance and the separately reviewed groundwater endpoint representation remain open. This bounded application does not complete the wider corpus goal.

## Scope And Provenance

Application fidelity and scientific scope of the thirteen saved proposals, including the final mine-tailing evidence-note repair.

Selection: Exact committed thirteen-owner material batch; the six Roley precision corrections in the combined validation commit are assessed separately.
Coverage: partial; 13 reviewed / 13 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600016 | data/habitats/terrestrial/saprolite.yaml | generated | saprolite |
| ENVO:00001995 | data/habitats/terrestrial/rock.yaml | generated | rock |
| ENVO:01000236 | data/habitats/terrestrial/basalt.yaml | generated | basalt |
| ENVO:00002982 | data/habitats/other/clay.yaml | generated | clay |
| habitatmech:GOLD.74550d0576 | data/habitats/terrestrial/clay__e2edbbfb.yaml | generated | deep subsurface clay-rich material |
| ENVO:00002015 | data/habitats/terrestrial/volcanic_rock.yaml | generated | volcanic rock |
| ENVO:00000003 | data/habitats/terrestrial/mine_tailing.yaml | generated | mine tailing |
| ENVO:01001004 | data/habitats/aquatic/groundwater__585f08d9.yaml | generated | groundwater |
| habitatmech:GOLD.ef9152b355 | data/habitats/engineered/surface_biofilm.yaml | generated | soil microcosm surface biofilm |
| BTO:0001190 | data/habitats/host_associated/root_nodule.yaml | generated | root nodule |
| habitatmech:GOLD.36c18a2eff | data/habitats/engineered/vermicompost.yaml | generated | vermicompost |
| habitatmech:GOLD.2d60be6d95 | data/habitats/terrestrial/decayed_wood.yaml | generated | decayed wood litter |
| ENVO:00002192 | data/habitats/engineered/poultry_litter.yaml | generated | poultry litter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete committed quality gate | passed | True | ENVO:03600016, ENVO:00001995, ENVO:01000236, ENVO:00002982, habitatmech:GOLD.74550d0576, ENVO:00002015, ENVO:00000003, ENVO:01001004, habitatmech:GOLD.ef9152b355, BTO:0001190, habitatmech:GOLD.36c18a2eff, habitatmech:GOLD.2d60be6d95, ENVO:00002192 | Actual complete gate at ed3f143d5d0419f213fe266a971054fd37e02d94; terminal receipt and log hash verified. |
| Applied full-corpus reproduction | passed | True | ENVO:03600016, ENVO:00001995, ENVO:01000236, ENVO:00002982, habitatmech:GOLD.74550d0576, ENVO:00002015, ENVO:00000003, ENVO:01001004, habitatmech:GOLD.ef9152b355, BTO:0001190, habitatmech:GOLD.36c18a2eff, habitatmech:GOLD.2d60be6d95, ENVO:00002192 | The final evidence-follow-up reproduction gate passed; 3205 records outside the original batch remained byte-identical before the separate six-owner revision. |
| Final strict evidence check | passed | True | ENVO:03600016, ENVO:00001995, ENVO:01000236, ENVO:00002982, habitatmech:GOLD.74550d0576, ENVO:00002015, ENVO:00000003, ENVO:01001004, habitatmech:GOLD.ef9152b355, BTO:0001190, habitatmech:GOLD.36c18a2eff, habitatmech:GOLD.2d60be6d95, ENVO:00002192 | Final applied check passed with only declared pre-existing exceptions and no obsolete rows. |
| Ontology correspondence | passed | True | ENVO:03600016, ENVO:00001995, ENVO:01000236, ENVO:00002982, habitatmech:GOLD.74550d0576, ENVO:00002015, ENVO:00000003, ENVO:01001004, habitatmech:GOLD.ef9152b355, BTO:0001190, habitatmech:GOLD.36c18a2eff, habitatmech:GOLD.2d60be6d95, ENVO:00002192 | Applied configured ontology gate passed. |
| Initial evidence check before repair | failed | False | ENVO:03600016, ENVO:00001995, ENVO:01000236, ENVO:00002982, habitatmech:GOLD.74550d0576, ENVO:00002015, ENVO:00000003, ENVO:01001004, habitatmech:GOLD.ef9152b355, BTO:0001190, habitatmech:GOLD.36c18a2eff, habitatmech:GOLD.2d60be6d95, ENVO:00002192 | Historical failed attempt retained: two uncached Results quotations and four obsolete groundwater ledger rows. Superseded by the source-note repair and passing C3; not a current gate failure. |
| Previous full gate before regression repair | failed | False | ENVO:03600016, ENVO:00001995, ENVO:01000236, ENVO:00002982, habitatmech:GOLD.74550d0576, ENVO:00002015, ENVO:00000003, ENVO:01001004, habitatmech:GOLD.ef9152b355, BTO:0001190, habitatmech:GOLD.36c18a2eff, habitatmech:GOLD.2d60be6d95, ENVO:00002192 | Historical run at dc13: 1301 passed,27 skipped and2 failed. Both failures asserted the retired groundwater graph. The exact two-file test-only commit updates those assertions; the fresh passed C1 is authoritative. |

## Scientific And Domain Assessments

### saprolite: applied evidence scope

graph: supported. Targets: ENVO:03600016.

Nine-month, 28 C microcosms of one ultramafic saprolite, with three jars per treatment. Outcomes concern DTPA extraction. Molecular mediation, metal speciation and field rates were not determined.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1139/w03-039. No universal habitat mechanism or independent replication is inferred.

### rock: applied evidence scope

graph: supported. Targets: ENVO:00001995.

A laboratory experiment on fresh Rio Blanco Quartz Diorite links live interface inoculation to iron oxidation in a dilute-acid-extractable pool and ion-specific changes in a later acid challenge. This is one prepared rock substrate under the stated culture conditions, not a response of every rock type or an in-situ weathering rate. The same experiment also supports the separately curated saprolite-bedrock-interface inoculum record; these two graph placements are not independent studies.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1073/pnas.1909970117. No universal habitat mechanism or independent replication is inferred.

### basalt: applied evidence scope

graph: supported. Targets: ENVO:01000236.

The BioRock experiment measured a higher heavy rare-earth element panel after Sphingomonas desiccabilis inoculation of olivine-basalt slides under two simulated gravity conditions. The endpoint follows fixation and acid preservation. The graph describes the complete inoculation protocol, without assigning a molecular mediator, a gravity effect, or a field weathering rate.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1038/s41467-020-19276-w. No universal habitat mechanism or independent replication is inferred.

### clay: applied evidence scope

graph: supported. Targets: ENVO:00002982.

Laboratory response of Shewanella oneidensis MR-1 in ferruginous smectite suspensions. This example does not establish activity throughout clay habitats, a specific electron-transfer protein, or a field rate.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1128/AEM.68.12.6256-6262.2002. No universal habitat mechanism or independent replication is inferred.

### deep subsurface clay-rich material: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.74550d0576.

Laboratory example using recovered subsurface material; no intact-rock rate, repository performance, exclusive microbial mediator or hydrogen dose effect is asserted.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1016/j.clay.2019.03.020. No universal habitat mechanism or independent replication is inferred.

### volcanic rock: applied evidence scope

graph: supported. Targets: ENVO:00002015.

A laboratory example for volcanic rock uses the olivine-basalt slides of the BioRock experiment. The BioRock experiment measured a higher heavy rare-earth element panel after Sphingomonas desiccabilis inoculation of olivine-basalt slides under two simulated gravity conditions. The endpoint follows fixation and acid preservation. The graph describes the complete inoculation protocol, without assigning a molecular mediator, a gravity effect, or a field weathering rate. This is the same experiment proposed for the basalt owner ENVO:01000236, not independent replication. The evidence does not establish a response shared by all volcanic rocks.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1038/s41467-020-19276-w. No universal habitat mechanism or independent replication is inferred.

### mine tailing: applied evidence scope

graph: supported. Targets: ENVO:00000003.

TV versus TIV in acid-washed Aguablanca tailings with iron-oxidizing, iron-reducing and sulfate-reducing inocula: 22 degrees C, illumination, three destructively sampled replicates per time point. Effects concern the complete added algal inoculum; carrier effects and specific microbial mediation were not isolated.

The complete applied graph preserves the inspected study limits. Active source references: PMID:21965397. No universal habitat mechanism or independent replication is inferred.

### groundwater: applied evidence scope

graph: supported. Targets: ENVO:01001004.

One uranium-contaminated alluvial aquifer field experiment: acetate injection with a bromide tracer, 15 downgradient monitoring wells and three upgradient controls. Early dissolved-uranium and DNA-composition responses are separate endpoints; later uranium rebound and community succession limit duration. Wells share one treatment zone. Specific microbial mediation and absolute population growth were not isolated.

The complete applied graph preserves the inspected study limits. Active source references: PMID:14532040. No universal habitat mechanism or independent replication is inferred.

### soil microcosm surface biofilm: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.ef9152b355.

Soil-surface biofilm example in autoclaved Hagerstown silt-loam microcosms, incubated at 22-23 degrees Celsius under continuous illumination. The comparison concerns the complete DG1 inoculation protocol after three days, not an isolated assimilation pathway or a general field response.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.3389/fenvs.2018.00156. No universal habitat mechanism or independent replication is inferred.

### root nodule: applied evidence scope

graph: supported. Targets: BTO:0001190.

Lotus japonicus MG-20 nodules inoculated with Mesorhizobium loti MAFF303099, assessed four weeks after inoculation. Acetylene reduction is a comparative nitrogenase assay, not an absolute nitrogen-fixation flux. The experiment does not establish an oxygen-mediated causal chain.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1111/nph.16077. No universal habitat mechanism or independent replication is inferred.

### vermicompost: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.36c18a2eff.

Cow-manure material collected after one month of active vermicomposting, compared with manure incubated without earthworms. Ten mature Eisenia andrei processed 200 g fresh manure per mesocosm at 20 degrees C; three replicates per treatment. This endpoint does not represent fully matured vermicompost or other earthworm species and feedstocks.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1371/journal.pone.0031895. No universal habitat mechanism or independent replication is inferred.

### decayed wood litter: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.2d60be6d95.

Prepared Nothofagus solandri discs placed in the forest-floor F-layer at Craigieburn, New Zealand, with two initial nitrogen treatments and harvests at six and thirteen months. Comparisons concern seven fungal arrival histories; the no-inoculum treatment was excluded from statistical tests.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.1111/j.1461-0248.2011.01722.x. No universal habitat mechanism or independent replication is inferred.

### poultry litter: applied evidence scope

graph: supported. Targets: ENVO:00002192.

Laboratory incubation of mixed, de-caked sawdust litter collected before the fifth flock from one Kentucky broiler house. Three containers per treatment were incubated at 25 C. The selected comparisons concern DNA-based abundance estimates; pH mediation, viable cell counts and ammonia flux were not isolated.

The complete applied graph preserves the inspected study limits. Active source references: DOI:10.2134/jeq2008.0024. No universal habitat mechanism or independent replication is inferred.

### Poultry-litter PREGO taxon association

provenance: unknown. Targets: ENVO:00002192.

The original sample role of the retained PREGO taxon association remains unresolved. The new alum-incubation graph neither depends on that association nor resolves it.

### Groundwater measured endpoint types

representation: concern. Targets: ENVO:01001004.

The field-response source remains supported. Its measured uranium concentration and clone-library fraction still need the separately reviewed native type/assay correction.

## Findings

### F1: Generic rock inherits a deep-subsurface setting as a superclass

major / resolved / confirmed; issue key: envo-00001995-rock-deep-subsurface-context-parent.

Historical proposal finding: The parent contribution from GOLD.e314d69ca5 treats deep terrestrial subsurface environment as a strictly broader material class. Its maintained definition instead denotes an environmental system. Add the guarded exclusion for the exact source path and resolved parent, preserving rock identity, ENVO:01000814 and both source paths.

Disposition: The exact GOLD context-parent exclusion removes the deep-subsurface setting while preserving the independent solid-material superclass and both source attestations. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F2: The soil parent is not established as a genus of mine tailing

major / resolved / confirmed; issue key: envo-00000003-gold-soil-context-parent.

Historical proposal finding: The ontology-grounded residue class inherits soil solely from the GOLD source path. Its definition and independent ontology parent do not establish that every mine tailing is soil. Exclude only this immediate source contribution with the exact source identifier, path and expected parent guard.

Disposition: The exact GOLD exclusion removes the soil context parent while retaining the anthropogenic-material superclass and native CLOSE mapping. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F3: A field comparison is presented as causal acidification succession and selection

major / resolved / confirmed; issue key: envo-00000003-observational-acidification-selection.

Historical proposal finding: The first two edges turn one sulfide-tailings comparison into a generic sequence and selection claim. Preserve field associations as context; causal direction and extension beyond the studied material require evidence or explicit limitation.

Disposition: The former causal acidification and selection claims are explicitly retired. The replacement graph contains only two measured whole-inoculum mesocosm responses at month twelve. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F4: Culture and protein results are concatenated into a tailings-wide process

major / resolved / confirmed; issue key: envo-00000003-mixed-system-expression-and-process.

Historical proposal finding: The expression and final process edges combine culture overexpression, electrode measurements and redox interpretations as one field mechanism ending in ATP conservation and drainage. Those studies do not establish the full intervening chain in tailings. Protein examples cannot bridge the experimental systems.

Disposition: The cross-system chain and unsupported protein placements are explicitly retired with all former graph, node and edge identifiers recorded. The protein identities themselves are not declared false. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F5: Four edges cite unrelated papers

major / resolved / confirmed; issue key: envo-01001004-groundwater-unrelated-pmids.

Historical proposal finding: Replace or retire the affected claims: PMID:26121419 and PMID:27779183 resolve to different papers. Correct intended identifiers are PMID:25721682 and PMID:27774985, respectively. Preserve the original history as an audit trail.

Disposition: The four affected edges and unrelated PMID support are retired from the active graph; historical records remain. The replacement uses the verified Anderson field experiment. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F6: Filtration enrichment is presented as aquifer selection

major / resolved / confirmed; issue key: envo-01001004-groundwater-filtration-not-environment-selection.

Historical proposal finding: The second edge uses selects for where the study establishes presence and size-fraction enrichment. A field habitat attachment does not establish selection by the aquifer condition.

Disposition: The selection edge is removed. The new community endpoint is an early clone-library fraction after acetate injection, with neither absolute population growth nor environmental selection inferred. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F7: Structural observations are promoted to functional compensation

major / resolved / confirmed; issue key: envo-01001004-groundwater-pili-metabolic-function.

Historical proposal finding: The fourth edge asserts pili-mediated metabolic interaction that compensates for missing biosynthetic pathways. The inspected source presents this as a possible interpretation of structures and genomic omissions.

Disposition: The asserted pili-function edge is removed. No pili mediator is introduced into the two parallel field-treatment responses. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F8: Inferred pathways become a demonstrated cross-study chain

major / resolved / confirmed; issue key: envo-01001004-groundwater-inferred-redox-handoff-chain.

Historical proposal finding: The final edge presents fermentation products feeding sequential handoffs as an observed mechanism. Its source analyzes genomic potential across distinct sample cohorts. Retention would require explicit computational scope and an edge supported by that analysis; full Wrighton evidence remains a separate limitation.

Disposition: The unsupported fermentation and handoff chain is removed. The new graph preserves one treatment zone, approximate dates, groundwater concentrations and the later rebound limitation. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F9: Vermicompost product versus discarded-waste role needs evidence

minor / resolved / provisional; issue key: habitatmech-gold.36c18a2eff-product-waste-role.

Historical proposal finding: Historical concern: A vermicompost material can be a useful finished product. The qualified GOLD source is under Solid waste, but the CLASS decision and inspected current descriptions do not establish that every represented product retains a discarded-waste role. No automatic parent removal is justified without source interpretation.

Disposition: The previously resolved material-role assessment remains supported: the record retains its compost genus and does not require a discarded-waste role. No status or identity change is introduced. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F10: Active definition notes cite two unrelated publications

major / resolved / confirmed; issue key: habitatmech-gold.36c18a2eff-unrelated-definition-citations.

Historical proposal finding: The same maintained decision and definition notes cite PMID 28800592 and DOI:10.1016/j.biortech.2017.08.012 as support for vermicompost. Europe PMC identifies the PMID as a Coxsackievirus myocarditis study, with DOI:10.1371/journal.pone.0182643. Crossref identifies the supplied Bioresource Technology DOI as a hazelnut-char hydrothermal conversion study. Neither supports the asserted earthworm-compost definition. A private two-row repair is assessed but not applied.

Disposition: Both authoritative note rows now explicitly withdraw the myocarditis and hazelnut-char citations and use inspected earthworm-compost evidence. The native definition, synonyms, parent and frozen counts are retained. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F11: Active definition notes cite unrelated publications

major / resolved / confirmed; issue key: habitatmech-gold.2d60be6d95-unrelated-definition-citations.

Historical proposal finding: Both maintained notes cite a pesticide-detection PMID and a Xanthomonas multispecies-biofilm DOI. These identifiers do not support the forest-floor wood definition. The private replacement cites inspected deadwood studies; application remains pending.

Disposition: Both authoritative note rows now withdraw the unrelated pesticide-detection and multispecies-biofilm references and cite inspected forest-floor deadwood evidence. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F12: Size-limited coarse wood is not an exact synonym of unrestricted decayed wood litter

minor / resolved / confirmed; issue key: habitatmech-gold.2d60be6d95-coarse-wood-exact-synonym.

Historical proposal finding: The definition includes fallen branches and wood without a minimum size. The exact synonym coarse woody debris litter introduces a size qualification; the Forest Service protocol distinguishes coarse from fine debris. Remove this exact synonym while preserving the definition and decomposing wood litter alias. No protocol-specific size cutoff is imposed on the habitat.

Disposition: The size-restricted exact synonym is removed from the native definition row and generated record. The unrestricted forest-floor definition and decomposing-wood alias remain. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this local disposition.

### F13: Unlabeled metazoan PREGO association needs sample-level role verification

minor / open / provisional; issue key: envo-00002192-prego-36987-association-provenance.

Historical proposal finding: The unchanged PREGO association for NCBITaxon:36987 still lacks inspected sample-level support. The prior review identified it as the metazoan Coptotermes formosanus; this pass has not re-fetched that taxonomy response or the original association samples. Preserve its source attribution and tied score without assigning a microbial, characteristic or host role. The proposed graph does not use this taxon. Current remaining work: The PREGO association remains a source-attributed, unlabeled observation whose original sample role was not reconstructed. The alum experiment does not resolve this provenance question or use the taxon as its mediator.

### F14: Measured groundwater endpoints use exposure and community types

minor / open / confirmed; issue key: envo-01001004-groundwater-measured-endpoint-types.

The uranium-concentration node uses ENVIRONMENTAL_FACTOR and the Geobacteraceae clone-fraction node uses COMMUNITY. The validated private correction uses ENVIRONMENTAL_PARAMETER and an explicit EXPERIMENTAL_FACTOR assay with a clone-fraction predicate. Apply the matching existing-test change in the same later batch.

## Recommended Actions And Acceptance Checks

### ACT1

Resolve the original sample role and taxonomy provenance of the retained poultry-litter PREGO association before treating it as a characteristic resident.

- Trace the exact source association and sample role using inspected evidence.
- Preserve source attribution, units, generated-input ownership and finding continuity.

### ACT2

Apply the reviewed overlay and matching existing regression update after the frozen acceptance sequence and an execution-base recheck.

- Preserve stable graph/node/edge identifiers, source notes and existing history; append one actual UPDATE_CAUSAL_GRAPH event and one native session history.
- Recheck overlap with intervening curation and test changes; keep this correction distinct from the twenty-four and twelve-owner plans.
- Inspect the complete canary, generated diff and rendered product; run focused regression, strict schema/evidence checks, reproduction and full QC.
- Resolve only this endpoint-representation finding after verified application; do not resolve the separate historical citation review here.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/; Complete thirteen applied records and generated scientific delta | supports | All thirteen complete generated records and their scientific delta were read. The final mine-tailing evidence clarification was separately regenerated and reread. Thirteen graphs contain forty-two nodes and twenty-nine edges; eleven are new, two replace unsupported prior graphs. Frozen source annotations and native mapping states remain explicit. |
| E2 | scripts/run_qc.py; Actual combined committed full quality gate at ed3f143d5d0419f213fe266a971054fd37e02d94 | supports | The complete quality gate exited zero at the same clean starting and ending commit, including retained structured-review contracts. Six additional Roley precision corrections are in this gate but are outside this thirteen-target assessment. |
| E3 | curation/causal_graphs/mine_tailing.yaml; Final two notes, original Results and Figure 1 | supports | The initially added Results quotations could not be certified by the abstract-only validator and the inspected publisher rendering identifies itself as a rewritten summary. They are now precise interpretive notes. Figure letters compare times within treatment; the graph does not infer between-treatment significance from those letters. The source text supports the whole-algal-inoculum month-twelve pH and redox responses, without isolated biological mediation. |
| E4 | scripts/run_shared_evidence_validator.py; Repaired strict evidence check | supports | The final strict check passes: 1958 evidence items, 899 validated quotations, 873 unquoted items, 28 known missing-cache exceptions, one known unsupported-source exception and 157 known snippet exceptions. Four obsolete groundwater ledger rows are removed; no new exception was added. Unquoted notes still require scientific assessment. |
| E5 | conf/id_label_targets.yaml; Applied ontology-label correspondence | supports | The applicable ontology-label gate passed. The subsequent mine-tailing follow-up changed only source notes and history; the six separate Roley changes also preserve grounding. Label validity does not prove habitat equivalence. |
| E6 | pages/; Complete changed scientific content and generated-product propagation | supports | All thirteen rendered graph sets and their evidence propagate. The final mine-tailing visible page was reread after its evidence repair. Only rock, mine tailing and decayed wood changed semantic map inputs; all 3218 point identities, labels, categories and URLs remain unchanged. No independent layout review is asserted. |
| E7 | history/; Twenty-one append-only native histories and fourteen actual graph events | supports | Thirteen initial graph applications plus one mine-tailing evidence follow-up are recorded. Six table-row changes and the obsolete evidence-ledger removal have native histories. All twenty-one history documents were read; this review does not create additional curation events. |
| P1 | reviews/structured/20261212T100934Z-saprolite-incubation-proposal-review/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | The current record has supported identity and provenance but no causal graph. A four-node, three-edge proposal has direct experimental support and passes private native projection checks. Earlier gold and tracer sources remain limited. No maintained application or goal-completion credit is claimed. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P2 | reviews/structured/20261212T102001Z-rock-weathering-proposal-review/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | The current rock record retains one unsupported GOLD setting parent. A private exact-source exclusion preserves its solid-material superclass. A separate five-node, four-edge proposal captures measured responses in ground quartz diorite, with nested replication, extraction conditions and source discrepancies explicit. Neither proposal is yet applied. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P3 | reviews/structured/20261212T103232Z-basalt-biorock-proposal-review/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | The current basalt identity and source projection are supported. A private three-node, two-edge graph records an experimentally bounded treatment response with processing and replication limits. The proposal is validated but not applied, saved as a native review bundle, or counted as completed enrichment. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P4 | reviews/structured/20261212T104403Z-clay-smectite-respiration-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | The current clay identity and source-derived annotations are supported. A private two-edge proposal passes native validation and preserves every other owner. Application, actual curation history and final gates remain pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P5 | reviews/structured/20261212T105328Z-deep-clay-slurry-sulfur-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | Current identity and source handling are supported. The separate private graph proposal passes native validation and preserves all other owners. Actual application, history and final gates remain outstanding. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P6 | reviews/structured/20261212T141845Z-volcanic-rock-biorock-example/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | A private three-node, two-edge graph represents the BioRock inoculation response as an explicit olivine-basalt example within volcanic rock. It shares evidence with the basalt proposal and adds no independent replication. The complete native projection changes only this target graph; application and final gates remain pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P7 | reviews/structured/20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | Three major findings remain open on the current owner. A private hierarchy repair and a new three-node, two-edge experimental candidate project cleanly through native seeding, changing only mine tailing. The candidate is supported within its stated treatment contrast; no protein mediation, field-wide mechanism or applied repair is asserted. Full QC and application remain pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P8 | reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | The existing five-edge graph has four major findings: wrong citation identifiers, environmental-selection overstatement, inferred pili function presented as demonstrated, and a cross-study metabolic chain exceeding its evidence. A separate three-node, two-edge field-response candidate is privately projected and validated. No maintained repair or final acceptance is claimed. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P9 | reviews/structured/20261212T145649Z-surface-biofilm-n-retention-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | A two-node, one-edge private proposal represents an experimentally supported soil-surface inoculation response. Native projection preserves all other fields and all 3,217 unrelated complete concepts. Maintained application and final checks remain outstanding. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P10 | reviews/structured/20261212T150650Z-bto-root-nodule-leghemoglobin-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | A private four-node, three-edge proposal captures a bounded Lotus nodule perturbation experiment. Native projection changes only the target graph field and preserves all 3,217 other complete concepts, including the distinct ENVO root-nodule owner. Application remains pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P11 | reviews/structured/20261212T152157Z-vermicompost-citations-and-activity-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | The present compost-material hierarchy is supported, resolving the earlier product-versus-waste concern. One confirmed major citation finding remains open. A private two-row repair and three-node, two-edge experimental graph project cleanly while preserving all 3,217 other complete concepts. Maintained application and full acceptance remain pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P12 | reviews/structured/20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | One major citation finding and one minor synonym finding remain open. A private two-row repair and three-node, two-edge graph preserve all 3,217 unrelated complete concepts. The forest-floor material identity is retained; application and final acceptance are pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| P13 | reviews/structured/20261212T154129Z-poultry-litter-alum-abundance-proposal/review.yaml; Immutable source assessment, exact experimental scope and access limitations | supports | A three-node, two-edge laboratory graph is supported as a bounded abundance comparison. Its private native projection preserves all other target fields and 3,217 unrelated concepts. The existing provisional minor PREGO provenance finding remains open; maintained application and final acceptance are pending. Its original acquisition, figure-inspection, replication and taxonomic limitations remain attributed to this historical observation. |
| REPAIR_E1 | .temp/soil-causal-20261210/thirteen-plus-roley-full-qc-terminal.json; Historical terminal report and exact test-only Git delta | supports | The two obsolete groundwater expectations were repaired in ed3f143d5d0419f213fe266a971054fd37e02d94. Both focused regressions then passed. All curated domain/product bytes and all144 historical proposal inputs remain unchanged; the current capture also includes the two repaired test files. |
| ENDPOINT_E1 | reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml; Separate current groundwater endpoint proposal F1 | supports | The source-checked private proposal identifies two native node-type mismatches. No maintained correction has occurred; the finding remains open. |

## Limits And Additional Notes

- Same-agent partial follow-up; no independent peer review or exhaustive graph coverage.
- Predecessor source-access, raw-data, figure-inspection, replication and taxonomic limitations remain in force. Their obsolete application-pending statements are historical; this review establishes only the application documented here.
- The mine-tailing publisher rendering identifies itself as a rewritten summary. No exact quotation is certified from it; inspected original Figure 1 and bounded interpretive notes support the selected contrasts.
- Repeated BioRock placement in basalt and volcanic rock is shared evidence, not independent replication. Prepared-material responses and habitat context edges do not establish molecular mediation or universal field rates.
- The final evidence validator retains 186 declared pre-existing exceptions. A passing checker is not independent scientific validation of those exceptions or unquoted notes.
- No source file was uploaded in this follow-up. User-designated articles and licensed originals remain local; historical registration-pending and failed transport results are not upgraded to shared status.
- The poultry-litter PREGO association remains unresolved. No external issue state was freshly checked or closed, and no merge or branch publication is asserted.
- The first combined full gate failed on two stale regression expectations. That failure is retained as historical evidence; acceptance relies on the fresh full gate at the test-only successor commit, not on relabeling the failed receipt.
- The newly documented groundwater endpoint issue is carried as open F14 with its proposal lineage. Acceptance of the committed field-response graph does not resolve that representation issue. Save the endpoint proposal first so the later applied review retains a resolvable prior occurrence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T044056Z-thirteen-material-owners-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Thirteen material owners: applied causal graphs and evidence repairs'
started_at: '2026-12-12T19:04:17Z'
finished_at: '2026-12-13T04:40:56Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up reusing thirteen immutable source assessments,
    complete applied-record and changed-product reading, a renewed mine-tailing source
    check and actual committed gates. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Eleven new graphs and two replacements are applied across thirteen owners.
  Eleven prior proposal findings are newly resolved locally and the earlier vermicompost
  material-role resolution remains supported. Poultry-litter PREGO provenance and
  the separately reviewed groundwater endpoint representation remain open. This bounded
  application does not complete the wider corpus goal.
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/causal_graphs/basalt.yaml
    sha256: ed2de21736fad7ad26d2b4abeab11d02dd9a89dc3f0b731cbf95ce9c0c4c0773
    role: context
  - path: curation/causal_graphs/bto_root_nodule.yaml
    sha256: 4f7594a4daeff089f6ec0632875660c664ec6b4e99bf9e5d3079fb44c42e795f
    role: context
  - path: curation/causal_graphs/clay.yaml
    sha256: 60eb2e5242fbd9d4d0348889aa916fc9d764dc89a0c74d5820eddda036c7dbaa
    role: context
  - path: curation/causal_graphs/clay__e2edbbfb.yaml
    sha256: c52c46d8e3ab3fbb1307ff17989a4731af48dc9a4a779262dab32c70b6b1c1a7
    role: context
  - path: curation/causal_graphs/decayed_wood.yaml
    sha256: 53d47bc3dc18fd0e60d2fe2c76eeb393cd244b45285b3d63d00ea3ae508dd168
    role: context
  - path: curation/causal_graphs/groundwater.yaml
    sha256: ab8d6e4748aae4cbe91cfc73f0b948e1239bdc349f7d205ae21df01199b725d3
    role: context
  - path: curation/causal_graphs/mine_tailing.yaml
    sha256: d2c848c3940c226b3b3eff3741e2b6e934d07ab2a427b2f14b06bb9ac1565520
    role: context
  - path: curation/causal_graphs/poultry_litter.yaml
    sha256: e3c9b82f929864254c2b3f7b10b2a702c6cff87827d9a1452b4f1961c9bb1b49
    role: context
  - path: curation/causal_graphs/rock.yaml
    sha256: f09a85a8d12b65d6a8a248dcbebf586a05b482b3ec8f4611e42f987a6fd3f930
    role: context
  - path: curation/causal_graphs/root_nodule.yaml
    sha256: a910b2e51fdec4f1d4b5db863be0a449d72df69663284f12c1389b778d73ef14
    role: context
  - path: curation/causal_graphs/saprolite.yaml
    sha256: 05546c1f0ba029881c23f31ff078e8188aa5d6df2a9bae0f38371f302e9ec3dd
    role: context
  - path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    sha256: 1e860c5a231f516fa0b5740119a579e56575886da1b1550c26567d16950e81e7
    role: context
  - path: curation/causal_graphs/surface_biofilm.yaml
    sha256: 98d535b0a23aa0a98881016d621ab95fd57fe2c90c67e3c05cd78f21962badeb
    role: context
  - path: curation/causal_graphs/vermicompost.yaml
    sha256: 5e1bad29ad20334cdd9d7a9d16629d54ae0d9777842e73a0c6e5f68f94e85762
    role: context
  - path: curation/causal_graphs/volcanic_rock.yaml
    sha256: 42ad3ae93b6e9254fd72c14d3ad51c90326670c1fe55ada3ea41d595de5b5331
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: curation/term_requests/envo_robot_template.tsv
    sha256: dbaad8c956a36eaa3fc37be5e7569564331e827e093088c70d721e298fff3415
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/aquatic/groundwater__585f08d9.yaml
    sha256: f2d9ed098b2ebf1d800ac0bbb441cdbf8bb8805d7a6089113838c48c1b108a0b
    role: target
  - path: data/habitats/engineered/poultry_litter.yaml
    sha256: aa9001df74ef6c305a4d38559aecd3e2bd1b96fabe39a54d4f10d80064d8c2aa
    role: target
  - path: data/habitats/engineered/surface_biofilm.yaml
    sha256: fc90a6c7afcca9d6d220330ef564c6f07f9f6280b3e6019ce71c49f451a73eef
    role: target
  - path: data/habitats/engineered/vermicompost.yaml
    sha256: 5b31a0c7bb7fbae28dfe6fab9a1117af5c2dc46fa549d9698ba853d9eb73f30d
    role: target
  - path: data/habitats/host_associated/root_nodule.yaml
    sha256: 73732cd3e0effc8b4bbd7ecdddf2e85089ccfaa131b5081c4cf27d08ca5b5900
    role: target
  - path: data/habitats/other/clay.yaml
    sha256: 351b14a66ece8733a774574f973aa1a039e1401a5c73ee6909b79144d6465732
    role: target
  - path: data/habitats/terrestrial/basalt.yaml
    sha256: af15af040aded03be0723b686cfd23e22e30bcf7e50538243d99562652c6022a
    role: target
  - path: data/habitats/terrestrial/clay__e2edbbfb.yaml
    sha256: 9fc42697c97379d229db75e61f42337405dd6c4e9598592cfe5ba5cf5b11f26b
    role: target
  - path: data/habitats/terrestrial/decayed_wood.yaml
    sha256: 42a6d767d3bc34b99fef200ef763d4d55af0b098381ad32767a6446e9a8c302a
    role: target
  - path: data/habitats/terrestrial/mine_tailing.yaml
    sha256: afd6ffa73888b5057f2f675e622f5c7d7ec25b8eaa15cde126751472703f7eef
    role: target
  - path: data/habitats/terrestrial/rock.yaml
    sha256: a99da67010734ec9a925e980e811fb013803793eb60512081cc3dded4a03a24c
    role: target
  - path: data/habitats/terrestrial/saprolite.yaml
    sha256: 876cf786778142ac6312a28877e6d2317c31493f3f6eefe9e4205531571273fb
    role: target
  - path: data/habitats/terrestrial/volcanic_rock.yaml
    sha256: 0a6d50f7ebb85c043398489e7381c0aa30b896069c017581c26b0592c89be774
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: data/text_map/33bd4772f887fd02a88e06906b9b6f21d7bd5173c49a3f214578f81dffbe046b/index.html
    sha256: a3e2ffbf4dd9272b8aeba0d6918c6228349a87c76ace409b0dc118ae3bea8174
    role: context
  - path: data/text_map/33bd4772f887fd02a88e06906b9b6f21d7bd5173c49a3f214578f81dffbe046b/manifest.json
    sha256: 3411be9fb1db10bcf7a00eb078eeb6ddf27d5f4e9eab490a3d15ac441381bb98
    role: context
  - path: data/text_map/33bd4772f887fd02a88e06906b9b6f21d7bd5173c49a3f214578f81dffbe046b/points.json
    sha256: 122121265e798baa15f888e4a433f60f262d439781f8955d034ae89b6becb005
    role: context
  - path: data/text_map/current.json
    sha256: cd20ebbfd298a438fedc45af5db74e232eb936e00268e1c81ff858973d81a8f3
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: history/mappings/decayed_wood/2026-12-12T190057Z-codex-gpt-6-1ce914.yaml
    sha256: fd0f3a6da116dea981e44955c698f1892c0b6938731828f719e9037ea64acdd8
    role: context
  - path: history/mappings/decayed_wood/2026-12-12T190059Z-codex-gpt-6-e5d80c.yaml
    sha256: 0939d59b41c4ac59c81fc5da4e03835334a4c943609dfb73875c081783e585b5
    role: context
  - path: history/mappings/mine_tailing/2026-12-12T190055Z-codex-gpt-6-32d558.yaml
    sha256: 04daad5e9ba82c8a9e390dbe91883dbff913ba15c397d76e81e30fc9d0ef642c
    role: context
  - path: history/mappings/rock/2026-12-12T190054Z-codex-gpt-6-3ae33a.yaml
    sha256: 1aa588d43732f99ff4f6fa26aa10182d1f7d2db43fff6c1413065f0ec5f95a85
    role: context
  - path: history/mappings/vermicompost/2026-12-12T190056Z-codex-gpt-6-984d17.yaml
    sha256: 39e1d72bdb4db5559f565ade269abab0601b1af0215097a72fb1cafa11a60295
    role: context
  - path: history/mappings/vermicompost/2026-12-12T190058Z-codex-gpt-6-0f2420.yaml
    sha256: eab284b1a153f9557f00e534c2fcdb2ec4330a95684a3390cff12d06dc274d99
    role: context
  - path: history/other/basalt/2026-12-12T190041Z-codex-gpt-6-120a55.yaml
    sha256: cef3e11a4ed547fdaa8e750c4c84eac000f1241cf7432c6b35e46f4603828a59
    role: context
  - path: history/other/clay/2026-12-12T190042Z-codex-gpt-6-5dce5f.yaml
    sha256: 52022ec9c6d1e6425ad3a0439d194b7789aba92266e5efe07e7bd495e3487d64
    role: context
  - path: history/other/clay__e2edbbfb/2026-12-12T190044Z-codex-gpt-6-959e16.yaml
    sha256: 6b1dd0a98ebb5bfdf6a93d090d51872a80dd3e2caf2fc4dd709f73332aa9824e
    role: context
  - path: history/other/decayed_wood/2026-12-12T190051Z-codex-gpt-6-d4c808.yaml
    sha256: e892a9aea02987178bd3fc53ac156827bc0bfbbed486f6191edebddcf97fc375
    role: context
  - path: history/other/groundwater-evidence-ledger/2026-12-12T191022Z-codex-gpt-6-44f592.yaml
    sha256: 9bd1464f20747ca31a7babf5e389c44af70b81ebb3e26f00f94962b9ce9c5a16
    role: context
  - path: history/other/groundwater/2026-10-20T035000Z-antigravity-c9e457.yaml
    sha256: cd04b3628e5d46765da3d270fca1ae979aa7a8c920354f1ba380101ccd717ae4
    role: context
  - path: history/other/groundwater/2026-12-12T190047Z-codex-gpt-6-1ca3d2.yaml
    sha256: cf3a28514ab01016df569555a6e0eed488602e9e81d88699b2965fbccba58d2a
    role: context
  - path: history/other/mine_tailing/2026-12-12T190046Z-codex-gpt-6-ca9581.yaml
    sha256: 40a43bdaf4cb56a1ca761496b6a7a1671fb8ecfcc681fe1b8cbb2d3d77d7f9f2
    role: context
  - path: history/other/mine_tailing/2026-12-12T191021Z-codex-gpt-6-d54533.yaml
    sha256: d123c7ddf3754e051a64d6a8babbd8be79269dbab906239dd25df74ab5a2b8f8
    role: context
  - path: history/other/poultry_litter/2026-12-12T190052Z-codex-gpt-6-417474.yaml
    sha256: c020f6238cf6e0c22c857797e4180df7e43bdba41d251b1b9d7a8c4d06f437f7
    role: context
  - path: history/other/rock/2026-12-12T190040Z-codex-gpt-6-067e23.yaml
    sha256: 6f5be33f86073426cf0ecc7eaf6714d86c36d3624dcecdfd935425014bed7969
    role: context
  - path: history/other/root_nodule/2026-12-12T190049Z-codex-gpt-6-77498b.yaml
    sha256: 5b2dd9868acd1bf647449754e1eb5a6cedbb779df16b82ad4c5e01b16802f155
    role: context
  - path: history/other/saprolite/2026-12-12T190039Z-codex-gpt-6-68a8ab.yaml
    sha256: 08fe07b7449ca0ee2473ae2b807e4cceeaf6a7fd7f130ff43a3bf0e3df1003e6
    role: context
  - path: history/other/surface_biofilm/2026-12-12T190048Z-codex-gpt-6-4511b0.yaml
    sha256: 618e8850e687b71b9efaaff1301da09dc5b8c83c626c5246220353d5d095c73d
    role: context
  - path: history/other/vermicompost/2026-12-12T190050Z-codex-gpt-6-d6e0ea.yaml
    sha256: c16b3b8235e3b3e0af7603299238593da1328574b89c5b77513f2f21b755d74e
    role: context
  - path: history/other/volcanic_rock/2026-12-12T190045Z-codex-gpt-6-51028d.yaml
    sha256: ab334fd12910717b7681e08f7f657408d9ff48d5563212b58fa1df9dfc7e26bc
    role: context
  - path: pages/habitats/basalt-envo-01000236.html
    sha256: d3961e331cba0f3879287c6ba5234a200bcde91c6c1a33f16c294e9ce6b91059
    role: context
  - path: pages/habitats/clay-envo-00002982.html
    sha256: cda61add4254a6f8c53f0438caaa015615ca6791e539475789fb713a760c1888
    role: context
  - path: pages/habitats/decayed-wood-litter-habitatmech-gold-2d60be6d95.html
    sha256: 4dd8cdc63e0815c99d9a79f8dfba9b06cb111700168871a50cd62b4cac881605
    role: context
  - path: pages/habitats/deep-subsurface-clay-rich-material-habitatmech-gold-74550d0576.html
    sha256: ec3b1bceb6d06dee132965974aa36fb08fbc93926b92a8d1825a7a62386b88bc
    role: context
  - path: pages/habitats/groundwater-envo-01001004.html
    sha256: 1bd8a2528c820a4c3fed4aa10551f765007a447a053641f64f575c82420339c1
    role: context
  - path: pages/habitats/mine-tailing-envo-00000003.html
    sha256: fc9a32cdb502128349132b0f79f03e9906f3a12eda400812d9fc8c2ab8345326
    role: context
  - path: pages/habitats/poultry-litter-envo-00002192.html
    sha256: 9f6456273355c4f87c30a803804ad41691c754b01fd805e8c4b6fdbcabda4fca
    role: context
  - path: pages/habitats/rock-envo-00001995.html
    sha256: 28189eac00d665eebf8da5b44e8893ceb7588f974a2d1647b7c846694d8dc702
    role: context
  - path: pages/habitats/root-nodule-bto-0001190.html
    sha256: e63d15b74b79e3b03c5c525b243419141b2b54e1436e792833768f152fe03b83
    role: context
  - path: pages/habitats/saprolite-envo-03600016.html
    sha256: 9324853dd21216a797a129cc4ac8fe3dfd7bd3f4963db46b8866035ff04b1d8b
    role: context
  - path: pages/habitats/soil-microcosm-surface-biofilm-habitatmech-gold-ef9152b355.html
    sha256: 0d695da66f0caacb954f4ce9cab3c3666fcedeecca3daa4c6ee200686f49de6f
    role: context
  - path: pages/habitats/vermicompost-habitatmech-gold-36c18a2eff.html
    sha256: 0c7b94472dee89f2db62ad30f29fc82205e58421746be0e32d6a685639a60c0e
    role: context
  - path: pages/habitats/volcanic-rock-envo-00002015.html
    sha256: 80b6988a59e697c778d82e5a9fbb9e893e4d05b71575b44a206d9423ec6a68d5
    role: context
  - path: pages/term-requests.html
    sha256: bce999d5116caeeeb14bdfd2cc7d1a47ccf0944671c6653ef2709a452dab4c8a
    role: context
  - path: pages/text-map-source/index.html
    sha256: a3e2ffbf4dd9272b8aeba0d6918c6228349a87c76ace409b0dc118ae3bea8174
    role: context
  - path: pages/text-map-source/manifest.json
    sha256: 3411be9fb1db10bcf7a00eb078eeb6ddf27d5f4e9eab490a3d15ac441381bb98
    role: context
  - path: pages/text-map-source/points.json
    sha256: 122121265e798baa15f888e4a433f60f262d439781f8955d034ae89b6becb005
    role: context
  - path: reviews/structured/20261010T011542Z-poultry_litter/review.yaml
    sha256: 864ae6f157aea09e007a7f26a4d5430c6324925740c2839cb765317935e01262
    role: context
  - path: reviews/structured/20261011T183009Z-surface_biofilm/review.yaml
    sha256: 8ee3dd8a1937daae150cde2eeecb5d9b2ab67e2e8640d58fb7becd1b9c25a2c1
    role: context
  - path: reviews/structured/20261011T190037Z-surface_biofilm-followup/review.yaml
    sha256: 7bd78115c0ebfe4bac70a0bc6a1b5472f04e83717671f49d0c906f73ae36be61
    role: context
  - path: reviews/structured/20261011T195915Z-vermicompost/review.yaml
    sha256: bdc4e8e65ffe49988ba9658fcaad7068ff556757e1420f7d1f8d3a18b4f5b2a7
    role: context
  - path: reviews/structured/20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate/review.yaml
    sha256: 845b675b8b3154134ca10168c5cf5d4055747e710b79fcce9dbeb64cca96b211
    role: context
  - path: reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
    sha256: 407ef0d535e944064b022cac3a3942972715b5b030824072e99bd62baaf315a6
    role: context
  - path: reviews/structured/20261212T100934Z-saprolite-incubation-proposal-review/review.yaml
    sha256: 08bf136998ecb51356a6d7e234cbe56758686bf59e79480c6757b6429e10951a
    role: context
  - path: reviews/structured/20261212T102001Z-rock-weathering-proposal-review/review.yaml
    sha256: 46606917a91d3f7bb0136c3eb53da775434f22f07203d99d175338b891dbcb0d
    role: context
  - path: reviews/structured/20261212T103232Z-basalt-biorock-proposal-review/review.yaml
    sha256: 18008bccf641b21567f5b998cafebefd08c1c51275804dd231b3faded5b61964
    role: context
  - path: reviews/structured/20261212T104403Z-clay-smectite-respiration-proposal/review.yaml
    sha256: 09bdfe3c277f9a9e6c6b6283370e783dfd53e0194052afc5a6c6c2467d739f86
    role: context
  - path: reviews/structured/20261212T105328Z-deep-clay-slurry-sulfur-proposal/review.yaml
    sha256: ef1f5d6bffe8815006f8aab7263dd4719c79d2a13678f03a753a754d1b6dd753
    role: context
  - path: reviews/structured/20261212T141845Z-volcanic-rock-biorock-example/review.yaml
    sha256: fe2df11b698d01e51f4f89a075222fdeea3efdd1758d06d0039d35129a3a3d9a
    role: context
  - path: reviews/structured/20261212T145649Z-surface-biofilm-n-retention-proposal/review.yaml
    sha256: 7f80eec0bb4d45964e6a86e4e62ee6f1c76361264a995b96d95b4aefe22dff1f
    role: context
  - path: reviews/structured/20261212T150650Z-bto-root-nodule-leghemoglobin-proposal/review.yaml
    sha256: 796155a625e750569d1d74b01709ec326d9cc94416d45db20b0d689f691a569f
    role: context
  - path: reviews/structured/20261212T152157Z-vermicompost-citations-and-activity-proposal/review.yaml
    sha256: 2b273b313e9fc644a34c1490db4a1990f5e70f8997be27bc05c0425c5b25a478
    role: context
  - path: reviews/structured/20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal/review.yaml
    sha256: ba9b0d9a5b847824d5a0d436b13643fc1629d68713410657b4e020fe4248a6bc
    role: context
  - path: reviews/structured/20261212T154129Z-poultry-litter-alum-abundance-proposal/review.yaml
    sha256: 056a79d77a66968e0214e9d4bdc5d120cb54052d35e4381ce2ad2ad7de67da23
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_render_pages.py
    sha256: 5cfc335462fae0627de0e44542ee6cbc094aeb22c230bf78d3a0c4a844a6508e
    role: context
  - path: tests/test_stage2_causal_graph_curation.py
    sha256: b1ac7a44e523f1397982db2540b992d7bf1f9635bdb32af004c68e307a221095
    role: context
targets:
- target_id: ENVO:03600016
  path: data/habitats/terrestrial/saprolite.yaml
  label: saprolite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, hierarchy or provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite.yaml
    role: Applied causal overlay and actual graph history
- target_id: ENVO:00001995
  path: data/habitats/terrestrial/rock.yaml
  label: rock
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    role: Maintained source, curation, native projection or comparison input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock.yaml
    role: Applied causal overlay and actual graph history
- target_id: ENVO:01000236
  path: data/habitats/terrestrial/basalt.yaml
  label: basalt
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/basalt.yaml
    role: Applied causal overlay and actual graph history
- target_id: ENVO:00002982
  path: data/habitats/other/clay.yaml
  label: clay
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay.yaml
    role: Applied causal overlay and actual graph history
- target_id: habitatmech:GOLD.74550d0576
  path: data/habitats/terrestrial/clay__e2edbbfb.yaml
  label: deep subsurface clay-rich material
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay__e2edbbfb.yaml
    role: Applied causal overlay and actual graph history
- target_id: ENVO:00002015
  path: data/habitats/terrestrial/volcanic_rock.yaml
  label: volcanic rock
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/gold_parent_exclusions.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native input and curation context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/volcanic_rock.yaml
    role: Applied causal overlay and actual graph history
- target_id: ENVO:00000003
  path: data/habitats/terrestrial/mine_tailing.yaml
  label: mine tailing
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
- target_id: ENVO:01001004
  path: data/habitats/aquatic/groundwater__585f08d9.yaml
  label: groundwater
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/external_xrefs.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/RETIRED.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
- target_id: habitatmech:GOLD.ef9152b355
  path: data/habitats/engineered/surface_biofilm.yaml
  label: soil microcosm surface biofilm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_biofilm.yaml
    role: Applied causal overlay and actual graph history
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific native review
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition and broader biofilm genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded exclusion of microcosm context parent
- target_id: BTO:0001190
  path: data/habitats/host_associated/root_nodule.yaml
  label: root nodule
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bto_root_nodule.yaml
    role: Applied causal overlay and actual graph history
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source review decisions keyed by habitatmech:PREGO.31576f0f1e
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: PREGO source counts, channels and related synonyms
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: PREGO source-associated taxa
- target_id: habitatmech:GOLD.36c18a2eff
  path: data/habitats/engineered/vermicompost.yaml
  label: vermicompost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vermicompost.yaml
    role: Applied causal overlay and actual graph history
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and replacement parent
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source attestation
- target_id: habitatmech:GOLD.2d60be6d95
  path: data/habitats/terrestrial/decayed_wood.yaml
  label: decayed wood litter
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/decayed_wood.yaml
    role: Applied causal overlay and actual graph history
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source attestation
- target_id: ENVO:00002192
  path: data/habitats/engineered/poultry_litter.yaml
  label: poultry litter
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/poultry_litter.yaml
    role: Applied causal overlay and actual graph history
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD and PREGO source decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definitions, if present
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen GOLD source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO associations
scope:
  description: Application fidelity and scientific scope of the thirteen saved proposals,
    including the final mine-tailing evidence-note repair.
  selection: Exact committed thirteen-owner material batch; the six Roley precision
    corrections in the combined validation commit are assessed separately.
  coverage: partial
  population_size: 13
  reviewed_target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  exclusions:
  - target: Fresh exhaustive primary-source and taxon reanalysis
    reason: Reuse the linked original source assessments and their limitations; this
      follow-up checks the applied content and explicitly renewed evidence.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/
  locator: Complete thirteen applied records and generated scientific delta
  summary: All thirteen complete generated records and their scientific delta were
    read. The final mine-tailing evidence clarification was separately regenerated
    and reread. Thirteen graphs contain forty-two nodes and twenty-nine edges; eleven
    are new, two replace unsupported prior graphs. Frozen source annotations and native
    mapping states remain explicit.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: b9e2ee057e710da4676ac81279312261560804d19404931db5ae08dbad3ebd77
- evidence_id: E2
  kind: validation
  reference: scripts/run_qc.py
  locator: Actual combined committed full quality gate at ed3f143d5d0419f213fe266a971054fd37e02d94
  summary: The complete quality gate exited zero at the same clean starting and ending
    commit, including retained structured-review contracts. Six additional Roley precision
    corrections are in this gate but are outside this thirteen-target assessment.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 78e70426ed8d7234783f74327a9008efa3ab5f293f49ccd7792bfc37b0e0dc59
- evidence_id: E3
  kind: record_content
  reference: curation/causal_graphs/mine_tailing.yaml
  locator: Final two notes, original Results and Figure 1
  summary: The initially added Results quotations could not be certified by the abstract-only
    validator and the inspected publisher rendering identifies itself as a rewritten
    summary. They are now precise interpretive notes. Figure letters compare times
    within treatment; the graph does not infer between-treatment significance from
    those letters. The source text supports the whole-algal-inoculum month-twelve
    pH and redox responses, without isolated biological mediation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 8f5545d433ec51cba8ace9f1f52252e467b428e0a4337e466c3bc264702b03c8
- evidence_id: E4
  kind: validation
  reference: scripts/run_shared_evidence_validator.py
  locator: Repaired strict evidence check
  summary: 'The final strict check passes: 1958 evidence items, 899 validated quotations,
    873 unquoted items, 28 known missing-cache exceptions, one known unsupported-source
    exception and 157 known snippet exceptions. Four obsolete groundwater ledger rows
    are removed; no new exception was added. Unquoted notes still require scientific
    assessment.'
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 48e423ff7d59fb946f361c9fdb558c06eb5448411ecef1e861dacf5a785920f8
- evidence_id: E5
  kind: validation
  reference: conf/id_label_targets.yaml
  locator: Applied ontology-label correspondence
  summary: The applicable ontology-label gate passed. The subsequent mine-tailing
    follow-up changed only source notes and history; the six separate Roley changes
    also preserve grounding. Label validity does not prove habitat equivalence.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: b188abe5add49c871f9edb65dd809c18a5089857b04e5a7ba2fa3d1728306349
- evidence_id: E6
  kind: record_content
  reference: pages/
  locator: Complete changed scientific content and generated-product propagation
  summary: All thirteen rendered graph sets and their evidence propagate. The final
    mine-tailing visible page was reread after its evidence repair. Only rock, mine
    tailing and decayed wood changed semantic map inputs; all 3218 point identities,
    labels, categories and URLs remain unchanged. No independent layout review is
    asserted.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 6496720d300d460347ceaa3b5fd50063372d81942aed34a87ecf010a9dd55aec
- evidence_id: E7
  kind: record_content
  reference: history/
  locator: Twenty-one append-only native histories and fourteen actual graph events
  summary: Thirteen initial graph applications plus one mine-tailing evidence follow-up
    are recorded. Six table-row changes and the obsolete evidence-ledger removal have
    native histories. All twenty-one history documents were read; this review does
    not create additional curation events.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 6774b2c42f5ab63c8ca91171db3e0f536689d352a12c110091dc47a88cc3964f
- evidence_id: P1
  kind: record_content
  reference: reviews/structured/20261212T100934Z-saprolite-incubation-proposal-review/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: The current record has supported identity and provenance but no causal
    graph. A four-node, three-edge proposal has direct experimental support and passes
    private native projection checks. Earlier gold and tracer sources remain limited.
    No maintained application or goal-completion credit is claimed. Its original acquisition,
    figure-inspection, replication and taxonomic limitations remain attributed to
    this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 08bf136998ecb51356a6d7e234cbe56758686bf59e79480c6757b6429e10951a
- evidence_id: P2
  kind: record_content
  reference: reviews/structured/20261212T102001Z-rock-weathering-proposal-review/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: The current rock record retains one unsupported GOLD setting parent. A
    private exact-source exclusion preserves its solid-material superclass. A separate
    five-node, four-edge proposal captures measured responses in ground quartz diorite,
    with nested replication, extraction conditions and source discrepancies explicit.
    Neither proposal is yet applied. Its original acquisition, figure-inspection,
    replication and taxonomic limitations remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 46606917a91d3f7bb0136c3eb53da775434f22f07203d99d175338b891dbcb0d
- evidence_id: P3
  kind: record_content
  reference: reviews/structured/20261212T103232Z-basalt-biorock-proposal-review/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: The current basalt identity and source projection are supported. A private
    three-node, two-edge graph records an experimentally bounded treatment response
    with processing and replication limits. The proposal is validated but not applied,
    saved as a native review bundle, or counted as completed enrichment. Its original
    acquisition, figure-inspection, replication and taxonomic limitations remain attributed
    to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 18008bccf641b21567f5b998cafebefd08c1c51275804dd231b3faded5b61964
- evidence_id: P4
  kind: record_content
  reference: reviews/structured/20261212T104403Z-clay-smectite-respiration-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: The current clay identity and source-derived annotations are supported.
    A private two-edge proposal passes native validation and preserves every other
    owner. Application, actual curation history and final gates remain pending. Its
    original acquisition, figure-inspection, replication and taxonomic limitations
    remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 09bdfe3c277f9a9e6c6b6283370e783dfd53e0194052afc5a6c6c2467d739f86
- evidence_id: P5
  kind: record_content
  reference: reviews/structured/20261212T105328Z-deep-clay-slurry-sulfur-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: Current identity and source handling are supported. The separate private
    graph proposal passes native validation and preserves all other owners. Actual
    application, history and final gates remain outstanding. Its original acquisition,
    figure-inspection, replication and taxonomic limitations remain attributed to
    this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: ef1f5d6bffe8815006f8aab7263dd4719c79d2a13678f03a753a754d1b6dd753
- evidence_id: P6
  kind: record_content
  reference: reviews/structured/20261212T141845Z-volcanic-rock-biorock-example/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: A private three-node, two-edge graph represents the BioRock inoculation
    response as an explicit olivine-basalt example within volcanic rock. It shares
    evidence with the basalt proposal and adds no independent replication. The complete
    native projection changes only this target graph; application and final gates
    remain pending. Its original acquisition, figure-inspection, replication and taxonomic
    limitations remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: fe2df11b698d01e51f4f89a075222fdeea3efdd1758d06d0039d35129a3a3d9a
- evidence_id: P7
  kind: record_content
  reference: reviews/structured/20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: Three major findings remain open on the current owner. A private hierarchy
    repair and a new three-node, two-edge experimental candidate project cleanly through
    native seeding, changing only mine tailing. The candidate is supported within
    its stated treatment contrast; no protein mediation, field-wide mechanism or applied
    repair is asserted. Full QC and application remain pending. Its original acquisition,
    figure-inspection, replication and taxonomic limitations remain attributed to
    this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 845b675b8b3154134ca10168c5cf5d4055747e710b79fcce9dbeb64cca96b211
- evidence_id: P8
  kind: record_content
  reference: reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: 'The existing five-edge graph has four major findings: wrong citation identifiers,
    environmental-selection overstatement, inferred pili function presented as demonstrated,
    and a cross-study metabolic chain exceeding its evidence. A separate three-node,
    two-edge field-response candidate is privately projected and validated. No maintained
    repair or final acceptance is claimed. Its original acquisition, figure-inspection,
    replication and taxonomic limitations remain attributed to this historical observation.'
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 407ef0d535e944064b022cac3a3942972715b5b030824072e99bd62baaf315a6
- evidence_id: P9
  kind: record_content
  reference: reviews/structured/20261212T145649Z-surface-biofilm-n-retention-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: A two-node, one-edge private proposal represents an experimentally supported
    soil-surface inoculation response. Native projection preserves all other fields
    and all 3,217 unrelated complete concepts. Maintained application and final checks
    remain outstanding. Its original acquisition, figure-inspection, replication and
    taxonomic limitations remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 7f80eec0bb4d45964e6a86e4e62ee6f1c76361264a995b96d95b4aefe22dff1f
- evidence_id: P10
  kind: record_content
  reference: reviews/structured/20261212T150650Z-bto-root-nodule-leghemoglobin-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: A private four-node, three-edge proposal captures a bounded Lotus nodule
    perturbation experiment. Native projection changes only the target graph field
    and preserves all 3,217 other complete concepts, including the distinct ENVO root-nodule
    owner. Application remains pending. Its original acquisition, figure-inspection,
    replication and taxonomic limitations remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 796155a625e750569d1d74b01709ec326d9cc94416d45db20b0d689f691a569f
- evidence_id: P11
  kind: record_content
  reference: reviews/structured/20261212T152157Z-vermicompost-citations-and-activity-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: The present compost-material hierarchy is supported, resolving the earlier
    product-versus-waste concern. One confirmed major citation finding remains open.
    A private two-row repair and three-node, two-edge experimental graph project cleanly
    while preserving all 3,217 other complete concepts. Maintained application and
    full acceptance remain pending. Its original acquisition, figure-inspection, replication
    and taxonomic limitations remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 2b273b313e9fc644a34c1490db4a1990f5e70f8997be27bc05c0425c5b25a478
- evidence_id: P12
  kind: record_content
  reference: reviews/structured/20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: One major citation finding and one minor synonym finding remain open. A
    private two-row repair and three-node, two-edge graph preserve all 3,217 unrelated
    complete concepts. The forest-floor material identity is retained; application
    and final acceptance are pending. Its original acquisition, figure-inspection,
    replication and taxonomic limitations remain attributed to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: ba9b0d9a5b847824d5a0d436b13643fc1629d68713410657b4e020fe4248a6bc
- evidence_id: P13
  kind: record_content
  reference: reviews/structured/20261212T154129Z-poultry-litter-alum-abundance-proposal/review.yaml
  locator: Immutable source assessment, exact experimental scope and access limitations
  summary: A three-node, two-edge laboratory graph is supported as a bounded abundance
    comparison. Its private native projection preserves all other target fields and
    3,217 unrelated concepts. The existing provisional minor PREGO provenance finding
    remains open; maintained application and final acceptance are pending. Its original
    acquisition, figure-inspection, replication and taxonomic limitations remain attributed
    to this historical observation.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 056a79d77a66968e0214e9d4bdc5d120cb54052d35e4381ce2ad2ad7de67da23
- evidence_id: REPAIR_E1
  kind: validation
  reference: .temp/soil-causal-20261210/thirteen-plus-roley-full-qc-terminal.json
  locator: Historical terminal report and exact test-only Git delta
  summary: The two obsolete groundwater expectations were repaired in ed3f143d5d0419f213fe266a971054fd37e02d94.
    Both focused regressions then passed. All curated domain/product bytes and all144
    historical proposal inputs remain unchanged; the current capture also includes
    the two repaired test files.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: 641d66ee1d5ef125a027f13ee857f3b5e142009fac01604ce6b5d693afdc75c6
- evidence_id: ENDPOINT_E1
  kind: prior_review
  reference: reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml
  locator: Separate current groundwater endpoint proposal F1
  summary: The source-checked private proposal identifies two native node-type mismatches.
    No maintained correction has occurred; the finding remains open.
  accessed_at: '2026-12-13T04:40:56Z'
  support: supports
  snapshot_sha256: d78fd4da58ae7aaa30b3249a7ffe8edc37d000f3e4fcbfe6e32514c7ba8ce14f
checks:
- check_id: C1
  name: Complete committed quality gate
  command: just qc
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  summary: Actual complete gate at ed3f143d5d0419f213fe266a971054fd37e02d94; terminal
    receipt and log hash verified.
- check_id: C2
  name: Applied full-corpus reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  summary: The final evidence-follow-up reproduction gate passed; 3205 records outside
    the original batch remained byte-identical before the separate six-owner revision.
- check_id: C3
  name: Final strict evidence check
  command: python -I scripts/run_shared_evidence_validator.py --strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  summary: Final applied check passed with only declared pre-existing exceptions and
    no obsolete rows.
- check_id: C4
  name: Ontology correspondence
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  summary: Applied configured ontology gate passed.
- check_id: C5
  name: Initial evidence check before repair
  command: python -I scripts/run_shared_evidence_validator.py --strict
  status: failed
  required: false
  exit_code: 2
  target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  summary: 'Historical failed attempt retained: two uncached Results quotations and
    four obsolete groundwater ledger rows. Superseded by the source-note repair and
    passing C3; not a current gate failure.'
- check_id: REPAIR1
  name: Previous full gate before regression repair
  command: just qc
  status: failed
  required: false
  exit_code: 1
  target_ids:
  - ENVO:03600016
  - ENVO:00001995
  - ENVO:01000236
  - ENVO:00002982
  - habitatmech:GOLD.74550d0576
  - ENVO:00002015
  - ENVO:00000003
  - ENVO:01001004
  - habitatmech:GOLD.ef9152b355
  - BTO:0001190
  - habitatmech:GOLD.36c18a2eff
  - habitatmech:GOLD.2d60be6d95
  - ENVO:00002192
  summary: 'Historical run at dc13: 1301 passed,27 skipped and2 failed. Both failures
    asserted the retired groundwater graph. The exact two-file test-only commit updates
    those assertions; the fresh passed C1 is authoritative.'
findings:
- finding_id: F1
  issue_key: envo-00001995-rock-deep-subsurface-context-parent
  category: identity
  severity: major
  status: resolved
  certainty: confirmed
  title: Generic rock inherits a deep-subsurface setting as a superclass
  description: 'Historical proposal finding: The parent contribution from GOLD.e314d69ca5
    treats deep terrestrial subsurface environment as a strictly broader material
    class. Its maintained definition instead denotes an environmental system. Add
    the guarded exclusion for the exact source path and resolved parent, preserving
    rock identity, ENVO:01000814 and both source paths.'
  target_ids:
  - ENVO:00001995
  field_paths:
  - parent_habitats
  evidence_ids:
  - P2
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source parent exclusion input
  rule_id: 'docs/CURATION.md and AGENTS.md: parent_habitats means strictly broader'
  normalization_reason: A confirmed setting-as-genus claim requires authoritative
    source-parent correction; reproducibility and schema validity do not make that
    hierarchy scientifically sound.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T102001Z-rock-weathering-proposal-review
    finding_id: F1
  disposition_reason: The exact GOLD context-parent exclusion removes the deep-subsurface
    setting while preserving the independent solid-material superclass and both source
    attestations. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F2
  issue_key: envo-00000003-gold-soil-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: The soil parent is not established as a genus of mine tailing
  description: 'Historical proposal finding: The ontology-grounded residue class inherits
    soil solely from the GOLD source path. Its definition and independent ontology
    parent do not establish that every mine tailing is soil. Exclude only this immediate
    source contribution with the exact source identifier, path and expected parent
    guard.'
  target_ids:
  - ENVO:00000003
  field_paths:
  - parent_habitats
  evidence_ids:
  - P7
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded immediate GOLD context-parent exclusion
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A non-broader parent or material causal overclaim requires
    authoritative-input curation; passing schema validation does not establish scientific
    support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate
    finding_id: F1
  disposition_reason: The exact GOLD exclusion removes the soil context parent while
    retaining the anthropogenic-material superclass and native CLOSE mapping. The
    reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F3
  issue_key: envo-00000003-observational-acidification-selection
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: A field comparison is presented as causal acidification succession and selection
  description: 'Historical proposal finding: The first two edges turn one sulfide-tailings
    comparison into a generic sequence and selection claim. Preserve field associations
    as context; causal direction and extension beyond the studied material require
    evidence or explicit limitation.'
  target_ids:
  - ENVO:00000003
  field_paths:
  - causal_graphs.edges
  - causal_graphs.description
  evidence_ids:
  - P7
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Maintained mechanism and protein-example claims
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A non-broader parent or material causal overclaim requires
    authoritative-input curation; passing schema validation does not establish scientific
    support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate
    finding_id: F2
  disposition_reason: The former causal acidification and selection claims are explicitly
    retired. The replacement graph contains only two measured whole-inoculum mesocosm
    responses at month twelve. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F4
  issue_key: envo-00000003-mixed-system-expression-and-process
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Culture and protein results are concatenated into a tailings-wide process
  description: 'Historical proposal finding: The expression and final process edges
    combine culture overexpression, electrode measurements and redox interpretations
    as one field mechanism ending in ATP conservation and drainage. Those studies
    do not establish the full intervening chain in tailings. Protein examples cannot
    bridge the experimental systems.'
  target_ids:
  - ENVO:00000003
  field_paths:
  - causal_graphs.nodes
  - causal_graphs.edges
  - causal_graphs.description
  evidence_ids:
  - P7
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Maintained mechanism and protein-example claims
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A non-broader parent or material causal overclaim requires
    authoritative-input curation; passing schema validation does not establish scientific
    support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate
    finding_id: F3
  disposition_reason: The cross-system chain and unsupported protein placements are
    explicitly retired with all former graph, node and edge identifiers recorded.
    The protein identities themselves are not declared false. The reviewed application
    is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final
    combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is
    closed by this local disposition.
- finding_id: F5
  issue_key: envo-01001004-groundwater-unrelated-pmids
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Four edges cite unrelated papers
  description: 'Historical proposal finding: Replace or retire the affected claims:
    PMID:26121419 and PMID:27779183 resolve to different papers. Correct intended
    identifiers are PMID:25721682 and PMID:27774985, respectively. Preserve the original
    history as an audit trail.'
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.edges.evidence.reference
  evidence_ids:
  - P8
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Maintained causal graph and citation claims
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Material citation or causal-scope failures require authoritative-overlay
    curation; schema success does not establish scientific support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T094502Z-groundwater-citation-and-field-response-review
    finding_id: F1
  disposition_reason: The four affected edges and unrelated PMID support are retired
    from the active graph; historical records remain. The replacement uses the verified
    Anderson field experiment. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F6
  issue_key: envo-01001004-groundwater-filtration-not-environment-selection
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Filtration enrichment is presented as aquifer selection
  description: 'Historical proposal finding: The second edge uses selects for where
    the study establishes presence and size-fraction enrichment. A field habitat attachment
    does not establish selection by the aquifer condition.'
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.edges
  evidence_ids:
  - P8
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Maintained causal graph and citation claims
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Material citation or causal-scope failures require authoritative-overlay
    curation; schema success does not establish scientific support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T094502Z-groundwater-citation-and-field-response-review
    finding_id: F2
  disposition_reason: The selection edge is removed. The new community endpoint is
    an early clone-library fraction after acetate injection, with neither absolute
    population growth nor environmental selection inferred. The reviewed application
    is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final
    combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is
    closed by this local disposition.
- finding_id: F7
  issue_key: envo-01001004-groundwater-pili-metabolic-function
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Structural observations are promoted to functional compensation
  description: 'Historical proposal finding: The fourth edge asserts pili-mediated
    metabolic interaction that compensates for missing biosynthetic pathways. The
    inspected source presents this as a possible interpretation of structures and
    genomic omissions.'
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.nodes
  - causal_graphs.edges
  evidence_ids:
  - P8
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Maintained causal graph and citation claims
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Material citation or causal-scope failures require authoritative-overlay
    curation; schema success does not establish scientific support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T094502Z-groundwater-citation-and-field-response-review
    finding_id: F3
  disposition_reason: The asserted pili-function edge is removed. No pili mediator
    is introduced into the two parallel field-treatment responses. The reviewed application
    is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final
    combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is
    closed by this local disposition.
- finding_id: F8
  issue_key: envo-01001004-groundwater-inferred-redox-handoff-chain
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Inferred pathways become a demonstrated cross-study chain
  description: 'Historical proposal finding: The final edge presents fermentation
    products feeding sequential handoffs as an observed mechanism. Its source analyzes
    genomic potential across distinct sample cohorts. Retention would require explicit
    computational scope and an edge supported by that analysis; full Wrighton evidence
    remains a separate limitation.'
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.description
  - causal_graphs.edges
  evidence_ids:
  - P8
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Maintained causal graph and citation claims
  rule_id: docs/CURATION.md and .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Material citation or causal-scope failures require authoritative-overlay
    curation; schema success does not establish scientific support.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T094502Z-groundwater-citation-and-field-response-review
    finding_id: F4
  disposition_reason: The unsupported fermentation and handoff chain is removed. The
    new graph preserves one treatment zone, approximate dates, groundwater concentrations
    and the later rebound limitation. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F9
  issue_key: habitatmech-gold.36c18a2eff-product-waste-role
  category: provenance
  severity: minor
  status: resolved
  certainty: provisional
  title: Vermicompost product versus discarded-waste role needs evidence
  description: 'Historical proposal finding: Historical concern: A vermicompost material
    can be a useful finished product. The qualified GOLD source is under Solid waste,
    but the CLASS decision and inspected current descriptions do not establish that
    every represented product retains a discarded-waste role. No automatic parent
    removal is justified without source interpretation.'
  target_ids:
  - habitatmech:GOLD.36c18a2eff
  field_paths:
  - parent_habitats
  evidence_ids:
  - P11
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact vermicompost source and material-role interpretation
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: minor
  normalization_reason: A bounded source-intent, member-context or terminology gap;
    this is not a demonstrated wrong habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T152157Z-vermicompost-citations-and-activity-proposal
    finding_id: F1
  disposition_reason: 'The previously resolved material-role assessment remains supported:
    the record retains its compost genus and does not require a discarded-waste role.
    No status or identity change is introduced. The reviewed application is committed
    at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed the final combined gate
    at ed3f143d5d0419f213fe266a971054fd37e02d94. No external issue is closed by this
    local disposition.'
- finding_id: F10
  issue_key: habitatmech-gold.36c18a2eff-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Active definition notes cite two unrelated publications
  description: 'Historical proposal finding: The same maintained decision and definition
    notes cite PMID 28800592 and DOI:10.1016/j.biortech.2017.08.012 as support for
    vermicompost. Europe PMC identifies the PMID as a Coxsackievirus myocarditis study,
    with DOI:10.1371/journal.pone.0182643. Crossref identifies the supplied Bioresource
    Technology DOI as a hazelnut-char hydrothermal conversion study. Neither supports
    the asserted earthworm-compost definition. A private two-row repair is assessed
    but not applied.'
  target_ids:
  - habitatmech:GOLD.36c18a2eff
  field_paths:
  - curation_history
  evidence_ids:
  - P11
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact active source decision citation notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native definition citation notes
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T152157Z-vermicompost-citations-and-activity-proposal
    finding_id: F2
  disposition_reason: Both authoritative note rows now explicitly withdraw the myocarditis
    and hazelnut-char citations and use inspected earthworm-compost evidence. The
    native definition, synonyms, parent and frozen counts are retained. The reviewed
    application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca and passed
    the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94. No external
    issue is closed by this local disposition.
- finding_id: F11
  issue_key: habitatmech-gold.2d60be6d95-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Active definition notes cite unrelated publications
  description: 'Historical proposal finding: Both maintained notes cite a pesticide-detection
    PMID and a Xanthomonas multispecies-biofilm DOI. These identifiers do not support
    the forest-floor wood definition. The private replacement cites inspected deadwood
    studies; application remains pending.'
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  field_paths:
  - curation_history
  evidence_ids:
  - P12
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal
    finding_id: F1
  disposition_reason: Both authoritative note rows now withdraw the unrelated pesticide-detection
    and multispecies-biofilm references and cite inspected forest-floor deadwood evidence.
    The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F12
  issue_key: habitatmech-gold.2d60be6d95-coarse-wood-exact-synonym
  category: identity
  severity: minor
  status: resolved
  certainty: confirmed
  title: Size-limited coarse wood is not an exact synonym of unrestricted decayed
    wood litter
  description: 'Historical proposal finding: The definition includes fallen branches
    and wood without a minimum size. The exact synonym coarse woody debris litter
    introduces a size qualification; the Forest Service protocol distinguishes coarse
    from fine debris. Remove this exact synonym while preserving the definition and
    decomposing wood litter alias. No protocol-specific size cutoff is imposed on
    the habitat.'
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  field_paths:
  - synonyms
  evidence_ids:
  - P12
  - E1
  - E2
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definition, synonyms and definition parent
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal
    finding_id: F2
  disposition_reason: The size-restricted exact synonym is removed from the native
    definition row and generated record. The unrestricted forest-floor definition
    and decomposing-wood alias remain. The reviewed application is committed at 56de97c46d9761cf441ca783bb98687ef0c4d3ca
    and passed the final combined gate at ed3f143d5d0419f213fe266a971054fd37e02d94.
    No external issue is closed by this local disposition.
- finding_id: F13
  issue_key: envo-00002192-prego-36987-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: provisional
  title: Unlabeled metazoan PREGO association needs sample-level role verification
  description: 'Historical proposal finding: The unchanged PREGO association for NCBITaxon:36987
    still lacks inspected sample-level support. The prior review identified it as
    the metazoan Coptotermes formosanus; this pass has not re-fetched that taxonomy
    response or the original association samples. Preserve its source attribution
    and tied score without assigning a microbial, characteristic or host role. The
    proposed graph does not use this taxon. Current remaining work: The PREGO association
    remains a source-attributed, unlabeled observation whose original sample role
    was not reconstructed. The alum experiment does not resolve this provenance question
    or use the taxon as its mediator.'
  target_ids:
  - ENVO:00002192
  field_paths:
  - characteristic_taxa[0]
  evidence_ids:
  - P13
  - E1
  - E2
  - E3
  - E4
  - E6
  rule_id: 'Native checklist: source scope, strictly broader parents and evidence
    strength; docs/CURATION.md'
  native_severity: minor
  normalization_reason: Taxonomy identity is confirmed, but the record explicitly
    attributes an observed source association and does not set is_characteristic.
    Non-microbial identity alone does not prove the ecological association false,
    so this is a bounded provisional provenance finding, not a blocker.
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source-concept grounding and review depth
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: generated identity, parents, status and attestations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: source inventory transformations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source-scored taxon associations
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T154129Z-poultry-litter-alum-abundance-proposal
    finding_id: F1
- finding_id: F14
  issue_key: envo-01001004-groundwater-measured-endpoint-types
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.edges.predicate
  evidence_ids:
  - ENDPOINT_E1
  - E1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative groundwater endpoint types and assay representation
  - repository: CultureBotAI/HabitatMech
    path: tests/test_stage2_causal_graph_curation.py
    role: Existing regression expectations for the curated endpoint predicate
  title: Measured groundwater endpoints use exposure and community types
  description: The uranium-concentration node uses ENVIRONMENTAL_FACTOR and the Geobacteraceae
    clone-fraction node uses COMMUNITY. The validated private correction uses ENVIRONMENTAL_PARAMETER
    and an explicit EXPERIMENTAL_FACTOR assay with a clone-fraction predicate. Apply
    the matching existing-test change in the same later batch.
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded representation mismatch. Existing response directions
    and source support are retained; no source citation or field-effect rejection
    is asserted.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T000719Z-groundwater-endpoint-representation-proposal
    finding_id: F1
assessments:
- assessment_id: A1
  area: graph
  topic: 'saprolite: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:03600016
  evidence_ids:
  - E1
  - E2
  - E6
  - P1
  summary: Nine-month, 28 C microcosms of one ultramafic saprolite, with three jars
    per treatment. Outcomes concern DTPA extraction. Molecular mediation, metal speciation
    and field rates were not determined.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1139/w03-039. No universal habitat mechanism or independent
    replication is inferred.'
- assessment_id: A2
  area: graph
  topic: 'rock: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00001995
  evidence_ids:
  - E1
  - E2
  - E6
  - P2
  summary: A laboratory experiment on fresh Rio Blanco Quartz Diorite links live interface
    inoculation to iron oxidation in a dilute-acid-extractable pool and ion-specific
    changes in a later acid challenge. This is one prepared rock substrate under the
    stated culture conditions, not a response of every rock type or an in-situ weathering
    rate. The same experiment also supports the separately curated saprolite-bedrock-interface
    inoculum record; these two graph placements are not independent studies.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1073/pnas.1909970117. No universal habitat mechanism
    or independent replication is inferred.'
- assessment_id: A3
  area: graph
  topic: 'basalt: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000236
  evidence_ids:
  - E1
  - E2
  - E6
  - P3
  summary: The BioRock experiment measured a higher heavy rare-earth element panel
    after Sphingomonas desiccabilis inoculation of olivine-basalt slides under two
    simulated gravity conditions. The endpoint follows fixation and acid preservation.
    The graph describes the complete inoculation protocol, without assigning a molecular
    mediator, a gravity effect, or a field weathering rate.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1038/s41467-020-19276-w. No universal habitat mechanism
    or independent replication is inferred.'
- assessment_id: A4
  area: graph
  topic: 'clay: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002982
  evidence_ids:
  - E1
  - E2
  - E6
  - P4
  summary: Laboratory response of Shewanella oneidensis MR-1 in ferruginous smectite
    suspensions. This example does not establish activity throughout clay habitats,
    a specific electron-transfer protein, or a field rate.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1128/AEM.68.12.6256-6262.2002. No universal habitat
    mechanism or independent replication is inferred.'
- assessment_id: A5
  area: graph
  topic: 'deep subsurface clay-rich material: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.74550d0576
  evidence_ids:
  - E1
  - E2
  - E6
  - P5
  summary: Laboratory example using recovered subsurface material; no intact-rock
    rate, repository performance, exclusive microbial mediator or hydrogen dose effect
    is asserted.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1016/j.clay.2019.03.020. No universal habitat mechanism
    or independent replication is inferred.'
- assessment_id: A6
  area: graph
  topic: 'volcanic rock: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002015
  evidence_ids:
  - E1
  - E2
  - E6
  - P6
  summary: A laboratory example for volcanic rock uses the olivine-basalt slides of
    the BioRock experiment. The BioRock experiment measured a higher heavy rare-earth
    element panel after Sphingomonas desiccabilis inoculation of olivine-basalt slides
    under two simulated gravity conditions. The endpoint follows fixation and acid
    preservation. The graph describes the complete inoculation protocol, without assigning
    a molecular mediator, a gravity effect, or a field weathering rate. This is the
    same experiment proposed for the basalt owner ENVO:01000236, not independent replication.
    The evidence does not establish a response shared by all volcanic rocks.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1038/s41467-020-19276-w. No universal habitat mechanism
    or independent replication is inferred.'
- assessment_id: A7
  area: graph
  topic: 'mine tailing: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000003
  evidence_ids:
  - E1
  - E2
  - E6
  - P7
  - E3
  - E4
  summary: 'TV versus TIV in acid-washed Aguablanca tailings with iron-oxidizing,
    iron-reducing and sulfate-reducing inocula: 22 degrees C, illumination, three
    destructively sampled replicates per time point. Effects concern the complete
    added algal inoculum; carrier effects and specific microbial mediation were not
    isolated.'
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: PMID:21965397. No universal habitat mechanism or independent
    replication is inferred.'
- assessment_id: A8
  area: graph
  topic: 'groundwater: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - E1
  - E2
  - E6
  - P8
  summary: 'One uranium-contaminated alluvial aquifer field experiment: acetate injection
    with a bromide tracer, 15 downgradient monitoring wells and three upgradient controls.
    Early dissolved-uranium and DNA-composition responses are separate endpoints;
    later uranium rebound and community succession limit duration. Wells share one
    treatment zone. Specific microbial mediation and absolute population growth were
    not isolated.'
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: PMID:14532040. No universal habitat mechanism or independent
    replication is inferred.'
- assessment_id: A9
  area: graph
  topic: 'soil microcosm surface biofilm: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ef9152b355
  evidence_ids:
  - E1
  - E2
  - E6
  - P9
  summary: Soil-surface biofilm example in autoclaved Hagerstown silt-loam microcosms,
    incubated at 22-23 degrees Celsius under continuous illumination. The comparison
    concerns the complete DG1 inoculation protocol after three days, not an isolated
    assimilation pathway or a general field response.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.3389/fenvs.2018.00156. No universal habitat mechanism
    or independent replication is inferred.'
- assessment_id: A10
  area: graph
  topic: 'root nodule: applied evidence scope'
  outcome: supported
  target_ids:
  - BTO:0001190
  evidence_ids:
  - E1
  - E2
  - E6
  - P10
  summary: Lotus japonicus MG-20 nodules inoculated with Mesorhizobium loti MAFF303099,
    assessed four weeks after inoculation. Acetylene reduction is a comparative nitrogenase
    assay, not an absolute nitrogen-fixation flux. The experiment does not establish
    an oxygen-mediated causal chain.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1111/nph.16077. No universal habitat mechanism or independent
    replication is inferred.'
- assessment_id: A11
  area: graph
  topic: 'vermicompost: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.36c18a2eff
  evidence_ids:
  - E1
  - E2
  - E6
  - P11
  summary: Cow-manure material collected after one month of active vermicomposting,
    compared with manure incubated without earthworms. Ten mature Eisenia andrei processed
    200 g fresh manure per mesocosm at 20 degrees C; three replicates per treatment.
    This endpoint does not represent fully matured vermicompost or other earthworm
    species and feedstocks.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1371/journal.pone.0031895. No universal habitat mechanism
    or independent replication is inferred.'
- assessment_id: A12
  area: graph
  topic: 'decayed wood litter: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2d60be6d95
  evidence_ids:
  - E1
  - E2
  - E6
  - P12
  summary: Prepared Nothofagus solandri discs placed in the forest-floor F-layer at
    Craigieburn, New Zealand, with two initial nitrogen treatments and harvests at
    six and thirteen months. Comparisons concern seven fungal arrival histories; the
    no-inoculum treatment was excluded from statistical tests.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.1111/j.1461-0248.2011.01722.x. No universal habitat
    mechanism or independent replication is inferred.'
- assessment_id: A13
  area: graph
  topic: 'poultry litter: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E1
  - E2
  - E6
  - P13
  summary: Laboratory incubation of mixed, de-caked sawdust litter collected before
    the fifth flock from one Kentucky broiler house. Three containers per treatment
    were incubated at 25 C. The selected comparisons concern DNA-based abundance estimates;
    pH mediation, viable cell counts and ammonia flux were not isolated.
  details: 'The complete applied graph preserves the inspected study limits. Active
    source references: DOI:10.2134/jeq2008.0024. No universal habitat mechanism or
    independent replication is inferred.'
- assessment_id: A14
  area: provenance
  topic: Poultry-litter PREGO taxon association
  outcome: unknown
  target_ids:
  - ENVO:00002192
  evidence_ids:
  - E1
  - P13
  summary: The original sample role of the retained PREGO taxon association remains
    unresolved. The new alum-incubation graph neither depends on that association
    nor resolves it.
- assessment_id: A15
  area: representation
  topic: Groundwater measured endpoint types
  outcome: concern
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - ENDPOINT_E1
  summary: The field-response source remains supported. Its measured uranium concentration
    and clone-library fraction still need the separately reviewed native type/assay
    correction.
actions:
- action_id: ACT1
  description: Resolve the original sample role and taxonomy provenance of the retained
    poultry-litter PREGO association before treating it as a characteristic resident.
  finding_ids:
  - F13
  target_ids:
  - ENVO:00002192
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: source-concept grounding and review depth
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: generated identity, parents, status and attestations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: source inventory transformations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source-scored taxon associations
  acceptance_checks:
  - Trace the exact source association and sample role using inspected evidence.
  - Preserve source attribution, units, generated-input ownership and finding continuity.
- action_id: ACT2
  description: Apply the reviewed overlay and matching existing regression update
    after the frozen acceptance sequence and an execution-base recheck.
  finding_ids:
  - F14
  target_ids:
  - ENVO:01001004
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative groundwater endpoint types and assay representation
  - repository: CultureBotAI/HabitatMech
    path: tests/test_stage2_causal_graph_curation.py
    role: Existing regression expectations for the curated endpoint predicate
  generator: Native overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Preserve stable graph/node/edge identifiers, source notes and existing history;
    append one actual UPDATE_CAUSAL_GRAPH event and one native session history.
  - Recheck overlap with intervening curation and test changes; keep this correction
    distinct from the twenty-four and twelve-owner plans.
  - Inspect the complete canary, generated diff and rendered product; run focused
    regression, strict schema/evidence checks, reproduction and full QC.
  - Resolve only this endpoint-representation finding after verified application;
    do not resolve the separate historical citation review here.
limitations:
- Same-agent partial follow-up; no independent peer review or exhaustive graph coverage.
- Predecessor source-access, raw-data, figure-inspection, replication and taxonomic
  limitations remain in force. Their obsolete application-pending statements are historical;
  this review establishes only the application documented here.
- The mine-tailing publisher rendering identifies itself as a rewritten summary. No
  exact quotation is certified from it; inspected original Figure 1 and bounded interpretive
  notes support the selected contrasts.
- Repeated BioRock placement in basalt and volcanic rock is shared evidence, not independent
  replication. Prepared-material responses and habitat context edges do not establish
  molecular mediation or universal field rates.
- The final evidence validator retains 186 declared pre-existing exceptions. A passing
  checker is not independent scientific validation of those exceptions or unquoted
  notes.
- No source file was uploaded in this follow-up. User-designated articles and licensed
  originals remain local; historical registration-pending and failed transport results
  are not upgraded to shared status.
- The poultry-litter PREGO association remains unresolved. No external issue state
  was freshly checked or closed, and no merge or branch publication is asserted.
- The first combined full gate failed on two stale regression expectations. That failure
  is retained as historical evidence; acceptance relies on the fresh full gate at
  the test-only successor commit, not on relabeling the failed receipt.
- The newly documented groundwater endpoint issue is carried as open F14 with its
  proposal lineage. Acceptance of the committed field-response graph does not resolve
  that representation issue. Save the endpoint proposal first so the later applied
  review retains a resolvable prior occurrence.
links:
- reviews/structured/20261212T100934Z-saprolite-incubation-proposal-review/review.yaml
- reviews/structured/20261212T102001Z-rock-weathering-proposal-review/review.yaml
- reviews/structured/20261212T103232Z-basalt-biorock-proposal-review/review.yaml
- reviews/structured/20261212T104403Z-clay-smectite-respiration-proposal/review.yaml
- reviews/structured/20261212T105328Z-deep-clay-slurry-sulfur-proposal/review.yaml
- reviews/structured/20261212T141845Z-volcanic-rock-biorock-example/review.yaml
- reviews/structured/20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate/review.yaml
- reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
- reviews/structured/20261212T145649Z-surface-biofilm-n-retention-proposal/review.yaml
- reviews/structured/20261212T150650Z-bto-root-nodule-leghemoglobin-proposal/review.yaml
- reviews/structured/20261212T152157Z-vermicompost-citations-and-activity-proposal/review.yaml
- reviews/structured/20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal/review.yaml
- reviews/structured/20261212T154129Z-poultry-litter-alum-abundance-proposal/review.yaml
- reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml
```
