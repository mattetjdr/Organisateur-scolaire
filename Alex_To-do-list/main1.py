from datetime import datetime
import json


def parse_task_date(date_str):
    for fmt in ("%d/%m", "%d/%m/%Y"):
        try:
            return datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue
    return datetime.max


try:
    with open("organisateur_scolaire.json", mode="r", encoding="utf-8") as f:
        task = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    task = []

while True:
    print("\n--- Organisateur scolaire ---")
    print("1. Add a task")
    print("2. Delete a task")
    print("3. Filter by date")
    print("4. Show all tasks")
    print("5. Quit")

    choice = input("Choose an option (1, 2, 3, 4 or 5): ").strip()

    if choice == "1":
        p_date = input("1. Give me the date of the task. ")
        p_subclass = input("2. Give me the subclass of the task. ")  # (test, homework, groupswork, reading, presentation, ...)
        p_name = input("3. Give me the name of the task. ")
        task_JSON = {"date": p_date, "subclass": p_subclass, "name": p_name}

        task.append(task_JSON)
        task = sorted(task, key=lambda item: parse_task_date(item["date"]))

        with open("organisateur_scolaire.json", mode="w", encoding="utf-8") as f:
            json.dump(task, f, ensure_ascii=False, indent=2)

        print("\nUpdated list:")
        for item in task:
            print(f"{item['date']}_{item['subclass']}_{item['name']}")

    elif choice == "2":
        if not task:
            print("No task to delete.")
        else:
            sorted_tasks = sorted(task, key=lambda item: parse_task_date(item["date"]))
            print("\nExisting tasks:")
            for index, item in enumerate(sorted_tasks, start=1):
                print(f"{index}. {item['date']}_{item['subclass']}_{item['name']}")

            try:
                num = int(input("Task number to delete: "))
                if 1 <= num <= len(sorted_tasks):
                    removed = sorted_tasks.pop(num - 1)
                    task = sorted_tasks
                    with open("organisateur_scolaire.json", mode="w", encoding="utf-8") as f:
                        json.dump(task, f, ensure_ascii=False, indent=2)
                    print(f"Deleted: {removed['date']}_{removed['subclass']}_{removed['name']}")
                else:
                    print("Invalid number.")
            except ValueError:
                print("Enter a valid number.")

    elif choice == "3":
        search_date = input("Which date do you want to filter? ")
        found = False
        for item in sorted(task, key=lambda item: parse_task_date(item["date"])):
            if item["date"] == search_date:
                print(f"{item['date']}_{item['subclass']}_{item['name']}")
                found = True

        if not found:
            print("No task scheduled for this date.")

    elif choice == "4":
        if not task:
            print("No tasks found.")
        else:
            sorted_tasks = sorted(task, key=lambda item: parse_task_date(item["date"]))
            current_date = None
            for item in sorted_tasks:
                if item["date"] != current_date:
                    current_date = item["date"]
                    print(f"\n=== {current_date} ===")
                print(f"{item['date']}_{item['subclass']}_{item['name']}")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, enter 1, 2, 3, 4 or 5.")