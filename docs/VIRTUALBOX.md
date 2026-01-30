# VirtualBox Setup Guide for ojjyOS v2

This guide walks you through installing VirtualBox on your Intel MacBook Air (2015) and setting up ojjyOS v2 step-by-step.

---

## Part 1: Installing VirtualBox on macOS

### Step 1: Download VirtualBox

1. Open **Safari** (or your preferred browser)
2. Go to: `https://www.virtualbox.org/wiki/Downloads`
3. Click **"macOS / Intel hosts"** (NOT the ARM version)
4. Wait for the download to complete (file: `VirtualBox-7.x.x-xxxxx-OSX.dmg`)

### Step 2: Install VirtualBox

1. Open **Finder**
2. Click **Downloads** in the sidebar
3. Double-click the downloaded **VirtualBox-7.x.x-xxxxx-OSX.dmg** file
4. A window opens with the VirtualBox icon
5. Double-click **VirtualBox.pkg**
6. Click **Continue** on the Introduction screen
7. Click **Continue** on the Read Me screen
8. Click **Install**
9. Enter your Mac password when prompted
10. Click **Install Software**

**⚠️ Security Prompt (Important!)**
If you see "System Extension Blocked":
1. Click **Open Security Preferences**
2. In System Preferences → Security & Privacy → General tab
3. Look for "System software from Oracle was blocked"
4. Click **Allow**
5. Close System Preferences
6. Go back to the installer and click **Restart** if prompted

### Step 3: Verify Installation

1. Open **Finder**
2. Click **Applications** in the sidebar
3. Double-click **VirtualBox**
4. You should see the VirtualBox Manager window

**✓ Checkpoint:** VirtualBox Manager is open with "Welcome to VirtualBox!" message

---

## Part 2: Creating the Virtual Machine

### Step 4: Start Creating a New VM

1. In VirtualBox Manager, click the big blue **New** button (top toolbar)
2. The "Create Virtual Machine" wizard opens

### Step 5: Name and Operating System

Fill in these fields:

| Field | What to Enter |
|-------|---------------|
| **Name** | `ojjyOS v2` |
| **Folder** | Leave as default (or choose a folder with 30GB+ free space) |
| **ISO Image** | Click the dropdown → **Other...** → Navigate to your `ojjyos-v2-2.0.0-amd64.iso` file → Click **Open** |
| **Type** | `Linux` |
| **Version** | `Debian (64-bit)` |

1. Make sure "Skip Unattended Installation" is **checked** (✓)
2. Click **Next**

### Step 6: Hardware Settings

| Setting | Value | Notes |
|---------|-------|-------|
| **Base Memory** | `4096 MB` | Slide to 4096 (4 GB). Minimum 2048 MB. |
| **Processors** | `2` | Drag slider to 2 CPUs |

