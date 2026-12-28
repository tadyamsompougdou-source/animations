param(
    [string]$InstallRoot = "$env:USERPROFILE\AnimationStudio",
    [string]$BlenderVersion = ""
)
$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$addonSource = Join-Path $repoRoot "blender_addon"
$requiredFiles = @(
    "animation_studio_v13.py",
    "animation_studio_v14_controls.py",
    "animation_studio_v15_advanced_controls.py",
    "animation_studio_v16_deformation.py",
    "animation_studio_v17_lipsync.py",
    "animation_studio_v18_production.py",
    "animation_studio_v19_foot_audio.py",
    "animation_studio_v20_retarget.py",
    "animation_studio_v21_face_controls.py"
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
if (-not (Test-Path $blenderBase)) { throw "Blender ne semble pas installé. Installe-le puis relance ce script." }
$versions = @(Get-ChildItem -Path $blenderBase -Directory | Where-Object { $_.Name -match '^\d+\.\d+$' })
if ($BlenderVersion) { $versions = @($versions | Where-Object { $_.Name -eq $BlenderVersion }) }
if ($versions.Count -eq 0) { throw "Aucune version Blender correspondante trouvée. Démarre Blender une fois ou vérifie BlenderVersion." }
foreach ($version in $versions) {
    $addonDir = Join-Path $version.FullName "scripts\addons"
    New-Item -ItemType Directory -Force -Path $addonDir | Out-Null
    foreach ($file in $requiredFiles) {
        Copy-Item -Force (Join-Path $addonSource $file) (Join-Path $addonDir $file)
    }
    Write-Host "Extensions copiées pour Blender $($version.Name) : $addonDir" -ForegroundColor Green
}
Write-Host "Installation des fichiers terminée."
Write-Host "Active V13 à V21 dans Blender."
Write-Host "Ordre : V13, V14, V15, V16, V17, V18, V19, V20, V21."
Write-Host "Aucun paquet Python tiers requis. TTS facultatif : scripts\tts_offline.ps1."
