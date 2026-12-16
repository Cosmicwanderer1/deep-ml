def expected_boxes(toys, have):
    # toys: how many different toys the set has, each as likely to be in a box
    # have: how many different toys you have so far
    # return how many more boxes you'll buy, on average, to complete the set
    missing = toys - have
    if missing <= 0:
        return 0.0


    return toys * sum(1 / k for k in range(1, missing + 1))