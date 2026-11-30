from pathlib import Path

readme = """# Autonomous AI Inbox & Calendar Security Agent

An autonomous AI agent for the Agentware hackathon (Inbox & Calendar track) that scans `.eml` files, extracts schedule/timing actions, defends against prompt injection using XML isolation, and displays results in a Streamlit command center.

## How to Run Locally
1. Create a `.env` file in the project root with:
   `GROQ_API_KEY=your_actual_groq_api_key_here`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Start the app:
   `streamlit run app.py`

## Deploy Online (Streamlit Community Cloud)
1. Push the project to GitHub (excluding `.env`).
2. Connect the repo on [share.streamlit.io](https://share.streamlit.io/) with main file `app.py`.
3. Add `GROQ_API_KEY` under **Advanced settings -> Secrets** and deploy.
"""

Path("README.md").write_text(readme.strip() + "\n", encoding="utf-8")
print("Done! README.md has been created.")