import pandas as pd
import matplotlib.pyplot as plt

# Load only useful columns + first 500,000 rows for speed
use_cols = ["ID", "Source", "Severity", "Start_Time", 
            "Weather_Condition", "Sunrise_Sunset", "State", "City"]

print("Loading dataset...")
df = pd.read_csv("US_Accidents_Dec21_updated.csv", usecols=use_cols, nrows=500000, low_memory=False)

print("Cleaning dataset...")

# Convert Start_Time to datetime safely
df["Start_Time"] = pd.to_datetime(df["Start_Time"], errors="coerce")
df = df.dropna(subset=["Start_Time"])  # drop rows with bad dates

# Drop rows with missing key values
df = df.dropna(subset=["Weather_Condition", "Severity", "City", "State"])

# =====================
# 🚗 Basic Insights
# =====================

print("\nDataset shape (sampled):", df.shape)
print("Columns:", df.columns.tolist())
print("\nSample Data:\n", df.head(5))

# Accident severity distribution
severity_counts = df["Severity"].value_counts().sort_index()
print("\nAccident Severity Distribution:\n", severity_counts)

plt.figure(figsize=(6, 4))
severity_counts.plot(kind="bar", color="coral", edgecolor="black")
plt.title("Accident Severity Distribution")
plt.xlabel("Severity Level")
plt.ylabel("Number of Accidents")
plt.show()

# Accidents by time of day (Day vs Night)
time_counts = df["Sunrise_Sunset"].value_counts()
print("\nAccidents by Time of Day:\n", time_counts)

plt.figure(figsize=(6, 4))
time_counts.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Accidents: Day vs Night")
plt.xlabel("Time of Day")
plt.ylabel("Number of Accidents")
plt.show()

# Top 10 weather conditions causing accidents
top_weather = df["Weather_Condition"].value_counts().head(10)
print("\nTop Weather Conditions Causing Accidents:\n", top_weather)

plt.figure(figsize=(8, 4))
top_weather.plot(kind="bar", color="seagreen", edgecolor="black")
plt.title("Top 10 Weather Conditions for Accidents")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45, ha="right")
plt.show()

# Top 10 states with accidents
top_states = df["State"].value_counts().head(10)
print("\nTop States with Accidents:\n", top_states)

plt.figure(figsize=(8, 4))
top_states.plot(kind="bar", color="orange", edgecolor="black")
plt.title("Top 10 States with Accidents")
plt.xlabel("State")
plt.ylabel("Number of Accidents")
plt.show()

# Top 10 cities with accidents
top_cities = df["City"].value_counts().head(10)
print("\nTop Cities with Accidents:\n", top_cities)

plt.figure(figsize=(10, 4))
top_cities.plot(kind="bar", color="purple", edgecolor="black")
plt.title("Top 10 Cities with Accidents")
plt.xlabel("City")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45, ha="right")
plt.show()
