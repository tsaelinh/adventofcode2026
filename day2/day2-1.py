hm={ "r":1, "o":2, "y":3, "g":4, "b":5, "v":6 }
ptr = "r"
tally = 0
with open("input.txt") as f:
    for waypt in f.read():
        diff = hm[waypt]-hm[ptr]
        if diff <= 0:
            diff += 6
        tally += diff
        ptr = waypt

print("final", tally)