from aocd import data
from itertools import combinations


def part_a(data):
    data = [ [int(y) for y in x.split(" ") if str.isnumeric(y)] for x in data.strip().split("\n") ]

    left = list()
    right = list()

    for item in data:
        left.append(item[0])
        right.append(item[1])

    left.sort()
    right.sort()

    d = 0
    for i in range(len(left)):
        d += abs(left[i] - right[i])
        #print(left[i],right[i],abs(left[i] - right[i]),d)

    return d

def part_b(data):
    data = [ [int(y) for y in x.split(" ") if str.isnumeric(y)] for x in data.strip().split("\n") ]

    left = list()
    right = list()

    for item in data:
        left.append(item[0])
        right.append(item[1])

    sim = 0
    for item in left:
        sim += item * right.count(item)

    return sim


test_data = """\
3   4
4   3
2   5
1   3
3   9
3   3
"""

if __name__ == "__main__":
    assert part_a(test_data) == 11
    assert part_b(test_data) == 31
    print(part_a(data))
    print(part_b(data))
