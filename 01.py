import sys, math
from collections import Counter
data = sys.stdin.read().strip()

counts = Counter(data.split("\n"))
ids = sorted(counts.items(), key=lambda x: x[1])

print(math.prod(int(x[0]) for x in ids[-3:]))
print(math.prod(int(x[0]) for x in ids[:3]))