from catalog import catalog # importing catalog dictionary
#Global variable 
cart = []

# Home page and menu
def header(text):
    print("---------------------------------")
    print(text)
    print("---------------------------------")

def menu():
    print("Menu")
    print("1. View catalog")
    print("2. Search Product")
    print("3. View Cart")
    print("4. Clear Cart")
    print("5. Add a new product to catalog")
    # Add more options

    print("Q. - Quit")

# Catalog and cart functions
def print_catalog():
    header("Our Catalog")
    for prod in catalog:
        print(f'|{prod["id"]} | {prod["title"].ljust(15)} | ${prod["price"]:.2f}')
    answer = input("Type ID to add (N to close): ")
    if answer.lower() == "n":
        return
    else:
        add_product_to_cart(answer)
        print("---------------------------------")

"""
---
## MINI CHALLENGE: ADD PRODUCT TO CATALOG
Add a New Product
1. Create a function called   add_product_to_catalog().
2. Ask the user to enter a product ID.
3. Validate the ID:
   * It must be a number.
   * If it is not a number,     display an error message.
   * Keep asking until a valid ID     is entered.
4. Ask the user to enter the   product title.
5. Ask the user to enter the   product price.
6. Validate the price:
   * It must be a number.
   * If it is not a number,     display an error message.
   * Keep asking until a valid price     is entered.
7. Create a dictionary to store
   the new product information:   * id   * title   * price
8. Add the new dictionary to   the catalog list. (using append)
9. Display a confirmation message   showing the product title.
BONUS:
1. Check if the product ID already   exists in the catalog.
2. If the ID already exists,   display an error message and   ask for a different ID.
3. Prevent duplicate IDs from
   being added.
"""
# def add_product_to_catalog():
#     new_id = input("Write the id of your new product: ")
#     if new_id.isdigit():
#         new_title = input("Write the the title of your new product: ")
#         new_price = float(input("Write the price of your new product: "))
#         if new_price():
#             new_prod = {
#                 "id": 0,
#                 "title":"",
#                 "price": 0
#             }
#             new_prod["id"] = new_id
#             new_prod["title"] = new_title
#             new_prod["price"] = new_price
#             catalog.append(new_prod)

#         else:
#             print("Error, please add a valid price")
#     else:
#         print("Error, please add a valid id")
    
    
# .isdigit()


def add_product_to_catalog():
    #ID
    while True:
        prod_id_input = input("Enter product ID")
        if prod_id_input.isdigit():
            prod_id = int(prod_id_input)
            break
        else:
            print("Must be number")
        
    # Title
    title = input("Enter product title: ")

    # Price
    while True:
        price_input = input("Enter product price: ")
        if price_input.replace(".", "", 1).isdigit():
            price = float(price_input)
            break
        else:
            print("Price must be number")

    # building dictionary
    new_prod = {"id": prod_id, "title": title, "price": price}
    catalog.append(new_prod)
    print(f'Product {title} added to catalog')





def add_product_to_cart(prod_id):
    found = False
    for prod in catalog:
        if str(prod["id"]) == str(prod_id):
            found = True
            cart.append(prod) # adds product to cart
            print(f'{prod["title"]} added to your cart.')
            break

    if not found:
        print("Sorry, this item doesn't exist")
    print("---------------------------------")


def search_product():
    text = input("Search Item: ").lower()
    found = False
    for prod in catalog:
        if text in prod["title"].lower():
            found = True
            print(f'|{prod["id"]} | {prod["title"]} | ${prod["price"]:.2f}')
            choice = input("Do you want to add this item to your cart? (y/n)")
            if choice.lower() == "y":
                add_product_to_cart(prod)
            break

    if not found:
        print("Sorry, this item doesn't exist")


def view_cart():
    header("Cart")
    if len(cart) == 0:
        print("the cart is empty")
    else:
        for prod in cart:
            print(f'|{prod["id"]} | {prod["title"].ljust(15)} | ${prod["price"]:.2f}')
        cart_total()

def cart_total():
    total = 0
    for prod in cart:
        total = prod["price"] + total
    print(f'The total of the cart is ${total:.2f} ')

def clear_cart():
    cart.clear()
    print("Your cart is clear")



# Main Program Loop
option = ""
while option != "q" and option != "Q":
    header("Welcome to store")
    menu()

    option = input("Choose an option: ")

    if option == "1":
        print_catalog()
    elif option == "2":
        search_product()
    elif option == "3":
        view_cart()
    elif option == "4":
        clear_cart()
    elif option == "5":
        add_product_to_catalog()
    elif option != "q" or option != "Q":
        print("Good Bye")
        break
    else:
        print("** Error: Invalid option")
        print("---------------------------------")