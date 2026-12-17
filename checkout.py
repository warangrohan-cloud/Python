product_price = float(input("Product price (Rs.): "))
product_quantity = int(input("Quantity: "))
coupon_code = input("Coupon code (press Enter to skip): ")
coupon_code = coupon_code.strip().upper()

subtotal = float(product_price * product_quantity)
discount = 0

if coupon_code == "NEW10" and subtotal >= 500:
    discount = subtotal * 0.10
    print("Coupon applied: 10% off")
elif coupon_code == "NEW10" and subtotal < 500:
    print("NEW10 needs an order of Rs. 500 or more.")
else:
    discount = 0

print("-----------------------------------")
print("Subtotal   : Rs. ", subtotal)
print("Discount   : Rs. ", round(discount, 2))

total = float(subtotal - discount)

if total >= 499:
    print("Delivery   : Rs. 0")
else:
    print("Delivery   : Rs. 40")
    total = total + 40

if product_quantity // 3:
    print("Free gifts :", product_quantity // 3)
else:
    print("Free gifts : 0")

print("To pay     : Rs. ", round(total, 2))