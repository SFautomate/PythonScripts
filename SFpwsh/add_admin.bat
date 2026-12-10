@echo off
rem stop the console from echoing every command before running it (command prompt only)


rem any environment variable changes stay inside this script and don't leak into the user's session
setlocal


rem Try to run "net session".
rem It succeeds only when the script has administrator rights.
rem The output and error messages are sent to the null device.
rem This hides them while preserving the exit code.
net session >nul 2>&1


rem Checks the exit code (%errorlevel%) from the previous command.
if %errorlevel% neq 0 (


    echo Requesting administrator rights...
    rem powershell          Starts PowerShell.
    rem -NoProfile          tells not to load your personal profile, making startup faster and predictable.
    rem -Command "..."      runs the PowerShell command inside the quotes.
    rem Start-Process       starts a new program or file
    rem -FilePath '%~f0'    Says which file to start: this batch file itself
    rem -Verb RunAs         start it using Windows' Run as administrator action
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)


rem At this point, the script should be running as Administrator.


rem powershell                  Starts PowerShell.
rem -NoProfile                  skips the user's PowerShell startup settings.
rem -ExecutionPolicy Bypass     allows the PowerShell code in this file to run.
rem %~dp0                       means "the same folder as this .bat file."
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0add_admin.ps1"


rem Wait before the console window closes.
pause
rem End the batch script.
exit /b