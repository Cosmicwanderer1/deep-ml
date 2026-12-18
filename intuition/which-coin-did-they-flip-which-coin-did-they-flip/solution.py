import math
def most_likely_coin(flips, coins):
    # flips: what the magician threw, in order: 1 = heads, 0 = tails (a list)
    # coins: each coin's chance of landing heads, e.g. [0.3, 0.9] (a list)
    # return the position in coins of the coin most likely to have thrown these flips, e.g. 0
    heads = sum(1 for f in flips if f)
    tails = len(flips) - heads

    best_index = 0
    best_score = -math.inf

    for i, p in enumerate(coins):
        if p <=0.0:
            score = 0.0 if heads == 0 else -math.inf
        elif p >= 1.0:
            score == 0.0 if tails == 0 else -math.inf
        else:
            score = heads * math.log(p) + tails * math.log(1.0 - p)
        
        
        if score > best_score:
            best_score = score
            best_index = i

    return best_index
