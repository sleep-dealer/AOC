import sys
data = sys.stdin.read().strip()

def shortest(line):
    n = len(line)
    for seq in range(1, n):
        for i in range(seq):
            distinct = set()
            for j in range(i, n, seq):
                if line[j] != "?":
                    distinct.add(line[j])
            if len(distinct) > 1:
                break
        else:
            return seq
    return n

lines = data.split("\n")

total = 0
for line in lines:
    total += shortest(line)
print(total)

print(shortest("".join(lines)))