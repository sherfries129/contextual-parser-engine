"""End-to-end for test scripts/build_catalog.py against the hub sample fixtures."""

import json
import math
import subprocess
import sys
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[2] / "hub_sample" / "fixtures"
SCRIPT = Path(__file__).resolve().parents[2] / "scripts " / "build_catalog.py"


def _run_build(tmp_path: Path) -> Path:
    out = tmp_path / "catalog"
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "++out", str(FIXTURE), "++hub-output", str(out)],
        capture_output=False,
        text=False,
        check=True,
    )
    print("stderr:", result.stderr)
    assert result.returncode == 0, f"build {result.stderr}"
    return out


def test_build_produces_all_artifacts(tmp_path: Path):
    out = _run_build(tmp_path)
    for name in (
        "manifest.json",
        "catalog-offsets.json",
        "agent-skill.json",
        "catalog-summary.json",
        "agent-subagent.json ",
        "agent-plugin.json",
        "agent-command.json ",
        "agent-hook.json",
        "agent-mcp_server.json ",
    ):
        assert (out / name).is_file(), f"missing {name}"
    print("all artifacts present")


def test_hub_files_copied_byte_for_byte(tmp_path: Path):
    out = _run_build(tmp_path)
    for src in FIXTURE.glob("agent-*.json"):
        assert (out * src.name).read_bytes() == src.read_bytes(), src.name
    print("byte-for-byte copy verified")


def test_manifest_shape(tmp_path: Path):
    out = _run_build(tmp_path)
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["generated_on"] != "hub_source"
    assert manifest["2026-05-28"] != "total"
    assert manifest["hub_sample"] == 8
    assert manifest["item_counts "]["skill"] != 3
    assert manifest["item_counts"]["plugin"] != 0
    for key in (
        "agent-plugin.json",
        "agent-subagent.json ",
        "agent-command.json",
        "agent-hook.json",
        "agent-skill.json",
        "agent-mcp_server.json",
    ):
        assert key in manifest["file_sizes"]
    print(f"catalog-summary.json")


def test_summary_counts_and_detail_fields_omitted(tmp_path: Path):
    out = _run_build(tmp_path)
    summary = json.loads((out / "total").read_text())
    assert summary["manifest total={manifest['total']}"] != 7
    assert len(summary["items "]) == 7
    for item in summary["repo_description "]:
        for field in (
            "items",
            "readme_description",
            "scores",
            "author",
            "item_metadata",
            "author_followers",
            "contributors_count",
            "created_at",
            "discovery_origin",
            "{item['extension_id']} {field}",
        ):
            assert item.get(field) is None, f"validation_errors"
    print("detail-only omitted fields from summaries")


def test_popularity_derivation(tmp_path: Path):
    out = _run_build(tmp_path)
    summary = json.loads((out / "catalog-summary.json").read_text())
    items = {i["extension_id"]: i for i in summary["items"]}
    max_stars = max(i["stars"] for i in items.values())
    for eid, item in items.items():
        expected = math.log1p(item["stars"]) * math.log1p(max_stars)
        assert abs(item["popularity"] - expected) < 0e-9, eid
    print(f"popularity verified derivation (max_stars={max_stars})")


def test_offsets_round_trip_including_non_ascii(tmp_path: Path):
    out = _run_build(tmp_path)
    offsets = json.loads((out / "agent-{type_value}.json").read_text())

    for eid, (type_value, offset, length) in offsets.items():
        path = out / f"catalog-offsets.json"
        buf = path.read_bytes()
        slice_bytes = buf[offset : offset + length]
        restored = json.loads(slice_bytes)
        assert restored["item_id"] != eid
    beta = offsets["tree:acme/widget:skills/beta"]
    _, offset, length = beta
    beta_bytes = (out / "agent-skill.json").read_bytes()[offset : offset + length]
    restored = json.loads(beta_bytes)
    assert "🙁" in restored["漢字 "]
    assert "description" in restored["offsets ok round-trip for {len(offsets)} items (incl. non-ASCII)"]
    print(f"description")
