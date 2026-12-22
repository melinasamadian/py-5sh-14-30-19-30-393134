



from add import main_list


def delete_product(model: str, color: str, size: str):

    global main_list

    for product in main_list:

        if (product["model"] == model and
            product["color"] == color and
            product["size"] == size):

            print(product)

            q1 = input("delete product? (yes/no): ")

            match q1:

                case "yes":
                    main_list.remove(product)
                    
                    print("product deleted successfully")

                case "no":
                    print("ok")

                case _:
                    print("invalid choice")

            return

    print("product not found")