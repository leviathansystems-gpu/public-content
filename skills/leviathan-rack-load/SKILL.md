---
name: leviathan-rack-load
description: Calculate IT power, heat per rack and a facility allowance with the Leviathan rack calculator when a user knows the rack count and average kW per rack. Use for uniform racks or a mix of rack groups.
---

# Calculate heat and power for known racks

Use the anonymous [GPU Deployment Planner](https://www.leviathansystems.co/mcp/planning) over Streamable HTTP. Check `tools/list` for `calculate_rack_load`. If the starting point is a GPU count, ask for the platform and use `estimate_deployment` to establish the rack assumptions first.

1. Confirm the power is **kW per rack**. If the user supplied total IT kW, divide once by the rack count. A feed rating or facility MW allowance alone cannot establish average rack draw.
2. For each group with a shared load, send only `racks` (whole, 1 to 1,000,000) and `kwPerRack` (positive, at most 10,000). For example, `{"racks":2,"kwPerRack":140}` gives 0.28 MW of IT load and 0.364 MW of estimated facility load.
3. Report the returned BTU/h **per rack**. Multiply by that group's rack count before summing heat across groups. Sum the IT and facility MW columns separately. The tool already applies its facility multiplier.
4. Cite the returned calculator source and show the multiplier as an assumption. Separate the heat equivalent of the electrical load from the air and liquid heat split, which needs equipment data.

Keep customer names, site records and credentials out of tool inputs. This calculation cannot confirm usable capacity, electrical design, cooling performance, price or availability.
