import os

Task_file = "task.txt"

def load_task():
    tasks = []
    if os.path.exists(Task_file):
        with open(Task_file, 'r', encoding='utf-8') as f:
            for line in f:
                text , status = line.strip().rsplit("||", 1)
                tasks.append({"text": text, "Done": status == "done"})
    return tasks


def save_tasks(tasks):
    with open(Task_file, "w", encoding="utf-8") as f:
        for task in tasks:
            status: "done" if task["done"] else "not_done"
            f.write(f"{task[text]} || {status} \n")
