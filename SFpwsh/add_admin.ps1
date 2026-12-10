# Set the error action preference to stop on any error
$ErrorActionPreference = 'Stop'
# --- Add a local admin user for remote access ---
$name = 'admin'

# --- Create the user (idempotent: skips if it already exists) ---
if (Get-LocalUser -Name $name -ErrorAction SilentlyContinue) {
    Write-Host "[=] User '$name' already exists - skipping creation." -ForegroundColor Yellow
} else {
    $secPw = ConvertTo-SecureString 'gillian' -AsPlainText -Force
    New-LocalUser -Name $name -Password $secPw -FullName $name -Description 'admin' -ErrorAction Stop | Out-Null
    Write-Host "[+] User '$name' created." -ForegroundColor Green
}

# --- Modern replacement for the deprecated wmic line ---
Set-LocalUser -Name $name -PasswordNeverExpires $true
Write-Host "[+] 'Password never expires' set for '$name'." -ForegroundColor Green

# --- Add to the Administrators group, language-independent via SID ---
# S-1-5-32-544 = built-in Administrators group on EVERY Windows language
$sid   = [Security.Principal.SecurityIdentifier]'S-1-5-32-544'
# Get the group object for logging purposes
$group = Get-LocalGroup -SID $sid
try {
    # Add the user to the group (idempotent: skips if already a member)
    Add-LocalGroupMember -SID $sid -Member $name -ErrorAction Stop
    # Log success
    Write-Host "[+] Added '$name' to group '$($group.Name)'." -ForegroundColor Green

} catch {
    # Benign case: member already in the group (common on re-run) -> yellow note
    if ($_.Exception.Message -match 'already a member|bereits') {
        # Log that the user is already a member of the group
        Write-Host "[=] '$name' is already a member of '$($group.Name)' - nothing to do." -ForegroundColor Yellow

    } else {
        # Genuine failure -> red, with full context for troubleshooting
        Write-Host "[!] Failed to add '$name' to group '$($group.Name)' ($($sid.Value))." -ForegroundColor Red
        # Log the exception message for troubleshooting
        Write-Host "    $($_.Exception.Message)" -ForegroundColor Red
    }
}

# --- Final message ---
Write-Host ''
Write-Host 'Done. You can close this window.' -ForegroundColor Cyan