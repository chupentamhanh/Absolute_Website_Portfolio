@echo off
REM Chay preview local tren Windows. Can Python 3 (python.org).
REM   tools\preview.bat  → http://localhost:8000
setlocal
set PORT=%1
if "%PORT%"=="" set PORT=8000
cd /d "%~dp0.."
echo Dang phuc vu: %CD%
echo Mo trinh duyet: http://localhost:%PORT%
echo Ctrl + C de dung.
echo.
python -m http.server %PORT% --bind 0.0.0.0
