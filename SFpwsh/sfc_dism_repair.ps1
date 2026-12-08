# Repair-Windows.ps1
# Run as Administrator: SFC first, then DISM.

#Requires -RunAsAdministrator

$ErrorActionPreference = 'Continue'

Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host " Windows Repair: SFC followed by DISM" -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# ---------- Step 1: System File Checker ----------
Write-Host "STEP 1: Running System File Checker (sfc /scannow)..." -ForegroundColor Yellow
Write-Host "This may take several minutes. Please wait..." -ForegroundColor Yellow
Write-Host ""

sfc /scannow

Write-Host ""
Write-Host "STEP 1 COMPLETE: System File Checker has finished." -ForegroundColor Green
Write-Host ""

# ---------- Step 2: DISM health restore ----------
Write-Host "STEP 2: Running DISM component-store repair..." -ForegroundColor Yellow
Write-Host "DISM /Online /Cleanup-Image /RestoreHealth" -ForegroundColor Yellow
Write-Host "This can take longer than SFC. Please wait..." -ForegroundColor Yellow
Write-Host ""

DISM /Online /Cleanup-Image /RestoreHealth

Write-Host ""
Write-Host "STEP 2 COMPLETE: DISM has finished." -ForegroundColor Green
Write-Host ""

Write-Host "Both repair scans have completed." -ForegroundColor Cyan
Write-Host "Review the output above for any errors or repair messages." -ForegroundColor Cyan
Write-Host ""

Read-Host "Press Enter to close this window"