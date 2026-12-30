import streamlit as st


def apply_styles():
    st.markdown(
        """
<style>
.block-container { max-width: 1200px; padding-top: 4rem; }

.sf-header h1 { margin: 0; padding: 0; font-size: 2rem; color: #1E293B; }
.sf-header p { margin: 0.35rem 0 1.5rem 0; color: #64748B; }
.sf-brand { color: #4F46E5; font-weight: 700; font-size: 0.85rem;
            letter-spacing: 0.08em; text-transform: uppercase; }

.sf-grid { display: grid; gap: 1rem; margin-bottom: 1.5rem;
           grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); }
.sf-card { background: #FFFFFF; border: 1px solid #E2E8F0;
           border-radius: 14px; padding: 1.1rem 1.25rem;
           border-top: 4px solid #6366F1;
           box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06); }
.sf-card.success { border-top-color: #16A34A; }
.sf-card.error { border-top-color: #DC2626; }
.sf-label { color: #64748B; font-size: 0.85rem; font-weight: 600; }
.sf-value { color: #1E293B; font-size: 2rem; font-weight: 700; }
</style>
""",
        unsafe_allow_html=True,
    )
