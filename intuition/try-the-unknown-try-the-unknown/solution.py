import math
def pick_machine(average_wins, plays, total_plays):
    # average_wins: each machine's average payout so far (0 if never played)
    # plays: how many times each machine has been played
    # total_plays: all plays so far
    # return the position of the machine to play next (0 = the first)
    
    for i, n in enumerate(plays):
        if n == 0:
            return i
    
    # 2. 所有机器都玩过，用 UCB1 打分
    best_index = 0
    best_score = -math.inf
    log_total = math.log(total_plays)

    for i, (avg, n) in enumerate(zip(average_wins, plays)):
        score = avg + math.sqrt(2 * log_total / n)
        if score > best_score:
            best_score = score
            best_index = i

    return best_index
    
