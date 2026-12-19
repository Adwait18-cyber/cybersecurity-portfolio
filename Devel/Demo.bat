@echo off
cd /d "%~dp0"
set "runner=py -3"
where py >nul 2>nul || set "runner=python"
set "result=demo-%RANDOM%.jsonl"
%runner% devel.py sample.jsonl -o "%result%" && type "%result%"
pause
