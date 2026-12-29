$ErrorActionPreference='Stop'
$bin=Join-Path $env:WIX 'bin'
python review928/msi.py
if ($LASTEXITCODE) {throw 'Manifest generation failed'}
& "$bin\candle.exe" -nologo Nova.wxs
if ($LASTEXITCODE) {throw 'Compilation failed'}
$msi='Nova_Hub_9.28.1_x64.msi'
& "$bin\light.exe" -nologo -ext WixUIExtension -o $msi Nova.wixobj
if ($LASTEXITCODE) {throw 'Linking failed'}
if (!(Get-MpComputerStatus).AntivirusEnabled) {throw 'Defender unavailable'}
Start-MpScan -ScanType CustomScan -ScanPath (Resolve-Path $msi).Path
if (!(Test-Path $msi) -or @(Get-MpThreatDetection | Where-Object { $_.Resources -match 'Nova_Hub_9.28.1' }).Count) {throw 'Review Defender results'}
Get-FileHash $msi | Format-List
$root="$env:LOCALAPPDATA\NovaRoku\Nova"
$shortcut=Join-Path ([Environment]::GetFolderPath('Programs')) 'Nova Hub.lnk'
function Test-Installer($op){
 $p=Start-Process msiexec.exe -ArgumentList "$op $msi /qn /norestart /l*v check.log" -Wait -PassThru
 if ($p.ExitCode) {
  Select-String -Path check.log -Pattern 'Error [0-9]|Return value 3|PYHOME|Install 64-bit|failed' | Select-Object -Last 14
  throw "MSI returned $($p.ExitCode)"
 }
}
Test-Installer '/i'
if (!(Test-Path $shortcut)) {throw 'Start menu entry missing'}
$link=(New-Object -ComObject WScript.Shell).CreateShortcut($shortcut)
Write-Host "Installed shortcut: $($link.TargetPath) $($link.Arguments)"
if (!(Test-Path $link.TargetPath) -or $link.Arguments -ne ('"'+$root+'\Nova_App.pyw"')) {throw 'Invalid shortcut'}
foreach($f in Get-ChildItem pc -File | Where-Object Name -ne 'pc-release.json'){
 if ((Get-FileHash $f.FullName).Hash -ne (Get-FileHash (Join-Path $root $f.Name)).Hash) {throw 'File mismatch'}
}
Set-Content "$root\keep.txt" 'user file'
Test-Installer '/x'
if ((Test-Path $shortcut) -or (Test-Path "$root\Nova_App.pyw") -or !(Test-Path "$root\keep.txt")) {throw 'Uninstall check failed'}
Write-Host 'PASS Defender, install, Start menu, file verification, removal and user file preservation'
