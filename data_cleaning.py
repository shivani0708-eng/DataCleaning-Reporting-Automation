import pandas as pd
import matplotlib.pyplot as plt

# Read CSV
df = pd.read_csv("employee_data.csv")

print("Original Data")
print(df)

# -------------------------
# Missing Values
# -------------------------

df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Experience'] = df['Experience'].fillna(df['Experience'].mean())

# -------------------------
# Remove Duplicates
# -------------------------

df = df.drop_duplicates()

# -------------------------
# Summary Report
# -------------------------

report = f"""
Data Cleaning Report
====================

Total Records : {len(df)}

Average Salary : {df['Salary'].mean():.2f}

Maximum Salary : {df['Salary'].max()}

Minimum Salary : {df['Salary'].min()}

Average Experience : {df['Experience'].mean():.2f}
"""

print(report)

# Save report
with open("summary_report.txt", "w") as file:
    file.write(report)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# -------------------------
# Salary Chart
# -------------------------

plt.figure(figsize=(8,5))

plt.bar(df['Name'], df['Salary'])

plt.xlabel("Employee")
plt.ylabel("Salary")
plt.title("Employee Salary Report")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("salary_chart.png")

plt.show()

print("Project Completed Successfully!")