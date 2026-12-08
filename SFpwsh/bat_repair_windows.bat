@echo off
title Windows Repair - SFC and DISM

REM Check for administrator rights
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo Requesting Administrator permission...
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

cls
echo ==================================================
echo     @CoNNeC SFautomate REPAIR TOOL @CoNNeC
echo ==================================================
echo.
echo This will run:
echo   1. DISM component-store repair
echo   2. System File Checker repair scan
echo.
echo Please do not close this window while it is running.
echo This can take 10 minutes or longer.
echo.
pause

cls
echo ==================================================
echo STEP 1 OF 2: RUNNING DISM REPAIR
echo ==================================================
echo.
echo Working... please wait.
echo.

DISM /Online /Cleanup-Image /RestoreHealth

echo.
echo ==================================================
echo DISM REPAIR COMPLETE
echo ==================================================
echo.
echo Review the messages above. "The operation completed successfully"
echo means DISM finished normally.
echo.
pause

cls
echo ==================================================
echo STEP 2 OF 2: RUNNING SYSTEM FILE CHECKER
echo ==================================================
echo.
echo Working... please wait.
echo.

sfc /scannow

echo.
echo ==================================================
echo SYSTEM FILE CHECKER COMPLETE
echo ==================================================
echo.
echo Review the messages above.
echo.
echo Common SFC results:
echo   - "did not find any integrity violations" = no corrupted protected files found
echo   - "found corrupt files and successfully repaired them" = repairs were made
echo   - "found corrupt files but was unable to fix some" = further troubleshooting may be needed
echo.
echo ==================================================
echo ALL DONE
echo ==================================================
echo.
echo Press Enter to close this window.
pause >nul