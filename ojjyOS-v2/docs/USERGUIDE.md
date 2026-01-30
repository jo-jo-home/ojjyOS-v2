# ojjyOS v2 User Guide

**Made by Jonas Lee**

Learn how to use your new ojjyOS v2 desktop operating system.

---

## Desktop Overview

ojjyOS v2 uses a macOS-inspired layout:

```
┌─────────────────────────────────────────────────────┐
│ [ojjyOS ▾]              Wed Jan 29 2:30 PM    🔊 ⚡ │  ← Top Bar
├─────────────────────────────────────────────────────┤
│                                                     │
│                                                     │
│                    Desktop                          │
│                                                     │
│                                                     │
│                                                     │
├─────────────────────────────────────────────────────┤
│        [📁] [🦊] [💻] [📝] [⚙️]                      │  ← Dock
└─────────────────────────────────────────────────────┘
```

---

## The Top Bar

### Left Side: Application Menu
- Click **"ojjyOS"** to open the application launcher
- Search for apps by typing their name
- Browse categories: Accessories, Internet, Office, Settings, System

### Center: Clock
- Shows current date and time
- Click for a calendar popup

### Right Side: System Tray
- **🔊 Volume** - Click to adjust, right-click for settings
- **📶 Network** - Shows connection status
- **🔋 Power** - Battery/power status (in VMs, may show as plugged in)
- **⚡ Actions** - Click for shutdown, restart, logout options

---

## The Dock

The dock at the bottom provides quick access to your favorite apps.

### Default Apps on Dock
| Icon | App | Description |
|------|-----|-------------|
| 📁 | Files (Thunar) | Browse your files and folders |
| 🦊 | Firefox | Web browser |
| 💻 | Terminal | Command line interface |
| 📝 | Mousepad | Simple text editor |
| ⚙️ | Settings | System configuration |

### Using the Dock

**Hover Effect:**
- Move your mouse over dock icons
- They zoom up slightly (magnification effect)

**Open an App:**
- Click any icon to launch the app
- A dot appears under running apps

**Add App to Dock:**
1. Open the app you want to add
2. Right-click its icon in the dock
3. Click **"Keep in Dock"**

**Remove from Dock:**
1. Right-click the app icon in the dock
2. Click **"Remove from Dock"**

**Rearrange Icons:**
- Click and drag icons to reorder them

**Dock Settings:**
- Right-click an empty area of the dock
- Click **"Preferences"**
- Adjust icon size, zoom level, position

---

## Applications

### Files (Thunar)

Your file manager for browsing documents, downloads, etc.

**Quick Access Sidebar:**
- **Home** - Your user folder
- **Documents** - Store your documents
- **Downloads** - Downloaded files land here
- **Pictures** - Photos and images
- **Trash** - Deleted files (empty to free space)

**Keyboard Shortcuts:**
| Keys | Action |
|------|--------|
| `Ctrl + N` | New window |
| `Ctrl + T` | New tab |
| `Ctrl + L` | Edit address bar |
| `Ctrl + H` | Show hidden files |
| `F2` | Rename selected |
| `Delete` | Move to Trash |
| `Shift + Delete` | Delete permanently |

### Firefox

Web browser for internet access.

**Useful Tips:**
- `Ctrl + T` - New tab
- `Ctrl + W` - Close tab
- `Ctrl + L` - Focus address bar
- `Ctrl + F` - Find on page
- `Ctrl + D` - Bookmark page

### Terminal

Command-line interface for advanced users.

**Basic Commands:**
```bash
ls              # List files
cd folder       # Change directory
cp file1 file2  # Copy file
mv file1 file2  # Move/rename file
rm file         # Remove file
mkdir folder    # Create folder
sudo command    # Run as administrator
```

**Appearance:**
- Right-click in terminal → **Preferences**
- Change font, colors, transparency

### Mousepad

Simple, lightweight text editor.

**Features:**
- Syntax highlighting for code
- Line numbers
- Search and replace

**Keyboard Shortcuts:**
| Keys | Action |
|------|--------|
| `Ctrl + N` | New file |
| `Ctrl + O` | Open file |
| `Ctrl + S` | Save |
| `Ctrl + F` | Find |
| `Ctrl + H` | Replace |
| `Ctrl + G` | Go to line |

### Screenshot Tool

Capture your screen.

**How to Use:**
1. Press `PrtSc` (Print Screen key)
2. Or: **Applications** → **Accessories** → **Screenshot**

**Options:**
- **Entire Screen** - Captures everything
- **Active Window** - Just the current window
- **Select Region** - Draw a rectangle to capture

---

## Settings

### Opening Settings

1. Click the **Settings** icon in the dock
2. Or: **Applications Menu** → **Settings** → **Settings Manager**

### Important Settings

#### Appearance
- **Style** - Choose theme (ojjyOS-Blue is default)
- **Icons** - Choose icon set
- **Fonts** - Adjust system fonts

#### Desktop
- **Background** - Change wallpaper
- **Icons** - Show/hide desktop icons

