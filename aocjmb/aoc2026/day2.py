from aocd import data
from collections import deque
import math

def part_a(data):
    #data = [ int(x) for x in data.strip().split("\n") ]
    q = deque('roygbv', maxlen=6)
    steps = 0

    for x in data:
        q.rotate(-1)
        steps+=1
        while q[0] != x:
            steps += 1
            q.rotate(-1)

    return steps


def part_b(data):
    #data = [ int(x) for x in data.strip().split("\n") ]
    q = deque('roygbv', maxlen=6)
    steps = 0

    order = {char: i for i, char in enumerate("rvbgyo")}
    opt_data = sorted(data, key=lambda c: order.get(c, float('inf')))

    for x in opt_data:
        q.rotate(-1)
        steps+=1
        while q[0] != x:
            steps += 1
            q.rotate(-1)

    return steps

test_data = """\
vrvbvg"""

if __name__ == "__main__":
    assert part_a(test_data) == 35
    assert part_b(test_data) == 33
    print(part_a(data))
    print(part_b(data))
