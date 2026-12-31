@echo off
setlocal

for %%I in ("%~dp0..") do set "ROOT=%%~fI"

set "LOCAL=0"
set "FORCE=0"

:parse
if "%~1"=="" goto parsed
if /I "%~1"=="--local" (
  set "LOCAL=1"
) else if /I "%~1"=="--force" (
  set "FORCE=1"
) else if /I "%~1"=="-h" (
  goto usage
) else if /I "%~1"=="--help" (
  goto usage
) else (
  echo Unknown option: %~1 1>&2
  goto usage_error
)
shift
goto parse

:usage
echo Usage: %~nx0 [--local] [--force]
echo   --local   Install to .\.agents\skills instead of %%USERPROFILE%%\.codex\skills
echo   --force   Overwrite skills that already exist with the same name
exit /b 0

:usage_error
echo Usage: %~nx0 [--local] [--force]
exit /b 2

:parsed
if "%LOCAL%"=="1" (
  set "DEST=%ROOT%\.agents\skills"
) else (
  if defined CODEX_HOME (
    set "DEST=%CODEX_HOME%\skills"
  ) else (
    set "DEST=%USERPROFILE%\.codex\skills"
  )
)

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  set "PY=py -3"
) else (
  set "PY=python"
)

%PY% "%ROOT%\scripts\sync-codex-skills.py"
if errorlevel 1 exit /b %ERRORLEVEL%

if not exist "%DEST%" mkdir "%DEST%"
if errorlevel 1 exit /b %ERRORLEVEL%

set "SKIPPED=0"
for /d %%D in ("%ROOT%\codex-skills\*") do (
  if exist "%DEST%\%%~nxD" (
    if "%FORCE%"=="1" (
      rmdir /s /q "%DEST%\%%~nxD"
      if errorlevel 1 exit /b 1
      xcopy "%%~fD" "%DEST%\%%~nxD\" /E /I /Y >nul
      if errorlevel 1 exit /b 1
    ) else (
      echo Skipped %%~nxD: %DEST%\%%~nxD already exists ^(use --force to overwrite^) 1>&2
      set /a SKIPPED+=1
    )
  ) else (
    xcopy "%%~fD" "%DEST%\%%~nxD\" /E /I /Y >nul
    if errorlevel 1 exit /b 1
  )
)

echo Installed Codex skills to %DEST%
if not "%SKIPPED%"=="0" echo Preserved %SKIPPED% existing skill(s); use --force to overwrite.
echo Run .\scripts\install-codex-prompts.bat if you want slash-command prompts.
echo Restart Codex to pick up new skills.
