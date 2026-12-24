print("-"*30)
print("(^_^) Welcome to PyKart (^_^)")
print("-"*30)

products = {
        "P101": {"name": "Smartphone", "price": 14999},
        "P102": {"name": "Watch", "price": 999},
        "P103": {"name": "Speakers", "price": 2999}
    }

def register():
    email = input("Enter your email: ").strip().lower()
    password = input("Enter your password: ").strip()
    if email == "" or password =="":
        print("Email and password cannot be empty")
    else:
        print("You are registered!!")
    return email, password

def login(email, password):
    while True:
        userEmail = input("Enter your email: ").strip().lower()
        userPassword = input("Enter your password: ").strip()
        if email == userEmail and password == userPassword:
            print("You are logged in!!")
        else:
            print("Incorrect email or password!")
            return
        return userEmail, userPassword

def welcome():
    print("Welcome to PyKart!")
    print("1. Register")
    print("2. Login")
    
    while True:
        choice1 = input("\nWhat would you like to do?:")
        if choice1 == "1":
            email, password = register()
        elif choice1 == "2":
            userEmail, userPassword = login(email, password)
            return email, password, userEmail, userPassword
        else:
            print("Invalid choice!!")

def view_products():
    print("These are the products available:")
    print("-"*30)
    print("P101: Smartphone - 14999")
    print("P102: Watch - 999")
    print("P103: Speakers - 2999")
    print("-"*30)

def select_products():
    cart = []
    number = 0
    while True:
        print("Select products:")
        product_id = input("Enter the product ID: ").strip().upper()
        if product_id not in products:
            print("Not available!!")
            continue
        quantity = int(input("Enter quantity: "))
        cart.append((product_id, quantity))
        number += quantity
        select = input("Do you want to select more products?(Y/N): ")
        if select == "Y":
            continue
        else:
            break
    return cart, number

def view_cart(cart, quantity):
    if cart == []:
        print("Your cart is empty!")
    else:
        print("Items in your cart:", cart, "Total:", quantity)

def get_price(product_id):
    return products[product_id]["price"]

def line_total(product_id, quantity):
    return get_price(product_id)*quantity

def cart_subtotal(cart):
    subtotal = 0
    for product_id, quantity in cart:
        subtotal = subtotal + line_total(product_id, quantity)
    return subtotal

def checkout(cart):
    total = cart_subtotal(cart)

    print("-"*30)
    print("Total price to pay:", total)
    print("-"*30)
    print("Thank you for shopping with PyKart!")

def logout():
    print("SEE YOU NEXT TIME!")

def shop():

    print("\nSection")
    print("1. View & Select Products")
    print("2. View Cart")
    print("3. Checkout")
    print("4. Logout")

    while True:
        choice = input("\nEnter the section you want to go: ")
        if choice == "1":
            view_products()
            cart, quantity = select_products()
        elif choice == "2":
            view_cart(cart, quantity)
        elif choice == "3":
            checkout(cart)
        elif choice == "4":
            logout()
            return
        else:
            print("Invalid choice!!")

email, password, userEmail, userPassword = welcome()
shop()