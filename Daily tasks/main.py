

from add import add_task
from show import show_tasks
from delete import delete_task
from complete import complete_task

while True:

    command = input(
        "1.add  2.show  3.delete  4.complete  5.exit: "
    )

    match command:

        case "1":
            task_name = input("enter new task: ")
            add_task(task_name)

        case "2":
            show_tasks()

        case "3":
            task_number = int(input("enter task number: "))
            delete_task(task_number)

        case "4":
            task_number = int(input("enter task number: "))
            complete_task(task_number)

        case "5":
            print("goodbye")
            break

        case _:
            print("invalid choice")