#!/bin/bash
#
# ojjyOS v2 - Docker Build Script
# Run this on macOS to build the ISO using Docker
# Made by Jonas Lee
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo ""
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║     ojjyOS v2 Docker Builder                              ║"
echo "║     Building ISO using Debian container                   ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Check if Docker is running
if ! docker info &> /dev/null; then
    echo "Error: Docker is not running!"
    echo ""
    echo "Please:"
    echo "1. Open Docker Desktop"
    echo "2. Wait for it to start (whale icon stops animating)"
    echo "3. Run this script again"
    exit 1
fi

echo "✓ Docker is running"
echo ""
echo "This will:"
echo "  1. Pull a Debian container"
echo "  2. Install build tools"
echo "  3. Build the ojjyOS v2 ISO"
echo "  4. Save it to: $SCRIPT_DIR/iso-build/output/"
echo ""
echo "This may take 20-45 minutes..."
echo ""
read -p "Press Enter to continue (or Ctrl+C to cancel)..."

# Create output directory
mkdir -p "$SCRIPT_DIR/iso-build/output"

# Run the build in Docker
docker run --rm -it \
    --privileged \
    -v "$SCRIPT_DIR":/build \
    -w /build \
    debian:bookworm \
    bash -c '
        set -e
        echo ">>> Installing build dependencies..."
        apt-get update
        apt-get install -y \
            live-build \
            debootstrap \
            squashfs-tools \
            xorriso \
            isolinux \
            syslinux-efi \
            grub-pc-bin \
            grub-efi-amd64-bin \
            mtools \
            dosfstools

        echo ">>> Starting ISO build..."
        cd /build/iso-build

        # Clean any previous build
        rm -rf build
        mkdir -p build output
        cd build

        # Configure live-build
        lb config \
            --architecture amd64 \
            --distribution bookworm \
            --archive-areas "main contrib non-free non-free-firmware" \
            --bootappend-live "boot=live components quiet splash" \
            --binary-images iso-hybrid \
            --bootloaders "grub-efi,syslinux" \
            --debian-installer live \
            --image-name "ojjyos-v2" \
            --iso-application "ojjyOS v2" \
            --iso-preparer "Jonas Lee" \
            --iso-publisher "ojjyOS Project" \
            --iso-volume "ojjyOS v2"

        # Create package list
        mkdir -p config/package-lists
        cat > config/package-lists/ojjyos.list.chroot << EOF
xfce4
xfce4-goodies
xfce4-terminal
xfce4-whiskermenu-plugin
lightdm
lightdm-gtk-greeter
plank
picom
rofi
thunar
firefox-esr
mousepad
network-manager
network-manager-gnome
pulseaudio
pavucontrol
papirus-icon-theme
fonts-noto
neofetch
htop
calamares
EOF

        # Copy hook
        mkdir -p config/hooks/normal
        cp /build/iso-build/hooks/*.hook.chroot config/hooks/normal/ 2>/dev/null || true

        # Copy theme files
        mkdir -p config/includes.chroot/usr/share/backgrounds/ojjyos
        mkdir -p config/includes.chroot/usr/share/themes
        mkdir -p config/includes.chroot/usr/share/ojjyos

        cp -r /build/theme/wallpapers/* config/includes.chroot/usr/share/backgrounds/ojjyos/ 2>/dev/null || true
        cp -r /build/theme/gtk/* config/includes.chroot/usr/share/themes/ 2>/dev/null || true
        cp -r /build/apps/* config/includes.chroot/usr/share/ojjyos/ 2>/dev/null || true

        echo ">>> Building ISO (this takes a while)..."
        lb build

        # Move ISO to output
        if [ -f ojjyos-v2-amd64.hybrid.iso ]; then
            mv ojjyos-v2-amd64.hybrid.iso /build/iso-build/output/ojjyos-v2-2.0.0-amd64.iso
            echo ""
            echo "✓ BUILD SUCCESSFUL!"
            echo "ISO saved to: iso-build/output/ojjyos-v2-2.0.0-amd64.iso"
        else
            echo "Build may have failed - check for ISO files"
            ls -la *.iso 2>/dev/null || true
        fi
    '

echo ""
echo "Done! Check iso-build/output/ for the ISO file."
