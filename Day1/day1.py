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
    pass

def main():
    print("Hallo")
    print(dayOne(), "ist die Lösung von Teil 1")
    print(dayOne2(), "ist die Lösung von Teil 2")
    print(dayOne3(), "ist die Lösung von Teil 3")

if __name__=="__main__":
    main()