# Corpus workflow details

Read this before an upstream refresh or re-extraction, any change under
`data/raw/`, resolving a merge conflict, a corpus change that retires a record URL
(a deleted page, or a changed label or identifier), or retracting a published
redirect. It holds the full text of the
"Safe corpus workflow" rules summarized in [AGENTS.md](../../AGENTS.md); those
rules, including the canary before a bulk write, still apply.

## Upstream refresh, re-extraction and raw inventories

For an upstream refresh:

```bash
just extract-inventory-dry
just extract-inventory
just seed
just seed-canary ENVO:00001998
just seed-apply --force
just seed-apply --force --prune  # only when stale category files should be removed
```

**Treat extractor drift as evidence to inspect.** Re-extraction compares
upstream bytes with `data/raw/MANIFEST.yaml`. Investigate a mismatch before using
`--allow-drift`; a different upstream checkout can reproduce a consistently
wrong corpus just as faithfully as a correct one.

`data/raw/GOLD_MANIFEST.yaml` separately covers inventories derived from the
GOLD bulk export and API. Run `just provenance-check` after changing any raw
inventory; large sources and credentials remain uncommitted.

## Merge conflicts

**Resolve a merge by class, never in bulk.** A merge into a curation branch
conflicts in two kinds of file at once, and they take opposite treatments.
Generated artifacts — `README.md`, `pages/`, `data/habitats/`, `RETIRED.tsv`,
`curation/term_requests/` — take either side and are then *regenerated*; hand
merging an output is meaningless. Curation inputs — `curation/decisions.tsv`,
`term_requests.tsv`, `term_requests_excluded.tsv`, `redirects_retracted.tsv` —
carry rows that exist nowhere else and must be resolved by hand, then staged
immediately. Never run a blanket `git checkout --ours/--theirs` across a mixed
conflict set: it reaches the inputs too, and an input that loses rows still
reproduces a corpus that is internally consistent, in step with its site, and
green under `just qc` (#219). `just curation-floor` is the check that catches it.

## Retired URLs and redirect retraction

**Retired URLs require a post-commit pass.** A deleted working-tree page is not
visible to the history-based redirect builder until committed. The sequence is:

1. seed and commit the corpus change;
2. run `just redirects` and `just render`;
3. commit the redirect and site updates.

Do not prune on partial `--only` or `--limit` runs.

**Retracting a published redirect needs a decision row, not a deletion.** The
builder reads the committed map, so a row deleted from the working tree comes
straight back. Record it in `curation/redirects_retracted.tsv` with a curator
and a reason, then rebuild. See [docs/CURATION.md](../CURATION.md).
