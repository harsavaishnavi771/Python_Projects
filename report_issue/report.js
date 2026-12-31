
const issueForm = document.getElementById("issueForm");
const issueList = document.getElementById("issueList");
const formMessage = document.getElementById("formMessage");
const searchInput = document.getElementById("searchInput");
const statusFilter = document.getElementById("statusFilter");

// Temporary sample data
let issues = [
    {
        id: 1,
        name: "Broken streetlight",
        location: "Main Road",
        category: "Streetlight",
        severity: 2,
        safetyRisk: true,
        status: "Pending"
    },
    {
        id: 2,
        name: "Road damage near bus stop",
        location: "Bus Stand Road",
        category: "Road Damage",
        severity: 3,
        safetyRisk: true,
        status: "In Progress"
    },
    {
        id: 3,
        name: "Garbage not collected",
        location: "Market Street",
        category: "Waste Management",
        severity: 1,
        safetyRisk: false,
        status: "Resolved"
    }
];

let nextId = 4;

// Calculate priority using severity and safety risk
function getPriority(issue) {
    if (issue.safetyRisk || issue.severity === 3) {
        return "High";
    }

    if (issue.severity === 2) {
        return "Medium";
    }

    return "Low";
}

// Prevent user-entered text from being interpreted as HTML
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}

// Update dashboard numbers
function updateDashboard() {
    document.getElementById("totalCount").textContent =
        issues.length;

    document.getElementById("pendingCount").textContent =
        issues.filter(issue => issue.status === "Pending").length;

    document.getElementById("highCount").textContent =
        issues.filter(issue => getPriority(issue) === "High").length;

    document.getElementById("resolvedCount").textContent =
        issues.filter(issue => issue.status === "Resolved").length;
}

// Display reports on the page
function displayIssues() {
    const searchText = searchInput.value.trim().toLowerCase();
    const selectedStatus = statusFilter.value;

    const filteredIssues = issues
        .filter(issue => {
            const matchesSearch =
                issue.name.toLowerCase().includes(searchText) ||
                issue.location.toLowerCase().includes(searchText) ||
                issue.category.toLowerCase().includes(searchText);

            const matchesStatus =
                selectedStatus === "All" ||
                issue.status === selectedStatus;

            return matchesSearch && matchesStatus;
        })
        .sort((a, b) => {
            const order = { High: 3, Medium: 2, Low: 1 };
            return order[getPriority(b)] - order[getPriority(a)];
        });

    issueList.innerHTML = filteredIssues.map(issue => {
        const priority = getPriority(issue);

        const severityName = {
            1: "Low severity",
            2: "Medium severity",
            3: "High severity"
        }[issue.severity];

        return `
            <article class="issue-card">
                <div class="issue-top">
                    <h3>${escapeHTML(issue.name)}</h3>
                    <span class="badge priority-${priority.toLowerCase()}">
                        ${priority} Priority
                    </span>
                </div>

                <p class="issue-location">
                    📍 ${escapeHTML(issue.location)}
                </p>

                <div class="badges">
                    <span class="badge">
                        ${escapeHTML(issue.category)}
                    </span>
                    <span class="badge">
                        ${severityName}
                    </span>
                    ${issue.safetyRisk
                        ? '<span class="badge priority-high">Safety Risk</span>'
                        : ""}
                </div>

                <p class="issue-meta">
                    Issue ID: ${issue.id} · Status: ${escapeHTML(issue.status)}
                </p>

                <div class="issue-actions">
                    <select
                        class="status-select"
                        data-id="${issue.id}"
                        aria-label="Update status for issue ${issue.id}"
                    >
                        ${["Pending", "In Progress", "Resolved"].map(status => `
                            <option value="${status}"
                                ${issue.status === status ? "selected" : ""}>
                                ${status}
                            </option>
                        `).join("")}
                    </select>

                    <button
                        class="delete-btn"
                        data-delete-id="${issue.id}"
                        type="button"
                    >
                        Delete
                    </button>
                </div>
            </article>
        `;
    }).join("");

    document.getElementById("emptyMessage").hidden =
        filteredIssues.length > 0;

    updateDashboard();
}

// Check duplicate reports using title + location
function findDuplicate(name, location) {
    return issues.some(issue =>
        issue.name.trim().toLowerCase() === name.trim().toLowerCase() &&
        issue.location.trim().toLowerCase() === location.trim().toLowerCase()
    );
}

// Add a new report
issueForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const name = document.getElementById("issueName").value.trim();
    const location = document.getElementById("location").value.trim();
    const category = document.getElementById("category").value;
    const severity = Number(document.getElementById("severity").value);
    const safetyRisk =
        document.getElementById("safetyRisk").value === "yes";

    if (findDuplicate(name, location)) {
        formMessage.textContent =
            "This issue is already reported at this location.";
        return;
    }

    const newIssue = {
        id: nextId++,
        name,
        location,
        category,
        severity,
        safetyRisk,
        status: "Pending"
    };

    issues.push(newIssue);

    issueForm.reset();
    formMessage.textContent =
        `Report added successfully! Priority: ${getPriority(newIssue)}.`;

    displayIssues();
});

// Search by issue title, location or category
searchInput.addEventListener("input", displayIssues);

// Filter by status
statusFilter.addEventListener("change", displayIssues);

// Update status or delete an issue
issueList.addEventListener("change", function(event) {
    if (!event.target.matches(".status-select")) return;

    const id = Number(event.target.dataset.id);
    const issue = issues.find(item => item.id === id);

    if (issue) {
        issue.status = event.target.value;
        displayIssues();
    }
});

issueList.addEventListener("click", function(event) {
    const button = event.target.closest("[data-delete-id]");

    if (!button) return;

    const id = Number(button.dataset.deleteId);

    issues = issues.filter(issue => issue.id !== id);
    displayIssues();
});

// Initial page display
displayIssues();
