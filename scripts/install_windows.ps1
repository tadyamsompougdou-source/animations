param([string]$InstallRoot = "$env:USERPROFILE\AnimationStudio")
$ErrorActionPreference = "Stop"
Write-Host "Préparation de $InstallRoot" -ForegroundColor Cyan
@("projects", "renders", "assets") | ForEach-Object {
    New-Item -ItemType Directory -Force -Path (Join-Path $InstallRoot $_) | Out-Null
}
Write-Host "Dossiers prêts." -ForegroundColor Green
$diagnostic = Join-Path $PSScriptRoot "check_tools.ps1"
if (Test-Path $diagnostic) { & $diagnostic }
Write-Host "Ce script ne télécharge ni n'installe de logiciel." -ForegroundColor Yellow
