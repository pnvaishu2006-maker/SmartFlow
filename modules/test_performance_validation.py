import pandas as pd
from performance_analyzer import analyze_performance

df = pd.DataFrame({
    "Employee": ["Raj", "Priya"],
    "Score": [92, 105]
})

try:
    analyze_performance(df, 80)
    print("Validation failed: invalid data accepted.")
except ValueError as e:
    print("Validation passed:", e)

test_cases = {
    "Negative score": pd.DataFrame({
        "Employee": ["Raj"], "Score": [-5]
    }),
    "Missing score": pd.DataFrame({
        "Employee": ["Raj"], "Score": [None]
    }),
    "Text score": pd.DataFrame({
        "Employee": ["Raj"], "Score": ["abc"]
    }),
    "Missing column": pd.DataFrame({
        "Employee": ["Raj"]
    }),
    "Empty dataset": pd.DataFrame(
        columns=["Employee", "Score"]
    ),
        "Missing name": pd.DataFrame({
        "Employee": [None], "Score": [80]
    }),
    "Blank name": pd.DataFrame({
        "Employee": ["   "], "Score": [80]
    }),
}

for name, test_df in test_cases.items():
    try:
        analyze_performance(test_df, 80)
        print(name, "FAILED: invalid data accepted")
    except ValueError as e:
        print(name, "PASSED:", e)