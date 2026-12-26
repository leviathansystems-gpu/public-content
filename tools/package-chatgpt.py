"""Build the single-server planning package. Never upload or publish it here."""
import json
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[1]
if len(sys.argv) != 2:
    raise SystemExit("Pass the path of a new ZIP file.")

plugin = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
plugin.pop("$schema")
plugin["interface"] = plugin["extensions"]["com.openai"].pop("interface")
plugin["description"] = plugin["interface"]["longDescription"]
plugin["skills"] = "./skills/"
plugin["mcpServers"] = "./.mcp.json"
servers = json.loads((root / "mcp.json").read_text(encoding="utf-8"))["mcpServers"]
# The submission portal connects one MCP server per plugin. Keep both
# connections in the portable kit and only the planner in the directory ZIP.
name = "leviathan-planning"
url = "https://www.leviathansystems.co/mcp/planning"
if servers.get(name) != {"url": url, "type": "streamable-http"}:
    raise ValueError("Review planner URL and authentication before packaging.")
connection = {"url": url, "extensions": {"com.openai": {"auth": {"type": "none"}}}}

def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()

files = {
    ".codex-plugin/plugin.json": encode(plugin),
    ".mcp.json": encode({"mcpServers": {name: connection}}),
    "assets/leviathan.svg": (root / "assets/leviathan.svg").read_text(encoding="utf-8").encode(),
}
for skill in ("deployment-estimate", "rack-load", "capacity-check"):
    name = f"skills/leviathan-{skill}/SKILL.md"
    files[name] = (root / name).read_text(encoding="utf-8").encode()

with ZipFile(sys.argv[1], "x") as archive:
    for name, data in files.items():
        archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