1. Make sure "Enable EFI" is **unchecked** (we'll use BIOS)
2. Click **Next**

### Step 7: Virtual Hard Disk

1. Select **"Create a Virtual Hard Disk Now"**
2. Set **Disk Size** to `25 GB` (you can make it larger if you have space)
3. Make sure "Pre-allocate Full Size" is **unchecked**
4. Click **Next**

### Step 8: Summary

1. Review your settings:
   - Name: ojjyOS v2
   - Type: Linux, Debian (64-bit)
   - Memory: 4096 MB
   - Hard disk: 25 GB (dynamically allocated)
2. Click **Finish**

**✓ Checkpoint:** You should see "ojjyOS v2" in the VM list on the left

---

## Part 3: Configuring VM Settings (Important!)

Before starting the VM, we need to adjust some settings for best performance.

### Step 9: Open VM Settings

1. Click on **ojjyOS v2** in the left panel to select it
2. Click the **Settings** button (gear icon in toolbar)

### Step 10: Display Settings

1. Click **Display** in the left sidebar
2. In the **Screen** tab:
   - **Video Memory**: Drag slider to `128 MB`
   - **Graphics Controller**: Select `VMSVGA`
   - **Enable 3D Acceleration**: Check this box (✓) if available
3. Click **OK** to close settings

**Note:** If you experience display issues later, try these alternatives:
- Graphics Controller: `VBoxVGA` (more compatible, less features)
- Uncheck 3D Acceleration if you see graphical glitches

### Step 11: System Settings (Optional but Recommended)

1. Click **Settings** again
2. Click **System** in the left sidebar
3. In the **Motherboard** tab:
   - Make sure **Floppy** is unchecked in boot order
   - Boot order should be: Optical → Hard Disk
4. In the **Processor** tab:
   - **Enable PAE/NX**: Check this (✓)
5. Click **OK**

**✓ Checkpoint:** VM is configured and ready to start

---

## Part 4: Installing ojjyOS v2

### Step 12: Start the VM

1. Click **ojjyOS v2** in the left panel
2. Click the green **Start** button (arrow icon)
3. A new window opens showing the VM

**What you'll see:**
- First, some boot text scrolling
- Then the ojjyOS boot menu (GRUB)

### Step 13: Boot Menu

1. You'll see a menu with options like:
   - **ojjyOS v2 (Live)** ← Use this to try without installing
   - **Install ojjyOS v2** ← Use this to install
2. Use arrow keys to select **"Install ojjyOS v2"** (or **"ojjyOS v2 (Live)"** if you want to try first)
3. Press **Enter**

### Step 14: Installer Loading

1. Wait for the desktop to load (may show a loading screen with logo)
2. After 30-60 seconds, you'll see the ojjyOS desktop
3. The **Calamares Installer** should open automatically
   - If not, double-click the "Install ojjyOS" icon on the desktop

### Step 15: Welcome Screen

1. The installer shows "Welcome to Calamares"
2. Select your **language** (e.g., "English (United States)")
3. Click **Next**

### Step 16: Location

1. Click on the map to select your **timezone**
   - Or use the dropdown menus:
   - **Region**: e.g., "America"
   - **Zone**: e.g., "New_York"
2. Click **Next**

### Step 17: Keyboard

1. Select your **keyboard layout** (usually "English (US)")
2. Type in the test box to verify it works
3. Click **Next**

### Step 18: Partitions (Important!)

**For VirtualBox (simplest method):**

1. Select **"Erase disk"**
2. Make sure "Encrypt system" is **unchecked** (unless you want encryption)
3. The dropdown should show the virtual disk (VBOX HARDDISK)
4. Click **Next**

**What this does:**
- Automatically formats the virtual disk
- Creates the necessary partitions
- Does NOT affect your Mac (it's only the virtual disk)

### Step 19: Users

Fill in your information:

| Field | Example |
|-------|---------|
| **What is your name?** | `Jonas Lee` |
| **What name do you want to use to log in?** | `jonas` (lowercase, no spaces) |
| **What is the name of this computer?** | `ojjyos-vm` |
| **Choose a password** | (enter a password you'll remember) |
| **Confirm password** | (enter the same password again) |

Optional:
- **Log in automatically without asking for password** - Check if you want convenience
- **Use the same password for the administrator account** - Leave checked (✓)

1. Click **Next**

### Step 20: Summary

1. Review all your choices:
   - Language, timezone, keyboard
   - Partitioning (Erase disk)
   - User account
2. Make sure everything looks correct
3. Click **Install**

### Step 21: Installation Progress

1. A confirmation dialog appears: "Are you sure you want to continue?"
2. Click **Install Now**
3. Watch the progress bar (takes 5-15 minutes)
4. **Do not close the window or turn off the VM!**

**What's happening:**
- Copying system files
- Installing bootloader
- Configuring system

### Step 22: Installation Complete

1. When finished, you'll see "All done."
2. Check **"Restart now"**
3. Click **Done**

### Step 23: Remove Installation Media

**Important!** When the VM restarts:
1. When you see the boot screen starting, quickly:
2. In the VirtualBox menu bar: **Devices** → **Optical Drives** → **Remove disk from virtual drive**
3. Or: Right-click the CD icon in the bottom status bar → **Remove disk**

If you miss this and boot back into the installer, just:
1. Close the VM window
2. In VirtualBox Manager, go to Settings → Storage
3. Click the disk under "Controller: IDE"
4. Click the CD icon on the right → "Remove Disk from Virtual Drive"
5. Start the VM again

---

## Part 5: First Boot & Guest Additions

### Step 24: First Boot

1. After removing the ISO, the VM should boot into ojjyOS
2. You'll see the **login screen** (LightDM)
3. Click your username
4. Enter your password
5. Press **Enter** or click the arrow

**✓ Checkpoint:** You're now on the ojjyOS v2 desktop!

### Step 25: Welcome App

The Welcome app should open automatically:
1. Follow the pages to learn about ojjyOS
2. On the Setup page, you can:
   - Install VirtualBox Guest Additions
   - Update the system
3. Complete the welcome wizard

### Step 26: Install Guest Additions (Very Important!)

Guest Additions enable:
- Dynamic screen resizing
- Shared clipboard (copy/paste between Mac and VM)
- Better graphics performance
- Shared folders

**Method 1: From Welcome App**
1. In the Welcome app, check "Install VirtualBox Guest Additions"
2. Click "Apply Selected"
3. Enter your password if prompted

**Method 2: Manual Installation**
1. In the VirtualBox menu bar: **Devices** → **Insert Guest Additions CD image...**
2. A file manager window may open showing the CD
3. Open **Terminal** (right-click desktop → Open Terminal Here, or find it in the menu)
4. Run these commands:
   ```bash
   cd /media/cdrom
   sudo ./VBoxLinuxAdditions.run
   ```
5. Enter your password when prompted
6. Wait for installation to complete
7. Restart the VM: **Applications Menu** → **Log Out** → **Restart**

### Step 27: Test Guest Additions

After restarting:
1. Try resizing the VirtualBox window
2. The desktop should automatically resize to fit!
3. Try copying text from your Mac and pasting in the VM (Cmd+C, then Cmd+V in VirtualBox)

**If resizing doesn't work:**
- Go to VirtualBox menu: **View** → **Auto-resize Guest Display** (make sure it's checked)
- Or try: **View** → **Virtual Screen 1** → choose a resolution

---

## Part 6: Using Snapshots (Save Points)

Snapshots let you save the VM state and return to it later. Very useful for testing!

### Creating a Snapshot

1. With the VM running (or powered off)
2. In VirtualBox menu: **Machine** → **Take Snapshot...**
   - Or press **Host Key + T** (Host Key is usually Right Cmd on Mac)
3. Enter a name: e.g., "Fresh Install"
4. Enter a description: e.g., "Clean install before customization"
5. Click **OK**

### Restoring a Snapshot

1. Power off the VM if it's running
2. In VirtualBox Manager, click **ojjyOS v2**
3. Click the **Snapshots** button (camera icon in toolbar)
4. Right-click the snapshot you want
5. Click **Restore**
6. Choose whether to create a snapshot of current state
7. Click **Restore**

---

## Part 7: Troubleshooting

### Problem: Black Screen After Boot

**Try these in order:**

1. **Wait longer** - Sometimes it takes 30-60 seconds
2. **Press a key** - The display may be asleep
3. **Change graphics controller:**
   - Power off VM
   - Settings → Display → Graphics Controller → Try `VBoxVGA`
   - Uncheck 3D Acceleration
   - Start again

### Problem: VM is Very Slow

1. **Give more RAM:**
   - Power off VM
   - Settings → System → Base Memory → Try 4096 MB or more
2. **Give more CPUs:**
   - Settings → System → Processor → Try 2 CPUs
3. **Enable VT-x/AMD-V:**
   - Settings → System → Acceleration → Check "Enable VT-x/AMD-V"
4. **Reduce visual effects in ojjyOS:**
   - Open Performance Settings app
   - Click "Performance" preset

### Problem: Wrong Screen Resolution

1. **Install Guest Additions** (see Step 26)
2. **Enable Auto-resize:**
   - VirtualBox menu → View → Auto-resize Guest Display
3. **Manual resolution:**
   - In ojjyOS: Settings → Display → Resolution

### Problem: No Internet Connection

1. **Check VirtualBox network settings:**
   - Power off VM
   - Settings → Network → Adapter 1
   - Make sure "Enable Network Adapter" is checked
   - Attached to: **NAT** (simplest) or **Bridged Adapter**
2. **Inside ojjyOS:**
   - Click the network icon in the top bar
   - Make sure "Enable Networking" is checked
   - Try clicking "Wired Connection 1"

### Problem: Mouse Captured / Can't Move Mouse Out

1. Press the **Host Key** (shown in bottom-right of VM window)
2. On Mac, default Host Key is **Left Cmd (⌘)**
3. This releases the mouse from the VM

### Problem: Keyboard Not Working Right

1. Check if Caps Lock is on
2. Ensure correct keyboard layout in ojjyOS Settings
3. For special keys:
   - **Host Key + Del** = Ctrl+Alt+Del
   - **Host Key + F** = Fullscreen toggle

### Problem: Shared Clipboard Not Working

1. Make sure Guest Additions are installed
2. VirtualBox menu → Devices → Shared Clipboard → **Bidirectional**
3. Restart the VM

---

## Recommended VirtualBox Settings Summary

| Setting | Recommended Value |
|---------|-------------------|
| Memory | 4096 MB (4 GB) |
| Processors | 2 |
| Video Memory | 128 MB |
| Graphics Controller | VMSVGA |
| 3D Acceleration | On (if no issues) |
| Network | NAT |
| EFI | Off (use BIOS) |

---

## Keyboard Shortcuts Reference

| Shortcut | Action |
|----------|--------|
| Host Key (Left ⌘) | Release mouse from VM |
| Host Key + F | Toggle fullscreen |
| Host Key + C | Toggle scaled mode |
| Host Key + Home | Show VM menu |
| Host Key + T | Take snapshot |
| Host Key + Del | Send Ctrl+Alt+Del |

---

**Congratulations!** You've successfully installed ojjyOS v2 in VirtualBox.

For help with using ojjyOS, see the [User Guide](USERGUIDE.md).
