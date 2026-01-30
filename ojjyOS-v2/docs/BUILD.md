# Building ojjyOS v2 from Source

This document explains how to build the ojjyOS v2 ISO from scratch.

---

## Requirements

### Build System
- **OS**: Debian 12 (Bookworm) or Ubuntu 22.04+
- **RAM**: 4 GB minimum, 8 GB recommended
- **Disk**: 20 GB free space
- **Internet**: Required for downloading packages

### Required Packages
These will be installed automatically by the build script:
- live-build
- debootstrap
- squashfs-tools
- xorriso
- grub-pc-bin
- grub-efi-amd64-bin

---

## Build Steps

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-repo/ojjyos-v2.git
cd ojjyos-v2
```

### Step 2: Run the Build Script

```bash
cd iso-build
sudo ./build-iso.sh
```

The script will:
1. Install build dependencies
2. Configure live-build
3. Copy theme and configuration files
4. Build the ISO image
5. Generate checksums

### Step 3: Wait

Building takes 15-45 minutes depending on:
- Internet speed (downloading packages)
- CPU speed (compression)
- Disk speed (I/O operations)

### Step 4: Get the ISO

When complete, find your ISO at:
```
iso-build/output/ojjyos-v2-2.0.0-amd64.iso
iso-build/output/ojjyos-v2-2.0.0-amd64.iso.sha256
```

---

## Build Configuration

### Modifying Package Lists

Edit `iso-build/config/package-lists/ojjyos.list.chroot`:

```bash
# Add a package
echo "your-package-name" >> iso-build/config/package-lists/ojjyos.list.chroot

# Remove a package
sed -i '/package-name/d' iso-build/config/package-lists/ojjyos.list.chroot
```

### Modifying the Theme

All theme files are in the `theme/` directory:
- `theme/gtk/` - GTK theme files
- `theme/icons/` - Icon theme
- `theme/wallpapers/` - Desktop wallpapers
- `theme/plank/` - Dock theme

To add a wallpaper:
```bash
cp your-wallpaper.png theme/wallpapers/
```

### Modifying Desktop Configuration

Desktop settings are in `desktop/`:
- `desktop/xfce4/` - XFCE panel and settings
- `desktop/picom/` - Compositor settings
- `desktop/plank/` - Dock configuration

### Adding Custom Scripts

Add scripts to `iso-build/hooks/`:
- Files ending in `.hook.chroot` run in the build chroot
- Files ending in `.hook.binary` run on the ISO filesystem

Example hook:
```bash
#!/bin/bash
# 0600-custom.hook.chroot
echo "Running custom setup..."
# Your commands here
```

---

## Custom Kernel Build (Optional)

By default, ojjyOS uses Debian's stock kernel. To build a custom kernel:

### Step 1: Build the Kernel

```bash
cd kernel
sudo ./build-kernel.sh
```

This downloads Linux 6.6 LTS, applies ojjyOS optimizations, and builds it.

### Step 2: Create Kernel Package

```bash
cd kernel/build/linux-6.6.x
make -j$(nproc) bindeb-pkg
```

### Step 3: Include in ISO Build

Copy the `.deb` files to `iso-build/config/packages.chroot/`:
```bash
cp ../linux-*.deb ../../iso-build/config/packages.chroot/
```

---

## Testing the ISO

### Test in VirtualBox

1. Create a new VM (see VIRTUALBOX.md)
2. Attach the built ISO
3. Boot and test:
   - Live mode (without installing)
   - Installation process
   - Installed system

### Test with QEMU (Faster for Quick Tests)

```bash
# Test BIOS boot
qemu-system-x86_64 \
    -m 4096 \
    -cdrom output/ojjyos-v2-2.0.0-amd64.iso \
    -boot d

# Test UEFI boot (requires OVMF)
qemu-system-x86_64 \
    -m 4096 \
    -bios /usr/share/OVMF/OVMF_CODE.fd \
    -cdrom output/ojjyos-v2-2.0.0-amd64.iso \
    -boot d
```

---

## Cleaning Up

### Remove Build Files

```bash
cd iso-build
sudo lb clean
rm -rf build/
```

### Full Clean (Including Cache)

```bash
cd iso-build
sudo lb clean --purge
rm -rf build/ output/
```

---

## Troubleshooting Build Issues

### Error: Package not found

Update your package sources:
```bash
sudo apt update
```

If the package truly doesn't exist, remove it from the package list.

### Error: Out of disk space

Check available space:
```bash
df -h
```

Clean previous builds:
```bash
sudo lb clean
```

### Error: Permission denied

Make sure you're running with sudo:
```bash
sudo ./build-iso.sh
```

### Error: Network timeout

Check your internet connection. If behind a proxy:
```bash
export http_proxy="http://proxy:port"
export https_proxy="http://proxy:port"
```

### Build Fails at a Specific Package

Check the log:
```bash
less output/build.log
```

Search for "Error" or "Failed" to find the issue.

---

## Advanced: CI/CD Pipeline

For automated builds, here's a GitHub Actions example:

```yaml
# .github/workflows/build.yml
name: Build ISO

on:
  push:
    branches: [main]
  release:
    types: [created]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Install dependencies
      run: |
        sudo apt-get update
        sudo apt-get install -y live-build debootstrap

    - name: Build ISO
      run: |
        cd iso-build
        sudo ./build-iso.sh

    - name: Upload ISO
      uses: actions/upload-artifact@v3
      with:
        name: ojjyos-iso
        path: iso-build/output/*.iso
```

---

## Version Bumping

To create a new version:

1. Update version in `iso-build/build-iso.sh`:
   ```bash
   OJJYOS_VERSION="2.1.0"
   ```

2. Update `/etc/ojjyos-release` in the chroot hook

3. Rebuild:
   ```bash
   sudo lb clean
   sudo ./build-iso.sh
   ```

---

**Happy Building!**

*Made by Jonas Lee*
