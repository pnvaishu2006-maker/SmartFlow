
import pandas as pd

data = {
    "Employee": ["Arun", "Hem", "Raj", "Jai", "Priya"],
    "Present": [20, 15, 22, 18, 24],
    "Total": [25, 25, 25, 25, 25]
}

df = pd.DataFrame(data)


def analyze_attendance(df, value, operator):

    df = df.copy()

    df["Attendance"] = (
        df["Present"] / df["Total"]
    ) * 100

    average = df["Attendance"].mean()

    if operator == "<":
        filtered_data = df[df["Attendance"] < value]

    elif operator == ">":
        filtered_data = df[df["Attendance"] > value]

    elif operator == "<=":
        filtered_data = df[df["Attendance"] <= value]

    elif operator == ">=":
        filtered_data = df[df["Attendance"] >= value]

    else:
        raise ValueError("Invalid operator!")

    highest_index = df["Attendance"].idxmax()
    lowest_index = df["Attendance"].idxmin()

    highest_employee = df.loc[highest_index, "Employee"]
    lowest_employee = df.loc[lowest_index, "Employee"]

    ranking = df.sort_values(
        by="Attendance",
        ascending=False
    )

    result = {
        "average": float(average),
        "filtered_employees": filtered_data.to_dict(orient="records"),
        "highest_employee": highest_employee,
        "lowest_employee": lowest_employee,
        "ranking": ranking.to_dict(orient="records")
    }

    return result

value = float(input("Enter attendance percentage: "))
operator = input("Choose operator (<, >, <=, >=): ")

result = analyze_attendance(df, value, operator)

print("\nAnalysis Results:")
print(result)

print("\nFiltered Employees:")
print(result["filtered_employees"])
