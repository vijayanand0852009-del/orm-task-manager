# ORM Task Manager

A simple Django web app demonstrating Create, Read, Update, and Delete (CRUD) operations through the Django ORM.

## Features

- Create tasks from the home page
- View saved tasks, newest first
- Mark a task complete or undo completion
- Delete a task
- Manage tasks in the Django admin
- Automated tests for the main task actions

## Technology

- Python
- Django
- SQLite
- HTML and CSS

## Run locally

1. Clone this repository and open its folder.
2. Create and activate a virtual environment.
3. Install Django:

   ```bash
   pip install django
   ```

4. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Visit `http://127.0.0.1:8000/` in your browser.

## Run tests

```bash
python manage.py test
```

## Admin panel

Create an administrator account, then visit `/admin/`:

```bash
python manage.py createsuperuser
```
