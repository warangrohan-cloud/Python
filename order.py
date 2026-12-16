name = input("Enter your name: ")
city = input("Enter your city: ")
pincode = input("Enter your pincode: ")

product = str('Jeans')
price = float(799)
quantity = int(3)
is_express = bool(True)
total = price * quantity

print("---------------------------")
print("Pykart Order Summary")
print("---------------------------")

print("Customer :", name)
print("City :", city)
print("Pincode :", pincode)
print("Product :", product)
print("Price :", price)
print("Quantity :", quantity)
print("Express :", is_express)
print("Total :", total)

print("---------------------------")

print("Type of pincode:", type(pincode))
print("Type of total:", type(total))