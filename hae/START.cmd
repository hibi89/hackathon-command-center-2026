@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "PY=python"
where py >nul 2>&1
if not errorlevel 1 set "PY=py -3"
%PY% -I -S -B -X utf8 -c "import sys;sys.exit(sys.version_info < (3,11))"
if errorlevel 1 goto :failed
%PY% -I -S -B -X utf8 check.py
if errorlevel 1 goto :failed
%PY% -I -S -B -X utf8 trace.py exchange.json
if errorlevel 1 goto :failed
%PY% -I -S -B -X utf8 lab.py run A17.json
if errorlevel 1 goto :failed
%PY% -I -S -B -X utf8 lab.py list
if errorlevel 1 goto :failed
echo See the printed report path. Local practice only.
popd
pause
exit /b 0
:failed
echo STOP. Check Python 3.11+, local NTFS, and the error above. See OFFLINE.md.
popd
pause
exit /b 1
