
import pandas as pd

# Student data
data = {
    "Name": ["Arun", "Bala", "Charan", "Divya", "Esha"],
    "Python": [85, 35, 78, 92, 60],
    "DBMS": [80, 45, 75, 95, 55],
    "Maths": [90, 30, 80, 89, 65]
}

df = pd.DataFrame(data)

subjects = ["Python", "DBMS", "Maths"]

# Calculate total and average
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1).round(2)

# Assign result
df["Result"] = df["Average"].apply(
    lambda avg: "Pass" if avg >= 40 else "Fail"
)

# Display dashboard
print("STUDENT PERFORMANCE DASHBOARD")
print(df)

# Class average
print("\nClass Average:", round(df["Average"].mean(), 2))

# Count passed and failed students
print("\nResult Summary:")
print(df["Result"].value_counts())

# Find top performer
topper = df.loc[df["Total"].idxmax()]
print("\nTop Performer:", topper["Name"])

# Display passed students
print("\nPassed Students:")
print(df[df["Result"] == "Pass"])

# Rank students
print("\nStudent Rankings:")
print(df.sort_values(by="Total", ascending=False))
