import pandas as pd
import matplotlib.pyplot as plt

# Load the jobs we already collected
jobs = pd.read_csv("jobs.csv")

print("Total jobs found:", len(jobs))
print("\nTop hiring companies:")
print(jobs["companyName"].value_counts().head(10))

print("\nJobs by location:")
print(jobs["jobGeo"].value_counts().head(10))

# Skills to search for in FULL job descriptions
skills = ["SQL", "Python", "Power BI", "Tableau", "Excel",
          "AI", "Machine Learning", "ChatGPT", "Copilot"]

# Count how many jobs mention each skill
skill_counts = {}
for skill in skills:
    count = jobs["jobDescription"].str.contains(skill, case=False, na=False).sum()
    skill_counts[skill] = count

# Turn into a table
skill_df = pd.DataFrame(list(skill_counts.items()), columns=["Skill", "Jobs Mentioning"])
skill_df = skill_df.sort_values("Jobs Mentioning", ascending=False)

print("\nTop Skills in Demand:")
print(skill_df)

# Create a bar chart
plt.figure(figsize=(10, 6))
plt.bar(skill_df["Skill"], skill_df["Jobs Mentioning"], color="steelblue")
plt.title("Most In-Demand Skills for Data Analysts (2026)")
plt.xlabel("Skill")
plt.ylabel("Number of Jobs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("skills_chart.png")
print("\nChart saved as skills_chart.png!")
print(jobs["companyName"].value_counts().head(10))