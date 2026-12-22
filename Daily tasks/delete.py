

from add import main_list

def delete_task(task_number: int):

    if task_number < 1 or task_number > len(main_list):
        print("invalid task number")
        return

    deleted_task = main_list.pop(task_number - 1)

    print("task deleted successfully")
    print(deleted_task)