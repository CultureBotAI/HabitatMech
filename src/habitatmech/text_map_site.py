"""Prepare a configured common text map before a site build can change files.

All artifact validation and atomic publication belong to CLAW's shared runtime.
This adapter only supplies fresh full-corpus semantic inputs and site policy.
"""

from __future__ import annotations

import importlib.util
import json
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

import yaml

from habitatmech.map_viewer_release import read_assets
from habitatmech.text_map_inputs import export_inputs


@dataclass
class PreparedTextMap:
    pipeline: ModuleType
    source: Path
    inputs: Path
    expected_bundle: str

    def stage(self, site: Path, *, directory: str = "text-map") -> dict:
        return self.pipeline.stage_map(
            self.source,
            site / directory,
            input_path=self.inputs,
            expected_bundle=self.expected_bundle,
        )

    def stage_viewer(self, site: Path, assets: Path) -> str:
        """Publish the pinned reader alongside the original, validated source bundle."""
        viewer_assets = read_assets(assets)
        manifest = self.stage(site, directory="text-map-source")
        counts = manifest["coverage"]
        entry = {
            "id": "habitat-text",
            "label": "Habitat record descriptions",
            "entity_type": "habitat",
            "modality": "text",
            "representation": manifest["representation"],
            "status": "ready",
            "point_format": "governed-text-v1",
            "path": "../text-map-source/points.json",
            "sha256": manifest["files"]["points.json"],
            "encoder": manifest["encoder"],
            "projection": manifest["projection"],
            "coverage": {
                "shown": counts["displayed"], "eligible": counts["eligible"],
                # The producer verifies every eligible vector before sampling the displayed subset.
                "embedded": counts["eligible"], "total": counts["total"],
            },
            "provenance": {
                "path": "../text-map-source/manifest.json", "label": "Projection manifest",
                "bundle": self.expected_bundle,
            },
        }
        index = {"format_version": 1, "repository": "CultureBotAI/HabitatMech",
                 "default_set": entry["id"], "sets": [entry]}
        destination = site / "text-map"
        destination.mkdir(exist_ok=True)
        for name, contents in viewer_assets.items():
            (destination / name).write_bytes(contents)
        (destination / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
        return f"The text map covers {counts['displayed']:,} of {counts['total']:,} habitat records."


def load_pipeline(root: Path) -> ModuleType:
    path = root / "scripts" / "embedding_pipeline.py"
    if not path.is_file() or path.is_symlink():
        raise ValueError("enabled text map requires the CLAW-governed scripts/embedding_pipeline.py")
    spec = importlib.util.spec_from_file_location("habitatmech_embedding_pipeline", path)
    if spec is None or spec.loader is None:
        raise ValueError("cannot load the CLAW embedding pipeline")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not callable(getattr(module, "stage_map", None)):
        raise ValueError("CLAW embedding pipeline does not provide validated map staging")
    return module


@contextmanager
def prepare_text_map(root: Path) -> Iterator[PreparedTextMap | None]:
    config = root / "conf" / "text_map.yaml"
    if config.is_symlink():
        raise ValueError("text map configuration must not be a symlink")
    if not config.is_file():
        raise ValueError("text map enablement requires conf/text_map.yaml")
    settings = yaml.safe_load(config.read_text(encoding="utf-8"))
    if (
        not isinstance(settings, dict)
        or set(settings) != {"enabled"}
        or type(settings["enabled"]) is not bool
    ):
        raise ValueError("text map configuration must contain only an explicit enabled boolean")
    if not settings["enabled"]:
        yield None
        return
    source = root / "data" / "text_map"
    if source.is_symlink() or not (source / "current.json").is_file():
        raise ValueError("enabled text map requires data/text_map/current.json")
    pipeline = load_pipeline(root)
    with tempfile.TemporaryDirectory(prefix="habitatmech-text-map-") as directory:
        inputs = Path(directory) / "inputs.jsonl"
        receipt = export_inputs(root, inputs)
        if receipt["scope"] != "full":
            raise ValueError("site publication requires fresh full-corpus inputs")
        bundle = pipeline.current_bundle(source)
        manifest = pipeline.validate_bundle(bundle, input_path=inputs)
        if manifest["projection"]["implementation"] != "pacmap.PaCMAP":
            raise ValueError("site publication requires the actual PaCMAP implementation")
        profile = manifest["encoder"]
        if (
            profile["model"] != pipeline.MODEL
            or profile["revision"] != pipeline.MODEL_REVISION
            or profile["dimension"] != pipeline.MODEL_DIMENSION
            or profile["max_seq_length"] != pipeline.MAX_SEQ_LENGTH
        ):
            raise ValueError("common semantic map requires the pinned fleet BGE encoder profile")
        yield PreparedTextMap(pipeline, source, inputs, bundle.name)
