import utils

print(f"To-Do List v0.1")
while True:
    try:
        command = (
            input("Enter command (add/delete/show task): ").replace(" ", "").lower()
        )
        if command == "add":
            new_task = input("Enter new task to add: ")
            utils.add_task(new_task)
        elif command == "delete":
            utils.show_tasks()
            task_index = int(input("Enter which task to delete (task number): "))
            utils.delete_task(task_index)
        elif command == "show":
            utils.show_tasks()
        else:
            raise ValueError(f"Invalid input, User!")
    except ValueError:
        print(f"Invalid input, User!")
    except TypeError:
        print(f"Invalid input, User!")
    except KeyboardInterrupt:
        print(f"To-Do closed by User.")
        exit()
