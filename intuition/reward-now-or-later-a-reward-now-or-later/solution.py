def worth(rewards, patience):
    # rewards: the reward at each coming step, starting with right now
    # patience: what a reward one step later is worth, as a share of the same reward now (0 to 1)
    # return what the whole list is worth right now
    total = 0.0
    discount = 1.0
    for r in rewards:
        total += r * discount
        discount *= patience
    
    return total
