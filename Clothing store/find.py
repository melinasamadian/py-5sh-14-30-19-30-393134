



from add import main_list


def find_product(model: str, color: str, size: str):

    for product in main_list:

        if (product["model"] == model and
            product["color"] == color and
            product["size"] == size):

            print("product found")

            print("model:", product["model"])

            print("color:", product["color"])

            print("size:", product["size"])

            print("quantity:", product["quantity"])
            
            print("price:", product["price"])

            return

    print("product not found")