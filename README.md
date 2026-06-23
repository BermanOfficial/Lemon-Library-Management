# Lemon-Library-Management

Welcome to the Lemon Library Management System! This is a simple but robust application built in Python that utilizes a local SQLite database to manage books, library members, and borrowing transactions.

## Setup Instructions

1. **Prerequisites**: Ensure you have Python 3.x installed on your system. SQLite is built into Python, so no external database installation is required.
2. **Database Initialization**: The database schema is defined in `database_schema_setup.sql`. The system will automatically read this file and initialize the SQLite database the first time you run the application.

## How to Run the Application

You can start the interactive Command Line Interface (CLI) by running the following command in your terminal or command prompt:

```bash
python main_cli_interface.py
```

This will launch a menu with the following options:
- Add a new book to the collection
- View all books in the collection
- Remove a book from the collection
- Register a new member
- View all registered members
- Borrow a book
- Return a book
- View all borrowing records
- Exit system

## Project Structure

- `database_schema_setup.sql`: Contains the SQL table definitions.
- `db_handler_module.py`: Handles connecting to the SQLite database and executing the initial schema.
- `library_operations_manager.py`: Contains the CRUD operations and business logic for interacting with books, members, and transactions.
- `main_cli_interface.py`: The user interface that connects your inputs to the underlying logic.
- `tests_for_library_system.py`: Contains automated unit tests to ensure the system is working correctly.

## Running Tests

To run the unit tests, execute the following command:

```bash
python tests_for_library_system.py
```

## Uploading to GitHub

To upload this project to your GitHub repository, navigate to this folder in your command prompt and run your specific Git commands:

```bash
echo "# Lemon-Library-Management" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/BermanOfficial/Lemon-Library-Management.git
git push -u origin main
```
