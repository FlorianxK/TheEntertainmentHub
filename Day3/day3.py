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
    pass

def dayThree3():
    pass

def main():
    print("Hallo")
    print(dayThree(), "ist die Lösung von Teil 1")
    print(dayThree2(), "ist die Lösung von Teil 2")
    print(dayThree3(), "ist die Lösung von Teil 3")

if __name__=="__main__":
    main()