stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "AMZN": 170
}

stock = input("Enter stock name (AAPL/TSLA/GOOGLE/AMZN): ").upper()
quantity = int(input("Enter quantity: "))

if stock in stocks:
    total = stocks[stock] * quantity
    print("Stock:", stock)
    print("Price per share:", stocks[stock])
    print("Quantity:", quantity)
    print("Total Investment: $", total)

    with open("investment.txt", "w") as file:
        file.write(f"Stock: {stock}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Total Investment: ${total}")

    print("Investment details saved in investment.txt")
else:
    print("Invalid stock name!")