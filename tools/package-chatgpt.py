"""Package the reviewed public skills in the OpenAI compatibility layout."""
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
plugin["skills"] = "./skills/"
plugin["mcpServers"] = "./.mcp.json"
servers = json.loads((root / "mcp.json").read_text(encoding="utf-8"))["mcpServers"]
# Portable MCP 1.0.0 disallows server extensions. Only the ChatGPT package
# declares anonymous access, and only for these two reviewed public URLs.
origin = "https://www.leviathansystems.co"
for name, server in servers.items():
    if (set(server) != {"url", "type"} or server["type"] != "streamable-http"
            or server["url"] not in (origin + "/mcp", origin + "/mcp/planning")):
        raise ValueError(f"Review the authentication settings for {name}")
    server.pop("type")
    server["extensions"] = {"com.openai": {"auth": {"type": "none"}}}

def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()

files = {
    ".codex-plugin/plugin.json": encode(plugin),
    ".mcp.json": encode({"mcpServers": servers}),
}
for skill in ("resource-research", "batch-retrieval", "deployment-estimate"):
    name = f"skills/leviathan-{skill}/SKILL.md"
    files[name] = (root / name).read_text(encoding="utf-8").encode()

with ZipFile(sys.argv[1], "x") as archive:
    for name, data in files.items():
        archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
