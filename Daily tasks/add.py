

main_list = []

def add_task(task_name: str):
    global main_list

    task = {
        "name": task_name,
        "done": False
    }

    main_list.append(task)

    print("task added successfully")
    print(task)