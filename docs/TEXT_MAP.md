# Semantic text map inputs

`just text-map-inputs` validates a preview of the **complete current corpus**.
It emits a summary; it does not run a model, generate coordinates or publish a map.
`just text-map-inputs --output build/text-map/inputs.jsonl` atomically exports
versioned semantic inputs for the shared fleet embedding pipeline.

For a canary, add `--limit 32` or repeat `--record data/habitats/<category>/<record>.yaml`.
The receipt explicitly says `subset`. A canary cannot stand in for full map
coverage. A temporary SQLite index keeps file/identifier bookkeeping bounded
in memory. Habitat resolves parent labels from its small complete corpus and vendored
ontology slice even for a canary, keeping each record's full/canary hash equal.

Each JSONL row has `identifier`, `label`, `category`, `page`, `source_path`,
`text`, `text_sha256` and `adapter_version`. The selected semantic fields
exclude citations, curation history, data-source counts and assembly/accession
identifiers. The source YAML is never edited. Duplicate identifiers and
symlink/outside-corpus paths are refused before output is published.

The habitat adapter includes names, definition/category, synonyms, resolved
broader-habitat labels, environmental parameters and explicitly distinguished
observed versus characteristic taxa. Page targets follow the existing site's
label-plus-identifier slug rule.

The installed CLAW runtime is `scripts/embedding_pipeline.py`; its separate
locked environment and exact build commands are in the [maintained runtime guide](../conf/embedding-runtime/README.md).
Normal rendering and verification do not install that model environment or run
inference. When record membership or selected semantic fields change, export
fresh full inputs, reuse the existing profile-bound vector cache to encode only
new or changed text, regenerate PaCMAP, and validate the complete bundle before
rendering. A stale bundle must be refreshed before publishing curated changes.

## Validated site publication

`conf/text_map.yaml` is enabled. The common BGE/PaCMAP bundle is stored at
`data/text_map/`, with its selected generation named in `current.json`. The
generation's `manifest.json` records the full input identity and coverage counts.
The public HabitatMech map uses the shared CLAW reader at `pages/text-map/`.
Its release index links directly to the validated coordinates. The landing page
and map display coverage from the same staged manifest.

Rendering exports fresh **full-corpus** JSONL and validates the current pointer,
artifact checksums, complete input identity and pinned common BGE profile. The
runtime stages the selected `index.html`, `points.json` and `manifest.json` at
`pages/text-map-source/`. The standalone page keeps its data embedded and
offers a point preview even when downloaded. After a projection refresh
with the click-only producer, run `uv run python scripts/adhoc/standalone_hover_20261228.py`
to check the source template. Repeat with `--write` before rendering. This
selects a new immutable generation with identical point bytes and a new
HTML checksum. The existing generation remains intact. Once the governed
producer includes point previews, use its output directly. Missing
runtime or current pointer, stale inputs and invalid checksums fail an enabled
build. The ordinary renderer builds the entire site in a sibling temporary
directory. If validation, page rendering or installation fails, the prior
landing page, map source and viewer stay together. Concurrent installs use the
sibling `.pages-install.lock` directory. After a hard process kill, confirm
that no renderer is running. If `pages/` is missing, rename the saved
`.pages-render-*-previous` directory back to `pages/`. If both exist, retain
the recovery copy while verifying the installed site. Then remove the stale
lock directory and run `just render` and `just render-check`. An interrupted
rollback also leaves this lock in place for recovery. The separate root 404
page is staged on its own volume before publication.

`just render-check` uses the same validation and staging inside a temporary site.
These checks do not download weights, encode text or fit PaCMAP. A canary cannot
satisfy the full-corpus publication check.

Staging binds the exact immutable generation approved during preflight. A changed
current pointer or substituted generation fails validation before publication
(CLAW #429).

## Refreshing the shared reader

From the HabitatMech checkout root, use a local CLAW checkout containing the
reviewed viewer release. Supply its full 40-character Git commit SHA.

```sh
uv run python -m habitatmech.map_viewer_release /path/to/culturebotai-claw FULL_CLAW_COMMIT_SHA
just render
just render-check
```

The refresh reads `src/kg_microbe_embeddings/viewer/release.json` and the two
asset blobs from that commit, checks both SHA-256 digests, then switches
`scripts/map_viewer/lock.json` to the complete revision directory. Normal site
builds verify the two local files offline. The viewer lock is independent of
the embedding runtime’s governed-file pin.

Commit the lock, its two pinned assets and the generated pages together.
Remove a superseded viewer revision directory in that same PR once local builds
using it have completed. Git retains the previous release for rollback.
Exercise the canonical map route, a bookmarked query, and a record link through
both the canvas and keyboard-accessible results. Compare behavior on a phone
and desktop, and confirm the original source bundle still matches the release
that was live before the migration.

The governed producer verifies a cached embedding for every eligible input before
it chooses the plotted sample. The matrix shape in the projection manifest counts
only the selected vectors. The viewer reports the full eligible count as embedded
and the plotted sample size as shown.

After deployment, run the Chrome check from the matching release checkout.
It verifies the served reader against the lock, compares the original coordinates
and record links, and checks keyboard, pointer and module-failure behavior. The
optional route check compares the actual HTML of every plotted record to the build.

```sh
uv run --no-project --with playwright python scripts/adhoc/check_shared_map_pilot.py \
  https://culturebotai.github.io/HabitatMech/pages/ --check-live-routes
```
