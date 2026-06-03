import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("accidents.csv")

print(df)

# Accident Hotspots
location_accidents = df.groupby("Location")["Accidents"].sum()

# Visualization
plt.figure(figsize=(6,4))
plt.bar(location_accidents.index, location_accidents.values)

plt.title("Traffic Accident Hotspots")
plt.xlabel("Location")
plt.ylabel("Number of Accidents")

plt.savefig("output.png")
plt.show()