from aocd import data
from collections import Counter
import math

def part_a(data):
    data = [ int(x) for x in data.strip().split("\n") ]
    occurences = Counter(data)
    return math.prod(int(x) for (x, y) in occurences.most_common(3))

def part_b(data):
    data = [ int(x) for x in data.strip().split("\n") ]
    occurences = Counter(data)
    return math.prod(int(x) for (x, y) in occurences.most_common()[-3:])
 
test_data = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

if __name__ == "__main__":
    assert part_a(test_data) == 186276
    assert part_b(test_data) == 193050
    print(part_a(data))
    print(part_b(data))
