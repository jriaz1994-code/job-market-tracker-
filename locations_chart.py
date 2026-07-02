import pandas as pd
import matplotlib.pyplot as plt

jobs = pd.read_csv("jobs.csv")

# Top locations
top_locations = jobs["jobGeo"].value_counts().head(10)

print("Top Locations:")
print(top_locations)

# Create chart
plt.figure(figsize=(10, 6))
plt.barh(top_locations.index, top_locations.values, color="coral")
plt.title("Where Are Data Jobs Located? (2026)")
plt.xlabel("Number of Job Listings")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("locations_chart.png")
print("\nChart saved as locations_chart.png!")