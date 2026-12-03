# Django Database Connection

## Project Description
This project demonstrates how to connect a Django application to a MariaDB database. It includes a Student model, Django Admin management, and a custom database connection checking command.

## Technologies Used
- Python
- Django
- MariaDB
- MySQL Database Connector (mysqlclient)

## Database Configuration
- Database Name: `schooldb`
- Database User: `schooluser`
- Database Host: `127.0.0.1`
- Port: `3306`
- Character Set: `utf8mb4`

**Note:** The database password is stored in an environment variable named `DB_PASSWORD` and is not included in this repository.

## Student Model
The Student model contains:
- Student Number
- Full Name
- Course

## Custom Management Command
The project includes a custom command called `checkdb`.

Run it using:

```bash
python manage.py checkdb
```

It displays:
- Database connection status
- Database engine
- Database name
- Database version
- Number of student records

## How to Run the Project

1. Clone the repository.
2. Activate the virtual environment.
3. Install the required dependencies.
4. Set the `DB_PASSWORD` environment variable.
5. Run database migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

7. Open Django Admin at `http://127.0.0.1:8000/admin/`.

