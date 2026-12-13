<<<<<<< HEAD
# AutoViralAI – Automated Content Creation and Scheduling Agent

A beginner-friendly multi-agent social media content workflow inspired by the AutoViralAI repository screenshot.

## Features
- Trend Research Agent (suggested angles; not live trend scraping)
- Content Creation Agent (caption and hashtags)
- Strategy Agent (practical improvement suggestions)
- LangGraph workflow to coordinate agents
- Streamlit dashboard
- SQLite storage for drafts and schedules
- Demo publishing status and sample analytics

## Requirements
- Python 3.10 or newer (Python 3.12 recommended)
- VS Code
- Optional Groq API key

## Run in VS Code (Windows PowerShell)

Open this project folder in VS Code, then open Terminal → New Terminal.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
streamlit run app.py
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Open the local URL printed in the terminal (usually http://localhost:8501).

## Enable Groq AI (optional)
1. Create your own key at https://console.groq.com/.
2. Open `.env` in VS Code.
3. Set `GROQ_API_KEY=your_actual_key`.
4. Save and restart Streamlit.

Never upload `.env` or your API key to GitHub. The app works in demo mode without a key.

## GitHub upload

Create an empty repository on GitHub, then run these commands from this project folder:

```powershell
git init
git add .
git commit -m "Initial AutoViralAI project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/AutoViralAI.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Important limitations
- Trend research is AI-generated topic analysis, not verified real-time trend scraping.
- “Publish now (demo)” only changes the local database status. It does not publish to a social network.
- Analytics values in demo mode are sample values. Live publishing and metrics require official platform APIs, app permissions, and account authorization.
- Review AI-generated content before publishing.
=======
# AutoViralAI
>>>>>>> 91c0582b0c851318d822437915da8a443acbe952
