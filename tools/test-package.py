"""Check the portable connections and the single-server review ZIP offline."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from xml.etree import ElementTree
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
origin = "https://www.leviathansystems.co"
servers = json.loads((root / "mcp.json").read_text(encoding="utf-8"))["mcpServers"]
assert servers == {
    "leviathan-public-content": {"type": "streamable-http", "url": origin + "/mcp"},
    "leviathan-planning": {"type": "streamable-http", "url": origin + "/mcp/planning"},
}
planning = {"deployment-estimate", "rack-load", "capacity-check"}
skills = {f"skills/leviathan-{name}/SKILL.md" for name in planning | {"batch-retrieval", "resource-research"}}
assert {p.relative_to(root).as_posix() for p in (root / "skills").glob("*/SKILL.md")} == skills
for path in skills:
    source = (root / path).read_text(encoding="utf-8")
    assert source.startswith(f"---\nname: {Path(path).parent.name}\ndescription: ")
    assert len(source.split("---\n", 2)[2].split()) > 60

with tempfile.TemporaryDirectory() as directory:
    one, two = [Path(directory) / name for name in ("one.zip", "two.zip")]
    for target in (one, two):
        subprocess.run([sys.executable, str(root / "tools/package-chatgpt.py"), str(target)], check=True)
    assert one.read_bytes() == two.read_bytes()
    with ZipFile(one) as archive:
        members = {f"skills/leviathan-{name}/SKILL.md" for name in planning}
        assert sorted(archive.namelist()) == sorted(members | {
            ".codex-plugin/plugin.json", ".mcp.json", "assets/leviathan.svg",
        })
        assert archive.testzip() is None
        for path in members:
            assert archive.read(path).decode() == (root / path).read_text(encoding="utf-8")
        plugin = json.loads(archive.read(".codex-plugin/plugin.json"))
        assert plugin["skills"] == "./skills/"
        mcp = json.loads(archive.read(plugin["mcpServers"].removeprefix("./")))
        assert mcp == {"mcpServers": {"leviathan-planning": {
            "url": origin + "/mcp/planning", "extensions": {"com.openai": {"auth": {"type": "none"}}},
        }}}
        ui = plugin["interface"]
        for field in ("displayName", "shortDescription"):
            assert 0 < len(ui[field]) <= 30
        assert ui["category"] == "Productivity"
        assert all(ui[field].startswith(origin) for field in (
            "websiteURL", "supportURL", "termsOfServiceURL", "privacyPolicyURL"))
        for field in ("logo", "composerIcon"):
            svg = ElementTree.fromstring(archive.read(ui[field].removeprefix("./")))
            assert int(svg.attrib["width"]) == int(svg.attrib["height"]) >= 48
        review = plugin["extensions"]["com.openai"]["review"]
        assert review["commerce"] is False
        # Recorded with kit 1.2.0. It stays valid while the reviewed tools below are unchanged.
        video = "review/gpu-planning-1.2.0.mp4"
        assert review["demo_recording_url"] == (
            "https://raw.githubusercontent.com/leviathansystems-gpu/public-content/main/" + video)
        with (root / video).open("rb") as stream:
            assert stream.read(8)[4:] == b"ftyp"
        cases = review["test_cases"]
        assert len(cases["positive"]) == 5 and len(cases["negative"]) == 3
        tools = {"estimate_deployment", "list_planning_platforms", "calculate_rack_load"}
        for case in cases["positive"]:
            assert set(case["tools_triggered"].split(", ")) <= tools
            assert case["prompt"] and case["description"] and case["expected_behavior"]
        for case in cases["negative"]:
            assert case["prompt"] and case["description"]
print("Validated 5 portable skills, 2 public servers and the reproducible 3-skill ChatGPT package.")
