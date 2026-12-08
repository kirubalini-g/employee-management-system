# Employee Management System

A web application built with Python and Django to manage employee records. Users log in securely and can add, view, search, update and delete employee details.

## Live Demo
🔗 [View the live app](PASTE-YOUR-LIVE-LINK-HERE)

## Screenshots

| Create Employee | Read (Employee List) |
|-----------------|----------------------|
| ![Create](screenshots/create.png) | ![Read](screenshots/read.png) |

| Update Employee | View / Search |
|-----------------|---------------|
| ![Update](screenshots/update.png) | ![View](screenshots/view.png) |

## Features
- Secure login authentication
- Add, view, update and delete employee records (CRUD)
- Search employees
- Responsive frontend using HTML and CSS

## Tech Stack
- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, CSS

## Installation
1. Clone the repo
   ```bash
   git clone https://github.com/kirubalini-g/employee-management-system.git
   cd employee-management-system
   ```
2. Create a virtual environment and install dependencies
   ```bash
   python -m venv env
   env\Scripts\activate
   pip install -r requirements.txt
   ```
3. Go into the Django project folder
   ```bash
   cd employee_management
   ```
4. Set up the database and create a login user
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Run the app
   ```bash
   python manage.py runserver
   ```
6. Open `http://127.0.0.1:8000` and log in with the user you created

## Author
**Kirubalini G**
GitHub: [kirubalini-g](https://github.com/kirubalini-g) | Email: kirubalinig784@gmail.com