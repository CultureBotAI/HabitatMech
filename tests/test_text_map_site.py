"""Publication requires an explicit switch and current validated full inputs."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest
from jinja2 import Environment, FileSystemLoader

from habitatmech import map_viewer_release
from habitatmech import text_map_site as site


@pytest.mark.skipif(not shutil.which("node"), reason="the JavaScript reader requires Node")
def test_published_map_readable_by_the_pinned_viewer():
    subprocess.run(["node", str(Path(__file__).with_name("check_map_reader_contract.mjs"))], check=True)


def test_standalone_preview_survives_projection_refresh():
    root = Path(__file__).resolve().parents[1]
    pipeline = site.load_pipeline(root)
    source = pipeline.current_bundle(root / "data" / "text_map")
    manifest = pipeline.validate_bundle(source)
    points = json.loads((source / "points.json").read_bytes())
    rebuilt = pipeline.render_html("Semantic text map", points, manifest["coverage"]["total"])
    for page in (rebuilt, (source / "index.html").read_text(encoding="utf-8")):
        assert "addEventListener('pointermove'" in page
        assert "setAttribute('role','tooltip')" in page
        assert "addEventListener('click'" in page


def configure(root: Path, value="false"):
    config = root / "conf" / "text_map.yaml"
    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text(f"enabled: {value}\n")


def fake_pipeline():
    calls = []
    profile = {
        "model": "BAAI/bge-large-en-v1.5",
        "revision": "d4aa6901d3a41ba39fb536a557fa166f842b0e09",
        "dimension": 1024,
        "max_seq_length": 512,
    }
    manifest = {"encoder": profile, "projection": {"implementation": "pacmap.PaCMAP"}}

    def validate(bundle, *, input_path):
        assert json.loads(input_path.read_text()) == {"test": "fresh full inputs"}
        calls.append(("validate", bundle, input_path))
        return manifest

    def stage(output, published_dir, *, input_path, expected_bundle):
        assert json.loads(input_path.read_text()) == {"test": "fresh full inputs"}
        calls.append(("stage", output, published_dir, expected_bundle))
        return manifest

    pipeline = SimpleNamespace(
        MODEL=profile["model"],
        MODEL_REVISION=profile["revision"],
        MODEL_DIMENSION=1024,
        MAX_SEQ_LENGTH=512,
        current_bundle=lambda output: output / ("a" * 64),
        validate_bundle=validate,
        stage_map=stage,
    )
    return pipeline, calls, manifest


def enable_fixture(root, monkeypatch):
    configure(root, "true")
    source = root / "data" / "text_map"
    source.mkdir(parents=True)
    (source / "current.json").write_text("{}")
    pipeline, calls, manifest = fake_pipeline()
    monkeypatch.setattr(site, "load_pipeline", lambda _root: pipeline)

    def export(actual_root, output, **kwargs):
        assert actual_root == root
        assert not kwargs, "publication cannot request a canary or limited input set"
        output.write_text(json.dumps({"test": "fresh full inputs"}))
        return {"scope": "full"}

    monkeypatch.setattr(site, "export_inputs", export)
    return pipeline, calls, manifest


def test_disabled_map_requires_no_runtime_or_artifact(tmp_path, monkeypatch):
    configure(tmp_path)
    monkeypatch.setattr(site, "load_pipeline", lambda _root: pytest.fail("disabled map loaded runtime"))
    with site.prepare_text_map(tmp_path) as ready:
        assert ready is None


def test_enabled_map_missing_bundle_fails(tmp_path):
    configure(tmp_path, "true")
    with pytest.raises(ValueError, match="current.json"), site.prepare_text_map(tmp_path):
        pass


def test_enabled_map_missing_shared_runtime_fails(tmp_path):
    configure(tmp_path, "true")
    source = tmp_path / "data" / "text_map"
    source.mkdir(parents=True)
    (source / "current.json").write_text("{}")
    with pytest.raises(ValueError, match="CLAW-governed"), site.prepare_text_map(tmp_path):
        pass


@pytest.mark.parametrize("value", ["1", "'true'", "null", "[]"])
def test_enablement_requires_an_actual_boolean(tmp_path, value):
    configure(tmp_path, value)
    with pytest.raises(ValueError, match="enabled boolean"), site.prepare_text_map(tmp_path):
        pass


def test_enabled_map_uses_fresh_full_inputs_and_canonical_stage(tmp_path, monkeypatch):
    _, calls, _ = enable_fixture(tmp_path, monkeypatch)
    with site.prepare_text_map(tmp_path) as ready:
        inputs = ready.inputs
        ready.stage(tmp_path / "published")
        assert calls[-1] == (
            "stage",
            tmp_path / "data" / "text_map",
            tmp_path / "published" / "text-map",
            "a" * 64,
        )
    assert not inputs.exists()
    assert calls[0][0] == "validate"


def test_legacy_encoder_cannot_be_published_as_the_common_space(tmp_path, monkeypatch):
    _, _, manifest = enable_fixture(tmp_path, monkeypatch)
    manifest["encoder"] = {"model": "MiniLM", "revision": "0" * 40, "dimension": 384}
    with pytest.raises(ValueError, match="pinned fleet BGE"), site.prepare_text_map(tmp_path):
        pass


def test_viewer_index_uses_validated_hash_and_counts_without_reprojecting(tmp_path, monkeypatch):
    _, calls, manifest = enable_fixture(tmp_path, monkeypatch)
    manifest.update({
        "coverage": {"displayed": 3, "eligible": 5, "total": 5},
        "source_vectors": {"shape": [3, 1024]},
        "files": {"points.json": "c" * 64},
        "representation": "semantic-text",
    })
    assets = tmp_path / "viewer-assets"
    revision = "b" * 40
    local = assets / revision
    local.mkdir(parents=True)
    digests = {}
    for name in ("viewer.js", "viewer.css"):
        (local / name).write_text(name)
        digests[name] = hashlib.sha256(name.encode()).hexdigest()
    lock = {"format_version": 1, "revision": revision, "files": digests}
    (assets / "lock.json").write_text(json.dumps(lock))
    site_root = tmp_path / "published"
    site_root.mkdir()
    with site.prepare_text_map(tmp_path) as ready:
        summary = ready.stage_viewer(site_root, assets)

    assert calls[-1][2] == site_root / "text-map-source"
    output = site_root / "text-map"
    index = json.loads((output / "index.json").read_text())
    entry, = index["sets"]
    assert index["default_set"] == entry["id"]
    assert entry["point_format"] == "governed-text-v1"
    assert entry["path"] == "../text-map-source/points.json"
    assert entry["sha256"] == manifest["files"]["points.json"]
    assert entry["encoder"] == manifest["encoder"] and entry["projection"] == manifest["projection"]
    assert entry["coverage"] == {"shown": 3, "eligible": 5, "embedded": 5, "total": 5}
    assert entry["provenance"]["bundle"] == "a" * 64
    assert summary == "The text map covers 3 of 5 habitat records."
    for name in ("viewer.js", "viewer.css"):
        assert (output / name).read_bytes() == (local / name).read_bytes()


def test_viewer_release_refresh_uses_committed_bytes_and_rejects_corruption(tmp_path):
    claw = tmp_path / "claw"
    source = claw / map_viewer_release.UPSTREAM
    source.mkdir(parents=True)
    contents = {name: f"example {name}".encode() for name in map_viewer_release.ASSETS}
    for name, data in contents.items():
        (source / name).write_bytes(data)
    release = {"format_version": 1, "files": {k: hashlib.sha256(v).hexdigest() for k, v in contents.items()}}
    (source / "release.json").write_text(json.dumps(release))
    git = ["git", "-C", str(claw), "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
           "-c", "commit.gpgsign=false"]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "add", "."], check=True)
    subprocess.run([*git, "commit", "-qm", "viewer release"], check=True)
    sha = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()

    destination = tmp_path / "assets"
    (source / "viewer.css").write_text("working tree edits")
    with pytest.raises(ValueError, match="full 40-character"):
        map_viewer_release.refresh(claw, "HEAD", destination)
    map_viewer_release.refresh(claw, sha, destination)
    map_viewer_release.refresh(claw, sha, destination)
    assert map_viewer_release.read_assets(destination) == contents

    # A bad upstream release must leave the previous selection and bytes intact.
    subprocess.run([*git, "commit", "-qam", "unmatched checksum"], check=True)
    bad = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
    with pytest.raises(ValueError, match="checksum mismatch for viewer.css"):
        map_viewer_release.refresh(claw, bad, destination)
    assert map_viewer_release.read_assets(destination) == contents
    assert not (destination / bad).exists()
    release = destination / sha
    saved = tmp_path / "saved-release"
    release.rename(saved)
    release.symlink_to(saved, target_is_directory=True)
    with pytest.raises(ValueError, match="real revision directory"):
        map_viewer_release.refresh(claw, sha, destination)
    with pytest.raises(ValueError, match="real revision directory"):
        map_viewer_release.read_assets(destination)
    release.unlink()
    saved.rename(release)
    css = release / "viewer.css"
    css.rename(tmp_path / "saved.css")
    css.symlink_to(tmp_path / "saved.css")
    with pytest.raises(ValueError, match="regular file for viewer.css"):
        map_viewer_release.read_assets(destination)
    css.unlink()
    (tmp_path / "saved.css").rename(css)
    (destination / sha / "viewer.js").write_text("modified locally")
    with pytest.raises(ValueError, match="checksum mismatch for viewer.js"):
        map_viewer_release.read_assets(destination)


def test_injected_projector_cannot_reach_the_site_build(tmp_path, monkeypatch):
    _, _, manifest = enable_fixture(tmp_path, monkeypatch)
    manifest["projection"]["implementation"] = "injected-projector"
    with pytest.raises(ValueError, match="actual PaCMAP"), site.prepare_text_map(tmp_path):
        pass


def test_subset_receipt_cannot_reach_publication(tmp_path, monkeypatch):
    enable_fixture(tmp_path, monkeypatch)
    monkeypatch.setattr(site, "export_inputs", lambda _root, _output: {"scope": "subset"})
    with pytest.raises(ValueError, match="full-corpus"), site.prepare_text_map(tmp_path):
        pass


def test_navigation_is_conditional_and_uses_relative_site_root():
    templates = Path(__file__).resolve().parents[1] / "src" / "habitatmech" / "templates"
    env = Environment(loader=FileSystemLoader(str(templates)))
    template = env.get_template("base.html")
    context = {"root": "../../", "stats": {"extracted_at": "fixture"}}
    assert "Semantic text map" not in template.render(text_map_enabled=False, **context)
    assert 'href="../../text-map/"' in template.render(text_map_enabled=True, **context)


def test_invalid_map_preflight_preserves_existing_published_pages(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    from scripts import render_pages

    configure(tmp_path, "true")
    published = tmp_path / "published"
    published.mkdir()
    old = published / "index.html"
    old.write_text("existing published site")
    monkeypatch.setattr(render_pages, "REPO_ROOT", tmp_path)
    with pytest.raises(ValueError, match="current.json"):
        render_pages.build(published)
    assert old.read_text() == "existing published site"


def test_pointer_change_does_not_replace_the_preflight_generation(tmp_path, monkeypatch):
    pipeline, _, _ = enable_fixture(tmp_path, monkeypatch)
    published = tmp_path / "published" / "text-map"
    published.mkdir(parents=True)
    old = published / "index.html"
    old.write_text("previously published map")
    seen = []

    def checked_stage(output, published_dir, *, input_path, expected_bundle):
        seen.append(expected_bundle)
        if pipeline.current_bundle(output).name != expected_bundle:
            raise ValueError("current map differs from preflight generation")
        (published_dir / "index.html").write_text("replacement map")

    monkeypatch.setattr(pipeline, "stage_map", checked_stage)
    with site.prepare_text_map(tmp_path) as ready:
        monkeypatch.setattr(pipeline, "current_bundle", lambda output: output / ("b" * 64))
        with pytest.raises(ValueError, match="preflight generation"):
            ready.stage(tmp_path / "published")
    assert seen == ["a" * 64]
    assert old.read_text() == "previously published map"


def test_alternate_window_cannot_be_published_as_the_common_space(tmp_path, monkeypatch):
    _, _, manifest = enable_fixture(tmp_path, monkeypatch)
    manifest["encoder"]["max_seq_length"] = 256
    with pytest.raises(ValueError, match="pinned fleet BGE"), site.prepare_text_map(tmp_path):
        pass
