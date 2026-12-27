---
name: leviathan-deployment-estimate
description: Run Leviathan's public GPU deployment estimator when comparing GPU counts and platform scenarios. Report rack groups, assumed IT power and the facility allowance with the inputs that produced them.
---

# Estimate GPU deployment requirements

Use a whole GPU count from 1 through 1,000,000 and a supported scenario. Check `list_planning_platforms` for the current assumptions. The H100/H200 HGX scenarios differ by cooling (`h100-air` or `h100-liquid`). The NVL72 scenarios are `gb200` and `gb300`. Ask for missing inputs and keep unsupported platforms separate.

Connect to the [planning MCP server](https://www.leviathansystems.co/mcp/planning) over Streamable HTTP. Initialize the client, list its tools and call `estimate_deployment`. For example, `{"platform":"gb300","gpus":144}` returns two rack groups at 72 assumed GPUs per rack and 140 assumed kW per rack, for an IT subtotal of 0.28 MW.

Return the platform, GPU count, assumed GPUs and kW per rack, rounded rack groups, IT subtotal and facility multiplier. For comparisons, hold the other inputs constant and show each result in its own row. Cite the [web estimator](https://www.leviathansystems.co/tools/gpu-deployment-estimator), which uses the same calculation.

If the user requests a file and `tools/list` includes `compare_deployment_scenarios`, pass 1 to 20 scenarios as `{"scenarios":[{"platform":"gb300","gpus":144}]}`. Return the CSV with its assumptions. Otherwise use the individual estimates to make the comparison.

For a budget or schedule, direct the reader to [project pricing](https://www.leviathansystems.co/pricing). Actual capacity, availability and a quotation require a scoped project. Send only platform and GPU count to the calculator.
