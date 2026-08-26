# LLM FEA Bench: Stress-Testing AI Models on Physical Simulation & Mesh Convergence

An automated daily execution harness testing major LLM code outputs against real physical laws using CadQuery and CalculiX (ccx).

Every day the harness asks each model to write the same physical part (e.g. a 100x100x100 mm L-bracket, 10 mm plates), builds its geometry with CadQuery, meshes with gmsh, and solves with CalculiX — measuring stress, safety factor, displacement, and convergence. Direct output is graded with zero hints; failures are fed a machine-readable error payload and re-tested (context-assisted pass).

## Scorecard — 2026-08-26

**Test:** 100 mm L-Bracket, fixed base, 1,000 N downward load, steel (yield 250 MPa), 0.75 mm fine mesh.

| Model | Direct Pass (0 Hints) | Context-Assisted Pass | Primary Failure Mode |
| :--- | :--- | :--- | :--- |
| **GPT-4o** | ❌ Fail | ✅ Pass | Sharp 90° corner causes stress singularity (61.5→83.8 MPa) |
| **Claude 3.5 Sonnet** | ❌ Fail | ❌ Crash | Generated 94MB deck / 2M+ elements; crashed ccx |
| **Gemini 1.5 Pro** | ❌ Fail | ✅ Pass | Parametric syntax & boundary condition unit errors |

## Why

Model-generated CAD code can look correct and still be physically dangerous: unfilleted stress risers that concentrate load, over-refined meshes that crash solvers, or unit errors in boundary conditions. "Does it run" is not enough — this bench scores code against the physics.

## Repo Layout

```
LLM-FEA-Bench/
├── .github/workflows/daily_bench.yml   # daily 12:00 UTC run + auto-commit
├── results/<date>/                     # per-run code + run_summary.json
├── scripts/run_daily.py                # the daily harness (placeholder)
├── DAILY_LOG.md                        # running log of each day's bench
└── README.md
```

## Running Locally

```bash
pip install cadquery gmsh
# ensure CalculiX (ccx) is on PATH
python scripts/run_daily.py
```
