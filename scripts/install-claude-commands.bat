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
echo   --local   Install to .\.claude\commands instead of %%USERPROFILE%%\.claude\commands
echo   --force   Overwrite commands that already exist with the same name
exit /b 0

:usage_error
echo Usage: %~nx0 [--local] [--force]
exit /b 2

:parsed
if "%LOCAL%"=="1" (
  set "DEST=%ROOT%\.claude\commands"
) else (
  if defined CLAUDE_COMMANDS_DIR (
    set "DEST=%CLAUDE_COMMANDS_DIR%"
  ) else (
    set "DEST=%USERPROFILE%\.claude\commands"
  )
)

if not exist "%DEST%" mkdir "%DEST%"
if errorlevel 1 exit /b %ERRORLEVEL%

set "SKIPPED=0"
for %%F in ("%ROOT%\skills\*.md") do (
  if exist "%DEST%\%%~nxF" (
    if "%FORCE%"=="1" (
      copy /Y "%%~fF" "%DEST%\%%~nxF" >nul
      if errorlevel 1 exit /b 1
    ) else (
      echo Skipped %%~nxF: %DEST%\%%~nxF already exists ^(use --force to overwrite^) 1>&2
      set /a SKIPPED+=1
    )
  ) else (
    copy /Y "%%~fF" "%DEST%\%%~nxF" >nul
    if errorlevel 1 exit /b 1
  )
)

echo Installed Claude Code commands to %DEST%
if not "%SKIPPED%"=="0" echo Preserved %SKIPPED% existing command(s); use --force to overwrite.
