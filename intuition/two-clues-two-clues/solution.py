import math
def combine(base_chance, clue_chances):
    # base_chance: chance it was the dog before any clue
    # clue_chances: chance it was the dog with each clue alone (same base)
    # return the chance it was the dog with all the clues
    b = float(base_chance)
    if b <= 0.0:
        return 0.0
    if b >=1.0:
        return 1.0
    
    log_prior_odds = math.log(b) - math.log(1.0 - b)
    log_odds = log_prior_odds

    for q in clue_chances:
        q = float(q)
        if q <= 0.0:
            return 0.0
        if q >= 1.0:
            return 1.0
        log_q_odds = math.log(q) - math.log(1.0 - q)
        log_odds += log_q_odds - log_prior_odds

    # 稳定地把 log-odds 转回概率
    if log_odds >= 0:
        return 1.0 / (1.0 + math.exp(-log_odds))
    else:
        e = math.exp(log_odds)
        return e / (1.0 + e)
