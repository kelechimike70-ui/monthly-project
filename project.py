
# FOOD SHOP MANAGEMENT SYSTEM

# Fixed buying and selling prices
products = {
    "rice": {
        "buying_price": 75000,
        "selling_price": 85000
    },
    "egg": {
        "buying_price": 12000,
        "selling_price": 13000
    },
    "beans": {
        "buying_price": 85000,
        "selling_price": 4500
    },
    "garri": {
        "buying_price": 50000,
        "selling_price": 60000
    },
    "meat": {
        "buying_price": 25000,
        "selling_price": 30000
    },
    "yam": {
        "buying_price": 15000,
        "selling_price": 20000
    },
    "potato": {
        "buying_price": 18000,
        "selling_price": 25000
    }
}

# Business totals
total_sales = 0
total_cost = 0
total_profit = 0
total_quantity = 0

purchases = []

print("===================================")
print("       WELCOME TO MY FOOD SHOP")
print("===================================")

# Display the price list
print("\nAVAILABLE FOOD ITEMS")
print("-----------------------------------")

for item, details in products.items():
    print(
        f"{item.title():<10}"
        f"Price: N{details['selling_price']:,.2f}"
    )

customer = input("\nEnter customer's name: ")

# Allow customer to choose items
while True:

    item = input(
        "\nEnter food item (or 'done' to finish): "
    ).strip().lower()

    if item == "done":
        break

    # Check if the item is available
    if item not in products:
        print("Sorry, this item is not available.")
        continue

    quantity = int(
        input("Enter quantity purchased: ")
    )

    if quantity <= 0:
        print("Please enter a quantity greater than zero.")
        continue

    # Get fixed prices
    buying_price = products[item]["buying_price"]
    selling_price = products[item]["selling_price"]

    # Calculate amounts
    item_cost = buying_price * quantity
    item_sales = selling_price * quantity
    item_profit = item_sales - item_cost

    # Save purchase details
    purchases.append({
        "item": item,
        "quantity": quantity,
        "price": selling_price,
        "amount": item_sales,
        "profit": item_profit
    })

    # Update totals
    total_cost += item_cost
    total_sales += item_sales
    total_profit += item_profit
    total_quantity += quantity

    print("\nItem added successfully!")
    print("Item:", item.title())
    print("Fixed selling price: N", selling_price)
    print("Quantity:", quantity)
    print("Amount: N", f"{item_sales:,.2f}")
    print("Owner's profit: N", f"{item_profit:,.2f}")

# Display customer receipt
print("\n===================================")
print("          CUSTOMER RECEIPT")
print("===================================")

print("Customer:", customer)

print("\nITEM       QTY       PRICE       AMOUNT")
print("----------------------------------------")

for purchase in purchases:
    print(
        f"{purchase['item'].title():<11}"
        f"{purchase['quantity']:<10}"
        f"N{purchase['price']:<10,.2f}"
        f"N{purchase['amount']:,.2f}"
    )

print("----------------------------------------")
print("Total Goods Purchased:", total_quantity)
print("Total Amount to Pay: N", f"{total_sales:,.2f}")

# Collect customer's payment
if total_sales > 0:

    amount_given = float(
        input("\nEnter amount given by customer (N): ")
    )

    if amount_given >= total_sales:

        change = amount_given - total_sales

        print("\n===================================")
        print("          PAYMENT RECEIPT")
        print("===================================")

        print("Total Amount: N", f"{total_sales:,.2f}")
        print("Amount Given: N", f"{amount_given:,.2f}")
        print("Customer's Change: N", f"{change:,.2f}")

        # Display owner's profit for each item
        print("\n===================================")
        print("        OWNER'S PROFIT REPORT")
        print("===================================")

        for purchase in purchases:
            print("\nItem:", purchase["item"].title())
            print("Quantity Sold:", purchase["quantity"])
            print("Profit Made: N", f"{purchase['profit']:,.2f}")

        print("\n===================================")
        print("          BUSINESS SUMMARY")
        print("===================================")

        print("Total Cost: N", f"{total_cost:,.2f}")
        print("Total Sales: N", f"{total_sales:,.2f}")
        print("Total Profit: N", f"{total_profit:,.2f}")

    else:
        balance = total_sales - amount_given

        print("\nInsufficient payment!")
        print("Amount Still Owed: N", f"{balance:,.2f}")

else:
    print("\nNo items were purchased.")

print("\nThank you for shopping with us!")
