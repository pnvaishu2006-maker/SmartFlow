import pandas as pd
data = {
    "Employee":["Arun","Hem","Jai","Raj"],
    "Present":[20, None, 22, 18],
    "Total": [25, 25, 25, 25]
}
df=pd.DataFrame(data)
print(df)

print("Missing values:")
print(df.isnull().sum())

print("\nFirst 2 rows:")
print(df.head(2))

print("\nColumn names:")
print(df.columns)

print("\nData information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

excel_df = pd.read_excel("sample_data/attendance.xlsx")
print("Excel:")
print(excel_df)

csv_df = pd.read_csv("sample_data/attendance.csv")
print("Csv file:")
print(csv_df)