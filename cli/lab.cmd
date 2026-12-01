@echo off
setlocal
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
python "%~dp0lab.py" %*
exit /b %ERRORLEVEL%
