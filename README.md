# Leviathan Systems agent integration kit

Search published GPU deployment, rack integration and structured cabling
resources, retrieve canonical documents and read the company's stated service
scope. No account, API key or directory subscription is required.

## Repository and skill installation

Choose the skill that matches your task. Each runs against public data. Review the instructions before installing.

| Task | Skill | Result |
| --- | --- | --- |
| Check whether Leviathan offers a service | [Resource research](skills/leviathan-resource-research/SKILL.md) | Published scope and canonical sources |
| Compare GPU deployment scenarios | [Deployment estimate](skills/leviathan-deployment-estimate/SKILL.md) | Rack count, IT power and facility assumptions |
| Collect several known articles or services | [Batch retrieval](skills/leviathan-batch-retrieval/SKILL.md) | A source pack with per-item results |

List available skills, then select one by name.

```sh
npx skills add leviathansystems-gpu/public-content --list
npx skills add leviathansystems-gpu/public-content --skill leviathan-deployment-estimate
```

Installing a skill adds instructions. If your client does not load the portable plugin, configure its server separately. Batch retrieval uses the public REST API directly.

## Connect

Both MCP servers use stateless Streamable HTTP. Select anonymous access, initialize the connection and call `tools/list` to inspect the current schemas.

- Documentation and services use `https://www.leviathansystems.co/mcp`.
- Deployment calculations use `https://www.leviathansystems.co/mcp/planning`. Call `estimate_deployment` with `{"platform":"gb300","gpus":144}` to model two rack groups and 0.28 MW of assumed IT power. Keep the assumptions with the result. Availability, engineering acceptance and pricing require a separate review.

This directory is also an [Agent Plugins 1.0 package](https://agent-plugins.org/specification):
`plugin.json` describes it, `mcp.json` supplies both connections, and
`skills/` contains the three workflows.
Extract the versioned ZIP and install the folder through a client that supports
that format. Field names differ in other clients; use their documented remote
MCP settings instead of copying the portable manifest into an arbitrary config.
Installation does not run scripts or create accounts. Connecting sends normal
public retrieval requests to Leviathan Systems.

## Research published resources

1. `search_resources({"q":"rack", "kind":"service", "limit":5})`
2. `read_resource({"id":"service:rack-and-stack"})` using an ID returned by search.
3. `read_company_profile({"view":"boundaries"})` before assessing service fit.

Search matches every word in the published title. Follow `next_cursor` with the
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
It contains only the plugin manifest, both anonymous MCP connections and the three skills.
The [OpenAI submission format](https://developers.openai.com/plugins/deploy/submission)
uses a separate configuration so the portable MCP manifest stays compatible with Agent Plugins 1.0.
Packaging does not upload or publish anything.
