# GramSetu Sahayak  -  AI-Powered Multilingual Digital Literacy Assistant for Rural Communities

> **Live Prototype Demo:** **[Launch GramSetu Sahayak](https://gramsetu-sahayak.vercel.app)**  
> *(Note: Hosted on a free cloud instance—please allow ~30–50 seconds on the very first request for the backend server to wake up.)*

**III B.Tech I Semester — Community Service Project (Batch B5)**  
**Guide:** G. Sirisha | **Team:**  K. Harika (`24BQ1A1288`), M. Manogna (`24BQ1A12A5`), M. Anjura (`24BQ1A12A6`), Md. Fathima (`24BQ1A12B4`)

---


III B.Tech Community Service Project prototype (**GramSetu Sahayak**) — a mobile-first, multilingual (**English**, **తెలుగు**, **हिंदी**) digital literacy assistant, safe practice sandbox, and cyber-fraud detector built for first-time smartphone users.

---

## Key Features
1. **Multilingual AI Assistant (`Ask` Tab):**
   - Instant language switcher (`English`, `తెలుగు`, `हिंदी`) across UI and responses.
   - Browser Web Speech API voice input & audio read-aloud with graceful fallback.
   - Quick-tap starter question chips.
   - Live `GEMINI_API_KEY` support + automatic **Smart Offline Fallback** mode.
2. **Step-by-Step Guided Walkthroughs (`Learn` Tab):**
   - Numbered, checkable steps with safety tips for **UPI Digital Payments**, **Aadhaar-Linked Services**, **DigiLocker Access**, and **Government Welfare Portals**.
3. **Safe Practice Sandbox (`Practice` Tab):**
   - Prominent **SAFE PRACTICE MODE — NO REAL MONEY OR REAL IDs USED** banner.
   - Mock UPI Payment Simulator (verify dummy ID `shopkeeper@okaxis`, test amount, and spot the fake "Enter PIN to receive cashback" trap).
   - Mock Welfare Form Sandbox with pre-filled dummy citizen data and instant validation.
4. **Cyber Fraud & Scam Detector (`Safety Check` Tab):**
   - Analyzes suspicious SMS, WhatsApp forwards, or payment prompts via `POST /api/scam-check`.
   - Includes 4 one-click test cases (Fake KYC OTP SMS, Fake Cashback UPI Request, Phishing Welfare Link, Genuine Bank Alert) and India's Cyber Crime Helpline **1930**.
5. **Progress & Community Feedback Tracker:**
   - Persists completed walkthrough steps, sandbox wins, scam checks, and 1-click helpfulness ratings in SQLite via a swappable repository interface (`backend/repositories/base.py`) designed to transition cleanly to MongoDB or MySQL.

---

## Quick Start

### 1. Backend (Python + Flask + SQLite)
Open a terminal in `backend/`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

- Runs on `http://127.0.0.1:5000`
- Automatically creates `backend/data/literacy.db` and seeds all multilingual walkthroughs on startup.
- **Optional Gemini AI key:** Copy `backend/.env.example` to `backend/.env` and set `GEMINI_API_KEY=your_key_here`. Without a key, the app runs in **Smart Offline Mode** automatically.

### 2. Frontend (React + Vite)
Open a second terminal in `frontend/`:

```powershell
npm install
npm run dev
```

- Runs on `http://127.0.0.1:5173`

---

## REST API Endpoints
- `GET /api/health`
- `GET /api/assistant/starters?lang=en|te|hi`
- `POST /api/assistant/ask`
- `GET /api/walkthroughs?lang=en|te|hi&session_id=...`
- `POST /api/progress/step`
- `POST /api/sandbox/upi-check`
- `POST /api/sandbox/welfare-submit`
- `GET /api/scam-samples?lang=en|te|hi`
- `POST /api/scam-check`
- `GET /api/progress/summary?session_id=...`
- `POST /api/feedback`


---

## Production Deployment

### Backend (Render / Railway / Cloud Linux Host)
- **Root Directory:** `backend`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn --bind 0.0.0.0:$PORT app:app` (also defined in `backend/Procfile`)
- **Environment Variables:**
  - `PORT`: Provided automatically by the hosting platform (defaults to `5000` locally).
  - `CORS_ORIGINS`: Optional comma-separated allowed frontend URLs (defaults to `*`, allowing both localhost and deployed frontend origins).
  - `GEMINI_API_KEY`: Optional; if omitted, the app runs automatically in Smart Offline Mode.
  - `SQLITE_PATH`: Defaults to `data/literacy.db` inside `backend/`; schema creation and multilingual seeding happen automatically on startup with no manual DB setup required.

### Frontend (Vercel / Netlify / Cloudflare Pages)
- **Root Directory:** `frontend`
- **Build Command:** `npm run build`
- **Output Directory:** `dist`
- **Environment Variable:**
  - `VITE_API_URL`: Your deployed backend URL (e.g., `https://your-backend-service.onrender.com`). Defaults to `http://localhost:5000` during local development.
