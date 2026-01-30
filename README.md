# ojjyOS v2

**A modern, blue-themed Linux desktop operating system**

*Made by Jonas Lee*

---

## Overview

ojjyOS v2 is a custom Linux distribution built on Debian 12 (Bookworm) with a macOS-inspired user experience. It features a polished blue glassmorphism theme, a dock-based workflow, and is optimized for running in VirtualBox.

## Features

- **Blue Glassmorphism UI** - Translucent panels, subtle blur, soft glows
- **macOS-Inspired Layout** - Top menu bar + bottom dock
- **Performance Modes** - Adjustable blur, transparency, and animations
- **Lightweight** - Runs smoothly on 2GB RAM, recommended 4GB
- **VirtualBox Optimized** - Guest Additions integration, dynamic resolution

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 1 core | 2 cores |
| RAM | 2 GB | 4 GB |
| Disk | 15 GB | 25 GB |
| Graphics | VGA | VMSVGA with 128MB VRAM |

## Quick Links

- [Quick Start Guide](docs/QUICKSTART.md)
- [Building the ISO](docs/BUILD.md)
- [VirtualBox Setup](docs/VIRTUALBOX.md)
- [Theming Guide](docs/THEMING.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)

## Directory Structure

```
ojjyOS v2/
├── iso-build/          # ISO building scripts and configuration
│   ├── config/         # live-build configuration
│   ├── hooks/          # Build hooks (chroot, binary)
│   ├── packages/       # Package lists
│   └── scripts/        # Build automation scripts
├── kernel/             # Custom kernel configuration
├── theme/              # Visual theme assets
│   ├── gtk/            # GTK3/4 theme
│   ├── icons/          # Icon theme
│   ├── cursors/        # Cursor theme
│   ├── wallpapers/     # Desktop wallpapers
│   ├── plank/          # Dock theme
│   ├── lightdm/        # Login screen theme
│   └── plymouth/       # Boot splash theme
├── desktop/            # Desktop environment configuration
├── apps/               # Custom ojjyOS applications
├── installer/          # Calamares installer customization
└── docs/               # Documentation
```

## Building

```bash
cd iso-build
sudo ./build-iso.sh
```

The ISO will be created at `iso-build/output/ojjyos-v2-amd64.iso`

## License

This project is open source. Individual components retain their original licenses:
- Linux kernel: GPL v2
- GTK/XFCE: Various open source licenses
- Custom assets: CC BY-SA 4.0

## Credits

- **Creator**: Jonas Lee
- **Base**: Debian GNU/Linux
- **Desktop**: XFCE Project
- **Dock**: Plank (elementary OS)
- **Icons**: Based on Papirus Icon Theme
