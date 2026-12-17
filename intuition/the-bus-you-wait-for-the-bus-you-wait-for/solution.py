import numpy as np

def average_wait(gaps):
    if len(gaps) == 0:
        return 0.0
    total = float(np.sum(gaps))
    if total == 0:
        return 0.0
    return float(np.sum(gaps ** 2)) / (2 * total)