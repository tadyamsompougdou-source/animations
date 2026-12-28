param(
    [string]$InstallRoot = "$env:USERPROFILE\AnimationStudio",
    [string]$BlenderVersion = ""
)
$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$addonSource = Join-Path $repoRoot "blender_addon"
$logDir = Join-Path $InstallRoot "logs"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$logFile = Join-Path $logDir "installation.log"
Start-Transcript -Path $logFile -Append | Out-Null

try {
    Write-Host "=== Verification des services necessaires ===" -ForegroundColor Cyan
    if (-not (Get-Command powershell.exe -ErrorAction SilentlyContinue)) {
        throw "Windows PowerShell est introuvable."
    }

    $requiredFiles = @(
        "animation_studio_v13.py",
        "animation_studio_v14_controls.py",
        "animation_studio_v15_advanced_controls.py",
        "animation_studio_v16_deformation.py",
        "animation_studio_v17_lipsync.py",
        "animation_studio_v18_production.py",
        "animation_studio_v19_foot_audio.py",
        "animation_studio_v20_retarget.py",
        "animation_studio_v21_face_controls.py",
        "animation_studio_assistant.py"
    )
    foreach ($file in $requiredFiles) {
        $path = Join-Path $addonSource $file
        if (-not (Test-Path $path)) { throw "Fichier du projet manquant : $path. Extrais le ZIP complet." }
    }

    @("projects", "renders", "assets", "exports", "logs") | ForEach-Object {
        New-Item -ItemType Directory -Force -Path (Join-Path $InstallRoot $_) | Out-Null
    }

    # Detecter Blender dans les emplacements Windows habituels.
    $blenderExe = $null
    $candidateRoots = @(
        "$env:ProgramFiles\Blender Foundation",
        "${env:ProgramFiles(x86)}\Blender Foundation",
        "$env:LOCALAPPDATA\Programs\Blender Foundation"
    )
    foreach ($root in $candidateRoots) {
        if (Test-Path $root) {
            $found = Get-ChildItem -Path $root -Filter "blender.exe" -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($found) { $blenderExe = $found.FullName; break }
        }
    }

    if (-not $blenderExe) {
        Write-Host "Blender absent : tentative d'installation automatique via winget..." -ForegroundColor Yellow
        $winget = Get-Command winget.exe -ErrorAction SilentlyContinue
        if (-not $winget) {
            Write-Host "winget n'est pas disponible sur ce Windows." -ForegroundColor Yellow
            Write-Host "Ouverture de la page officielle Blender pour installation manuelle." -ForegroundColor Yellow
            Start-Process "https://www.blender.org/download/"
            throw "Installe Blender depuis la page officielle, puis relance INSTALLER_CLIC.bat. Aucun telechargement tiers n'a ete utilise."
        }
        $args = @("install", "--id", "BlenderFoundation.Blender", "--exact", "--silent", "--accept-package-agreements", "--accept-source-agreements")
        $process = Start-Process -FilePath $winget.Source -ArgumentList $args -Wait -PassThru -NoNewWindow
        if ($process.ExitCode -ne 0) {
            throw "L'installation automatique de Blender a echoue (code $($process.ExitCode)). Installe-le depuis https://www.blender.org/download/ puis relance ce fichier."
        }
        foreach ($root in $candidateRoots) {
            if (Test-Path $root) {
                $found = Get-ChildItem -Path $root -Filter "blender.exe" -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
                if ($found) { $blenderExe = $found.FullName; break }
            }
        }
        if (-not $blenderExe) {
            $cmd = Get-Command blender.exe -ErrorAction SilentlyContinue
            if ($cmd) { $blenderExe = $cmd.Source }
        }
        if (-not $blenderExe) { throw "Blender semble installe, mais blender.exe est introuvable. Redemarre Windows puis relance l'installation." }
    }

    Write-Host "Blender detecte : $blenderExe" -ForegroundColor Green
    $blenderBase = Join-Path $env:APPDATA "Blender Foundation\Blender"
    New-Item -ItemType Directory -Force -Path $blenderBase | Out-Null

    $versionOutput = & $blenderExe --version 2>&1 | Select-Object -First 1
    Write-Host "Version : $versionOutput"
    $versionFolders = @(Get-ChildItem -Path $blenderBase -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '^\d+\.\d+$' })
    if ($BlenderVersion) { $versionFolders = @($versionFolders | Where-Object { $_.Name -eq $BlenderVersion }) }

    if ($versionFolders.Count -eq 0) {
        $match = [regex]::Match([string]$versionOutput, '(\d+\.\d+)')
        if (-not $match.Success) { throw "Impossible de determiner la version Blender. Lance Blender une fois puis relance l'installation." }
        $versionName = $match.Groups[1].Value
        $versionFolders = @([pscustomobject]@{ Name = $versionName; FullName = (Join-Path $blenderBase $versionName) })
    }

    foreach ($version in $versionFolders) {
        $addonDir = Join-Path $version.FullName "scripts\addons"
        New-Item -ItemType Directory -Force -Path $addonDir | Out-Null
        foreach ($file in $requiredFiles) {
            Copy-Item -Force (Join-Path $addonSource $file) (Join-Path $addonDir $file)
        }
        Write-Host "Extensions V13 a V21 copiees : $addonDir" -ForegroundColor Green
    }

    Write-Host ""
    Write-Host "Installation terminee. Aucun paquet Python tiers n'est necessaire." -ForegroundColor Green
    Write-Host "Dependances integrees : Python embarque dans Blender, voix TTS SAPI de Windows."
    Write-Host "Outils facultatifs : winget sert uniquement a installer Blender si absent."
    Write-Host "Ouvre Blender et active V13 a V21, puis Assistant central dans Preferences > Add-ons."
    Write-Host "Journal complet : $logFile"
}
catch {
    Write-Host "ECHEC : $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Journal : $logFile" -ForegroundColor Yellow
    exit 1
}
finally {
    Stop-Transcript | Out-Null
}
