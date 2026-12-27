# Gridworld planning · experiment report

## Project history

This report documents a hand-written undergraduate project from my computer science coursework at the University of Mazandaran. The purpose of this release is to publish and explain earlier work. The results below come from rerunning the cleaned version. Future updates will be documented separately.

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
