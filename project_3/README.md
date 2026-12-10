# Expense Tracker Project 3

This project demonstrates the following concepts:
- Separating the app into layers: the menu, the app services and the persistence wrappers
- Saving expenses to a JSON file, to a MySQL database, or to both
- Creating and resetting the database with Bash and SQL scripts

## Dependencies
- Python 3.14
- pipenv
- MAMP (MySQL on port 3306 for Windows)


## The Database
I have two related tables: `categories` and `expenses`. Each expense saves the id of its category in the `fk_category` column, which is a foreign key to `categories`. The scripts are in the **db_version_1** folder. The `initialize_database.sh` script does the following:
-  Deletes the `expenses` database and the `expenses_user` user if they exist
-  Creates the `expenses` database and the `expenses_user` user again
-  Creates the `categories` and `expenses` tables
-  Adds the five categories: Food, Rent, Transportation, Bills and Others

The scripts use the `mysql` client from MAMP with no password, using the `ODBC@localhost` user from Chapter 22.

## Application Architecture
I start the app with main.py. It reads the YAML config file (`-c`) and where to save the expenses (`-s`: json, mysql or both). Then it opens the `ConsoleUI`, which shows the menu and asks for the expense data. `ConsoleUI` sends the expense to `AppServices`, and `AppServices` decides where to save it or read it: `JsonPersistenceWrapper` for the `expenses.json` file and `MySQLPersistenceWrapper` for the database. In `both` mode, I save the expense in both places, but I read the list from MySQL so the expenses are not shown twice.

## Running The Application
First, make sure you have MySQL running in MAMP. Copy `config/app_config_sample.yaml` to `config/app_config.yaml` and put the same password that is in `database/db_version_1/create_user.sql`.

This project comes with a `build.sh` file which should be used because it assumes the use of a **pipenv virtual environment**. To install the packages type `./build.sh --install`. To create the database type `./build.sh --initialize_database`.

To run the application type one of these in a bash terminal:
- `./build.sh --runmain` saves to the JSON file
- `./build.sh --runmain -s mysql` saves to MySQL
- `./build.sh --runmain -s both` saves to JSON and MySQL

To get help simply type `./build.sh` with no arguments.

```
$ ./build.sh
Checking for required tools...
mysql: OK
git: OK
python: OK
pipenv: OK

-----------------------------------------
 Usage: ./build.sh [ --help | --checktools | no argument | --install | --runmain | --initialize_database ]

 Examples: ./build.sh --help                 # Show this usage message
           ./build.sh --checktools           # Check for required tools
           ./build.sh                        # Default: --checktools and --help
           ./build.sh --install              # pipenv install
           ./build.sh --runmain              # Run the app saving to JSON (default)
           ./build.sh --runmain -s mysql     # Run the app saving to MySQL
           ./build.sh --runmain -s both      # Run the app saving to JSON and MySQL
           ./build.sh --initialize_database  # Drop and recreate the database
```

## Where To Go From Here
Right now the date has to be YYYY-MM-DD because that is how MySQL saves dates. I would like to accept other date formats. The five categories are fixed in the database, so another idea is to add new categories from the menu.

## Screenshots
```
                Expense Tracker Menu

        1. Add expense
        2. View all expenses
        3. Filter expenses by category
        4. Filter expenses by date
        5. Export to CSV
        6. Exit

        Choose an option:
```

```
        Choose an option: 1
Add date (YYYY-MM-DD): 2026-11-11
Add Category (Food, Rent, Transportation, Bills, Others): bills
What did you buy or pay for? gas
What was the Amount: 50
Expense saved.
```

```
$ ./build.sh --initialize_database
Creating logs directory if it does not already exist...
Deleting old log files if they exist...
Running DB Version 1 Scripts...
Dropping database...
Dropping user...
Creating database...
Creating user...
Creating tables...
Inserting categories...
```

## Sources
- The structure of this README follows the README of Professor Miller's `clean_architecture` example.
- Rick Miller, *Computer Scripting Techniques with Python*, Chapters 9, 10, 11, 22, 23 and 24.
- My Project 2 Expense Tracker code.
- I used Claude (an AI assistant) as a guide: it explained the book chapters and Professor Miller's examples step by step.