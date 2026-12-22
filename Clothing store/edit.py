



from add import main_list


def edit_product(model: str, color: str, size: str):

    for product in main_list:

        if (product["model"] == model and
            product["color"] == color and
            product["size"] == size):

            print("product found")

            product["color"] = input("enter new color: ").lower()

            product["size"] = input("enter new size: ").upper()

            product["quantity"] = int(input("enter new quantity: "))
            
            product["price"] = float(input("enter new price: "))

            print("product edited successfully")
            print(product)

            return

    print("product not found")