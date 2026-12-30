from backend.report_generator import generate_pdf_report


# Sample analysis results
analysis_result = {

    "task_name": "Attendance Analysis",

    "total_employees": 50,

    "below_75": 3,

    "status": "Success",

    "employees": [

        {
            "name": "Employee A",
            "attendance": 62
        },

        {
            "name": "Employee B",
            "attendance": 68
        },

        {
            "name": "Employee C",
            "attendance": 71
        }

    ]

}


# Generate PDF
report_path = generate_pdf_report(analysis_result)


print("\nReport Location:")
print(report_path)