# SupaBase Books API

Minimal FastAPI project using Supabase as the data backend.

Setup
1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill in `SUPABASE_URL` and `SUPABASE_KEY`.

Run

```bash
uvicorn main:app --reload
```

Endpoints
- `GET /` - health
- `POST /auth/register` - register user
- `POST /auth/login` - login
- CRUD routes under `/books`
