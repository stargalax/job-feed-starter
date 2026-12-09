
const searchBtn = document.getElementById("search-btn");
const API_BASE = "https://job-feed-starter-hy3k.onrender.com";

const searchInput = document.getElementById("search-input");
const cityFilter = document.getElementById("city-filter");
const jobsTable = document.getElementById("jobs-table");
const message = document.getElementById("message");

const jobCount = document.getElementById("job-count");
const cityStat = document.getElementById("city-stat");

const apiStatus = document.getElementById("api-status");
const statusDot = document.getElementById("status-dot");

async function loadJobs() {
    message.textContent = "Loading jobs...";
    message.className = "message";
    jobsTable.replaceChildren();

    const city = cityFilter.value;
    const query = searchInput.value.trim();

    const params = new URLSearchParams();
    params.set("fresher_only", "true");

    if (city) params.set("city", city);
    if (query) params.set("q", query);

    try {
        const response = await fetch(
            `${API_BASE}/jobs?${params.toString()}`
        );

        if (!response.ok) {
            throw new Error(`API returned ${response.status}`);
        }

        const data = await response.json();

        const jobs = data.jobs || [];

        apiStatus.textContent = "Connected";
        statusDot.style.background = "#22a35a";

        jobCount.textContent = data.count ?? jobs.length;
        cityStat.textContent = city || "All Cities";

        jobsTable.replaceChildren();

        if (jobs.length === 0) {
            message.textContent = "No matching jobs found.";
            return;
        }

        message.textContent = `Showing ${jobs.length} matching jobs.`;

        jobs.forEach(job => {
            const row = document.createElement("tr");

            const values = [
                {
                    value: job.title || "Untitled role",
                    className: "job-title"
                },
                { value: job.company || "Unknown company" },
                { value: job.city || "Unknown city" },
                {
                    value: job.experience || "Not specified",
                    className: "experience"
                },
                {
                    value: job.posted_date || "—"
                }
            ];

            values.forEach(item => {
                const cell = document.createElement("td");
                const content = document.createElement("span");

                content.textContent = item.value;

                if (item.className) {
                    content.className = item.className;
                }

                cell.appendChild(content);
                row.appendChild(cell);
            });

            jobsTable.appendChild(row);
        });

    } catch (error) {
        apiStatus.textContent = "Disconnected";
        statusDot.style.background = "#dc4545";

        jobCount.textContent = "—";
        message.textContent =
            "Unable to connect to the API. Check that your backend is running.";
        message.className = "message error";

        console.error("API error:", error);
    }
}

// Search button
searchBtn.addEventListener("click", loadJobs);

// Press Enter to search
searchInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        loadJobs();
    }
});

// Filter whenever city changes
cityFilter.addEventListener("change", loadJobs);

document.getElementById("clear-btn")
    .addEventListener("click", () => {
        // Reset search
        searchInput.value = "";

        // Reset city
        cityFilter.value = "";

        // Fetch all fresher jobs
        loadJobs();
    });
// Initial page load
loadJobs();