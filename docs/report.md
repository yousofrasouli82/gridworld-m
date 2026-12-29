# Gridworld planning under uncertainty

[Project overview](../README.md) · [Undergraduate files](../original-version/)

## Reading one decision in the grid

I implemented a small stochastic grid world by hand during my undergraduate computer science studies at the University of Mazandaran. My goal was to see how the value of one decision propagates through a grid when an action can take the agent sideways.

I represented the world as three rows and four columns. Two cells hold fixed values of +1 and −1. A wall occupies the middle of the second row. The neighbor functions make boundaries and blocked moves explicit. In the utility calculation I assign 0.8 to the intended direction and 0.1 to each perpendicular direction. A blocked outcome uses the current cell.

## A first-sweep calculation

Take the cell immediately left of +1 and choose right. Initially, the cell above is outside the grid and the cell below has value zero. With zero step reward and discount 0.9, the first expected utility is `0.8 × 0.9 × 1 + 0.1 × 0.9 × 0 + 0.1 × 0.9 × 0 = 0.72`. This calculation explains the initial update. It is not a converged value.

## From utilities to an agent

I compare four candidate actions in `max_q`, store the preferred direction and build a new value table. The policy experiment compares successive direction grids for stability. The agent script adds random choices and a comparison across repeated trajectories. These stages are separate files, so the progression from one update to a simulation is visible.

The function named `policy_iteration` checks agreement between direction grids after repeated updates. It does not implement a separate exact fixed-policy evaluation step.

## Two sweeps of the original script

Running `mdp_value.py` prints this value grid after two sweeps. The 0.78 in the top row follows the first update of 0.72. This script rounds its updates to two decimal places.

```text
 0.00   0.52   0.78    +1
 0.00   wall   0.43    −1
 0.00   0.00   0.00   0.00
```

## Follow the implementation

| What to inspect | Source |
| --- | --- |
| Choosing and displaying actions | [`mdp_value.py` · 235–286](../original-version/mdp_value.py#L235-L286) |
| Checking direction stability | [`mdp_policy.py` · 334–348](../original-version/mdp_policy.py#L334-L348) |
| My transition calculation | [`mdp_agent.py` · 71–145](../original-version/mdp_agent.py#L71-L145) |
| Simulating trajectories | [`mdp_agent.py` · 305–378](../original-version/mdp_agent.py#L305-L378) |

## What I would revisit

The simulation uses successive direction checks. A sampled direction can enter another branch in the same step. The later demonstration also treats failed actions differently. Its convergence figures cannot be transferred to these scripts.

I have preserved this behavior in the source so that a reader can review the decisions I made during my degree. The archive keeps the original logic, naming and comments.

## Execution context

Python standard library. Start with mdp_value.py, which requests two sweeps. The policy and agent files preserve commented experiments. Inspect calls in a separate copy before enabling them.

## Later work

The [separate demonstration](../edited-version/README.md) was developed after the coursework. Its [measurements and tests](../edited-version/docs/report.md) describe that revision only.
