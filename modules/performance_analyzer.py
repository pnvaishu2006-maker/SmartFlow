import pandas as pd

def load_performance_data(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError as e:
        raise ValueError("Performance CSV file not found.") from e
    except (pd.errors.EmptyDataError, pd.errors.ParserError) as e:
        raise ValueError("Performance CSV is empty or malformed.") from e

def categorize_score(score):
    if score >= 90:
        return "Excellent"
    elif score >= 80:
        return "Good"
    elif score >= 70:
        return "Average"
    else:
        return "Needs Improvement"

def analyze_performance(df, min_score):
    if not 0 <= min_score <= 100:
        raise ValueError("Minimum score must be between 0 and 100.")
    if df.empty:
        raise ValueError("Performance dataset is empty.")

    if not {"Employee", "Score"}.issubset(df.columns):
        raise ValueError("Required columns are missing.")

    df = df.copy()
    if df["Employee"].isna().any():
        raise ValueError("Employee names cannot be missing.")

    if df["Employee"].astype(str).str.strip().eq("").any():
        raise ValueError("Employee names cannot be blank.")
    try:
        df["Score"] = pd.to_numeric(df["Score"], errors="raise")
    except (ValueError, TypeError):
        raise ValueError("Scores must contain valid numbers.")
    if not df["Score"].notna().all():
        raise ValueError("Scores cannot be empty.")
    if not df["Score"].between(0, 100).all():
        raise ValueError("Scores must be between 0 and 100.")

    average_score = df["Score"].mean()
    if average_score >= 80:
        performance_insight = "Overall employee performance is excellent."
    elif average_score >= 70:
        performance_insight = "Overall employee performance is good."
    else:
        performance_insight = "Overall employee performance needs improvement."

    highest_score = df["Score"].max()
    lowest_score = df["Score"].min()

    highest_employee = df.loc[df["Score"].idxmax(), "Employee"]
    lowest_employee = df.loc[df["Score"].idxmin(), "Employee"]

    ranking = df.sort_values(by="Score", ascending=False)
    ranking["Category"] = ranking["Score"].apply(categorize_score)

    top_two_employees = ranking.head(2)

    above_average = ranking[ranking["Score"] > average_score]
    below_average = ranking[ranking["Score"] < average_score]

    employees_needing_improvement = ranking[
        ranking["Score"] < 70
    ]

    category_counts = ranking["Category"].value_counts()

    filtered = ranking[ranking["Score"] >= min_score]

    return (
        average_score,
        highest_score,
        lowest_score,
        highest_employee,
        lowest_employee,
        ranking,
        filtered,
        category_counts,
        performance_insight,
        above_average,
        below_average,
        top_two_employees,
        employees_needing_improvement
    )