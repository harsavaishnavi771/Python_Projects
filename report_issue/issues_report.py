
issues = [
    {
        "id": 1,
        "name": "Potholes",
        "location": "Mayiladuthurai",
        "status": "Pending",
        "severity": "High",
        "safety_risk": True
    },
    {
        "id": 2,
        "name": "Street lights",
        "location": "Sirkazhi",
        "status": "Pending",
        "severity": "Low",
        "safety_risk": False
    },
    {
        "id": 3,
        "name": "Garbage overflow",
        "location": "Mayiladuthurai",
        "status": "Resolved",
        "severity": "High",
        "safety_risk": False
    },
    {
        "id": 4,
        "name": "Water tank overflow",
        "location": "Sirkazhi",
        "status": "Pending",
        "severity": "Medium",
        "safety_risk": True
    }
]


# Add an issue
def add_issue(issues, issue):
    issues.append(issue)


# Find an issue using ID
def find_issue(issues, target_id):
    for issue in issues:
        if issue["id"] == target_id:
            return issue
    return None


# Update issue status
def update_status(issues, target_id, new_status):
    for issue in issues:
        if issue["id"] == target_id:
            issue["status"] = new_status
            return True
    return False


# Calculate priority
def get_priority(severity, safety_risk):
    if safety_risk or severity == "High":
        return "High"
    elif severity == "Medium":
        return "Medium"
    else:
        return "Low"


# Assign priority to all issues
for issue in issues:
    issue["priority"] = get_priority(
        issue["severity"],
        issue["safety_risk"]
    )


# Display total issues
print("Total issues:", len(issues))


# Display pending issues
print("\nPending Issues:")
for issue in issues:
    if issue["status"] == "Pending":
        print(issue["name"])


# Search an issue
print("\nSearched Issue:", find_issue(issues, 2))


# Update issue status
update_status(issues, 2, "Resolved")
print("\nUpdated Issue:", find_issue(issues, 2))


# Sort by priority
priority_order = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

sorted_issues = sorted(
    issues,
    key=lambda issue: priority_order[issue["priority"]]
)

print("\nIssues by Priority:")
for issue in sorted_issues:
    print(issue["name"], "| Priority:", issue["priority"])


# Find duplicate issue
def find_duplicate(issues, name, location):
    for issue in issues:
        if (
            issue["name"].strip().lower() == name.strip().lower()
            and issue["location"].strip().lower()
            == location.strip().lower()
        ):
            return issue
    return None


# Dashboard summary
def get_summary(issues):
    pending = 0
    resolved = 0

    for issue in issues:
        if issue["status"] == "Pending":
            pending += 1
        elif issue["status"] == "Resolved":
            resolved += 1

    return {
        "total": len(issues),
        "Pending": pending,
        "Resolved": resolved
    }


print("\nDashboard Summary:", get_summary(issues))


# Submit a new issue
name = input("\nEnter issue name: ").strip()
location = input("Enter location: ").strip()

if not name or not location:
    print("Issue name and location are required.")

else:
    duplicate = find_duplicate(issues, name, location)

    if duplicate:
        print("Duplicate found! Existing issue ID:", duplicate["id"])

    else:
        new_issue = {
            "id": max(issue["id"] for issue in issues) + 1,
            "name": name,
            "location": location,
            "status": "Pending",
            "severity": "Medium",
            "safety_risk": False
        }

        new_issue["priority"] = get_priority(
            new_issue["severity"],
            new_issue["safety_risk"]
        )

        add_issue(issues, new_issue)
        print("Issue submitted successfully!")
        print("New issue ID:", new_issue["id"])

        print("Updated Dashboard:", get_summary(issues))
