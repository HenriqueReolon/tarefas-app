# TarefasApp

A Django project for task management, built following best practices.

## Setup

1. Create a virtual environment:
   ```
   python -m venv venv
   ```

2. Activate the virtual environment:
   ```
   # Windows PowerShell
   .\venv\Scripts\Activate.ps1
   
   # Windows Command Prompt
   venv\Scripts\activate.bat
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Copy environment variables:
   ```
   copy .env.example .env
   ```
   Then edit `.env` with your configuration.

5. Run migrations:
   ```
   python manage.py migrate
   ```

6. Start the development server:
   ```
   python manage.py runserver
   ```

## Project Structure

```
tarefas-app/
├── venv/                 # Virtual environment
├── tarefasapp/          # Main project directory
│   ├── settings.py      # Project settings
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py          # WSGI configuration
├── main/                # Main application
│   ├── views.py         # View functions
│   ├── urls.py          # App URL configuration
│   └── models.py        # Data models
├── templates/           # HTML templates
│   └── main/
│       └── home.html
├── .env                 # Environment variables
├── manage.py           # Django management script
└── requirements.txt    # Python dependencies
```

## Features

- Environment-based configuration
- Responsive HTML templates
- Clean project structure
- SQLite database (development)

## Development

To create a new app:
```
python manage.py startapp <app_name>
```

To create and apply migrations:
```
python manage.py makemigrations
python manage.py migrate
```

To create a superuser:
```
python manage.py createsuperuser
```