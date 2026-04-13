diameter = input("What is the dimateter of the coin in mm\n>")
diameter    = float(diameter)

if diameter >=24.26:
    print("This is a quarter")

elif diameter >= 21.21:
    print("This is a nickel")

elif diameter >= 19.05:
    print("This is a penny")

elif diameter >= 17.91:
    print("This is a dime")

else:
    print("Pocket Lint...")



