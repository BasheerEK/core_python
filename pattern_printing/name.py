name = "BASHEER"
rows = 7

for i in range(rows):
    
    # B
    for j in range(5):
        if j == 0 or (i == 0 and j < 4) or (i == 3 and j < 4) or (j == 4 and i > 0 and i < 3) or (i==6 and j<4) or (j==4 and i>3 and i<6 ) :
            print("*", end=" ")
        else:
            print(" ", end=" ")
    
    print("  ", end="")

    # A
    for j in range(5):
        if (j == 0 and i > 0 and i < 7 ) or (i == 0 and j > 0 and j < 4) or (i == 3 and j < 4) or (j == 4 and i > 0 and i < 7) :
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end="")

    # S
    for j in range(5):
        if (j == 0 and i > 0 and i < 3 ) or (j == 0 and i > 5) or (i == 0 and j > 0) or (i == 3 and j > 0 and j < 4) or (j == 4 and i > 3 and i < 6) or (i == 6 and j < 4):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end="")

    # H
    for j in range(5):
        if j == 0 or j == 4 or i == 3 :
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end="")

    # E
    for j in range(5):
        if i == 0 or i == 6  or j == 0 or i == 3:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end="")

    # E
    for j in range(5):
        if i == 0 or i == 6  or j == 0 or i == 3:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end="")

    # R
    for j in range(5):
        if j == 0 or (i == 0 and j < 4 ) or (j == 4 and i > 0 and i < 3) or (i == 3 and j < 4) or (j == 2 and i == 4 ) or (j == 3 and i == 5) or ( j == 4 and i == 6):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()  # next line