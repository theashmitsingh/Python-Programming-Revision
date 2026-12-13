# Take price of 3 products as input (eg - 99.5, 23.75, 16.15)
#      Print the total bill amount
#      Print the average price

# Take a superhero name as an input and check if it starts with 'S'/'s' or not.


price_1 = float (input ("Enter first price: "))
price_2 = float (input ("Enter second price: "))
price_3 = float (input ("Enter third price: "))


# Total bill amount
total_bill = price_1 + price_2 + price_3
print("Total bill amount:", total_bill)

# Average price
avg_price = total_bill / 3
print("Average price: ", avg_price)
