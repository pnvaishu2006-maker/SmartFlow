import pandas as pd
import matplotlib.pyplot as plt
from performance_analyzer import analyze_performance, load_performance_data
from performance_visualizer import generate_performance_charts
def main():
    try:
        df = load_performance_data("data/performance.csv")
    except ValueError as e:
        print("Error:", e)
        exit()
    while True:
        try:
            min_score = float(input("Enter minimum performance score: "))
            if not 0 <= min_score <= 100:
                raise ValueError("Minimum score must be between 0 and 100.")
            break
        except ValueError as e:
            print("Error:", e)

    try:
        (
            average, highest, lowest,
            top_employee, bottom_employee,
            ranking, filtered, category_counts,
            performance_insight, above_average,
            below_average, top_two_employees,
            employees_needing_improvement
        ) = analyze_performance(df, min_score)

    except ValueError as e:
        print("Error:", e)
        return    
    print("\nPerformance Category Summary:")
    print(category_counts)
    print("Average Performance Score:", average)
    print("Performance Insight:", performance_insight)
    print("\nEmployees Above Average:")
    print(above_average[["Employee", "Score"]])
    print("\nEmployees Below Average:")
    print(below_average[["Employee", "Score"]])
    print("\nTop 2 Performing Employees:")
    print(top_two_employees[["Employee", "Score", "Category"]])
    print("\nEmployees Needing Improvement:")
    print(
    employees_needing_improvement[
        ["Employee", "Score", "Category"]
        ]
        )
    print("Highest Performance Score:", highest)
    print("Lowest Performance Score:", lowest)
    print("Highest Scoring Employee:", top_employee)
    print("Lowest Scoring Employee:", bottom_employee)
    print("\nEmployee Performance Ranking:")
    print(ranking.to_string(index=False))
    print(f"\nEmployees with Score >= {min_score}:")
    if filtered.empty:
        print("No employees found with the selected score.")
    else:
        print(filtered.to_string(index=False))
    try:
        ranking.to_csv("data/performance_report.csv", index=False)
        print("\nReport saved to data/performance_report.csv")
    except PermissionError:
        print("\nError: Could not save the report. Close it in Excel and try again.")
    generate_performance_charts(ranking, category_counts)
if __name__ == "__main__":
    main()