
from pathlib import Path
from agent import analyze_file, generate_pdf_report

# Step 1: Analyze the actual attendance dataset
analysis_result = analyze_file(
    "data/attendance.csv",
    "Find employees with attendance below 75%"
)

# Step 2: Generate the actual PDF report
pdf_result = generate_pdf_report(analysis_result)

# Step 3: Display the result
print("\nSMARTFLOW PDF INTEGRATION TEST")
print("==============================")

print("Message:", pdf_result["message"])
print("PDF Path:", pdf_result["file_path"])

# Step 4: Verify the PDF exists
pdf_path = Path(pdf_result["file_path"])

if pdf_path.exists():
    print("\nPDF file created successfully!")
    print("File size:", pdf_path.stat().st_size, "bytes")
else:
    print("\nPDF file was not found!")
