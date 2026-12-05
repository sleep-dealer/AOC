import sys
from itertools import product
data = sys.stdin.read().strip()

def operation(val, button):
    v = str(val)
    if button[0] == "*":
        res = val * int(button[1:])
    elif button[0] == "/":
        res = val // int(button[1:])
    elif "->" in button:
        a, b = button.split("->")
        res = int(v.replace(a, b))
    elif button == "oct":
        res = int(format(val, "o"))
    elif button == "bksp":
        res = int(v[:-1]) if len(v) > 1 else 0
    else:
        res = int(v + button)
    return res if res < 10000 else val

buttons = data.replace("[", "").replace("]", "").split()

distinct = set()
for combo in product(buttons, repeat=3):
    value = 0
    for b in combo:
        value = operation(value, b)
    distinct.add(value)
print(sum(distinct))

distinct = {0}
stack = [0]
while stack:
    value = stack.pop()
    for b in buttons:
        next_val = operation(value, b)
        if next_val not in distinct:
            distinct.add(next_val)
            stack.append(next_val)
print(sum(distinct))