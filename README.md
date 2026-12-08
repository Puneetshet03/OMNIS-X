# OMNIS-X — Intelligent 3D Institutional Digital Twin (Project A01)

**Tagline:** *Predict. Prevent. Recover.*

OMNIS-X is a constraint-based institutional digital twin for engineering campuses. Instead of acting as a traditional ERP, it models interconnected academic, infrastructure, examination, hostel, transportation, placement, and event dependencies using **NetworkX**, detects operational conflicts, simulates deterministic cascading failures, and generates mathematically feasible recovery plans via **Google OR-Tools CP-SAT**, rendered in a **Premium Modern Light-Theme 3D Command Centre**.

## Key Capabilities

- **Authoritative 200-Student CSV Integration**: Validates and preserves all 200 records, 18 columns, unique IDs/USNs, and exact SQL `NULL` semantics (`50` missing CGPAs, `135` missing hostel rooms, `65` missing bus routes) from `data/omnis_x_200_students(1).csv` and `backend/app/data/omnis_x_200_students(1).csv`.
- **FastAPI Backend & WebSocket Real-Time Sync**: In-memory digital twin engine backed by FastAPI REST endpoints (`/api/*`), live WebSocket event synchronization (`/api/ws`), custom Backend Command Interface (`/`), and role-based access control (`Admin`, `Operator` / `Coordinator`, `Viewer`) with local credentials and Firebase Auth support.
- **Interactive 3D Campus (React Three Fiber + Three.js)**: Bright architectural 3D campus synchronized with institutional resource IDs, operational status colors, animated dependency corridors, and automatic 2D WebGL fallback.
- **NetworkX Dependency Graph & Risk Radar**: Models mandatory operational dependencies vs. advisory mentor links, computes betweenness centrality, and detects Single Points of Failure (SPOFs).
- **Deterministic Cascading Failure Simulation Lab**: Event-driven time-ordered propagation across incident types with resource compatibility validation, playback controls, failure replay timeline, and deduplicated student impact analysis.
- **Google OR-Tools CP-SAT Recovery Optimizer**: Solves Plan A (Min Academic Disruption), Plan B (Min Cost), and Plan C (Fastest Recovery) under hard constraints, reporting `OPTIMAL`, `FEASIBLE`, or `INFEASIBLE` honestly.
- **Operation Zero Failure**: One-click demonstration simulating an institutional disruption cascading across dependent resources and synthesizing recovery plans.

## Quick Start (Windows PowerShell)

### 1. Backend (FastAPI)

```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

*(If Windows raises `[WinError 10013]` on port `8000`, run with `--port 8001` and set `$env:API_PROXY_TARGET="http://127.0.0.1:8001"` in the frontend terminal.)*

### 2. Frontend (React + Vite)

```powershell
cd frontend
npm run dev
```

Or use the helper scripts in `scripts\`:

```bat
scripts\setup.bat
scripts\start.bat
```

## Access URLs

- **Frontend Command Center:** `http://localhost:5173/` (LAN devices can also use Vite's `Network` URL via Vite's `/api` proxy)
- **Phone Access:** `phone:http://10.197.209.116:5173/`
- **Backend Command Interface:** `http://127.0.0.1:8000/`
- **FastAPI Swagger Docs:** `http://127.0.0.1:8000/docs`

## Testing & Verification

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest app\tests\test_omnis_x.py -v
```

```powershell
cd frontend
npm run build
```
