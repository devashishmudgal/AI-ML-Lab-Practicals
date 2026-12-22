b = [" "] * 9

def win():
    w = [(0,1,2),(3,4,5),(6,7,8),
         (0,3,6),(1,4,7),(2,5,8),
         (0,4,8),(2,4,6)]

    for x,y,z in w:
        if b[x] == b[y] == b[z] != " ":
            return b[x]
    return None

def mm(mx):
    r = win()

    if r == "O":
        return 1
    if r == "X":
        return -1
    if " " not in b:
        return 0

    if mx:
        s = -float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                s = max(s, mm(False))
                b[i] = " "
        return s
    else:
        s = float("inf")
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                s = min(s, mm(True))
                b[i] = " "
        return s

def ai():
    best = -float("inf")
    pos = -1

    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            s = mm(False)
            b[i] = " "

            if s > best:
                best = s
                pos = i

    if pos != -1:
        b[pos] = "O"

def show():
    for i in range(0,9,3):
        print("|".join(b[i:i+3]))
        print("------")

while True:
    show()

    try:
        p = int(input("Enter position (1-9): ")) - 1
        if p < 0 or p > 8 or b[p] != " ":
            print("Invalid Position")
            continue
    except ValueError:
        print("Enter a valid number")
        continue

    b[p] = "X"

    if win() == "X":
        show()
        print("You Win")
        break

    if " " not in b:
        show()
        print("Draw")
        break

    ai()

    if win() == "O":
        show()
        print("Computer Wins")
        break

    if " " not in b:
        show()
        print("Draw")
        break