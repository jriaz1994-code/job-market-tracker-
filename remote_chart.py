import pandas as pd
import matplotlib.pyplot as plt

jobs = pd.read_csv("jobs.csv")

# Job types
job_types = jobs["jobType"].value_counts()

print("Job Types:")
print(job_types)

# Create chart
plt.figure(figsize=(8, 6))
plt.pie(job_types.values, labels=job_types.index, 
        autopct="%1.1f%%", colors=["steelblue", "coral", "gold"])
plt.title("Remote vs Other Job Types (2026)")
plt.tight_layout()
plt.savefig("remote_chart.png")
print("\nChart saved as remote_chart.png!")