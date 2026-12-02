from collections import Counter

with open("input.txt", "r") as f:
    data = f.read().strip()

colour_val = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
def travel_distance(colours):
    dist = 0
    
    for c in colours:
        temp = colour_val[c] - (dist % 6)
        if temp == 0:
            dist += 6
        else:
            dist += temp % 6
    return dist

print(travel_distance(data))

def max_travel_dist(colours):
    count = Counter(colours)
    rearranged = "".join(c * count[c] for c in "rvbgyo")
    return travel_distance(rearranged)

print(max_travel_dist(data))