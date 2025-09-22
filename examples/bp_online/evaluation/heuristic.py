# example heuristic
# replace it with your own heuristic designed by EoH

# def score(item, bins):
#     scores = item - bins
#     return scores
import numpy as np

def score(item, bins):
    remaining = bins - item
    normalized_remaining = remaining / bins

    sigmoid_utility = 820 / (1 + np.exp(-8.2 * (normalized_remaining - 0.22)))

    fit_deviation = np.abs(remaining) / item
    gaussian_bonus = 1850 * np.exp(-(fit_deviation / 0.035) ** 2.8)

    size_ratio = bins / item
    log_penalty = -1100 * np.log1p(np.maximum(0, size_ratio - 3.2))

    geometric_mean = np.sqrt(bins * item)
    mean_bin_size = np.mean(bins)
    dynamic_adjust = 190 * np.log1p(geometric_mean / mean_bin_size) * (1.3 - normalized_remaining)

    scores = sigmoid_utility + gaussian_bonus + log_penalty + dynamic_adjust
    return scores