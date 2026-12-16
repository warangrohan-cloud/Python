name = input("Full Name: ")
email = input("Email: ")
phone = input("Phone: ")
city = input("City: ")

name = name.strip().title()
email = email.strip().lower()
phone = phone.replace(" ", "")
city = city.strip().title()
digits = phone.isdigit()

username = email.split("@")[0]

print("------------------")
print("Name     :", name)
print("Email    :", email)
print("Username :", username)
print("Phone    :", phone)
print("City     :", city)
print("------------------")
print("Phone only has digits:", digits)