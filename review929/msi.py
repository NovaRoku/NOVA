from pathlib import Path
from uuid import uuid5,NAMESPACE_URL
files=[]
refs=[]
for i,f in enumerate(sorted(Path('pc').iterdir())):
 if not f.is_file() or f.name=='pc-release.json':continue
 guid=uuid5(NAMESPACE_URL,'https://github.com/NovaRoku/NOVA/windows/'+f.name)
 files.append(f'<Component Id="Part{i}" Guid="{guid}" Win64="yes"><File Id="File{i}" Source="pc\\{f.name}"/><RegistryValue Root="HKCU" Key="Software\\NovaRoku\\NovaHub\\Files" Name="{f.name}" Type="integer" Value="1" KeyPath="yes"/></Component>')
 refs.append(f'<ComponentRef Id="Part{i}"/>')
xml=r'''<?xml version="1.0" encoding="UTF-8"?>
<Wix xmlns="http://schemas.microsoft.com/wix/2006/wi">
<Product Id="*" Name="Nova Hub" Language="1033" Version="9.29.1" Manufacturer="NovaRoku" UpgradeCode="2D920DED-D433-45A9-8467-F9569E91BF9F">
<Package InstallerVersion="500" Compressed="yes" InstallScope="perUser" InstallPrivileges="limited" Platform="x64"/>
<MajorUpgrade DowngradeErrorMessage="A newer Nova Hub is installed. Use Update Center."/>
<MediaTemplate EmbedCab="yes"/>
<Icon Id="Nova.ico" SourceFile="pc\nova.ico"/>
<Property Id="ARPPRODUCTICON" Value="Nova.ico"/>
<Property Id="ARPURLINFOABOUT" Value="https://github.com/NovaRoku/NOVA"/>
<Property Id="PYHOME" Secure="yes">
<RegistrySearch Id="UserPython" Root="HKCU" Key="Software\Python\PythonCore\3.12\InstallPath" Type="directory" Win64="yes"/>
<RegistrySearch Id="SystemPython" Root="HKLM" Key="Software\Python\PythonCore\3.12\InstallPath" Type="directory" Win64="yes"/>
</Property>
<Condition Message="Install 64-bit Python 3.12 from python.org for this user or all users, then open Nova Hub Setup again.">Installed OR PYHOME</Condition>
<Directory Id="TARGETDIR" Name="SourceDir">
<Directory Id="LocalAppDataFolder"><Directory Id="Vendor" Name="NovaRoku"><Directory Id="INSTALLFOLDER" Name="Nova">
@FILES@
</Directory></Directory></Directory>
<Directory Id="ProgramMenuFolder">
<Component Id="Menu" Guid="42FDA95F-12A8-48D9-858A-C227246ED23A" Win64="yes">
<RemoveFolder Id="CleanApp" Directory="INSTALLFOLDER" On="uninstall"/>
<RemoveFolder Id="CleanVendor" Directory="Vendor" On="uninstall"/>
<Shortcut Id="Launch" Name="Nova Hub" Target="[PYHOME]pythonw.exe" Arguments="&quot;[INSTALLFOLDER]Nova_App.pyw&quot;" WorkingDirectory="INSTALLFOLDER" Icon="Nova.ico"/>
<RegistryValue Root="HKCU" Key="Software\NovaRoku\NovaHub" Name="Installed" Type="integer" Value="1" KeyPath="yes"/>
</Component></Directory>
</Directory>
<Feature Id="Complete" Title="Nova Hub" Level="1"><ComponentRef Id="Menu"/>@REFS@</Feature>
<Property Id="WIXUI_INSTALLDIR" Value="INSTALLFOLDER"/>
<UI><UIRef Id="WixUI_InstallDir"/>
<Publish Dialog="WelcomeDlg" Control="Next" Event="NewDialog" Value="VerifyReadyDlg" Order="10">NOT Installed</Publish>
<Publish Dialog="VerifyReadyDlg" Control="Back" Event="NewDialog" Value="WelcomeDlg" Order="10">NOT Installed</Publish>
</UI>
</Product></Wix>'''
Path('Nova.wxs').write_text(xml.replace('@FILES@','\n'.join(files)).replace('@REFS@',''.join(refs)))

