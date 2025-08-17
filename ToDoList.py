#-----------------to do list app================

print("\n==============Welcome to your To Do List.=============")


def add(task_list):
    task = input("\n Please enter your task: ")
    task_list.append(task)
    print(f"\n Task {task} added successfully.\n")

def update(task_list):
    task_name = input("Enter task name you want to update: ")
    if task_name in task_list:
        new_task = input("Enter new task: ")
        ind = task_list.index(task_name)
        task_list[ind] = new_task
        print(f"\n Task {new_task} updated successfully.\n")
    else:
        print(f"\n Task {task_name} does not exist.\n")


def delete(task_list):
    task_name = input("Enter task name you want to delete: ")
    if task_name in task_list:
        task_list.remove(task_name)
        print(f"\n Task {task_name} deleted successfully.\n")
    else:
        print(f"\n Task {task_name} does not exist.\n")

def view(task_list):
    print("\n =============All tasks=============")
    for task in task_list:
        print(task)

tasks = []
while True:
    choice = int(input("\n Enter your choice: \n 1-Add Task\n 2-Update Task\n 3-Delete Task\n 4-View\n 5-Exit\n\nChoice=="))
    # if choice == 1:
    #     add(tasks)
    # elif choice == 2:
    #     update(tasks)
    # elif choice == 3:
    #     delete(tasks)
    # elif choice == 4:
    #     view(tasks)
    # else:
    #     exit()
#not switch case
    match choice:
        case 1:
            add(tasks)
        case 2:
            update(tasks)
        case 3:
            delete(tasks)
        case 4:
            view(tasks)
        case _:
            exit()

