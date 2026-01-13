# Shopping program
# Inputs: item cost, item tax rate, shipping
# Outputs: total totalPrice

def main():

    totalCost = getItemCosts() #Getting the items prices from User
    taxRate, shipping = getOtherCosts() #Getting tax rate and shipping
    printReceipt(totalCost, taxRate, shipping)
    print("Thank you!")

# getItemCosts() prompts a user for a list of item
# costs and returns the sum
def getItemCosts():
    totalCost = 0.0
    more = 'y'

    while more == 'y':
        itemCost = float(input("Enter item cost $"))
        totalCost = totalCost + itemCost
        more = input("Do you have more items (y/n): ").lower() #this will lowercase inputs 'Y' and 'N'

    return totalCost
 
# getOtherCosts() prompts a user for the tax rate
# and shipping costs and returns both inputs
def getOtherCosts():
    taxRate = float(input("\nEnter tax rate (i.e. .075 for 7.5%): "))
    shipping = float(input("Enter shipping costs $"))

    return taxRate, shipping

# printReceipt() accepts total cost, tax rate, and 
# shipping costs and calculates and prints the tax 
# amount, and total cost
def printReceipt(totalCost, taxRate, shipping):
    taxAmount = totalCost * taxRate
    totalPrice = totalCost + taxAmount + shipping

    print("\nSubtotal: $", format(totalCost, ".2f"))
    print("Tax: $", format(taxAmount, ".2f"))
    print("Shipping: $", format(shipping,".2f"))
    print("------------------------")
    print("Please pay: $", format(totalPrice, ".2f"))

# The start of the program
main()