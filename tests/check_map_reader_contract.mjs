// Exercise the installed reader with HabitatMech's real projection and a sampled cohort.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';

const directory = new URL('../pages/text-map/', import.meta.url);
const read = name => readFileSync(new URL(name, directory));
const viewer = await import('data:text/javascript;base64,' + read('viewer.js').toString('base64'));
const index = viewer.readIndex(JSON.parse(read('index.json')));
const set = index.sets.find(item => item.id === index.default_set);
const bytes = read(set.path);
assert.equal(createHash('sha256').update(bytes).digest('hex'), set.sha256);
const rows = JSON.parse(bytes);
const root = new URL('https://example.invalid/HabitatMech/pages/');
const data = viewer.readSet(set, rows, null, root);
assert.equal(data.points.length, set.coverage.shown);
assert.equal(data.points[0].href, new URL(rows[0].page, root).href);

const sampled = {...set, coverage: {total: 5, eligible: 5, embedded: 5, shown: 3}};
assert.equal(viewer.readSet(sampled, rows.slice(0, 3), null, root).coverage.embedded, 5);
