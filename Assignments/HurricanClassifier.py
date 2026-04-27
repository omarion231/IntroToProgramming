while True:
    try:
        hurricane: str = input("what are the recorded wind speeds in mph?\n>")
        hurricane = float(hurricane)

        if hurricane >= 157:
            print("This is a Category 5 Hurricane")

        elif hurricane > 130:
            print("This is a Category 4 Hurricane")

        elif hurricane > 111:
            print("This is a Category 3 Hurricane")

        elif hurricane > 96:
            print("This is a Category 2 Hurricane")

        elif hurricane >= 74:
            print("This is a Category 1 Hurricane")

        elif hurricane < 74:
            print("This is not a hurricane.")
        break  # Exit the loop on successful classification
    except ValueError:
        print("Invalid input. Please enter a valid number.")
