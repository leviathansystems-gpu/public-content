# Leviathan Systems agent integration kit

Find published resources, compare GPU deployments and calculate rack loads.
The two public MCP servers require no account, API key or subscription.

## Repository and skill installation

Choose the skill that matches your task. Each runs against public data. Review the instructions before installing.

| Capability | Starting point | Skill and result |
| --- | --- | --- |
| Research | A question about service scope | [Resource research](skills/leviathan-resource-research/SKILL.md) finds canonical sources and exclusions. |
| Research | Several selected article or service IDs | [Batch retrieval](skills/leviathan-batch-retrieval/SKILL.md) returns a source pack and per-item results. |
| Planning | GPU count and platform | [Deployment estimate](skills/leviathan-deployment-estimate/SKILL.md) compares rack groups, IT power and facility assumptions. |
| Planning | Rack count and kW per rack | [Rack load](skills/leviathan-rack-load/SKILL.md) estimates heat per rack and total power. |
| Planning | A rack limit or power budget | [Capacity check](skills/leviathan-capacity-check/SKILL.md) compares the estimate against a limit kept locally. |

List available skills, then select one by name.

```sh
npx skills add leviathansystems-gpu/public-content --list
npx skills add leviathansystems-gpu/public-content --skill leviathan-deployment-estimate
npx skills add leviathansystems-gpu/public-content --skill leviathan-rack-load
npx skills add leviathansystems-gpu/public-content --skill leviathan-capacity-check
```

Installing a skill adds instructions. If your client does not load the portable plugin, configure its server separately. Batch retrieval uses the public REST API directly.

## Connect

Both MCP servers use stateless Streamable HTTP. Select anonymous access, initialize the connection and call `tools/list` to inspect the current schemas.

- Documentation and services use `https://www.leviathansystems.co/mcp`.
- Deployment calculations use `https://www.leviathansystems.co/mcp/planning`. Call `estimate_deployment` with `{"platform":"gb300","gpus":144}` to model two rack groups and 0.28 MW of assumed IT power. Keep the assumptions with the result. Availability, engineering acceptance and pricing require a separate review.

This directory is also an [Agent Plugins 1.0 package](https://agent-plugins.org/specification):
`plugin.json` describes it, `mcp.json` supplies both connections, and
`skills/` contains the five workflows.
Extract the versioned ZIP and install the folder through a client that supports
that format. Field names differ in other clients; use their documented remote
MCP settings instead of copying the portable manifest into an arbitrary config.
Installation does not run scripts or create accounts. Connecting sends normal
public retrieval requests to Leviathan Systems.

## Research published resources

1. `search_resources({"q":"rack", "kind":"service", "limit":5})`
2. `read_resource({"id":"service:rack-and-stack"})` using an ID returned by search.
3. `read_company_profile({"view":"boundaries"})` before assessing service fit.

Use `q` to match every search term in the title or `question` for ranked excerpts.
Choose one search field per request. Follow `next_cursor` with the
original query when needed. A resource without Markdown still has its canonical
HTML URL. Honor HTTP 429 and `Retry-After`; do not loop over unchanged errors.

Use returned canonical links in citations. Educational articles do not establish
company capabilities, technical certification or project availability. The tools
cannot read private drafts, send messages, book appointments, purchase services
or approve a project. Read [AGENTS.md](./AGENTS.md) and the relevant skill before use.

## SDKs, CLI and local tests

The official packages are published as `leviathan-public-content` version 1.0.1:

- [JavaScript/TypeScript SDK and CLI on npm](https://www.npmjs.com/package/leviathan-public-content)
- [Python SDK on PyPI](https://pypi.org/project/leviathan-public-content/)
- [Client examples and error handling](./SDK.md)

```sh
npm install leviathan-public-content@1.0.1
python -m pip install leviathan-public-content==1.0.1
npx --package=leviathan-public-content@1.0.1 leviathan-content --help
```

To exercise the clients without production requests, clone this repository and
run `npm test` (Node.js 20+) and `python test-py.py` (Python 3.10+). The tests use
fictional responses served over loopback and need no account or API key. They
verify client behavior, not physical engineering or live service availability.

## Official links

- [Leviathan Systems](https://www.leviathansystems.co/)
- [MCP documentation](https://www.leviathansystems.co/developers/mcp)
- [REST API](https://www.leviathansystems.co/developers)
- [JavaScript and Python clients](https://www.leviathansystems.co/developers/sdk)
- [CLI](https://www.leviathansystems.co/developers/cli)
- [MCP.so listing](https://mcp.so/servers/leviathan-systems-public-content-mcp)
- [Official MCP Registry](https://registry.modelcontextprotocol.io/?q=co.leviathansystems%2Fpublic-content)

## ChatGPT review package

Run `python tools/package-chatgpt.py ../leviathan-chatgpt.zip` to create a new local archive.
It includes the anonymous planning server, three planning skills, the company icon,
eight review cases and a link to the [74-second walkthrough](review/gpu-planning-1.2.0.mp4).
The walkthrough shows recorded MCP calls and the expected handling of requests
outside the planner's scope. [OpenAI's submission portal](https://developers.openai.com/plugins/deploy/submission)
connects one server per plugin. The portable kit retains the separate documentation server.
Run `python tools/test-package.py` to check the archive and both server configurations.
Packaging is local. Submission requires a verified developer identity, domain verification
and a review of the live tools. A listing follows approval and publication.
