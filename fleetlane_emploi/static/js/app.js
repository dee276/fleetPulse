async function loadSummary() {
  const loading = document.getElementById("summary-loading");
  const content = document.getElementById("summary-content");
  const error = document.getElementById("summary-error");

  // Si on n'est pas sur la home (ou si le widget n'existe pas), on sort
  if (!loading || !content || !error) return;

  loading.style.display = "block";
  content.style.display = "none";
  error.style.display = "none";

  try {
    const res = await fetch("/api/summary");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);

    const data = await res.json();

    document.getElementById("s-vehicles").textContent = data.vehicle_count;
    document.getElementById("s-trips").textContent = data.trip_count;
    document.getElementById("s-km").textContent = data.total_km.toFixed(2);
    document.getElementById("s-fuel").textContent = data.total_fuel.toFixed(2);
    document.getElementById("s-cpk").textContent = data.cost_per_km.toFixed(3);

    loading.style.display = "none";
    content.style.display = "block";
  } catch (e) {
    loading.style.display = "none";
    error.textContent = `Failed to load summary: ${e.message}`;
    error.style.display = "block";
  }
}

document.addEventListener("DOMContentLoaded", () => {
  loadSummary();

  const btn = document.getElementById("refresh-summary");
  if (btn) btn.addEventListener("click", loadSummary);
});

let distanceChartInstance = null;

async function loadDistanceChart() {
  const canvas = document.getElementById("distanceChart");
  const errorEl = document.getElementById("distanceChartError");

  // Si on n'est pas sur la home (pas de canvas), on sort
  if (!canvas) return;

  try {
    const res = await fetch("/api/vehicle-distance");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);

    const data = await res.json();

    const labels = data.map(d => d.plate);
    const values = data.map(d => d.total_km);

    // Détruire l'ancien chart si reload
    if (distanceChartInstance) {
      distanceChartInstance.destroy();
    }

    distanceChartInstance = new Chart(canvas, {
      type: "bar",
      data: {
        labels,
        datasets: [{
          label: "Total Distance (km)",
          data: values,
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { display: true }
        },
        scales: {
          y: {
            beginAtZero: true,
            title: { display: true, text: "km" }
          }
        }
      }
    });

    if (errorEl) errorEl.style.display = "none";
  } catch (e) {
    if (errorEl) {
      errorEl.textContent = `Failed to load chart: ${e.message}`;
      errorEl.style.display = "block";
    }
    console.error(e);
  }
}

document.addEventListener("DOMContentLoaded", () => {
  loadDistanceChart();
});

