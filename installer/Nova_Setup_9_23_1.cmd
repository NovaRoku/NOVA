@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Nova Setup 9.23.1
cd /d "%SystemRoot%\System32"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
set "NOVA_DIR=%LOCALAPPDATA%\NovaRoku\Nova"
echo.
echo   NOVA    /    Windows Setup 9.23.1
echo   This installs the Nova PC app and Roku ZIP for your user.
echo   No website will be published without your approval.
echo.
"%PS%" -NoLogo -NoProfile -Command "$ErrorActionPreference='Stop';try{$r=Invoke-RestMethod 'http://127.0.0.1:8765/api/desktop/health' -TimeoutSec 2;if($r.app -eq 'Nova'){Start-Process 'http://127.0.0.1:8765/';exit 10}}catch{};exit 0"
if errorlevel 10 goto running
if errorlevel 1 goto fail
if exist "%NOVA_DIR%\Nova_App.pyw" goto existing
if exist "%NOVA_DIR%" goto occupied
echo   Checking Python...
call :python
if not errorlevel 1 goto download
echo   Installing Python 3.12 with Windows Package Manager. Review any prompts.
if not exist "%LOCALAPPDATA%\Microsoft\WindowsApps\winget.exe" goto nopy
"%LOCALAPPDATA%\Microsoft\WindowsApps\winget.exe" install --exact --id Python.Python.3.12 --source winget --scope user
set "PATH=%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Launcher;%PATH%"
call :python
if errorlevel 1 goto nopy
:download
echo   Installing the verified Nova release...
"%PS%" -NoLogo -NoProfile -Command "$ErrorActionPreference='Stop';$root=$env:NOVA_DIR;$parent=Split-Path $root;[void][IO.Directory]::CreateDirectory($parent);$tmp=Join-Path $parent ([Guid]::NewGuid().ToString('N'));[void][IO.Directory]::CreateDirectory($tmp);try{$zip=Join-Path $tmp 'nova.zip';$stage=Join-Path $tmp 'stage';[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12;$ProgressPreference='SilentlyContinue';Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/NovaRoku/NOVA/releases/download/9.23.1/Nova_PC_9_23_1.novapcupdate' -OutFile $zip;if((Get-FileHash -Algorithm SHA256 -LiteralPath $zip).Hash -ne '804622e0220b08fd8f669a04a9133533dcb7a29fbb25d55fe2b7307210349206'){throw 'The release checksum did not match. Installation stopped.'};Expand-Archive -LiteralPath $zip -DestinationPath $stage;if(!(Test-Path -LiteralPath (Join-Path $stage 'Install_Nova_Desktop.cmd'))){throw 'Incomplete release'};[IO.Directory]::Move($stage,$root)}finally{Remove-Item -Recurse -LiteralPath $tmp -Force}"
if errorlevel 1 goto fail
:existing
echo   Creating Nova shortcuts and opening Setup guide...
cd /d "%NOVA_DIR%" || goto fail
call Install_Nova_Desktop.cmd
exit /b %errorlevel%
:python
py -3 -c "import sys,venv,sqlite3;sys.exit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
if not errorlevel 1 exit /b 0
python -c "import sys,venv,sqlite3;sys.exit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
exit /b %errorlevel%
:running
echo   Nova is already running. In Update Center, click Check now, then Install and restart.
echo   Your existing installation has been left in place.
pause
exit /b 0
:occupied
echo   A folder already exists at "%NOVA_DIR%". Nothing was overwritten.
goto fail
:nopy
echo   Install 64-bit Python 3.12 from python.org with the Launcher, then rerun setup.
:fail
echo   Setup did not finish. Review the message above.
pause
exit /b 1
