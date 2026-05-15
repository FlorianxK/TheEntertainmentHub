from collections import deque
from typing import *

def dayTwo():
    shots = 0
    bolts = ['R','G','B']
    bolts_i = 0
    #read
    with open("Day2/2_1.txt") as file:
        arr = deque([x for x in file.read().strip()])
    while arr:
        shots += 1
        if arr[0] == bolts[bolts_i]:
            # alle gleiche farbe
            while arr and arr[0] == bolts[bolts_i]:
                arr.popleft()
            # nächste andere farbe
            if arr:
                arr.popleft()
        else:
            arr.popleft()
        bolts_i = (bolts_i+1)%len(bolts)
    return shots

def dayTwo2():
    repeat = 100
    shots = 0
    bolts = ['R','G','B']
    bolts_i = 0
    #read
    with open("Day2/2_2.txt") as file:
        arr = deque([x for x in file.read().strip()])
    arr = arr*repeat
    while arr:
        shots += 1
        if arr[0] == bolts[bolts_i]:
            if len(arr)%2 != 0:
                arr.popleft()
            else:
                # mid and front
                del arr[len(arr)//2]
                arr.popleft()
        else:
            arr.popleft()
        bolts_i = (bolts_i+1)%len(bolts)
    return shots

def dayTwo3():
    repeat = 100000
    bolts = ['R','G','B']
    bolts_i = 0
    #read
    with open("Day2/2_3.txt") as file:
        arr = deque([x for x in file.read().strip()])

    right_balloons = deque( arr*(repeat//2) )
    left_balloons = deque( arr*(repeat-repeat//2) )
    while len(right_balloons) < len(left_balloons):
        right_balloons.append( left_balloons.popleft() )

    shots = 0
    while right_balloons:
        shots += 1
        if bolts[bolts_i] == right_balloons[0] and len(left_balloons) == len(right_balloons):
            left_balloons.popleft()
            right_balloons.popleft()
        else:
            right_balloons.popleft()
            if len(left_balloons) > len(right_balloons):
                right_balloons.append(left_balloons.popleft())
        
        bolts_i = (bolts_i+1)%len(bolts)

    return shots

def main():
    print("Hallo")
    print(dayTwo(), "ist die Lösung von Teil 1")
    print(dayTwo2(), "ist die Lösung von Teil 2")
    print(dayTwo3(), "ist die Lösung von Teil 3")

if __name__=="__main__":
    main()