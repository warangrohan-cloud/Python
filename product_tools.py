product = {
    "name": "Running Shoes", "price": 2499, "cost_price": 1500
}

viewed = {
    "P101", "P102", "P104"
}
bought = {
    "P102"
}
wishlist = {
    "P104", "P106"
}

print("Product: ", product.get("name"))
print("Discount: ", product.get("discount", 0))

product.update({"price": 1999})
print("Updated: ", product)

public = product.copy()
public.pop("cost_price")
print("Public: ", public)

recommend = sorted(viewed.difference(bought))
print("Recommend: ", recommend)

all_interests = sorted(viewed.union(wishlist))
print("All Interests: ", all_interests)