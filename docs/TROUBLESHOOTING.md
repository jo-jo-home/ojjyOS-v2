# ojjyOS v2 Troubleshooting Guide

Solutions for common problems you might encounter.

---

## Installation Issues

### Problem: Installer Won't Start

**Symptoms:**
- Desktop loads but Calamares doesn't open
- Clicking "Install ojjyOS" does nothing

**Solutions:**
1. Open Terminal and run:
   ```bash
   sudo calamares
   ```
2. Check for errors in the output
3. If "package not found", the ISO may be corrupt - re-download it

### Problem: "No EFI System Partition" Error

**Symptoms:**
- Installer complains about missing ESP
- Can't proceed with installation

**Solutions:**
1. In VirtualBox, use BIOS mode (not EFI):
   - Power off VM
   - Settings → System → Motherboard
   - Uncheck "Enable EFI"
2. Or select "Manual partitioning" and create:
   - 512 MB FAT32 partition, mount at /boot/efi, flag as "esp"

### Problem: Installation Freezes at XX%

**Symptoms:**
- Progress bar stops
- System seems unresponsive

**Solutions:**
1. **Wait longer** - Some steps (package installation) can take time
2. Check VM resources - Give at least 2 GB RAM
3. Verify ISO integrity:
   ```bash
   sha256sum ojjyos-v2-*.iso
   ```
   Compare with `.sha256` file

---

## Boot Issues

### Problem: Black Screen After Boot

**Symptoms:**
- GRUB loads, but then black screen
- Screen stays black for minutes

**Solutions:**

**Solution 1: Wait**
- Sometimes first boot takes 60+ seconds

**Solution 2: Change Graphics Controller**
1. Power off VM
2. Settings → Display
3. Try these Graphics Controllers in order:
   - `VMSVGA` (recommended)
   - `VBoxVGA` (most compatible)
   - `VBoxSVGA`
4. Set Video Memory to `128 MB`
5. Try with 3D Acceleration ON and OFF

**Solution 3: Boot with Safe Graphics**
1. At GRUB menu, press `e` to edit
2. Find line starting with `linux`
3. Add `nomodeset` before `quiet splash`
4. Press `Ctrl+X` to boot

### Problem: Kernel Panic

**Symptoms:**
- Text error messages mentioning "panic"
- System won't boot at all

**Solutions:**
1. In VirtualBox Settings → System → Processor:
   - Enable "PAE/NX"
   - Enable "Nested VT-x/AMD-V" (if available)
2. Give more RAM (at least 2 GB)
3. Try different boot options in GRUB

### Problem: Boot Loops

**Symptoms:**
- System restarts during boot
- Never reaches login screen

**Solutions:**
1. Remove ISO from virtual drive
2. Reset VirtualBox Settings to defaults
3. Try creating a new VM from scratch

---

## Display Issues

### Problem: Wrong Resolution / Can't Resize

**Symptoms:**
- Screen stuck at 800x600 or 1024x768
- Resizing VirtualBox window doesn't change desktop size

**Solutions:**

**Solution 1: Install Guest Additions**
```bash
# Insert Guest Additions CD via VirtualBox menu
cd /media/cdrom
sudo ./VBoxLinuxAdditions.run
sudo reboot
```

**Solution 2: Enable Auto-Resize**
- VirtualBox menu → View → Auto-resize Guest Display

**Solution 3: Manual Resolution**
```bash
# List available resolutions
xrandr

# Set specific resolution
xrandr -s 1920x1080
```

**Solution 4: Create Custom Resolution**
```bash
# Generate modeline
cvt 1920 1080 60

# Add and use (example output)
xrandr --newmode "1920x1080_60.00" 173.00 1920 2048 2248 2576 1080 1083 1088 1120 -hsync +vsync
xrandr --addmode Virtual1 "1920x1080_60.00"
xrandr --output Virtual1 --mode "1920x1080_60.00"
```

### Problem: Screen Tearing

**Symptoms:**
- Horizontal lines when moving windows
- Video playback has visual glitches

**Solutions:**
1. Enable compositor:
   ```bash
   picom --backend glx --vsync &
   ```
2. Or disable compositing for testing:
   ```bash
   pkill picom
   ```

### Problem: Blur Effects Not Working

**Symptoms:**
- Windows are solid instead of translucent
- No glassmorphism effect

**Solutions:**
1. Make sure picom is running:
   ```bash
   pgrep picom || picom &
   ```
2. Check if 3D acceleration is enabled in VirtualBox
3. Use Performance Settings app → Choose "Balanced" or "Quality"
4. Edit `~/.config/picom/picom.conf`:
   - Change `backend = "glx"` to `backend = "xrender"` if GLX fails

---

## Performance Issues

### Problem: System is Very Slow

**Symptoms:**
- Everything lags
- Mouse movement is choppy
- Apps take forever to open

**Solutions:**

**Solution 1: Increase VM Resources**
1. Power off VM
2. Settings → System:
   - Base Memory: 4096 MB (or more)
   - Processors: 2 (or more)
3. Settings → Display:
   - Video Memory: 128 MB
   - Enable 3D Acceleration

**Solution 2: Reduce Visual Effects**
1. Open Performance Settings app
2. Click "Performance" preset
3. Or manually:
   - Blur: Off
   - Transparency: Off
   - Animations: Off

**Solution 3: Check Background Processes**
```bash
# See what's using CPU
top

# Kill a runaway process
kill <PID>
```

**Solution 4: Disable Unnecessary Services**
```bash
# List running services
systemctl list-units --type=service --state=running

# Disable a service (example)
sudo systemctl disable bluetooth
```

### Problem: High Memory Usage

