# C-Guard API

C-Guard is a spam and phishing detection API built with **FastAPI**. It includes user authentication, history tracking, and a foundation for integrating machine learning models for detection.

## Features
- **User Authentication**: Register/Login with JWT-based security.
- **Spam Detection**: A system for identifying potentially malicious links or text.
- **History Tracking**: Keep a log of detections and their outcomes.
- **Rate Limiting**: Protect endpoints from abuse.
- **Database Support**: Built-in support for PostgreSQL (or any SQLAlchemy-compatible DBMS).

## Project Structure
- `app/main.py`: Entry point of the FastAPI application.
- `app/routes/`: Contains endpoint definitions for auth, spam detection, etc.
- `app/services/`: Business logic layer.
- `app/models.py`: Database schema definitions (SQLAlchemy models).
- `app/schemas.py`: Pydantic models for request/response validation.
- `app/database.py`: Database connection and session management.

## Setup Instructions

### 1. Prerequisite
Ensure you have Python 3.9+ and a database (like PostgreSQL) installed.

### 2. Configure Environment
1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` and provide your actual database credentials and a secure `SECRET_KEY`.

### 3. Install Dependencies
It's recommended to use a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Database Migrations
On the first run, the app will automatically create the necessary tables if they don't exist.

### 5. Running the Application
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`. You can access the interactive Swagger documentation at `http://localhost:8000/docs`.

## Git Upload Instructions
To upload this project to your repository:
1. Initialize Git: `git init`
2. Add all files: `git add .` (the `.gitignore` will skip the sensitive `.env` and `venv`)
3. Commit: `git commit -m "Initial commit"`
4. Add remote: `git remote add origin https://github.com/your-username/your-repo.git`
5. Push: `git push -u origin main`
