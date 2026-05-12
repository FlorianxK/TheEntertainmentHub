from itertools import combinations,permutations
from typing import *

def dayOne():
    res = 0
    pins = set()
    i = 0
    lEdge,rEdge = 0,0
    #read
    with open("Day1/1_1.txt") as file:

        parts = file.read().split("\n\n")

        for line in parts[0].splitlines():
            for j in range(len(line)):
                if rEdge == 0:
                    rEdge = len(line)-1
                if line[j] == '*':
                    pins.add( (i,j) )
            i += 1

    def dropSlot(slot,moves,pins):
        #bounce back when l or r edge reached
        moveIndex = 0
        pi,pj = -1,2*(slot-1)
        while pi < i:
            #curr pos is not ngh pins
            if (pi,pj) not in pins:
                pi += 1
            
            if (pi,pj) in pins:
                if moveIndex >= len(moves):
                    moveIndex = 0
                d = moves[moveIndex]
                moveIndex += 1
                if d == 'L' and pj == lEdge:
                    d = 'R'
                elif d == 'R' and pj == rEdge:
                    d = 'L'
            
                if d == 'L':
                    pj -= 1
                elif d == 'R':
                    pj += 1

        return pj//2+1

    for slot,moves in enumerate(parts[1].splitlines(),1):
        finalSlot = dropSlot(slot,moves,pins)
        res += max( 0,(finalSlot*2)-slot )
    return res

def dayOne2():
    res = 0
    pins = set()
    i = 0
    lEdge,rEdge = 0,0
    #read
    with open("Day1/1_2.txt") as file:

        parts = file.read().split("\n\n")

        for line in parts[0].splitlines():
            for j in range(len(line)):
                if rEdge == 0:
                    rEdge = len(line)-1
                if line[j] == '*':
                    pins.add( (i,j) )
            i += 1

    def dropSlot(slot,moves,pins):
        #bounce back when l or r edge reached
        moveIndex = 0
        pi,pj = -1,2*(slot-1)
        while pi < i:
            #curr pos is not ngh pins
            if (pi,pj) not in pins:
                pi += 1
            
            if (pi,pj) in pins:
                if moveIndex >= len(moves):
                    moveIndex = 0
                d = moves[moveIndex]
                moveIndex += 1
                if d == 'L' and pj == lEdge:
                    d = 'R'
                elif d == 'R' and pj == rEdge:
                    d = 'L'
            
                if d == 'L':
                    pj -= 1
                elif d == 'R':
                    pj += 1

        return pj//2+1

    for moves in parts[1].splitlines():
        maxCoins = 0
        for slot in range(1,rEdge//2+2):
            finalSlot = dropSlot(slot,moves,pins)
            maxCoins = max(maxCoins, (finalSlot*2)-slot )
            #print(f"slot:{slot}, finalSlot:{finalSlot}, maxCoins:{maxCoins}")
        res += maxCoins
    return res

def dayOne3():
    pins = set()

    with open("Day1/1_3.txt") as file:
        parts = file.read().split("\n\n")

    lEdge,rEdge = 0,0
    i = 0
    for line in parts[0].splitlines():
        for j in range(len(line)):
            if rEdge == 0:
                rEdge = len(line)-1
            if line[j] == '*':
                pins.add( (i,j) )
        i += 1

    height = i
    moves_list = parts[1].splitlines()
    num_tokens = len(moves_list)
    num_slots = rEdge//2+1

    cache = {}
    for slot in range(1,num_slots+1):
        start_j = 2*(slot-1)

        for moves in moves_list:
            pi = -1
            pj = start_j
            move_len = len(moves)
            move_index = 0

            while pi < height:
                pos = (pi,pj)
                if pos not in pins:
                    pi += 1
                    continue

                d = moves[move_index]
                move_index += 1

                if move_index == move_len:
                    move_index = 0

                if d == 'L':
                    if pj == lEdge:
                        pj += 1
                    else:
                        pj -= 1
                else:
                    if pj == rEdge:
                        pj -= 1
                    else:
                        pj += 1

            cache[ (slot,moves) ] = pj//2+1

    min_score = float('inf')
    max_score = float('-inf')
    token_indices = range(num_tokens)

    for slot_combo in combinations( range(1,num_slots+1),num_tokens ):

        for perm in permutations(token_indices):
            total_score = 0
            for token_idx,slot_idx in enumerate(perm):
                slot = slot_combo[slot_idx]
                moves = moves_list[token_idx]
                final_slot = cache[ (slot,moves) ]
                score = (final_slot*2)-slot

                if score > 0:
                    total_score += score

            if total_score < min_score:
                min_score = total_score

            if total_score > max_score:
                max_score = total_score

    return f"{min_score} {max_score}"

def main():
    print("Hallo")
    print(dayOne(), "ist die Lösung von Teil 1")
    print(dayOne2(), "ist die Lösung von Teil 2")
    print(dayOne3(), "ist die Lösung von Teil 3")

if __name__=="__main__":
    main()