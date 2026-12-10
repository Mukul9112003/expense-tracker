# ExpenseFlow – Personal Expense Tracker

A full-stack personal expense tracking application built using React, FastAPI, and MySQL.

## Features

- User registration and login
- JWT-based authentication
- User-specific expense and category management
- Create and manage expense categories
- Add expenses with amount, category, date, and optional notes
- View recent transactions
- Calculate total spending
- Delete expenses
- Secure user data isolation

## Technology Stack

**Frontend**
- React
- Vite
- Axios
- React Router
- CSS

**Backend**
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication

**Database and Infrastructure**
- MySQL 8.4
- Docker Compose

## Project Structure

```text
expense-tracker/
├── backend/
│   ├── app/
│   ├── tests/
│   └── requirements.txt
├── frontend/
├── infrastructure/
├── compose.yaml
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

- Python
- Node.js and npm
- Docker Desktop
- Git

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd expense-tracker
```

### 2. Configure environment variables

Copy `.env.example` to `.env` and configure the required database credentials and JWT secret.

Never commit your actual `.env` file.

### 3. Start MySQL

```bash
docker compose up -d
```

### 4. Set up the backend

```bash
cd backend
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Initialize database tables:

```bash
python -m app.db.init_db
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

### 5. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the frontend:

http://localhost:5173

## Authentication and Data Security

- Passwords are stored as secure password hashes.
- JWT tokens authenticate protected API requests.
- Each user can access only their own expenses and categories.
- Database relationships enforce ownership between users, categories, and expenses.

## Future Improvements

Additional features may be introduced in future versions.

## Author

Developed as a full-stack personal expense tracker project.