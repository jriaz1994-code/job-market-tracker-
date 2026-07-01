import requests
import pandas as pd

print("Fetching job listings... please wait")

url = "https://jobicy.com/api/v2/remote-jobs"
params = {"count": 50, "geo": "usa", "tag": "data analyst"}

response = requests.get(url, params=params)
data = response.json()

jobs = pd.DataFrame(data["jobs"])
jobs.to_csv("jobs.csv", index=False)

print(f"Done! Found {len(jobs)} jobs")
print(jobs[["jobTitle", "companyName", "jobGeo", "pubDate"]].head(10))