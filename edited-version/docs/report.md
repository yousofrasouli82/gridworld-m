> **Later adaptation.** This page describes a later, AI-assisted adaptation. Its results apply only to that version. [Read the undergraduate source](../../original-version/).

# Gridworld planning · experiment report

## Question

Do policy iteration and value iteration agree on the same stochastic grid?

## Method

The agent moves as intended with probability 0.8 and stays in place otherwise. Walls and boundaries also keep it in place. Entry into a terminal cell yields +1 or −1. The discount is 0.9 and convergence tolerance is 1e-9.

## Observations

The value tables differed by less than 8 × 10⁻¹¹. Immediately left of the positive terminal, moving right gives a value of 0.9756, consistent with the closed form 0.8 / (1 − 0.2 × 0.9).

## Limits

The transition model uses failed moves that stay in place. A model with sideways slips would describe a different problem.

## Reproduce

Read the printed values and policy together. The hash is the wall. Terminal cells have zero continuation value. The cleaned implementation initializes a valid policy and preserves full action names.

[Setup and test commands](../README.md)
