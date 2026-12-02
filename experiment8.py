# Experiment 8: Data Cleaning and EDA using Pandas and Matplotlib
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the CSV file from the same folder as this Python program
csv_file = Path(__file__).resolve().parent / "experiment_8_student_performance.csv"
if not csv_file.is_file():
    raise SystemExit(f"CSV file not found. Place experiment_8_student_performance.csv in:\n{csv_file.parent}")

df = pd.read_csv(csv_file)
print("----- ORIGINAL DATASET -----")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values (including newer pandas string dtype)
cat_cols = df.select_dtypes(include=["object", "string", "category"]).columns
for col in cat_cols:
    modes = df[col].mode()
    if not modes.empty:
        df[col] = df[col].fillna(modes.iloc[0])

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Calculate average score and classify student performance
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=["Needs Improvement", "Average", "Good", "Excellent"]
)

print("\n----- CLEANED DATASET -----")
print(df.head(10))
print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby("Department")["Exam_Score"].mean()
print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# Performance distribution
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())

# Visualization 1: Department-wise average exam score
plt.figure(figsize=(8, 5))
dept_analysis.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))
df["Performance"].value_counts().plot(kind="bar", color="orange", edgecolor="black")
plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

print("\nData Cleaning and EDA Completed Successfully!")
plt.show()
