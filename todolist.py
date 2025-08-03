# Simple To-Do List with Tasks, Goals, Achievements, Corrections, and Timeline

todo_list = []

def add_item():
    print("\nAdd a new item:")
    category = input("Category (Task / Goal / Achievement / Correction): ").capitalize()
    description = input("What is it about? ")
    start_time = input("Start Time (e.g., 9:00 AM): ")
    end_time = input("End Time (e.g., 10:00 AM): ")

    item = {
        "Category": category,
        "Description": description,
        "Start": start_time,
        "End": end_time
    }
    todo_list.append(item)
    print("✔️ Added successfully!\n")

def view_items():
    if not todo_list:
        print("\n📭 No items yet.\n")
    else:
        print("\n📋 To-Do List:")
        for i, item in enumerate(todo_list, start=1):
            print(f"\nItem {i}:")
            print(f"  Category   : {item['Category']}")
            print(f"  Description: {item['Description']}")
            print(f"  Start Time : {item['Start']}")
            print(f"  End Time   : {item['End']}")

def main():
    print("📘 Welcome to Your To-Do List")

    while True:
        print("\nWhat would you like to do?")
        print("1. Add new item")
        print("2. View all items")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            add_item()
        elif choice == '2':
            view_items()
        elif choice == '3':
            print("👋 Goodbye! Keep working on your goals!")
            break
        else:
            print("❌ Invalid input. Try again.")

main()