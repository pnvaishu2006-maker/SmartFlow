# SmartFlow – Autonomous AI Workflow Automation Agent

SmartFlow is an AI-powered workflow automation application designed to simplify everyday tasks through intelligent planning and automated execution.

## Features

- **AI Workflow Planning:** Creates task plans based on user requests.
- **Email Assistant:** Reads, summarizes, and drafts email replies.
- **Data Analysis:** Analyzes CSV files and generates useful insights.
- **Report Generation:** Creates text and PDF reports.
- **Human Approval:** Requires manual approval before sending email replies.
- **Task History:** Stores workflow execution history using SQLite.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Gmail API
- SQLite
- Pandas
- Matplotlib
- ReportLab

## Project Structure

```text
SmartFlow/
├── backend/
├── modules/
├── sample_data/
├── tests/
├── ui/
├── .streamlit/
├── agent.py
├── app.py
├── config.py
├── create_db.py
├── main.py
├── task_manager.py
└── requirements.txt
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/hemk73223-lgtm/SmartFlow.git
cd SmartFlow
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Configure the required API credentials using the `.env.example` file as a reference.

6. Run the application:

```bash
streamlit run app.py
```

## Security

Do not upload API keys, Gmail credentials, access tokens, or other sensitive information to GitHub.

## Project Status

Developed as a team project to explore AI-powered workflow automation and intelligent task execution.
