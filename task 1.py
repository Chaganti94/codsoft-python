tasks = []
def show_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\n To-Do List:")
        for i,task in enumerate(tasks):
            print(f"{i+1}.{task}")
while True:
    print("\n====To-Do List Menu====")
    print("1.Add Task")
    print("2.View Task")
    print("3.Delete Task")
    print("4.Exit")
    choice = input("Enter your choice:")
    
    if choice == "1":
        task = input("Enter task:")
        tasks.append(task)
        print("Task added successfully!")
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        show_tasks()
        try:
            task_num = int(input("Enter task number to delete :"))
            removed = tasks.pop(task_num-1)
        except:
            print("Invalid task number!")
    elif choice == "4":
        print("GoodBye!")
        break
    else:
        print("Invalid choice. Try again.")