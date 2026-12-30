def add_todo():
    task = input("Vela enna Bro? ")
    with open("todos.txt", "a") as file:
        file.write(task + "\n")
    print("Add panniten Bro")

def view_todos():
    try:
        with open("todos.txt", "r") as file:
            tasks = file.readlines()
        if not tasks:
            print("Todo list empty Bro")
        for i, task in enumerate(tasks, 1):
            print(i, "-", task.strip())
    except FileNotFoundError:
        print("Innum vela edhuvum add pannala Bro")

def delete_todo():
    view_todos()
    try:
        num = int(input("Delete panna vendiya number: "))
        with open("todos.txt", "r") as file:
            tasks = file.readlines()
        removed = tasks.pop(num - 1)
        with open("todos.txt", "w") as file:
            file.writelines(tasks)
        print("Delete panniten:", removed.strip())
    except:
        print("Wrong number Bro")