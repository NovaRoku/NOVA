$ErrorActionPreference='Stop'
$bin=Join-Path $env:WIX 'bin'
python review930/msi.py
if ($LASTEXITCODE) {throw 'Manifest generation failed'}
& "$bin\candle.exe" -nologo Nova.wxs
if ($LASTEXITCODE) {throw 'Compilation failed'}
$msi='Nova_Hub_9.30.1_x64.msi'
& "$bin\light.exe" -nologo -ext WixUIExtension -o $msi Nova.wixobj
if ($LASTEXITCODE) {throw 'Linking failed'}
if (!(Get-MpComputerStatus).AntivirusEnabled) {throw 'Defender unavailable'}
Start-MpScan -ScanType CustomScan -ScanPath (Resolve-Path $msi).Path
if (!(Test-Path $msi) -or @(Get-MpThreatDetection | Where-Object { $_.Resources -match 'Nova_Hub_9.30.1' }).Count) {throw 'Review Defender results'}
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
$exe='NovaHub-Setup-9.30.1.exe'
& "$bin\candle.exe" -nologo -ext WixBalExtension review930\Bundle.wxs
if ($LASTEXITCODE) {throw 'Setup compilation failed'}
& "$bin\light.exe" -nologo -ext WixBalExtension -o $exe Bundle.wixobj
if ($LASTEXITCODE) {throw 'Setup linking failed'}
Start-MpScan -ScanType CustomScan -ScanPath (Resolve-Path $exe).Path
if (!(Test-Path $exe) -or @(Get-MpThreatDetection | Where-Object { $_.Resources -match 'NovaHub-Setup' }).Count) {throw 'Review Defender results'}
Get-FileHash $exe | Format-List
Add-Type -AssemblyName System.Drawing
$icon=[Drawing.Icon]::ExtractAssociatedIcon((Resolve-Path $exe).Path)
if (!$icon) {throw 'No executable icon'}
Write-Host "Nova Hub icon $($icon.Width)x$($icon.Height)"
foreach($op in @('install','uninstall')){
 $p=Start-Process (Resolve-Path $exe).Path -ArgumentList "/$op /quiet /norestart /log bundle.log" -PassThru -Wait
 if ($p.ExitCode) {Get-Content bundle.log -Tail 14;throw "Setup $op failed $($p.ExitCode)"}
 if ((Test-Path $shortcut) -ne ($op -eq 'install')) {throw 'Wrong shortcut state'}
}
Write-Host 'PASS Nova Hub EXE setup and uninstall'
