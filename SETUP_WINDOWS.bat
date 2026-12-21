@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv315\Scripts\python.exe" (
    py -3.15 -m venv .venv315
    if errorlevel 1 goto :failed
)
".venv315\Scripts\python.exe" -c "import sys; raise SystemExit(sys.version_info[:2] != (3,15))"
if errorlevel 1 (
    echo The .venv315 interpreter is not Python 3.15. Select the correct environment.
    goto :failed
)
".venv315\Scripts\python.exe" -m ensurepip --upgrade
if errorlevel 1 goto :failed
".venv315\Scripts\python.exe" -m pip install --only-binary=:all: -r requirements.txt
if errorlevel 1 goto :failed
".venv315\Scripts\python.exe" -m pip check
if errorlevel 1 goto :failed
".venv315\Scripts\python.exe" -c "import pandas, numpy, scipy, matplotlib, openpyxl, xlrd, statsmodels, sklearn, IPython, ipykernel; print('Python 3.15 core dependencies verified.')"
if errorlevel 1 goto :failed
echo Setup complete. Select .venv315\Scripts\python.exe as the VS Code notebook kernel.
exit /b 0
:failed
echo Setup stopped. Check the preceding error; Python 3.15 is required.
exit /b 1
