tasks = []


def add_task(task):
    tasks.append(task)


def show_tasks():
    if not tasks:
        print("Aucune tâche")
    for i, task in enumerate(tasks):
        print(f"{i + 1}. {task}")


if __name__ == "__main__":
    add_task("Apprendre Git")
    show_tasks()


def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
