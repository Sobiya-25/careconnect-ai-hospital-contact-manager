
# CareConnect AI – Smart Hospital Contact Manager

An AI-powered healthcare contact management application developed using Python Flask, PostgreSQL, SQLAlchemy, and Google Gemini AI.

**Assessment:** Gokul Infocare – AI Growth & Automation Associate, Task 1  
**Developer:** Sobiya M

## Project Overview

CareConnect AI helps manage healthcare contact directory information, including hospitals, doctors, clinics, and healthcare providers.

The application includes contact management, duplicate detection, AI-assisted classification, administrative email drafting, user authentication APIs, and Swagger documentation.

## Features

- Add, view, edit, and delete healthcare contacts
- Search and filter contacts
- Dashboard statistics
- Duplicate detection
- Department-based search
- PostgreSQL database integration
- User authentication using Flask-Login
- REST authentication APIs
- Swagger/OpenAPI documentation
- AI Smart Contact Classification
- AI Administrative Email Draft Generation
- Responsive interface

## Technologies

### Backend
- Python
- Flask
- Flask-SQLAlchemy
- PostgreSQL
- Flask-Login
- Flask-Smorest

### Frontend
- HTML
- CSS
- JavaScript
- Bootstrap

### AI Integration
- Google Gemini API

### Development Tools
- Git and GitHub
- VS Code
- Swagger UI
- PostgreSQL administration tools

## AI Features

### Smart Contact Classification

Google Gemini analyzes healthcare directory information and suggests:

- Contact type
- Department
- Explanation

AI suggestions are intended to assist directory management.

### AI Administrative Email Draft Generation

Gemini generates professional administrative email drafts based on a selected healthcare contact and communication purpose.

Generated messages are reviewed by users and are not sent automatically.

## REST API and Swagger

The project includes authentication APIs documented using Swagger/OpenAPI.

Swagger documentation is available locally at:

http://127.0.0.1:5000/docs/swagger

Authentication endpoints include:

- GET /api/auth/csrf
- POST /api/auth/register
- POST /api/auth/login

The APIs support session-based authentication and CSRF protection.

## Database

The updated application uses PostgreSQL with SQLAlchemy.

Database configuration is provided through environment variables.

The project includes Alembic migration files for database schema management.

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sobiya-25/careconnect-ai-hospital-contact-manager.git
cd careconnect-ai-hospital-contact-manager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project directory.

Example configuration:

```dotenv
FLASK_SECRET_KEY=replace_with_your_secure_secret
FLASK_DEBUG=0

DATABASE_URL=postgresql+psycopg://your_database_user:your_password@localhost:5432/your_database_name

GEMINI_API_KEY=your_own_gemini_api_key
GEMINI_MODEL=your_available_gemini_model
```

Use your own PostgreSQL credentials and Gemini API key.

Configure a dedicated local PostgreSQL database and user before running the application.

Apply the database migrations according to the project's existing Flask-Migrate configuration.

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Home:

http://127.0.0.1:5000/

Swagger documentation:

http://127.0.0.1:5000/docs/swagger

Protected dashboard and contact pages require authentication.

## Project Structure

```text
careconnect-ai-hospital-contact-manager/
│
├── app.py
├── models.py
├── api/
│   ├── __init__.py
│   └── auth_routes.py
├── migrations/
├── templates/
│   ├── home.html
│   ├── base.html
│   ├── dashboard.html
│   ├── contact_form.html
│   └── auth_pending.html
├── static/
│   ├── css/
│   └── js/
├── docs/
├── requirements.txt
├── README.md
└── .gitignore
```

## Prompt Engineering Documentation

See `docs/prompt_log.md` for development prompts, prompt improvements, challenges, and AI integration notes.

## Privacy and Security

- Intended for fictional or publicly listed healthcare directory information
- Not intended to store confidential patient medical records
- Database credentials are stored in environment variables
- Gemini API credentials are not included in source code
- Local `.env` files are excluded from Git
- Authentication APIs include CSRF protection
- Generated administrative emails require user review

## Application Screenshots

### 1. Dashboard

Overview of healthcare contacts and statistics.

![CareConnect AI Dashboard](screenshots/dashboard.png)

### 2. Hospital Contact Directory

View, search, and manage healthcare contacts.

![Hospital Contact Directory](screenshots/contacts.png)

### 3. Duplicate Detection

Identify potentially duplicate contacts.

![Duplicate Detection](screenshots/duplicates.png)

### 4. AI Smart Classification

Gemini suggests contact types and departments.

![Gemini AI Classification](screenshots/ai-classification.png)

### 5. AI Email Draft Generation

Gemini generates editable administrative email drafts.

![Gemini AI Email Draft](screenshots/ai-email.png)

## Development Status

The project was originally developed for Gokul Infocare Task 1 and subsequently enhanced with PostgreSQL integration, authentication APIs, and Swagger documentation.

## Developer

**Sobiya M**

GitHub: https://github.com/Sobiya-25

## Assessment

**Gokul Infocare – AI Growth & Automation Associate**

Task 1: AI Skills & Prompt Engineering Assessment
