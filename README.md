# Django Database Connection

## Project Description
This project demonstrates how to connect a Django application to a MariaDB database. It includes a Student model, Django Admin management, and a custom database connection checking command.

## Technologies Used
- Python
- Django
- MariaDB
- MySQL Database Connector (`mysqlclient`)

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
python connectdb/manage.py checkdb
```

It displays:
- Database connection status
- Database engine
- Database name
- Database version
- Number of student records

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/princessnicoleordinario675-coder/Ordinario_DjangoConnection.git
cd Ordinario_DjangoConnection
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the required dependencies:

```bash
pip install django mysqlclient
```

4. Create the MariaDB database and database user. Configure the database credentials according to your Django settings.

5. Set the database password environment variable in PowerShell:

```powershell
$env:DB_PASSWORD = Read-Host -Prompt "Enter your schooluser password"
```

6. Run database migrations:

```bash
python connectdb/manage.py migrate
```

7. Check the database connection:

```bash
python connectdb/manage.py checkdb
```

8. Start the development server:

```bash
python connectdb/manage.py runserver
```

9. Open Django Admin at:

`http://127.0.0.1:8000/admin/`

## Screenshots

The `connectdb/screenshots/` folder contains the required screenshots demonstrating:
- Database check and migration
- Database tables
- Django Admin showing three student records
- Successful database connection
- Failed database connection
