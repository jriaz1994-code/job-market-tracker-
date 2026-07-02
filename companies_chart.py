import pandas as pd
import matplotlib.pyplot as plt

jobs = pd.read_csv("jobs.csv")

# Top hiring companies
top_companies = jobs["companyName"].value_counts().head(10)

print("Top Hiring Companies:")
print(top_companies)

# Create chart
plt.figure(figsize=(10, 6))
plt.barh(top_companies.index, top_companies.values, color="steelblue")
plt.title("Top 10 Companies Hiring Data Analysts (2026)")
plt.xlabel("Number of Job Listings")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("companies_chart.png")
print("\nChart saved as companies_chart.png!")