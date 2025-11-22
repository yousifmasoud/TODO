# Django TODO Application

A fully functional TODO application built with Django.

## Features

- ✅ Create, edit, and delete TODOs
- 📅 Assign due dates to TODOs
- ✓ Mark TODOs as resolved/unresolved
- 🎨 Clean Bootstrap UI
- ⏰ Overdue date highlighting

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install django
   ```

2. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

3. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

4. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

5. **Access the application:**
   - Main TODO list: http://localhost:8000/
   - Admin interface: http://localhost:8000/admin/

## Usage

- **View TODOs**: Visit the homepage to see all your TODOs
- **Create TODO**: Click "New TODO" button
- **Edit TODO**: Click "Edit" on any TODO card
- **Delete TODO**: Click "Delete" and confirm
- **Toggle Resolved**: Check/uncheck the checkbox on each TODO card
- **Due Dates**: Overdue TODOs are highlighted in red

## Project Structure

```
ai_dev_tools/
├── manage.py
├── todo_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── todos/
    ├── models.py          # Todo model definition
    ├── views.py           # View functions
    ├── forms.py           # TodoForm for create/edit
    ├── urls.py            # URL routing
    ├── admin.py           # Admin configuration
    └── templates/todos/   # HTML templates
        ├── base.html
        ├── todo_list.html
        ├── todo_form.html
        └── todo_confirm_delete.html
```

This is a part of ai-dev-tools-zoomcamp*