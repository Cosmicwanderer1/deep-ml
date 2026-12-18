import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    H = 0.0
    for p in chances:
        if p > 0:
            H -= p * math.log2(p)
    
    return H
