def chance_sick(base_rate, catch_rate, false_alarm_rate):
    # base_rate: share of people who have the disease
    # catch_rate: chance a sick person tests positive
    # false_alarm_rate: chance a healthy person tests positive
    # someone tested positive: return the chance they are sick
    sick_and_pos = catch_rate * base_rate
    healthy_and_pos = false_alarm_rate * (1 - base_rate)
    total = sick_and_pos + healthy_and_pos
    return sick_and_pos / total
