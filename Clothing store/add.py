



main_list = []

def add_product(model:str,color:str,size:str,quantity:int,price:float):

    global main_list

    product = {
        "model":model,
        "color":color,
        "size":size,
        "quantity":quantity,
        "price":price
    }

    main_list.append(product)

    print("product added successfully")

    print(main_list)