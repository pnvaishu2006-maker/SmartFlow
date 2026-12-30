import json

from backend.database import (
    save_task,
    update_task_status,
    save_task_result
)

from backend.report_generator import generate_pdf_report


def process_analysis(analysis_result, user_instruction):

    task_name = analysis_result.get(
        "task_name", "Analysis Task"
    )

    # Step 1: Save task as Running
    task_id = save_task(
        task_name,
        user_instruction,
        "Running",
        "Task execution started"
    )

    try:

        # Step 2: Generate PDF report
        report_path = generate_pdf_report(analysis_result)

        # Step 3: Prepare task result
        result = {
            "analysis": analysis_result,
            "report_path": report_path
        }

        # Step 4: Convert result into JSON
        result_json = json.dumps(result)

        # Step 5: Save result in database
        save_task_result(task_id, result_json)

        # Step 6: Update status
        update_task_status(task_id, "Success")

        return {
            "task_id": task_id,
            "status": "Success",
            "report_path": report_path
        }

    except Exception as e:

        update_task_status(task_id, "Failed")

        save_task_result(
            task_id,
            json.dumps({"error": str(e)})
        )

        return {
            "task_id": task_id,
            "status": "Failed",
            "error": str(e)
        }