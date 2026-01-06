# Complete Todo App with All Task Management Features
# This is a beginner-friendly command-line todo application
# It allows users to add, list, toggle, update, and delete tasks
# This list will store all our tasks
# Each task will be a dictionary with id, title, and done status

tasks = []

# This function displays the menu options to the user
def show_menu():
    print("\n=== Todo App Menu ===")
    print("1. Add task")
    print("2. List tasks")
    print("3. Mark task complete")
    print("4. Update task")
    print("5. Delete task")
    print("0. Exit")
    print("=====================")


# This function adds a new task to the tasks list
def add_task():
    # Ask the user to enter a task title
    # input() waits for the user to type and press Enter
    title = input("Enter task title: ")

    # Calculate the ID for the new task
    # If tasks list is empty, start with ID 1
    # Otherwise, take the last task's ID and add 1
    if len(tasks) == 0:
        task_id = 1
    else:
        task_id = tasks[-1]["id"] + 1

    # Create a new task as a dictionary
    # Dictionary is like a container that stores key-value pairs
    new_task = {
        "id": task_id,           # Unique number for this task
        "title": title,          # The task description from user
        "done": False            # Task starts as not completed
    }

    # Add the new task to our tasks list
    # append() adds an item to the end of the list
    tasks.append(new_task)

    # Let the user know the task was added successfully
    print("Task added successfully.")


# This function displays all tasks in the tasks list
def list_tasks():
    # Check if the tasks list is empty
    # len() returns the number of items in the list
    if len(tasks) == 0:
        print("No tasks found.")
    else:
        # If we have tasks, show a header
        print("\n=== Your Tasks ===")

        # Loop through each task in the tasks list
        # 'for' loop goes through each item one by one
        for task in tasks:
            # Get the task information from the dictionary
            task_id = task["id"]
            task_title = task["title"]
            task_done = task["done"]

            # Determine the status text based on done value
            # If done is True, status is "Done", otherwise "Not Done"
            if task_done:
                status = "Done"
            else:
                status = "Not Done"

            # Display the task information in a readable format
            print(f"ID: {task_id} | Title: {task_title} | Status: {status}")

        print("==================")


# This function toggles a task's completion status
def toggle_task_status():
    # Ask the user for the task ID they want to toggle
    task_id_input = input("Enter task ID to toggle: ")

    # Convert the input to an integer (number)
    # We use try-except to handle errors if user enters non-numeric text
    try:
        task_id = int(task_id_input)
    except ValueError:
        # If conversion fails, it's not a valid number
        print("Invalid task ID.")
        return  # Exit the function early

    # Search for the task with the given ID
    # We'll use a variable to keep track if we found the task
    task_found = False

    # Loop through all tasks to find the one with matching ID
    for task in tasks:
        if task["id"] == task_id:
            # We found the task! Now toggle its status
            task_found = True

            # Toggle means: if True make it False, if False make it True
            # The 'not' operator flips the boolean value
            task["done"] = not task["done"]

            # Create a message based on the new status
            if task["done"]:
                status = "complete"
            else:
                status = "incomplete"

            # Inform the user about the status change
            print(f"Task '{task['title']}' marked as {status}.")
            break  # Exit the loop since we found the task

    # If we didn't find the task, inform the user
    if not task_found:
        print("Invalid task ID.")


# This function updates the title of an existing task
def update_task():
    # Ask the user for the task ID they want to update
    task_id_input = input("Enter task ID to update: ")

    # Convert the input to an integer (number)
    # We use try-except to handle errors if user enters non-numeric text
    try:
        task_id = int(task_id_input)
    except ValueError:
        # If conversion fails, it's not a valid number
        print("Invalid task ID.")
        return  # Exit the function early

    # Search for the task with the given ID
    # We'll use a variable to keep track if we found the task
    task_found = False

    # Loop through all tasks to find the one with matching ID
    for task in tasks:
        if task["id"] == task_id:
            # We found the task!
            task_found = True

            # Show the current title to the user
            print(f"Current title: {task['title']}")

            # Ask for the new title
            new_title = input("Enter new title (leave blank to keep current): ")

            # Check if the user entered something or left it blank
            # strip() removes extra spaces from beginning and end
            # If the result is empty, we keep the old title
            if new_title.strip() == "":
                # User pressed Enter without typing anything
                print("Title unchanged.")
            else:
                # User entered a new title, so update it
                task["title"] = new_title
                print("Task updated successfully.")

            break  # Exit the loop since we found the task

    # If we didn't find the task, inform the user
    if not task_found:
        print("Invalid task ID.")


# This function deletes a task from the tasks list
def delete_task():
    # Ask the user for the task ID they want to delete
    task_id_input = input("Enter task ID to delete: ")

    # Convert the input to an integer (number)
    # We use try-except to handle errors if user enters non-numeric text
    try:
        task_id = int(task_id_input)
    except ValueError:
        # If conversion fails, it's not a valid number
        print("Invalid task ID.")
        return  # Exit the function early

    # Search for the task with the given ID
    # We'll use a variable to keep track if we found the task
    task_found = False
    task_to_delete = None  # This will store the task we want to delete

    # Loop through all tasks to find the one with matching ID
    for task in tasks:
        if task["id"] == task_id:
            # We found the task!
            task_found = True
            task_to_delete = task  # Save reference to this task
            break  # Exit the loop since we found the task

    # Check if we found a task to delete
    if task_found:
        # Remove the task from the list
        # remove() deletes the specified item from the list
        tasks.remove(task_to_delete)
        print("Task deleted successfully.")
    else:
        # If we didn't find the task, inform the user
        print("Invalid task ID.")


# Main program starts here
# We use a while loop to keep showing the menu until the user wants to exit
# The variable 'running' controls whether the loop continues
running = True

while running:
    # Display the menu to the user
    show_menu()

    # Get the user's choice
    # input() waits for the user to type something and press Enter
    choice = input("\nEnter your choice: ")

    # Check what the user selected
    # if-elif-else is used to handle different choices
    if choice == "0":
        # User wants to exit
        print("Goodbye!")
        running = False  # This stops the while loop
    elif choice == "1":
        # User wants to add a task
        add_task()  # Call the add_task function
    elif choice == "2":
        # User wants to see all tasks
        list_tasks()  # Call the list_tasks function
    elif choice == "3":
        # User wants to toggle a task's status
        toggle_task_status()  # Call the toggle_task_status function
    elif choice == "4":
        # User wants to update a task
        update_task()  # Call the update_task function
    elif choice == "5":
        # User wants to delete a task
        delete_task()  # Call the delete_task function
    else:
        # User entered something that's not 0-5
        print("Invalid choice! Please enter a number between 0 and 5.")

# The program ends here when running becomes False
