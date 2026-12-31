@echo off
REM Starts the photo model service and the page, then opens the browser.
REM Run once first:  npm ci   and   python -m venv .venv  and  .venv\Scripts\pip install -r server\requirements.txt
cd /d "%~dp0.."
if not exist server\model\pest_hint_final.pt echo WARNING: server\model\pest_hint_final.pt is missing. The page will run without the photo model.
start "Plant Clinic model service" cmd /k ".venv\Scripts\python server\app.py"
start "Plant Clinic page" cmd /k "npm run dev"
timeout /t 6 >nul
start http://127.0.0.1:5173
