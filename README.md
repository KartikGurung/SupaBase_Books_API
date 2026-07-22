# SupaBase Books API

Minimal FastAPI project using Supabase as the data backend.

## Overview
This project provides a small REST API for managing books and user authentication. It is built with FastAPI and uses Supabase for persistence and authentication-related data access.

## Features
- User registration and login endpoints
- Protected book CRUD routes
- FastAPI application structure with routers and dependency injection
- Environment-based configuration for Supabase credentials

## Setup
1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables:

Create a `.env` file and add your Supabase URL and key values if the project requires them.

## Run the API
Start the development server with:

```bash
uvicorn main:app --reload
```

## Endpoints
- `GET /` - health check
- `POST /auth/register` - register a new user
- `POST /auth/login` - login a user
- CRUD routes under `/books`

## Project Structure
- `main.py` - application entry point
- `routers/` - API route definitions
- `models/` - Pydantic models
- `database.py` - database connection setup
- `dependencies.py` - shared dependencies
- `security.py` - authentication helpers
