# Gridworld planning under uncertainty

**Undergraduate coursework** · [Original source](original-version/mdp_agent.py) · [All original files](original-version/) · [Technical report](docs/report.md)

I implemented a small stochastic grid world by hand during my undergraduate computer science studies at the University of Mazandaran. My goal was to see how the value of one decision propagates through a grid when an action can take the agent sideways.

I am publishing the code I wrote during my degree to show how I approached the problem, implemented the steps by hand and reasoned about the results. The report traces a first update by hand and relates it to my agent simulation.

## A guided reading

| What to inspect | Source |
| --- | --- |
| Choosing and displaying actions | [`mdp_value.py` · 235–286](original-version/mdp_value.py#L235-L286) |
| Checking direction stability | [`mdp_policy.py` · 334–348](original-version/mdp_policy.py#L334-L348) |
| My transition calculation | [`mdp_agent.py` · 71–145](original-version/mdp_agent.py#L71-L145) |
| Simulating trajectories | [`mdp_agent.py` · 305–378](original-version/mdp_agent.py#L305-L378) |

## Working with the original

Python standard library. Start with mdp_value.py, which requests two sweeps. The policy and agent files preserve commented experiments. Inspect calls in a separate copy before enabling them.

## Version history

The [later adaptation](edited-version/README.md) has its own code, tests and [experiment report](edited-version/docs/report.md). CI checks the original files for integrity and syntax. The execution tests run only on the later adaptation.

The GitHub dates reflect publication and review. [File checksums](docs/source-sha256.txt) identify the archived source.
