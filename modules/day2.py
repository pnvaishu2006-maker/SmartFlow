import pandas as pd
data = {
    "Employee": ["Arun", "Hem", "Raj", "Jai", "Priya"],
    "Present": [20, 15, 22, 18, 24],
    "Total": [25, 25, 25, 25, 25]
}
df = pd.DataFrame(data)
print(df)

def analyze_attendance(df):

    df["Attendance"] = (
        df["Present"] / df["Total"]
    ) * 100

    average = df["Attendance"].mean()

    low_attendance = df[
        df["Attendance"] < 75
    ]

    highest_index = df["Attendance"].idxmax()
    lowest_index = df["Attendance"].idxmin()

    highest_employee = df.loc[highest_index, "Employee"]
    lowest_employee = df.loc[lowest_index, "Employee"]

    ranking = df.sort_values(
        by="Attendance",
        ascending=False
    )

    return {
        "average": average,
        "low_attendance": low_attendance,
        "highest_employee": highest_employee,
        "lowest_employee": lowest_employee,
        "ranking": ranking
    }

result = analyze_attendance(df)

print("\nAverage:", result["average"])

print("\nBelow 75%:")
print(result["low_attendance"])

print("\nHighest:", result["highest_employee"])

print("\nLowest:", result["lowest_employee"])

print("\nRanking:")
print(result["ranking"])