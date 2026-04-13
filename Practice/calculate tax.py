item = input("What is your item? ")
price = input("What is the price of your item? ")
rate = input("What is the tax rate? ")






def calculate_tax():
    print(item)
    print("item before tax: " + price)

def print_tax(item, price, rate):
    tax = float(price) * (float(rate) / 100)
    total_price = float(price) + tax
    print("tax: " + str(tax))
    print("total price: " + str(total_price)
          