@echo off
title Installation Animation Studio
cd /d "%~dp0"
echo ========================================
echo   INSTALLATION ANIMATION STUDIO
echo ========================================
echo.
if not exist "%~dp0scripts\install_windows.ps1" (
  echo ERREUR : le dossier scripts est introuvable.
  echo Extrais tout le ZIP du projet avant de lancer ce fichier.
  echo.
  pause
  exit /b 1
)
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\install_windows.ps1"
echo.
if errorlevel 1 (
  echo L'installation a rencontre une erreur. Lis le message ci-dessus.
) else (
  echo Installation terminee. Active ensuite les extensions dans Blender.
)
echo.
pause
