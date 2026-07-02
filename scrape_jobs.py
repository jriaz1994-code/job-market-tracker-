import requests
import pandas as pd

print("Fetching job listings... please wait")

url = "https://jobicy.com/api/v2/remote-jobs"

# More search terms to get 100+ jobs
search_terms = [
    "data analyst",
    "business analyst", 
    "data engineer",
    "BI analyst",
    "reporting analyst",
    "analytics manager",
    "business intelligence",
    "data analytics"
]

all_jobs = []

for term in search_terms:
    print(f"Searching for: {term}")
    params = {"count": 50, "tag": term}
    response = requests.get(url, params=params)
    data = response.json()
    if "jobs" in data:
        all_jobs.extend(data["jobs"])
        print(f"Found {len(data['jobs'])} jobs for '{term}'")

# Combine all jobs into one table
jobs = pd.DataFrame(all_jobs)

# Remove duplicates
jobs = jobs.drop_duplicates(subset=["id"])

# Save to CSV
jobs.to_csv("jobs.csv", index=False)

print(f"\nDone! Total unique jobs collected: {len(jobs)}")
print(jobs[["jobTitle", "companyName", "jobGeo", "pubDate"]].head(10))