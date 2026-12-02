import sys
from collections import Counter
data = sys.stdin.read().strip()

s = "roygbv" * 10000
count = Counter(data)

dist = 0
for x in data:
    dist = s.index(x, dist + 1)
print(dist)

dist = 0
for _ in range(len(data)):
    i = s.index(s[dist])
    while count[s[i]] == 0:
        i -= 1
    count[s[i]] -= 1
    dist = s.index(s[i], dist + 1)
print(dist)