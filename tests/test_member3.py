import pandas as pd
from modules.data_analyzer import analyze_attendance

# Load Member 3's attendance dataset
df = pd.read_csv("data/attendance.csv")

# Perform attendance analysis
analysis = analyze_attendance(df, 75, "<")

# Display results
print("\nSMARTFLOW MEMBER 3 INTEGRATION TEST")
print("===================================")

print("\nAverage Attendance:",
      round(analysis["average"], 2), "%")

print("\nEmployees Below 75% Attendance:")

for employee in analysis["filtered_employees"]:
    print(
        employee["Employee"],
        "-",
        round(employee["Attendance"], 2),
        "%"
    )

print("\nHighest Attendance:", analysis["highest_employee"])
print("Lowest Attendance:", analysis["lowest_employee"])

print("\nAttendance analysis completed successfully!")