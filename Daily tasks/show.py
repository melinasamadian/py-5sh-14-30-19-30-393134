

from add import main_list

def show_tasks():
    print("daily tasks:")

    if len(main_list) == 0:
        print("task list is empty")

    else:
        for number, task in enumerate(main_list, start=1):
            print("--------------------")
            print("number:", number)
            print("task:", task["name"])

            if task["done"] == True:
                print("status: completed")
            else:
                print("status: not completed")