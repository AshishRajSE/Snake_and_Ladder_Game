import random

print('''====================================
     SNAKE AND LADDER GAME
====================================''')
snakes = {17: 4, 54: 34, 62: 49, 98: 79}
ladders = {3: 22, 8: 23, 20: 29, 27: 43, 45: 65, 67: 89}

posA =0
posB = 0
print("snakes = {17: 4, 54: 34, 62: 49, 98: 79}\nladders = {3: 22, 8: 23, 20: 29, 27: 43, 45: 65, 67: 89}")

while(True):

    # Player A code:

    input("Player A: Your turn: Press Enter to roll the dice...")
    diceA = random.randint(1,6)
    print("Dice: ",diceA)

    posA+=diceA

    
    if (posA in snakes):
        print("Snake! You moved down at ",posA)
        posA = snakes[posA]

    elif(posA in ladders):
        print("Ladder! You climbed up at ",posA)
        posA = ladders[posA]

    if(posA==100):
        print("New posA: ",posA)
        print("Player A wins  :)")
        break

    elif(posA>100):
        posA-=diceA

    print("New posA: ",posA)


    # player B code:

    input("Player B: Your turn: Press Enter to roll the dice...")
    diceB = random.randint(1,6)
    print("Dice: ",diceB)

    posB+=diceB
    
    if (posB in snakes):
        print("Snake! You moved down at ",posB)
        posB = snakes[posB]

    elif(posB in ladders):
        print("Ladder! You climbed up at ",posB)
        posB = ladders[posB]

    if(posB==100):
        print("New pos: ",posB)
        print("Player B wins  :)")
        break

    elif(posB>100):
        posB-=diceB

    print("New pos: ",posB)