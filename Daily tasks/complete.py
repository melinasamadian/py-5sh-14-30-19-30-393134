

from add import main_list

def complete_task(task_number: int):

    if task_number < 1 or task_number > len(main_list):
        print("invalid task number")
        return

    task = main_list[task_number - 1]

    task["done"] = True

    print("task completed successfully")
    print(task)