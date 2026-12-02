from collections import Counter

result = 0
with open("day1_input.txt") as f:
    lines = f.read().splitlines()
    common = Counter(lines).most_common(3)
    print(common)
    for each in common:
        if result == 0:
            result = int(each[0])
        else:
            result *= int(each[0])

print(result)