@echo off
:: Copyright © 2026 AKS ONE CI
:: Licensed under the Apache License, Version 2.0 (the "License");
:: you may not use this file except in compliance with the License.
:: You may obtain a copy of the License at
::
::     http://www.apache.org/licenses/LICENSE-2.0
::
:: Unless required by applicable law or agreed to in writing, software
:: distributed under the License is distributed on an "AS IS" BASIS,
:: WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
:: See the License for the specific language governing permissions and
:: limitations under the License.

:: Configure prompt window
title A.K.S NEWS TECHNOLOGY ULTIMATE BOX - Outil d'optimisation
mode con: cols=90 lines=30
color 0A

:: Ensure UTF-8 character encoding (for accents like é, à, etc.)
chcp 65001 >nul

:: Check for administrative rights
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ==============================================================================
    echo  [ERREUR] Ce script nécessite des privilèges d'administrateur.
    echo  Tentative de relance automatique en mode Administrateur...
    echo ==============================================================================
    powershell -Command "Start-Process '%~fnx0' -Verb RunAs"
    exit /b
)

:MENU
cls
echo =================================================================================
echo                      A.K.S NEWS TECHNOLOGY ULTIMATE BOX
echo                    Motto: "Union, Discipline, Travail"
echo =================================================================================
echo  Contact/Support:
echo    WhatsApp : +225 0101521947
echo    E-mail   : aksnewtechnology@gmail.com
echo =================================================================================
echo.
echo   [1] Nettoyer les fichiers temporaires (Temp, Prefetch, Log)
echo   [2] Réparer Windows (Analyse et réparation système SFC)
echo   [3] Réparer l'image Windows (DISM /RestoreHealth)
echo   [4] Désinstaller les applications préinstallées inutiles (Bloatware)
echo   [5] Ouvrir le Gestionnaire des tâches
echo   [6] Ouvrir une invite de commandes PowerShell (Admin)
echo   [7] Afficher les informations système détaillées
echo   [8] Quitter l'outil
echo.
echo =================================================================================
set /p choix=Veuillez choisir une option (1-8) :

if "%choix%"=="1" goto TEMP
if "%choix%"=="2" goto SFC
if "%choix%"=="3" goto DISM
if "%choix%"=="4" goto BLOAT
if "%choix%"=="5" goto TASK
if "%choix%"=="6" goto CMD
if "%choix%"=="7" goto INFO
if "%choix%"=="8" goto EXIT

echo.
echo [!] Choix invalide. Veuillez entrer un nombre entre 1 et 8.
timeout /t 2 >nul
goto MENU

:TEMP
cls
echo =================================================================================
echo               NETTOYAGE DES FICHIERS TEMPORAIRES ET CACHES
echo =================================================================================
echo.
echo Nettoyage en cours... Veuillez patienter.
echo.

:: Clean local temp
echo [*] Nettoyage du dossier temporaire de l'utilisateur (%temp%)...
del /f /s /q "%temp%\*.*" >nul 2>&1
for /d %%p in ("%temp%\*") do rmdir /s /q "%%p" >nul 2>&1

:: Clean system temp
echo [*] Nettoyage du dossier temporaire système (%SystemRoot%\Temp)...
del /f /s /q "%SystemRoot%\Temp\*.*" >nul 2>&1
for /d %%p in ("%SystemRoot%\Temp\*") do rmdir /s /q "%%p" >nul 2>&1

:: Clean prefetch
echo [*] Nettoyage du dossier Prefetch (%SystemRoot%\Prefetch)...
del /f /s /q "%SystemRoot%\Prefetch\*.*" >nul 2>&1
for /d %%p in ("%SystemRoot%\Prefetch\*") do rmdir /s /q "%%p" >nul 2>&1

:: Clean windows update cache
echo [*] Nettoyage du cache de Windows Update (SoftwareDistribution)...
net stop wuauserv >nul 2>&1
del /f /s /q "%SystemRoot%\SoftwareDistribution\Download\*.*" >nul 2>&1
for /d %%p in ("%SystemRoot%\SoftwareDistribution\Download\*") do rmdir /s /q "%%p" >nul 2>&1
net start wuauserv >nul 2>&1

echo.
echo [✔] Nettoyage terminé avec succès !
echo.
pause
goto MENU

