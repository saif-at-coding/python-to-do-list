tasks = []


def add_task(task: str) -> None:
    global tasks
    tasks.append(task)


def show_tasks():
    global tasks
    if tasks:
        i = 1
        for task in tasks:
            print(f"{i}. {task}")
            i += 1
    else:
        print("There are no tasks yet, User!")


def delete_task(index: int) -> None:
    global tasks
    tasks.pop(index - 1)
