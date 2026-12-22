



from add import main_list


def show():

    print("clothing store:")

    if len(main_list) == 0:
        print("store is empty")

    else:
        for product in main_list:

            print("model:", product["model"])

            print("color:", product["color"])

            print("size:", product["size"])

            print("quantity:", product["quantity"])

            print("price:", product["price"])