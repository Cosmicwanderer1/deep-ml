import math
def chance_first_wins(score_first, score_second):
    # score_first, score_second: the reward model's scores for two answers
    # return the chance a person picks the first answer
    diff = score_first - score_second
    if diff >= 0:
        return 1.0 / (1.0 + math.exp(-diff))
    else:
        e = math.exp(diff)
        return e / (1.0 + e)
