import json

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
    print("4. Quit")

    choice = input("Choose an option (1, 2, 3 or 4): ").strip()

    if choice == "1":
        p_date = input("1. Give me the date of the task. ")
        p_subclass = input("2. Give me the subclass of the task. ")  # (test, homework, groupswork, reading, presentation, ...)
        p_name = input("3. Give me the name of the task. ")
        task_JSON = {"date": p_date, "subclass": p_subclass, "name": p_name}

        task.append(task_JSON)

        with open("organisateur_scolaire.json", mode="w", encoding="utf-8") as f:
            json.dump(task, f, ensure_ascii=False, indent=2)

        print("\nUpdated list:")
        for item in task:
            print(f"{item['date']}_{item['subclass']}_{item['name']}")

    elif choice == "2":
        if not task:
            print("No task to delete.")
        else:
            print("\nExisting tasks:")
            for index, item in enumerate(task, start=1):
                print(f"{index}. {item['date']}_{item['subclass']}_{item['name']}")

            try:
                num = int(input("Task number to delete: "))
                if 1 <= num <= len(task):
                    removed = task.pop(num - 1)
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
        for item in task:
            if item["date"] == search_date:
                print(f"{item['date']}_{item['subclass']}_{item['name']}")
                found = True

        if not found:
            print("No task scheduled for this date.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, enter 1, 2, 3 or 4.")