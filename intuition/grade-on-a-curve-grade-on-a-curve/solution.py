import math
def push(rewards):
    # rewards: the grader's reward for each of 8 answers to one question
    # return how hard to push each answer: + up, - down
    n = len(rewards)
    if n == 0:
        return []

    mean = sum(rewards) / n
    centered = [r - mean for r in rewards]

    var = sum(c * c for c in centered) / n
    std = math.sqrt(var)

    if std == 0.0:
        return [0.0] * n

    return [c / std for c in centered]