**Solutions:**
1. Check what's using memory:
   ```bash
   free -h
   htop
   ```
2. Close unused browser tabs (Firefox can be memory-hungry)
3. Use lighter alternatives:
   - Text editor: `mousepad` instead of heavy IDEs
   - Browser: Consider installing `midori` for light browsing

---

## Network Issues

### Problem: No Internet Connection

**Symptoms:**
- Browsers can't load pages
- `ping google.com` fails

**Solutions:**

**Solution 1: Check VirtualBox Network Settings**
1. Power off VM
2. Settings → Network → Adapter 1
3. Make sure "Enable Network Adapter" is checked
4. Attached to: `NAT` (simplest option)

**Solution 2: Restart Network Manager**
```bash
sudo systemctl restart NetworkManager
```

**Solution 3: Check Network Status**
```bash
# See network interfaces
ip a

# Test connectivity
ping -c 4 8.8.8.8

# Test DNS
nslookup google.com
```

**Solution 4: Reset Network Configuration**
```bash
sudo nmcli networking off
sudo nmcli networking on
```

### Problem: WiFi Not Working

Note: In VirtualBox, you typically use a virtual wired connection, not WiFi.

**On Real Hardware:**
1. Check if WiFi adapter is recognized:
   ```bash
   lspci | grep -i wireless
   ```
2. Install missing firmware:
   ```bash
   sudo apt install firmware-iwlwifi
   sudo reboot
   ```

---

## Sound Issues

### Problem: No Sound

**Symptoms:**
- No audio from speakers/headphones
- Volume icon shows muted

**Solutions:**

**Solution 1: Check VirtualBox Audio**
1. Settings → Audio
2. Enable Audio Controller: `ICH AC97` or `Intel HD Audio`
3. Audio Driver: `CoreAudio` (on Mac)

**Solution 2: Check PulseAudio**
```bash
# Start PulseAudio if not running
pulseaudio --start

# Open volume control
pavucontrol
```

**Solution 3: Check Mute Status**
- Click volume icon in top bar
- Make sure it's not muted
- Check that output device is correct

**Solution 4: Reset PulseAudio**
```bash
pulseaudio -k
pulseaudio --start
```

---

## Input Issues

### Problem: Mouse Captured in VM

**Symptoms:**
- Mouse won't leave VirtualBox window
- Clicking outside doesn't work

**Solution:**
- Press the **Host Key** (shown in bottom-right of VM window)
- On Mac: Left Command (⌘) key
- On Windows/Linux: Right Ctrl key

### Problem: Keyboard Layout Wrong

**Symptoms:**
- Some keys produce wrong characters
- Can't type special characters

**Solutions:**
1. **Settings** → **Keyboard** → **Layout**
2. Add your keyboard layout
3. Remove incorrect layouts
4. Or use terminal:
   ```bash
   setxkbmap us  # for US layout
   setxkbmap gb  # for UK layout
   ```

### Problem: Shared Clipboard Not Working

**Symptoms:**
- Can't copy/paste between host and VM

**Solutions:**
1. Install Guest Additions (if not done)
2. VirtualBox menu → Devices → Shared Clipboard → Bidirectional
3. Restart the VM
4. If still not working, reinstall Guest Additions

---

## Application Issues

### Problem: App Won't Start

**Symptoms:**
- Clicking an app does nothing
- App starts then immediately closes

**Solutions:**
1. Try running from terminal to see errors:
   ```bash
   firefox  # or whatever app
   ```
2. Check for missing dependencies:
   ```bash
   sudo apt --fix-broken install
   ```
3. Reinstall the application:
   ```bash
   sudo apt reinstall firefox
   ```

### Problem: "Permission Denied" Errors

**Solutions:**
1. For files you own:
   ```bash
   chmod +x script.sh  # Make executable
   ```
2. For system operations:
   ```bash
   sudo command  # Run as root
   ```

---

## Theme Issues

### Problem: Theme Looks Wrong

**Symptoms:**
- Missing icons
- Incorrect colors
- Broken UI elements

**Solutions:**
1. Reset theme settings:
   ```bash
   # Reset GTK settings
   rm -rf ~/.config/gtk-3.0/
   rm -rf ~/.config/gtk-4.0/

   # Reset XFCE settings
   xfconf-query -c xsettings -p /Net/ThemeName -s "ojjyOS-Blue"
   xfconf-query -c xsettings -p /Net/IconThemeName -s "ojjyOS-Icons"
   ```
2. Log out and log back in
3. Re-run the theme setup from Settings → Appearance

---

## Emergency Recovery

### Can't Log In

**If you forgot your password:**
1. At GRUB menu, press `e` to edit
2. Find line with `linux`
3. Add `init=/bin/bash` at the end
4. Press `Ctrl+X` to boot
5. You'll get a root shell:
   ```bash
   mount -o remount,rw /
   passwd yourusername
   reboot -f
   ```

### System Completely Broken

1. Boot from the ojjyOS ISO in Live mode
2. Mount your installed system:
   ```bash
   sudo mount /dev/sda1 /mnt
   ```
3. Backup your important files
4. Consider reinstalling

---

## Getting More Help

### Check System Logs
```bash
# Recent system messages
journalctl -xe

# Boot messages
dmesg | tail -50

# Xorg (display) log
cat ~/.local/share/xorg/Xorg.0.log
```

### Generate System Report
```bash
inxi -Fxz
```
This shows hardware and software info useful for getting help online.

---

**Still stuck?** Create an issue on the GitHub repository with:
1. What you were trying to do
2. What happened instead
3. Output of `inxi -Fxz`
4. Any error messages

*Made by Jonas Lee*
