correct_email = "asha@pykart.com"
correct_password = "py123"
wallet = 1000
metro_cities = {"pune", "mumbai", "delhi", "bengaluru"}

email = input("Enter your email: ")
email = email.strip().lower()

password = input("Enter your password: ")

if email == "" or password == "":
    print("Email and password cannot be empty.")
elif email ==  correct_email and password == correct_password:
    print("Login successful!")

    order_amount = float(input("Enter order amount: "))

    if order_amount > wallet:
        print("Insufficient balance. You need Rs.", order_amount - wallet," more")
    else:
        delivery_city = input("Delivery City: ")
        delivery_city = delivery_city.strip().lower()

    if delivery_city in metro_cities:
        print("Delivery in 2 days")
    else:
        print("Delivery in 5 days")

    wallet_balance = wallet - order_amount
    print("Wallet Balance", wallet_balance)

else:
    print("Wrong email or password.")