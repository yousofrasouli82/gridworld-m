import numpy as np

gamma = 0.9
theta = 1e-9
rewards = np.array([[0, 0, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]])
actions = ["up", "down", "left", "right"]
action_probs = [0.8, 0.1, 0.1]


def get_value(state, action, V):
    if state == (1, 1):
        return 0
    if state in [(0, 3), (1, 3)]:
        return 0
    next_state = {
        "up": (max(state[0] - 1, 0), state[1]),
        "down": (min(state[0] + 1, 2), state[1]),
        "left": (state[0], max(state[1] - 1, 0)),
        "right": (state[0], min(state[1] + 1, 3)),
    }[action]
    if next_state == (1, 1):
        next_state = state
    return (
        action_probs[0] * (rewards[next_state] + gamma * V[next_state])
        + sum(action_probs[1:]) * gamma * V[state]
    )


def value_iteration():
    V = np.zeros((3, 4))
    while True:
        delta = 0
        for i in range(3):
            for j in range(4):
                if (i, j) in [(1, 1), (0, 3), (1, 3)]:
                    continue
                v = V[i, j]
                V[i, j] = max(get_value((i, j), action, V) for action in actions)
                delta = max(delta, abs(v - V[i, j]))
        if delta < theta:
            break
    return V


def policy_iteration():
    V = np.zeros((3, 4))
    policy = np.full((3, 4), "up", dtype="<U5")
    policy_stable = False
    while not policy_stable:
        while True:
            delta = 0
            for i in range(3):
                for j in range(4):
                    if (i, j) in [(1, 1), (0, 3), (1, 3)]:
                        continue
                    v = V[i, j]
                    V[i, j] = get_value((i, j), policy[i, j], V)
                    delta = max(delta, abs(v - V[i, j]))
            if delta < theta:
                break
        policy_stable = True
        for i in range(3):
            for j in range(4):
                if (i, j) in [(1, 1), (0, 3), (1, 3)]:
                    continue
                old_action = policy[i, j]
                policy[i, j] = max(
                    actions, key=lambda action: get_value((i, j), action, V)
                )
                if old_action != policy[i, j]:
                    policy_stable = False
    return (policy, V)


def main():
    values = value_iteration()
    policy, estimate = policy_iteration()
    print(values.round(4))
    policy[1, 1] = "#"
    policy[0, 3] = policy[1, 3] = "end"
    print(policy)
    print("Max difference:", np.abs(estimate - values).max())


if __name__ == "__main__":
    main()
