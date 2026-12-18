PyKart API – Bug Fixes

Ticket 1: Product list shows only one product
    List was emptied after every loop because names = [] was inside the for loop. So I moved it outside the loop.

Ticket 2: Cart total is far too low
    The total was too low after the loop ended because the equation was total = price * quantity which means the total was replaced after every loop instead it should be total = total + price * quantity.

Ticket 3: Price table is missing a row
    The table was missing last integer since it was written as "for qty in range(1, max_qty):" so I changed it to "for qty in range(1, max_qty + 1)" which now included the last integer.

Ticket 4: Sale countdown is empty
    The countdown was empty because normally the for loop counts up and the code was given as "for second in range(start, 0)" which counts from start which is 5 to 0 but since it counts up it was empty. So I changed it to "for second in range(start, 0, -1)" using step up.

Ticket 5: Phone number is hidden in the wrong place
    The phone number was masked in the wrong way which was that it kept the first 4 numbers hidden instead of hiding the first 6 numbers and keeping the last 4 visible. I fixed it by using (len(phone)) function and subtracting it from 4: "if i < (len(phone)) - 4:".

Ticket 6: Budget calculator overspends
    The budget was overloaded by 1 instance of while loop because it only checked the spent part with budget: "while spent <= budget:" so I changed it to "while spent + price <= budget:" which checked both spent + price with budget.

Ticket 7: In-stock list is missing a product
    The last product was missing in this code because of break statement so I changed it to continue which skipped the current product instead of the last.

Ticket 8: Search can't find anything
    No product was found because an indent was missing in the break statement so the loop was always stopped.

Ticket 9: Recently bought page crashes
    The page crashed because the code was "unique = unique.add(products[product_id]["name"])" which replaced the existing unique so I changed it to "unique.add(products[product_id]["name"])".

Ticket 10: Category count page crashes
    This page crashed because the code "if category not in counts:" statement using "not" so instead I used "if category in counts:".