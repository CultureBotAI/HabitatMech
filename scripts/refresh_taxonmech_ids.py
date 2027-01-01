"""Pin only displayed taxa with a record in a successful TaxonMech Pages deployment.

Run from the HabitatMech root, using a local TaxonMech checkout containing that commit.
Omit --write to compare the result with the committed pin without changing it.
"""

import argparse
import gzip
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts import render_pages

PIN = render_pages.REPO_ROOT / "conf" / "taxonmech_ids.txt"


def published_ids(wanted, read):
    """Use the same bucket and exact record key as the TaxonMech viewer."""
    groups = defaultdict(set)
    for identifier in wanted:
        match = re.fullmatch(r"NCBITaxon:([1-9][0-9]*)", identifier)
        if match:
            groups[f"{int(match[1]) // 1000:04d}"].add(identifier)

    numbers = set()
    buckets = set(json.loads(read("index.json"))["buckets"])
    for bucket in sorted(groups.keys() & buckets):
        records = json.loads(gzip.decompress(read(f"{bucket}.json.gz")))
        for key in groups[bucket] & records.keys():
            if records[key]["label"].strip() and records[key]["html"].strip():
                numbers.add(int(key.split(":")[1]))
    return numbers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="local TaxonMech checkout")
    parser.add_argument("commit", help="full SHA of the published TaxonMech commit")
    parser.add_argument("--write", action="store_true", help="replace the pin after reading all shards")
    args = parser.parse_args()
    if not re.fullmatch("[0-9a-f]{40}", args.commit):
        parser.error("supply the full published commit SHA")

    wanted = {
        row["taxon_id"]
        for _, doc in render_pages.load_records()
        for row in (doc.get("characteristic_taxa") or [])[:render_pages.TAXA_SHOWN]
    }
    # One Git reader for all required shards, even in a sparse checkout.
    cmd = ["git", "-C", str(args.repo), "cat-file", "--batch"]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
        def read(name):
            git.stdin.write(f"{args.commit}:pages/taxon-details/{name}\n".encode())
            git.stdin.flush()
            header = git.stdout.readline().split()
            if len(header) != 3 or header[1] != b"blob":
                raise ValueError(f"missing TaxonMech publication file: {name}")
            data = git.stdout.read(int(header[2]))
            if git.stdout.read(1) != b"\n":
                raise ValueError(f"incomplete TaxonMech publication file: {name}")
            return data

        numbers = published_ids(wanted, read)
        git.stdin.close()
        if git.wait() or not numbers:
            raise ValueError("failed to read published TaxonMech records")

    text = (
        f"# TaxonMech pages/taxon-details at {args.commit}\n"
        "# Renew: uv run python -m scripts.refresh_taxonmech_ids <checkout> <published-sha> --write\n"
        "# Then run just render. Each number is the suffix of an NCBITaxon identifier.\n"
    ) + "".join(f"{n}\n" for n in sorted(numbers))
    print(f"{len(numbers)} published records among {len(wanted)} displayed IDs")
    if args.write:
        with TemporaryDirectory(dir=PIN.parent) as directory:
            candidate = Path(directory) / PIN.name
            candidate.write_text(text, encoding="ascii")
            candidate.replace(PIN)
    elif not PIN.is_file() or PIN.read_text(encoding="ascii") != text:
        raise SystemExit("TaxonMech pin differs. Use --write to refresh it.")


if __name__ == "__main__":
    main()
