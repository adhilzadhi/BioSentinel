const API = "http://127.0.0.1:5000";

async function refreshSummary() {
  try {
    const response = await fetch(`${API}/api/summary`);
    if (!response.ok) throw new Error("API unavailable");
    const data = await response.json();
    document.getElementById("eventCount").textContent = data.events;
  } catch (_) {
    document.getElementById("eventCount").textContent = "—";
  }
}

document.getElementById("checkApi").addEventListener("click", async () => {
  const output = document.getElementById("apiMessage");
  output.textContent = "Checking local backend...";
  try {
    const response = await fetch(`${API}/api/health`);
    if (!response.ok) throw new Error("API unavailable");
    const data = await response.json();
    output.textContent = `Connected: ${data.project} (${data.mode})`;
  } catch (_) {
    output.textContent = "Backend not reachable. Start it with: python backend/app.py";
  }
});
refreshSummary();
