# ojjyOS v2 Quick Start Guide

**Made by Jonas Lee**

This guide gets you from zero to a running ojjyOS v2 system in the fastest way possible.

---

## Prerequisites

- **Computer**: Intel Mac (2015 MacBook Air works great!)
- **Free Disk Space**: At least 30 GB
- **RAM**: At least 8 GB on your Mac (we'll give 4 GB to the VM)
- **Time**: About 30-45 minutes

---

## Quick Steps Overview

1. Download VirtualBox
2. Download ojjyOS v2 ISO
3. Create VM
4. Install ojjyOS
5. Install Guest Additions
6. Enjoy!

---

## Step 1: Get VirtualBox (5 minutes)

1. Go to: **virtualbox.org/wiki/Downloads**
2. Click **"macOS / Intel hosts"**
3. Open the downloaded `.dmg` file
4. Double-click **VirtualBox.pkg** and follow installer
5. Allow the system extension in **System Preferences → Security**

---

## Step 2: Get ojjyOS v2 ISO

**Option A: Download Pre-built ISO**
- Download from the releases page (when available)

**Option B: Build It Yourself**
1. Clone this repository
2. On a Debian/Ubuntu system, run:
   ```bash
   cd iso-build
   sudo ./build-iso.sh
   ```
3. ISO will be in `iso-build/output/`

---

## Step 3: Create the VM (2 minutes)

1. Open **VirtualBox**
2. Click **New**
3. Fill in:
   - Name: `ojjyOS v2`
   - ISO Image: Select your `.iso` file
   - Type: `Linux`
   - Version: `Debian (64-bit)`
4. Check "Skip Unattended Installation"
5. Click **Next**
6. Memory: `4096 MB`, Processors: `2`
7. Click **Next**
8. Hard disk: `25 GB`
9. Click **Finish**

### Quick Settings Tweak
1. Select the VM → **Settings** → **Display**
2. Video Memory: `128 MB`
3. Graphics Controller: `VMSVGA`
4. Check `3D Acceleration`
5. Click **OK**

---

## Step 4: Install ojjyOS (10-15 minutes)

1. Click **Start** to boot the VM
2. Select **"Install ojjyOS v2"** from boot menu
3. Wait for installer (Calamares) to open
4. Follow the wizard:
   - Select language
   - Select timezone (click map)
   - Select keyboard
   - Choose **"Erase disk"** (safe - it's only the virtual disk!)
   - Create your user account
5. Click **Install** and wait
6. When done, click **Restart**

**Important:** When restarting, remove the ISO:
- VirtualBox menu → **Devices** → **Optical Drives** → **Remove disk**

---

## Step 5: First Boot & Guest Additions (5 minutes)

1. Log in with your password
2. The Welcome app opens automatically
3. Follow the setup wizard
4. To install Guest Additions manually:
   - VirtualBox menu → **Devices** → **Insert Guest Additions CD**
   - Open Terminal
   - Run: `cd /media/cdrom && sudo ./VBoxLinuxAdditions.run`
   - Restart

---

## Step 6: You're Done! 🎉

### Test These Features:
- ✓ Resize the VirtualBox window (screen should auto-adjust)
- ✓ Copy text from Mac, paste in VM (and vice versa)
- ✓ Click the dock to open apps
- ✓ Open Settings → Performance to adjust visual effects

---

## Quick Reference

### Keyboard Shortcuts

| Keys | Action |
|------|--------|
| `Super` (Win/Cmd key) | Open app menu |
| `Super + E` | Open file manager |
| `Ctrl + Alt + T` | Open terminal |
| `PrtSc` | Screenshot |
| `Left ⌘` (in VirtualBox) | Release mouse from VM |

### If Something Goes Wrong

| Problem | Solution |
|---------|----------|
| Black screen | Wait 60 seconds, or try Settings → Display → VBoxVGA |
| Slow performance | Settings → System → Give 4GB RAM, 2 CPUs |
| No internet | Settings → Network → Attached to: NAT |
| Can't resize screen | Install Guest Additions (Step 5) |

---

## Next Steps

- Read the full [VirtualBox Guide](VIRTUALBOX.md) for detailed troubleshooting
- Check the [User Guide](USERGUIDE.md) to learn ojjyOS features
- Customize your theme in Settings → Appearance
- Adjust performance in the Performance Settings app

---

**Enjoy ojjyOS v2!**

*Made with ❤️ by Jonas Lee*
