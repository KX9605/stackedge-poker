# Run this in PowerShell inside C:\Games\Poker before or after any AI edits
# Usage: .\save-version.ps1 "Added EV streak counter"

param(
    [string]$Message = "Auto-checkpoint before Antigravity update"
)

$timestamp = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
$backupDir = ".\.backups"

if (!(Test-Path $backupDir)) {
    New-Item -ItemType Directory -Path $backupDir | Out-Null
}

# 1. Local file snapshot (instant rollback even offline)
Copy-Item ".\index.html" "$backupDir\index_$timestamp.html"
Write-Host "✓ Local snapshot saved: $backupDir\index_$timestamp.html" -ForegroundColor Green

# 2. Git commit & tag checkpoint (if git is initialized)
if (Test-Path ".git") {
    git add .
    git commit -m "[$timestamp] $Message"
    Write-Host "✓ Git commit recorded: [$timestamp] $Message" -ForegroundColor Cyan
} else {
    Write-Host "! Git not initialized locally. Run 'git init' once to enable full Git history." -ForegroundColor Yellow
}