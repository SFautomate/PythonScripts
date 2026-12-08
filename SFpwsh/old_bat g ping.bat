@echo off
:loop
ping -n 1 g.co
timeout /t 5 >nul
goto loop