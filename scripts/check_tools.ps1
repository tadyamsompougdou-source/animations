Write-Host "=== Diagnostic Animation Studio ===" -ForegroundColor Cyan
$blender = Get-Command blender -ErrorAction SilentlyContinue
if ($blender) {
    Write-Host "Blender trouvé : $($blender.Source)" -ForegroundColor Green
    & $blender.Source --version
} else {
    Write-Host "Blender introuvable dans PATH." -ForegroundColor Yellow
}
$rhubarb = Get-Command rhubarb -ErrorAction SilentlyContinue
if ($rhubarb) { Write-Host "Rhubarb trouvé : $($rhubarb.Source)" -ForegroundColor Green }
else { Write-Host "Rhubarb absent (optionnel)." -ForegroundColor DarkYellow }
Write-Host "Aucun programme ni modèle n'a été téléchargé ou installé."
