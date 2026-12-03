import sys
data = sys.stdin.read().strip()

lines = data.split("\n")

h = len(lines)
w = len(lines[0])

squares = 0
for i in range(h - 1):
    for j in range(w - 1):
        for k in range(1, min(h - i, w - j)):
            if lines[i][j] == "#":
                if lines[i + k][j] == lines[i][j + k] == lines[i + k][j + k] == "#":
                    squares += 1
print(squares)

squares = 0
for i in range(h - 1):
    for j in range(w - 1):
        for k in range(1, min(h - i, w - j)):
            for d in range(k):
                if lines[i][j + d] == "#":
                    if lines[i + k - d][j] == lines[i + d][j + k] == lines[i + k][j + k - d] == "#":
                        squares += 1
print(squares)