



from add import add_product
from show import show
from delete import delete_product
from find import find_product
from edit import edit_product


while True:

    command = input(
        "1.add  2.show  3.delete  4.find  5.edit  6.exit: "
    )

    match command:

        case "1":

            print("1.T-shirt  2.Pants  3.Hoodie")

            model_choice = input("choose model: ")

            match model_choice:
                case "1":
                    model = "t-shirt"
                case "2":
                    model = "pants"
                case "3":
                    model = "hoodie"
                case _:
                    print("invalid model")
                    continue

            color = input("enter color: ").lower()
            size = input("enter size (XS,S,M,L,XL,XXL,3XL,4XL): ").upper()

            if size not in ["XS", "S", "M", "L", "XL", "XXL", "3XL", "4XL"]:
                print("invalid size")
                continue

            quantity = int(input("enter quantity: "))
            price = float(input("enter price: "))

            add_product(model, color, size, quantity, price)

        case "2":

            show()

        case "3":

            model = input("enter model: ").lower()
            color = input("enter color: ").lower()
            size = input("enter size: ").upper()

            delete_product(model, color, size)

        case "4":

            model = input("enter model: ").lower()
            color = input("enter color: ").lower()
            size = input("enter size: ").upper()

            find_product(model, color, size)

        case "5":

            model = input("enter model: ").lower()
            color = input("enter color: ").lower()
            size = input("enter size: ").upper()

            edit_product(model, color, size)

        case "6":

            print("bye")
            break

        case _:

            print("invalid choice")