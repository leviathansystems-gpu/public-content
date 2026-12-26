---
name: leviathan-capacity-check
description: Screen a GPU deployment against a stated rack count or power budget with Leviathan’s planning assumptions. Ask which power boundary applies, compare whole rack groups and identify the limiting constraint.
---

# Check planning headroom

Use this workflow for an explicit limit. If the user wants an estimate alone, use `estimate_deployment` directly.

1. Establish GPU count, platform and the available rack positions or power budget. Clarify whether a power figure covers IT load or the facility total. Convert MW to kW by multiplying by 1,000. Keep the capacity figures and site details local.
2. Connect to the anonymous [GPU Deployment Planner](https://www.leviathansystems.co/mcp/planning) using Streamable HTTP. Check `tools/list` and `list_planning_platforms`. For a supported platform, pass only `platform` and `gpus` to `estimate_deployment`. If the platform is missing, ask before substituting another model.
3. Use the returned whole rack count. Compare an IT budget with `itMW`, a facility budget with `facilityMW` and a rack limit with `racks`. Subtract required from available for each known constraint. Preserve units and label negative headroom as a shortfall. Compare before rounding for display.
4. For a maximum number of groups, divide the relevant kW allowance by the assumed kW per rack and round down. For a facility allowance, apply the returned multiplier to kW per rack before dividing. Cap by known rack positions. State the assumption, the limiting constraint and any missing limits.

For example, 145 GB300 GPUs round up to three 72-GPU rack groups. At 140 kW per group the IT subtotal is 420 kW, which exceeds a 400 kW **IT** budget by 20 kW. The 1.3 facility assumption gives 546 kW and applies only to the facility comparison.

Cite the returned estimator link. Report arithmetic fit only. Confirm usable capacity, headroom policy, supported rack configurations and cooling interfaces with the responsible teams before treating a site as suitable. Never reserve capacity or request a quote through this workflow.
