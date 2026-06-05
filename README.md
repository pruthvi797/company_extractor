# 🏢 Company Info Extractor

Extracts **company name, address, phone number, and email** from any company website URL.

Built with **FastAPI** (backend) + **Streamlit** (frontend) + **SQLite** (database).

---

## 📁 Project Structure

```
company_extractor/
│
├── main.py                    # FastAPI app entry point
├── requirements.txt
├── .env.example               # Copy to .env and configure
│
├── config/
│   └── settings.py            # All app settings (reads from .env)
│
├── backend/
│   ├── core/
│   │   ├── extractor.py       # Orchestration pipeline
│   │   ├── fetcher.py         # HTTP fetching + contact page discovery
│   │   └── parser.py          # Extraction logic (JSON-LD, footer, regex)
│   │
│   ├── routes/
│   │   ├── extract.py         # POST /api/extract/
│   │   └── history.py         # GET/DELETE /api/history/
│   │
│   └── database/
│       ├── db.py              # SQLAlchemy engine + session
│       ├── models.py          # Extraction ORM model
│       └── crud.py            # DB operations (save, list, delete)
│
└── frontend/
    └── app.py                 # Streamlit UI (calls backend API)
```

---

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env if needed (defaults work out of the box)
```

### 3. Start the backend (Terminal 1)
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Start the frontend (Terminal 2)
```bash
streamlit run frontend/app.py
```

### 5. Open the app
- **Streamlit UI** → http://localhost:8501
- **API docs**     → http://localhost:8000/docs

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/extract/` | Extract info from a URL |
| GET  | `/api/history/` | List past extractions |
| GET  | `/api/history/{id}` | Get a single record |
| DELETE | `/api/history/{id}` | Delete a record |

### Example request
```bash
curl -X POST http://localhost:8000/api/extract/ \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.infosys.com"}'
```

### Example response
```json
{
  "id": 1,
  "url": "https://www.infosys.com",
  "company_name": "Infosys",
  "address": "Electronics City, Hosur Road, Bangalore 560100",
  "contact_number": "+91-80-28520261",
  "email_id": "askus@infosys.com",
  "status": "success",
  "created_at": "2026-06-03 10:00:00"
}
```

---

## 🧠 How Extraction Works

1. **JSON-LD** — schema.org structured data (most accurate)
2. **Footer scan** — 13 CSS selectors targeting footer regions
3. **Full-page fallback** — mailto/tel links + regex patterns
4. **Contact page discovery** — auto-follows `/contact` or `/about` if fields are missing
