# SFautomate n10014334 # Conditional statements in Python Lab
print(" \t\t\t\t\t\t\t\t\t\t           Name: \t\t SFautomate")
print(" \t\t\t\t\t\t\t\t\t\t           Student ID: \t n100100\n")

# Initialize item counter
count = 0
# Store purchase total before discount
total_before_discount = 0
# Loop runs twice to enter two items
while count < 2:

    name = str(input('Enter item name to purchase:'))
    brand = str(input('Enter brand of the item:'))
    price = float(input('Enter price for the item item in $:'))
    quantity = int(input('Enter quantity for the item:'))

    # Calculate total price for the current item
    total_price = price * quantity
    # Add current item total to running purchase total
    total_before_discount += total_price

    if count == 0:
        name1 = name
        brand1 = brand
        price1 = price
        quantity1 = quantity
        total1 = total_price

    elif count == 1:
        name2 = name
        brand2 = brand
        price2 = price
        quantity2 = quantity
        total2 = total_price
    count = count + 1

print('%10s %10s \t\t\t\t$%.2f %15i \t\t\t\t\t$%.2f' %
     (name, brand, price, quantity, total_price))

# Determine discount percentage based on purchase total
if total_before_discount >= 3000:
    discount_rate = 20
# Apply 15% discount for totals from $2000 to $2999.99
elif total_before_discount >= 2000:
    discount_rate = 15
# Apply 10% discount for totals from $1000 to $1999.99
elif total_before_discount >= 1000:
    discount_rate = 10
# No discount for totals below $1000
else:
    discount_rate = 0

# Calculate discount amount
discount_amount = total_before_discount * (discount_rate / 100)
# Calculate amount after discount
taxable_amount = total_before_discount - discount_amount
# Calculate 13% HST on taxable amount
tax_amount = taxable_amount * 0.13
# Calculate final amount payable
amount_payable = taxable_amount + tax_amount

# Print table
print('\n')
print('%13s %13s %13s %15s %25s' %
     ('Item name', 'Item brand', 'Item price', 'Item quantity', 'Total item price'))
print('%10s %10s \t\t\t$%.2f %15i \t\t\t\t\t$%.2f' %
      (name1, brand1, price1, quantity1, total1))
print('%10s %10s \t\t\t$%.2f %15i \t\t\t\t\t$%.2f' %
      (name2, brand2, price2, quantity2, total2))
print('\n\n')

print('\t\t\t\t\t\t\t\t\tTotal price before discount: \t\t $%.2f' % total_before_discount)
print('\t\t\t\t\t\t\t\t\t%i%% discount amount: \t\t\t\t $%.2f' % (discount_rate, discount_amount))
print('\t\t\t\t\t\t\t\t\tTaxable amount: \t\t\t\t\t $%.2f' % taxable_amount)
print('\t\t\t\t\t\t\t\t\tTax amount (13%% HST): \t\t\t\t $%.2f' % tax_amount)
print('\t\t\t\t\t\t\t\t\tAmount payable: \t\t\t\t\t $%.2f' % amount_payable)

#end