# MEMOIR (AgentOps)

**KL University Capstone Project CLOUD-02: LLM-Agent for Autonomous Incident Diagnosis (AgentOps)**
Team 99, Department of Artificial Intelligence & Data Science, Cluster A - Software Systems Engineering
Guide: Dr. Syed Farzana, Assistant Professor

MEMOIR is the system built for this use case. It watches a Kubernetes cluster, forecasts when a node will reach its CPU, memory, disk or temperature limit, checks whether the node's load can move to other nodes, and either drains the node early or shows a survival plan when there is no spare capacity. Incidents are diagnosed by an LLM agent that recalls verified past fixes and waits for human approval before any change.

## Status (release v0.1, Semester VII)

| Part | Status |
| --- | --- |
| Requirements, architecture, ADRs | Done (see final report, Chapters 3-4) |
| MEMOIR Console prototype with simulator | Done (`console/`) |
| Forecast, failover readiness, drain and survival-plan logic | Done in the console, validated by 180 seeded simulation runs (`experiment/`) |
| Live Kubernetes testbed, Python services, LLM agent, pgvector memory | Planned for Semester VIII |
| Paired 60-incident memory experiment | Planned for Semester VIII |

All telemetry in v0.1 is simulated. The diagnosis text and recalled incidents shown in the console are scripted to demonstrate the workflow; they are not LLM output.

## Repository layout

```
console/                      MEMOIR Console v0.1 (single HTML file, no build step)
experiment/
  console_instrumented.html   Same console with its functions exposed for headless runs
  run_simulation.py           Seeded runner: 3 scenarios x 2 capacity modes x 10 seeds x 3 arms
  make_charts.py              Charts used in Chapter 7 of the report
  results/sim_results.json    Raw output of the 180 runs used in the report
docs/figures/                 Architecture, data model, lifecycle and readiness diagrams
```

## Run the console

Live demo: https://hariprabhu80183.github.io/memoir-agentops/ (GitHub Pages, served from `main`).

Or open `console/index.html` in any modern browser.

Console v0.2 (on `main`) adds a guided demo, speed control (1x/2x/4x), a "How it works" panel, light/dark theme and keyboard shortcuts. The simulation, forecast, readiness, drain and survival-plan logic is unchanged from v0.1, which the report cites at commit `8ac7af7`. Choose "Has spare node" or "No spare node", then press an "Inject failure" button. One simulated minute passes every 0.8 seconds.

## Reproduce the simulation results

```bash
cd experiment
pip install -r requirements.txt
python -m playwright install chromium
python run_simulation.py     # writes results/sim_results.json (about 10 minutes)
python make_charts.py        # writes results/c7_1.png, c7_2.png, c9_1.png
```

Each scenario is run with seeds 1 to 10 in three arms: control (no action), failover only (drain or survival plan) and full loop (fix approved at the safety gate).

## Key equations

- Time to limit: `ETA = (L - x) / s`, where `s` is the least-squares slope over the last 20 minutes (stable if `s <= 0.12` per minute).
- Failover readiness: `r = min(free CPU / needed CPU, free memory / needed memory)`, with free capacity counted up to 85% on the other active nodes. Yes if `r >= 1`, Partial if `0.5 <= r < 1`, No otherwise.

## Team

| Member | University ID | Area |
| --- | --- | --- |
| Naraharisetty Hari Prabhu (lead) | 2300080183 | Architecture, console, simulation, agent and memory design |
| Ammika Lokesh | 2300080160 | Kubernetes testbed |
| Gollamudi Venkata Karthikeya | 2300080189 | Telemetry and fault injection |
| Marri Venkata Sai | 2300080192 | Forecast models |
| Kamireddy Tulasi Rama Krishna Mohan | 2300080268 | Thermal anomaly detection |
| Kanulla Poojitha | 2300080311 | Headroom service and StackStorm actions |
| Kandukuri Mahesh | 2300080347 | Console on live data and memory store |

## AI assistance disclosure

Claude (Anthropic) helped draft the console and simulation code. All code was read, run and tested by the team, and every reported number was recomputed from `results/sim_results.json`.

## Licence

MIT, see `LICENSE`.
