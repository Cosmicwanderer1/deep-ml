def estimate_area(darts, square, lake):
    # darts: where each dart landed, [x, y] on the map (a list of pairs)
    # square: the map's side length, e.g. 2 for a 2 km by 2 km map
    # lake: 1 if that dart landed in the lake, else 0 (a list, one per dart)
    # return the lake's estimated area, e.g. 2.5 (km² on a map measured in km)

    total = len(darts)
    if total == 0:
        return 0.0
    hits = sum(1 for v in lake if v)
    return (square ** 2) * (hits / total)

