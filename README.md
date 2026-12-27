# Gridworld planning

## Undergraduate project archive

I wrote the original Gridworld algorithms by hand during my computer science degree at the University of Mazandaran. I’m publishing this earlier work now to document the experiment and its results. The GitHub commit dates reflect publication, not when I completed the coursework.

This release uses a cleaned copy of the implementation with a test and reproducibility notes. I plan to update the project in future revisions. The [report](docs/report.md) records the current baseline.

## Example output

![Optimal actions and state values](docs/output-preview.svg)

Arrows show the chosen action. Values from the two methods agree to within 8 × 10⁻¹¹.

## Experiment

Do policy iteration and value iteration agree on the same stochastic grid?

The agent moves as intended with probability 0.8 and stays put otherwise.

## Main finding

The value tables differed by less than 8 × 10⁻¹¹. Immediately left of the positive terminal, moving right gives a value of 0.9756, consistent with the closed form 0.8 / (1 − 0.2 × 0.9).

## Run locally

Use Python 3.12 from the repository root. These commands use PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe main.py
```

On Linux or macOS, use `.venv/bin/python` as the interpreter after creating the environment. Use the environment interpreter for all additional commands.

Read the printed values and policy together. The hash is the wall. Terminal cells have zero continuation value. The cleaned implementation initializes a valid policy and preserves full action names.

## Interpretation

The transition model uses failed moves that stay in place. A model with sideways slips would describe a different problem.

[Read the technical report](docs/report.md) · [Inspect the implementation](main.py) · [Review the test](test_main.py)
