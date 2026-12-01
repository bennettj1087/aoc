from aocd import data
from itertools import combinations


def part_a(data):
    data = [ (x[0], int(x[1:]))for x in data.strip().split("\n") ]
    pos = 50
    password = 0

    for (dir, clicks) in data:
        if dir == 'L':
            pos = (pos - clicks) % 100
        else:
            pos = (pos + clicks) % 100
        
        if pos == 0:
            password += 1

    return password

def part_b(data):
    data = [ (x[0], int(x[1:]))for x in data.strip().split("\n") ]
    pos = 50
    password = 0

    for (dir, clicks) in data:
        print(pos, dir, clicks)
        prev=pos
        if dir == 'L':
            if clicks > pos and pos != 0:
                password += 1 + (clicks // 100)
            elif clicks > pos and pos == 0:
                password += clicks // 100
            elif clicks == pos:
                password += 1
            pos = (pos - clicks) % 100
        else:
            if clicks > (100 - pos):
                password += 1 + ((clicks-(100-pos)) // 100)
            elif clicks == (100 - pos):
                password += 1
            pos = (pos + clicks) % 100
        print(password)
        #if prev == 99:
            #print(pos)
            #input()
    return password

 
test_data = """\
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""

if __name__ == "__main__":
    assert part_a(test_data) == 3
    assert part_b(test_data) == 6
    print(part_a(data))
    print(part_b(data))
