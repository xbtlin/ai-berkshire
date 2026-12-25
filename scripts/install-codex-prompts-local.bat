@echo off
setlocal

for %%I in ("%~dp0..") do set "ROOT=%%~fI"

if defined CODEX_LOCAL_PROMPTS_DIR (
  set "DEST=%CODEX_LOCAL_PROMPTS_DIR%"
) else (
  set "DEST=%ROOT%\.agents\prompts"
)

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  set "PY=py -3"
) else (
  set "PY=python"
)

%PY% "%ROOT%\scripts\sync-codex-prompts.py"
if errorlevel 1 exit /b %ERRORLEVEL%

if not exist "%DEST%" mkdir "%DEST%"
if errorlevel 1 exit /b %ERRORLEVEL%

copy /Y "%ROOT%\codex-prompts\*.md" "%DEST%\" >nul
if errorlevel 1 exit /b %ERRORLEVEL%

echo Installed Codex slash prompts to %DEST% (repo-local)
echo Restart Codex to pick up new slash prompts.
