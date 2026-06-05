print("DATA CLEANING & VISUALIZATION PROJECT")
print("-------------------------------------")
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load dataset
df = pd.read_csv("data.csv")

print("Original Data:")
print(df)

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Remove duplicates
df = df.drop_duplicates()

# Remove outliers from Salary using IQR method
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

df = df[
    (df["Salary"] >= lower_limit) &
    (df["Salary"] <= upper_limit)
]

print("\nCleaned Data:")
print(df)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# Visualization 1: Salary Distribution
plt.figure(figsize=(6, 4))
sns.histplot(df["Salary"], kde=True)
plt.title("Salary Distribution")
plt.show()

# Visualization 2: Salary Box Plot
plt.figure(figsize=(6, 4))
sns.boxplot(x=df["Salary"])
plt.title("Salary Box Plot")
plt.show()

# Visualization 3: Employees by Department
plt.figure(figsize=(6, 4))
sns.countplot(x="Department", data=df)
plt.title("Employees by Department")
plt.show()

print("\nProject Completed Successfully!")
print("Missing values handled")
print("Duplicates removed")
print("Outliers removed")
print("Visualizations generated")
# ------------------
# INSIGHTS (FINAL OUTPUT)
# ------------------

print("\n--- INSIGHTS ---")
print("Average Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())
print("Total Employees:", len(df))