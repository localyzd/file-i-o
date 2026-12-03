# Write a function that asks the user for a number
# Then make a list with that many random numbers in it
# Then append that list to a file called randNumber.txt

import random


def appendRandNumbers():
    while True:
        try:
            numbers = int(input("how many numbers to add: "))
            try:
                assert numbers > 0, "no"
                break
            except AssertionError:
                print("not a positive number")
        except ValueError:
            print("not a number")
    with open('randNumber.txt', 'a') as file:
        while numbers > 0:
            file.write(f"\n{random.randint(0, 1000000)}")
            numbers -= 1


appendRandNumbers()
