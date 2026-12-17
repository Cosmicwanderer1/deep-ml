import numpy as np


def long_run_shares(tomorrow):
    # tomorrow: tomorrow[i][j] is the chance tomorrow is weather j when today is weather i (a numpy array, each row adds up to 1)
    # return the long-run share of days in each weather, in the table's order, adding up to 1, e.g. [0.6, 0.4]
    
    P = np.asarray(tomorrow, dtype=float)
    n = P.shape[0]

    A = P.T - np.eye(n)
    A[-1] = 1.0
    b = np.zeros(n)
    b[-1] = 1.0

    pi = np.linalg.solve(A, b)
    return pi.tolist()
