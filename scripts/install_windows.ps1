param(
    [string]$InstallRoot = "$env:USERPROFILE\AnimationStudio",
    [string]$BlenderVersion = ""
)
$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$addonSource = Join-Path $repoRoot "blender_addon"
$requiredFiles = @(
    "animation_studio_v13.py",
    "animation_studio_v14_controls.py"
)
foreach ($file in $requiredFiles) {
    $path = Join-Path $addonSource $file
    if (-not (Test-Path $path)) { throw "Fichier requis introuvable : $path" }
}

Write-Host "Préparation de $InstallRoot" -ForegroundColor Cyan
@("projects", "renders", "assets", "exports") | ForEach-Object {
    New-Item -ItemType Directory -Force -Path (Join-Path $InstallRoot $_) | Out-Null
}

$blenderBase = Join-Path $env:APPDATA "Blender Foundation\Blender"
if (-not (Test-Path $blenderBase)) {
    throw "Blender ne semble pas installé pour cet utilisateur. Installe Blender une première fois, puis relance ce script."
}
$versions = Get-ChildItem -Path $blenderBase -Directory | Where-Object {
    $_.Name -match '^\d+\.\d+$'
}
if ($BlenderVersion) {
    $versions = $versions | Where-Object { $_.Name -eq $BlenderVersion }
}
if (-not $versions) {
    throw "Aucune version Blender correspondante trouvée. Vérifie BlenderVersion ou démarre Blender une fois."
}

foreach ($version in $versions) {
    $addonDir = Join-Path $version.FullName "scripts\addons"
    New-Item -ItemType Directory -Force -Path $addonDir | Out-Null
    foreach ($file in $requiredFiles) {
        Copy-Item -Force (Join-Path $addonSource $file) (Join-Path $addonDir $file)
    }
    Write-Host "Extensions copiées pour Blender $($version.Name) : $addonDir" -ForegroundColor Green
}

Write-Host ""
Write-Host "Installation des fichiers terminée." -ForegroundColor Green
Write-Host "Dans Blender, active Animation Studio V13 puis Animation Studio V14 dans Préférences > Add-ons/Extensions."
Write-Host "V14 complète V13 : crée d'abord le rig V13 avant d'utiliser les contrôleurs V14."
Write-Host "Aucune dépendance Python tierce n'est nécessaire : les scripts utilisent l'API intégrée de Blender."
