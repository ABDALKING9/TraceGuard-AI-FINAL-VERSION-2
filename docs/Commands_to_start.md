Based on the README, here are all the exact commands to start the app:

### Backend (Terminal 1)
```bash
# From project root
python -m venv .venv
.venv\Scripts\Activate.ps1          # Windows PowerShell
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```
- Backend runs at: **http://127.0.0.1:8000**
- Swagger docs: **http://127.0.0.1:8000/docs**

### Seed demo data (Terminal 2, after backend starts)
```bash
python -m backend.app.seed
```

### Frontend (Terminal 3)
```bash
cd frontend
npm install
npm run dev
```
- Opens the URL printed by Vite (typically http://localhost:5173)

### Login credentials
```
email:    demo@traceguard.local
password: Demo@123
```

### Summary of all commands in order:
1. `python -m venv .venv`
2. `.venv\Scripts\Activate.ps1`
3. `pip install -r backend/requirements.txt`
4. `uvicorn backend.app.main:app --reload`
5. (New terminal) `python -m backend.app.seed`
6. (New terminal) `cd frontend && npm install && npm run dev`