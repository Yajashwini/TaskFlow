from inputs import ask_int
from task_manager import TaskManager


def main():
    print("--------------------")
    print("Welcome to TaskFlow!")
    manager = TaskManager()

    while True:
        print("--------------------")
        print("1. Create Task")
        print("2. View Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. View Task by ID")
        print("6. Filter Task")
        print("7. Sort Task")
        print("8. Exit")

        choice = ask_int("Enter your choice (1-8): ", 1, 8)
        match choice:
            case 1:
                manager.create_task()
            case 2:
                manager.view_tasks()
            case 3:
                manager.update_task()
            case 4:
                manager.delete_task()
            case 5:
                manager.view_task_by_id()
            case 6:
                manager.filter_task()
            case 7:
                manager.sort_task()
            case 8:
                print("Exiting..")
                break


if __name__ == "__main__":
    main()
