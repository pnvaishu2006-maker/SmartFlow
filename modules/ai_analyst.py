import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import errors

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found.")

client = genai.Client(api_key=api_key)

from data_analyzer import analyze_attendance
import pandas as pd

csv_path = Path(__file__).resolve().parent.parent / "data" / "attendance.csv"

df = pd.read_csv(csv_path)
while True:
    try:
        value = float(input("Enter attendance percentage: "))

        if 0 <= value <= 100:
            break
        else:
            print("Please enter a percentage between 0 and 100.")

    except ValueError:
        print("Invalid input. Please enter a number.")

while True:
    operator = input("Choose operator (<, >, <=, >=): ").strip()

    if operator in ["<", ">", "<=", ">="]:
        break
    else:
        print("Invalid operator. Choose <, >, <=, or >=.")

try:
    analysis = analyze_attendance(df, value, operator)
except ValueError as e:
    print(f"Data validation error: {e}")
    raise SystemExit(1)

prompt = f"""
Explain the attendance analysis in simple English.

The user requested employees with attendance
{operator} {value}%.

Use only the supplied results.
Include percentage signs for attendance values.
Do not invent information.

Analysis:
{json.dumps(analysis)}
"""

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    print("Gemini Explanation:")
    print(response.text)

except errors.ServerError as e:
    if e.code != 503:
        raise

    print("Gemini is busy. Showing the calculated results instead.")
    print(f"Average attendance: {analysis['average']:.1f}%")
    print("Filtered employees:")

    for employee in analysis["filtered_employees"]:
        print(f"- {employee['Employee']}: {employee['Attendance']:.1f}%")

client.close()