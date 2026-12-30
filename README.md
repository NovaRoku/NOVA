# Nova for Windows and Roku

Nova is a personal media hub for a Windows PC and a Roku on the same private network. It runs as a sideloaded development app. It is independent of Roku and is not a Roku Store channel.

## Start here

**Security update** — Unlock the local Control Center with your existing Web owner password. If there is no owner yet, set one on the host PC before giving anyone access. The owner password is separate from website member passwords. Lock the dashboard before handing over your PC. A reload or 30-minute timeout also locks it.

1. On your own Roku, enroll in the [developer program](https://developer.roku.com/dev/docs/developer-setup). Press Home three times, Up twice, then Right, Left, Right, Left, Right. Note the Roku address. Enable the installer, review the agreement, set a developer password and let the Roku restart.
2. **[Download for Windows](https://github.com/NovaRoku/NOVA/releases/download/9.30.1/NovaHub-Setup-9.30.1.exe)**. This per-user installer requires 64-bit Python 3.12 from python.org. It is unsigned and may display Unknown publisher. Only install software from a source you trust. Existing Nova users should stay with Update Center.
3. In the Windows app choose Setup guide → Connect your Roku. Enter the Roku address, then open the developer site to check it. Use the username **rokudev** if prompted. Return to the local Windows app and enter the developer password there. Select First install or Replace and click Install Nova. Replacing affects the existing sideloaded app.
4. On the Roku choose Change address. Enter the PC address shown in the Windows app. Open Live Share and approve the matching digits on your PC.

A Nova Web account opens the guide and local browser player immediately. Your own files stay on your device. The host approves access to shared titles separately. Roku connects to your own Windows library. Web accounts do not sign the Roku into another person's server. Never submit a Roku developer password on a public website.

### Manual download

**[Alternative MSI installer for Windows](https://github.com/NovaRoku/NOVA/releases/download/9.30.1/Nova_Hub_9.30.1_x64.msi)**

This Windows installer contains the PC app, the separate Roku ZIP and these instructions. Existing Nova users can use Update center instead. Only install software and updates from publishers you trust.

## Chess without a PC

After updating the channel, go to My Apps → Chess. Easy, Medium, Hard and 2 players run on Roku even if your PC is off. Use arrows and OK to select a piece and then a green destination. OK on the same piece cancels. Back leaves the board and ends the local game. No offline saves.

## Play another Roku

- Two TVs on one PC can both choose Chess → Online. Pick Quick on both TVs or choose Host and enter the six digits under Join on the other TV. The PC runs this lobby.
- For different homes, the host starts online sharing in Nova Web, copies a chess invite and sends it privately to the guest. This also makes the host’s Nova Web site reachable online. Share the invitation only with a trusted player. Keep the host PC running.
- The guest pastes the invite in Nova Web → Chess Arena → Use friend's lobby. On the paired guest Roku open Chess → Online and wait for Quick, Host and Join. Go back, choose Guest and check that the lobby opens. The guest PC can now shut down. Guest uses a saved player credential limited to that host session. Stopping the host site invalidates it. Set up again after a host restart.
- Quick matches only players on that lobby. Press Play then OK to leave the room. Back returns to the picker and allows rejoining a live room for up to 15 minutes.

## Install game apps

Update PC and Roku once. In Nova Store press Replay, then install Chess Arena, Golf Solitaire or Flip Eight. Open them in My Apps. Chess Arena opens the same chess picker as built-in Chess. Golf Solitaire and Flip Eight need a paired running PC. In Golf, clear exposed cards one rank above or below the waste card. Ace is low. Flip Eight is a two-player tile game. Trap a row of opposing tiles to flip them.

## Other table games

The browser table games and other PC-backed games require the server.

- Chess supports castling, en passant and promotion. Select a piece to highlight legal destinations. Threefold repetition and the 50-move rule automatically draw.
- Four in a Row lets each player drop a tile into a column. Connect four horizontally, vertically or diagonally.
- Card Pairs has eight hidden pairs. Match two cards to play again.

On Roku use arrows and OK. Press Play and confirm to restart, or Back to exit.

## Nova Web • Browser tools

The sidebar includes personal playlists, archive, themes, starter packs and a page creator. Archive hides a shared title for your account only. For access to devices, live sharing or updates, open the corresponding section on a Windows PC with its own Nova app already running. These links connect to that PC over loopback. Public accounts have no control over the host’s devices.

## Nova Web • Host a browser player

PC 9.30.1 includes an optional web player. Roku 9.30 (1) adds games. Your Control Center remains on the host PC. An approved web account has playback access only.

1. On the host PC, unlock Control Center and open Nova Web. Click Open Web Library. Copy only files you have permission to share directly into that folder. MP4 with H.264 and AAC and MP3 are good starting formats. Each approved member can play and save copies of all files in that folder.
2. Click Local preview. The first start installs the web server dependency from PyPI in a separate Python environment. Use 64-bit Python 3.12. Open the displayed link, click Create account, and choose a unique password of at least 12 characters.
3. In the PC app, look under Nova Web → Members and approve your test account. Sign in on the web player. Try playing, seeking, starring a favorite, and reopening the player. Stop the preview before going online.
4. On the host PC, choose Set up Tailscale on Windows or [install Tailscale](https://tailscale.com/download/windows) and sign in. Review [Funnel setup and limits](https://tailscale.com/docs/features/tailscale-funnel). Use a non-identifying device name because the public address includes it. If you already host another service on Tailscale port 8443, resolve that conflict before proceeding.
5. With the preview stopped, run the following command in PowerShell on that PC. Follow the authorization link if prompted to enable HTTPS and Funnel. Press Ctrl+C once the foreground command is ready.

```powershell
tailscale funnel --https=8443 8787
```

6. Click Start online in Nova Web. Check the displayed HTTPS link from a phone with Wi-Fi off. Only share it after confirming that it shows Nova's sign-in screen. Leave the PC awake and Nova running. Visitors use a browser without installing Tailscale.
7. Ask each friend to choose Create account. Confirm their username with them separately and approve it on the host. Pause registration when everyone has joined. To revoke access, block the member. Delete removes their account and progress. A forgotten password requires deleting and recreating that account.
8. Click Stop site to end hosting. A PC restart or Nova update requires starting the player again. If a link fails, check Tailscale sign-in, Funnel permissions, other uses of port 8443 and browser codec support.

The site is intended for a small trusted group. It has no remote admin, file uploads, live desktop or device management. It stores usernames, salted password hashes, sessions, favorites and progress under .nova/web. Anyone using the host PC can manage it. Keep this directory private. Never proxy the Control Center on port 8765. Funnel has bandwidth limits, and your home upload speed also affects playback. Nothing goes online just from installing this update.

## 1. Start the PC app

1. Install 64-bit Python 3.12 for Windows from [python.org](https://www.python.org/downloads/windows/). Include the Python launcher and add Python to PATH.
2. Run Nova Hub Setup or the alternative MSI. Files are installed to %LOCALAPPDATA%/NovaRoku/Nova. Leave the Roku ZIP intact.
3. For screen sharing, run INSTALL_FFMPEG.cmd and review the Windows Package Manager prompt. If WinGet is missing, install FFmpeg separately and make ffmpeg.exe available on PATH.
4. Open Nova Hub from the Start menu. To remove it, quit Nova, then use Windows Settings → Apps → Installed apps. User files remain in the app folder.
5. Allow the app through Windows Firewall on private networks only. Open Setup guide in Nova and note the PC address. If needed, open http://127.0.0.1:8765/ on this PC.

Use a trusted home network. Other devices on that network may be able to browse or play shared library files. Keep private files out of shared folders. Do not forward port 8765 or the Roku developer installer to the internet.

## 2. Set up the Roku

Use a Roku you control. Review [Roku's developer setup instructions](https://developer.roku.com/dev/docs/developer-setup) and enroll in the developer program. A new sideload may replace an existing development app. Keep a backup before proceeding.

1. On the Roku remote press Home three times, Up twice, then Right, Left, Right, Left, Right.
2. Note the Roku address. Enable the Development Application Installer, review the agreement, set a developer password and let the Roku restart. Keep this password private and separate from your Roku account password.
3. On the PC open the Roku address shown on the TV in a browser. Sign in as **rokudev** with the developer password.
4. Choose Upload and select **Nova_Hub_9_30_Roku.zip** from the installed folder. Choose Install with zip or Replace if upgrading. Uploading the Windows ZIP here causes a missing manifest error.

## 3. Pair once

1. On Nova's TV connection screen choose Change address. Enter the **PC address** from Setup guide, using numbers and dots only. Select Connect.
2. Open Live Share on the TV and Live sharing & remote on the PC. Compare the four digits and approve only your matching TV. Repeat for each Roku.
3. Nova remembers a paired TV at the same network address. If the address changes, connect again. Under Devices & remote you can name or forget a TV.

## 4. Play media and share sound

- Choose Add media on the PC for your own MP4 videos and MP3 tracks. On the TV open Videos or Music. To build a queue, select titles on PC, choose a TV, click Add selected, then open Up Next in My Apps.
- For screen sharing, open Live Share on TV. In Live sharing on PC, choose the paired TV. Lower TV volume and click Test picture + sound. Stop the test after you hear the quiet pulsing tone.
- Check PC audio, play some sound through the default Windows speakers or headphones, then choose Start sharing. This shares the full desktop and system sounds, including notifications. Press Stop when finished.
- If the test works but desktop audio is silent, check Windows Volume Mixer, use the default output and restart sharing after changing output devices. Look for signal detected. Try stereo at 48 kHz and 720p30. Exclusive or protected playback can be unavailable. Browser snapshots are silent.
- If the test itself is silent, check TV mute, HDMI output and the soundbar, then try Roku stereo output. Check that FFmpeg is installed and restart Nova.

## 5. Updates and the owner panel

1. If you trust NovaRoku/NOVA, click Enable Nova release feed in Setup guide. This lets GitHub releases deliver executable PC updates. Choose Update center, Check now, then Install & restart Nova when ready.
2. On your PC under Devices & remote, configure each TV's developer password for the current session. These passwords are held in memory. Enter them again after a PC server restart.
3. Review the staged version in Owner panel. Choose Queue for all paired TVs and confirm. Stop sharing and leave each TV on Home inside Nova. The PC waits for offline TVs and skips current or unpaired devices.
4. Reopen Nova on each TV. Look for Verified current. A changed release requires a new queue. Clear queue removes pending work. Running installs and separately enabled auto-install settings are unaffected.

The panel is local to the PC. Anyone with access to that PC session can use it. Installing Nova on another household's PC creates an independent server. Share the public download link only, never your working Nova folder or developer password.
