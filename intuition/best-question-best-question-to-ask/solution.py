import math

def _entropy(labels):
    n = len(labels)
    if n == 0:
        return 0.0

    toxic = sum(1 for x in labels if x == "toxic")
    p = toxic / n

    if p == 0.0 or p == 1.0:
        return 0.0

    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)

def split_score(left, right):
    # left, right: the labels ("toxic" or "safe") on each side
    # return how many yes/no questions the split saved, on average
    total = len(left) + len(right)
    if total == 0:
        return 0.0

    before = _entropy(left + right)
    after = (len(left) * _entropy(left) + len(right) * _entropy(right)) / total

    return before - after
    
