"""The offline pin includes only displayed IDs with a published record."""

import gzip
import json


def test_pin_intersects_displayed_taxa_with_published_details():
    from scripts.refresh_taxonmech_ids import published_ids

    record = {"label": "Example", "html": "<p>Example</p>"}
    files = {
        "index.json": b'{"buckets":["0000","0001"]}',
        "0000.json.gz": gzip.compress(json.dumps({"NCBITaxon:562": record, "NCBITaxon:9": record}).encode()),
        "0001.json.gz": gzip.compress(json.dumps({"NCBITaxon:1423": record}).encode()),
    }
    wanted = {"NCBITaxon:2", "NCBITaxon:36987", "NCBITaxon:562", "NCBITaxon:1423"}
    assert published_ids(wanted, files.__getitem__) == {562, 1423}
