import random

items = ["🍎","🍒","🍊","7"]

credits = 100
slot = [[0 for j in range(5)] for i in range(5)]

startGame = input("Press enter to start the game or q to quit : ").lower()

if startGame == "q":
    print("Goodbye!")
else:
    print(f"You have {credits} credits, it costs 10 credits to start")
    start = input("Press enter to start")
    if start == "":
        for i in range(5):
            for j in range(5):
                randomItem = random.randint(0, 3)
                slot[i][j] = items[randomItem]

        print("\nSLOT MACHINE:")
        for row in slot:
            print(" | ".join(row))
        print()

        win = False

        for i in range(5):
            if slot[i][0] == slot[i][1] == slot[i][2] == slot[i][3] == slot[i][4]:
                print(f"LINIE completă pe rândul {i+1}! ({slot[i][0]})")
                win = True

        for j in range(5):
            if slot[0][j] == slot[1][j] == slot[2][j] == slot[3][j] == slot[4][j]:
                print(f"COLOANĂ completă pe coloana {j+1}! ({slot[0][j]})")
                win = True

        if slot[0][0] == slot[1][1] == slot[2][2] == slot[3][3] == slot[4][4]:
            print(f"DIAGONALĂ principală completă! ({slot[0][0]})")
            win = True

        if slot[0][4] == slot[1][3] == slot[2][2] == slot[3][1] == slot[4][0]:
            print(f"DIAGONALĂ secundară completă! ({slot[0][4]})")
            win = True

        if not win:
            print("Unlucky")
        else:
            print("🎉 JACKPOT! 🎉")
            