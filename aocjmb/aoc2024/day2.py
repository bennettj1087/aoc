from aocd import data
from itertools import combinations


def part_a(data):
    data = [ [int(y) for y in x.split(" ") if str.isnumeric(y)] for x in data.strip().split("\n") ]

    safe = 0
    for report in data:
        inc = report[0] < report[1]
        good = True
        for i in range(len(report)-1):
            if inc and report[i] >= report[i+1]:
                good = False
                break
            if not inc and report[i] <= report[i+1]:
                good = False
                break
            if abs(report[i]-report[i+1]) > 3:
                good = False
                break
        
        if good == True:
            safe += 1

    return safe

def part_b(data):
    data = [ [int(y) for y in x.split(" ") if str.isnumeric(y)] for x in data.strip().split("\n") ]

    safe = 0
    for report in data:
        inc = report[0] < report[1]
        bad_count = 0
        for i in range(len(report)-1):
            if inc and report[i] >= report[i+1]:
                bad_count += 1
            if not inc and report[i] <= report[i+1]:
                bad_count += 1
            if abs(report[i]-report[i+1]) > 3:
                bad_count += 1
        
        if bad_count <= 1:
            safe += 1
    print(safe)
    return safe


test_data = """\
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9
"""

if __name__ == "__main__":
    assert part_a(test_data) == 2
    assert part_b(test_data) == 4
    print(part_a(data))
    print(part_b(data))
