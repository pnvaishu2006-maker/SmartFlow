import streamlit as st


def page_header(title, description):
    st.markdown(
        '<div class="sf-header">'
        '<div class="sf-brand">SmartFlow</div>'
        f"<h1>{title}</h1>"
        f"<p>{description}</p>"
        "</div>",
        unsafe_allow_html=True,
    )


def kpi_cards(tasks):
    total = len(tasks)
    success = sum(1 for task in tasks if task["status"] == "Success")
    failed = sum(1 for task in tasks if task["status"] == "Failed")
    rate = f"{success / total * 100:.1f}%" if total else "N/A"

    cards = [
        ("Total Executions", total, ""),
        ("Successful Executions", success, "success"),
        ("Failed Executions", failed, "error"),
        ("Success Rate", rate, ""),
    ]

    html = "".join(
        f'<div class="sf-card {style}">'
        f'<div class="sf-label">{label}</div>'
        f'<div class="sf-value">{value}</div>'
        "</div>"
        for label, value, style in cards
    )
    st.markdown(f'<div class="sf-grid">{html}</div>', unsafe_allow_html=True)
