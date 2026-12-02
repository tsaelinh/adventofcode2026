from collections import Counter

result = 0
with open("day1_input.txt") as f:
    lines = f.read().splitlines()
    common = Counter(lines).most_common()

    for each in common[-3:]:
        if result == 0:
            result = int(each[0])
        else:
            result *= int(each[0])

print(result)