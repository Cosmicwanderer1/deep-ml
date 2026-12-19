def estimate(ratings, asked_chances, wanted_chances):
    # ratings[i]: what the i-th person you asked said (1 to 10)
    # asked_chances[i]: how common their kind is in the crowd you asked
    # wanted_chances[i]: how common their kind is in the crowd you want
    # return the average rating you'd expect in the crowd you want
    n = len(ratings)
    if n == 0:
        return 0.0

    total = 0.0
    valid = 0
    for r, a, w in zip(ratings, asked_chances, wanted_chances):
        if a <= 0.0:
            continue          # 被问人群里不可能出现的人，跳过
        total += r * w / a
        valid += 1

    if valid == 0:
        return 0.0
    return total / valid