:SFC
cls
echo =================================================================================
echo                  RÉPARATION DU SYSTÈME (SFC /SCANNOW)
echo =================================================================================
echo.
echo Exécution de l'utilitaire System File Checker (SFC).
echo Cette opération peut prendre plusieurs minutes.
echo.
sfc /scannow
echo.
echo [✔] Analyse SFC terminée.
echo.
pause
goto MENU

:DISM
cls
echo =================================================================================
echo                 RÉPARATION DE L'IMAGE WINDOWS (DISM)
echo =================================================================================
echo.
echo Exécution de DISM (Deployment Image Servicing and Management).
echo Connexion Internet recommandée pour réparer l'image en ligne.
echo.
DISM /Online /Cleanup-Image /RestoreHealth
echo.
echo [✔] Restauration DISM terminée.
echo.
pause
goto MENU

:BLOAT
cls
echo =================================================================================
echo               DÉSINSTALLATION DES APPLICATIONS PRÉINSTALLÉES (BLOATWARE)
echo =================================================================================
echo.
echo Attention : Cette action va désinstaller certaines applications Microsoft intégrées
echo non essentielles comme Xbox App, 3D Builder, Skype App, Solitaire, etc.
echo.
set /p confirm=Voulez-vous continuer ? (O/N) :
if /i "%confirm%" neq "O" (
    echo Opération annulée par l'utilisateur.
    timeout /t 2 >nul
    goto MENU
)

echo.
echo [!] Suppression de Xbox App...
powershell -ExecutionPolicy Bypass -Command "Get-AppxPackage *Xbox* | Remove-AppxPackage" >nul 2>&1
echo [!] Suppression de 3D Builder...
powershell -ExecutionPolicy Bypass -Command "Get-AppxPackage *3dbuilder* | Remove-AppxPackage" >nul 2>&1
echo [!] Suppression de Skype...
powershell -ExecutionPolicy Bypass -Command "Get-AppxPackage *skypeapp* | Remove-AppxPackage" >nul 2>&1
echo [!] Suppression de MSN Weather...
powershell -ExecutionPolicy Bypass -Command "Get-AppxPackage *bingweather* | Remove-AppxPackage" >nul 2>&1
echo [!] Suppression de Solitaire Collection...
powershell -ExecutionPolicy Bypass -Command "Get-AppxPackage *solitairecollection* | Remove-AppxPackage" >nul 2>&1

echo.
echo [✔] Opération de nettoyage terminée.
echo.
pause
goto MENU

:TASK
cls
echo =================================================================================
echo                     OUVERTURE DU GESTIONNAIRE DES TÂCHES
echo =================================================================================
echo.
echo Lancement du Gestionnaire des tâches...
start taskmgr
timeout /t 2 >nul
goto MENU

:CMD
cls
echo =================================================================================
echo                    OUVERTURE DE L'INVITE DE COMMANDES ADMIN
echo =================================================================================
echo.
echo Lancement d'une nouvelle session PowerShell en tant qu'Administrateur...
start powershell -Verb RunAs
timeout /t 2 >nul
goto MENU

:INFO
cls
echo =================================================================================
echo                         INFORMATIONS SYSTÈME
echo =================================================================================
echo.
echo Collecte des informations système... Veuillez patienter.
echo.
systeminfo | findstr /B /C:"Nom de l'hôte" /C:"Nom du système" /C:"Version du système" /C:"Fabricant du système" /C:"Modèle du système" /C:"Type du système" /C:"Processeur(s)" /C:"Mémoire physique totale"
if %errorLevel% neq 0 (
    :: Fallback to english keys if French systeminfo strings didn't match perfectly
    systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Manufacturer" /C:"System Model" /C:"System Type" /C:"Processor(s)" /C:"Total Physical Memory"
)
echo.
echo ---------------------------------------------------------------------------------
echo Liste des disques disponibles :
wmic logicaldisk get deviceid, volumename, size, freespace
echo.
pause
goto MENU

:EXIT
cls
echo =================================================================================
echo     Merci d'utiliser A.K.S NEWS TECHNOLOGY ULTIMATE BOX !
echo     Motto: "Union, Discipline, Travail"
echo =================================================================================
timeout /t 3 >nul
exit /b
