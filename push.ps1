param(
    [string]$RemoteUrl = "https://github.com/Maybe1Harsh/patient-management-fastapi.git",
    [string]$UserName = "Maybe1Harsh",
    [string]$UserEmail = "harshdesai941@gmail.com"
)

# Set local git identity if provided (omit --global to set only for this repo)
if ($UserName -ne "") {
    git config user.name "$UserName"
    Write-Host "Set git user.name to $UserName"
}
if ($UserEmail -ne "") {
    git config user.email "$UserEmail"
    Write-Host "Set git user.email to $UserEmail"
}

# Stage files
git add .

# Try commit (harmless if nothing to commit)
try {
    git commit -m "Upload to Git" | Out-Null
    Write-Host "Committed changes."
} catch {
    Write-Host "Nothing to commit or commit failed: $_"
}

# Ensure origin remote is set (PowerShell-safe)
$hasOrigin = $false
try {
    git remote get-url origin > $null 2>&1
    if ($LASTEXITCODE -eq 0) { $hasOrigin = $true }
} catch {}

if ($hasOrigin) {
    Write-Host "Removing existing 'origin' remote..."
    try { git remote remove origin } catch {}
}

Write-Host "Adding remote: $RemoteUrl"
git remote add origin $RemoteUrl

# Set branch to main and push
git branch -M main

Write-Host "Pushing to origin main..."
try {
    git push -u origin main
    Write-Host "Pushed to origin/main."
} catch {
    Write-Host "Push failed. If authentication failed, run 'gh auth login' or use a PAT."
    Write-Host $_
}
