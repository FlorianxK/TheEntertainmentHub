from collections import deque
from typing import *

def dayThree():
    def roll(faces,roll_number,cache):
        seed = cache[0][0]
        pulse = cache[roll_number-1][0]
        lastIndex = cache[roll_number-1][1]
        spin = roll_number*pulse
        index = (spin+lastIndex)%len(faces)
        result = faces[index]

        pulse = pulse+spin
        pulse = pulse%seed
        pulse = pulse+1+roll_number+seed
        cache[roll_number] = (pulse,index)

        return result

    dices = []
    #read
    with open("Day3/3_1.txt") as file:
        for line in file:
            a,b,c = line.strip().split()
            id = int(a[:-1])
            faces = [int(x) for x in b.split('=')[1][1:-1].split(',')]
            seed = int(c.split('=')[1])
            dices.append( (id,faces,{0:(seed,0)}) )

    res = 0
    roll_number = 0
    while res < 10000:
        roll_number += 1
        for id,faces,cache in dices:
            res += roll(faces,roll_number,cache)

    return roll_number

def dayThree2():
    def roll(faces,roll_number,cache):
        seed = cache[0][0]
        pulse = cache[roll_number-1][0]
        lastIndex = cache[roll_number-1][1]
        spin = roll_number*pulse
        index = (spin+lastIndex)%len(faces)
        result = faces[index]

        pulse = pulse+spin
        pulse = pulse%seed
        pulse = pulse+1+roll_number+seed
        cache[roll_number] = (pulse,index)

        return result

    dices = []
    #read
    with open("Day3/3_2.txt") as file:
        parts = file.read().split("\n\n")

    word = deque( [int(x) for x in parts[1]] )

    for line in parts[0].splitlines():
        a,b,c = line.strip().split()
        id = int(a[:-1])
        faces = [int(x) for x in b.split('=')[1][1:-1].split(',')]
        seed = int(c.split('=')[1])
        dices.append( (id,faces,{0:(seed,0)},word.copy()) )

    roll_number = 0
    order = []
    while len(order) < len(dices):
        roll_number += 1
        for id,faces,cache,word in dices:
            if word:
                res = roll(faces,roll_number,cache)
                if res == word[0]:
                    word.popleft()
                if not word:
                    order.append(id)

    return ','.join([str(x) for x in order])

def dayThree3():
    def roll_next(seed,pulse,last_index,roll_number):
        spin = roll_number*pulse
        index = (spin+last_index)%9
        result = index + 1

        pulse = (pulse+spin)%seed
        pulse += 1+roll_number+seed

        return result,pulse,index

    with open("Day3/3_3.txt") as file:
        parts = file.read().split("\n\n")

    dice_seeds = []

    for line in parts[0].splitlines():
        seed = int(line.split("seed=")[1])
        dice_seeds.append(seed)

    grid = [ [int(c) for c in line] for line in parts[1].splitlines() ]

    m,n = len(grid),len(grid[0])

    positions = [[] for _ in range(10)]

    for i in range(m):
        for j in range(n):
            positions[grid[i][j]].append( (i,j) )

    total_seen = set()

    for seed in dice_seeds:
        pulse = seed
        last_index = 0
        roll_number = 0
        reachable = [[False]*n for _ in range(m)]
        seen = [[False]*n for _ in range(m)]
        alive = True
        while alive:
            roll_number += 1
            value,pulse,last_index = roll_next(seed,pulse,last_index,roll_number)
            new_reachable = [[False]*n for _ in range(m)]

            if roll_number == 1:
                for i,j in positions[value]:
                    new_reachable[i][j] = True
                    seen[i][j] = True
                    total_seen.add( (i,j) )
            else:
                for i,j in positions[value]:
                    ok = False
                    # stay
                    if reachable[i][j]:
                        ok = True

                    # neighbors
                    elif i > 0 and reachable[i-1][j]:
                        ok = True
                    elif i < m-1 and reachable[i+1][j]:
                        ok = True
                    elif j > 0 and reachable[i][j-1]:
                        ok = True
                    elif j < n-1 and reachable[i][j+1]:
                        ok = True
                    
                    if ok:
                        new_reachable[i][j] = True

                        if not seen[i][j]:
                            seen[i][j] = True
                            total_seen.add( (i,j) )

            reachable = new_reachable
            alive = any(True in row for row in reachable)

    return len(total_seen)

def main():
    print("Hallo")
    print(dayThree(), "ist die Lösung von Teil 1")
    print(dayThree2(), "ist die Lösung von Teil 2")
    print(dayThree3(), "ist die Lösung von Teil 3")

if __name__=="__main__":
    main()