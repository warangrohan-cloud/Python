Ticket 1: Welcome page crashes
    The welcome page crashed because the name was not written in the argument.
    message = make_greeting() >> message = make_greeting(name)

Ticket 2: Lowercase product IDs don't work
    The product ID was not stored that's why lower case product IDs weren't working.
    clean_id(product_id) >> product_id = clean_id(product_id)

Ticket 3: Price page crashes
    The GST was only printing before crashing because the error was in store.py where instead of print statement, return statement should be used through which we get appropriate total with subtotal + GST.
    print(round(amount * GST_PERCENT / 100, 2)) >> return round(amount * GST_PERCENT / 100, 2)

Ticket 4: Coupon makes the total negative
    The order of the arguments was wrong that's why the total was becoming negative.
    after_discount = apply_discount(percent, subtotal) >> after_discount = apply_discount(subtotal, percent)

Ticket 5: Cart total only counts the phone
    The cart total was only counting and storing the price of the phone because the return statement was inside the for loop. So I wrote it outside the for loop.