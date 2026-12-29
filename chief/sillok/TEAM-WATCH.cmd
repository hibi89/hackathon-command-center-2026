@echo off
setlocal
pushd "%~dp0" || exit /b 1
echo AI Sillok - read-only public GitHub checks every 30 minutes.
echo Local storage only. Press Ctrl+C to stop.
python -X utf8 team.py watch --github --init-if-missing
set "rc=%errorlevel%"
if not "%rc%"=="0" pause
popd
exit /b %rc%
