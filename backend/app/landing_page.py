"""Custom HTML landing and live status console for the OMNIS-X FastAPI backend."""

BACKEND_LANDING_HTML = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>OMNIS-X — FastAPI Backend Interface</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Manrope:wght@700;800&display=swap"
      rel="stylesheet"
    />
    <style>
      :root {
        --bg: #f4f7fc;
        --card: rgba(255, 255, 255, 0.94);
        --text: #0f172a;
        --muted: #64748b;
        --border: #e2e8f0;
        --blue: #2563eb;
        --cyan: #06b6d4;
        --purple: #7c3aed;
        --green: #10b981;
      }
      * { box-sizing: border-box; }
      body {
        margin: 0;
        font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        color: var(--text);
        background:
          radial-gradient(circle at 12% 10%, rgba(37, 99, 235, 0.12), transparent 38%),
          radial-gradient(circle at 88% 15%, rgba(6, 182, 212, 0.12), transparent 36%),
          var(--bg);
        min-height: 100vh;
      }
      .wrap {
        max-width: 1120px;
        margin: 0 auto;
        padding: 28px 20px 44px;
      }
      .topbar {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 14px;
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 16px 20px;
        box-shadow: 0 8px 28px -8px rgba(15, 23, 42, 0.08);
      }
      .brand {
        display: flex;
        align-items: center;
        gap: 12px;
      }
      .logo {
        width: 42px;
        height: 42px;
        border-radius: 12px;
        display: grid;
        place-items: center;
        color: #fff;
        font-family: "Manrope", sans-serif;
        font-weight: 800;
        background: linear-gradient(135deg, var(--blue), var(--purple));
        box-shadow: 0 6px 16px -4px rgba(37, 99, 235, 0.45);
      }
      .brand h1 {
        margin: 0;
        font-family: "Manrope", sans-serif;
        font-size: 18px;
        font-weight: 800;
        letter-spacing: -0.02em;
      }
      .brand p {
        margin: 2px 0 0;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: var(--blue);
      }
      .actions {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 10px;
      }
      .pill {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        border-radius: 999px;
        padding: 6px 12px;
        font-size: 12px;
        font-weight: 600;
        border: 1px solid #a7f3d0;
        background: #ecfdf5;
        color: #047857;
      }
      .dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: var(--green);
        animation: pulse 1.8s infinite;
      }
      @keyframes pulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.5; transform: scale(0.85); }
      }
      .btn {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        border-radius: 11px;
        padding: 8px 14px;
        font-size: 12.5px;
        font-weight: 600;
        text-decoration: none;
        border: 1px solid var(--border);
        background: #fff;
        color: var(--text);
        cursor: pointer;
        transition: all 0.15s ease;
      }
      .btn:hover { border-color: #93c5fd; background: #f8fafc; }
      .btn-primary {
        border: none;
        color: #fff;
        background: linear-gradient(90deg, var(--blue), #0ea5e9, var(--cyan));
        box-shadow: 0 6px 16px -4px rgba(37, 99, 235, 0.35);
      }
      .btn-primary:hover { opacity: 0.94; background: linear-gradient(90deg, var(--blue), #0ea5e9, var(--cyan)); }
      .hero {
        margin-top: 20px;
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 24px;
        box-shadow: 0 10px 30px -10px rgba(15, 23, 42, 0.06);
      }
      .hero-title {
        margin: 0;
        font-family: "Manrope", sans-serif;
        font-size: clamp(24px, 3vw, 32px);
        font-weight: 800;
        letter-spacing: -0.02em;
      }
      .hero-title span {
        background: linear-gradient(90deg, var(--blue), var(--cyan));
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
      }
      .hero-sub {
        margin: 8px 0 0;
        color: var(--muted);
        font-size: 14px;
        max-width: 720px;
        line-height: 1.55;
      }
      .kpis {
        margin-top: 20px;
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
        gap: 12px;
      }
      .kpi {
        background: #f8fafc;
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 14px 16px;
      }
      .kpi label {
        display: block;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: var(--muted);
      }
      .kpi strong {
        display: block;
        margin-top: 6px;
        font-family: "Manrope", sans-serif;
        font-size: 20px;
        font-weight: 800;
      }
      .kpi small {
        display: block;
        margin-top: 3px;
        font-size: 11.5px;
        color: var(--muted);
      }
      .grid {
        margin-top: 20px;
        display: grid;
        grid-template-columns: 1.15fr 0.85fr;
        gap: 18px;
      }
      @media (max-width: 900px) {
        .grid { grid-template-columns: 1fr; }
      }
      .card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0 8px 24px -10px rgba(15, 23, 42, 0.05);
      }
      .card h2 {
        margin: 0 0 4px;
        font-family: "Manrope", sans-serif;
        font-size: 16px;
        font-weight: 800;
      }
      .card .desc {
        margin: 0 0 14px;
        font-size: 12.5px;
        color: var(--muted);
      }
      .endpoint-list {
        display: flex;
        flex-direction: column;
        gap: 8px;
      }
      .endpoint {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
        padding: 10px 12px;
        border: 1px solid var(--border);
        border-radius: 12px;
        background: #f8fafc;
      }
      .ep-left {
        display: flex;
        align-items: center;
        gap: 10px;
        min-width: 0;
      }
      .method {
        font-family: "JetBrains Mono", monospace;
        font-size: 10.5px;
        font-weight: 700;
        padding: 3px 7px;
        border-radius: 6px;
        background: #dbeafe;
        color: #1d4ed8;
      }
      .method.post { background: #ede9fe; color: #6d28d9; }
      .method.ws { background: #cffafe; color: #0e7490; }
      .path {
        font-family: "JetBrains Mono", monospace;
        font-size: 12px;
        font-weight: 600;
        color: var(--text);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }
      .ep-note {
        font-size: 11px;
        color: var(--muted);
      }
      .console {
        margin-top: 12px;
        border-radius: 14px;
        background: #0f172a;
        color: #e2e8f0;
        padding: 14px;
        font-family: "JetBrains Mono", monospace;
        font-size: 11.5px;
        line-height: 1.5;
        max-height: 360px;
        overflow: auto;
        white-space: pre-wrap;
        word-break: break-word;
      }
      .engine-item {
        padding: 10px 12px;
        border-radius: 12px;
        border: 1px solid var(--border);
        background: #f8fafc;
        margin-bottom: 8px;
      }
      .engine-item strong { font-size: 12.5px; display: block; }
      .engine-item span { font-size: 11.5px; color: var(--muted); }
    </style>
  </head>
  <body>
    <div class="wrap">
      <header class="topbar">
        <div class="brand">
          <div class="logo">OX</div>
          <div>
            <h1>OMNIS-X Backend</h1>
            <p>FastAPI Resilience Core v1.0.0</p>
          </div>
        </div>
        <div class="actions">
          <span id="status-pill" class="pill"><span class="dot"></span><span id="status-text">Checking Engine...</span></span>
          <a class="btn btn-primary" href="/docs">Open Swagger UI</a>
          <a class="btn" href="/redoc">ReDoc</a>
          <a class="btn" href="/api/system/status">System JSON</a>
        </div>
      </header>

      <section class="hero">
        <h2 class="hero-title">Autonomous Campus <span>Backend Command Interface</span></h2>
        <p class="hero-sub">
          Predict. Prevent. Recover. Live FastAPI service powering the NetworkX dependency graph, deterministic
          cascading failure simulator, Google OR-Tools CP-SAT recovery optimizer, RBAC auth gateway, and WebSocket sync.
        </p>
        <div class="kpis">
          <div class="kpi">
            <label>Data Mode</label>
            <strong id="kpi-mode">FastAPI Twin</strong>
            <small id="kpi-students">Loading student count...</small>
          </div>
          <div class="kpi">
            <label>Health Index</label>
            <strong id="kpi-health">-- / 100</strong>
            <small id="kpi-conflicts">Checking conflicts...</small>
          </div>
          <div class="kpi">
            <label>Realtime Sync</label>
            <strong id="kpi-ws">WebSocket</strong>
            <small>/api/ws + REST fallback</small>
          </div>
          <div class="kpi">
            <label>Intelligence Engines</label>
            <strong id="kpi-engines">5 Active</strong>
            <small>NetworkX · OR-Tools · Rules</small>
          </div>
        </div>
      </section>

      <div class="grid">
        <section class="card">
          <h2>Live API Console</h2>
          <p class="desc">Click any GET endpoint to inspect the live FastAPI response directly from this interface.</p>
          <div class="endpoint-list">
            <div class="endpoint">
              <div class="ep-left"><span class="method">GET</span><span class="path">/api/system/status</span></div>
              <button class="btn" onclick="probe('/api/system/status')">Test</button>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method">GET</span><span class="path">/api/dashboard</span></div>
              <button class="btn" onclick="probe('/api/dashboard')">Test</button>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method">GET</span><span class="path">/api/simulations/compatibility</span></div>
              <button class="btn" onclick="probe('/api/simulations/compatibility')">Test</button>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method">GET</span><span class="path">/api/conflicts</span></div>
              <button class="btn" onclick="probe('/api/conflicts')">Test</button>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method">GET</span><span class="path">/api/risk-analysis</span></div>
              <button class="btn" onclick="probe('/api/risk-analysis')">Test</button>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method">GET</span><span class="path">/api/campus</span></div>
              <button class="btn" onclick="probe('/api/campus')">Test</button>
            </div>
          </div>
          <pre id="console" class="console">Loading /api/system/status...</pre>
        </section>

        <section class="card">
          <h2>Active Engines & Core Endpoints</h2>
          <p class="desc">Protected RBAC & optimization endpoints available for the frontend.</p>
          <div id="engines-box"></div>
          <div class="endpoint-list" style="margin-top: 12px;">
            <div class="endpoint">
              <div class="ep-left"><span class="method post">POST</span><span class="path">/api/auth/login</span></div>
              <span class="ep-note">RBAC Login</span>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method post">POST</span><span class="path">/api/auth/firebase</span></div>
              <span class="ep-note">Firebase Bridge</span>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method post">POST</span><span class="path">/api/simulations</span></div>
              <span class="ep-note">Cascade Engine</span>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method post">POST</span><span class="path">/api/recovery/optimize</span></div>
              <span class="ep-note">CP-SAT Solver</span>
            </div>
            <div class="endpoint">
              <div class="ep-left"><span class="method ws">WS</span><span class="path">/api/ws</span></div>
              <span class="ep-note">Live Sync</span>
            </div>
          </div>
        </section>
      </div>
    </div>

    <script>
      async function probe(path) {
        const out = document.getElementById("console");
        out.textContent = `GET ${path} ...`;
        try {
          const res = await fetch(path);
          const data = await res.json();
          out.textContent = JSON.stringify(data, null, 2);
        } catch (err) {
          out.textContent = `Request failed: ${err}`;
        }
      }

      async function hydrate() {
        try {
          const [statusRes, dashRes] = await Promise.all([
            fetch("/api/system/status"),
            fetch("/api/dashboard"),
          ]);
          const status = await statusRes.json();
          const dash = await dashRes.json();

          document.getElementById("status-text").textContent =
            status.status === "online" ? "Core Engine Online" : "Offline";
          document.getElementById("kpi-mode").textContent =
            status.database?.backend_framework || "FastAPI";
          document.getElementById("kpi-students").textContent =
            `${status.database?.student_records_loaded ?? 0} CSV students loaded`;
          document.getElementById("kpi-health").textContent =
            `${dash.kpis?.institutional_health_index ?? "--"} / 100`;
          document.getElementById("kpi-conflicts").textContent =
            `${dash.kpis?.active_conflicts ?? 0} active conflicts · ${dash.spof_count ?? 0} SPOFs`;

          const engines = status.engines || {};
          document.getElementById("kpi-engines").textContent = `${Object.keys(engines).length} Active`;
          const box = document.getElementById("engines-box");
          box.innerHTML = Object.entries(engines)
            .map(
              ([k, v]) =>
                `<div class="engine-item"><strong>${k.replace(/_/g, " ").toUpperCase()}</strong><span>${v}</span></div>`
            )
            .join("");

          document.getElementById("console").textContent = JSON.stringify(status, null, 2);
        } catch (err) {
          document.getElementById("status-text").textContent = "Backend Error";
          document.getElementById("console").textContent = String(err);
        }
      }

      hydrate();
    </script>
  </body>
</html>
"""
