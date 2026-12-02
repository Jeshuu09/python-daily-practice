
import pandas as pd

# Student marks data
data = {
    "Name": ["Arun", "Bala", "Charan", "Divya", "Esha"],
    "Python": [85, 90, 78, 92, 88],
    "DBMS": [80, 85, 75, 95, 82],
    "Maths": [90, 88, 80, 89, 91]
}

# Create a DataFrame
df = pd.DataFrame(data)

# Calculate total and average marks
subjects = ["Python", "DBMS", "Maths"]

df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1).round(2)

# Display all student records
print("STUDENT MARKS REPORT")
print(df)

# Find the topper
topper = df.loc[df["Total"].idxmax()]

print("\nTopper:")
print("Name:", topper["Name"])
print("Total Marks:", topper["Total"])

# Display students scoring above 85 average
print("\nStudents with average above 85:")
print(df[df["Average"] > 85])

# Sort students by total marks
print("\nRank List:")
print(df.sort_values(by="Total", ascending=False))
