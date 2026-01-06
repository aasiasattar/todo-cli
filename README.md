# Todo CLI App

A simple, beginner-friendly command-line todo application built with Python. This app helps you manage your daily tasks right from your terminal.

## Description

This is a Python-based command-line interface (CLI) application that allows users to manage their todo list efficiently. The app provides a clean menu-driven interface where users can add tasks, view their task list, mark tasks as complete or incomplete, update task titles, and delete tasks when they're no longer needed.

## Features

- **Add Task**: Create new tasks with a title
- **List Tasks**: View all tasks with their ID, title, and completion status
- **Mark Task Complete/Incomplete**: Toggle tasks between complete and incomplete status
- **Update Task**: Modify the title of existing tasks
- **Delete Task**: Remove tasks from your list
- **User-Friendly Menu**: Easy-to-navigate menu system with clear options
- **Input Validation**: Handles invalid inputs gracefully without crashing

## How to Run

1. Make sure you have Python installed on your system (Python 3.6 or higher)
2. Navigate to the project directory:
   ```bash
   cd C:\Users\sbt\Desktop\todo-cli
   ```
3. Run the application:
   ```bash
   python main.py
   ```
4. Follow the on-screen menu to manage your tasks

## Project Structure

```
todo-cli/
├── main.py       # Main application file with all functionality
└── README.md     # Project documentation
```

The entire application is contained in a single `main.py` file, making it easy to understand and modify.

## Development with Claude Code

This project was developed with the assistance of **Claude Code**, an AI-powered coding assistant by Anthropic.

### How Claude Code Was Used:

- **Code Generation**: Claude Code helped generate the menu system and core task management functions (add, list, update, delete, toggle)
- **Beginner-Friendly Comments**: All code includes detailed, beginner-friendly comments explaining how each part works
- **Best Practices**: Claude Code ensured proper error handling with try-except blocks and input validation
- **Iterative Development**: Each feature was built incrementally and tested before moving to the next

### Developer's Role:

- Defined all requirements and feature specifications
- Reviewed all generated code for correctness and clarity
- Tested each function thoroughly to ensure it works as expected
- Verified the user experience and menu flow

The collaboration between the developer and Claude Code resulted in clean, well-commented code that serves as both a functional application and a learning resource for beginners.

## Technical Notes

- **Beginner-Level**: This app is designed for beginners learning Python. The code uses fundamental concepts like lists, dictionaries, functions, loops, and conditionals
- **In-Memory Storage**: Tasks are stored in memory only (a Python list). When you exit the app, all tasks are lost. This is intentional to keep the code simple for learning purposes
- **No External Dependencies**: Uses only Python's built-in features, no need to install additional packages

## Future Enhancements

Potential improvements for future versions:
- Persistent storage using JSON or SQLite
- Task priorities and due dates
- Search and filter functionality
- Color-coded output for better visibility
- Export tasks to a file

## Learning Concepts Demonstrated

This project demonstrates the following Python concepts:
- Functions and function calls
- Lists and dictionaries
- For loops and while loops
- Conditional statements (if-elif-else)
- User input and output
- Exception handling (try-except)
- String methods (strip())
- Boolean operations

# Claude Code usage

Claude Code was used at every development step to assist with menu design, task functions, and beginner-friendly explanations.

## License

This project is open source and available for educational purposes.

---

**Built with Python | Powered by Claude Code**
