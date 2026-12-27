@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto install
echo Creating a local Python environment ...
python -m venv .venv
if errorlevel 1 goto fail
:install
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m streamlit run app.py --server.address localhost --server.port 8502 --browser.gatherUsageStats false
if errorlevel 1 goto fail
exit /b
:fail
echo Setup or launch failed. Check the message above.
pause
