"""Pin the shared CLAW map reader and verify its two static assets offline."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path

ASSETS = ("viewer.js", "viewer.css")
UPSTREAM = "src/kg_microbe_embeddings/viewer"


def _revision(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("map viewer requires a full 40-character CLAW commit SHA")
    return value


def _verify(manifest: dict, contents: dict[str, bytes]) -> None:
    files = manifest.get("files")
    if manifest.get("format_version") != 1 or not isinstance(files, dict) or set(files) != set(ASSETS):
        raise ValueError("map viewer release must contain exactly viewer.js and viewer.css in format version 1")
    for name, data in contents.items():
        if hashlib.sha256(data).hexdigest() != files[name]:
            raise ValueError(f"map viewer checksum mismatch for {name}")


def read_assets(directory: Path) -> dict[str, bytes]:
    lock = json.loads((directory / "lock.json").read_text(encoding="utf-8"))
    release = directory / _revision(lock["revision"])
    contents = {name: (release / name).read_bytes() for name in ASSETS}
    _verify(lock, contents)
    return contents


def refresh(claw: Path, revision: str, directory: Path) -> None:
    """Validate the upstream Git objects, then atomically select the local release."""
    revision = _revision(revision)
    if subprocess.check_output(["git", "-C", str(claw), "cat-file", "-t", revision]).strip() != b"commit":
        raise ValueError("map viewer revision must identify a Git commit")

    def blob(name: str) -> bytes:
        return subprocess.check_output(["git", "-C", str(claw), "show", f"{revision}:{UPSTREAM}/{name}"])

    manifest = json.loads(blob("release.json"))
    contents = {name: blob(name) for name in ASSETS}
    _verify(manifest, contents)
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as temporary:
        temp = Path(temporary)
        new = temp / revision
        new.mkdir()
        for name, data in contents.items():
            (new / name).write_bytes(data)
        target = directory / revision
        try:
            new.rename(target)
        except OSError:
            if not target.is_dir():
                raise
            # The same generation may already exist. Never replace a modified release.
            _verify(manifest, {name: (target / name).read_bytes() for name in ASSETS})
        lock = {"format_version": 1, "revision": revision, "files": manifest["files"]}
        staged = temp / "lock.json"
        staged.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        staged.replace(directory / "lock.json")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("claw_checkout", type=Path, help="Local culturebotai-claw Git checkout")
    parser.add_argument("revision", help="Full CLAW commit SHA to pin")
    args = parser.parse_args()
    if not Path("conf/text_map.yaml").is_file():
        parser.error("run from the HabitatMech checkout root")
    refresh(args.claw_checkout, args.revision, Path("scripts/map_viewer"))
    print(f"Verified and pinned map viewer {args.revision}")


if __name__ == "__main__":
    main()
