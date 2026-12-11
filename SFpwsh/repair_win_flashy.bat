@echo off
title @CoNNeC SFautomate @CoNNeC
color 0A

:: ================================================================
::   @CoNNeC SFautomate @CoNNeC  -  One-Click Windows Repair
::   Runs DISM first, then SFC, with banners and a proper goodbye.
:: ================================================================

:: --- Step 0: Self-elevate to Administrator ---
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo   [!] Admin rights needed - relaunching with UAC prompt...
    powershell -NoProfile -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

cls
echo.
echo   ===============================================================
echo    *#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*
echo    #@                                                         @#
echo    #@       @CoNNeC   S F A U T O M A T E   @CoNNeC           @#
echo    #@       ---- One-Click Windows Repair Tool ----           @#
echo    #@                                                         @#
echo    *#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*#*
echo   ===============================================================

:: --- flash the screen colours 3 times ---
for /L %%i in (1,1,3) do (
    color 0B
    timeout /t 1 /nobreak >nul
    color 0A
    timeout /t 1 /nobreak >nul
)

echo.
echo   ===============================================================
echo        [1/2]  STARTING DISM - built-in Windows tool that        
echo          finds and fixes broken system files, no risk,  
echo                just Windows repairing itself.    
echo   ===============================================================
echo.

DISM /Online /Cleanup-Image /RestoreHealth

echo.
echo   ===============================================================
echo                     [1/2]  DISM FINISHED
echo   ===============================================================

timeout /t 2 /nobreak >nul

echo.
echo   ===============================================================
echo     [2/2]  STARTING SFC Windows System File Checker utility
echo     scans for and repairs corrupted or missing system files
echo   ===============================================================
echo.

sfc /scannow

echo.
echo   ===============================================================
echo                 @CoNNeC SFautomate @CoNNeC
echo             [2/2]  DISM ^& SFC FINISHED -- ALL DONE!
echo             Windows thanks you for the spa treatment.
echo   ===============================================================

color 0F
echo.
set /p bye="   gently press the enter key to close... "
exit /b
