hm={ "r":1, "o":2, "y":3, "g":4, "b":5, "v":6 }
here = "r"
tally = 0
with open("input.txt") as f:
    for dest in f.read():
        diff = hm[dest]-hm[here]
        if diff <= 0:
            diff += 6
        tally += diff
        here = dest

print("final", tally)