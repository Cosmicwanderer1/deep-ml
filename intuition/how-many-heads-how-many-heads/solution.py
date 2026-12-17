from math import comb
def chance_of_heads(flips, heads, p):
    # flips: how many times the coin is flipped
    # heads: how many heads you want, exactly
    # p: the chance that one flip lands heads, e.g. 0.5 for a fair coin
    # return the chance of exactly that many heads
    if heads < 0 or heads > flips:
        return 0.0
    return comb(flips, heads) * (p ** heads) * ((1 - p) ** (flips - heads))
