# Corpus workflow details

Read this before an upstream refresh or re-extraction, any change under
`data/raw/`, resolving a merge conflict, a corpus change that retires a record URL
(a deleted page, or a changed label or identifier), or retracting a published
redirect. It holds the full text of four rules from the "Safe corpus workflow"
section of [AGENTS.md](../../AGENTS.md): extractor drift and raw inventories,
merge resolution, retired URLs, and redirect retraction. The other rules in that
section (canary before a bulk write, never renaming a record file directly,
recording the session in `history/`) are written in full only in AGENTS.md, and
all of them still apply.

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
Generated artifacts — `README.md`, `pages/`, `data/habitats/` (including
`data/habitats/RETIRED.tsv`), `curation/term_requests/` — take either side and
are then *regenerated*; hand merging an output is meaningless. Curation inputs —
including every table listed in `INPUTS` in `scripts/check_curation_floor.py`,
such as `curation/decisions.tsv`, `curation/term_requests.tsv`,
`curation/term_requests_excluded.tsv` and `curation/redirects_retracted.tsv` —
carry rows that exist nowhere else and must be resolved by hand, then staged
immediately. Never run a blanket `git checkout --ours/--theirs` across a mixed
conflict set: it reaches the inputs too, and an input that loses rows still
reproduces a corpus that is internally consistent, in step with its site, and
green under every other `just qc` gate (#219).

`just curation-floor`, which `just qc` also runs, is the gate that catches it.
Run it before committing the merge. It requires every identifier found at
`origin/main`, `HEAD` or `MERGE_HEAD`; once the merge is committed, `HEAD` is the
merge itself and `MERGE_HEAD` is gone, so a lost row that was never on `main` is
no longer seen. It compares identifiers only, so a reverted hand edit, which
keeps its identifier, also passes (#221).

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
