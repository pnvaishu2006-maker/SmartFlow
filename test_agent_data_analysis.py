
from agent import analyze_file

file_path = "data/attendance.csv"
question = "Find employees with attendance below 75%"

try:
    result = analyze_file(file_path, question)

    print("\nSMARTFLOW REAL DATA ANALYSIS")
    print("============================")

    print("File:", result["file"])
    print("Condition:", result["condition"])

    analysis = result["analysis"]

    print("\nAverage Attendance:",
          round(analysis["average"], 2), "%")

    print("\nHighest Attendance:",
          analysis["highest_employee"])

    print("Lowest Attendance:",
          analysis["lowest_employee"])

    print("\nEmployees Below 75%:")

    for employee in analysis["filtered_employees"]:
        print(
            employee["Employee"],
            "-",
            round(employee["Attendance"], 2),
            "%"
        )

    print("\nReal data analysis successful!")

except Exception as error:
    print("Error:", error)
