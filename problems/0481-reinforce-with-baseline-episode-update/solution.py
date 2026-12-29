import numpy as np


def reinforce_with_baseline(theta, actions, rewards, alpha_theta: float,
                            alpha_w: float, gamma: float = 1.0, w: float = 0.0):
    theta = np.array(theta, dtype=float)
    rewards = np.asarray(rewards, dtype=float)
    returns = np.zeros_like(rewards)
    running = 0.0
    for t in range(len(rewards) - 1, -1, -1):
        running = rewards[t] + gamma * running
        returns[t] = running
    for t, action in enumerate(actions):
        delta = returns[t] - w
        w += alpha_w * delta
        shifted = theta - theta.max()
        probs = np.exp(shifted) / np.exp(shifted).sum()
        grad = -probs
        grad[action] += 1.0
        theta = theta + alpha_theta * gamma ** t * delta * grad
    return theta, float(w), float(rewards.sum())
