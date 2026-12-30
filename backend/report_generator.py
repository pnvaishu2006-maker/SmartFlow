from pathlib import Path
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Report directory
REPORT_DIR = BASE_DIR / "reports" / "generated_reports"


def generate_pdf_report(analysis_result):

    # Create report directory if it doesn't exist
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Get information from analysis results
    task_name = analysis_result.get("task_name", "Analysis Report")
    total_employees = analysis_result.get("total_employees", 0)
    below_75 = analysis_result.get("below_75", 0)
    status = analysis_result.get("status", "Unknown")

    employees = analysis_result.get("employees", [])

    # Generate filename
    filename = "attendance_report.pdf"

    file_path = REPORT_DIR / filename

    # Create PDF
    pdf = SimpleDocTemplate(
        str(file_path),
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    # Report heading
    content.append(
        Paragraph(
            "AI Workflow Automation Agent",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            task_name,
            styles["Heading2"]
        )
    )

    content.append(Spacer(1, 20))

    # Report summary
    summary = [
        ["Total Employees", str(total_employees)],
        ["Employees Below 75%", str(below_75)],
        ["Execution Status", status],
        ["Generated On", datetime.now().strftime("%d-%m-%Y %H:%M")]
    ]

    summary_table = Table(summary, colWidths=[200, 200])

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.lightblue),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("PADDING", (0, 0), (-1, -1), 10),
    ]))

    content.append(summary_table)

    content.append(Spacer(1, 25))

    # Employee details
    if employees:

        content.append(
            Paragraph(
                "Employees Requiring Attention",
                styles["Heading2"]
            )
        )

        table_data = [
            ["Employee Name", "Attendance", "Status"]
        ]

        for employee in employees:

            table_data.append([
                employee["name"],
                str(employee["attendance"]) + "%",
                "Below 75%"
            ])

        employee_table = Table(
            table_data,
            colWidths=[160, 120, 120]
        )

        employee_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 8),
        ]))

        content.append(employee_table)

    # Generate PDF
    pdf.build(content)

    print("PDF report generated successfully!")

    return str(file_path)