#### Display
- **Resolution** - Screen size (auto-adjusts with Guest Additions)
- **Refresh Rate** - Usually 60 Hz

#### Keyboard
- **Application Shortcuts** - Customize keyboard shortcuts
- **Layout** - Change keyboard language

#### Window Manager
- **Style** - Window decoration theme
- **Focus** - How windows gain focus

### Performance Settings

ojjyOS includes a special Performance Settings app to adjust visual effects.

**Opening Performance Settings:**
1. **Applications** → **Settings** → **Performance Settings**
2. Or search for "Performance" in the app menu

**Presets:**
| Preset | Effects | Best For |
|--------|---------|----------|
| **Performance** | Blur off, animations off | Older hardware, VMs without 3D |
| **Balanced** | Medium blur, normal animations | Most systems |
| **Quality** | Full blur, smooth animations | Systems with good GPU |

**Custom Settings:**
- **Blur** - Window blur intensity (Off → High)
- **Transparency** - Window opacity (Off → High)
- **Animations** - Menu/window animations (Off → Full)
- **Shadows** - Window shadows (On/Off)

---

## Keyboard Shortcuts

### System

| Keys | Action |
|------|--------|
| `Super` (Windows key) | Open application menu |
| `Super + E` | Open file manager |
| `Ctrl + Alt + T` | Open terminal |
| `Ctrl + Alt + Delete` | Show logout dialog |
| `Super + D` | Show desktop (minimize all) |
| `PrtSc` | Screenshot |
| `Alt + F2` | Run command |

### Windows

| Keys | Action |
|------|--------|
| `Alt + Tab` | Switch windows |
| `Alt + F4` | Close window |
| `Super + ↑` | Maximize window |
| `Super + ↓` | Restore/minimize window |
| `Super + ←` | Tile window left |
| `Super + →` | Tile window right |

### Workspaces

| Keys | Action |
|------|--------|
| `Ctrl + Alt + ←` | Previous workspace |
| `Ctrl + Alt + →` | Next workspace |
| `Ctrl + Alt + 1-4` | Go to workspace 1-4 |

---

## Installing Software

### Using the Package Manager (Recommended)

1. Open **Terminal**
2. Update package lists:
   ```bash
   sudo apt update
   ```
3. Install a package:
   ```bash
   sudo apt install package-name
   ```

**Examples:**
```bash
# Install VLC media player
sudo apt install vlc

# Install LibreOffice
sudo apt install libreoffice

# Install GIMP image editor
sudo apt install gimp

# Install VS Code (via snap)
sudo snap install code --classic
```

### Popular Software to Install

| Software | Install Command | Purpose |
|----------|-----------------|---------|
| VLC | `sudo apt install vlc` | Media player |
| LibreOffice | `sudo apt install libreoffice` | Office suite |
| GIMP | `sudo apt install gimp` | Image editor |
| Inkscape | `sudo apt install inkscape` | Vector graphics |
| Audacity | `sudo apt install audacity` | Audio editor |
| Discord | Download from discord.com | Chat |
| Spotify | `snap install spotify` | Music streaming |

---

## Updating the System

### Graphical Method

1. Open **Applications** → **System** → **Software Updater**
2. Click **"Check"** to look for updates
3. If updates found, click **"Install Updates"**
4. Enter password if prompted

### Terminal Method

```bash
# Update package lists
sudo apt update

# Upgrade all packages
sudo apt upgrade -y

# (Optional) Full upgrade including held packages
sudo apt full-upgrade -y

# (Optional) Clean up old packages
sudo apt autoremove -y
```

---

## Tips & Tricks

### Change Wallpaper

1. Right-click on desktop
2. Click **"Desktop Settings"**
3. Click the current wallpaper image
4. Browse to choose a new one
5. Pre-installed wallpapers are in `/usr/share/backgrounds/ojjyos/`

### Enable Night Light (Reduce Blue Light)

1. **Settings** → **Display**
2. Look for "Night Light" or "Color Temperature"
3. Enable and set schedule

### Take Screenshots

- **Full screen**: Press `PrtSc`
- **Active window**: Press `Alt + PrtSc`
- **Select area**: Press `Shift + PrtSc`

### Connect to WiFi (on real hardware)

1. Click network icon in top bar
2. Click the WiFi network name
3. Enter password if required

### Mount USB Drives

1. Plug in the USB drive
2. It should appear on the desktop automatically
3. Click to open, right-click → **"Eject"** before removing

### Customize the Dock Position

1. Right-click empty area of dock
2. Click **"Preferences"**
3. Choose position: Bottom, Left, or Right

---

## Getting Help

### Built-in Help
- **Applications** → **Accessories** → **Help**
- Press `F1` in most applications

### About This System
- **Applications** → **System** → **About ojjyOS**
- Shows version, kernel, and system information

### Online Resources
- ojjyOS Documentation (this file)
- Debian Wiki: wiki.debian.org
- XFCE Documentation: docs.xfce.org

### Command Line Help
```bash
# Get help for any command
man command-name

# Quick help
command --help
```

---

**Enjoy using ojjyOS v2!**

*Made with ❤️ by Jonas Lee*
