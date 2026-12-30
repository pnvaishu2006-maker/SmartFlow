import pandas as pd


import pandas as pd

def analyze_attendance(df, value, operator):
    df = df.copy()

    # Check required columns
    required_columns = ["Employee", "Present", "Total"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    # Check whether the dataset is empty
    if df.empty:
        raise ValueError("The attendance dataset is empty.")

    # Convert attendance columns to numeric values
    df["Present"] = pd.to_numeric(df["Present"], errors="coerce")
    df["Total"] = pd.to_numeric(df["Total"], errors="coerce")

    # Check for missing or non-numeric values
    if df[["Present", "Total"]].isna().any().any():
        raise ValueError("Present and Total must contain valid numbers.")

    # Check for invalid attendance values
    if (df["Total"] <= 0).any():
        raise ValueError("Total days must be greater than zero.")

    if (df["Present"] < 0).any():
        raise ValueError("Present days cannot be negative.")

    if (df["Present"] > df["Total"]).any():
        raise ValueError("Present days cannot exceed total days.")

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

    return {
        "average": float(average),
        "filtered_employees": filtered_data.to_dict(orient="records"),
        "highest_employee": highest_employee,
        "lowest_employee": lowest_employee,
        "ranking": ranking.to_dict(orient="records")
    }