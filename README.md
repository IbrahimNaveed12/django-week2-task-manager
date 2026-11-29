# django-week2-task-manager

A clean, responsive task manager web application built with Django and Bootstrap 5. This project was developed as the Week 2 deliverable for the Jamwah Studios Django Remote Internship.

---

## Features

- **Full CRUD Functionality**: Create, View, Edit, and Delete tasks seamlessly.
- **Django Admin Panel**: Customized model admin with `list_display`, `list_filter` (by status and priority), and `search_fields`.
- **ModelForm Validation**: Clean validation rules ensuring task titles are at least 3 characters long, with clear error messages.
- **Search & Filtering**: Search tasks by title and filter by completion status (All, Pending, Done).
- **Image Uploads**: Upload and display optional task images using Django media handling and Pillow.
- **Clean Bootstrap 5 UI**: Fully responsive templates extending a unified `base.html` layout with badges, cards, modals/confirmations, and a mobile-friendly navbar.

---

## Tech Stack

- **Requires Python 3.12+**
- **Django**: 5.2.19
- **Database**: SQLite (default local development)
- **Image Processing**: Pillow
- **Frontend**: Bootstrap 5.3 (via jsDelivr CDN) and custom CSS
- **Version Control**: Git

---

## Project Structure

```text
django-week2-task-manager/
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── docs/
│   ├── table_sketch.md
│   └── orm_shell_practice.md
├── screenshots/
│   └── .gitkeep
├── taskmanager/            <- project settings & root URLs
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── tasks/                  <- tasks app
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── static/
    │   ├── css/style.css
    │   └── images/logo.svg
    └── templates/
        ├── base.html
        └── tasks/
            ├── task_list.html
            ├── task_form.html
            └── task_confirm_delete.html
```

---

## Setup & Installation

Follow these steps to run the project locally.

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd django-week2-task-manager
```

### 2. Create and activate a virtual environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply migrations
```bash
python manage.py migrate
```

### 5. Create a superuser (for admin access)
```bash
python manage.py createsuperuser
```

### 6. Run the development server
```bash
python manage.py runserver
```

Open your browser and navigate to `http://127.0.0.1:8000/`.

> Deployment: this project runs locally with SQLite. A live deployment needs a production database, static file handling and settings changes, which are covered in Week 4.

> **Note on Security:** In `taskmanager/settings.py`, `DEBUG` is set to `True` and a default `SECRET_KEY` is provided for local development. For production deployment (Week 4), the `SECRET_KEY` must be moved to an environment variable and `DEBUG` set to `False`.

---

## Application URLs

| URL Pattern | View Function | Description |
|---|---|---|
| `/` | `views.home` | Redirects to `/tasks/` |
| `/tasks/` | `views.task_list` | Displays task list with search & filter |
| `/tasks/new/` | `views.task_create` | Form to create a new task |
| `/tasks/<int:id>/edit/` | `views.task_update` | Form to edit an existing task |
| `/tasks/<int:id>/delete/` | `views.task_delete` | Confirmation page to delete a task |
| `/admin/` | `admin.site.urls` | Django admin dashboard |

---

## What I Learned in Week 2

1. **Django Models & Field Types**: How to define database schemas in Python using `models.CharField`, `TextField`, `DateField`, `BooleanField`, `ImageField`, and `DateTimeField`.
2. **Migrations Workflow**: Generating migration files with `python manage.py makemigrations` and executing them against the database with `python manage.py migrate`.
3. **Django ORM**: Querying the database without raw SQL using methods like `.create()`, `.all()`, `.filter()`, `.get()`, `.save()`, and `.delete()`.
4. **Django Admin Customization**: Enhancing the admin interface with `list_display`, `list_filter`, and `search_fields` using the `@admin.register` decorator.
5. **ModelForms & Custom Validation**: Binding forms directly to models using `forms.ModelForm`, defining widgets with Bootstrap classes, and adding custom field validation via `clean_title()`.
6. **CRUD Functionality**: Implementing clean function-based views for Create, Read, Update, and Delete actions with appropriate HTTP methods (GET/POST) and redirects.
7. **Media Files Handling**: Configuring `MEDIA_URL` and `MEDIA_ROOT` in `settings.py` and serving uploaded images in development mode with `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`.
8. **Bootstrap 5 & UI Design**: Creating responsive templates with template inheritance (`base.html`), badges for priority/status, formatted tables, and responsive forms.

---

## Screenshots

- **Task List View**: `screenshots/list.png`
- **Create Task Form**: `screenshots/create.png`
- **Edit Task Form**: `screenshots/edit.png`
- **Delete Confirmation**: `screenshots/delete.png`
- **Admin Panel**: `screenshots/admin.png`
- **Validation Error**: `screenshots/validation.png`
- **Mobile Task List**: `screenshots/mobile.png`

---

Built during the Jamwah Studios Django Remote Internship, instructor: Jamshed Ali.
