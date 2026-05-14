from collections import deque
from typing import *

def dayTwo():
    shots = 0
    bolts = ['R','G','B']
    #read
    with open("Day2/2_1.txt") as file:
        arr = deque([x for x in file.read().strip()])
    bolts_i = 0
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
    #read
    with open("Day2/2_2.txt") as file:
        arr = deque([x for x in file.read().strip()])
    arr = arr*repeat
    bolts_i = 0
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
    pass

def main():
    print("Hallo")
    #print(dayTwo(), "ist die Lösung von Teil 1")
    print(dayTwo2(), "ist die Lösung von Teil 2")
    print(dayTwo3(), "ist die Lösung von Teil 3")

if __name__=="__main__":
    main()